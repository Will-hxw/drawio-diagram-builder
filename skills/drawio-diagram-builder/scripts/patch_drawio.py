#!/usr/bin/env python3
"""Surgical ID-targeted inspector and byte-faithful XML patcher for .drawio files.

CLI:
  python patch_drawio.py diagram.drawio --inspect [--json]
  python patch_drawio.py diagram.drawio --ops ops.json [--out out.drawio] [--json]

Untouched cells remain byte-for-byte identical; all mutations are structurally
validated via sanitize_drawio before atomic disk write-back.
"""

from __future__ import annotations

import argparse
import html
import importlib
import importlib.util
import json
import os
import re
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union

SCRIPT_DIR = Path(__file__).resolve().parent


def _load_sanitizer() -> Any:
    try:
        return importlib.import_module("sanitize_drawio")
    except ImportError:
        mod_path = SCRIPT_DIR / "sanitize_drawio.py"
        if not mod_path.is_file():
            return None
        spec = importlib.util.spec_from_file_location("sanitize_drawio", mod_path)
        if spec and spec.loader:
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod
        return None


def _fmt_num(val: float) -> str:
    if abs(val - round(val)) < 1e-6:
        return str(int(round(val)))
    return f"{val:.2f}".rstrip("0").rstrip(".")


def _strip_html(text: str) -> str:
    if not text:
        return ""
    s = re.sub(r"<br\s*/?>", " / ", text, flags=re.IGNORECASE)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


# ---------------------------------------------------------------------------
# Quote-aware surgical XML cell locator (preserves untouched bytes 100%)
# ---------------------------------------------------------------------------

def _scan_open_tag_end(xml_text: str, start: int) -> int:
    """Return index right after the unquoted '>' closing the tag at start."""
    n = len(xml_text)
    i = start + 1
    in_quote: Optional[str] = None
    while i < n:
        ch = xml_text[i]
        if in_quote:
            if ch == in_quote:
                in_quote = None
        else:
            if ch in ('"', "'"):
                in_quote = ch
            elif ch == ">":
                return i + 1
        i += 1
    return n


def _find_cell_span(xml_text: str, cell_id: str) -> Optional[Tuple[int, int, str]]:
    """Locate the exact (start, end, tag_name) byte span for a cell with id=cell_id."""
    id_pat = re.compile(r'\bid=(["\'])' + re.escape(cell_id) + r"\1")
    tag_pat = re.compile(r"<(mxCell|UserObject|object)\b")
    pos = 0
    while True:
        m = tag_pat.search(xml_text, pos)
        if not m:
            return None
        tag_start = m.start()
        tag_name = m.group(1)
        open_end = _scan_open_tag_end(xml_text, tag_start)
        open_tag = xml_text[tag_start:open_end]
        if id_pat.search(open_tag):
            probe = open_tag if open_tag.rstrip().endswith("/>") else open_tag[:-1] + "/>"
            try:
                if ET.fromstring(probe).get("id") != cell_id:
                    pos = open_end
                    continue
            except ET.ParseError:
                pass
            if open_tag.rstrip().endswith("/>"):
                return tag_start, open_end, tag_name
            close_token = f"</{tag_name}>"
            close_idx = xml_text.find(close_token, open_end)
            if close_idx == -1:
                raise ValueError(f"Unclosed <{tag_name} id='{cell_id}'> tag")
            return tag_start, close_idx + len(close_token), tag_name
        pos = open_end


def _line_indent_at(xml_text: str, idx: int) -> str:
    line_start = xml_text.rfind("\n", 0, idx) + 1
    prefix = xml_text[line_start:idx]
    return prefix if prefix.strip() == "" else "        "


def _parse_style(style_str: str) -> List[Tuple[str, Optional[str]]]:
    """Parse a draw.io style string into an ordered list of (key, value_or_None)."""
    items: List[Tuple[str, Optional[str]]] = []
    for part in style_str.split(";"):
        part = part.strip()
        if not part:
            continue
        if "=" in part:
            k, v = part.split("=", 1)
            items.append((k.strip(), v.strip()))
        else:
            items.append((part, None))
    return items


