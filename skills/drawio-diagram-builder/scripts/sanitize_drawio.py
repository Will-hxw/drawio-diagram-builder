#!/usr/bin/env python3
"""Zero-dependency XML sanitizer and zero-false-positive structural validator for .drawio files.

Repairs common LLM-emitted XML defects (markdown fences, stray prose, unescaped
'<' or orphan '&' in attribute values, self-referential root cells, missing
mxCell id="0"/id="1") and validates strict structural invariants only.
"""

from __future__ import annotations

import argparse
import html as _html
import json
import os
import re
import sys
import tempfile
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union

_VALID_ENTITY_RE = re.compile(r"&(?!amp;|lt;|gt;|quot;|apos;|#\d+;|#x[0-9A-Fa-f]+;)")
_MXFILE_RE = re.compile(r"(<mxfile\b.*</mxfile>)", re.DOTALL)
_MXGRAPH_RE = re.compile(r"(<mxGraphModel\b.*</mxGraphModel>)", re.DOTALL)
_ROOT_EMPTY_RE = re.compile(r"<root\s*/>")
_ROOT_OPEN_RE = re.compile(r"(<root\b[^>]*>)")
_CELL1_SELF_PARENT_RE = re.compile(
    r'(<mxCell\b[^>]*\bid=(["\'])1\2[^>]*\bparent=)(["\'])1\3'
)
_CELL1_SELF_PARENT_REV_RE = re.compile(
    r'(<mxCell\b[^>]*\bparent=)(["\'])1\2([^>]*\bid=(["\'])1\4)'
)
_CELL0_SELF_PARENT_RE = re.compile(
    r'(<mxCell\b[^>]*\bid=(["\'])0\2[^>]*?)\s+\bparent=(["\'])0\3'
)
_HTML_TAG_RE = re.compile(r"<\s*/?\s*(?:b|i|u|sub|sup|br|font|span|div)\b", re.IGNORECASE)
_SVG_URI_RE = re.compile(r"data:image/svg\+xml,([^;\"'\s]+)")
_SVG_TEXT_TAG_RE = re.compile(r"<\s*text\b", re.IGNORECASE)


def _ensure_html_style(xml_text: str) -> Tuple[str, int]:
    """Auto-inject html=1; into style when an mxCell value contains HTML formatting tags."""
    fixed = 0
    cell_re = re.compile(r"<mxCell\b[^>]*>", re.DOTALL)
    val_re = re.compile(r'\bvalue=(["\'])(.*?)\1', re.DOTALL)
    sty_re = re.compile(r'(\bstyle=(["\']))(.*?)(\2)', re.DOTALL)

    def _patch_cell(m: re.Match) -> str:
        nonlocal fixed
        tag = m.group(0)
        vm = val_re.search(tag)
        if not vm:
            return tag
        raw_val = _html.unescape(vm.group(2))
        if not _HTML_TAG_RE.search(raw_val):
            return tag
        sm = sty_re.search(tag)
        if not sm:
            return tag
        style_val = sm.group(3)
        if re.search(r"(?:^|;)html=1(?:;|$)", style_val):
            return tag
        fixed += 1
        sep = "" if (not style_val or style_val.endswith(";")) else ";"
        new_style = f"{style_val}{sep}html=1;"
        return tag[: sm.start(3)] + new_style + tag[sm.end(3) :]

    return cell_re.sub(_patch_cell, xml_text), fixed


def count_embedded_svg_text(xml_text: str) -> int:
    """Return number of embedded data:image/svg+xml payloads containing non-editable <text> tags."""
    hits = 0
    for m in _SVG_URI_RE.finditer(xml_text):
        try:
            decoded = urllib.parse.unquote(m.group(1))
        except Exception:
            decoded = m.group(1)
        if _SVG_TEXT_TAG_RE.search(decoded):
            hits += 1
    return hits


