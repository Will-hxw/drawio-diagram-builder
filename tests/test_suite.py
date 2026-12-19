#!/usr/bin/env python3
"""Comprehensive zero-dependency test suite for drawio-diagram-builder v2.11.0.

Uses Python 3.8+ standard library unittest only; runs all temporary artifacts in
isolated temp directories with zero workspace side effects.
"""

from __future__ import annotations

import base64
import copy
import http.server
import io
import json
import os
import re
import socketserver
import struct
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
import unittest
import urllib.parse
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path
from typing import Optional

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "drawio-diagram-builder"
SCRIPTS_DIR = SKILL_DIR / "scripts"
ICONS_DIR = SKILL_DIR / "assets" / "icons"
EXEMPLARS_DIR = SKILL_DIR / "assets" / "exemplars"
REFS_DIR = SKILL_DIR / "references"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import drawio_kit  # noqa: E402
import patch_drawio  # noqa: E402
import preview_drawio  # noqa: E402
import render_drawio  # noqa: E402
import sanitize_drawio  # noqa: E402
import sync_skill  # noqa: E402

_CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def _make_minimal_png(width: int, height: int, rgb: tuple[int, int, int] = (37, 99, 235)) -> bytes:
    """Construct a valid solid-color PNG using pure Python stdlib (zero Pillow)."""
    def _chunk(ctype: bytes, payload: bytes) -> bytes:
        crc = zlib.crc32(ctype + payload) & 0xFFFFFFFF
        return struct.pack(">I", len(payload)) + ctype + payload + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    row = b"\x00" + bytes(rgb) * width
    raw = row * height
    return (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", ihdr)
        + _chunk(b"IDAT", zlib.compress(raw, level=1))
        + _chunk(b"IEND", b"")
    )


def _count_embedded_svg_text(xml_str: str) -> int:
    """Count embedded data:image/svg+xml cells containing font-dependent <text> elements."""
    root = ET.fromstring(xml_str)
    bad = 0
    for cell in root.findall(".//mxCell"):
        st = cell.attrib.get("style", "")
        m = re.search(r"image=data:image/svg\+xml(;base64)?,([^;]+)", st)
        if not m:
            continue
        is_b64, payload = bool(m.group(1)), m.group(2)
        if is_b64:
            svg = base64.b64decode(payload).decode("utf-8", errors="ignore")
        else:
            svg = urllib.parse.unquote(payload)
        if "<text" in svg.lower():
            bad += 1
    return bad


def _extract_frontmatter_version(skill_md: str) -> Optional[str]:
    m = re.match(r"^---\s*\n([\s\S]*?)\n---", skill_md)
    if not m:
        return None
    fm = m.group(1)
    vm = re.search(r'^\s*version:\s*["\']?([0-9]+\.[0-9]+\.[0-9]+)["\']?\s*$', fm, re.MULTILINE)
    return vm.group(1) if vm else None


# ---------------------------------------------------------------------------
# Test 1: Skill Packaging & Progressive Disclosure Budget
# ---------------------------------------------------------------------------

