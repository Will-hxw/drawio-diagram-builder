#!/usr/bin/env python3
"""Optional interactive preview helper for human inspection and editing.

Prefers opening the .drawio file directly in the local draw.io Desktop app.
Pass --web (or run without draw.io Desktop) to serve a short-URL local HTML
wrapper using origin-checked postMessage to embed.diagrams.net, avoiding the
Windows long-URL crash.
"""

from __future__ import annotations

import argparse
import functools
import html
import http.server
import json
import os
import socketserver
import subprocess
import sys
import webbrowser
from pathlib import Path
from typing import Optional

SCRIPT_DIR = Path(__file__).resolve().parent


def _find_desktop_app() -> Optional[Path]:
    try:
        if str(SCRIPT_DIR) not in sys.path:
            sys.path.insert(0, str(SCRIPT_DIR))
        import render_drawio  # type: ignore

        return render_drawio.find_drawio_cli()
    except Exception:
        return None


def build_preview_html(xml: str, title: str) -> str:
    xml_json = json.dumps(xml)
    title_json = json.dumps(title)
    escaped_title = html.escape(title)
    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8" />
<title>{escaped_title}</title>
<style>
  html, body {{ margin: 0; width: 100%; height: 100%; overflow: hidden; background: #f7f7f7; }}
  iframe {{ border: 0; width: 100vw; height: 100vh; display: block; }}
</style>
</head>
<body>
<iframe id="drawio" src="https://embed.diagrams.net/?embed=1&proto=json&spin=1&ui=atlas&libraries=0&grid=0&pv=0"></iframe>
<script>
const xml = {xml_json};
const diagramTitle = {title_json};
const DRAWIO_ORIGIN = 'https://embed.diagrams.net';
const iframe = document.getElementById('drawio');
let loaded = false;
function downloadXml(savedXml) {{
  const blob = new Blob([savedXml], {{ type: 'application/xml' }});
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = diagramTitle.endsWith('.drawio') ? diagramTitle : `${{diagramTitle}}.drawio`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}}
function sendLoad() {{
  iframe.contentWindow.postMessage(JSON.stringify({{ action: 'load', autosave: 0, modified: 0, title: diagramTitle, xml }}), DRAWIO_ORIGIN);
}}
window.addEventListener('message', (evt) => {{
  if (evt.source !== iframe.contentWindow || evt.origin !== DRAWIO_ORIGIN) return;
  let msg = evt.data;
  try {{ if (typeof msg === 'string') msg = JSON.parse(msg); }} catch (_) {{ return; }}
  if (!msg) return;
  if (msg.event === 'save' && msg.xml) {{
    downloadXml(msg.xml);
    iframe.contentWindow.postMessage(JSON.stringify({{ action: 'status', modified: false, message: 'Downloaded .drawio file' }}), DRAWIO_ORIGIN);
  }} else if (!loaded && (msg.event === 'init' || msg.event === 'configure')) {{
    loaded = true;
    sendLoad();
  }}
}});
setTimeout(() => {{ if (!loaded) sendLoad(); }}, 2500);
</script>
</body>
</html>
"""


def _open_in_desktop(desktop_bin: Path, drawio_path: Path) -> None:
    kwargs: dict = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    if os.name == "nt":
        kwargs["creationflags"] = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        kwargs["start_new_session"] = True
    subprocess.Popen([str(desktop_bin), str(drawio_path)], **kwargs)


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return


class _ReusableServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Open a .drawio file for interactive human editing.")
    parser.add_argument("drawio", type=Path, help="Path to the .drawio XML file.")
    parser.add_argument("--web", action="store_true", help="Serve local short-URL browser preview instead of desktop app.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host for --web mode (default: 127.0.0.1).")
    parser.add_argument("--port", type=int, default=8765, help="Bind port for --web mode (0 for ephemeral).")
    parser.add_argument("--out", type=Path, default=None, help="Output HTML path for --web mode.")
    parser.add_argument("--no-open", action="store_true", help="Do not automatically launch the browser.")
    args = parser.parse_args(argv)

    drawio_path = args.drawio.resolve()
    if not drawio_path.exists():
        print(f"ERROR: file not found: {drawio_path}", file=sys.stderr)
        return 2

    if not args.web:
        desktop = _find_desktop_app()
        if desktop is not None:
            _open_in_desktop(desktop, drawio_path)
            print(f"Opened in draw.io Desktop: {drawio_path}")
            return 0

    xml = drawio_path.read_text(encoding="utf-8")
    out_html = (args.out or drawio_path.with_name("drawio-preview.html")).resolve()
    out_html.write_text(build_preview_html(xml, drawio_path.name), encoding="utf-8")

    handler = functools.partial(_QuietHandler, directory=str(out_html.parent))
    try:
        with _ReusableServer((args.host, args.port), handler) as httpd:
            actual_port = httpd.server_address[1]
            url = f"http://{args.host}:{actual_port}/{out_html.name}?rev=1"
            print(f"Web preview: {url}", flush=True)
            print("Press Ctrl+C to stop.", flush=True)
            if not args.no_open:
                webbrowser.open(url)
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    except OSError as exc:
        print(f"ERROR: could not start preview server on {args.host}:{args.port}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