def _repair_attribute_values(xml_text: str) -> Tuple[str, int, int]:
    """Escape bare '<' and orphan '&' strictly inside XML attribute values."""
    out: List[str] = []
    n = len(xml_text)
    i = 0
    lt_fixed = 0
    amp_fixed = 0

    while i < n:
        if xml_text.startswith("<!--", i):
            end = xml_text.find("-->", i + 4)
            end = n if end == -1 else end + 3
            out.append(xml_text[i:end])
            i = end
            continue
        if xml_text.startswith("<![CDATA[", i):
            end = xml_text.find("]]>", i + 9)
            end = n if end == -1 else end + 3
            out.append(xml_text[i:end])
            i = end
            continue
        if xml_text.startswith("<?", i):
            end = xml_text.find("?>", i + 2)
            end = n if end == -1 else end + 2
            out.append(xml_text[i:end])
            i = end
            continue

        ch = xml_text[i]
        if ch == "<" and i + 1 < n and (xml_text[i + 1].isalpha() or xml_text[i + 1] == "_"):
            # Scan inside opening or self-closing tag.
            out.append(ch)
            i += 1
            while i < n:
                c = xml_text[i]
                if c in ('"', "'"):
                    quote = c
                    out.append(quote)
                    i += 1
                    val_start = i
                    while i < n and xml_text[i] != quote:
                        i += 1
                    raw_val = xml_text[val_start:i]
                    fixed_val = raw_val
                    if "<" in fixed_val:
                        lt_fixed += fixed_val.count("<")
                        fixed_val = fixed_val.replace("<", "&lt;")
                    new_val, n_amp = _VALID_ENTITY_RE.subn("&amp;", fixed_val)
                    if n_amp:
                        amp_fixed += n_amp
                        fixed_val = new_val
                    out.append(fixed_val)
                    if i < n:
                        out.append(quote)
                        i += 1
                elif c == ">":
                    out.append(c)
                    i += 1
                    break
                else:
                    out.append(c)
                    i += 1
        else:
            out.append(ch)
            i += 1

    return "".join(out), lt_fixed, amp_fixed


def _ensure_root_cells(xml_text: str) -> Tuple[str, List[str]]:
    """Ensure every <root> contains mxCell id='0' and mxCell id='1' parent='0'."""
    fixes: List[str] = []

    if _ROOT_EMPTY_RE.search(xml_text):
        xml_text = _ROOT_EMPTY_RE.sub(
            '<root><mxCell id="0"/><mxCell id="1" parent="0"/></root>', xml_text
        )
        fixes.append("expanded empty <root/> with mxCell id='0' and id='1'")

    new_text, n1 = _CELL1_SELF_PARENT_RE.subn(r"\g<1>\g<3>0\g<3>", xml_text)
    new_text, n2 = _CELL1_SELF_PARENT_REV_RE.subn(r"\g<1>\g<2>0\g<2>\g<3>", new_text)
    if n1 + n2:
        xml_text = new_text
        fixes.append("fixed self-referential mxCell id='1' parent='1' -> parent='0'")

    new_text, n0 = _CELL0_SELF_PARENT_RE.subn(r"\g<1>", xml_text)
    if n0:
        xml_text = new_text
        fixes.append("removed self-referential parent='0' from mxCell id='0'")

    # Inspect parsed XML to insert missing root cells cleanly without reformatting.
    try:
        tree = ET.fromstring(xml_text)
    except ET.ParseError:
        return xml_text, fixes

    roots = [tree] if tree.tag == "root" else list(tree.iter("root"))
    if not roots:
        return xml_text, fixes

    missing_specs: List[Tuple[bool, bool, bool]] = []
    for root_el in roots:
        has_0 = False
        has_1 = False
        cell1_missing_parent = False
        for child in root_el:
            cid = child.get("id")
            if child.tag == "mxCell" and cid == "0":
                has_0 = True
            elif child.tag == "mxCell" and cid == "1":
                has_1 = True
                if not child.get("parent"):
                    cell1_missing_parent = True
        missing_specs.append((not has_0, not has_1, cell1_missing_parent))

    if not any(any(spec) for spec in missing_specs):
        return xml_text, fixes

    idx = 0

    def _inject_root(match: re.Match) -> str:
        nonlocal idx
        open_tag = match.group(1)
        if idx >= len(missing_specs):
            return open_tag
        need_0, need_1, _ = missing_specs[idx]
        idx += 1
        parts = [open_tag]
        if need_0:
            parts.append('\n        <mxCell id="0"/>')
            fixes.append('inserted missing <mxCell id="0"/>')
        if need_0 and need_1:
            parts.append('\n        <mxCell id="1" parent="0"/>')
            fixes.append('inserted missing <mxCell id="1" parent="0"/>')
        return "".join(parts)

    xml_text = _ROOT_OPEN_RE.sub(_inject_root, xml_text)

    # When id="0" already existed but id="1" was missing, insert id="1" right after id="0".
    idx_1 = 0
    if any((not spec[0] and spec[1]) for spec in missing_specs):
        def _inject_after_0(match: re.Match) -> str:
            nonlocal idx_1
            tag_str = match.group(0)
            if idx_1 < len(missing_specs):
                need_0, need_1, _ = missing_specs[idx_1]
                idx_1 += 1
                if not need_0 and need_1:
                    fixes.append('inserted missing <mxCell id="1" parent="0"/>')
                    return tag_str + '\n        <mxCell id="1" parent="0"/>'
            return tag_str

        xml_text = re.sub(
            r'<mxCell\b[^>]*\bid=(["\'])0\1[^>]*(?:/>|>\s*</mxCell>)',
            _inject_after_0,
            xml_text,
        )

    if any(spec[2] for spec in missing_specs):
        xml_text = re.sub(
            r'(<mxCell\b(?![^>]*\bparent=)[^>]*\bid=(["\'])1\2)([^>]*?)(/?)>',
            r'\g<1> parent="0"\g<3>\g<4>>',
            xml_text,
        )
        fixes.append("added missing parent='0' on <mxCell id='1'>")

    return xml_text, fixes