class TestPackagingAndBudget(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        required = [
            SKILL_DIR / "SKILL.md",
            SKILL_DIR / "VERSION",
            SKILL_DIR / "skill-meta.json",
            SKILL_DIR / "agents" / "openai.yaml",
            EXEMPLARS_DIR / "manifest.json",
            REFS_DIR / "ccfa-visual-grammar.md",
            REFS_DIR / "component-design-vocabulary.md",
            REFS_DIR / "drawio-kit-api.md",
            REFS_DIR / "intake-and-assets.md",
            REFS_DIR / "visual-critic-harness.md",
            SCRIPTS_DIR / "drawio_kit.py",
            SCRIPTS_DIR / "sanitize_drawio.py",
            SCRIPTS_DIR / "patch_drawio.py",
            SCRIPTS_DIR / "render_drawio.py",
            SCRIPTS_DIR / "sync_skill.py",
            SCRIPTS_DIR / "preview_drawio.py",
        ]
        for path in required:
            self.assertTrue(path.is_file(), f"Missing required skill file: {path}")

    def test_four_way_version_parity(self) -> None:
        v_file = (SKILL_DIR / "VERSION").read_text(encoding="utf-8").strip()
        meta = json.loads((SKILL_DIR / "skill-meta.json").read_text(encoding="utf-8"))
        v_meta = str(meta.get("version", "")).strip()
        v_fm = _extract_frontmatter_version((SKILL_DIR / "SKILL.md").read_text(encoding="utf-8"))
        ex_manifest = json.loads((EXEMPLARS_DIR / "manifest.json").read_text(encoding="utf-8"))
        v_ex = str(ex_manifest.get("version", "")).strip()
        self.assertRegex(v_file, r"^\d+\.\d+\.\d+$")
        self.assertEqual(v_file, "2.11.0", f"Expected VERSION == 2.11.0, got {v_file}")
        self.assertEqual(v_file, v_meta, "VERSION and skill-meta.json version mismatch")
        self.assertEqual(v_file, v_fm, "VERSION and SKILL.md frontmatter metadata.version mismatch")
        self.assertEqual(v_file, v_ex, "VERSION and assets/exemplars/manifest.json version mismatch")

    def test_skill_md_progressive_disclosure_budget(self) -> None:
        text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        lines = text.splitlines()
        self.assertLessEqual(len(lines), 320, f"SKILL.md too long: {len(lines)} lines (>320)")
        self.assertLessEqual(len(text), 24_000, f"SKILL.md too large: {len(text)} chars (>24000)")

    def test_skill_artifacts_strictly_english(self) -> None:
        text_exts = {".txt", ".json", ".md", ".py", ".svg", ".yaml", ".yml"}
        files_to_check = sorted(
            p
            for p in SKILL_DIR.rglob("*")
            if p.is_file()
            and "__pycache__" not in p.parts
            and (p.suffix.lower() in text_exts or p.name == "VERSION")
        )
        self.assertGreaterEqual(
            len(files_to_check),
            110,
            f"Expected >= 110 text/json/md/py/svg/yaml files under {SKILL_DIR}, found {len(files_to_check)}",
        )
        for path in files_to_check:
            content = path.read_text(encoding="utf-8")
            match = _CJK_RE.search(content)
            self.assertIsNone(match, f"Unexpected CJK character in English skill file: {path}")

    def test_ci_workflow_avoids_eol_python_39(self) -> None:
        ci_path = ROOT / ".github" / "workflows" / "ci.yml"
        self.assertTrue(ci_path.is_file(), f"Missing CI workflow: {ci_path}")
        content = ci_path.read_text(encoding="utf-8")
        self.assertNotRegex(
            content,
            r'python-version\s*:.*["\']3\.9["\']',
            "CI workflow must not target EOL Python 3.9",
        )
        self.assertNotIn("3.9", content, "Unexpected Python 3.9 reference in .github/workflows/ci.yml")
        self.assertIn("3.10", content, "CI workflow should test Python 3.10")
        self.assertIn("3.12", content, "CI workflow should test Python 3.12")
        self.assertIn("fail-fast: false", content, "CI workflow strategy should set fail-fast: false")
        self.assertIn("actions/checkout@v7", content, "CI workflow should use actions/checkout@v7")
        self.assertIn("actions/setup-python@v7", content, "CI workflow should use actions/setup-python@v7")

    def test_no_legacy_duplicate_directories(self) -> None:
        forbidden = [
            ROOT / "picture",
            ROOT / "skills-cn",
            ROOT / ".codegraph",
            ROOT / "assets" / "icons",
            ROOT / "assets" / "reference-images",
        ]
        for path in forbidden:
            self.assertFalse(path.exists(), f"Legacy redundant directory should not exist: {path}")


# ---------------------------------------------------------------------------
# Test 2: 100 Academic & AI/ML Brand SVG Micro-Icons & Brand Logo Integrity
# ---------------------------------------------------------------------------

class TestIconsAndBrandLogo(unittest.TestCase):
    def test_100_academic_icons_manifest_svg_quality_and_doc_parity(self) -> None:
        manifest_path = ICONS_DIR / "manifest.json"
        self.assertTrue(manifest_path.is_file(), "Missing icons manifest.json")
        manifest_raw = manifest_path.read_text(encoding="utf-8")
        self.assertIsNone(_CJK_RE.search(manifest_raw), "Unexpected CJK character in icons manifest.json")
        manifest = json.loads(manifest_raw)
        icons = manifest.get("icons", [])
        self.assertEqual(manifest.get("version"), "2.3.0")
        self.assertEqual(manifest.get("count"), 100)
        self.assertEqual(len(icons), 100)

        intake_doc = (REFS_DIR / "intake-and-assets.md").read_text(encoding="utf-8")
        seen_ids = set()
        expected_files = set()
        for entry in icons:
            icon_id = entry["id"]
            self.assertNotIn(icon_id, seen_ids, f"Duplicate icon id: {icon_id}")
            seen_ids.add(icon_id)
            self.assertIn(f"`{icon_id}`", intake_doc, f"Icon '{icon_id}' missing from intake-and-assets.md")

            fname = entry.get("file", f"{icon_id}.svg")
            expected_files.add(fname)
            svg_path = ICONS_DIR / fname
            self.assertTrue(svg_path.is_file(), f"Missing SVG file: {svg_path}")
            size = svg_path.stat().st_size
            self.assertLess(size, 1536, f"Icon SVG exceeds 1536B limit: {fname} ({size} B)")

            raw = svg_path.read_text(encoding="utf-8")
            self.assertIsNone(_CJK_RE.search(raw), f"Unexpected CJK character in {fname}")
            scrubbed = raw.lower().replace("http://www.w3.org/2000/svg", "")
            self.assertNotIn("http://", scrubbed, f"External URL in {fname}")
            self.assertNotIn("https://", scrubbed, f"External URL in {fname}")
            self.assertNotIn("<image", raw.lower(), f"Embedded raster <image> in {fname}")
            self.assertNotIn("<text", raw.lower(), f"Font-dependent <text> in {fname}")
            self.assertRegex(
                raw,
                r'data-tint=(["\'])(?:fill|stroke|both)\1',
                f"Missing data-tint attribute in {fname}",
            )

            root = ET.fromstring(raw)
            self.assertTrue(root.tag.endswith("svg"), f"Root tag is not <svg> in {fname}")
            self.assertEqual(root.attrib.get("viewBox"), "0 0 24 24", f"Wrong viewBox in {fname}")

        # Verify all 7 official AI/ML brand icons + v2.6.0 additions + key earlier icons
        expected_brands = {
            "brand-qwen",
            "brand-deepseek",
            "brand-claude",
            "brand-openai",
            "brand-gemini",
            "brand-pytorch",
            "brand-hf",
        }
        actual_brands = {i for i in seen_ids if i.startswith("brand-")}
        self.assertEqual(actual_brands, expected_brands, f"Brand icon set mismatch: {sorted(actual_brands)}")

        expected_v260_icons = (
            "robot-humanoid",
            "robot-mobile",
            "camera-frustum",
            "mesh-3d",
            "lidar-beam",
            "trophy-reward",
            "teacher-cap",
            "thought-bubble",
            "hierarchy-tree",
            "zoom-lens",
        )
        for v260_id in expected_v260_icons:
            self.assertIn(v260_id, seen_ids, f"Missing v2.6.0 icon: {v260_id}")

        for new_id in (
            *sorted(expected_brands),
            *expected_v260_icons,
            "wave-signal",
            "code-diff",
            "reward-ribbon",
            "llm-spark",
            "doc-search",
            "book-bulb",
            "op-star",
            "dataset-stack",
            "op-sub",
            "op-hadamard",
            "op-sigmoid",
            "bowtie-adapter",
            "reward-trophy",
            "salient-star",
            "graduation-cap",
            "kv-paged",
            "rdma-link",
        ):
            self.assertIn(new_id, seen_ids, f"Missing expected icon: {new_id}")

        actual_files = {p.name for p in ICONS_DIR.glob("*.svg")}
        self.assertEqual(actual_files, expected_files, "Disk SVG files do not match manifest.json")

    def test_icon_native_multitone_and_selective_data_tint(self) -> None:
        d = drawio_kit.Diagram(width=400, height=200, profile="vivid_academic")
        d.icon("ic_native", "trainable-flame", 20, 20, size=24)
        d.icon("ic_tinted", "trainable-flame", 80, 20, size=24, color="#1D4ED8")
        xml_str = d.to_xml()
        root = ET.fromstring(xml_str)
        cells = {c.attrib["id"]: c.attrib.get("style", "") for c in root.findall(".//mxCell") if "id" in c.attrib}
        native_svg = urllib.parse.unquote(cells["ic_native"])
        tinted_svg = urllib.parse.unquote(cells["ic_tinted"])
        self.assertNotIn("#1D4ED8", native_svg)
        self.assertIn("#1D4ED8", tinted_svg)

    def test_brand_logo_svg(self) -> None:
        logo_path = ROOT / "assets" / "brand" / "logo.svg"
        self.assertTrue(logo_path.is_file(), "Missing assets/brand/logo.svg")
        raw = logo_path.read_text(encoding="utf-8")
        self.assertLess(len(raw.encode("utf-8")), 4096)
        root = ET.fromstring(raw)
        self.assertTrue(root.tag.endswith("svg"))
        self.assertEqual(root.attrib.get("viewBox"), "0 0 128 128")


# ---------------------------------------------------------------------------
# Test 3: sanitize_drawio.py Zero-False-Positive & Auto-Heal
# ---------------------------------------------------------------------------

class TestSanitizeDrawio(unittest.TestCase):
    def test_auto_heal_fences_entities_and_self_parent(self) -> None:
        broken = """Here is your diagram:
```xml
<mxfile><diagram id="p1"><mxGraphModel pageWidth="600" pageHeight="300"><root>
  <mxCell id="0"/>
  <mxCell id="1" parent="1"/>
  <mxCell id="a" value="R&D <fast> &amp; safe" style="rounded=1;html=1;" vertex="1" parent="1">
    <mxGeometry x="20" y="20" width="120" height="50" as="geometry"/>
  </mxCell>
</root></mxGraphModel></diagram></mxfile>
```
Hope this helps!"""
        clean, fixes = sanitize_drawio.sanitize_xml_text(broken)
        self.assertGreaterEqual(len(fixes), 3)
        self.assertEqual(sanitize_drawio.validate_structure(clean), [])
        root = ET.fromstring(clean)
        cell1 = root.find(".//mxCell[@id='1']")
        self.assertIsNotNone(cell1)
        self.assertEqual(cell1.attrib.get("parent"), "0")

    def test_auto_heal_missing_html_style_and_svg_text_detection(self) -> None:
        missing_html = """<mxfile><diagram id="p1"><mxGraphModel><root>
          <mxCell id="0"/><mxCell id="1" parent="0"/>
          <mxCell id="op" value="&lt;b&gt;+&lt;/b&gt;" style="ellipse;fillColor=#CCFBF1;" vertex="1" parent="1">
            <mxGeometry x="10" y="10" width="32" height="32" as="geometry"/>
          </mxCell>
          <mxCell id="plain" value="Plain Text" style="rounded=0;fillColor=#FFFFFF;" vertex="1" parent="1">
            <mxGeometry x="60" y="10" width="80" height="32" as="geometry"/>
          </mxCell>
        </root></mxGraphModel></diagram></mxfile>"""
        clean, fixes = sanitize_drawio.sanitize_xml_text(missing_html)
        self.assertTrue(any("html=1" in f for f in fixes), f"Expected html=1 fix, got {fixes}")
        root = ET.fromstring(clean)
        self.assertIn("html=1;", root.find(".//mxCell[@id='op']").attrib.get("style", ""))
        self.assertNotIn("html=1", root.find(".//mxCell[@id='plain']").attrib.get("style", ""))
        self.assertEqual(
            sanitize_drawio.count_embedded_svg_text(
                "shape=image;image=data:image/svg+xml,%3Csvg%3E%3Ctext%3Ebad%3C/text%3E%3C/svg%3E;"
            ),
            1,
        )
        self.assertEqual(
            sanitize_drawio.count_embedded_svg_text(
                "shape=image;image=data:image/svg+xml,%3Csvg%3E%3Crect/%3E%3C/svg%3E;"
            ),
            0,
        )

    def test_structural_errors_detected(self) -> None:
        bad = """<mxfile><diagram id="bad"><mxGraphModel><root>
          <mxCell id="0"/><mxCell id="1" parent="0"/>
          <mxCell id="dup" value="A" vertex="1" parent="1"><mxGeometry x="0" y="0" width="80" height="40" as="geometry"/></mxCell>
          <mxCell id="dup" value="B" vertex="1" parent="missing_parent"><mxGeometry x="90" y="0" width="80" height="40" as="geometry"/></mxCell>
          <mxCell id="e1" value="" edge="1" parent="1" source="dup" target="missing_tgt"><mxGeometry relative="1" as="geometry"/></mxCell>
        </root></mxGraphModel></diagram></mxfile>"""
        errors = sanitize_drawio.validate_structure(bad)
        joined = "\n".join(errors).lower()
        self.assertIn("duplicate", joined)
        self.assertIn("missing_parent", joined)
        self.assertIn("missing_tgt", joined)

    def test_zero_false_positives_on_layered_manual_routing(self) -> None:
        layered = """<mxfile><diagram id="ok"><mxGraphModel pageWidth="1200" pageHeight="600"><root>
          <mxCell id="0"/><mxCell id="1" parent="0"/>
          <mxCell id="bg" value="" style="fillColor=#FFFFFF;strokeColor=none;" vertex="1" parent="1">
            <mxGeometry x="0" y="0" width="1200" height="600" as="geometry"/>
          </mxCell>
          <mxCell id="card" value="" style="rounded=1;fillColor=#F0F7FF;strokeColor=#6C8EBF;" vertex="1" parent="1">
            <mxGeometry x="40" y="40" width="300" height="160" as="geometry"/>
          </mxCell>
          <mxCell id="overlay_txt" value="Overlay Label" style="text;html=1;strokeColor=none;fillColor=none;" vertex="1" parent="1">
            <mxGeometry x="60" y="60" width="140" height="30" as="geometry"/>
          </mxCell>
          <mxCell id="manual_edge" value="" style="endArrow=classic;html=1;" edge="1" parent="1">
            <mxGeometry relative="1" as="geometry">
              <mxPoint x="340" y="120" as="sourcePoint"/>
              <mxPoint x="500" y="120" as="targetPoint"/>
            </mxGeometry>
          </mxCell>
        </root></mxGraphModel></diagram></mxfile>"""
        self.assertEqual(sanitize_drawio.validate_structure(layered), [])


# ---------------------------------------------------------------------------
# Test 4: drawio_kit.py — 8 Starter Seeds + 6 Aliases + Composable Overrides
#         + OKABE_ITO_PALETTE + Surface Options + All 27 Primitives
# ---------------------------------------------------------------------------

class TestDrawioKit(unittest.TestCase):
    def test_5_canonical_profiles_and_6_legacy_aliases(self) -> None:
        expected_canonical = (
            "vivid_academic",
            "classic_serif_sharp",
            "editorial_warm",
            "clean_modern",
            "crisp_systems",
        )
        expected_aliases = {
            "ccf_precision": "vivid_academic",
            "editorial_pipeline": "editorial_warm",
            "swiss_math": "classic_serif_sharp",
            "morandi_contrast": "clean_modern",
            "embodied_hybrid": "clean_modern",
            "modern_systems": "crisp_systems",
        }
        self.assertEqual(tuple(drawio_kit.CANONICAL_PROFILES), expected_canonical)
        self.assertEqual(dict(drawio_kit.LEGACY_PROFILE_ALIASES), expected_aliases)

        for prof in expected_canonical:
            self.assertIn(prof, drawio_kit.PROFILES)
            cfg = drawio_kit.PROFILES[prof]
            self.assertEqual(cfg["math_font"], "Times New Roman")
            self.assertEqual(cfg["edge_label_bg"], "none")
            self.assertIn("backing_colors", cfg)
            self.assertGreaterEqual(cfg["font_scale"]["L1_panel"], 18)

        # Verify real stylistic differentiation (no all-Inter Tailwind monotony)
        self.assertEqual(drawio_kit.PROFILES["vivid_academic"]["font_family"], "Arial")
        self.assertEqual(drawio_kit.PROFILES["vivid_academic"]["edge_color"], "#000000")
        self.assertEqual(drawio_kit.PROFILES["classic_serif_sharp"]["font_family"], "Times New Roman")
        self.assertEqual(drawio_kit.PROFILES["classic_serif_sharp"]["corner_mode"], "sharp")
        self.assertEqual(drawio_kit.PROFILES["classic_serif_sharp"]["arc_size"], 0)
        self.assertEqual(drawio_kit.PROFILES["editorial_warm"]["font_family"], "Comic Sans MS")
        self.assertEqual(drawio_kit.PROFILES["clean_modern"]["font_family"], "Helvetica, Arial")
        self.assertEqual(drawio_kit.PROFILES["clean_modern"]["arc_size"], 18)
        self.assertEqual(drawio_kit.PROFILES["crisp_systems"]["roles"]["primary"]["fill"], "#C0E7B8")
        self.assertEqual(drawio_kit.PROFILES["crisp_systems"]["edge_color"], "#000000")

        # Verify all 6 legacy aliases resolve cleanly to their canonical profiles
        for legacy, canonical in expected_aliases.items():
            self.assertIn(legacy, drawio_kit.PROFILES)
            d = drawio_kit.Diagram(profile=legacy)
            self.assertEqual(d.requested_profile, legacy)
            self.assertEqual(d.profile_name, canonical)
            self.assertEqual(d.profile, drawio_kit.PROFILES[canonical])

    def test_times_new_roman_math_label(self) -> None:
        m = drawio_kit.math_label(
            r"\mathscr{L}_{fine} = \min \dfrac{\mathbf{v}_i^{coar} + \boldsymbol{q}_t}{\sqrt{d}} + \bar{\mathbf{v}} \in \mathbb{R}^{T \times D_h}",
            color="#000000",
            size=14,
        )
        self.assertTrue(m.startswith('<font face="Times New Roman"'))
        self.assertIn('color="#000000"', m)
        self.assertIn('style="font-size:14px;"', m)
        self.assertIn("\u2112", m)          # script L
        self.assertIn("\u211d", m)          # blackboard R
        self.assertIn("<b>v</b>", m)        # upright bold vector from \mathbf
        self.assertIn("<b><i>q</i></b>", m) # bold italic from \boldsymbol
        self.assertIn("min", m)             # upright operator \min
        self.assertIn("border-bottom:1px solid currentColor", m)  # stacked \dfrac
        self.assertIn("text-decoration:overline;", m)             # \bar overline
        self.assertIn("<sub>", m)
        self.assertIn("<sup>", m)
        self.assertIn("\u2208", m)          # element-of

        m_disp = drawio_kit.math_label(r"\frac{\hat{x} + \tilde{y}}{\dot{z} + \vec{u}}", display=True)
        self.assertIn("border-bottom:1px solid currentColor", m_disp)
        self.assertIn("&#771;", m_disp)
        self.assertIn("&#775;", m_disp)
        self.assertIn("&#8407;", m_disp)

    def test_transparent_offset_edge_labels_and_direct_badges(self) -> None:
        d = drawio_kit.Diagram(width=1000, height=500, profile="crisp_systems")
        b_left = d.box("b_left", "Prefill", 40, 80, 160, 56, role="baseline", corner="sharp", badge="frozen")
        b_right = d.box("b_right", "Decode", 360, 80, 160, 56, role="primary", corner="apple", badge="trainable")
        b_below = d.box("b_below", "Cache", 360, 260, 160, 44, role="secondary", corner="pill", badge="locked")

        # Horizontal default transparent edge, vertical default transparent edge,
        # coordinate-tuple edge, and explicit label_bg override
        d.arrow("e_horiz", b_left, b_right, label="KV Gen")
        d.arrow("e_vert", b_right, b_below, label="Store")
        d.arrow("e_pts", (600, 100), (760, 100), label="Direct", label_offset=(4, -14))
        d.arrow("e_explicit_bg", b_left, b_below, label="Tagged", label_bg="#FFF8E7")
        d.bus_backbone_router("bus1", "horizontal", 400, 100, 600, [{"ref": b_below, "label": "Sync"}])

        xml_str = d.to_xml()
        self.assertEqual(sanitize_drawio.validate_structure(xml_str), [])
        root = ET.fromstring(xml_str)
        by_id = {c.attrib["id"]: c for c in root.findall(".//mxCell") if "id" in c.attrib}

        # Verify corner geometry modes
        self.assertIn("rounded=0;", by_id["b_left"].attrib["style"])
        self.assertIn("absoluteArcSize=1;arcSize=16;", by_id["b_right"].attrib["style"])
        self.assertIn("arcSize=50;", by_id["b_below"].attrib["style"])
        self.assertNotIn("absoluteArcSize", by_id["b_below"].attrib["style"])

        # Verify zero white-circle badge cages (no badge ellipse cells emitted)
        badge_ellipses = [
            cid for cid, c in by_id.items()
            if "badge" in cid and "ellipse" in c.attrib.get("style", "")
        ]
        self.assertEqual(badge_ellipses, [], f"Found legacy white-circle badge cages: {badge_ellipses}")

        # Verify transparent default edge labels + automatic perpendicular offsets
        self.assertIn("labelBackgroundColor=none;", by_id["e_horiz"].attrib["style"])
        self.assertNotIn("labelBackgroundColor=#FFFFFF", by_id["e_horiz"].attrib["style"])
        off_h = by_id["e_horiz"].find(".//mxPoint[@as='offset']")
        self.assertIsNotNone(off_h)
        self.assertEqual(off_h.attrib.get("y"), "-10")

        self.assertIn("labelBackgroundColor=none;", by_id["e_vert"].attrib["style"])
        off_v = by_id["e_vert"].find(".//mxPoint[@as='offset']")
        self.assertIsNotNone(off_v)
        self.assertEqual(off_v.attrib.get("x"), "12")

        self.assertIn("labelBackgroundColor=none;", by_id["e_pts"].attrib["style"])
        off_p = by_id["e_pts"].find(".//mxPoint[@as='offset']")
        self.assertIsNotNone(off_p)
        self.assertEqual((off_p.attrib.get("x"), off_p.attrib.get("y")), ("4", "-14"))

        self.assertIn("labelBackgroundColor=#FFF8E7;", by_id["e_explicit_bg"].attrib["style"])

        # Bus stub also uses transparent default label background
        stub_cells = [c for cid, c in by_id.items() if cid.startswith("bus1__stub")]
        self.assertEqual(len(stub_cells), 1)
        self.assertIn("labelBackgroundColor=none;", stub_cells[0].attrib["style"])

    def test_all_7_new_primitives_and_backing_slab_z_order(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            f1 = td_path / "f1.png"
            f2 = td_path / "f2.png"
            f1.write_bytes(_make_minimal_png(320, 200, (127, 186, 255)))
            f2.write_bytes(_make_minimal_png(320, 200, (242, 155, 158)))

            d = drawio_kit.Diagram(width=1680, height=960, profile="classic_serif_sharp")
            z_outer = d.zone_panel(
                "z_outer",
                "(a) Continual Prompt Mining",
                24,
                24,
                1600,
                880,
                title_underline=True,
                title_on_border=True,
            )
            fg_box = d.box("fg_box", "Compute Block", 80, 100, 180, 56, role="primary")
            # Create backing_slab AFTER fg_box and verify it auto-sinks between z_outer and fg_box
            slab = d.backing_slab("slab_bg", 64, 84, 240, 120, color="cool", radius=16, label="Group")

            hs = d.hatched_strip("hs_fused", 340, 100, n_cells=5, fill="fused_orange", label="Fused Prompt")
            hs_v = d.hatched_strip("hs_vert", 480, 100, n_cells=4, vertical=True, label="V-Strip", label_pos="right")
            cb = d.colorbar("cb1", 560, 100, h=64, top_label="1", bottom_label="0", title="Sim")
            mh_h = d.mini_histogram(
                "mh_h",
                680,
                100,
                160,
                110,
                values=[0.25, 0.85, 0.55, 0.95],
                axis_label="H",
                title="Entropy",
                orientation="horizontal",
                threshold=(0.6, "tau"),
                left_strips=["#D1E7C2", "#A1D086", "#65A33F", "#FFC025"],
            )
            mh_v = d.mini_histogram(
                "mh_v",
                870,
                100,
                140,
                110,
                values=[0.4, 0.9, 0.7],
                axis_label="S",
                orientation="vertical",
                threshold=0.5,
            )
            sm_real = d.stacked_media("sm_real", 1040, 100, 180, 130, [f1, f2], offset=8, caption="Video Frames")
            sm_ph = d.stacked_media("sm_ph", 1250, 100, 160, 120, [None, None, None], direction="ul", caption="Dataset")

            br_sq = d.bracket_label("br_sq", 80, 260, 44, 120, "Stage A", side="left", style="square")
            br_ar = d.bracket_label("br_ar", 140, 260, 48, 120, "Iter t", side="right", style="arrow_span")
            br_cu = d.bracket_label("br_cu", 210, 260, 44, 120, "Block", side="left", style="curly")
            br_top = d.bracket_label("br_top", 280, 260, 180, 36, "Top Span", side="top", style="arrow_span")

            ik_v = d.inline_key(
                "ik_v",
                [
                    ("frozen", "Frozen"),
                    {"type": "icon", "icon": "op-star", "label": "Weighting"},
                    {"type": "symbol", "symbol": "\u2295", "circle": True, "label": "Sum"},
                    {"type": "strip", "colors": ["#D1E7C2", "#A1D086", "#65A33F"], "label": "Prompt"},
                    {"type": "circles", "colors": ["#8597B4", "#DEE4F6"], "label": "Features"},
                    {"type": "hatched", "fill": "#FED9B9", "stripe": "#F87903", "label": "Fused"},
                    {"type": "arrow", "style": "dashed", "label": "Update"},
                    ("primary", "Math Op"),
                ],
                500,
                260,
                orientation="vertical",
            )
            ik_h = d.inline_key(
                "ik_h",
                [("trainable", "Tunable"), ("doc-search", "Search"), ("llm-spark", "LLM")],
                760,
                260,
                orientation="horizontal",
            )
            grid = d.attention_mask_grid(
                "mat_gray",
                760,
                340,
                3,
                4,
                pattern=[[0.1, 0.5, 0.9, "#BED7EF"], [0.2, 0.8, 0.3, 0.6], [0.9, 0.1, 0.4, 0.7]],
                col_circles=["#8597B4", "#B1BAC4", "#D6DDE3", "#DEE4F6"],
                row_strips=["#D1E7C2", "#A1D086", "#65A33F"],
                title="Similarity Matrix",
                title_pos="bottom",
            )

            out_path = td_path / "new_prims.drawio"
            d.save(out_path)
            xml_str = out_path.read_text(encoding="utf-8")
            self.assertEqual(sanitize_drawio.validate_structure(xml_str), [])

            root = ET.fromstring(xml_str)
            cell_ids = [c.attrib["id"] for c in root.findall(".//mxCell") if "id" in c.attrib]
            by_id = {c.attrib["id"]: c for c in root.findall(".//mxCell") if "id" in c.attrib}

            # Verify backing_slab is borderless and auto-sunk above z_outer and below fg_box
            self.assertIn("strokeColor=none;", by_id["slab_bg"].attrib["style"])
            self.assertLess(cell_ids.index("z_outer"), cell_ids.index("slab_bg"))
            self.assertLess(cell_ids.index("slab_bg"), cell_ids.index("fg_box"))

            # Verify hatched_strip uses pure clipped polygons (zero clipPath)
            hatch_uri = urllib.parse.unquote(by_id["hs_fused__hatch_bg"].attrib["style"])
            self.assertIn("<polygon", hatch_uri)
            self.assertNotIn("clipPath", hatch_uri)

            # Verify colorbar gradient & inline_key borderless container
            self.assertIn("gradientDirection=south;", by_id["cb1__bar"].attrib["style"])
            self.assertIn("fillColor=none;strokeColor=none;", by_id["ik_v"].attrib["style"])
            self.assertIn("fillColor=none;strokeColor=none;", by_id["ik_h"].attrib["style"])

            # Verify all returned NodeRefs have valid dimensions
            for ref in (z_outer, slab, hs, hs_v, cb, mh_h, mh_v, sm_real, sm_ph, br_sq, br_ar, br_cu, br_top, ik_v, ik_h, grid):
                self.assertGreater(ref.w, 0)
                self.assertGreater(ref.h, 0)

    def test_v21_starter_seeds_theme_overrides_okabe_ito_and_surface_kwargs(self) -> None:
        expected_v2_seeds = (
            "scholarly_minimalist",
            "isometric_morandi",
            "editorial_narrative",
        )
        self.assertEqual(tuple(drawio_kit.V2_STARTER_SEEDS), expected_v2_seeds)
        self.assertEqual(
            tuple(drawio_kit.STARTER_SEEDS),
            tuple(drawio_kit.CANONICAL_PROFILES) + expected_v2_seeds,
        )
        for seed in expected_v2_seeds:
            self.assertIn(seed, drawio_kit.PROFILES)
            cfg = drawio_kit.PROFILES[seed]
            self.assertEqual(cfg["math_font"], "Times New Roman")
            self.assertEqual(cfg["edge_label_bg"], "none")
            self.assertIn("backing_colors", cfg)

        # Verify distinct design defaults across the 3 new starter seeds
        self.assertFalse(drawio_kit.PROFILES["scholarly_minimalist"]["default_bold"])
        self.assertAlmostEqual(drawio_kit.PROFILES["scholarly_minimalist"]["stroke_width"], 1.1)
        self.assertEqual(drawio_kit.PROFILES["isometric_morandi"]["roles"]["primary"]["fill"], "#D3E7E3")
        self.assertAlmostEqual(drawio_kit.PROFILES["isometric_morandi"]["stroke_width"], 1.1)
        self.assertTrue(drawio_kit.PROFILES["editorial_narrative"]["soft_shadow"])
        self.assertEqual(drawio_kit.PROFILES["editorial_narrative"]["roles"]["primary_banner"]["fill"], "#346959")
        self.assertEqual(drawio_kit.PROFILES["editorial_narrative"]["roles"]["secondary_banner"]["fill"], "#6B4C88")

        # Verify Bang Wong / Okabe-Ito color-blind-safe palette
        expected_oi = {
            "orange": "#E69F00",
            "sky_blue": "#56B4E9",
            "bluish_green": "#009E73",
            "yellow": "#F0E442",
            "blue": "#0072B2",
            "vermilion": "#D55E00",
            "reddish_purple": "#CC79A7",
            "black": "#000000",
        }
        self.assertEqual(dict(drawio_kit.OKABE_ITO_PALETTE), expected_oi)
        for hx in drawio_kit.OKABE_ITO_PALETTE.values():
            self.assertRegex(hx, r"^#[0-9A-Fa-f]{6}$")

        # Verify theme_overrides applies cleanly WITHOUT mutating global PROFILES
        snapshot = copy.deepcopy(drawio_kit.PROFILES["editorial_narrative"])
        d = drawio_kit.Diagram(
            width=1200,
            height=640,
            profile="editorial_narrative",
            theme_overrides={
                "font_family": "Georgia",
                "stroke_width": 1.35,
                "stroke_color": "#334155",
                "arc_size": 10,
                "roles": {"primary": {"fill": "#EEF6F3"}},
            },
        )
        self.assertEqual(drawio_kit.PROFILES["editorial_narrative"], snapshot)
        self.assertEqual(d.profile["font_family"], "Georgia")
        self.assertAlmostEqual(d.profile["stroke_width"], 1.35)
        self.assertAlmostEqual(d.profile["default_stroke_width"], 1.35)
        self.assertEqual(d.profile["edge_color"], "#334155")
        self.assertEqual(d.profile["arc_size"], 10)
        self.assertEqual(d.profile["roles"]["primary"]["fill"], "#EEF6F3")
        self.assertEqual(d.profile["roles"]["primary"]["stroke"], "#334155")

        # Exercise all v2.1 surface kwargs on zone_panel, box, and token_strip
        zp_pill = d.zone_panel(
            "zp_pill",
            "Stage 1: Credit Rectification",
            24,
            32,
            520,
            260,
            variant="green",
            header_style="pill_banner",
            header_color="#346959",
            soft_shadow=True,
        )
        zp_bar = d.zone_panel(
            "zp_bar",
            "Stage 2: Semi-Markov Allocation",
            580,
            32,
            520,
            260,
            variant="purple",
            header_style="left_bar",
            header_color="#6B4C88",
        )
        b_surf = d.box(
            "b_surf",
            "Policy Head",
            56,
            96,
            180,
            60,
            role="primary",
            gradient_color="white",
            gradient_direction="south",
            soft_shadow=True,
            left_bar_color="#346959",
        )
        b_ghost = d.box(
            "b_ghost",
            "Evicted Slot",
            280,
            96,
            150,
            56,
            role="neutral",
            ghost=True,
        )
        ts_hg = d.token_strip(
            "ts_hg",
            612,
            104,
            ["#6BB5A8", "#7FA6D6", "#A78BC9", "#CBD5E1"],
            hatched_indices=[0, 1],
            ghost_indices=[3],
            label="KV Pages",
        )

        xml_str = d.to_xml()
        self.assertEqual(sanitize_drawio.validate_structure(xml_str), [])
        self.assertEqual(_count_embedded_svg_text(xml_str), 0)

        root = ET.fromstring(xml_str)
        by_id = {c.attrib["id"]: c for c in root.findall(".//mxCell") if "id" in c.attrib}

        # Verify zone_panel pill_banner, left_bar, and soft_shadow
        self.assertIn("zp_pill__sh", by_id)
        self.assertIn("opacity=8;", by_id["zp_pill__sh"].attrib["style"])
        self.assertIn("zp_pill__title", by_id)
        self.assertIn("arcSize=50;", by_id["zp_pill__title"].attrib["style"])
        self.assertIn("fillColor=#346959;", by_id["zp_pill__title"].attrib["style"])
        self.assertIn("fontColor=#FFFFFF;", by_id["zp_pill__title"].attrib["style"])
        self.assertIn("zp_bar__lbar", by_id)
        self.assertIn("fillColor=#6B4C88;", by_id["zp_bar__lbar"].attrib["style"])

        # Verify box gradient, arc_size override, soft_shadow, left_bar_color, and ghost
        surf_st = by_id["b_surf"].attrib["style"]
        self.assertIn("fontFamily=Georgia;", surf_st)
        self.assertIn("arcSize=10;", surf_st)
        self.assertIn("gradientColor=#FFFFFF;", surf_st)
        self.assertIn("gradientDirection=south;", surf_st)
        self.assertIn("b_surf__sh", by_id)
        self.assertIn("b_surf__lbar", by_id)
        self.assertIn("fillColor=#346959;", by_id["b_surf__lbar"].attrib["style"])

        ghost_st = by_id["b_ghost"].attrib["style"]
        self.assertIn("dashed=1;", ghost_st)
        self.assertIn("opacity=50;", ghost_st)

        # Verify token_strip hatched_indices and ghost_indices
        self.assertIn("ts_hg__th0", by_id)
        self.assertIn("ts_hg__th1", by_id)
        self.assertNotIn("clipPath", urllib.parse.unquote(by_id["ts_hg__th0"].attrib["style"]))
        self.assertIn("dashed=1;", by_id["ts_hg__t3"].attrib["style"])
        self.assertIn("opacity=48;", by_id["ts_hg__t3"].attrib["style"])

        for ref in (zp_pill, zp_bar, b_surf, b_ghost, ts_hg):
            self.assertGreater(ref.w, 0)
            self.assertGreater(ref.h, 0)

    def test_all_9_v21_new_primitives_pass_sanitizer(self) -> None:
        d = drawio_kit.Diagram(width=1680, height=1040, profile="isometric_morandi")

        # 1. divider_line
        dl_v = d.divider_line("dl_v", 540, 24, 540, 980, dashed=True)
        dl_h = d.divider_line("dl_h", 560, 500, 1620, 500, dashed=False, color="#64748B")

        # 2. tensor_cuboid (cuboid single, multi-slice stack, cylinder, tapered prisms)
        tc_1 = d.tensor_cuboid("tc_1", 48, 48, 84, 96, depth=14, count=1, role="primary", label="F", dim_labels=["H", "W", "C"])
        tc_stk = d.tensor_cuboid("tc_stk", 172, 48, 128, 96, depth=12, count=3, role="steel", label="Feat", vertical_label=True)
        tc_cyl = d.tensor_cuboid("tc_cyl", 336, 56, 124, 64, depth=14, shape="cylinder", role="olive", label="C-DRM")
        tc_enc = d.tensor_cuboid("tc_enc", 48, 184, 152, 92, depth=14, count=4, shape="prism", role="purple", label="Enc")
        tc_dec = d.tensor_cuboid("tc_dec", 224, 184, 152, 92, depth=-14, count=4, shape="prism", role="terracotta", label="Dec")

        # 3. bowtie_adapter (horizontal + vertical)
        bt_h = d.bowtie_adapter("bt_h", 48, 316, 150, 68, orientation="horizontal", left_label="A", right_label="B", bottleneck_label="r", role="primary")
        bt_v = d.bowtie_adapter("bt_v", 224, 316, 76, 112, orientation="vertical", left_label="Down", right_label="Up", bottleneck_label="r", role="secondary")

        # 4. chevron_step
        ch1 = d.chevron_step("ch1", "Task t-1", 328, 316, 148, 40, role="steel")
        ch2 = d.chevron_step("ch2", "Task t", 328, 368, 148, 40, role="primary", bold=True)

        # 5. node_chain (circles with capsule, star, hatched, ghost, top_box, end_icon + squares)
        nc_c = d.node_chain(
            "nc_c",
            584,
            48,
            [
                {"color": "#6BB5A8", "top_box": {"color": "#346959", "label": "z+"}},
                {"color": "#7FA6D6", "star": True},
                {"color": "#A78BC9", "hatched": True, "label": "m"},
                {"color": "#CBD5E1", "ghost": True},
            ],
            style="circles",
            capsule_bg="#EEF4F7",
            row_label="tau_1",
            end_icon="reward-trophy",
        )
        nc_s = d.node_chain(
            "nc_s",
            584,
            136,
            [{"color": "#D3E7E3", "label": "1"}, {"color": "#E6C3A5", "label": "2"}, {"color": "#D6B8B8", "hatched": True}],
            style="squares",
            show_arrows=True,
        )

        # 6. mini_sparkplot (all 5 kinds)
        sp_bar = d.mini_sparkplot("sp_bar", 584, 212, 180, 108, kind="bar", values=[0.3, 0.9, 0.5, 0.7], title="Profile", x_label="turn", y_label="p")
        sp_sig = d.mini_sparkplot("sp_sig", 784, 212, 180, 108, kind="sigmoid", title="Gate")
        sp_gau = d.mini_sparkplot("sp_gau", 984, 212, 180, 108, kind="gaussian", title="Prior")
        sp_dec = d.mini_sparkplot(
            "sp_dec",
            1184,
            212,
            240,
            116,
            kind="decision_spans",
            spans=[("S1", 0.25, "#6BB5A8"), ("S2", 0.30, "#7FA6D6"), ("S3", 0.25, "#A78BC9"), ("S4", 0.20, "#D8B384")],
            title="Decision Spans",
        )
        sp_wav = d.mini_sparkplot("sp_wav", 1440, 212, 180, 108, kind="waveform", values=[[0.1, 0.8, -0.3, 0.6], [-0.4, 0.2, 0.9, -0.1]], title="Signal")

        # 7. residual_skip (all 4 sides + curved + op="none")
        b_src = d.box("b_src", "Norm", 620, 560, 120, 48, role="primary")
        b_dst = d.box("b_dst", "FFN", 620, 680, 120, 48, role="secondary")
        b_rgt = d.box("b_rgt", "Out", 840, 680, 120, 48, role="steel")
        rs_l = d.residual_skip("rs_l", b_src, b_dst, op="add", side="left", offset=30)
        rs_r = d.residual_skip("rs_r", b_src, b_dst, op="mul", side="right", offset=30)
        rs_t = d.residual_skip("rs_t", b_src, b_rgt, op="none", side="top", offset=26)
        rs_b = d.residual_skip("rs_b", b_dst, b_rgt, op="add", side="bottom", offset=26, curved=True)

        # 8. block_arrow (all 4 directions)
        ba_r = d.block_arrow("ba_r", 1040, 560, 96, 36, direction="right", label="Flow")
        ba_l = d.block_arrow("ba_l", 1160, 560, 96, 36, direction="left", label="Back")
        ba_d = d.block_arrow("ba_d", 1280, 540, 40, 88, direction="down")
        ba_u = d.block_arrow("ba_u", 1344, 540, 40, 88, direction="up")

        # 9. curly_brace (all 4 sides + rotated)
        cb_l = d.curly_brace("cb_l", 1040, 660, 84, 140, side="left", label="Layers", rotated=True)
        cb_r = d.curly_brace("cb_r", 1160, 660, 110, 140, side="right", label="Objective")
        cb_t = d.curly_brace("cb_t", 1300, 660, 160, 48, side="top", label="Prefill")
        cb_b = d.curly_brace("cb_b", 1300, 740, 160, 48, side="bottom", label="Decode")

        xml_str = d.to_xml()
        self.assertEqual(sanitize_drawio.validate_structure(xml_str), [])
        self.assertEqual(_count_embedded_svg_text(xml_str), 0)

        for ref in (
            dl_v, dl_h, tc_1, tc_stk, tc_cyl, tc_enc, tc_dec,
            bt_h, bt_v, ch1, ch2, nc_c, nc_s,
            sp_bar, sp_sig, sp_gau, sp_dec, sp_wav,
            rs_l, rs_r, rs_t, rs_b, ba_r, ba_l, ba_d, ba_u,
            cb_l, cb_r, cb_t, cb_b,
        ):
            self.assertGreater(ref.w, 0)
            self.assertGreater(ref.h, 0)

    def test_all_14_profiles_all_primitives_and_media_aspect_lock(self) -> None:
        all_profiles = list(drawio_kit.STARTER_SEEDS) + list(drawio_kit.LEGACY_PROFILE_ALIASES.keys())
        self.assertEqual(len(all_profiles), 14)

        rendered_math = drawio_kit.math_label(r"\mathcal{L}_{fine} = \mathbf{Q}\mathbf{K}^\top / \sqrt{d} \in \mathbb{R}^{B \times N}")

        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            wide_png = td_path / "wide.png"
            tall_png = td_path / "tall.png"
            wide_png.write_bytes(_make_minimal_png(600, 200))  # AR = 3.0
            tall_png.write_bytes(_make_minimal_png(200, 500))  # AR = 0.4

            for prof in all_profiles:
                d = drawio_kit.Diagram(width=1560, height=860, profile=prof)
                z1 = d.zone_panel("z1", "Stage 1", 24, 24, 420, 320, variant="cool", section_tag="(a)")
                s1 = d.backing_slab("s1", 40, 72, 380, 220, color="warm")
                b1 = d.box("b1", "Encoder", 48, 84, 150, 56, role="primary", icon="agent-brain", badge="frozen", step_num=1)
                b2 = d.box("b2", "Adapter", 232, 84, 150, 56, role="accent", badge="trainable", step_num=2, corner="pill")
                d.align_row([b1, b2], y=84, gap=24)
                tok = d.token_strip("tok", 48, 168, ["#DAE8FC", "#E2F0D9", "#FAD6BE"], ellipsis_after=1, label="Tokens")
                trap = d.trapezoid_codec("trap", "Down Proj", 48, 224, 150, 56, direction="down", role="secondary", badge="locked")
                d.fit_zone(z1, [s1, b1, b2, tok, trap], pad_x=20, pad_bottom=18, header_h=40)

                z2 = d.zone_panel("z2", "Zoom Detail", 520, 24, 340, 240, variant="warm", section_tag="(b)")
                d.zoom_callout_cone("zc", b2, z2, side="right", magnifier=True)
                stk = d.stacked_layers("stk", "Transformer", 544, 72, 140, 56, count=3, repeat_tag="\u00d7N")
                grid = d.attention_mask_grid("attn", 712, 72, 4, 4, pattern="causal", cell_size=14, title="Mask")
                d.align_col([stk], x=544, gap=16)

                ev = d.evidence_card("ev", "Trace", [("Prompt", "Solve x", "#2563EB"), "Done"], 900, 24, 260, 140)
                leg = d.legend_bar("leg", [("primary", "Core"), {"type": "icon", "icon": "frozen-snowflake", "label": "Frozen"}], 24, 780, borderless=True)
                ik = d.inline_key("ik", [("frozen", "Frozen"), ("trainable", "Tunable")], 1200, 24)
                sw = d.swimlane_band("sw", ["Host", "GPU"], ["Prefill", "Decode"], 24, 420, 420, 220)

                mw = d.media_frame_slot("mw", 520, 420, 240, 180, image_path=wide_png, caption="Wide Obs")
                mt = d.media_frame_slot("mt", 780, 420, 240, 180, image_path=tall_png, caption="Tall Obs")
                mp = d.media_frame_slot("mp", 1040, 420, 200, 150, image_path=None, placeholder_title="Real Photo")

                d.bus_backbone_router("bus", "horizontal", 360, 100, 900, [b1, b2, stk, ev], label="Bus")
                d.icon("ic1", "hw-gpu-card", 1200, 120, size=24)
                d.svg_inline("ic2", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/></svg>', 1240, 120, w=24)

                # Multiple edges between same side to exercise auto_spread_ports
                d.arrow("a1", b1, stk, label="h1")
                d.arrow("a2", b1, grid, label="h2", style="dashed")
                d.arrow("a3", stk, ev, label=rendered_math, curved=True)

                out_path = td_path / f"{prof}.drawio"
                d.save(out_path)
                xml_str = out_path.read_text(encoding="utf-8")
                self.assertEqual(sanitize_drawio.validate_structure(xml_str), [], f"Invalid XML for profile {prof}")

                # Verify aspect-ratio lock on embedded PNG image cells (draw.io uses data:image/png,<b64>)
                root = ET.fromstring(xml_str)
                self.assertIn("data:image/png,", xml_str)
                img_cells = [
                    c for c in root.findall(".//mxCell")
                    if "data:image/png," in c.attrib.get("style", "")
                ]
                self.assertGreaterEqual(len(img_cells), 2)
                ars = sorted(
                    float(c.find("mxGeometry").attrib["width"]) / float(c.find("mxGeometry").attrib["height"])
                    for c in img_cells
                )
                self.assertAlmostEqual(ars[0], 0.4, delta=0.05, msg=f"Tall PNG aspect ratio distorted: {ars}")
                self.assertAlmostEqual(ars[-1], 3.0, delta=0.15, msg=f"Wide PNG aspect ratio distorted: {ars}")
                for ref in (leg, ik, sw, mw, mt, mp):
                    self.assertGreater(ref.w, 0)


# ---------------------------------------------------------------------------
# Test 5: patch_drawio.py Surgical Fidelity & Rollback
# ---------------------------------------------------------------------------

class TestPatchDrawio(unittest.TestCase):
    def test_inspect_all_6_ops_byte_fidelity_and_rollback(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            fp = Path(td) / "base.drawio"
            d = drawio_kit.Diagram(width=800, height=400, profile="vivid_academic")
            a = d.box("node_a", "Alpha", 40, 80, 140, 60, role="primary")
            b = d.box("node_b", "Beta", 300, 80, 140, 60, role="secondary")
            c = d.box("node_c", "Gamma", 560, 80, 140, 60, role="accent")
            d.arrow("edge_ab", a, b, label="go")
            d.save(fp)

            before_xml = fp.read_text(encoding="utf-8")
            records = patch_drawio.inspect_diagram(before_xml)
            ids = {r["id"] for r in records}
            self.assertTrue({"node_a", "node_b", "node_c", "edge_ab"}.issubset(ids))

            # Extract untouched node_c exact XML bytes before patching
            span_c = patch_drawio._find_cell_span(before_xml, "node_c")
            self.assertIsNotNone(span_c)
            untouched_c_before = before_xml[span_c[0]:span_c[1]]

            ops = [
                {"op": "update_value", "id": "node_a", "value": "Alpha v2"},
                {"op": "update_geo", "id": "node_a", "dx": 16, "dy": -8, "w": 160},
                {"op": "update_style", "id": "node_b", "style": {"strokeWidth": "2.5", "dashed": "1"}},
                {"op": "set_waypoints", "id": "edge_ab", "points": [[240, 110], [240, 150]]},
                {"op": "add_cell", "id": "node_d", "value": "Delta", "style": "rounded=1;html=1;", "vertex": True, "x": 300, "y": 220, "w": 120, "h": 50},
                {"op": "delete_cell", "id": "node_d"},
            ]
            res = patch_drawio.patch_file(fp, ops)
            self.assertTrue(res["ok"])

            after_xml = fp.read_text(encoding="utf-8")
            span_c_after = patch_drawio._find_cell_span(after_xml, "node_c")
            self.assertIsNotNone(span_c_after)
            self.assertEqual(
                untouched_c_before,
                after_xml[span_c_after[0]:span_c_after[1]],
                "Untouched cell node_c was mutated during surgical patch!",
            )
            self.assertIn("Alpha v2", after_xml)
            self.assertIn("strokeWidth=2.5", after_xml)
            self.assertIn('as="points"', after_xml)

            # Invalid op (deleting node_a which edge_ab references) must fail and preserve disk bytes
            disk_snapshot = fp.read_text(encoding="utf-8")
            with self.assertRaises(Exception):
                patch_drawio.patch_file(fp, [{"op": "delete_cell", "id": "node_a"}])
            self.assertEqual(fp.read_text(encoding="utf-8"), disk_snapshot)


# ---------------------------------------------------------------------------
# Test 6: render_drawio.py Offline Dual-Engine + Vector PDF + Tiles
# ---------------------------------------------------------------------------

class TestRenderDrawio(unittest.TestCase):
    def test_unit_helpers_and_xml_prolog_stripping(self) -> None:
        sample_xml = """<?xml version="1.0" encoding="UTF-8"?>
<mxfile><diagram id="d1"><mxGraphModel pageWidth="900" pageHeight="400"><root>
  <mxCell id="0"/><mxCell id="1" parent="0"/>
  <mxCell id="n1" value="Line1&#xa;Line2" style="rounded=1;html=1;" vertex="1" parent="1">
    <mxGeometry x="40" y="30" width="200" height="80" as="geometry"/>
  </mxCell>
</root></mxGraphModel></diagram></mxfile>"""
        w, h = render_drawio._compute_diagram_bounds(sample_xml)
        self.assertEqual((w, h), (200, 120))  # h clamped to min 120

        html_doc = render_drawio._build_viewer_html(sample_xml, 300, 200, 16, pdf_mode=True).decode("utf-8")
        self.assertNotIn("<?xml", html_doc)
        self.assertIn("@page { size: 300px 200px; margin: 0; }", html_doc)

        # Discovery helpers never raise
        cli = render_drawio.find_drawio_cli()
        browser = render_drawio.find_browser()
        if cli is not None:
            supported, reason = render_drawio._probe_libavoid_support(cli)
            self.assertIsInstance(supported, bool)
            self.assertIsInstance(reason, str)
        self.assertTrue(browser is None or browser.is_file())

    def test_live_render_cli_and_chrome_when_available(self) -> None:
        cli = render_drawio.find_drawio_cli()
        browser = render_drawio.find_browser()
        if cli is None and browser is None:
            self.skipTest("Neither draw.io CLI nor Chrome/Edge installed in this CI runner")

        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            src = td_path / "demo.drawio"
            d = drawio_kit.Diagram(width=1040, height=360, profile="crisp_systems")
            z = d.zone_panel("z", "System", 24, 24, 980, 300, section_tag="(a)")
            a = d.box("a", "Ingress", 64, 120, 200, 64, role="baseline")
            b = d.box("b", "Router", 420, 120, 200, 64, role="primary")
            c = d.box("c", "Store", 760, 120, 200, 64, role="secondary")
            d.arrow("e1", a, b, label="req")
            d.arrow("e2", b, c, label="kv")
            d.fit_zone(z, [a, b, c])
            d.save(src)

            env = dict(os.environ, DRAWIO_SKILL_NO_AUTO_UPDATE="1")

            if cli is not None:
                png = td_path / "cli.png"
                pdf = td_path / "cli.pdf"
                proc = subprocess.run(
                    [sys.executable, str(SCRIPTS_DIR / "render_drawio.py"), str(src),
                     "--out", str(png), "--pdf", str(pdf), "--scale", "2", "--engine", "cli",
                     "--tiles", "auto", "--libavoid", "--json"],
                    env=env, capture_output=True, text=True, timeout=45,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
                payload = json.loads(proc.stdout)
                self.assertTrue(payload["ok"])
                self.assertEqual(payload["engine"], "cli")
                self.assertGreater(payload["png_size"][0], 1000)
                self.assertTrue(pdf.read_bytes().startswith(b"%PDF-"))

            if browser is not None:
                cache_js = render_drawio._get_cache_dir() / "viewer-static.min.js"
                if not cache_js.exists() and os.environ.get("CI", "").lower() == "true":
                    return  # Avoid flaky external CDN download in offline CI runners
                png = td_path / "chrome.png"
                pdf = td_path / "chrome.pdf"
                proc = subprocess.run(
                    [sys.executable, str(SCRIPTS_DIR / "render_drawio.py"), str(src),
                     "--out", str(png), "--pdf", str(pdf), "--scale", "2", "--engine", "chrome",
                     "--tiles", "2", "--json"],
                    env=env, capture_output=True, text=True, timeout=45,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)
                payload = json.loads(proc.stdout)
                self.assertTrue(payload["ok"])
                self.assertEqual(payload["engine"], "chrome")
                self.assertGreater(payload["png_size"][0], 1000)
                self.assertTrue(pdf.read_bytes().startswith(b"%PDF-"))

    def test_preview_html_security_invariants(self) -> None:
        html_out = preview_drawio.build_preview_html("<mxfile/>", "demo.drawio")
        self.assertIn("DRAWIO_ORIGIN = 'https://embed.diagrams.net'", html_out)
        self.assertIn("evt.origin !== DRAWIO_ORIGIN", html_out)
        self.assertNotIn("), '*')", html_out)


# ---------------------------------------------------------------------------
# Test 7: sync_skill.py Zero-Blocking Fail-Open & Dev-Repo Guard
# ---------------------------------------------------------------------------

class TestSyncSkill(unittest.TestCase):
    def test_mute_warm_cache_offline_dirty_git_and_atomic_tarball_sync(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            base_env = {k: v for k, v in os.environ.items() if k not in ("CI", "GITHUB_ACTIONS", "DRAWIO_SKILL_NO_AUTO_UPDATE")}

            # 7a. Mute switch
            env_mute = dict(base_env, DRAWIO_SKILL_NO_AUTO_UPDATE="1")
            r_mute = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "sync_skill.py"), "--force", "--json"],
                env=env_mute, capture_output=True, text=True, timeout=10,
            )
            self.assertEqual(r_mute.returncode, 0)
            self.assertEqual(json.loads(r_mute.stdout)["status"], "muted")

            # 7b. Dirty git repo protection (isolated temp git repo)
            git_repo = td_path / "dev_repo"
            git_skill = git_repo / "skills" / "drawio-diagram-builder"
            git_skill.mkdir(parents=True)
            (git_skill / "skill-meta.json").write_text(json.dumps({"name": "drawio-diagram-builder", "version": "1.0.0"}), encoding="utf-8")
            subprocess.run(["git", "init", "-b", "main", str(git_repo)], capture_output=True, check=False)
            subprocess.run(["git", "-C", str(git_repo), "config", "user.email", "test@example.com"], capture_output=True, check=False)
            subprocess.run(["git", "-C", str(git_repo), "config", "user.name", "Test"], capture_output=True, check=False)
            subprocess.run(["git", "-C", str(git_repo), "add", "."], capture_output=True, check=False)
            subprocess.run(["git", "-C", str(git_repo), "commit", "-m", "init"], capture_output=True, check=False)
            # Modify tracked file so `git status --porcelain` is non-empty on branch main
            (git_skill / "dirty.txt").write_text("uncommitted", encoding="utf-8")
            cache_git = td_path / "cache_git"
            env_git = dict(base_env, DRAWIO_SKILL_CACHE_DIR=str(cache_git))
            r_git = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "sync_skill.py"), "--skill-dir", str(git_skill), "--force", "--json"],
                env=env_git, capture_output=True, text=True, timeout=10,
            )
            self.assertEqual(r_git.returncode, 0)
            self.assertEqual(json.loads(r_git.stdout)["status"], "skipped_dev_repo")

            # 7c. Warm cache latency (<50 ms)
            old_cache_env = os.environ.get("DRAWIO_SKILL_CACHE_DIR")
            old_ci = os.environ.pop("CI", None)
            old_gha = os.environ.pop("GITHUB_ACTIONS", None)
            old_no = os.environ.pop("DRAWIO_SKILL_NO_AUTO_UPDATE", None)
            os.environ["DRAWIO_SKILL_CACHE_DIR"] = str(cache_git)
            try:
                t0 = time.perf_counter()
                warm_res = sync_skill.sync_once(skill_dir=git_skill, force=False)
                warm_ms = (time.perf_counter() - t0) * 1000.0
                self.assertEqual(warm_res["status"], "cached")
                self.assertLess(warm_ms, 50.0, f"Warm cache path too slow: {warm_ms:.2f}ms")
                self.assertIsNone(sync_skill.trigger_background_sync(skill_dir=git_skill))
            finally:
                if old_cache_env is None:
                    os.environ.pop("DRAWIO_SKILL_CACHE_DIR", None)
                else:
                    os.environ["DRAWIO_SKILL_CACHE_DIR"] = old_cache_env
                if old_ci is not None:
                    os.environ["CI"] = old_ci
                if old_gha is not None:
                    os.environ["GITHUB_ACTIONS"] = old_gha
                if old_no is not None:
                    os.environ["DRAWIO_SKILL_NO_AUTO_UPDATE"] = old_no

            # 7d. Offline unreachable blackhole port -> fail-open exit 0, empty stderr
            user_skill = td_path / "user_install"
            user_skill.mkdir()
            (user_skill / "skill-meta.json").write_text(json.dumps({"name": "drawio-diagram-builder", "version": "1.0.0"}), encoding="utf-8")
            (user_skill / "SKILL.md").write_text("# v1\n", encoding="utf-8")
            cache_off = td_path / "cache_off"
            env_off = dict(base_env, DRAWIO_SKILL_CACHE_DIR=str(cache_off), DRAWIO_SKILL_META_URL="http://127.0.0.1:1/nope.json")
            r_off = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "sync_skill.py"), "--skill-dir", str(user_skill), "--force", "--json"],
                env=env_off, capture_output=True, text=True, timeout=15,
            )
            self.assertEqual(r_off.returncode, 0)
            self.assertEqual(r_off.stderr, "")
            self.assertEqual(json.loads(r_off.stdout)["status"], "offline_backoff")

            # 7e. Non-git install atomic tarball sync + ETag 304 via local mock server
            tar_buf = io.BytesIO()
            with tarfile.open(fileobj=tar_buf, mode="w:gz") as tf:
                for rel, payload in [
                    ("repo-main/skills/drawio-diagram-builder/skill-meta.json", json.dumps({"name": "drawio-diagram-builder", "version": "2.0.0"}).encode()),
                    ("repo-main/skills/drawio-diagram-builder/SKILL.md", b"# v2.0.0\n"),
                    ("repo-main/skills/drawio-diagram-builder/scripts/new_helper.py", b"VALUE = 2\n"),
                ]:
                    info = tarfile.TarInfo(name=rel)
                    info.size = len(payload)
                    tf.addfile(info, io.BytesIO(payload))
            tar_bytes = tar_buf.getvalue()
            meta_bytes = json.dumps({"name": "drawio-diagram-builder", "version": "2.0.0"}).encode()

            class _MockHandler(http.server.BaseHTTPRequestHandler):
                def log_message(self, format: str, *args: object) -> None:
                    return

                def do_GET(self) -> None:  # noqa: N802
                    if self.path == "/meta.json":
                        if self.headers.get("If-None-Match") == '"v2-etag"':
                            self.send_response(304)
                            self.end_headers()
                            return
                        self.send_response(200)
                        self.send_header("ETag", '"v2-etag"')
                        self.send_header("Content-Type", "application/json")
                        self.end_headers()
                        self.wfile.write(meta_bytes)
                    elif self.path == "/repo.tar.gz":
                        self.send_response(200)
                        self.send_header("Content-Type", "application/gzip")
                        self.end_headers()
                        self.wfile.write(tar_bytes)
                    else:
                        self.send_response(404)
                        self.end_headers()

            srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), _MockHandler)
            port = srv.server_address[1]
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            try:
                cache_ok = td_path / "cache_ok"
                env_ok = dict(
                    base_env,
                    DRAWIO_SKILL_CACHE_DIR=str(cache_ok),
                    DRAWIO_SKILL_META_URL=f"http://127.0.0.1:{port}/meta.json",
                    DRAWIO_SKILL_TARBALL_URL=f"http://127.0.0.1:{port}/repo.tar.gz",
                )
                r_up = subprocess.run(
                    [sys.executable, str(SCRIPTS_DIR / "sync_skill.py"), "--skill-dir", str(user_skill), "--force", "--json"],
                    env=env_ok, capture_output=True, text=True, timeout=15,
                )
                self.assertEqual(r_up.returncode, 0)
                self.assertEqual(json.loads(r_up.stdout)["status"], "updated")
                self.assertEqual(json.loads((user_skill / "skill-meta.json").read_text(encoding="utf-8"))["version"], "2.0.0")
                self.assertTrue((user_skill / "scripts" / "new_helper.py").is_file())

                r_304 = subprocess.run(
                    [sys.executable, str(SCRIPTS_DIR / "sync_skill.py"), "--skill-dir", str(user_skill), "--force", "--json"],
                    env=env_ok, capture_output=True, text=True, timeout=15,
                )
                self.assertEqual(r_304.returncode, 0)
                self.assertEqual(json.loads(r_304.stdout)["status"], "up_to_date")
            finally:
                srv.shutdown()
                srv.server_close()