def _merge_style(existing: str, updates: Union[Dict[str, Any], str]) -> str:
    """Merge style key-value updates while preserving existing token ordering."""
    if isinstance(updates, str):
        upd_pairs: Dict[str, Any] = {
            k: ("" if v is None else v) for k, v in _parse_style(updates)
        }
    else:
        upd_pairs = dict(updates)

    ordered = _parse_style(existing)
    keys_seen: Dict[str, int] = {}
    out: List[Tuple[str, Optional[str]]] = []
    for k, v in ordered:
        if k in upd_pairs:
            new_val = upd_pairs[k]
            if new_val is None:
                continue  # Remove key.
            val_str = None if new_val == "" else str(new_val)
            keys_seen[k] = len(out)
            out.append((k, val_str))
        else:
            keys_seen[k] = len(out)
            out.append((k, v))

    for k, new_val in upd_pairs.items():
        if k in keys_seen or new_val is None:
            continue
        val_str = None if new_val == "" else str(new_val)
        out.append((k, val_str))

    return "".join(f"{k};" if v is None else f"{k}={v};" for k, v in out)


def _serialize_element(el: ET.Element, indent: str) -> str:
    """Cleanly serialize a single XML cell element preserving readable indentation."""
    ET.indent(el, space="  ") if hasattr(ET, "indent") else None
    raw = ET.tostring(el, encoding="unicode")
    lines = raw.splitlines()
    if len(lines) <= 1:
        return raw
    return "\n".join([lines[0]] + [indent + ln for ln in lines[1:]])


# ---------------------------------------------------------------------------
# Inspection API
# ---------------------------------------------------------------------------

def inspect_diagram(xml_text: str) -> List[Dict[str, Any]]:
    """Return a compact structured manifest of all cells in the .drawio XML."""
    tree = ET.fromstring(xml_text)
    roots = [tree] if tree.tag == "root" else list(tree.iter("root"))
    records: List[Dict[str, Any]] = []

    for page_idx, root_el in enumerate(roots):
        for child in root_el:
            tag = child.tag
            if tag == "mxCell":
                cid = child.get("id", "")
                cell = child
                label_raw = cell.get("value", "")
            elif tag in ("UserObject", "object"):
                cid = child.get("id", "")
                cell = child.find("mxCell")
                if cell is None:
                    continue
                label_raw = child.get("label", cell.get("value", ""))
            else:
                continue

            if cid in ("0", "1"):
                continue

            is_edge = cell.get("edge") == "1"
            is_vertex = cell.get("vertex") == "1"
            kind = "edge" if is_edge else ("vertex" if is_vertex else "cell")
            rec: Dict[str, Any] = {
                "id": cid,
                "type": kind,
                "parent": cell.get("parent", ""),
                "label": _strip_html(label_raw),
            }
            if len(roots) > 1:
                rec["page"] = page_idx

            geo = cell.find("mxGeometry")
            if is_edge:
                rec["source"] = cell.get("source", "")
                rec["target"] = cell.get("target", "")
                pts: List[List[float]] = []
                if geo is not None:
                    arr = geo.find("Array[@as='points']")
                    if arr is not None:
                        for pt in arr.findall("mxPoint"):
                            if pt.get("x") is not None and pt.get("y") is not None:
                                pts.append([float(pt.get("x", 0)), float(pt.get("y", 0))])
                if pts:
                    rec["points"] = pts
            elif geo is not None:
                rec["geo"] = {
                    "x": float(geo.get("x", 0)),
                    "y": float(geo.get("y", 0)),
                    "w": float(geo.get("width", 0)),
                    "h": float(geo.get("height", 0)),
                }

            records.append(rec)

    return records


