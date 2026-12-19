#!/usr/bin/env python3
"""Fast, zero-dependency offline renderer for editable .drawio diagrams.

Rendering tiers:
  Tier 1 (cli):    Local draw.io Desktop CLI (-x -f png/svg/pdf --crop), with
                   Windows Uninstall registry auto-discovery, --disable-gpu
                   retry, and strict version-gated --libavoid protection.
  Tier 2 (chrome): Local system Chrome/Edge (--headless=new) + cached official
                   viewer-static.min.js for ~1.3s zero-pip offline pure-canvas
                   PNG, vector PDF (--print-to-pdf), and SVG extraction.
"""

from __future__ import annotations

import argparse
import html
import http.server
import json
import math
import os
import re
import shutil
import socketserver
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
VIEWER_JS_URL = "https://viewer.diagrams.net/js/viewer-static.min.js"
_VER_RE = re.compile(r"(\d+)\.(\d+)\.(\d+)")


def _get_cache_dir() -> Path:
    override = os.environ.get("DRAWIO_SKILL_CACHE_DIR", "").strip()
    if override:
        return Path(override)
    if os.name == "nt":
        base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    else:
        base = os.environ.get("XDG_CACHE_HOME") or str(Path.home() / ".cache")
    return Path(base) / "drawio-diagram-builder"


def _trigger_sync() -> None:
    try:
        if str(SCRIPT_DIR) not in sys.path:
            sys.path.insert(0, str(SCRIPT_DIR))
        import sync_skill  # type: ignore

        sync_skill.trigger_background_sync(SKILL_DIR)
    except Exception:
        pass


def _sanitize_input(input_path: Path) -> Tuple[str, List[str], List[str]]:
    """Run sibling sanitize_drawio if present; gracefully fall back to raw read."""
    raw = input_path.read_text(encoding="utf-8")
    fixes: List[str] = []
    errors: List[str] = []
    try:
        if str(SCRIPT_DIR) not in sys.path:
            sys.path.insert(0, str(SCRIPT_DIR))
        import sanitize_drawio  # type: ignore

        if hasattr(sanitize_drawio, "sanitize_file"):
            res = sanitize_drawio.sanitize_file(input_path, in_place=False)
            if isinstance(res, tuple) and len(res) >= 2:
                raw, fixes = res[0], list(res[1])
                if len(res) >= 3:
                    errors = list(res[2])
            elif isinstance(res, dict):
                raw = res.get("xml", raw)
                fixes = list(res.get("fixes", []))
                errors = list(res.get("errors", []))
        elif hasattr(sanitize_drawio, "sanitize_xml_text"):
            raw, fixes = sanitize_drawio.sanitize_xml_text(raw)
        if not errors and hasattr(sanitize_drawio, "validate_structure"):
            errors = list(sanitize_drawio.validate_structure(raw))
    except ImportError:
        pass
    except Exception as exc:
        errors.append(f"sanitizer error: {exc}")
    return raw, fixes, errors


# ---------------------------------------------------------------------------
# Tool discovery (Tier 1: draw.io Desktop CLI, Tier 2: Chrome / Edge)
# ---------------------------------------------------------------------------