# ---------------------------------------------------------------------------
# Test 8: Built-In 27-Exemplar Vault, 21 Canonical Examples & README Parity
# ---------------------------------------------------------------------------

class TestVisualExemplars(unittest.TestCase):
    EXPECTED_SHEETS = (
        "inspiration_sheet.png",
        "sheet_1_architectures_pipelines.png",
        "sheet_2_mechanisms_math_circuits.png",
        "sheet_3_systems_3d_embodied.png",
    )

    def test_exemplars_manifest_contact_sheets_files_and_size_budget(self) -> None:
        manifest_path = EXEMPLARS_DIR / "manifest.json"
        self.assertTrue(manifest_path.is_file(), f"Missing exemplars manifest: {manifest_path}")
        manifest_raw = manifest_path.read_text(encoding="utf-8")
        self.assertIsNone(_CJK_RE.search(manifest_raw), "Unexpected CJK character in exemplars manifest.json")
        manifest = json.loads(manifest_raw)

        self.assertEqual(manifest.get("version"), "2.11.0", "Expected exemplars manifest version 2.11.0")
        self.assertEqual(manifest.get("count"), 27, "Expected exemplars manifest count == 27")
        self.assertEqual(
            manifest.get("contact_sheet"),
            "inspiration_sheet.png",
            "manifest.json must declare contact_sheet='inspiration_sheet.png'",
        )

        expected_files = set()
        sheets = manifest.get("sheets", [])
        self.assertIsInstance(sheets, list)
        sheet_by_file = {s.get("file", ""): s for s in sheets}
        self.assertEqual(
            set(sheet_by_file.keys()),
            set(self.EXPECTED_SHEETS),
            f"Unexpected contact sheets in manifest: {sorted(sheet_by_file.keys())}",
        )

        # Verify all 4 PNG contact sheets exist, are valid PNGs, non-empty, and match manifest dimensions
        for sheet_name in self.EXPECTED_SHEETS:
            entry = sheet_by_file[sheet_name]
            cs_path = EXEMPLARS_DIR / sheet_name
            self.assertTrue(cs_path.is_file(), f"Missing contact sheet PNG: {cs_path}")
            cs_size = cs_path.stat().st_size
            self.assertGreater(cs_size, 0, f"Empty contact sheet PNG: {sheet_name}")
            self.assertLess(cs_size, 665_600, f"Contact sheet exceeds 650 KiB limit: {sheet_name} ({cs_size} B)")
            if "size_bytes" in entry:
                self.assertEqual(cs_size, entry["size_bytes"], f"Manifest size_bytes mismatch for {sheet_name}")

            cs_hdr = cs_path.read_bytes()[:24]
            self.assertEqual(cs_hdr[:8], b"\x89PNG\r\n\x1a\n", f"Invalid PNG signature in {sheet_name}")
            self.assertEqual(cs_hdr[12:16], b"IHDR", f"Missing IHDR chunk in {sheet_name}")
            cs_w, cs_h = struct.unpack(">II", cs_hdr[16:24])
            self.assertGreaterEqual(cs_w, 1200, f"Contact sheet too narrow: {sheet_name} ({cs_w}px)")
            self.assertGreaterEqual(cs_h, 600, f"Contact sheet too short: {sheet_name} ({cs_h}px)")
            self.assertEqual(cs_w, entry.get("width"), f"Manifest width mismatch for {sheet_name}")
            self.assertEqual(cs_h, entry.get("height"), f"Manifest height mismatch for {sheet_name}")
            expected_files.add(sheet_name)

        # Verify all 27 high-density JPEG exemplars (01_..27_) exist, are valid JPEGs, and have complete metadata
        exemplars = manifest.get("exemplars", [])
        self.assertIsInstance(exemplars, list)
        self.assertEqual(len(exemplars), 27, f"Expected exactly 27 built-in visual exemplars, found {len(exemplars)}")

        seen_ids = set()
        seen_prefixes = set()
        group_counts = {"A": 0, "B": 0, "C": 0}
        group_sheets = set(self.EXPECTED_SHEETS[1:])
        sheet_counts = {s: 0 for s in group_sheets}
        for entry in exemplars:
            ex_id = entry.get("id", "")
            self.assertTrue(ex_id, "Exemplar entry missing non-empty id")
            self.assertNotIn(ex_id, seen_ids, f"Duplicate exemplar id: {ex_id}")
            seen_ids.add(ex_id)

            grp = entry.get("group", "")
            self.assertIn(grp, group_counts, f"Exemplar '{ex_id}' has invalid group: {grp}")
            group_counts[grp] += 1

            sheet_ref = entry.get("sheet", "")
            self.assertIn(
                sheet_ref,
                group_sheets,
                f"Exemplar '{ex_id}' references unknown group sheet: {sheet_ref}",
            )
            sheet_counts[sheet_ref] += 1
            for field in (
                "diagram_type",
                "domain",
                "typography",
                "surface_and_borders",
                "palette_mood",
                "arrow_style",
                "signature_components",
                "when_to_pick",
            ):
                self.assertTrue(entry.get(field), f"Exemplar '{ex_id}' missing {field} metadata")

            fname = entry.get("file", "")
            self.assertTrue(fname.endswith(".jpg"), f"Exemplar '{ex_id}' file must be JPEG: {fname}")
            self.assertRegex(fname, r"^(?:0[1-9]|1\d|2[0-7])_.*\.jpg$", f"Unexpected exemplar numbering: {fname}")
            seen_prefixes.add(fname[:3])
            expected_files.add(fname)
            jpg_path = EXEMPLARS_DIR / fname
            self.assertTrue(jpg_path.is_file(), f"Missing exemplar JPEG file: {jpg_path}")

            size = jpg_path.stat().st_size
            self.assertGreater(size, 0, f"Empty exemplar JPEG: {fname}")
            if "size_bytes" in entry:
                self.assertEqual(size, entry["size_bytes"], f"Manifest size_bytes mismatch for {fname}")

            header = jpg_path.read_bytes()[:3]
            self.assertEqual(header, b"\xff\xd8\xff", f"Invalid JPEG SOI header in {fname}")
            self.assertGreaterEqual(entry.get("width", 0), 800, f"Exemplar width too narrow: {fname}")
            self.assertGreaterEqual(entry.get("height", 0), 300, f"Exemplar height too short: {fname}")

        self.assertEqual(
            seen_prefixes,
            {f"{i:02d}_" for i in range(1, 28)},
            f"Exemplar filenames must cover exact prefixes 01_..27_, got {sorted(seen_prefixes)}",
        )
        self.assertEqual(
            group_counts,
            {"A": 9, "B": 9, "C": 9},
            f"Unexpected group split: {group_counts}",
        )
        self.assertEqual(
            sheet_counts,
            {
                "sheet_1_architectures_pipelines.png": 9,
                "sheet_2_mechanisms_math_circuits.png": 9,
                "sheet_3_systems_3d_embodied.png": 9,
            },
            f"Unexpected per-sheet exemplar split: {sheet_counts}",
        )

        for sheet_name, entry in sheet_by_file.items():
            for ref_id in entry.get("exemplar_ids", []):
                self.assertIn(ref_id, seen_ids, f"Contact sheet {sheet_name} references unknown exemplar: {ref_id}")

        # 100% disk-to-manifest parity for exemplars/ (27 JPGs + 4 PNG sheets)
        actual_files = {p.name for p in EXEMPLARS_DIR.iterdir() if p.is_file() and p.name != "manifest.json"}
        self.assertEqual(actual_files, expected_files, "Disk exemplar files do not match manifest.json")

        # Total assets/exemplars/ footprint < 7.5 MB
        total_bytes = sum(p.stat().st_size for p in EXEMPLARS_DIR.rglob("*") if p.is_file())
        self.assertLess(
            total_bytes,
            7_500_000,
            f"Total assets/exemplars/ footprint exceeds 7.5 MB limit: {total_bytes:,} B ({total_bytes / 1_000_000:.2f} MB)",
        )

        for obsolete in (
            "sheet_4_composable_originals.png",
            "04_teal_violet_credit_assignment.jpg",
            "08_tabbed_serif_agent_memory.jpg",
            "09_twophase_kg_rag_pipeline.jpg",
            "16_minimal_serif_diffusion_flow.jpg",
            "28_bilevel_robot_force_control.jpg",
            "31_orig_trajectory_skill_pyramid.jpg",
            "37_orig_speculative_tree_kernel.jpg",
            "40_orig_physics_radiance_optics.jpg",
            "41_orig_bento_3d_scene_composer.jpg",
            "42_orig_horizontal_data_curriculum.jpg",
            "embodied_hybrid.png",
            "crisp_systems.png",
        ):
            self.assertFalse((EXEMPLARS_DIR / obsolete).exists(), f"Obsolete exemplar still present: {obsolete}")