def sanitize_xml_text(raw: str) -> Tuple[str, List[str]]:
    """Sanitize raw .drawio XML text and return (cleaned_xml, list_of_fixes)."""
    fixes: List[str] = []
    text = raw
    if text.startswith("\ufeff"):
        text = text.lstrip("\ufeff")
        fixes.append("stripped UTF-8 BOM")

    stripped = text.strip()
    xml_decl = ""
    decl_match = re.match(r"^(<\?xml\b[^?]*\?>)\s*", stripped)
    if decl_match:
        xml_decl = decl_match.group(1) + "\n"

    m_file = _MXFILE_RE.search(stripped)
    m_graph = _MXGRAPH_RE.search(stripped) if not m_file else None
    extracted = m_file.group(1) if m_file else (m_graph.group(1) if m_graph else None)

    if extracted is not None:
        candidate = (xml_decl + extracted) if xml_decl and not extracted.startswith("<?xml") else extracted
        if candidate != stripped:
            text = candidate
            fixes.append("stripped markdown fences or surrounding prose")
        else:
            text = stripped
    else:
        text = stripped

    text, lt_fixed, amp_fixed = _repair_attribute_values(text)
    if lt_fixed:
        fixes.append(f"escaped {lt_fixed} bare '<' in attribute values")
    if amp_fixed:
        fixes.append(f"escaped {amp_fixed} orphan '&' in attribute values")

    text, root_fixes = _ensure_root_cells(text)
    fixes.extend(root_fixes)

    text, html_fixed = _ensure_html_style(text)
    if html_fixed:
        fixes.append(f"added missing html=1 on {html_fixed} HTML-formatted mxCell(s)")

    return text, fixes