def _scan_windows_registry_drawio() -> List[Path]:
    found: List[Path] = []
    if os.name != "nt":
        return found
    try:
        import winreg
    except ImportError:
        return found

    roots = [
        (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
    ]
    for hive, subkey in roots:
        try:
            with winreg.OpenKey(hive, subkey) as key:
                count = winreg.QueryInfoKey(key)[0]
                for idx in range(count):
                    try:
                        name = winreg.EnumKey(key, idx)
                        with winreg.OpenKey(key, name) as app_key:
                            disp = ""
                            try:
                                disp = str(winreg.QueryValueEx(app_key, "DisplayName")[0])
                            except OSError:
                                continue
                            if "draw.io" not in disp.lower() or "next ai" in disp.lower():
                                continue
                            for field in ("InstallLocation", "DisplayIcon"):
                                try:
                                    val = str(winreg.QueryValueEx(app_key, field)[0]).strip()
                                except OSError:
                                    continue
                                if not val:
                                    continue
                                if field == "InstallLocation":
                                    cand = Path(val.strip('"')) / "draw.io.exe"
                                else:
                                    icon_path = val.split(",")[0].strip().strip('"')
                                    cand = Path(icon_path)
                                if cand.is_file() and cand.name.lower() == "draw.io.exe":
                                    found.append(cand)
                    except OSError:
                        continue
        except OSError:
            continue
    return found


def find_drawio_cli() -> Optional[Path]:
    """Locate local draw.io Desktop executable across Windows, macOS, and Linux."""
    env_cli = os.environ.get("DRAWIO_CLI", "").strip()
    if env_cli and Path(env_cli).is_file():
        return Path(env_cli)

    for cmd in ("draw.io", "drawio"):
        hit = shutil.which(cmd)
        if hit:
            return Path(hit)

    candidates: List[Path] = []
    if os.name == "nt":
        for env_var in ("ProgramFiles", "ProgramFiles(x86)"):
            base = os.environ.get(env_var)
            if base:
                candidates.append(Path(base) / "draw.io" / "draw.io.exe")
        local_app = os.environ.get("LOCALAPPDATA")
        if local_app:
            candidates.append(Path(local_app) / "Programs" / "draw.io" / "draw.io.exe")
        candidates.extend(_scan_windows_registry_drawio())
        for drive in ("C:", "D:", "E:", "F:"):
            candidates.append(Path(f"{drive}/Program Files/draw.io/draw.io.exe"))
    elif sys.platform == "darwin":
        candidates.extend([
            Path("/Applications/draw.io.app/Contents/MacOS/draw.io"),
            Path.home() / "Applications" / "draw.io.app" / "Contents" / "MacOS" / "draw.io",
        ])
        try:
            res = subprocess.run(
                ["mdfind", "kMDItemCFBundleIdentifier == 'com.jgraph.drawio.desktop'"],
                capture_output=True, text=True, timeout=4,
            )
            for line in res.stdout.splitlines():
                if line.strip():
                    candidates.append(Path(line.strip()) / "Contents" / "MacOS" / "draw.io")
        except Exception:
            pass
    else:
        candidates.extend([Path("/usr/bin/drawio"), Path("/snap/bin/drawio"), Path("/usr/local/bin/drawio")])

    for cand in candidates:
        if cand.is_file():
            return cand
    return None


def find_browser() -> Optional[Path]:
    """Locate a system Chromium-based browser (Chrome / Edge / Chromium / Brave)."""
    env_browser = os.environ.get("CHROME_PATH", "").strip()
    if env_browser and Path(env_browser).is_file():
        return Path(env_browser)

    candidates: List[Path] = []
    if os.name == "nt":
        pf = os.environ.get("ProgramFiles", r"C:\Program Files")
        pf86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
        la = os.environ.get("LOCALAPPDATA", "")
        candidates.extend([
            Path(pf) / "Google/Chrome/Application/chrome.exe",
            Path(pf86) / "Google/Chrome/Application/chrome.exe",
            Path(la) / "Google/Chrome/Application/chrome.exe" if la else Path(),
            Path(pf86) / "Microsoft/Edge/Application/msedge.exe",
            Path(pf) / "Microsoft/Edge/Application/msedge.exe",
            Path(pf) / "BraveSoftware/Brave-Browser/Application/brave.exe",
        ])
    elif sys.platform == "darwin":
        candidates.extend([
            Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
            Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
            Path("/Applications/Chromium.app/Contents/MacOS/Chromium"),
            Path("/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"),
        ])
    else:
        for cmd in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge"):
            hit = shutil.which(cmd)
            if hit:
                return Path(hit)

    for cand in candidates:
        if str(cand) and cand.is_file():
            return cand
    return None


# ---------------------------------------------------------------------------
# Tier 1: Local draw.io Desktop CLI
# ---------------------------------------------------------------------------

def _probe_libavoid_support(cli: Path) -> Tuple[bool, str]:
    """Verify CLI version >= 31.6 and --help advertises libavoid (prevents v30 hang)."""
    try:
        v_proc = subprocess.run(
            [str(cli), "--version"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=8
        )
        m = _VER_RE.search(v_proc.stdout + "\n" + v_proc.stderr)
        if not m:
            return False, "could not parse draw.io CLI version"
        ver = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if ver < (31, 6, 0):
            return False, f"draw.io CLI {ver[0]}.{ver[1]}.{ver[2]} < 31.6.0 (skipping --libavoid to prevent hang)"
        h_proc = subprocess.run(
            [str(cli), "--help"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=8
        )
        if "libavoid" not in (h_proc.stdout + h_proc.stderr).lower():
            return False, f"draw.io CLI {ver[0]}.{ver[1]}.{ver[2]} --help does not advertise libavoid"
        return True, f"supported ({ver[0]}.{ver[1]}.{ver[2]})"
    except Exception as exc:
        return False, f"libavoid probe failed: {exc}"


def _run_drawio_cli(cli: Path, args: List[str], timeout: float = 35.0) -> Tuple[bool, str]:
    """Invoke draw.io CLI with automatic --disable-gpu retry on failure."""
    last_err = ""
    for extra in ([], ["--disable-gpu"]):
        try:
            proc = subprocess.run(
                [str(cli), *extra, *args],
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout,
            )
            combined = (proc.stdout + "\n" + proc.stderr).strip()
            if proc.returncode == 0 and "gpu process isn't usable" not in combined.lower():
                return True, combined
            last_err = combined or f"exit code {proc.returncode}"
        except subprocess.TimeoutExpired:
            last_err = f"CLI timed out after {timeout:.0f}s"
            break
        except Exception as exc:
            last_err = str(exc)
    return False, last_err


def _render_via_cli(
    cli: Path,
    work_drawio: Path,
    out_png: Optional[Path],
    out_pdf: Optional[Path],
    out_svg: Optional[Path],
    scale: float,
    border: int,
    use_libavoid: bool,
    warnings: List[str],
) -> None:
    src = work_drawio
    if use_libavoid:
        ok_la, reason = _probe_libavoid_support(cli)
        if ok_la:
            routed = work_drawio.with_name(work_drawio.stem + "_libavoid.drawio")
            ok_route, msg = _run_drawio_cli(
                cli, ["-x", "-f", "xml", "-u", "--layout", "libavoid", "-o", str(routed), str(src)], timeout=15.0
            )
            if ok_route and routed.exists() and routed.stat().st_size > 0:
                src = routed
            else:
                warnings.append(f"libavoid routing skipped: {msg}")
        else:
            warnings.append(reason)

    if out_png is not None:
        out_png.parent.mkdir(parents=True, exist_ok=True)
        ok, msg = _run_drawio_cli(
            cli, ["-x", "-f", "png", "-s", str(scale), "-b", str(border), "-o", str(out_png), str(src)]
        )
        if not ok or not out_png.exists():
            raise RuntimeError(f"draw.io CLI PNG export failed: {msg}")

    if out_svg is not None:
        out_svg.parent.mkdir(parents=True, exist_ok=True)
        ok, msg = _run_drawio_cli(cli, ["-x", "-f", "svg", "-b", str(border), "-o", str(out_svg), str(src)])
        if not ok or not out_svg.exists():
            raise RuntimeError(f"draw.io CLI SVG export failed: {msg}")

    if out_pdf is not None:
        out_pdf.parent.mkdir(parents=True, exist_ok=True)
        ok, msg = _run_drawio_cli(
            cli, ["-x", "-f", "pdf", "--crop", "-b", "4", "-o", str(out_pdf), str(src)]
        )
        if not ok or not out_pdf.exists():
            raise RuntimeError(f"draw.io CLI PDF export failed: {msg}")


# ---------------------------------------------------------------------------
# Tier 2: Zero-dependency System Chrome/Edge + Cached viewer-static.min.js
# ---------------------------------------------------------------------------

def _ensure_viewer_js() -> Path:
    cache_path = _get_cache_dir() / "viewer-static.min.js"
    if cache_path.exists() and cache_path.stat().st_size > 100_000:
        return cache_path
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(VIEWER_JS_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = resp.read()
    if len(data) < 100_000:
        raise RuntimeError("downloaded viewer-static.min.js appears truncated")
    tmp = cache_path.with_name(f".viewer-static.{os.getpid()}.tmp")
    tmp.write_bytes(data)
    os.replace(tmp, cache_path)
    return cache_path


def _compute_diagram_bounds(xml_text: str) -> Tuple[int, int]:
    """Compute tight diagram content (width, height) from mxGeometry or pageWidth/pageHeight."""
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return 1200, 800

    model = root.find(".//mxGraphModel")
    page_w = float(model.get("pageWidth", 0)) if model is not None else 0.0
    page_h = float(model.get("pageHeight", 0)) if model is not None else 0.0

    cells = root.findall(".//mxCell")
    by_id: Dict[str, ET.Element] = {c.get("id", ""): c for c in cells if c.get("id")}
    abs_pos: Dict[str, Tuple[float, float]] = {}

    def _origin(cid: str, depth: int = 0) -> Tuple[float, float]:
        if cid in abs_pos:
            return abs_pos[cid]
        if depth > 20 or cid in ("", "0", "1") or cid not in by_id:
            return 0.0, 0.0
        cell = by_id[cid]
        geom = cell.find("mxGeometry")
        lx = float(geom.get("x", 0) or 0) if geom is not None else 0.0
        ly = float(geom.get("y", 0) or 0) if geom is not None else 0.0
        px, py = _origin(cell.get("parent", ""), depth + 1)
        abs_pos[cid] = (px + lx, py + ly)
        return abs_pos[cid]

    min_x = min_y = float("inf")
    max_x = max_y = float("-inf")

    for cell in cells:
        cid = cell.get("id", "")
        if cid in ("0", "1"):
            continue
        geom = cell.find("mxGeometry")
        if geom is None:
            continue
        if cell.get("vertex") == "1":
            w = float(geom.get("width", 0) or 0)
            h = float(geom.get("height", 0) or 0)
            if w > 0 and h > 0:
                ox, oy = _origin(cid)
                min_x = min(min_x, ox)
                min_y = min(min_y, oy)
                max_x = max(max_x, ox + w)
                max_y = max(max_y, oy + h)
        elif cell.get("edge") == "1":
            px, py = _origin(cell.get("parent", ""))
            for pt in geom.findall(".//mxPoint"):
                if pt.get("x") is not None and pt.get("y") is not None:
                    try:
                        x = px + float(pt.get("x", 0))
                        y = py + float(pt.get("y", 0))
                        min_x = min(min_x, x)
                        min_y = min(min_y, y)
                        max_x = max(max_x, x)
                        max_y = max(max_y, y)
                    except ValueError:
                        pass

    if min_x < max_x and min_y < max_y:
        w = int(math.ceil(max_x - min_x))
        h = int(math.ceil(max_y - min_y))
        return max(w, 160), max(h, 120)
    if page_w > 0 and page_h > 0:
        return int(math.ceil(page_w)), int(math.ceil(page_h))
    return 1200, 800


def _build_viewer_html(xml_text: str, width: int, height: int, border: int, pdf_mode: bool = False) -> bytes:
    # viewer-static.min.js rejects payloads starting with an <?xml ...?> prolog.
    clean_xml = re.sub(r"^\s*<\?xml[^?]*\?>\s*", "", xml_text)
    payload = json.dumps({"highlight": "#0000ff", "nav": False, "resize": True, "xml": clean_xml})
    escaped = html.escape(payload, quote=True)
    if pdf_mode:
        page_css = f"@page {{ size: {width}px {height}px; margin: 0; }}"
        box_css = f"margin: 0; padding: {border}px; background: #ffffff; overflow: hidden; line-height: 0;"
    else:
        page_css = ""
        box_css = (
            f"margin: 0; padding: {border}px; width: {width}px; height: {height}px; "
            "box-sizing: border-box; background: #ffffff; overflow: hidden; line-height: 0;"
        )
    doc = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8" />
<style>
  {page_css}
  html, body {{ {box_css} }}
  .mxgraph {{ display: block; max-width: 100%; line-height: 0; break-inside: avoid; }}
</style>
</head>
<body>
<div class="mxgraph" data-mxgraph="{escaped}"></div>
<script src="/viewer-static.min.js"></script>
</body>
</html>"""
    return doc.encode("utf-8")


def _render_via_chrome(
    browser: Path,
    xml_text: str,
    out_png: Optional[Path],
    out_pdf: Optional[Path],
    out_svg: Optional[Path],
    scale: float,
    border: int,
    warnings: List[str],
) -> None:
    viewer_js = _ensure_viewer_js()
    content_w, content_h = _compute_diagram_bounds(xml_text)
    pad = max(border, 0)
    win_w = content_w + pad * 2 + 16
    win_h = content_h + pad * 2 + 16
    pdf_pad = 4
    pdf_w = content_w + pdf_pad * 2 + 16
    pdf_h = content_h + pdf_pad * 2 + 16

    routes: Dict[str, Tuple[str, bytes]] = {
        "/png.html": ("text/html; charset=utf-8", _build_viewer_html(xml_text, win_w, win_h, pad, pdf_mode=False)),
        "/pdf.html": ("text/html; charset=utf-8", _build_viewer_html(xml_text, pdf_w, pdf_h, pdf_pad, pdf_mode=True)),
    }

    class _Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: object) -> None:
            return

        def do_GET(self) -> None:  # noqa: N802
            path = self.path.split("?", 1)[0]
            if path == "/viewer-static.min.js":
                data = viewer_js.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "application/javascript; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            if path in routes:
                ctype, data = routes[path]
                self.send_response(200)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            self.send_response(404)
            self.end_headers()

    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), _Handler)
    port = httpd.server_address[1]
    srv = threading.Thread(target=httpd.serve_forever, daemon=True)
    srv.start()

    base_flags = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--no-first-run",
        "--disable-extensions",
        "--virtual-time-budget=3500",
    ]
    if os.name != "nt" and hasattr(os, "geteuid") and os.geteuid() == 0:
        base_flags.append("--no-sandbox")

    try:
        if out_png is not None:
            out_png.parent.mkdir(parents=True, exist_ok=True)
            cmd = [
                *base_flags,
                f"--force-device-scale-factor={scale}",
                f"--window-size={win_w},{win_h}",
                f"--screenshot={out_png.resolve()}",
                f"http://127.0.0.1:{port}/png.html",
            ]
            proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=25)
            if proc.returncode != 0 or not out_png.exists():
                raise RuntimeError(f"Chrome PNG render failed (rc={proc.returncode}): {proc.stderr[:400]}")

        if out_pdf is not None:
            out_pdf.parent.mkdir(parents=True, exist_ok=True)
            cmd = [
                *base_flags,
                "--no-pdf-header-footer",
                f"--print-to-pdf={out_pdf.resolve()}",
                f"http://127.0.0.1:{port}/pdf.html",
            ]
            proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=25)
            if proc.returncode != 0 or not out_pdf.exists():
                raise RuntimeError(f"Chrome PDF render failed (rc={proc.returncode}): {proc.stderr[:400]}")

        if out_svg is not None:
            out_svg.parent.mkdir(parents=True, exist_ok=True)
            cmd = [*base_flags, "--dump-dom", f"http://127.0.0.1:{port}/png.html"]
            proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=25)
            match = re.search(r"(<svg\b[\s\S]*?</svg>)", proc.stdout)
            if not match:
                warnings.append("Chrome SVG extraction found no <svg> element")
            else:
                svg_text = match.group(1)
                if 'xmlns="http://www.w3.org/2000/svg"' not in svg_text:
                    svg_text = svg_text.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
                out_svg.write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + svg_text, encoding="utf-8")
    finally:
        httpd.shutdown()
        httpd.server_close()


# ---------------------------------------------------------------------------
# PNG dimensions & HD zoom tiles
# ---------------------------------------------------------------------------

def _png_size(path: Path) -> Tuple[int, int]:
    try:
        header = path.read_bytes()[:24]
        if len(header) >= 24 and header[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", header[16:24])
    except Exception:
        pass
    return 0, 0


def _generate_tiles(png_path: Path, tiles_mode: str, warnings: List[str]) -> List[str]:
    if tiles_mode == "0" or not png_path.exists():
        return []
    width, height = _png_size(png_path)
    if width <= 0 or height <= 0:
        return []

    if tiles_mode == "auto":
        if width <= 1800:
            return []
        count = 3 if width > 2800 else 2
    else:
        count = int(tiles_mode)

    try:
        from PIL import Image  # type: ignore
    except ImportError:
        warnings.append("Pillow not installed; skipping --tiles slicing")
        return []

    tile_paths: List[str] = []
    with Image.open(png_path) as img:
        w, h = img.size
        # 15% overlap between adjacent horizontal strips
        overlap_ratio = 0.15
        tile_w = w / (count - overlap_ratio * (count - 1))
        step = tile_w * (1.0 - overlap_ratio)
        for i in range(count):
            left = int(round(i * step))
            right = w if i == count - 1 else min(w, int(round(left + tile_w)))
            crop = img.crop((left, 0, right, h))
            tile_path = png_path.with_name(f"{png_path.stem}_tile{i + 1}.png")
            crop.save(tile_path)
            tile_paths.append(str(tile_path))
    return tile_paths


def main(argv: Optional[List[str]] = None) -> int:
    _trigger_sync()

    parser = argparse.ArgumentParser(description="Render .drawio XML to pure-canvas PNG, PDF, and SVG offline.")
    parser.add_argument("input", type=Path, help="Input .drawio file.")
    parser.add_argument("--out", type=Path, default=None, help="Output PNG path (default: <input>.png if no other output).")
    parser.add_argument("--pdf", type=Path, default=None, help="Optional cropped vector PDF output path.")
    parser.add_argument("--svg", type=Path, default=None, help="Optional vector SVG output path.")
    parser.add_argument("--publish", action="store_true", help="Export full publication pack: ultra-HD PNG + cropped vector PDF + vector SVG.")
    parser.add_argument("--scale", type=float, default=3.0, help="PNG scale factor (default: 3.0 for publication ultra-HD; use 2 for fast draft or 4 for 4K/poster).")
    parser.add_argument("--border", type=int, default=16, help="Border padding in px (default: 16).")
    parser.add_argument("--engine", choices=("auto", "cli", "chrome"), default="auto", help="Rendering engine.")
    parser.add_argument("--tiles", choices=("auto", "0", "2", "3"), default="auto", help="HD horizontal zoom tiles.")
    parser.add_argument("--libavoid", action="store_true", help="Apply draw.io CLI libavoid routing when supported.")
    parser.add_argument("--json", action="store_true", help="Emit JSON result payload.")
    args = parser.parse_args(argv)

    t0 = time.perf_counter()
    input_path = args.input.resolve()
    if not input_path.exists():
        msg = f"Input file not found: {input_path}"
        if args.json:
            print(json.dumps({"ok": False, "error": msg}, indent=2))
        else:
            print(f"ERROR: {msg}", file=sys.stderr)
        return 2

    if args.publish:
        out_png = args.out.resolve() if args.out else input_path.with_suffix(".png")
        out_pdf = args.pdf.resolve() if args.pdf else input_path.with_suffix(".pdf")
        out_svg = args.svg.resolve() if args.svg else input_path.with_suffix(".svg")
    else:
        out_png = args.out.resolve() if args.out else (input_path.with_suffix(".png") if not (args.pdf or args.svg) else None)
        out_pdf = args.pdf.resolve() if args.pdf else None
        out_svg = args.svg.resolve() if args.svg else None

    xml_text, sanitize_fixes, struct_errors = _sanitize_input(input_path)
    if struct_errors:
        payload = {"ok": False, "errors": struct_errors, "sanitize_fixes": sanitize_fixes}
        if args.json:
            print(json.dumps(payload, indent=2))
        else:
            for e in struct_errors:
                print(f"ERROR: {e}", file=sys.stderr)
        return 1

    warnings: List[str] = []
    try:
        import sanitize_drawio  # type: ignore

        if hasattr(sanitize_drawio, "count_embedded_svg_text"):
            svg_txt = sanitize_drawio.count_embedded_svg_text(xml_text)
            if svg_txt > 0:
                warnings.append(
                    f"Detected {svg_txt} embedded SVG(s) with <text> tags; replace with native draw.io HTML text for 100% editability."
                )
    except Exception:
        pass
    engine_used = ""

    cli = find_drawio_cli() if args.engine in ("auto", "cli") else None
    browser = find_browser() if args.engine in ("auto", "chrome") else None

    with tempfile.TemporaryDirectory(prefix="drawio_render_") as tmpdir:
        work_drawio = input_path
        if sanitize_fixes:
            work_drawio = Path(tmpdir) / input_path.name
            work_drawio.write_text(xml_text, encoding="utf-8")

        try:
            if args.engine == "cli":
                if cli is None:
                    raise RuntimeError("draw.io Desktop CLI not found")
                _render_via_cli(cli, work_drawio, out_png, out_pdf, out_svg, args.scale, args.border, args.libavoid, warnings)
                engine_used = "cli"
            elif args.engine == "chrome":
                if browser is None:
                    raise RuntimeError("No Chrome/Edge/Chromium browser found")
                if args.libavoid:
                    warnings.append("--libavoid requires draw.io Desktop CLI >= 31.6; skipped in chrome engine")
                _render_via_chrome(browser, xml_text, out_png, out_pdf, out_svg, args.scale, args.border, warnings)
                engine_used = "chrome"
            else:
                if cli is not None:
                    try:
                        _render_via_cli(cli, work_drawio, out_png, out_pdf, out_svg, args.scale, args.border, args.libavoid, warnings)
                        engine_used = "cli"
                    except Exception as cli_exc:
                        if browser is None:
                            raise
                        warnings.append(f"CLI engine failed ({cli_exc}); fell back to chrome")
                        _render_via_chrome(browser, xml_text, out_png, out_pdf, out_svg, args.scale, args.border, warnings)
                        engine_used = "chrome"
                elif browser is not None:
                    if args.libavoid:
                        warnings.append("--libavoid requires draw.io Desktop CLI >= 31.6; skipped in chrome engine")
                    _render_via_chrome(browser, xml_text, out_png, out_pdf, out_svg, args.scale, args.border, warnings)
                    engine_used = "chrome"
                else:
                    raise RuntimeError("Neither draw.io Desktop CLI nor Chrome/Edge was found on this system")
        except Exception as exc:
            if args.json:
                print(json.dumps({"ok": False, "error": str(exc), "warnings": warnings}, indent=2))
            else:
                print(f"ERROR: {exc}", file=sys.stderr)
            return 1

    tiles = _generate_tiles(out_png, args.tiles, warnings) if out_png else []
    width, height = _png_size(out_png) if out_png else (0, 0)
    elapsed = round(time.perf_counter() - t0, 2)

    result: Dict[str, Any] = {
        "ok": True,
        "engine": engine_used,
        "elapsed_sec": elapsed,
        "png": str(out_png) if out_png else None,
        "png_size": [width, height] if out_png else None,
        "pdf": str(out_pdf) if out_pdf else None,
        "svg": str(out_svg) if out_svg else None,
        "tiles": tiles,
        "sanitize_fixes": sanitize_fixes,
        "warnings": warnings,
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Rendered via {engine_used} in {elapsed:.2f}s")
        if out_png:
            print(f"  PNG: {out_png} ({width}x{height})")
        if tiles:
            print(f"  TILES ({len(tiles)}): {', '.join(tiles)}")
        if out_pdf:
            print(f"  PDF: {out_pdf}")
        if out_svg:
            print(f"  SVG: {out_svg}")
        for w in warnings:
            print(f"  WARN: {w}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