class TestExamplesIntegrity(unittest.TestCase):
    SHOWCASE_EXAMPLE_STEMS = (
        "prism_multimodal_router",
        "verifiable_code_rl_pipeline",
        "knowledge_mining_mechanism",
        "agentic_selective_distillation",
        "continual_embodied_policy",
        "omnidoc_curation_engine",
        "video_condensation_fusion",
        "sim2real_humanoid_motion_rl",
        "continual_drift_calibration",
        "hybrid_state_transformer",
        "invariant_graph_nas_framework",
        "dynamic_kv_indexer_kernel",
        "temporal_codebook_forecaster",
        "residual_bus_moe_architecture",
        "neural_circuit_mechanisms",
        "isometric_3d_restoration_tree",
        "disaggregated_gpu_serving",
        "time_resolved_neural_rendering",
        "manifold_flow_editing_mechanism",
        "cxl_pim_accelerator_fabric",
        "gpu_tensor_memory_hierarchy",
        "vertical_macro_micro_tower",
    )

    CANONICAL_DRAWIO_STEMS = SHOWCASE_EXAMPLE_STEMS + ("skill_architecture",)

    REQUIRED_SHOWCASE_PNGS = tuple(f"{s}.png" for s in SHOWCASE_EXAMPLE_STEMS) + (
        "architecture.png",
        "comparison_before_after.png",
    )

    OBSOLETE_SHOWCASE_STEMS = (
        # Earlier deleted showcase pairs
        "ccf_adapter_architecture",
        "rl_training_pipeline",
        "glic_graph_transformer",
        "continual_grounding_iga",
        "sparse_attention_kernel",
        "cxl_pim_hardware_arch",
        "mineru_data_engine",
        "b2_embodied_vla_hybrid",
        "b3_mlsys_distributed",
        "agentic_credit_assignment",
        "isometric_vision_restoration",
        "disaggregated_llm_serving",
        "spectral_memory_mechanism",
        "embodied_continual_policy",
        "hetero_cxl_accelerator",
        "isometric_3d_scene_pipeline",
        # v2.7.0 deleted low-density v2.6.0 pairs
        "trajectory_curriculum_agent",
        "spectral_causal_alignment",
        "multimodal_video_condenser",
        "twophase_graph_retrieval",
        "sim2real_embodied_world",
        "progressive_flow_diffusion",
        "speculative_tree_kernel",
        "physics_neural_radiance_optics",
        "bento_3d_scene_composer",
        "adaptive_data_curriculum_engine",
        "elastic_cluster_fabric",
    )

    def test_all_23_canonical_drawio_files_pass_structural_validation_and_zero_svg_text(self) -> None:
        examples_dir = ROOT / "examples"
        self.assertTrue(examples_dir.is_dir(), f"Missing examples directory: {examples_dir}")
        self.assertEqual(len(self.CANONICAL_DRAWIO_STEMS), 23)

        for stem in self.CANONICAL_DRAWIO_STEMS:
            drawio_file = examples_dir / f"{stem}.drawio"
            self.assertTrue(drawio_file.is_file(), f"Missing canonical example: {drawio_file.name}")
            raw = drawio_file.read_text(encoding="utf-8")
            errors = sanitize_drawio.validate_structure(raw)
            self.assertEqual(errors, [], f"Structural errors in {drawio_file.name}: {errors}")
            svg_with_text = _count_embedded_svg_text(raw)
            self.assertEqual(
                svg_with_text,
                0,
                f"Found {svg_with_text} embedded SVG(s) with <text> in {drawio_file.name}",
            )

        actual_stems = {p.stem for p in examples_dir.glob("*.drawio")}
        self.assertEqual(
            actual_stems,
            set(self.CANONICAL_DRAWIO_STEMS),
            f"examples/*.drawio does not match exact 23 canonical files: {sorted(actual_stems)}",
        )

    def test_all_24_showcase_pngs_exist_and_obsolete_files_removed(self) -> None:
        examples_dir = ROOT / "examples"
        showcase_dir = ROOT / "assets" / "showcase"
        self.assertTrue(showcase_dir.is_dir(), f"Missing showcase directory: {showcase_dir}")
        self.assertEqual(len(self.REQUIRED_SHOWCASE_PNGS), 24)

        for png_name in self.REQUIRED_SHOWCASE_PNGS:
            png_path = showcase_dir / png_name
            self.assertTrue(png_path.is_file(), f"Missing showcase PNG: {png_name}")
            self.assertGreater(png_path.stat().st_size, 0, f"Empty showcase PNG: {png_name}")
            self.assertEqual(
                png_path.read_bytes()[:8],
                b"\x89PNG\r\n\x1a\n",
                f"Invalid PNG signature in showcase asset: {png_name}",
            )

        legacy_drawios = list(examples_dir.glob("gold_*.drawio"))
        self.assertEqual(legacy_drawios, [], f"Legacy gold_*.drawio files still present: {legacy_drawios}")

        for stem in self.OBSOLETE_SHOWCASE_STEMS:
            for obsolete_path in (examples_dir / f"{stem}.drawio", showcase_dir / f"{stem}.png"):
                self.assertFalse(obsolete_path.exists(), f"Obsolete file still present: {obsolete_path}")