def format_inspect_table(records: Sequence[Dict[str, Any]]) -> str:
    """Format cell records as a compact table for fast visual Critic ID lookup."""
    lines: List[str] = [f"Cells: {len(records)}"]
    for rec in records:
        cid = rec["id"]
        kind = rec["type"]
        lbl = rec.get("label", "")
        if len(lbl) > 56:
            lbl = lbl[:53] + "..."
        if kind == "edge":
            src = rec.get("source") or "pt"
            dst = rec.get("target") or "pt"
            pts_str = f" pts={len(rec['points'])}" if rec.get("points") else ""
            lbl_str = f' "{lbl}"' if lbl else ""
            lines.append(f"  [E] {cid:<24} {src} -> {dst}{pts_str}{lbl_str}")
        else:
            g = rec.get("geo")
            if g:
                geo_s = f"({ _fmt_num(g['x']) },{ _fmt_num(g['y']) } { _fmt_num(g['w']) }x{ _fmt_num(g['h']) })"
            else:
                geo_s = "(no-geo)"
            lbl_str = f' "{lbl}"' if lbl else ""
            lines.append(f"  [V] {cid:<24} {geo_s:<24}{lbl_str}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Surgical Patch Engine
# ---------------------------------------------------------------------------

def _build_cell_element(op: Dict[str, Any]) -> ET.Element:
    if op.get("xml"):
        return ET.fromstring(str(op["xml"]).strip())

    cid = str(op["id"])
    is_edge = bool(op.get("edge", False))
    is_vertex = bool(op.get("vertex", not is_edge))
    attrs: Dict[str, str] = {
        "id": cid,
        "value": str(op.get("value", "")),
        "style": str(op.get("style", "")),
        "parent": str(op.get("parent", "1")),
    }
    if is_vertex and not is_edge:
        attrs["vertex"] = "1"
    if is_edge:
        attrs["edge"] = "1"
        if op.get("source"):
            attrs["source"] = str(op["source"])
        if op.get("target"):
            attrs["target"] = str(op["target"])

    cell = ET.Element("mxCell", attrs)
    if is_edge:
        geo = ET.SubElement(cell, "mxGeometry", {"relative": "1", "as": "geometry"})
        pts = op.get("points") or []
        if pts:
            arr = ET.SubElement(geo, "Array", {"as": "points"})
            for pt in pts:
                px, py = (pt["x"], pt["y"]) if isinstance(pt, dict) else (pt[0], pt[1])
                ET.SubElement(arr, "mxPoint", {"x": _fmt_num(float(px)), "y": _fmt_num(float(py))})
    else:
        g_attrs: Dict[str, str] = {}
        for src_k, xml_k in (("x", "x"), ("y", "y"), ("w", "width"), ("width", "width"), ("h", "height"), ("height", "height")):
            if op.get(src_k) is not None:
                g_attrs[xml_k] = _fmt_num(float(op[src_k]))
        g_attrs["as"] = "geometry"
        ET.SubElement(cell, "mxGeometry", g_attrs)
    return cell


def apply_ops(xml_text: str, ops: Sequence[Dict[str, Any]]) -> Tuple[str, List[str]]:
    """Apply a list of surgical patch operations while keeping untouched cells byte-faithful."""
    cur = xml_text
    log: List[str] = []

    for idx, op in enumerate(ops):
        kind = op.get("op")
        if not kind:
            raise ValueError(f"Operation #{idx} missing 'op' field")

        if kind == "add_cell":
            new_el = _build_cell_element(op)
            new_id = new_el.get("id", "")
            if not new_id:
                raise ValueError(f"add_cell #{idx} requires an 'id'")
            if _find_cell_span(cur, new_id) is not None:
                raise ValueError(f"add_cell #{idx}: id='{new_id}' already exists")

            before_id = op.get("before_id")
            after_id = op.get("after_id")
            if before_id:
                span = _find_cell_span(cur, str(before_id))
                if span is None:
                    raise KeyError(f"add_cell #{idx}: before_id='{before_id}' not found")
                indent = _line_indent_at(cur, span[0])
                line_start = cur.rfind("\n", 0, span[0]) + 1
                snippet = indent + _serialize_element(new_el, indent) + "\n"
                cur = cur[:line_start] + snippet + cur[line_start:]
            elif after_id:
                span = _find_cell_span(cur, str(after_id))
                if span is None:
                    raise KeyError(f"add_cell #{idx}: after_id='{after_id}' not found")
                indent = _line_indent_at(cur, span[0])
                snippet = "\n" + indent + _serialize_element(new_el, indent)
                cur = cur[: span[1]] + snippet + cur[span[1] :]
            else:
                close_root = cur.rfind("</root>")
                if close_root == -1:
                    raise ValueError("Missing </root> element in .drawio XML")
                root_indent = _line_indent_at(cur, close_root)
                cell_indent = root_indent + "  "
                line_start = cur.rfind("\n", 0, close_root) + 1
                snippet = cell_indent + _serialize_element(new_el, cell_indent) + "\n"
                cur = cur[:line_start] + snippet + cur[line_start:]

            log.append(f"add_cell id='{new_id}'")
            continue

        target_id = op.get("id")
        if not target_id:
            raise ValueError(f"{kind} #{idx} missing 'id'")
        target_id = str(target_id)
        span = _find_cell_span(cur, target_id)
        if span is None:
            raise KeyError(f"{kind} #{idx}: cell id='{target_id}' not found")
        start, end, tag_name = span

        if kind == "delete_cell":
            if target_id in ("0", "1"):
                raise ValueError(f"Refusing to delete required root cell id='{target_id}'")
            line_start = cur.rfind("\n", 0, start) + 1
            rm_start = line_start if cur[line_start:start].strip() == "" else start
            rm_end = end + 1 if end < len(cur) and cur[end : end + 1] == "\n" else end
            cur = cur[:rm_start] + cur[rm_end:]
            log.append(f"delete_cell id='{target_id}'")
            continue

        indent = _line_indent_at(cur, start)
        el = ET.fromstring(cur[start:end])
        cell_el = el if tag_name == "mxCell" else el.find("mxCell")
        if cell_el is None:
            raise ValueError(f"{kind} #{idx}: wrapper id='{target_id}' has no inner <mxCell>")

        if kind == "update_value":
            val = str(op.get("value", ""))
            if tag_name in ("UserObject", "object") and "label" in el.attrib:
                el.set("label", val)
            else:
                cell_el.set("value", val)
            log.append(f"update_value id='{target_id}'")

        elif kind == "update_style":
            updates = op.get("style")
            if not isinstance(updates, (dict, str)):
                raise ValueError(f"update_style #{idx} requires 'style' dict or string")
            merged = _merge_style(cell_el.get("style", ""), updates)
            cell_el.set("style", merged)
            log.append(f"update_style id='{target_id}'")

        elif kind == "update_geo":
            geo = cell_el.find("mxGeometry")
            if geo is None:
                geo = ET.SubElement(cell_el, "mxGeometry", {"as": "geometry"})
            # Absolute overrides first, then incremental deltas.
            abs_map = (("x", "x"), ("y", "y"), ("w", "width"), ("width", "width"), ("h", "height"), ("height", "height"))
            for src_k, xml_k in abs_map:
                if op.get(src_k) is not None:
                    geo.set(xml_k, _fmt_num(float(op[src_k])))
            delta_map = (("dx", "x"), ("dy", "y"), ("dw", "width"), ("dh", "height"))
            for d_k, xml_k in delta_map:
                if op.get(d_k) is not None:
                    base = float(geo.get(xml_k, 0))
                    geo.set(xml_k, _fmt_num(base + float(op[d_k])))
            log.append(f"update_geo id='{target_id}'")

        elif kind == "set_waypoints":
            pts = op.get("points")
            if not isinstance(pts, list):
                raise ValueError(f"set_waypoints #{idx} requires a 'points' list")
            geo = cell_el.find("mxGeometry")
            if geo is None:
                geo = ET.SubElement(cell_el, "mxGeometry", {"relative": "1", "as": "geometry"})
            old_arr = geo.find("Array[@as='points']")
            if old_arr is not None:
                geo.remove(old_arr)
            if pts:
                arr = ET.SubElement(geo, "Array", {"as": "points"})
                for pt in pts:
                    px, py = (pt["x"], pt["y"]) if isinstance(pt, dict) else (pt[0], pt[1])
                    ET.SubElement(arr, "mxPoint", {"x": _fmt_num(float(px)), "y": _fmt_num(float(py))})
            log.append(f"set_waypoints id='{target_id}' ({len(pts)} pts)")

        else:
            raise ValueError(f"Unsupported op '{kind}' at index {idx}")

        new_snippet = _serialize_element(el, indent)
        cur = cur[:start] + new_snippet + cur[end:]

    return cur, log


def patch_file(
    input_path: Union[str, Path],
    ops: Sequence[Dict[str, Any]],
    out_path: Optional[Union[str, Path]] = None,
) -> Dict[str, Any]:
    """Apply surgical ops to a .drawio file, validate via sanitize_drawio, and write atomically."""
    in_file = Path(input_path)
    dst_file = Path(out_path) if out_path else in_file
    raw = in_file.read_text(encoding="utf-8")

    patched, applied = apply_ops(raw, ops)

    sanitizer = _load_sanitizer()
    fixes: List[str] = []
    errors: List[str] = []
    if sanitizer is not None:
        patched, fixes = sanitizer.sanitize_xml_text(patched)
        errors = sanitizer.validate_structure(patched)
    else:
        try:
            ET.fromstring(patched)
        except ET.ParseError as exc:
            errors = [f"XML parse error: {exc}"]

    if errors:
        raise ValueError("Patched XML failed structural validation: " + "; ".join(errors))

    dst_file.parent.mkdir(parents=True, exist_ok=True)
    tmp_fd, tmp_name = tempfile.mkstemp(
        dir=str(dst_file.parent), prefix=".patch_", suffix=".tmp"
    )
    try:
        with os.fdopen(tmp_fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(patched)
        os.replace(tmp_name, dst_file)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise

    return {
        "file": str(dst_file),
        "ok": True,
        "applied": applied,
        "fixes": fixes,
    }


def _load_ops_arg(ops_arg: str) -> List[Dict[str, Any]]:
    candidate = Path(ops_arg)
    raw = candidate.read_text(encoding="utf-8") if candidate.is_file() else ops_arg
    data = json.loads(raw)
    if isinstance(data, dict) and "ops" in data:
        data = data["ops"]
    if not isinstance(data, list):
        raise ValueError("ops JSON must be a list of operation objects (or {'ops': [...]})")
    return data


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Inspect cell IDs or apply byte-faithful surgical patches to a .drawio file."
    )
    parser.add_argument("file", help="Path to the target .drawio file.")
    parser.add_argument(
        "--inspect",
        action="store_true",
        help="Print a compact listing of cell IDs, labels, coordinates, and connections.",
    )
    parser.add_argument(
        "--ops",
        help="Path to an ops.json file (or inline JSON list) describing patch operations.",
    )
    parser.add_argument(
        "--out",
        help="Optional output path (defaults to atomic in-place overwrite).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON output.",
    )
    args = parser.parse_args(argv)

    if not args.inspect and not args.ops:
        parser.error("Specify --inspect or --ops <ops.json>.")

    try:
        if args.inspect:
            xml_text = Path(args.file).read_text(encoding="utf-8")
            records = inspect_diagram(xml_text)
            if args.json:
                print(json.dumps({"file": args.file, "cells": records}, indent=2))
            else:
                print(format_inspect_table(records))
            return 0

        ops = _load_ops_arg(args.ops)
        res = patch_file(args.file, ops, out_path=args.out)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"[OK] Patched {res['file']} ({len(res['applied'])} ops)")
            for item in res["applied"]:
                print(f"  - {item}")
        return 0
    except Exception as exc:
        if args.json:
            print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