def validate_structure(xml_text: str) -> List[str]:
    """Validate strictly zero-false-positive draw.io XML structural invariants."""
    errors: List[str] = []
    try:
        tree = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        return [f"XML parse error: {exc}"]

    roots = [tree] if tree.tag == "root" else list(tree.iter("root"))
    if not roots:
        # Compressed <diagram> payload without expanded <mxGraphModel> is valid draw.io.
        diagrams = list(tree.iter("diagram"))
        if diagrams and all((d.text or "").strip() for d in diagrams):
            return []
        return ["Missing <root> element in draw.io XML"]

    for page_idx, root_el in enumerate(roots):
        prefix = f"page[{page_idx}]: " if len(roots) > 1 else ""
        seen_ids: Dict[str, int] = {}
        cells_to_check: List[Tuple[Optional[str], ET.Element]] = []

        for child in root_el:
            tag = child.tag
            if tag == "mxCell":
                cid = child.get("id")
                if cid is not None:
                    seen_ids[cid] = seen_ids.get(cid, 0) + 1
                    if seen_ids[cid] == 2:
                        errors.append(f"{prefix}duplicate mxCell id='{cid}'")
                cells_to_check.append((cid, child))
            elif tag in ("UserObject", "object"):
                cid = child.get("id")
                if cid is not None:
                    seen_ids[cid] = seen_ids.get(cid, 0) + 1
                    if seen_ids[cid] == 2:
                        errors.append(f"{prefix}duplicate object id='{cid}'")
                inner = child.find("mxCell")
                if inner is not None:
                    inner_id = inner.get("id") or cid
                    cells_to_check.append((inner_id, inner))

        if "0" not in seen_ids:
            errors.append(f"{prefix}missing root <mxCell id='0'/>")
        if "1" not in seen_ids:
            errors.append(f"{prefix}missing default layer <mxCell id='1' parent='0'/>")

        id_set = set(seen_ids.keys())
        for cid, cell in cells_to_check:
            label = f"id='{cid}'" if cid is not None else "anonymous mxCell"
            for attr in ("parent", "source", "target"):
                ref = cell.get(attr)
                if not ref:
                    continue
                if attr == "parent" and cid is not None and ref == cid:
                    errors.append(f"{prefix}{label} has self-referential parent='{ref}'")
                elif ref not in id_set:
                    errors.append(f"{prefix}{label} has dangling {attr}='{ref}'")

    return errors


def sanitize_file(path: Union[str, Path], in_place: bool = False) -> Dict[str, Any]:
    """Read, sanitize, validate, and optionally atomically overwrite a .drawio file."""
    file_path = Path(path)
    raw = file_path.read_text(encoding="utf-8")
    cleaned, fixes = sanitize_xml_text(raw)
    errors = validate_structure(cleaned)
    changed = cleaned != raw

    if in_place and changed and not errors:
        tmp_fd, tmp_name = tempfile.mkstemp(
            dir=str(file_path.parent), prefix=".sanitize_", suffix=".tmp"
        )
        try:
            with os.fdopen(tmp_fd, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(cleaned)
            os.replace(tmp_name, file_path)
        except Exception:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)
            raise

    return {
        "file": str(file_path),
        "ok": len(errors) == 0,
        "changed": changed,
        "fixes": fixes,
        "errors": errors,
        "xml": cleaned,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Sanitize and structurally validate a .drawio XML file."
    )
    parser.add_argument("file", help="Path to the .drawio file.")
    parser.add_argument(
        "--in-place",
        action="store_true",
        help="Atomically overwrite the file if repairs were made and XML is valid.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON summary.",
    )
    args = parser.parse_args(argv)

    try:
        res = sanitize_file(args.file, in_place=args.in_place)
    except OSError as exc:
        if args.json:
            print(json.dumps({"ok": False, "errors": [str(exc)], "fixes": []}, indent=2))
        else:
            print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        payload = {k: v for k, v in res.items() if k != "xml"}
        print(json.dumps(payload, indent=2))
    else:
        status = "OK" if res["ok"] else "INVALID"
        print(f"[{status}] {res['file']} (changed={res['changed']}, fixes={len(res['fixes'])}, errors={len(res['errors'])})")
        for fix in res["fixes"]:
            print(f"  fix: {fix}")
        for err in res["errors"]:
            print(f"  err: {err}", file=sys.stderr)

    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