class TestReadmeShowcaseParity(unittest.TestCase):
    FORBIDDEN_JARGON = (
        ("CI passing", re.compile(r"\bCI\s+passing\b", re.IGNORECASE)),
        ("Gold", re.compile(r"\bGold\b", re.IGNORECASE)),
        ("\u91d1\u724c", re.compile(re.escape("\u91d1\u724c"))),
        ("Replica", re.compile(r"\bReplicas?\b", re.IGNORECASE)),
        ("\u590d\u523b", re.compile(re.escape("\u590d\u523b"))),
        ("5.0/5.0", re.compile(re.escape("5.0/5.0"))),
    )

    def test_bilingual_readmes_showcase_links_and_forbidden_jargon(self) -> None:
        ref_re = re.compile(r"(?:assets/showcase/[A-Za-z0-9_.-]+\.png|examples/[A-Za-z0-9_.-]+\.drawio)")

        for readme_name in ("README.md", "README_zh.md"):
            readme_path = ROOT / readme_name
            self.assertTrue(readme_path.is_file(), f"Missing {readme_name}")
            content = readme_path.read_text(encoding="utf-8")

            # Must reference all 20 showcase PNGs + architecture.png + comparison_before_after.png (22 total)
            for png_name in TestExamplesIntegrity.REQUIRED_SHOWCASE_PNGS:
                rel = f"assets/showcase/{png_name}"
                self.assertIn(rel, content, f"{readme_name} missing required showcase reference: {rel}")

            # Must reference all 21 canonical editable .drawio examples
            for stem in TestExamplesIntegrity.CANONICAL_DRAWIO_STEMS:
                rel = f"examples/{stem}.drawio"
                self.assertIn(rel, content, f"{readme_name} missing required example reference: {rel}")

            # Zero broken local file links among assets/showcase/*.png & examples/*.drawio
            refs = sorted(set(ref_re.findall(content)))
            self.assertGreaterEqual(len(refs), 47, f"Too few showcase/example links found in {readme_name}")
            for rel_path in refs:
                self.assertTrue(
                    (ROOT / rel_path).is_file(),
                    f"Broken showcase/example link in {readme_name}: {rel_path}",
                )

            # Zero forbidden jargon
            for label, pattern in self.FORBIDDEN_JARGON:
                match = pattern.search(content)
                self.assertIsNone(
                    match,
                    f"Forbidden jargon '{label}' found in {readme_name}: {match.group(0) if match else ''}",
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
