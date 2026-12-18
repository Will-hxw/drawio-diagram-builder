#!/usr/bin/env python3
"""Zero-dependency CCF-A publication-grade draw.io parametric authoring engine.

Provides composable design axes (`theme_overrides`), 8 calibrated open Starter
Seeds (5 canonical profiles + 3 v2 seeds: scholarly_minimalist,
isometric_morandi, editorial_narrative; plus 6 backward-compatible legacy
aliases), Bang Wong's color-blind-safe OKABE_ITO_PALETTE, spatial NodeRef
anchors, 8px grid-snapped layout helpers (fit_zone, align_row, align_col,
auto_spread_ports), deterministic Times New Roman LaTeX-to-HTML math_label(),
27 high-density scientific primitives (including 3D isometric cuboids/cylinders/
prisms, bowtie adapters, chevron timelines, trajectory node chains, inline
sparkplots, residual skip rails, hollow block arrows, and smooth bezier curly
braces), 80 native multi-tone academic SVG icons, transparent offset edge
labels, and atomic .drawio serialization.
"""

from __future__ import annotations

import base64
import colorsys
import copy
import html
import importlib
import importlib.util
import math
import os
import re
import struct
import tempfile
import urllib.parse
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple, Union

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
ICONS_DIR = SKILL_DIR / "assets" / "icons"

# ---------------------------------------------------------------------------
# Composable Starter Seeds (NOT a closed fixed set; override any design axis
# via Diagram(..., theme_overrides={...})) + 6 Backward-Compatible Aliases.
# Calibrated from pixel-level sampling of 25 S-tier top-venue figures.
# ---------------------------------------------------------------------------

CANONICAL_PROFILES: Tuple[str, ...] = (
    "vivid_academic",
    "classic_serif_sharp",
    "editorial_warm",
    "clean_modern",
    "crisp_systems",
)

V2_STARTER_SEEDS: Tuple[str, ...] = (
    "scholarly_minimalist",
    "isometric_morandi",
    "editorial_narrative",
)

STARTER_SEEDS: Tuple[str, ...] = CANONICAL_PROFILES + V2_STARTER_SEEDS

# Bang Wong / Okabe-Ito 8-color color-blind-safe palette (Nature Methods, 2011).
OKABE_ITO_PALETTE: Dict[str, str] = {
    "orange": "#E69F00",
    "sky_blue": "#56B4E9",
    "bluish_green": "#009E73",
    "yellow": "#F0E442",
    "blue": "#0072B2",
    "vermilion": "#D55E00",
    "reddish_purple": "#CC79A7",
    "black": "#000000",
}

LEGACY_PROFILE_ALIASES: Dict[str, str] = {
    "ccf_precision": "vivid_academic",
    "editorial_pipeline": "editorial_warm",
    "swiss_math": "classic_serif_sharp",
    "morandi_contrast": "clean_modern",
    "embodied_hybrid": "clean_modern",
    "modern_systems": "crisp_systems",
}

PROFILES: Dict[str, Dict[str, Any]] = {
    # ------------------------------------------------------------------
    # 1. vivid_academic -- Gold #1 (CCF-Adapter) + CronusVLA + ReCast
    # ------------------------------------------------------------------
    "vivid_academic": {
        "canvas_bg": "#FFFFFF",
        "font_family": "Arial",
        "math_font": "Times New Roman",
        "mono_font": "Consolas, JetBrains Mono, monospace",
        "text_primary": "#000000",
        "text_secondary": "#333333",
        "edge_color": "#000000",
        "edge_label_bg": "none",
        "default_stroke_width": 1.8,
        "stroke_width": 1.8,
        "zone_stroke_width": 1.6,
        "corner_mode": "apple",
        "arc_size": 16,
        "zone_arc_size": 18,
        "pill_arc_size": 50,
        "font_scale": {
            "L1_panel": 18,
            "L2_node": 14.5,
            "L3_edge": 12.5,
            "L4_card": 11.5,
        },
        "backing_colors": {
            "warm": "#FFEFE9",
            "pink": "#FFEFE9",
            "cool": "#E6F0FA",
            "blue": "#E6F0FA",
            "green": "#E4F1DB",
            "amber": "#FFF8E7",
            "lavender": "#F3EEFA",
            "neutral": "#F1F2F1",
        },
        "roles": {
            "primary": {"fill": "#7FBAFF", "stroke": "#000000", "font": "#000000"},
            "secondary": {"fill": "#F29B9E", "stroke": "#000000", "font": "#000000"},
            "accent": {"fill": "#FFECC1", "stroke": "#000000", "font": "#000000"},
            "accent_alt": {"fill": "#FFF3B0", "stroke": "#000000", "font": "#000000"},
            "warm_pill": {"fill": "#F3B59B", "stroke": "#000000", "font": "#000000"},
            "cool_pill": {"fill": "#BDDCF7", "stroke": "#000000", "font": "#000000"},
            "beige_pill": {"fill": "#EFDECF", "stroke": "#000000", "font": "#000000"},
            "success": {"fill": "#BCDBA6", "stroke": "#000000", "font": "#000000"},
            "lime": {"fill": "#E5F3A6", "stroke": "#000000", "font": "#000000"},
            "lemon": {"fill": "#FEFCC1", "stroke": "#000000", "font": "#000000"},
            "neutral": {"fill": "#EBEBEB", "stroke": "#000000", "font": "#000000"},
            "embed": {"fill": "#E0DEDA", "stroke": "#90918E", "font": "#000000"},
            "danger": {"fill": "#FFF0F0", "stroke": "#C00000", "font": "#C00000"},
            "purple": {"fill": "#E6D9F5", "stroke": "#000000", "font": "#000000"},
            "coarse_box": {"fill": "#FFF9F3", "stroke": "#EB918B", "font": "#EB918B"},
            "fine_box": {"fill": "#EFF6F9", "stroke": "#6089BD", "font": "#6089BD"},
            "zone": {"fill": "#FFFFFF", "stroke": "#A9A9A9", "font": "#000000"},
            "zone_warm": {"fill": "#FFEFE9", "stroke": "#EB918B", "font": "#DC9591"},
            "zone_cool": {"fill": "#E6F0FA", "stroke": "#6089BD", "font": "#5E88B5"},
            "zone_green": {"fill": "#E4F1DB", "stroke": "#8BD3AB", "font": "#2E6B47"},
            "card": {"fill": "#FFFFFF", "stroke": "#000000", "font": "#000000"},
            "code": {"fill": "#F7F7F7", "stroke": "#90918E", "font": "#000000"},
        },
        "ramps": {
            "tokens_cyan": ["#A1DBE8", "#A9D1CA", "#8BAABE"],
            "tokens_orange": ["#FFDD9D", "#FEDFB6", "#FFD073", "#FFEA9E"],
        },
        "semantic_arrows": {
            "coarse": "#EB918B",
            "fine": "#6089BD",
            "alert": "#C00000",
        },
    },
    # ------------------------------------------------------------------
    # 2. classic_serif_sharp -- Gold #3 (Knowledge Mining) + Metis Fig2
    # ------------------------------------------------------------------
    "classic_serif_sharp": {
        "canvas_bg": "#FFFFFF",
        "font_family": "Times New Roman",
        "math_font": "Times New Roman",
        "mono_font": "Consolas, Courier New, monospace",
        "text_primary": "#000000",
        "text_secondary": "#333333",
        "edge_color": "#000000",
        "edge_label_bg": "none",
        "default_stroke_width": 1.5,
        "stroke_width": 1.5,
        "zone_stroke_width": 1.5,
        "corner_mode": "sharp",
        "arc_size": 0,
        "zone_arc_size": 8,
        "pill_arc_size": 50,
        "font_scale": {
            "L1_panel": 18,
            "L2_node": 14.5,
            "L3_edge": 12.5,
            "L4_card": 11.5,
        },
        "backing_colors": {
            "neutral": "#F8F8F8",
            "inner": "#F2F2F2",
            "warm": "#FDF6EE",
            "cool": "#EEF4FB",
            "blue": "#EEF4FB",
            "green": "#F1F6EC",
            "amber": "#FBF7E9",
        },
        "roles": {
            "primary": {"fill": "#BED7EF", "stroke": "#000000", "font": "#000000"},
            "secondary": {"fill": "#D7DDEC", "stroke": "#000000", "font": "#000000"},
            "accent": {"fill": "#FFC025", "stroke": "#000000", "font": "#000000"},
            "accent_org": {"fill": "#F87903", "stroke": "#000000", "font": "#000000"},
            "success": {"fill": "#65A33F", "stroke": "#000000", "font": "#000000"},
            "neutral": {"fill": "#F1F2ED", "stroke": "#000000", "font": "#000000"},
            "hist_bar": {"fill": "#D2D2E6", "stroke": "#000000", "font": "#000000"},
            "domain_prev": {"fill": "#D2CECF", "stroke": "#000000", "font": "#000000"},
            "domain_cur": {"fill": "#DBE4F2", "stroke": "#000000", "font": "#000000"},
            "domain_next": {"fill": "#E5ECDE", "stroke": "#000000", "font": "#000000"},
            "danger": {"fill": "#FCE8E8", "stroke": "#B5150B", "font": "#B5150B"},
            "purple": {"fill": "#D2D2E6", "stroke": "#000000", "font": "#000000"},
            "zone": {"fill": "#FFFFFF", "stroke": "#000000", "font": "#000000"},
            "zone_inner": {"fill": "#F8F8F8", "stroke": "#737373", "font": "#000000"},
            "zone_warm": {"fill": "#FDF6EE", "stroke": "#737373", "font": "#000000"},
            "zone_cool": {"fill": "#EEF4FB", "stroke": "#737373", "font": "#000000"},
            "zone_green": {"fill": "#F1F6EC", "stroke": "#737373", "font": "#000000"},
            "card": {"fill": "#FFFFFF", "stroke": "#000000", "font": "#000000"},
            "code": {"fill": "#F2F2F2", "stroke": "#000000", "font": "#000000"},
        },
        "ramps": {
            "prompt_green": ["#D1E7C2", "#A1D086", "#65A33F"],
            "prompt_yellow": ["#FFEDC2", "#FFDD83", "#FFC025"],
            "prompt_orange": ["#FED9B9", "#FEC083", "#F87903"],
            "matrix_gray": [
                "#FFFFFF", "#F6F6F6", "#E7E7E7", "#D2CECF",
                "#B4B4B4", "#969696", "#727272", "#505050",
            ],
            "feature_dots": ["#8597B4", "#B1BAC4", "#D6DDE3", "#DEE4F6", "#F5F9F8"],
        },
        "hatched_presets": {
            "fused_orange": {"fill": "#FED9B9", "stripe": "#F87903", "stroke": "#000000"},
            "aligned_gold": {"fill": "#FFDD83", "stripe": "#F87903", "stroke": "#000000"},
        },
    },
    # ------------------------------------------------------------------
    # 3. editorial_warm -- Gold #2 (Handdrawn RL) + VideoSearcher + Metis
    # ------------------------------------------------------------------
    "editorial_warm": {
        "canvas_bg": "#FFFFFF",
        "font_family": "Comic Sans MS",
        "math_font": "Times New Roman",
        "mono_font": "Consolas, Courier New, monospace",
        "text_primary": "#000000",
        "text_secondary": "#585858",
        "edge_color": "#7F7F7F",
        "edge_label_bg": "none",
        "default_stroke_width": 1.6,
        "stroke_width": 1.6,
        "zone_stroke_width": 1.2,
        "corner_mode": "apple",
        "arc_size": 16,
        "zone_arc_size": 18,
        "pill_arc_size": 50,
        "font_scale": {
            "L1_panel": 18,
            "L2_node": 14.5,
            "L3_edge": 12.5,
            "L4_card": 11.5,
        },
        "backing_colors": {
            "warm": "#FEFBF6",
            "cool": "#EBF2FC",
            "blue": "#EBF2FC",
            "green": "#EEF7E8",
            "neutral": "#F2F2F2",
            "rose": "#FBE9EB",
            "pink": "#FBE9EB",
            "amber": "#FEF3CF",
        },
        "roles": {
            "primary": {"fill": "#EBF5FE", "stroke": "#4C72A0", "font": "#1B4F72"},
            "primary_hi": {"fill": "#DAE1F4", "stroke": "#205E93", "font": "#205E93"},
            "secondary": {"fill": "#FBE1D4", "stroke": "#C09C89", "font": "#000000"},
            "accent": {"fill": "#FEFBF6", "stroke": "#D4A790", "font": "#D97228"},
            "success": {"fill": "#FFFFFF", "stroke": "#6A884E", "font": "#000000"},
            "success_bg": {"fill": "#EEF5E9", "stroke": "#6A884E", "font": "#2F5E24"},
            "neutral": {"fill": "#F2F2F2", "stroke": "#7E7E7E", "font": "#000000"},
            "danger": {"fill": "#FFFFFF", "stroke": "#B5150B", "font": "#B5150B"},
            "purple": {"fill": "#F5F2F7", "stroke": "#6762E3", "font": "#3F3A9E"},
            "zone": {"fill": "#FFFFFF", "stroke": "#7E7E7E", "font": "#000000"},
            "zone_warm": {"fill": "#FEFBF6", "stroke": "#D4A790", "font": "#C25E18"},
            "zone_cool": {"fill": "#EBF2FC", "stroke": "#205E93", "font": "#205E93"},
            "zone_green": {"fill": "#EEF7E8", "stroke": "#6A884E", "font": "#2F5E24"},
            "card": {"fill": "#FFFFFF", "stroke": "#8C8C8C", "font": "#000000"},
            "code": {"fill": "#F2F2F2", "stroke": "#9E9E9E", "font": "#000000"},
            "highlight": {"fill": "#E6F0F9", "stroke": "none", "font": "#000000"},
        },
        "semantic_arrows": {
            "blue": "#4C72A0",
            "warm": "#C87C4B",
            "brown": "#AD5818",
            "green": "#799C67",
            "red": "#B5150B",
        },
    },
    # ------------------------------------------------------------------
    # 4. clean_modern -- Z-Image Fig10 + RayZer Fig3 + MinerU2.5 + EponaX
    # ------------------------------------------------------------------
    "clean_modern": {
        "canvas_bg": "#FFFFFF",
        "font_family": "Helvetica, Arial",
        "math_font": "Times New Roman",
        "mono_font": "JetBrains Mono, Consolas, monospace",
        "text_primary": "#19212D",
        "text_secondary": "#555B66",
        "edge_color": "#19212D",
        "edge_label_bg": "none",
        "default_stroke_width": 1.4,
        "stroke_width": 1.4,
        "zone_stroke_width": 1.3,
        "corner_mode": "apple",
        "arc_size": 18,
        "zone_arc_size": 22,
        "pill_arc_size": 50,
        "font_scale": {
            "L1_panel": 18,
            "L2_node": 14.5,
            "L3_edge": 12.5,
            "L4_card": 11.5,
        },
        "backing_colors": {
            "cool": "#F3F7FC",
            "blue": "#F3F7FC",
            "mint": "#F6FFFB",
            "green": "#F6FFFB",
            "lavender": "#FAF6FF",
            "warm": "#FFF7F2",
            "pink": "#FFF7F2",
            "neutral": "#F2F2F2",
            "grid": "#FAFAFA",
        },
        "roles": {
            "primary": {"fill": "#83CAEB", "stroke": "#19212D", "font": "#19212D"},
            "primary_lt": {"fill": "#D2DDFF", "stroke": "#19212D", "font": "#19212D"},
            "secondary": {"fill": "#FFD0D7", "stroke": "#19212D", "font": "#19212D"},
            "orchid": {"fill": "#E49EDD", "stroke": "#D76DCC", "font": "#FFFFFF"},
            "accent": {"fill": "#F3B183", "stroke": "#19212D", "font": "#19212D"},
            "cream": {"fill": "#FFF0DC", "stroke": "#19212D", "font": "#19212D"},
            "success": {"fill": "#8ED973", "stroke": "#47B636", "font": "#FFFFFF"},
            "success_lt": {"fill": "#BAD6A9", "stroke": "#19212D", "font": "#19212D"},
            "purple": {"fill": "#EDE3FF", "stroke": "#19212D", "font": "#19212D"},
            "neutral": {"fill": "#D9D9D9", "stroke": "#19212D", "font": "#19212D"},
            "danger": {"fill": "#FFE3E6", "stroke": "#C00000", "font": "#C00000"},
            "zone": {"fill": "#F3F7FC", "stroke": "#71A4C6", "font": "#19212D"},
            "zone_warm": {"fill": "#FFF7F2", "stroke": "#E97031", "font": "#8C3B10"},
            "zone_cool": {"fill": "#F5FAFF", "stroke": "#46B0E0", "font": "#105BAE"},
            "zone_green": {"fill": "#F6FFFB", "stroke": "#47B636", "font": "#1E6B24"},
            "card": {"fill": "#FFFFFF", "stroke": "#314B70", "font": "#19212D"},
            "code": {"fill": "#F5F7FA", "stroke": "#90ABCA", "font": "#19212D"},
        },
        "semantic_arrows": {
            "blue": "#105BAE",
            "purple": "#7030A0",
            "green": "#47B636",
            "red": "#C00000",
        },
    },
    # ------------------------------------------------------------------
    # 5. crisp_systems -- DeepSeek-V3.2 Fig2 + ReCast + Top MLSys
    # ------------------------------------------------------------------
    "crisp_systems": {
        "canvas_bg": "#FFFFFF",
        "font_family": "Arial, Helvetica",
        "math_font": "Times New Roman",
        "mono_font": "JetBrains Mono, Consolas, monospace",
        "text_primary": "#000000",
        "text_secondary": "#444546",
        "edge_color": "#000000",
        "edge_label_bg": "none",
        "default_stroke_width": 1.6,
        "stroke_width": 1.6,
        "zone_stroke_width": 1.4,
        "corner_mode": "sharp",
        "arc_size": 4,
        "zone_arc_size": 10,
        "pill_arc_size": 50,
        "font_scale": {
            "L1_panel": 18,
            "L2_node": 14.5,
            "L3_edge": 12.5,
            "L4_card": 11.5,
        },
        "backing_colors": {
            "neutral": "#F1F2F1",
            "cool": "#EFF4FA",
            "blue": "#EFF4FA",
            "green": "#EFF9ED",
            "warm": "#FBF4F0",
            "white": "#FFFFFF",
        },
        "roles": {
            "primary": {"fill": "#C0E7B8", "stroke": "#000000", "font": "#000000"},
            "primary_hi": {"fill": "#DAFB84", "stroke": "#000000", "font": "#000000"},
            "secondary": {"fill": "#D7E2EB", "stroke": "#162C51", "font": "#162C51"},
            "accent": {"fill": "#2D75B6", "stroke": "#162C51", "font": "#FFFFFF"},
            "success": {"fill": "#C0E7B8", "stroke": "#2F701A", "font": "#2F701A"},
            "neutral": {"fill": "#CFD2D5", "stroke": "#000000", "font": "#000000"},
            "baseline": {"fill": "#FFFFFF", "stroke": "#000000", "font": "#000000"},
            "danger": {"fill": "#FFFFFF", "stroke": "#C00000", "font": "#C00000"},
            "purple": {"fill": "#E8E4F3", "stroke": "#3F3A68", "font": "#162C51"},
            "zone": {"fill": "#F1F2F1", "stroke": "#545454", "font": "#000000"},
            "zone_cool": {"fill": "#EFF4FA", "stroke": "#6E91B6", "font": "#162C51"},
            "zone_warm": {"fill": "#FBF4F0", "stroke": "#DB7B77", "font": "#8F2420"},
            "zone_green": {"fill": "#EFF9ED", "stroke": "#2F701A", "font": "#2F701A"},
            "card": {"fill": "#FFFFFF", "stroke": "#000000", "font": "#000000"},
            "code": {"fill": "#F5F5F5", "stroke": "#545454", "font": "#000000"},
        },
        "semantic_arrows": {
            "baseline": "#000000",
            "innovation": "#9EDB95",
            "control": "#2D75B6",
            "gradient": "#C00000",
        },
    },
    # ------------------------------------------------------------------
    # 6. scholarly_minimalist -- Gold #8 (GLIC) / Kimi K3 / Transformer
    #    Open starter seed: 70-84% white ground, regular serif, 1.1px ink.
    # ------------------------------------------------------------------
    "scholarly_minimalist": {
        "canvas_bg": "#FFFFFF",
        "font_family": "Times New Roman",
        "math_font": "Times New Roman",
        "mono_font": "Consolas, Courier New, monospace",
        "text_primary": "#111827",
        "text_secondary": "#4B5563",
        "edge_color": "#1F2937",
        "edge_label_bg": "none",
        "default_stroke_width": 1.1,
        "stroke_width": 1.1,
        "zone_stroke_width": 1.0,
        "corner_mode": "geometric",
        "arc_size": 8,
        "zone_arc_size": 8,
        "pill_arc_size": 50,
        "default_bold": False,
        "soft_shadow": False,
        "font_scale": {
            "L1_panel": 18,
            "L2_node": 14,
            "L3_edge": 12,
            "L4_card": 11,
        },
        "backing_colors": {
            "neutral": "#F8FAFC",
            "cool": "#F3F8FD",
            "blue": "#F3F8FD",
            "warm": "#FDF7F3",
            "green": "#F3F9F2",
            "amber": "#FDFBF0",
            "lavender": "#F6F4FC",
            "white": "#FFFFFF",
        },
        "roles": {
            "primary": {"fill": "#DCEBF8", "stroke": "#2D3748", "font": "#111827"},
            "secondary": {"fill": "#FCE4D6", "stroke": "#2D3748", "font": "#111827"},
            "accent": {"fill": "#FFF3CC", "stroke": "#2D3748", "font": "#111827"},
            "success": {"fill": "#E2F0D9", "stroke": "#2D3748", "font": "#111827"},
            "purple": {"fill": "#E6E2F5", "stroke": "#2D3748", "font": "#111827"},
            "rose": {"fill": "#F6D2CE", "stroke": "#2D3748", "font": "#111827"},
            "neutral": {"fill": "#F2F4F7", "stroke": "#2D3748", "font": "#111827"},
            "baseline": {"fill": "#FFFFFF", "stroke": "#2D3748", "font": "#111827"},
            "danger": {"fill": "#FEF2F2", "stroke": "#991B1B", "font": "#991B1B"},
            "zone": {"fill": "#FFFFFF", "stroke": "#64748B", "font": "#111827"},
            "zone_cool": {"fill": "#F7FAFD", "stroke": "#64748B", "font": "#111827"},
            "zone_warm": {"fill": "#FDF9F6", "stroke": "#8B6F63", "font": "#111827"},
            "zone_green": {"fill": "#F6FAF5", "stroke": "#5F7A61", "font": "#111827"},
            "card": {"fill": "#FFFFFF", "stroke": "#2D3748", "font": "#111827"},
            "code": {"fill": "#F8FAFC", "stroke": "#64748B", "font": "#111827"},
        },
        "semantic_arrows": {
            "residual": "#7C3A45",
            "main": "#1F2937",
            "ghost": "#9CA3AF",
            "accent": "#3B6E9C",
        },
    },
    # ------------------------------------------------------------------
    # 7. isometric_morandi -- Gold #7 (SEGD TIR) / Gold #9 / Gold #6 / DeepMind
    #    Open starter seed: muted Morandi palette + tinted 1.1px strokes.
    # ------------------------------------------------------------------
    "isometric_morandi": {
        "canvas_bg": "#FFFFFF",
        "font_family": "Times New Roman",
        "math_font": "Times New Roman",
        "mono_font": "Consolas, Courier New, monospace",
        "text_primary": "#273036",
        "text_secondary": "#5A6770",
        "edge_color": "#4A5568",
        "edge_label_bg": "none",
        "default_stroke_width": 1.1,
        "stroke_width": 1.1,
        "zone_stroke_width": 1.1,
        "corner_mode": "geometric",
        "arc_size": 8,
        "zone_arc_size": 12,
        "pill_arc_size": 50,
        "soft_shadow": False,
        "font_scale": {
            "L1_panel": 18,
            "L2_node": 14,
            "L3_edge": 12.5,
            "L4_card": 11.5,
        },
        "backing_colors": {
            "warm": "#FBF7F3",
            "cool": "#EFF4F7",
            "blue": "#EFF4F7",
            "sage": "#EEF3EE",
            "green": "#EEF3EE",
            "rose": "#F9F0F0",
            "lavender": "#F3F1F8",
            "sand": "#FAF5EA",
            "neutral": "#F3F4F5",
        },
        "roles": {
            "primary": {"fill": "#D3E7E3", "stroke": "#6E9A92", "font": "#233A36"},
            "secondary": {"fill": "#D6B8B8", "stroke": "#A87B7C", "font": "#3D2425"},
            "steel": {"fill": "#BBC8D4", "stroke": "#6C8499", "font": "#243442"},
            "terracotta": {"fill": "#E6C3A5", "stroke": "#B88156", "font": "#4A2E19"},
            "olive": {"fill": "#D7DAB9", "stroke": "#8C9464", "font": "#363B1F"},
            "accent": {"fill": "#F5E2A8", "stroke": "#BA9B4F", "font": "#453612"},
            "success": {"fill": "#D2E5D0", "stroke": "#789C75", "font": "#253D24"},
            "purple": {"fill": "#D9D4E7", "stroke": "#8C82AD", "font": "#322B47"},
            "neutral": {"fill": "#E6E8EA", "stroke": "#7B858E", "font": "#273036"},
            "danger": {"fill": "#F5DFDF", "stroke": "#B56565", "font": "#7C2D2D"},
            "zone": {"fill": "#FFFFFF", "stroke": "#8A99A6", "font": "#273036"},
            "zone_cool": {"fill": "#EFF5F8", "stroke": "#6D8CA6", "font": "#2B465E"},
            "zone_warm": {"fill": "#FAF2EC", "stroke": "#B98A8B", "font": "#6E3F40"},
            "zone_green": {"fill": "#EFF5EF", "stroke": "#7DA8A0", "font": "#2D544D"},
            "card": {"fill": "#FFFFFF", "stroke": "#8A99A6", "font": "#273036"},
            "code": {"fill": "#F5F6F7", "stroke": "#8A99A6", "font": "#273036"},
        },
        "semantic_arrows": {
            "sage": "#6E9A92",
            "terracotta": "#B88156",
            "steel": "#6C8499",
            "rose": "#A87B7C",
            "olive": "#8C9464",
        },
    },
    # ------------------------------------------------------------------
    # 8. editorial_narrative -- Gold #4 (SBSD) / Gold #5 (AlignOPSD)
    #    Open starter seed: emerald-teal & royal violet banners + soft cards.
    # ------------------------------------------------------------------
    "editorial_narrative": {
        "canvas_bg": "#FFFFFF",
        "font_family": "Trebuchet MS, Segoe UI, Arial",
        "math_font": "Times New Roman",
        "mono_font": "Consolas, JetBrains Mono, monospace",
        "text_primary": "#1F2937",
        "text_secondary": "#4B5563",
        "edge_color": "#475569",
        "edge_label_bg": "none",
        "default_stroke_width": 1.15,
        "stroke_width": 1.15,
        "zone_stroke_width": 1.4,
        "corner_mode": "apple",
        "arc_size": 14,
        "zone_arc_size": 16,
        "pill_arc_size": 50,
        "soft_shadow": True,
        "font_scale": {
            "L1_panel": 18,
            "L2_node": 14,
            "L3_edge": 12,
            "L4_card": 11.5,
        },
        "backing_colors": {
            "emerald": "#EBF5F0",
            "green": "#EBF5F0",
            "teal": "#EBF6F7",
            "cool": "#EBF6F7",
            "blue": "#EEF4FB",
            "violet": "#F3EFFA",
            "purple": "#F3EFFA",
            "warm": "#FBF5EE",
            "neutral": "#F4F6F8",
        },
        "roles": {
            "primary": {"fill": "#E9F4EE", "stroke": "#346959", "font": "#1E4337"},
            "primary_banner": {"fill": "#346959", "stroke": "#285447", "font": "#FFFFFF"},
            "secondary": {"fill": "#F3EDF9", "stroke": "#6B4C88", "font": "#3E2854"},
            "secondary_banner": {"fill": "#6B4C88", "stroke": "#553B6E", "font": "#FFFFFF"},
            "accent": {"fill": "#EBF6F7", "stroke": "#2B7A78", "font": "#1C4F4E"},
            "lavender_pill": {"fill": "#A48CBC", "stroke": "#6B4C88", "font": "#FFFFFF"},
            "success": {"fill": "#DCFCE7", "stroke": "#16A34A", "font": "#14532D"},
            "warm": {"fill": "#FEF3E6", "stroke": "#C4844D", "font": "#6B3F1B"},
            "purple": {"fill": "#F3F0FA", "stroke": "#634B96", "font": "#3B2963"},
            "neutral": {"fill": "#F3F4F6", "stroke": "#94A3B8", "font": "#1F2937"},
            "danger": {"fill": "#FEE2E2", "stroke": "#DC2626", "font": "#991B1B"},
            "zone": {"fill": "#FFFFFF", "stroke": "#CBD5E1", "font": "#1F2937"},
            "zone_green": {"fill": "#F4FAF7", "stroke": "#346959", "font": "#346959"},
            "zone_cool": {"fill": "#EBF6F7", "stroke": "#79B4B7", "font": "#2B7A78"},
            "zone_purple": {"fill": "#F7F3FC", "stroke": "#6B4C88", "font": "#6B4C88"},
            "zone_warm": {"fill": "#FDF7F0", "stroke": "#C8946B", "font": "#8C532A"},
            "card": {"fill": "#FFFFFF", "stroke": "#CBD5E1", "font": "#1F2937"},
            "code": {"fill": "#F8FAFC", "stroke": "#94A3B8", "font": "#1F2937"},
        },
        "semantic_arrows": {
            "emerald": "#346959",
            "violet": "#6B4C88",
            "teal": "#2B7A78",
            "pass": "#16A34A",
            "fail": "#DC2626",
        },
    },
}

# Register backward-compatible legacy profile names directly in PROFILES.
for _legacy_name, _canonical_name in LEGACY_PROFILE_ALIASES.items():
    PROFILES[_legacy_name] = PROFILES[_canonical_name]

_BADGE_PRESETS: Dict[str, Tuple[str, str, str]] = {
    "frozen": ("frozen-snowflake", "#2563EB", "*"),
    "trainable": ("trainable-flame", "#E52521", "^"),
    "tunable": ("trainable-flame", "#E52521", "^"),
    "locked": ("locked-padlock", "#475569", "L"),
    "stop_grad": ("stop-gradient", "#DC2626", "\u2298"),
}

# ---------------------------------------------------------------------------
# Deterministic LaTeX -> Times New Roman draw.io HTML math renderer
# ---------------------------------------------------------------------------

_MATH_SYMBOLS: Dict[str, str] = {
    "alpha": "\u03b1", "beta": "\u03b2", "gamma": "\u03b3", "delta": "\u03b4",
    "epsilon": "\u03f5", "varepsilon": "\u03b5", "zeta": "\u03b6", "eta": "\u03b7",
    "theta": "\u03b8", "vartheta": "\u03d1", "iota": "\u03b9", "kappa": "\u03ba",
    "lambda": "\u03bb", "mu": "\u03bc", "nu": "\u03bd", "xi": "\u03be",
    "pi": "\u03c0", "varpi": "\u03d6", "rho": "\u03c1", "varrho": "\u03f1",
    "sigma": "\u03c3", "varsigma": "\u03c2", "tau": "\u03c4", "upsilon": "\u03c5",
    "phi": "\u03d5", "varphi": "\u03c6", "chi": "\u03c7", "psi": "\u03c8", "omega": "\u03c9",
    "Gamma": "\u0393", "Delta": "\u0394", "Theta": "\u0398", "Lambda": "\u039b",
    "Xi": "\u039e", "Pi": "\u03a0", "Sigma": "\u03a3", "Upsilon": "\u03a5",
    "Phi": "\u03a6", "Psi": "\u03a8", "Omega": "\u03a9",
    "oplus": "\u2295", "otimes": "\u2297", "odot": "\u2299", "ominus": "\u2296",
    "oslash": "\u2298", "circledast": "\u229b",
    "nabla": "\u2207", "partial": "\u2202", "infty": "\u221e",
    "emptyset": "\u2205", "varnothing": "\u2205",
    "sum": "\u2211", "prod": "\u220f", "int": "\u222b", "ell": "\u2113",
    "top": "\u22a4", "intercal": "\u22a4", "perp": "\u22a5",
    "in": "\u2208", "notin": "\u2209", "subset": "\u2282", "subseteq": "\u2286",
    "supset": "\u2283", "supseteq": "\u2287", "cup": "\u222a", "cap": "\u2229",
    "setminus": "\u2216",
    "leftarrow": "\u2190", "gets": "\u2190", "rightarrow": "\u2192", "to": "\u2192",
    "leftrightarrow": "\u2194", "Leftarrow": "\u21d0", "Rightarrow": "\u21d2",
    "implies": "\u21d2", "Leftrightarrow": "\u21d4", "iff": "\u21d4",
    "mapsto": "\u21a6", "uparrow": "\u2191", "downarrow": "\u2193",
    "leq": "\u2264", "le": "\u2264", "geq": "\u2265", "ge": "\u2265",
    "neq": "\u2260", "ne": "\u2260", "ll": "\u226a", "gg": "\u226b",
    "prime": "\u2032", "deg": "\u00b0",
    "approx": "\u2248", "equiv": "\u2261", "sim": "\u223c", "simeq": "\u2243", "propto": "\u221d",
    "times": "\u00d7", "cdot": "\u00b7", "cdots": "\u22ef", "ldots": "\u2026", "dots": "\u2026",
    "pm": "\u00b1", "mp": "\u2213", "div": "\u00f7", "circ": "\u2218",
    "star": "\u22c6", "ast": "\u2217", "dagger": "\u2020",
    "forall": "\u2200", "exists": "\u2203", "neg": "\u00ac", "lnot": "\u00ac",
    "land": "\u2227", "wedge": "\u2227", "lor": "\u2228", "vee": "\u2228",
    "langle": "\u27e8", "rangle": "\u27e9",
    "lfloor": "\u230a", "rfloor": "\u230b", "lceil": "\u2308", "rceil": "\u2309",
    "Vert": "\u2016", "lVert": "\u2016", "rVert": "\u2016",
    "vert": "|", "lvert": "|", "rvert": "|", "mid": "|",
    "quad": "&nbsp;&nbsp;", "qquad": "&nbsp;&nbsp;&nbsp;&nbsp;",
}

_MATH_OPERATORS = {
    "min", "max", "arg", "argmin", "argmax", "exp", "log", "ln", "sin", "cos",
    "tan", "tanh", "lim", "inf", "sup", "det", "dim", "Pr", "softmax", "sigmoid",
    "concat", "mean", "var", "std", "diag", "tr", "sign",
}

_MATHBB_MAP: Dict[str, str] = {
    "A": "\U0001d538", "B": "\U0001d539", "C": "\u2102", "D": "\U0001d53b",
    "E": "\U0001d53c", "F": "\U0001d53d", "G": "\U0001d53e", "H": "\u210d",
    "I": "\U0001d540", "J": "\U0001d541", "K": "\U0001d542", "L": "\U0001d543",
    "M": "\U0001d544", "N": "\u2115", "O": "\U0001d546", "P": "\u2119",
    "Q": "\u211a", "R": "\u211d", "S": "\U0001d54a", "T": "\U0001d54b",
    "U": "\U0001d54c", "V": "\U0001d54d", "W": "\U0001d54e", "X": "\U0001d54f",
    "Y": "\U0001d550", "Z": "\u2124",
}

_MATHSCR_MAP: Dict[str, str] = {
    "A": "\U0001d49c", "B": "\u212c", "C": "\U0001d49e", "D": "\U0001d49f",
    "E": "\u2130", "F": "\u2131", "G": "\U0001d4a2", "H": "\u210b",
    "I": "\u2110", "J": "\U0001d4a5", "K": "\U0001d4a6", "L": "\u2112",
    "M": "\u2133", "N": "\U0001d4a9", "O": "\U0001d4aa", "P": "\U0001d4ab",
    "Q": "\U0001d4ac", "R": "\u211b", "S": "\U0001d4ae", "T": "\U0001d4af",
    "U": "\U0001d4b0", "V": "\U0001d4b1", "W": "\U0001d4b2", "X": "\U0001d4b3",
    "Y": "\U0001d4b4", "Z": "\U0001d4b5",
}

_ACCENT_MARKS = {
    "hat": "&#770;",
    "tilde": "&#771;",
    "dot": "&#775;",
    "ddot": "&#776;",
    "vec": "&#8407;",
}

_PRECOMPOSED_HAT = {
    "a": "\u00e2", "c": "\u0109", "e": "\u00ea", "g": "\u011d", "h": "\u0125",
    "i": "\u00ee", "j": "\u0135", "o": "\u00f4", "s": "\u015d", "u": "\u00fb",
    "w": "\u0175", "y": "\u0177",
    "A": "\u00c2", "C": "\u0108", "E": "\u00ca", "G": "\u011c", "H": "\u0124",
    "I": "\u00ce", "J": "\u0134", "O": "\u00d4", "S": "\u015c", "U": "\u00db",
    "W": "\u0174", "Y": "\u0176",
}


def _read_math_arg(src: str, pos: int) -> Tuple[str, int]:
    n = len(src)
    while pos < n and src[pos] == " ":
        pos += 1
    if pos >= n:
        return "", pos
    if src[pos] == "{":
        depth, start, i = 0, pos + 1, pos
        while i < n:
            if src[i] == "\\" and i + 1 < n:
                i += 2
                continue
            if src[i] == "{":
                depth += 1
            elif src[i] == "}":
                depth -= 1
                if depth == 0:
                    return src[start:i], i + 1
            i += 1
        return src[start:], n
    if src[pos] == "\\":
        m = re.match(r"\\([A-Za-z]+|.)", src[pos:])
        if m:
            return m.group(0), pos + len(m.group(0))
    return src[pos], pos + 1


def _render_stacked_fraction(num_html: str, den_html: str) -> str:
    return (
        '<span style="display:inline-block;vertical-align:middle;text-align:center;line-height:1.12;">'
        f'<span style="display:block;border-bottom:1px solid currentColor;padding:0 3px;">{num_html}</span>'
        f'<span style="display:block;padding:0 3px;">{den_html}</span>'
        "</span>"
    )


def _render_math_ast(expr: str, italic_vars: bool = True, display: bool = False) -> str:
    out: List[str] = []
    n, i = len(expr), 0
    while i < n:
        ch = expr[i]
        if ch == "\\":
            m = re.match(r"\\([A-Za-z]+)", expr[i:])
            if m:
                cmd = m.group(1)
                i += len(m.group(0))
                if cmd == "mathbf":
                    arg, i = _read_math_arg(expr, i)
                    out.append(f"<b>{_render_math_ast(arg, False, display)}</b>")
                elif cmd in ("boldsymbol", "bm"):
                    arg, i = _read_math_arg(expr, i)
                    out.append(f"<b>{_render_math_ast(arg, True, display)}</b>")
                elif cmd in ("mathrm", "text", "textrm", "operatorname", "mathsf"):
                    arg, i = _read_math_arg(expr, i)
                    out.append(_render_math_ast(arg, False, display))
                elif cmd in ("mathit", "textit"):
                    arg, i = _read_math_arg(expr, i)
                    out.append(f"<i>{_render_math_ast(arg, False, display)}</i>")
                elif cmd in ("mathcal", "mathscr"):
                    arg, i = _read_math_arg(expr, i)
                    out.append(
                        "".join(
                            _MATHSCR_MAP.get(c, f"<i>{html.escape(c)}</i>")
                            for c in arg
                        )
                    )
                elif cmd == "mathbb":
                    arg, i = _read_math_arg(expr, i)
                    out.append(
                        "".join(
                            _MATHBB_MAP.get(c, f"<b>{html.escape(c)}</b>")
                            for c in arg
                        )
                    )
                elif cmd in ("bar", "overline"):
                    arg, i = _read_math_arg(expr, i)
                    inner = _render_math_ast(arg, italic_vars, display)
                    out.append(f'<span style="text-decoration:overline;">{inner}</span>')
                elif cmd in _ACCENT_MARKS:
                    arg, i = _read_math_arg(expr, i)
                    rendered = _render_math_ast(arg, italic_vars, display)
                    if cmd == "hat":
                        m_hat = re.fullmatch(r"(<(?:b|i)>)?([A-Za-z])(</(?:b|i)>)?", rendered)
                        if m_hat and m_hat.group(2) in _PRECOMPOSED_HAT:
                            rendered = (
                                f"{m_hat.group(1) or ''}"
                                f"{_PRECOMPOSED_HAT[m_hat.group(2)]}"
                                f"{m_hat.group(3) or ''}"
                            )
                            out.append(rendered)
                            continue
                    out.append(f"{rendered}{_ACCENT_MARKS[cmd]}")
                elif cmd in ("frac", "dfrac", "tfrac"):
                    num, i = _read_math_arg(expr, i)
                    den, i = _read_math_arg(expr, i)
                    num_r = _render_math_ast(num, italic_vars, display=False)
                    den_r = _render_math_ast(den, italic_vars, display=False)
                    if cmd == "dfrac" or (cmd == "frac" and display):
                        out.append(_render_stacked_fraction(num_r, den_r))
                    else:
                        out.append(f"({num_r})/({den_r})")
                elif cmd == "sqrt":
                    arg, i = _read_math_arg(expr, i)
                    inner = _render_math_ast(arg, italic_vars, display)
                    out.append(f"\u221a{inner}" if len(arg) <= 2 else f"\u221a({inner})")
                elif cmd in ("left", "right", "big", "Big", "bigg", "Bigg"):
                    continue
                elif cmd in _MATH_OPERATORS:
                    out.append(cmd)
                elif cmd in _MATH_SYMBOLS:
                    out.append(_MATH_SYMBOLS[cmd])
                else:
                    out.append(html.escape(cmd))
            elif i + 1 < n:
                esc = expr[i + 1]
                i += 2
                if esc in (",", ";", ":"):
                    out.append("&nbsp;" if esc != "," else "&#8201;")
                elif esc == "|":
                    out.append("\u2016")
                elif esc != "!":
                    out.append(html.escape(esc))
            else:
                i += 1
        elif ch in ("^", "_"):
            tag = "sup" if ch == "^" else "sub"
            arg, i = _read_math_arg(expr, i + 1)
            sub_it = italic_vars and not (arg.isalpha() and len(arg) > 1)
            out.append(f"<{tag}>{_render_math_ast(arg, sub_it, display=False)}</{tag}>")
        elif ch == "{":
            arg, i = _read_math_arg(expr, i)
            out.append(_render_math_ast(arg, italic_vars, display))
        elif ch.isalpha():
            j = i
            while j < n and expr[j].isalpha():
                j += 1
            word, i = expr[i:j], j
            out.append(
                f"<i>{word}</i>" if (italic_vars and len(word) == 1) else html.escape(word)
            )
        elif ch == "'":
            out.append("\u2032")
            i += 1
        else:
            out.append(html.escape(ch))
            i += 1
    return "".join(out)


def math_label(
    expr: str,
    font_family: str = "Times New Roman",
    color: Optional[str] = None,
    size: Optional[float] = None,
    display: bool = False,
) -> str:
    """Convert LaTeX math into crisp Times New Roman draw.io HTML rich text."""
    s = expr.strip()
    if len(s) >= 2 and s[0] == "$" and s[-1] == "$":
        s = s[1:-1].strip()
    elif s.startswith(r"\(") and s.endswith(r"\)"):
        s = s[2:-2].strip()
    body = _render_math_ast(s, italic_vars=True, display=display)
    attrs = [f'face="{html.escape(font_family, quote=True)}"']
    if color:
        attrs.append(f'color="{html.escape(color, quote=True)}"')
    if size is not None:
        attrs.append(f'style="font-size:{_fmt(size)}px;"')
    return f'<font {" ".join(attrs)}>{body}</font>'


# ---------------------------------------------------------------------------
# Pure-stdlib image dimension reader (PNG / JPEG / GIF / WEBP / SVG)
# ---------------------------------------------------------------------------

def _probe_image(path: Path) -> Tuple[str, float, float, bytes]:
    """Return (mime_subtype, width, height, raw_bytes) using stdlib only."""
    data = path.read_bytes()
    if path.suffix.lower() == ".svg" or data.lstrip().startswith(b"<svg") or b"<svg" in data[:512]:
        root = ET.fromstring(data.decode("utf-8", errors="ignore"))
        vb = root.get("viewBox")
        if vb:
            parts = [float(p) for p in re.split(r"[\s,]+", vb.strip()) if p]
            if len(parts) == 4 and parts[2] > 0 and parts[3] > 0:
                return "svg+xml", parts[2], parts[3], data
        w_s = re.sub(r"[^0-9.]", "", root.get("width") or "100") or "100"
        h_s = re.sub(r"[^0-9.]", "", root.get("height") or "100") or "100"
        return "svg+xml", max(1.0, float(w_s)), max(1.0, float(h_s)), data

    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
        return "png", float(w), float(h), data

    if data[:2] == b"\xff\xd8":
        i, n = 2, len(data)
        while i + 4 <= n:
            if data[i] != 0xFF:
                i += 1
                continue
            while i < n and data[i] == 0xFF:
                i += 1
            if i >= n:
                break
            marker = data[i]
            i += 1
            if marker in (0xD8, 0xD9) or (0xD0 <= marker <= 0xD7):
                continue
            if i + 2 > n:
                break
            seg_len = struct.unpack(">H", data[i : i + 2])[0]
            if (
                marker
                in (
                    0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                    0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF,
                )
                and i + 7 <= n
            ):
                h, w = struct.unpack(">HH", data[i + 3 : i + 7])
                return "jpeg", float(w), float(h), data
            i += seg_len

    if data[:6] in (b"GIF87a", b"GIF89a") and len(data) >= 10:
        w, h = struct.unpack("<HH", data[6:10])
        return "gif", float(w), float(h), data

    if data[:4] == b"RIFF" and data[8:12] == b"WEBP" and len(data) >= 30:
        chunk = data[12:16]
        if chunk == b"VP8 ":
            w, h = struct.unpack("<HH", data[26:30])
            return "webp", float(w & 0x3FFF), float(h & 0x3FFF), data
        if chunk == b"VP8L":
            b0, b1, b2, b3 = data[21:25]
            return (
                "webp",
                float(1 + (((b1 & 0x3F) << 8) | b0)),
                float(1 + (((b3 & 0x0F) << 10) | (b2 << 2) | ((b1 & 0xC0) >> 6))),
                data,
            )
        if chunk == b"VP8X":
            return (
                "webp",
                float(1 + int.from_bytes(data[24:27], "little")),
                float(1 + int.from_bytes(data[27:30], "little")),
                data,
            )

    raise ValueError(f"Unsupported or unreadable image format: {path}")


# ---------------------------------------------------------------------------
# Spatial Anchor & Low-Level Helpers
# ---------------------------------------------------------------------------

@dataclass
class NodeRef:
    """Spatial anchor returned by every primitive for exact relative placement."""

    id: str
    x: float
    y: float
    w: float
    h: float
    meta: Dict[str, Any] = field(default_factory=dict, repr=False)
    _owned_cells: List[Dict[str, Any]] = field(default_factory=list, repr=False, compare=False)

    @property
    def right(self) -> float:
        return self.x + self.w

    @property
    def bottom(self) -> float:
        return self.y + self.h

    @property
    def cx(self) -> float:
        return self.x + self.w / 2.0

    @property
    def cy(self) -> float:
        return self.y + self.h / 2.0

    def _translate(self, dx: float, dy: float) -> None:
        if dx == 0 and dy == 0:
            return
        self.x += dx
        self.y += dy
        for c in self._owned_cells:
            if c.get("x") is not None:
                c["x"] += dx
            if c.get("y") is not None:
                c["y"] += dy
            if c.get("source_pt") is not None:
                c["source_pt"] = (c["source_pt"][0] + dx, c["source_pt"][1] + dy)
            if c.get("target_pt") is not None:
                c["target_pt"] = (c["target_pt"][0] + dx, c["target_pt"][1] + dy)
            if c.get("points"):
                c["points"] = [(px + dx, py + dy) for px, py in c["points"]]


def _fmt(val: float) -> str:
    return str(int(round(val))) if abs(val - round(val)) < 1e-6 else f"{val:.2f}".rstrip("0").rstrip(".")


def _style(pairs: Dict[str, Any]) -> str:
    return ";".join(str(k) if v == "" else f"{k}={v}" for k, v in pairs.items() if v is not None) + ";"


def _visible_text_len(text: str) -> int:
    plain = re.sub(r"<[^>]+>", "", str(text))
    plain = html.unescape(plain)
    return len(plain.strip())


def _tint_svg_element(match: re.Match, color: str) -> str:
    tag = match.group(0)
    m_mode = re.search(r'data-tint=(["\'])([^"\']+)\1', tag)
    if not m_mode:
        return tag
    mode = m_mode.group(2).strip().lower()
    if mode in ("stroke", "both"):
        if re.search(r"\bstroke=", tag):
            tag = re.sub(r'\bstroke=(["\'])(?!none\1)[^"\']*\1', f'stroke="{color}"', tag)
        else:
            tag = re.sub(r"(\s*/?>)$", f' stroke="{color}"\\1', tag)
    if mode in ("fill", "both"):
        if re.search(r"\bfill=", tag):
            tag = re.sub(r'\bfill=(["\'])(?!none\1)[^"\']*\1', f'fill="{color}"', tag)
        else:
            tag = re.sub(r"(\s*/?>)$", f' fill="{color}"\\1', tag)
    return tag


def _encode_svg_uri(svg_text: str, color: Optional[str] = None) -> str:
    s = re.sub(r"<\?xml[^?]*\?>|<!--.*?-->", "", svg_text, flags=re.DOTALL).strip()
    if color:
        if "currentColor" in s:
            s = s.replace("currentColor", color)
        if "data-tint=" in s:
            s = re.sub(r"<[^>]*\bdata-tint=[^>]*>", lambda m: _tint_svg_element(m, color), s)
        elif "currentColor" not in svg_text and 'stroke="' not in s and 'fill="' not in s:
            s = s.replace("<svg", f'<svg stroke="{color}"', 1)
    elif "currentColor" in s:
        s = s.replace("currentColor", "#111827")
    return "data:image/svg+xml," + urllib.parse.quote(re.sub(r"\s+", " ", s), safe="")


def _build_hatched_svg_uri(
    w: float,
    h: float,
    fill: str,
    stripe: str,
    stripe_width: float = 3.0,
    stripe_gap: float = 6.5,
) -> str:
    """Build a crisp 45-degree diagonally hatched SVG data URI with clipped polygons."""
    polys: List[str] = []
    half = (stripe_width / 2.0) * math.sqrt(2.0)
    step = max(2.5, stripe_gap)
    c = -step
    while c <= w + h + step:
        poly: List[Tuple[float, float]] = [(0.0, 0.0), (w, 0.0), (w, h), (0.0, h)]
        for bound, keep_ge in ((c - half, True), (c + half, False)):
            nxt: List[Tuple[float, float]] = []
            if not poly:
                break
            plen = len(poly)
            for idx in range(plen):
                a = poly[idx]
                b = poly[(idx + 1) % plen]
                fa = (a[0] + a[1] - bound) if keep_ge else (bound - (a[0] + a[1]))
                fb = (b[0] + b[1] - bound) if keep_ge else (bound - (b[0] + b[1]))
                if fa >= 0.0:
                    nxt.append(a)
                    if fb < 0.0:
                        t = fa / (fa - fb)
                        nxt.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
                elif fb >= 0.0:
                    t = fa / (fa - fb)
                    nxt.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
            poly = nxt
        if len(poly) >= 3:
            pts = " ".join(f"{px:.2f},{py:.2f}" for px, py in poly)
            polys.append(f'<polygon points="{pts}" fill="{stripe}"/>')
        c += step
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(w)} {_fmt(h)}" '
        f'preserveAspectRatio="none">'
        f'<rect width="{_fmt(w)}" height="{_fmt(h)}" fill="{fill}"/>'
        + "".join(polys)
        + "</svg>"
    )
    return "data:image/svg+xml," + urllib.parse.quote(svg, safe="")


def _build_hatched_circle_svg_uri(
    d: float,
    fill: str,
    stripe: str,
    stroke: str = "#475569",
    stroke_width: float = 1.2,
    stripe_gap: float = 4.2,
) -> str:
    """Build a crisp 45-degree diagonally hatched circle SVG using exact chord math (zero clipPath)."""
    r = max(2.0, d / 2.0 - stroke_width / 2.0 - 0.3)
    cx = d / 2.0
    cy = d / 2.0
    inv_s2 = 1.0 / math.sqrt(2.0)
    lines: List[str] = []
    step = max(2.4, stripe_gap)
    u = -r + step * 0.5
    while u < r:
        chord = math.sqrt(max(0.0, r * r - u * u))
        if chord > 0.6:
            # Perpendicular normal (1,-1)/sqrt(2), tangent (1,1)/sqrt(2) -> 45-deg hatch lines.
            px = cx + u * inv_s2
            py = cy - u * inv_s2
            dx = chord * inv_s2
            dy = chord * inv_s2
            lines.append(
                f'<line x1="{px - dx:.2f}" y1="{py - dy:.2f}" x2="{px + dx:.2f}" y2="{py + dy:.2f}" '
                f'stroke="{stripe}" stroke-width="1.35"/>'
            )
        u += step
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(d)} {_fmt(d)}">'
        f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}"/>'
        + "".join(lines)
        + f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{stroke}" stroke-width="{_fmt(stroke_width)}"/>'
        + "</svg>"
    )
    return "data:image/svg+xml," + urllib.parse.quote(svg, safe="")


def _gray_hex(val: float) -> str:
    """Interpolate a float in [0.0, 1.0] (0=white, 1=charcoal/black) to hex."""
    v = max(0.0, min(1.0, float(val)))
    lum = int(round(255.0 * (1.0 - v * 0.78)))
    return f"#{lum:02X}{lum:02X}{lum:02X}"


def _parse_hex_rgb(color: str) -> Optional[Tuple[int, int, int]]:
    s = (color or "").strip()
    if not s.startswith("#"):
        return None
    h = s[1:]
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    if len(h) != 6 or not re.fullmatch(r"[0-9A-Fa-f]{6}", h):
        return None
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _adjust_hex_luminance(color: str, delta_v: float) -> str:
    """Lighten (+delta_v) or darken (-delta_v) a hex color using HSV value/saturation."""
    rgb = _parse_hex_rgb(color)
    if rgb is None:
        return color
    r, g, b = rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    if delta_v >= 0:
        v_new = min(1.0, v + delta_v)
        s_new = max(0.0, s * (1.0 - delta_v * 0.55))
    else:
        v_new = max(0.0, v + delta_v)
        s_new = min(1.0, s * (1.0 + abs(delta_v) * 0.35))
    nr, ng, nb = colorsys.hsv_to_rgb(h, s_new, v_new)
    return f"#{int(round(nr * 255)):02X}{int(round(ng * 255)):02X}{int(round(nb * 255)):02X}"


def _blend_hex(hex_a: str, hex_b: str, t: float) -> str:
    """Linearly blend two hex colors with weight t in [0, 1] toward hex_b."""
    ra, rb = _parse_hex_rgb(hex_a), _parse_hex_rgb(hex_b)
    if ra is None or rb is None:
        return hex_a
    u = max(0.0, min(1.0, float(t)))
    r = int(round(ra[0] * (1.0 - u) + rb[0] * u))
    g = int(round(ra[1] * (1.0 - u) + rb[1] * u))
    b = int(round(ra[2] * (1.0 - u) + rb[2] * u))
    return f"#{r:02X}{g:02X}{b:02X}"


def _deep_merge_dict(base: Dict[str, Any], overrides: Dict[str, Any]) -> Dict[str, Any]:
    for key, val in overrides.items():
        if isinstance(val, dict) and isinstance(base.get(key), dict):
            _deep_merge_dict(base[key], val)
        else:
            base[key] = copy.deepcopy(val)
    return base


def _import_sibling(name: str) -> Any:
    try:
        return importlib.import_module(name)
    except ImportError:
        mod_path = SCRIPT_DIR / f"{name}.py"
        if not mod_path.is_file():
            return None
        spec = importlib.util.spec_from_file_location(name, mod_path)
        if spec and spec.loader:
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod
        return None


def _highlight_status_tokens(esc: str) -> str:
    esc = re.sub(
        r"\b(ERROR|FAIL|REJECT|BLOCK)\b",
        r'<span style="color:#B5150B;font-weight:700;">\1</span>',
        esc,
    )
    return re.sub(
        r"\b(PASS|OK|SUCCESS|VALID)\b",
        r'<span style="color:#2F701A;font-weight:700;">\1</span>',
        esc,
    )


def _highlight_evidence_line(line: Union[str, Tuple[str, str, str]]) -> str:
    if isinstance(line, tuple):
        prefix, body, color = line
        return f'<span style="color:{color};font-weight:600;">{html.escape(prefix)}</span>{html.escape(body)}'
    raw = str(line)
    m = re.match(r"^(\s*\[[^\]]+\]\s*)(.*)$", raw)
    if m:
        return (
            f'<span style="color:#B5150B;font-weight:600;">{html.escape(m.group(1))}</span>'
            f"{_highlight_status_tokens(html.escape(m.group(2)))}"
        )
    m_json = re.match(r'^(\s*)("[^"]+")(\s*:\s*)(.*)$', raw)
    if m_json:
        lead, key, colon, val = m_json.groups()
        val_esc = re.sub(
            r"\b(true|false|null)\b",
            r'<span style="color:#B5150B;font-weight:600;">\1</span>',
            html.escape(val),
        )
        return (
            f"{html.escape(lead)}"
            f'<span style="color:#205E93;font-weight:600;">{html.escape(key)}</span>'
            f'{html.escape(colon)}<span style="color:#2F5E24;">{val_esc}</span>'
        )
    m_kv = re.match(r"^(\s*[A-Za-z][A-Za-z0-9_\- ]{1,22}:)(\s*.*)$", raw)
    if m_kv:
        return (
            f'<span style="color:#205E93;font-weight:600;">{html.escape(m_kv.group(1))}</span>'
            f"{_highlight_status_tokens(html.escape(m_kv.group(2)))}"
        )
    return _highlight_status_tokens(html.escape(raw))


# ---------------------------------------------------------------------------
# Core Diagram Engine
# ---------------------------------------------------------------------------

class Diagram:
    """Parametric builder emitting 100% standard, editable native .drawio XML."""

    def __init__(
        self,
        width: int = 1480,
        height: int = 740,
        profile: str = "vivid_academic",
        page_name: str = "Page-1",
        grid_size: int = 8,
        theme_overrides: Optional[Dict[str, Any]] = None,
    ) -> None:
        if profile not in PROFILES:
            valid = ", ".join(STARTER_SEEDS)
            raise ValueError(f"Unknown profile '{profile}'. Starter seeds: {valid}")
        self.width = int(width)
        self.height = int(height)
        self.requested_profile = profile
        self.profile_name = LEGACY_PROFILE_ALIASES.get(profile, profile)
        self.profile = copy.deepcopy(PROFILES[self.profile_name])
        self._explicit_arc_override = False
        if theme_overrides:
            self._apply_theme_overrides(theme_overrides)
        self.page_name = page_name
        self.grid_size = int(grid_size)
        self._cells: List[Dict[str, Any]] = []
        self._refs: Dict[str, NodeRef] = {}
        self._used_ids: set = {"0", "1"}
        self._sub_counter = 0

    def _apply_theme_overrides(self, overrides: Dict[str, Any]) -> None:
        """Apply composable design-axis overrides cleanly without mutating global PROFILES."""
        ov = dict(overrides)
        if "stroke_color" in ov and ov["stroke_color"] is not None:
            sc = str(ov.pop("stroke_color"))
            self.profile["edge_color"] = sc
            for role_tok in self.profile.get("roles", {}).values():
                if isinstance(role_tok, dict) and role_tok.get("stroke") not in (None, "none"):
                    role_tok["stroke"] = sc
        if "stroke_width" in ov and ov["stroke_width"] is not None:
            sw = float(ov["stroke_width"])
            self.profile["stroke_width"] = sw
            if "default_stroke_width" not in ov:
                self.profile["default_stroke_width"] = sw
        if "arc_size" in ov and ov["arc_size"] is not None:
            self._explicit_arc_override = True
        _deep_merge_dict(self.profile, ov)

    def role_style(self, role: str) -> Dict[str, str]:
        """Look up fill, stroke, and font hex tokens for a semantic role."""
        roles = self.profile["roles"]
        if role in roles:
            return dict(roles[role])
        if role.startswith("#"):
            return {
                "fill": role,
                "stroke": self.profile["edge_color"],
                "font": self.profile["text_primary"],
            }
        return dict(roles["neutral"])

    def backing_color(self, color: str) -> str:
        """Resolve a backing slab color key, hex code, or role fill."""
        if color.startswith("#") or color == "none":
            return color
        bmap = self.profile.get("backing_colors", {})
        if color in bmap:
            return bmap[color]
        if color in self.profile["roles"]:
            return self.profile["roles"][color]["fill"]
        return bmap.get("neutral", "#F1F2F1")

    def _fsize(self, tier: str, fallback: float) -> float:
        return float(self.profile.get("font_scale", {}).get(tier, fallback))

    def _corner_style(
        self,
        corner: str = "auto",
        rounded: Optional[bool] = None,
        default_arc: Optional[int] = None,
    ) -> Dict[str, Any]:
        mode = corner.lower() if corner else "auto"
        if mode == "auto":
            if rounded is False:
                mode = "sharp"
            elif rounded is True:
                p_mode = self.profile.get("corner_mode", "apple")
                if p_mode == "pill":
                    mode = "pill"
                else:
                    arc = default_arc if default_arc is not None else self.profile["arc_size"]
                    return {"rounded": 1, "absoluteArcSize": 1, "arcSize": arc if arc > 0 else 16}
            else:
                p_mode = self.profile.get("corner_mode", "apple")
                if p_mode == "sharp":
                    arc = default_arc if default_arc is not None else self.profile["arc_size"]
                    if arc > 0:
                        return {"rounded": 1, "absoluteArcSize": 1, "arcSize": arc}
                    return {"rounded": 0}
                if p_mode == "geometric" or self._explicit_arc_override:
                    arc = default_arc if default_arc is not None else self.profile["arc_size"]
                    if arc > 0:
                        return {"rounded": 1, "absoluteArcSize": 1, "arcSize": arc}
                    return {"rounded": 0}
                mode = p_mode

        if mode == "sharp":
            return {"rounded": 0}
        if mode == "pill":
            return {"rounded": 1, "arcSize": self.profile.get("pill_arc_size", 50)}
        if mode == "geometric":
            arc = default_arc if default_arc is not None else self.profile["arc_size"]
            return {"rounded": 1, "absoluteArcSize": 1, "arcSize": arc if arc > 0 else 8}
        arc = default_arc if default_arc is not None else self.profile["arc_size"]
        return {"rounded": 1, "absoluteArcSize": 1, "arcSize": arc if arc >= 12 else 16}

    def _soft_shadow_cell(
        self,
        owner_id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        corner_style: Dict[str, Any],
        layer: int = 2,
    ) -> Dict[str, Any]:
        """Emit a subtle soft elevation backdrop behind a card without harsh black shadows."""
        sh_st: Dict[str, Any] = {
            **corner_style,
            "fillColor": "#1E293B",
            "strokeColor": "none",
            "opacity": 8,
        }
        return self._v(self._sub_id(owner_id, "sh"), x + 2.0, y + 3.0, w, h, sh_st, layer=layer)

    def _claim_id(self, cid: str) -> str:
        if cid in self._used_ids:
            raise ValueError(f"Duplicate mxCell id '{cid}'")
        self._used_ids.add(cid)
        return cid

    def _sub_id(self, base: str, suffix: str) -> str:
        cand = f"{base}__{suffix}"
        while cand in self._used_ids:
            self._sub_counter += 1
            cand = f"{base}__{suffix}_{self._sub_counter}"
        self._used_ids.add(cand)
        return cand

    def _v(
        self,
        cid: str,
        x: float,
        y: float,
        w: float,
        h: float,
        style: Union[str, Dict[str, Any]],
        value: str = "",
        parent: str = "1",
        layer: int = 2,
    ) -> Dict[str, Any]:
        cell = {
            "id": cid,
            "value": value,
            "style": _style(style) if isinstance(style, dict) else style,
            "vertex": True,
            "edge": False,
            "parent": parent,
            "x": x,
            "y": y,
            "w": w,
            "h": h,
            "_layer": layer,
        }
        self._cells.append(cell)
        return cell

    def _e(
        self,
        cid: str,
        style: Union[str, Dict[str, Any]],
        value: str = "",
        source: Optional[str] = None,
        target: Optional[str] = None,
        source_pt: Optional[Tuple[float, float]] = None,
        target_pt: Optional[Tuple[float, float]] = None,
        points: Optional[List[Tuple[float, float]]] = None,
        explicit_exit: bool = False,
        explicit_entry: bool = False,
        label_offset: Optional[Tuple[float, float]] = None,
        label_pos: float = 0.0,
        parent: str = "1",
        layer: int = 2,
    ) -> Dict[str, Any]:
        cell = {
            "id": cid,
            "value": value,
            "style": _style(style) if isinstance(style, dict) else style,
            "vertex": False,
            "edge": True,
            "parent": parent,
            "source": source,
            "target": target,
            "source_pt": source_pt,
            "target_pt": target_pt,
            "points": points,
            "explicit_exit": explicit_exit,
            "explicit_entry": explicit_entry,
            "label_offset": label_offset,
            "label_pos": label_pos,
            "_layer": layer,
        }
        self._cells.append(cell)
        return cell

    def _txt(
        self,
        cid: str,
        x: float,
        y: float,
        w: float,
        h: float,
        value: str,
        size: Optional[float] = None,
        bold: bool = False,
        italic: bool = False,
        align: str = "center",
        valign: str = "middle",
        color: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None,
        layer: int = 2,
    ) -> Dict[str, Any]:
        fstyle = (1 if bold else 0) + (2 if italic else 0)
        st: Dict[str, Any] = {
            "text": "",
            "html": 1,
            "whiteSpace": "wrap",
            "align": align,
            "verticalAlign": valign,
            "fontSize": size if size is not None else self._fsize("L3_edge", 12.5),
            "fontStyle": fstyle or None,
            "fontColor": color or self.profile["text_primary"],
            "fontFamily": self.profile["font_family"],
            "fillColor": "none",
            "strokeColor": "none",
        }
        if extra:
            st.update(extra)
        return self._v(cid, x, y, w, h, st, value, layer=layer)

    def _img(
        self,
        cid: str,
        x: float,
        y: float,
        w: float,
        h: float,
        uri: str,
        aspect_fixed: bool = True,
        layer: int = 2,
    ) -> Dict[str, Any]:
        st: Dict[str, Any] = {
            "shape": "image",
            "imageAspect": 1 if aspect_fixed else 0,
            "aspect": "fixed" if aspect_fixed else "none",
            "image": uri,
        }
        return self._v(cid, x, y, w, h, st, layer=layer)

    def _reg(self, ref: NodeRef) -> NodeRef:
        self._refs[ref.id] = ref
        return ref

    def _rid(self, node: Union[NodeRef, str]) -> str:
        return node.id if isinstance(node, NodeRef) else str(node)

    def _icon_uri(self, name: str, color: Optional[str] = None) -> Optional[str]:
        p = ICONS_DIR / f"{name}.svg"
        return _encode_svg_uri(p.read_text(encoding="utf-8"), color) if p.exists() else None

    def _attach_badge(
        self,
        owner_id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        badge: str,
        badge_pos: str = "tr",
        badge_size: Optional[float] = None,
        pad_x: float = 5.0,
        pad_y: float = 4.0,
        badge_color: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """Direct-mount full-color SVG badge cleanly at a module corner or side (zero white cage)."""
        icon_name, fallback_color, fallback_glyph = _BADGE_PRESETS.get(
            badge, (badge, self.profile["edge_color"], "*")
        )
        bsz = float(badge_size) if badge_size is not None else min(22.0, max(16.0, round(min(w, h) * 0.42)))
        pos = (badge_pos or "tr").lower()

        if pos == "tl":
            bx, by = x + pad_x, y + pad_y
        elif pos == "br":
            bx, by = x + w - bsz - pad_x, y + h - bsz - pad_y
        elif pos == "bl":
            bx, by = x + pad_x, y + h - bsz - pad_y
        elif pos == "ml":
            bx, by = x + max(pad_x, 7.0), y + (h - bsz) / 2.0
        elif pos == "mr":
            bx, by = x + w - bsz - max(pad_x, 7.0), y + (h - bsz) / 2.0
        elif pos == "tc":
            bx, by = x + (w - bsz) / 2.0, y + pad_y
        elif pos == "bc":
            bx, by = x + (w - bsz) / 2.0, y + h - bsz - pad_y
        elif pos == "outer_tr":
            bx, by = x + w - bsz * 0.65, y - bsz * 0.35
        elif pos == "outer_tl":
            bx, by = x - bsz * 0.35, y - bsz * 0.35
        else:  # "tr"
            bx, by = x + w - bsz - pad_x, y + pad_y

        uri = self._icon_uri(icon_name, badge_color)
        if uri:
            return [self._img(self._sub_id(owner_id, "badge_ic"), bx, by, bsz, bsz, uri)]
        return [
            self._txt(
                self._sub_id(owner_id, "badge_fb"),
                bx,
                by,
                bsz,
                bsz,
                html.escape(fallback_glyph),
                size=13,
                bold=True,
                color=badge_color or fallback_color,
            )
        ]

    # -----------------------------------------------------------------------
    # Publication-Grade Composite Primitives (18 Primitives)
    # -----------------------------------------------------------------------

    def backing_slab(
        self,
        id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        color: str = "neutral",
        radius: float = 14,
        opacity: int = 100,
        label: str = "",
        label_color: Optional[str] = None,
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """Borderless soft-tinted rounded backing panel auto-sunk behind foreground nodes."""
        self._claim_id(id)
        fill = self.backing_color(color)
        st: Dict[str, Any] = {
            "rounded": 1 if radius > 0 else 0,
            "absoluteArcSize": 1 if radius > 0 else None,
            "arcSize": _fmt(radius) if radius > 0 else None,
            "whiteSpace": "wrap",
            "html": 1,
            "fillColor": fill,
            "strokeColor": "none",
            "opacity": opacity if opacity != 100 else None,
        }
        if label:
            st.update(
                {
                    "verticalAlign": "top",
                    "align": "center",
                    "spacingTop": 6,
                    "fontSize": font_size if font_size is not None else self._fsize("L2_node", 14.5),
                    "fontStyle": 1,
                    "fontColor": label_color or self.profile["text_primary"],
                    "fontFamily": self.profile["font_family"],
                }
            )
        cell = self._v(id, x, y, w, h, st, label, layer=1)
        # Keep backing_slab above outer zone_panels (layer 0) and behind regular nodes (layer >= 2).
        self._cells.pop()
        insert_idx = 0
        for idx, existing in enumerate(self._cells):
            if existing.get("_layer", 2) <= 1:
                insert_idx = idx + 1
        self._cells.insert(insert_idx, cell)
        return self._reg(NodeRef(id, x, y, w, h, meta={"main_cell": cell}, _owned_cells=[cell]))

    def zone_panel(
        self,
        id: str,
        title: str,
        x: float,
        y: float,
        w: float,
        h: float,
        variant: str = "neutral",
        dashed: bool = True,
        section_tag: Optional[str] = None,
        title_pos: str = "top_left",
        title_underline: bool = False,
        title_on_border: bool = False,
        dash_pattern: Optional[str] = None,
        stroke_width: Optional[float] = None,
        fill: Optional[str] = None,
        stroke: Optional[str] = None,
        font_color: Optional[str] = None,
        font_size: Optional[float] = None,
        corner: str = "auto",
        header_style: Optional[str] = None,
        soft_shadow: bool = False,
        header_color: Optional[str] = None,
    ) -> NodeRef:
        """Grouped container panel supporting plain, underline, border, pill_banner, and left_bar headers."""
        self._claim_id(id)
        vmap = {
            "neutral": "zone",
            "warm": "zone_warm",
            "cool": "zone_cool",
            "green": "zone_green",
            "purple": "zone_purple",
        }
        tok = self.role_style(vmap.get(variant, variant))
        fill_c = fill if fill is not None else tok["fill"]
        stroke_c = stroke if stroke is not None else tok["stroke"]
        font_c = font_color if font_color is not None else tok["font"]
        sw = stroke_width if stroke_width is not None else self.profile.get("zone_stroke_width", 1.5)
        fsize = font_size if font_size is not None else self._fsize("L1_panel", 18)

        amap = {
            "top_left": ("top", "left"),
            "top_center": ("top", "center"),
            "top_right": ("top", "right"),
            "bottom_left": ("bottom", "left"),
            "bottom_center": ("bottom", "center"),
        }
        va, ha = amap.get(title_pos, ("top", "left"))

        h_mode = (
            header_style.lower()
            if header_style
            else ("border" if title_on_border else ("underline" if title_underline else "plain"))
        )
        eff_border = h_mode == "border"
        eff_pill = h_mode == "pill_banner"
        eff_left_bar = h_mode == "left_bar"
        eff_underline = h_mode == "underline" or (title_underline and h_mode in ("plain", "border"))

        title_html = title
        if eff_underline and title and "<u>" not in title.lower():
            title_html = f"<u>{title}</u>"

        if corner == "sharp":
            c_st: Dict[str, Any] = {"rounded": 0}
        elif corner == "apple":
            c_st = {"rounded": 1, "absoluteArcSize": 1, "arcSize": max(14, self.profile["zone_arc_size"])}
        else:
            zarc = self.profile["zone_arc_size"]
            c_st = (
                {"rounded": 1, "absoluteArcSize": 1, "arcSize": zarc}
                if zarc > 0
                else {"rounded": 0}
            )

        owned: List[Dict[str, Any]] = []
        shadow_cell: Optional[Dict[str, Any]] = None
        if soft_shadow and fill_c != "none":
            shadow_cell = self._soft_shadow_cell(id, x, y, w, h, c_st, layer=0)
            owned.append(shadow_cell)

        main_st: Dict[str, Any] = {
            **c_st,
            "whiteSpace": "wrap",
            "html": 1,
            "fillColor": fill_c,
            "strokeColor": stroke_c,
            "strokeWidth": sw,
            "dashed": 1 if dashed else 0,
            "dashPattern": (dash_pattern or "6 4") if dashed else None,
            "verticalAlign": va,
            "align": ha,
            "spacingTop": 8 if va == "top" else 2,
            "spacingBottom": 8 if va == "bottom" else 2,
            "spacingLeft": 26 if (eff_left_bar and ha == "left") else 14,
            "spacingRight": 14,
            "fontSize": fsize,
            "fontStyle": 1,
            "fontColor": font_c,
            "fontFamily": self.profile["font_family"],
        }
        inline_title = "" if (eff_border or eff_pill) else title_html
        main = self._v(id, x, y, w, h, main_st, inline_title, layer=0)
        owned.append(main)
        title_cell: Optional[Dict[str, Any]] = None
        bar_cell: Optional[Dict[str, Any]] = None

        if eff_left_bar and title:
            accent_c = header_color or (font_c if font_c != "#000000" else stroke_c)
            if accent_c in (None, "none"):
                accent_c = self.profile["text_primary"]
            bar_h = max(18.0, fsize + 2.0)
            bar_y = (y + 10.0) if va == "top" else (y + h - bar_h - 10.0)
            bar_cell = self._v(
                self._sub_id(id, "lbar"),
                x + 14.0,
                bar_y,
                4.0,
                bar_h,
                {
                    "rounded": 1,
                    "arcSize": 50,
                    "fillColor": accent_c,
                    "strokeColor": "none",
                },
                layer=0,
            )
            owned.append(bar_cell)

        if (eff_border or eff_pill) and title_html:
            tw_lbl = min(w - 32.0, max(120.0, _visible_text_len(title_html) * fsize * 0.62 + (34.0 if eff_pill else 24.0)))
            th_lbl = max(28.0 if eff_pill else 26.0, fsize + (12.0 if eff_pill else 10.0))
            eff_ha = "center" if (eff_pill and title_pos == "top_left") else ha
            if eff_ha == "left":
                tx_lbl = x + 18.0
            elif eff_ha == "right":
                tx_lbl = x + w - tw_lbl - 18.0
            else:
                tx_lbl = x + (w - tw_lbl) / 2.0
            ty_lbl = (y - th_lbl / 2.0) if va == "top" else (y + h - th_lbl / 2.0)
            if eff_pill:
                pill_bg = header_color or (stroke_c if stroke_c not in (None, "none") else font_c)
                if pill_bg in (None, "none"):
                    pill_bg = self.profile["text_primary"]
                t_style: Dict[str, Any] = {
                    "rounded": 1,
                    "arcSize": 50,
                    "whiteSpace": "wrap",
                    "html": 1,
                    "fillColor": pill_bg,
                    "strokeColor": "none",
                    "align": "center",
                    "verticalAlign": "middle",
                    "spacingLeft": 12,
                    "spacingRight": 12,
                    "fontSize": max(13.0, fsize - 1.5),
                    "fontStyle": 1,
                    "fontColor": "#FFFFFF",
                    "fontFamily": self.profile["font_family"],
                }
            else:
                t_style = {
                    "rounded": 0,
                    "whiteSpace": "wrap",
                    "html": 1,
                    "fillColor": self.profile["canvas_bg"],
                    "strokeColor": "none",
                    "align": eff_ha,
                    "verticalAlign": "middle",
                    "fontSize": fsize,
                    "fontStyle": 1,
                    "fontColor": font_c,
                    "fontFamily": self.profile["font_family"],
                }
            title_cell = self._v(
                self._sub_id(id, "title"),
                tx_lbl,
                ty_lbl,
                tw_lbl,
                th_lbl,
                t_style,
                title_html,
                layer=0,
            )
            owned.append(title_cell)
            ha = eff_ha

        tag_cell, tag_side = None, "right"
        if section_tag:
            tw, th = max(36.0, len(section_tag) * 7.8 + 16), 22.0
            tag_side = "left" if title_pos == "top_right" else "right"
            tx = (x + 12) if tag_side == "left" else (x + w - tw - 12)
            tag_cell = self._v(
                self._sub_id(id, "tag"),
                tx,
                y + 8,
                tw,
                th,
                {
                    "rounded": 1,
                    "absoluteArcSize": 1,
                    "arcSize": 10,
                    "whiteSpace": "wrap",
                    "html": 1,
                    "fillColor": "#FFFFFF",
                    "strokeColor": stroke_c,
                    "strokeWidth": 1.1,
                    "fontSize": 12,
                    "fontStyle": 1,
                    "fontColor": font_c,
                    "fontFamily": self.profile["font_family"],
                },
                html.escape(section_tag),
                layer=0,
            )
            owned.append(tag_cell)

        return self._reg(
            NodeRef(
                id,
                x,
                y,
                w,
                h,
                meta={
                    "main_cell": main,
                    "shadow_cell": shadow_cell,
                    "bar_cell": bar_cell,
                    "tag_cell": tag_cell,
                    "tag_side": tag_side,
                    "title_cell": title_cell,
                    "title_ha": ha,
                    "title_va": va,
                },
                _owned_cells=owned,
            )
        )

    def box(
        self,
        id: str,
        label: str,
        x: float,
        y: float,
        w: float,
        h: float,
        role: str = "primary",
        rounded: Optional[bool] = None,
        font_size: Optional[float] = None,
        bold: Optional[bool] = None,
        icon: Optional[str] = None,
        badge: Optional[str] = None,
        step_num: Optional[Union[int, str]] = None,
        dashed: bool = False,
        align: str = "center",
        corner: str = "auto",
        badge_pos: str = "tr",
        badge_size: Optional[float] = None,
        icon_color: Optional[str] = None,
        fill: Optional[str] = None,
        stroke: Optional[str] = None,
        font_color: Optional[str] = None,
        stroke_width: Optional[float] = None,
        dash_pattern: Optional[str] = None,
        valign: str = "middle",
        gradient_color: Optional[str] = None,
        gradient_direction: str = "south",
        soft_shadow: Optional[bool] = None,
        left_bar_color: Optional[str] = None,
        ghost: bool = False,
    ) -> NodeRef:
        """Primary functional node with composable surface options (gradient, soft shadow, left bar, ghost)."""
        self._claim_id(id)
        tok = self.role_style(role)
        fill_c = fill if fill is not None else tok["fill"]
        stroke_c = stroke if stroke is not None else ("#94A3B8" if ghost else tok["stroke"])
        font_c = font_color if font_color is not None else tok["font"]
        sw = stroke_width if stroke_width is not None else self.profile["default_stroke_width"]
        fsize = font_size if font_size is not None else self._fsize("L2_node", 14.5)
        eff_bold = bool(self.profile.get("default_bold", True)) if bold is None else bool(bold)
        eff_dashed = bool(dashed or ghost)

        icon_uri = self._icon_uri(icon, icon_color) if icon else None
        icon_sz = min(22, max(16, int(h * 0.45))) if icon_uri else 0

        eff_corner = corner.lower() if corner else "auto"
        c_st = self._corner_style(eff_corner, rounded=rounded)
        is_pill = c_st.get("arcSize") == self.profile.get("pill_arc_size", 50) and "absoluteArcSize" not in c_st

        bsz_est = (
            float(badge_size)
            if badge_size is not None
            else min(22.0, max(16.0, round(min(w, h) * 0.42)))
        )
        bpos = (badge_pos or "tr").lower()
        sp_left = (icon_sz + 14) if icon_uri else 8
        if left_bar_color:
            sp_left = max(sp_left, 16)
        sp_right = 8
        if badge:
            if bpos == "ml" or (h <= 42 and bpos in ("tl", "bl")):
                sp_left = max(sp_left, int(bsz_est + (10 if is_pill else 8)))
            elif bpos == "mr" or (h <= 42 and bpos in ("tr", "br")):
                sp_right = max(sp_right, int(bsz_est + (10 if is_pill else 8)))

        owned: List[Dict[str, Any]] = []
        use_shadow = (
            (bool(self.profile.get("soft_shadow", False)) and not ghost and fill_c != "none")
            if soft_shadow is None
            else bool(soft_shadow)
        )
        if use_shadow and fill_c != "none":
            owned.append(self._soft_shadow_cell(id, x, y, w, h, c_st, layer=2))

        eff_grad = "#FFFFFF" if gradient_color == "white" else gradient_color
        main_st: Dict[str, Any] = {
            **c_st,
            "whiteSpace": "wrap",
            "html": 1,
            "fillColor": fill_c,
            "gradientColor": eff_grad if eff_grad else None,
            "gradientDirection": gradient_direction if eff_grad else None,
            "strokeColor": stroke_c,
            "strokeWidth": sw,
            "dashed": 1 if eff_dashed else 0,
            "dashPattern": (dash_pattern or ("4 3" if ghost else "5 4")) if eff_dashed else None,
            "opacity": 50 if ghost else None,
            "align": align,
            "verticalAlign": valign,
            "spacingLeft": sp_left,
            "spacingRight": sp_right,
            "fontSize": fsize,
            "fontStyle": 1 if eff_bold else 0,
            "fontColor": font_c,
            "fontFamily": self.profile["font_family"],
        }
        main = self._v(id, x, y, w, h, main_st, label)
        owned.append(main)
        if left_bar_color:
            bar_h = max(12.0, h - 12.0)
            owned.append(
                self._v(
                    self._sub_id(id, "lbar"),
                    x + 6.0,
                    y + (h - bar_h) / 2.0,
                    4.0,
                    bar_h,
                    {
                        "rounded": 1,
                        "arcSize": 50,
                        "fillColor": left_bar_color,
                        "strokeColor": "none",
                        "opacity": 50 if ghost else None,
                    },
                )
            )
        if icon_uri:
            ix = x + (max(10.0, h * 0.25) if is_pill else (14.0 if left_bar_color else 10.0))
            owned.append(
                self._img(
                    self._sub_id(id, "icon"),
                    ix,
                    y + (h - icon_sz) / 2.0,
                    icon_sz,
                    icon_sz,
                    icon_uri,
                )
            )
        if badge:
            px = max(8.0, h * 0.24) if is_pill else 5.0
            py = 4.0
            owned.extend(
                self._attach_badge(
                    id, x, y, w, h, badge, badge_pos=bpos, badge_size=badge_size, pad_x=px, pad_y=py
                )
            )
        if step_num is not None:
            step_fill = stroke_c if stroke_c != "none" else self.profile["text_primary"]
            owned.append(
                self._v(
                    self._sub_id(id, "step"),
                    x - 9,
                    y - 9,
                    20,
                    20,
                    {
                        "ellipse": "",
                        "whiteSpace": "wrap",
                        "html": 1,
                        "fillColor": step_fill,
                        "strokeColor": "#FFFFFF",
                        "strokeWidth": 1.3,
                        "fontSize": 11,
                        "fontStyle": 1,
                        "fontColor": "#FFFFFF",
                        "fontFamily": self.profile["font_family"],
                    },
                    html.escape(str(step_num)),
                )
            )
        return self._reg(NodeRef(id, x, y, w, h, _owned_cells=owned))

    def token_strip(
        self,
        id: str,
        x: float,
        y: float,
        colors: Sequence[str],
        cell_w: float = 18,
        cell_h: float = 22,
        gap: float = 4,
        ellipsis_after: Optional[int] = None,
        label: Optional[str] = None,
        vertical: bool = False,
        dim_label: Optional[str] = None,
        stroke: Optional[str] = None,
        stroke_width: Optional[float] = None,
        corner: str = "auto",
        font_size: Optional[float] = None,
        label_pos: str = "top",
        hatched_indices: Optional[Sequence[int]] = None,
        ghost_indices: Optional[Sequence[int]] = None,
    ) -> NodeRef:
        """Equally spaced (or contiguous) token sequence with optional ellipsis, hatching, and ghost cells."""
        self._claim_id(id)
        n = len(colors)
        has_ell = ellipsis_after is not None and 0 < ellipsis_after < n
        ell_span = 18.0
        fsize = font_size if font_size is not None else self._fsize("L3_edge", 12.5)
        lpos = (label_pos or "top").lower()
        lbl_h = (max(18.0, fsize + 6.0) if (label and lpos in ("top", "bottom")) else 0.0)
        lbl_w = (max(36.0, _visible_text_len(label) * fsize * 0.56 + 8.0) if (label and lpos in ("left", "right")) else 0.0)
        dim_h = max(18.0, fsize + 5.0) if dim_label else 0.0

        if not vertical:
            sw = n * cell_w + max(0, n - 1) * gap + (ell_span + gap if has_ell else 0.0)
            sh = cell_h
            tw = max(sw + lbl_w, 40.0)
            th = (lbl_h if lpos == "top" else 0.0) + sh + (lbl_h if lpos == "bottom" else 0.0) + dim_h
        else:
            sw = cell_w
            sh = n * cell_h + max(0, n - 1) * gap + (ell_span + gap if has_ell else 0.0)
            tw = max(sw + lbl_w, 48.0 if (label or dim_label) else sw)
            th = (lbl_h if lpos == "top" else 0.0) + sh + (lbl_h if lpos == "bottom" else 0.0) + dim_h

        owned = [self._v(id, x, y, tw, th, "rounded=0;fillColor=none;strokeColor=none;")]

        if lpos == "left":
            ox = x + lbl_w
        elif lpos == "right":
            ox = x
        else:
            ox = x + (tw - sw) / 2.0
        oy = y + (lbl_h if lpos == "top" else 0.0)

        if label:
            if lpos == "top":
                owned.append(self._txt(self._sub_id(id, "lbl"), x, y, tw, lbl_h, label, size=fsize, bold=True, valign="bottom"))
            elif lpos == "bottom":
                owned.append(self._txt(self._sub_id(id, "lbl"), x, oy + sh + 2, tw, lbl_h, label, size=fsize, bold=True, valign="top"))
            elif lpos == "left":
                owned.append(self._txt(self._sub_id(id, "lbl"), x, oy, lbl_w - 4, sh, label, size=fsize, bold=False, align="right"))
            elif lpos == "right":
                owned.append(self._txt(self._sub_id(id, "lbl"), ox + sw + 4, oy, lbl_w - 4, sh, label, size=fsize, bold=False, align="left"))

        c_mode = corner.lower() if corner else "auto"
        if c_mode == "auto":
            cell_corner: Dict[str, Any] = (
                {"rounded": 0}
                if (self.profile.get("corner_mode") == "sharp" or gap == 0)
                else {"rounded": 1, "absoluteArcSize": 1, "arcSize": 6}
            )
        elif c_mode == "sharp":
            cell_corner = {"rounded": 0}
        elif c_mode == "pill":
            cell_corner = {"rounded": 1, "arcSize": 50}
        else:
            cell_corner = {"rounded": 1, "absoluteArcSize": 1, "arcSize": 6}

        c_sw = stroke_width if stroke_width is not None else max(1.0, self.profile["default_stroke_width"] - 0.2)
        hatched_set = set(hatched_indices or ())
        ghost_set = set(ghost_indices or ())
        cur = 0.0
        for idx, col in enumerate(colors):
            if has_ell and idx == ellipsis_after:
                owned.append(
                    self._txt(
                        self._sub_id(id, "ell"),
                        ox + cur if not vertical else ox,
                        oy if not vertical else oy + cur,
                        ell_span if not vertical else cell_w,
                        cell_h if not vertical else ell_span,
                        "\u22ef" if not vertical else "\u22ee",
                        size=15,
                        bold=True,
                        color=self.profile["text_primary"],
                    )
                )
                cur += ell_span + gap
            tok = self.role_style(col)
            cx_cell = ox + cur if not vertical else ox
            cy_cell = oy if not vertical else oy + cur
            is_ghost = idx in ghost_set
            is_hatched = idx in hatched_set
            c_stroke = stroke if stroke is not None else ("#94A3B8" if is_ghost else tok["stroke"])

            if is_hatched:
                h_bg = _blend_hex(tok["fill"], "#FFFFFF", 0.78)
                h_uri = _build_hatched_svg_uri(cell_w, cell_h, h_bg, tok["fill"], stripe_width=1.6, stripe_gap=4.2)
                owned.append(self._img(self._sub_id(id, f"th{idx}"), cx_cell, cy_cell, cell_w, cell_h, h_uri, aspect_fixed=False))
                owned.append(
                    self._v(
                        self._sub_id(id, f"t{idx}"),
                        cx_cell,
                        cy_cell,
                        cell_w,
                        cell_h,
                        {
                            "rounded": 0,
                            "fillColor": "none",
                            "strokeColor": c_stroke,
                            "strokeWidth": c_sw,
                            "dashed": 1 if is_ghost else 0,
                            "dashPattern": "3 2" if is_ghost else None,
                            "opacity": 48 if is_ghost else None,
                        },
                    )
                )
            else:
                owned.append(
                    self._v(
                        self._sub_id(id, f"t{idx}"),
                        cx_cell,
                        cy_cell,
                        cell_w,
                        cell_h,
                        {
                            **cell_corner,
                            "fillColor": tok["fill"],
                            "strokeColor": c_stroke,
                            "strokeWidth": c_sw,
                            "dashed": 1 if is_ghost else 0,
                            "dashPattern": "3 2" if is_ghost else None,
                            "opacity": 48 if is_ghost else None,
                        },
                    )
                )
            cur += (cell_w if not vertical else cell_h) + gap

        if dim_label:
            dy_off = oy + sh + (lbl_h if lpos == "bottom" else 0.0) + 2
            owned.append(
                self._txt(
                    self._sub_id(id, "dim"),
                    x,
                    dy_off,
                    tw,
                    dim_h,
                    dim_label,
                    size=max(11.5, fsize - 0.5),
                    italic=False,
                    valign="top",
                    color=self.profile["text_primary"],
                )
            )
        return self._reg(NodeRef(id, x, y, tw, th, meta={"strip_box": (ox, oy, sw, sh)}, _owned_cells=owned))

    def trapezoid_codec(
        self,
        id: str,
        label: str,
        x: float,
        y: float,
        w: float,
        h: float,
        direction: str = "down",
        role: str = "primary",
        badge: Optional[str] = None,
        badge_pos: str = "tr",
        badge_size: Optional[float] = None,
        font_size: Optional[float] = None,
        bold: bool = True,
        fill: Optional[str] = None,
        stroke: Optional[str] = None,
        font_color: Optional[str] = None,
        stroke_width: Optional[float] = None,
        taper: float = 0.18,
        rounded: bool = False,
    ) -> NodeRef:
        """Symmetrical trapezoid for encoder/decoder or down/up projection layers."""
        self._claim_id(id)
        tok = self.role_style(role)
        fill_c = fill if fill is not None else tok["fill"]
        stroke_c = stroke if stroke is not None else tok["stroke"]
        font_c = font_color if font_color is not None else tok["font"]
        sw = stroke_width if stroke_width is not None else self.profile["default_stroke_width"]
        fsize = font_size if font_size is not None else self._fsize("L2_node", 14.0)

        orient = {
            "up": {},
            "down": {"flipV": 1},
            "right": {"direction": "south"},
            "left": {"direction": "north"},
        }.get(direction, {"flipV": 1})
        st: Dict[str, Any] = {
            "shape": "trapezoid",
            "perimeter": "trapezoidPerimeter",
            "whiteSpace": "wrap",
            "html": 1,
            "rounded": 1 if rounded else 0,
            "fixedSize": 0,
            "size": taper,
            "fillColor": fill_c,
            "strokeColor": stroke_c,
            "strokeWidth": sw,
            "fontSize": fsize,
            "fontStyle": 1 if bold else 0,
            "fontColor": font_c,
            "fontFamily": self.profile["font_family"],
        }
        st.update(orient)
        owned = [self._v(id, x, y, w, h, st, label)]
        if badge:
            pos = (badge_pos or "tr").lower()
            # Compensate horizontal inset when badge sits near the slanted trapezoid edge.
            inset_x = 14.0
            if direction == "up" and pos in ("tl", "tr"):
                inset_x = max(14.0, w * taper * 0.78)
            elif direction == "down" and pos in ("bl", "br"):
                inset_x = max(14.0, w * taper * 0.78)
            elif pos in ("ml", "mr"):
                inset_x = max(14.0, w * taper * 0.58)
            owned.extend(
                self._attach_badge(
                    id,
                    x,
                    y,
                    w,
                    h,
                    badge,
                    badge_pos=pos,
                    badge_size=badge_size,
                    pad_x=inset_x,
                    pad_y=5.0,
                )
            )
        return self._reg(NodeRef(id, x, y, w, h, meta={"shape_dir": direction}, _owned_cells=owned))

    def zoom_callout_cone(
        self,
        id: str,
        src_ref: NodeRef,
        dst_zone_ref: NodeRef,
        side: str = "right",
        color: str = "#64748B",
        magnifier: bool = True,
        magnifier_size: float = 28,
        stroke_width: float = 1.4,
    ) -> NodeRef:
        """Dashed zoom-in callout cone linking a macro module to its micro detail zone."""
        self._claim_id(id)
        ports = {
            "right": (((1, 0), (0, 0)), ((1, 1), (0, 1))),
            "left": (((0, 0), (1, 0)), ((0, 1), (1, 1))),
            "bottom": (((0, 1), (0, 0)), ((1, 1), (1, 0))),
            "top": (((0, 0), (0, 1)), ((1, 0), (1, 1))),
        }.get(side, (((1, 0), (0, 0)), ((1, 1), (0, 1))))
        owned = [
            self._e(
                id if idx == 0 else self._sub_id(id, "cone2"),
                {
                    "edgeStyle": "none",
                    "endArrow": "none",
                    "startArrow": "none",
                    "dashed": 1,
                    "dashPattern": "5 4",
                    "strokeColor": color,
                    "strokeWidth": stroke_width,
                    "exitX": ex[0],
                    "exitY": ex[1],
                    "exitDx": 0,
                    "exitDy": 0,
                    "entryX": en[0],
                    "entryY": en[1],
                    "entryDx": 0,
                    "entryDy": 0,
                },
                source=src_ref.id,
                target=dst_zone_ref.id,
                explicit_exit=True,
                explicit_entry=True,
            )
            for idx, (ex, en) in enumerate(ports)
        ]
        if magnifier:
            mids = {
                "right": ((src_ref.right + dst_zone_ref.x) / 2.0, (src_ref.cy + dst_zone_ref.cy) / 2.0),
                "left": ((src_ref.x + dst_zone_ref.right) / 2.0, (src_ref.cy + dst_zone_ref.cy) / 2.0),
                "bottom": ((src_ref.cx + dst_zone_ref.cx) / 2.0, (src_ref.bottom + dst_zone_ref.y) / 2.0),
                "top": ((src_ref.cx + dst_zone_ref.cx) / 2.0, (src_ref.y + dst_zone_ref.bottom) / 2.0),
            }
            mx, my = mids.get(side, mids["right"])
            uri = self._icon_uri("magnifier-zoom", None)
            msz = float(magnifier_size)
            if uri:
                owned.append(self._img(self._sub_id(id, "mag_ic"), mx - msz / 2.0, my - msz / 2.0, msz, msz, uri))
            else:
                owned.append(
                    self._txt(self._sub_id(id, "mag_fb"), mx - 10, my - 10, 20, 20, "+", size=14, bold=True, color=color)
                )
        bx, by = min(src_ref.x, dst_zone_ref.x), min(src_ref.y, dst_zone_ref.y)
        return self._reg(
            NodeRef(
                id,
                bx,
                by,
                max(src_ref.right, dst_zone_ref.right) - bx,
                max(src_ref.bottom, dst_zone_ref.bottom) - by,
                _owned_cells=owned,
            )
        )

    def stacked_layers(
        self,
        id: str,
        label: str,
        x: float,
        y: float,
        w: float,
        h: float,
        count: int = 3,
        role: str = "primary",
        repeat_tag: Optional[str] = "\u00d7N",
        offset: float = 6,
        corner: str = "auto",
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """Layered offset stack representing repeated blocks (e.g. xN Transformer layers)."""
        self._claim_id(id)
        tok = self.role_style(role)
        c_st = self._corner_style(corner)
        sw = self.profile["default_stroke_width"]
        fsize = font_size if font_size is not None else self._fsize("L2_node", 14.5)
        k_max = max(1, int(count)) - 1
        cw, ch = max(24.0, w - k_max * offset), max(20.0, h - k_max * offset)
        owned = [
            self._v(
                self._sub_id(id, f"bg{i}"),
                x + i * offset,
                y + (k_max - i) * offset,
                cw,
                ch,
                {
                    **c_st,
                    "fillColor": "#FFFFFF" if i % 2 == 1 else tok["fill"],
                    "strokeColor": tok["stroke"],
                    "strokeWidth": max(1.1, sw - 0.2),
                    "opacity": 90,
                },
            )
            for i in range(k_max, 0, -1)
        ]
        owned.append(
            self._v(
                id,
                x,
                y + k_max * offset,
                cw,
                ch,
                {
                    **c_st,
                    "whiteSpace": "wrap",
                    "html": 1,
                    "fillColor": tok["fill"],
                    "strokeColor": tok["stroke"],
                    "strokeWidth": sw,
                    "fontSize": fsize,
                    "fontStyle": 1,
                    "fontColor": tok["font"],
                    "fontFamily": self.profile["font_family"],
                },
                label,
            )
        )
        if repeat_tag:
            tw = max(30.0, _visible_text_len(repeat_tag) * 7.8 + 12)
            owned.append(
                self._v(
                    self._sub_id(id, "rep"),
                    x + cw - tw + 4,
                    y + h - 16,
                    tw,
                    20,
                    {
                        "rounded": 1,
                        "absoluteArcSize": 1,
                        "arcSize": 10,
                        "whiteSpace": "wrap",
                        "html": 1,
                        "fillColor": "#FFFFFF",
                        "strokeColor": tok["stroke"],
                        "strokeWidth": 1.2,
                        "fontSize": 12,
                        "fontStyle": 1,
                        "fontColor": tok["font"],
                        "fontFamily": self.profile["font_family"],
                    },
                    html.escape(repeat_tag),
                )
            )
        return self._reg(NodeRef(id, x, y, w, h, _owned_cells=owned))

    def attention_mask_grid(
        self,
        id: str,
        x: float,
        y: float,
        rows: int,
        cols: int,
        pattern: Union[str, Sequence[Sequence[Any]]] = "causal",
        cell_size: float = 16,
        palette: Optional[Union[Dict[Any, str], Sequence[str]]] = None,
        row_labels: Optional[Sequence[str]] = None,
        col_labels: Optional[Sequence[str]] = None,
        title: Optional[str] = None,
        col_circles: Optional[Sequence[str]] = None,
        row_strips: Optional[Sequence[str]] = None,
        grid_stroke: Optional[str] = None,
        grid_stroke_width: float = 1.2,
        title_pos: str = "top",
        cell_w: Optional[float] = None,
        cell_h: Optional[float] = None,
        row_strip_w: Optional[float] = None,
        row_strip_gap: float = 6.0,
        col_circle_gap: float = 5.0,
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """Compact R x C colored/grayscale matrix with optional top circles & left prompt strips."""
        self._claim_id(id)
        cw = float(cell_w) if cell_w is not None else float(cell_size)
        ch = float(cell_h) if cell_h is not None else float(cell_size)

        if palette is None:
            pal: Dict[Any, str] = {
                0: "#F8F8F8",
                1: self.role_style("primary")["fill"],
                2: self.role_style("success")["fill"],
                3: self.role_style("secondary")["fill"],
                4: self.role_style("accent")["fill"],
            }
        else:
            pal = dict(palette) if isinstance(palette, dict) else {i: c for i, c in enumerate(palette)}

        t_fsize = font_size if font_size is not None else self._fsize("L3_edge", 12.5)
        tick_fsize = self._fsize("L4_card", 11.5)
        tpos = (title_pos or "top").lower()
        title_h = (max(22.0, t_fsize + 8.0) if title else 0.0)
        top_title_h = title_h if tpos == "top" else 0.0
        bot_title_h = title_h if tpos == "bottom" else 0.0

        circ_d = min(cw, ch) * 0.78 if col_circles else 0.0
        circ_h = (circ_d + col_circle_gap) if col_circles else 0.0
        col_h = 18.0 if col_labels else 0.0

        strip_w = (float(row_strip_w) if row_strip_w is not None else cw * 0.85) if row_strips else 0.0
        strip_total_w = (strip_w + row_strip_gap) if row_strips else 0.0
        row_w = max((_visible_text_len(str(r)) * 6.8 + 8 for r in row_labels), default=0.0) if row_labels else 0.0

        gw, gh = cols * cw, rows * ch
        tw = row_w + strip_total_w + gw
        th = top_title_h + col_h + circ_h + gh + bot_title_h
        gx = x + row_w + strip_total_w
        gy = y + top_title_h + col_h + circ_h

        owned = [self._v(id, x, y, tw, th, "rounded=0;fillColor=none;strokeColor=none;")]

        if title:
            ty = y if tpos == "top" else (gy + gh + 3.0)
            owned.append(
                self._txt(
                    self._sub_id(id, "title"),
                    x,
                    ty,
                    tw,
                    title_h,
                    title,
                    size=t_fsize,
                    bold=True,
                    valign="bottom" if tpos == "top" else "top",
                )
            )

        if col_labels:
            for c, lbl in enumerate(col_labels[:cols]):
                owned.append(
                    self._txt(
                        self._sub_id(id, f"cl{c}"),
                        gx + c * cw,
                        y + top_title_h,
                        cw,
                        col_h,
                        str(lbl),
                        size=tick_fsize,
                        valign="bottom",
                        color=self.profile["text_primary"],
                    )
                )

        bcol = grid_stroke or self.profile["text_primary"]

        if col_circles:
            cy_top = y + top_title_h + col_h
            for c, col_spec in enumerate(col_circles[:cols]):
                cfill = col_spec if str(col_spec).startswith("#") else self.role_style(str(col_spec))["fill"]
                cx_left = gx + c * cw + (cw - circ_d) / 2.0
                owned.append(
                    self._v(
                        self._sub_id(id, f"cc{c}"),
                        cx_left,
                        cy_top,
                        circ_d,
                        circ_d,
                        {
                            "ellipse": "",
                            "fillColor": cfill,
                            "strokeColor": bcol,
                            "strokeWidth": grid_stroke_width,
                        },
                    )
                )

        if row_strips:
            sx = x + row_w
            for r, strip_spec in enumerate(row_strips[:rows]):
                sfill = strip_spec if str(strip_spec).startswith("#") else self.role_style(str(strip_spec))["fill"]
                owned.append(
                    self._v(
                        self._sub_id(id, f"rs{r}"),
                        sx,
                        gy + r * ch,
                        strip_w,
                        ch,
                        {
                            "rounded": 0,
                            "fillColor": sfill,
                            "strokeColor": bcol,
                            "strokeWidth": grid_stroke_width,
                        },
                    )
                )

        if row_labels:
            for r, lbl in enumerate(row_labels[:rows]):
                owned.append(
                    self._txt(
                        self._sub_id(id, f"rl{r}"),
                        x,
                        gy + r * ch,
                        row_w,
                        ch,
                        str(lbl),
                        size=tick_fsize,
                        align="right",
                        color=self.profile["text_primary"],
                        extra={"spacingRight": 4},
                    )
                )

        blk = max(2, cols // 3)
        for r in range(rows):
            for c in range(cols):
                if isinstance(pattern, str):
                    if pattern == "causal":
                        val: Any = 1 if r >= c else 0
                    elif pattern == "block_sparse":
                        val = 2 if c == 0 else (1 if (r // blk) == (c // blk) else 0)
                    elif pattern == "sliding":
                        val = 1 if 0 <= (r - c) < blk else 0
                    else:
                        val = 1
                else:
                    val = pattern[r][c]

                if isinstance(val, str) and val.startswith("#"):
                    fill_c = val
                elif isinstance(val, float) and not isinstance(val, bool) and val not in pal:
                    fill_c = _gray_hex(val)
                else:
                    fill_c = pal.get(val, pal.get(0, "#F8F8F8"))

                owned.append(
                    self._v(
                        self._sub_id(id, f"c{r}_{c}"),
                        gx + c * cw,
                        gy + r * ch,
                        cw,
                        ch,
                        {
                            "rounded": 0,
                            "fillColor": fill_c,
                            "strokeColor": bcol,
                            "strokeWidth": grid_stroke_width,
                        },
                    )
                )

        return self._reg(
            NodeRef(
                id,
                x,
                y,
                tw,
                th,
                meta={"grid_box": (gx, gy, gw, gh)},
                _owned_cells=owned,
            )
        )

    def hatched_strip(
        self,
        id: str,
        x: float,
        y: float,
        n_cells: int,
        cell_w: float = 16,
        cell_h: float = 24,
        fill: str = "#F4B183",
        stripe: str = "#D96B27",
        stroke: str = "#000000",
        stroke_width: float = 1.4,
        label: Optional[str] = None,
        label_pos: str = "bottom",
        vertical: bool = False,
        stripe_width: float = 3.0,
        stripe_gap: float = 6.5,
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """Multi-cell token/prompt strip with razor-sharp 45-degree diagonal hatching."""
        self._claim_id(id)
        presets = self.profile.get("hatched_presets", {})
        if fill in presets:
            preset = presets[fill]
            fill = preset.get("fill", fill)
            stripe = preset.get("stripe", stripe)
            stroke = preset.get("stroke", stroke)

        n = max(1, int(n_cells))
        sw = (n * cell_w) if not vertical else cell_w
        sh = cell_h if not vertical else (n * cell_h)
        fsize = font_size if font_size is not None else self._fsize("L3_edge", 12.5)
        lpos = (label_pos or "bottom").lower()
        lbl_h = max(20.0, fsize + 8.0) if (label and lpos in ("top", "bottom")) else 0.0
        lbl_w = max(44.0, _visible_text_len(label) * fsize * 0.56 + 10.0) if (label and lpos in ("left", "right")) else 0.0

        tw = max(sw + lbl_w, sw)
        th = sh + lbl_h
        sx = x + (lbl_w if lpos == "left" else (tw - sw) / 2.0 if lpos in ("top", "bottom") else 0.0)
        sy = y + (lbl_h if lpos == "top" else 0.0)

        uri = _build_hatched_svg_uri(sw, sh, fill, stripe, stripe_width=stripe_width, stripe_gap=stripe_gap)
        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, tw, th, "rounded=0;fillColor=none;strokeColor=none;"),
            self._img(self._sub_id(id, "hatch_bg"), sx, sy, sw, sh, uri, aspect_fixed=False),
        ]
        for idx in range(n):
            cx = sx + (idx * cell_w if not vertical else 0.0)
            cy = sy + (0.0 if not vertical else idx * cell_h)
            owned.append(
                self._v(
                    self._sub_id(id, f"cell{idx}"),
                    cx,
                    cy,
                    cell_w,
                    cell_h,
                    {
                        "rounded": 0,
                        "fillColor": "none",
                        "strokeColor": stroke,
                        "strokeWidth": stroke_width,
                    },
                )
            )

        if label:
            if lpos == "top":
                owned.append(self._txt(self._sub_id(id, "lbl"), x, y, tw, lbl_h, label, size=fsize, valign="bottom"))
            elif lpos == "bottom":
                owned.append(self._txt(self._sub_id(id, "lbl"), x, sy + sh + 2, tw, lbl_h, label, size=fsize, valign="top"))
            elif lpos == "left":
                owned.append(self._txt(self._sub_id(id, "lbl"), x, sy, lbl_w - 4, sh, label, size=fsize, align="right"))
            elif lpos == "right":
                owned.append(self._txt(self._sub_id(id, "lbl"), sx + sw + 4, sy, lbl_w - 4, sh, label, size=fsize, align="left"))

        return self._reg(NodeRef(id, x, y, tw, th, meta={"strip_box": (sx, sy, sw, sh)}, _owned_cells=owned))

    def colorbar(
        self,
        id: str,
        x: float,
        y: float,
        w: float = 14,
        h: float = 54,
        top_label: str = "1",
        bottom_label: str = "0",
        title: Optional[str] = None,
        top_color: str = "#000000",
        bottom_color: str = "#FFFFFF",
        stroke: str = "#000000",
        stroke_width: float = 1.4,
        title_pos: str = "left",
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """Vertical grayscale or color gradient bar with crisp black frame and numeric ticks."""
        self._claim_id(id)
        fsize = font_size if font_size is not None else self._fsize("L4_card", 11.5)
        tpos = (title_pos or "left").lower()
        tick_w = max(18.0, max(_visible_text_len(top_label), _visible_text_len(bottom_label)) * fsize * 0.6 + 6.0)
        title_w = (max(56.0, min(110.0, _visible_text_len(title) * fsize * 0.45 + 12.0)) if (title and tpos == "left") else 0.0)
        title_h = (max(20.0, fsize + 6.0) if (title and tpos in ("top", "bottom")) else 0.0)

        bx = x + title_w
        by = y + (title_h if tpos == "top" else 0.0)
        tw = title_w + w + tick_w
        th = h + title_h

        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, tw, th, "rounded=0;fillColor=none;strokeColor=none;"),
            self._v(
                self._sub_id(id, "bar"),
                bx,
                by,
                w,
                h,
                {
                    "rounded": 0,
                    "fillColor": top_color,
                    "gradientColor": bottom_color,
                    "gradientDirection": "south",
                    "strokeColor": stroke,
                    "strokeWidth": stroke_width,
                },
            ),
        ]
        if top_label:
            owned.append(
                self._txt(
                    self._sub_id(id, "top"),
                    bx + w + 3,
                    by - 4,
                    tick_w - 2,
                    16,
                    top_label,
                    size=fsize,
                    align="left",
                    valign="top",
                    color=self.profile["text_primary"],
                )
            )
        if bottom_label:
            owned.append(
                self._txt(
                    self._sub_id(id, "bot"),
                    bx + w + 3,
                    by + h - 12,
                    tick_w - 2,
                    16,
                    bottom_label,
                    size=fsize,
                    align="left",
                    valign="bottom",
                    color=self.profile["text_primary"],
                )
            )
        if title:
            if tpos == "left":
                owned.append(
                    self._txt(
                        self._sub_id(id, "title"),
                        x,
                        by,
                        title_w - 4,
                        h,
                        title,
                        size=fsize,
                        align="right",
                        valign="middle",
                        color=self.profile["text_primary"],
                    )
                )
            elif tpos == "top":
                owned.append(self._txt(self._sub_id(id, "title"), x, y, tw, title_h, title, size=fsize, valign="bottom"))
            elif tpos == "bottom":
                owned.append(self._txt(self._sub_id(id, "title"), x, by + h + 2, tw, title_h, title, size=fsize, valign="top"))

        return self._reg(NodeRef(id, x, y, tw, th, meta={"bar_box": (bx, by, w, h)}, _owned_cells=owned))

    def mini_histogram(
        self,
        id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        values: Sequence[float],
        colors: Optional[Sequence[str]] = None,
        axis_label: str = "H",
        title: Optional[str] = None,
        orientation: str = "horizontal",
        threshold: Optional[Union[float, Tuple[float, str]]] = None,
        stroke: str = "#000000",
        fill: str = "#FFFFFF",
        left_strips: Optional[Sequence[str]] = None,
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """Crisp black-framed embedded horizontal or vertical mini histogram with optional threshold."""
        self._claim_id(id)
        vals = [max(0.0, float(v)) for v in values] or [0.5]
        n = len(vals)
        max_v = max(vals) or 1.0
        fsize = font_size if font_size is not None else self._fsize("L3_edge", 12.5)
        title_h = max(22.0, fsize + 8.0) if title else 0.0
        default_bar_fill = self.profile["roles"].get("hist_bar", self.role_style("primary"))["fill"]

        horiz = orientation.lower().startswith("h")
        is_sharp = self.profile.get("corner_mode") == "sharp"
        owned: List[Dict[str, Any]] = [
            self._v(
                id,
                x,
                y,
                w,
                h,
                {
                    "rounded": 0 if is_sharp else 1,
                    "absoluteArcSize": None if is_sharp else 1,
                    "arcSize": None if is_sharp else 6,
                    "fillColor": fill,
                    "strokeColor": stroke,
                    "strokeWidth": max(1.3, self.profile["default_stroke_width"] - 0.1),
                },
            )
        ]

        ax_lbl_html = (
            math_label(axis_label)
            if (axis_label and len(axis_label) == 1 and axis_label.isalpha())
            else (axis_label or "")
        )

        if horiz:
            pad_l = 8.0
            pad_r = 22.0 if axis_label else 10.0
            pad_t = 18.0
            pad_b = 8.0
            strip_w = 14.0 if left_strips else 0.0
            strip_gap = 4.0 if left_strips else 0.0
            ax_x = x + pad_l + strip_w + strip_gap
            plot_w = max(20.0, (x + w - pad_r) - ax_x)
            plot_y = y + pad_t
            plot_h = max(20.0, h - pad_t - pad_b)
            row_h = plot_h / n
            bar_h = max(4.0, row_h * 0.72)

            # Vertical baseline and top horizontal axis arrow
            owned.append(
                self._e(
                    self._sub_id(id, "ax_v"),
                    {"edgeStyle": "none", "endArrow": "none", "startArrow": "none", "strokeColor": stroke, "strokeWidth": 1.3},
                    source_pt=(ax_x, plot_y - 6),
                    target_pt=(ax_x, plot_y + plot_h),
                )
            )
            owned.append(
                self._e(
                    self._sub_id(id, "ax_h"),
                    {"edgeStyle": "none", "endArrow": "blockThin", "endFill": 1, "endSize": 5, "startArrow": "none", "strokeColor": stroke, "strokeWidth": 1.3},
                    source_pt=(ax_x, plot_y - 6),
                    target_pt=(ax_x + plot_w + 4, plot_y - 6),
                )
            )
            if ax_lbl_html:
                owned.append(
                    self._txt(
                        self._sub_id(id, "ax_lbl"),
                        ax_x + plot_w + 3,
                        plot_y - 16,
                        20,
                        18,
                        ax_lbl_html,
                        size=fsize,
                        align="left",
                        color=stroke,
                    )
                )

            for i, val in enumerate(vals):
                ry = plot_y + i * row_h
                if left_strips and i < len(left_strips):
                    sf = left_strips[i]
                    sfill = sf if str(sf).startswith("#") else self.role_style(str(sf))["fill"]
                    owned.append(
                        self._v(
                            self._sub_id(id, f"ls{i}"),
                            x + pad_l,
                            ry,
                            strip_w,
                            row_h,
                            {"rounded": 0, "fillColor": sfill, "strokeColor": stroke, "strokeWidth": 1.1},
                        )
                    )
                bw = max(3.0, (val / max_v) * plot_w)
                bf = colors[i] if (colors and i < len(colors)) else default_bar_fill
                bfill = bf if str(bf).startswith("#") else self.role_style(str(bf))["fill"]
                owned.append(
                    self._v(
                        self._sub_id(id, f"b{i}"),
                        ax_x,
                        ry + (row_h - bar_h) / 2.0,
                        bw,
                        bar_h,
                        {"rounded": 0, "fillColor": bfill, "strokeColor": stroke, "strokeWidth": 1.2},
                    )
                )

            if threshold is not None:
                th_val, th_lbl = threshold if isinstance(threshold, tuple) else (float(threshold), None)
                tx = ax_x + max(0.0, min(1.0, float(th_val) / max_v)) * plot_w
                owned.append(
                    self._e(
                        self._sub_id(id, "thresh"),
                        {
                            "edgeStyle": "none",
                            "endArrow": "none",
                            "startArrow": "none",
                            "dashed": 1,
                            "dashPattern": "4 3",
                            "strokeColor": "#C00000",
                            "strokeWidth": 1.4,
                        },
                        source_pt=(tx, plot_y - 4),
                        target_pt=(tx, plot_y + plot_h),
                    )
                )
                if th_lbl:
                    owned.append(
                        self._txt(
                            self._sub_id(id, "th_lbl"),
                            tx - 24,
                            plot_y + plot_h - 14,
                            48,
                            16,
                            str(th_lbl),
                            size=10.5,
                            bold=True,
                            color="#C00000",
                        )
                    )
        else:
            pad_l = 22.0 if axis_label else 10.0
            pad_r = 10.0
            pad_t = 16.0
            pad_b = 10.0
            plot_x = x + pad_l
            plot_w = max(20.0, w - pad_l - pad_r)
            plot_y = y + pad_t
            plot_h = max(20.0, h - pad_t - pad_b)
            col_w = plot_w / n
            bar_w = max(4.0, col_w * 0.72)

            owned.append(
                self._e(
                    self._sub_id(id, "ax_h"),
                    {"edgeStyle": "none", "endArrow": "none", "startArrow": "none", "strokeColor": stroke, "strokeWidth": 1.3},
                    source_pt=(plot_x, plot_y + plot_h),
                    target_pt=(plot_x + plot_w, plot_y + plot_h),
                )
            )
            owned.append(
                self._e(
                    self._sub_id(id, "ax_v"),
                    {"edgeStyle": "none", "endArrow": "blockThin", "endFill": 1, "endSize": 5, "startArrow": "none", "strokeColor": stroke, "strokeWidth": 1.3},
                    source_pt=(plot_x, plot_y + plot_h),
                    target_pt=(plot_x, plot_y - 4),
                )
            )
            if ax_lbl_html:
                owned.append(
                    self._txt(
                        self._sub_id(id, "ax_lbl"),
                        x + 1,
                        plot_y - 14,
                        max(14.0, pad_l - 5),
                        18,
                        ax_lbl_html,
                        size=fsize,
                        align="right",
                        color=stroke,
                    )
                )
            for i, val in enumerate(vals):
                bh = max(3.0, (val / max_v) * plot_h)
                bf = colors[i] if (colors and i < len(colors)) else default_bar_fill
                bfill = bf if str(bf).startswith("#") else self.role_style(str(bf))["fill"]
                owned.append(
                    self._v(
                        self._sub_id(id, f"b{i}"),
                        plot_x + i * col_w + (col_w - bar_w) / 2.0,
                        plot_y + plot_h - bh,
                        bar_w,
                        bh,
                        {"rounded": 0, "fillColor": bfill, "strokeColor": stroke, "strokeWidth": 1.2},
                    )
                )
            if threshold is not None:
                th_val, th_lbl = threshold if isinstance(threshold, tuple) else (float(threshold), None)
                ty = plot_y + plot_h - max(0.0, min(1.0, float(th_val) / max_v)) * plot_h
                owned.append(
                    self._e(
                        self._sub_id(id, "thresh"),
                        {
                            "edgeStyle": "none",
                            "endArrow": "none",
                            "startArrow": "none",
                            "dashed": 1,
                            "dashPattern": "4 3",
                            "strokeColor": "#C00000",
                            "strokeWidth": 1.4,
                        },
                        source_pt=(plot_x, ty),
                        target_pt=(plot_x + plot_w, ty),
                    )
                )
                if th_lbl:
                    owned.append(
                        self._txt(
                            self._sub_id(id, "th_lbl"),
                            plot_x + plot_w - 46,
                            ty - 16,
                            46,
                            16,
                            str(th_lbl),
                            size=10.5,
                            bold=True,
                            align="right",
                            color="#C00000",
                        )
                    )

        if title:
            owned.append(
                self._txt(
                    self._sub_id(id, "title"),
                    x - 8,
                    y + h + 3,
                    w + 16,
                    title_h,
                    title,
                    size=fsize,
                    bold=False,
                    valign="top",
                    color=self.profile["text_primary"],
                )
            )

        return self._reg(NodeRef(id, x, y, w, h + title_h, meta={"box": (x, y, w, h)}, _owned_cells=owned))

    def stacked_media(
        self,
        id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        image_paths: Sequence[Optional[Union[str, Path]]],
        offset: float = 6,
        caption: Optional[str] = None,
        border_color: Optional[str] = None,
        border_width: float = 1.5,
        direction: str = "dr",
        placeholder_titles: Optional[Sequence[str]] = None,
    ) -> NodeRef:
        """Cascading offset stack of real video frames or dataset image cards."""
        self._claim_id(id)
        items = list(image_paths) if image_paths else [None, None, None]
        k = len(items)
        cap_h = 22.0 if caption else 0.0
        avail_h = max(28.0, h - cap_h)
        off = abs(float(offset))
        cw = max(28.0, w - (k - 1) * off)
        ch = max(24.0, avail_h - (k - 1) * off)
        bcol = border_color or self.profile["text_primary"]
        dcode = (direction or "dr").lower()

        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, w, h, "rounded=0;fillColor=none;strokeColor=none;")
        ]

        for idx, img_spec in enumerate(items):
            if dcode == "dl":
                fx = x + (k - 1 - idx) * off
                fy = y + idx * off
            elif dcode == "ur":
                fx = x + idx * off
                fy = y + (k - 1 - idx) * off
            elif dcode == "ul":
                fx = x + (k - 1 - idx) * off
                fy = y + (k - 1 - idx) * off
            else:  # "dr"
                fx = x + idx * off
                fy = y + idx * off

            img_file = Path(img_spec) if img_spec else None
            if img_file is not None and img_file.is_file():
                mime, iw, ih, raw = _probe_image(img_file)
                uri = (
                    _encode_svg_uri(raw.decode("utf-8", errors="ignore"))
                    if mime == "svg+xml"
                    else f"data:image/{mime},{base64.b64encode(raw).decode('ascii')}"
                )
                # Lock card frame tightly to image aspect ratio to avoid pillarbox side bars.
                sc = min(cw / max(1.0, iw), ch / max(1.0, ih))
                fw, fh = iw * sc, ih * sc
                cfx = fx + (cw - fw) / 2.0
                cfy = fy + (ch - fh) / 2.0
                owned.append(
                    self._v(
                        self._sub_id(id, f"fr{idx}"),
                        cfx,
                        cfy,
                        fw,
                        fh,
                        {
                            "rounded": 0,
                            "fillColor": "#FFFFFF",
                            "strokeColor": bcol,
                            "strokeWidth": border_width,
                        },
                    )
                )
                owned.append(
                    self._img(
                        self._sub_id(id, f"im{idx}"),
                        cfx + 1.0,
                        cfy + 1.0,
                        max(4.0, fw - 2.0),
                        max(4.0, fh - 2.0),
                        uri,
                    )
                )
            else:
                ph_lbl = (
                    placeholder_titles[idx]
                    if (placeholder_titles and idx < len(placeholder_titles))
                    else f"Frame {idx + 1}"
                )
                owned.append(
                    self._v(
                        self._sub_id(id, f"fr{idx}"),
                        fx,
                        fy,
                        cw,
                        ch,
                        {
                            "rounded": 0,
                            "whiteSpace": "wrap",
                            "html": 1,
                            "fillColor": "#F8F8F8" if idx % 2 == 0 else "#FFFFFF",
                            "strokeColor": bcol,
                            "strokeWidth": border_width,
                            "fontSize": 11.5,
                            "fontStyle": 2,
                            "fontColor": self.profile["text_secondary"],
                            "fontFamily": self.profile["font_family"],
                        },
                        html.escape(ph_lbl),
                    )
                )

        if caption:
            owned.append(
                self._txt(
                    self._sub_id(id, "cap"),
                    x,
                    y + avail_h + 2,
                    w,
                    cap_h,
                    caption,
                    size=self._fsize("L3_edge", 12.5),
                    valign="top",
                    color=self.profile["text_primary"],
                )
            )
        return self._reg(NodeRef(id, x, y, w, h, _owned_cells=owned))

    def bracket_label(
        self,
        id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        side: str = "left",
        color: str = "#000000",
        stroke_width: float = 1.6,
        font_size: Optional[float] = None,
        style: str = "square",
        fill: Optional[str] = None,
        bold: bool = True,
        rotated: Optional[bool] = None,
    ) -> NodeRef:
        """Crisp vertical or horizontal bracket / iteration span arrow with aligned label."""
        self._claim_id(id)
        sd = (side or "left").lower()
        st_kind = (style or "square").lower()
        fsize = font_size if font_size is not None else self._fsize("L3_edge", 12.5)
        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, w, h, "rounded=0;fillColor=none;strokeColor=none;")
        ]

        if sd in ("left", "right"):
            is_left = sd == "left"
            use_rot = (w < h * 0.7) if rotated is None else bool(rotated)
            if st_kind == "arrow_span":
                # Gold #3 style: vertical tick delimiters + shaded vertical band + downward span arrow + rotated label
                shaft_w = min(18.0, max(10.0, w * 0.36))
                lbl_w = max(16.0, w - shaft_w - 6.0)
                sx = (x + lbl_w + 4.0) if is_left else (x + 2.0)
                lx = x if is_left else (x + shaft_w + 6.0)
                band_fill = fill or self.profile["roles"].get("domain_cur", {"fill": "#DBE4F2"})["fill"]
                owned.append(
                    self._v(
                        self._sub_id(id, "band"),
                        sx,
                        y + 2,
                        shaft_w,
                        max(12.0, h - 4),
                        {
                            "rounded": 0,
                            "fillColor": band_fill,
                            "strokeColor": color,
                            "strokeWidth": max(1.2, stroke_width - 0.2),
                        },
                    )
                )
                ax_x = sx + shaft_w / 2.0
                owned.append(
                    self._e(
                        self._sub_id(id, "arrow"),
                        {
                            "edgeStyle": "none",
                            "endArrow": "blockThin",
                            "endFill": 1,
                            "endSize": 6,
                            "startArrow": "none",
                            "strokeColor": color,
                            "strokeWidth": stroke_width,
                        },
                        source_pt=(ax_x, y + 2),
                        target_pt=(ax_x, y + h - 2),
                    )
                )
                for tid, ty in (("t0", y + 1), ("t1", y + h - 1)):
                    owned.append(
                        self._e(
                            self._sub_id(id, tid),
                            {"edgeStyle": "none", "endArrow": "none", "startArrow": "none", "strokeColor": color, "strokeWidth": stroke_width},
                            source_pt=(x, ty),
                            target_pt=(x + w, ty),
                        )
                    )
                owned.append(
                    self._txt(
                        self._sub_id(id, "lbl"),
                        lx,
                        y + 4,
                        lbl_w,
                        max(16.0, h - 8),
                        label,
                        size=fsize,
                        bold=bold,
                        color=color,
                        extra={"horizontal": 0} if use_rot else None,
                    )
                )
            elif st_kind == "curly":
                bw = min(16.0, max(10.0, w * 0.28))
                bx = (x + w - bw) if is_left else x
                lx = x if is_left else (x + bw + 4)
                lw = max(16.0, w - bw - 4)
                owned.append(
                    self._v(
                        self._sub_id(id, "brace"),
                        bx,
                        y,
                        bw,
                        h,
                        {
                            "shape": "curlyBracket",
                            "whiteSpace": "wrap",
                            "html": 1,
                            "rounded": 1,
                            "flipH": 0 if is_left else 1,
                            "strokeColor": color,
                            "strokeWidth": stroke_width,
                            "fillColor": "none",
                        },
                    )
                )
                owned.append(
                    self._txt(
                        self._sub_id(id, "lbl"),
                        lx,
                        y,
                        lw,
                        h,
                        label,
                        size=fsize,
                        bold=bold,
                        align="right" if (is_left and not use_rot) else ("left" if (not is_left and not use_rot) else "center"),
                        color=color,
                        extra={"horizontal": 0} if use_rot else None,
                    )
                )
            else:
                # Crisp geometric square bracket
                tick = min(10.0, max(6.0, w * 0.22))
                spine_x = (x + w - tick) if is_left else (x + tick)
                tip_x = (x + w) if is_left else x
                lx = x if is_left else (spine_x + 4)
                lw = max(16.0, (spine_x - x - 4) if is_left else (x + w - spine_x - 4))
                owned.append(
                    self._e(
                        self._sub_id(id, "spine"),
                        {"edgeStyle": "none", "endArrow": "none", "startArrow": "none", "strokeColor": color, "strokeWidth": stroke_width},
                        source_pt=(tip_x, y),
                        target_pt=(tip_x, y + h),
                        points=[(spine_x, y), (spine_x, y + h)],
                    )
                )
                owned.append(
                    self._txt(
                        self._sub_id(id, "lbl"),
                        lx,
                        y,
                        lw,
                        h,
                        label,
                        size=fsize,
                        bold=bold,
                        align="right" if (is_left and not use_rot) else ("left" if (not is_left and not use_rot) else "center"),
                        color=color,
                        extra={"horizontal": 0} if use_rot else None,
                    )
                )
        else:
            is_top = sd == "top"
            if st_kind == "arrow_span":
                sy = (y + h - 8) if is_top else (y + 8)
                owned.append(
                    self._e(
                        self._sub_id(id, "span"),
                        {
                            "edgeStyle": "none",
                            "startArrow": "blockThin",
                            "startFill": 1,
                            "startSize": 5,
                            "endArrow": "blockThin",
                            "endFill": 1,
                            "endSize": 5,
                            "strokeColor": color,
                            "strokeWidth": stroke_width,
                        },
                        source_pt=(x + 2, sy),
                        target_pt=(x + w - 2, sy),
                    )
                )
                ly = y if is_top else (sy + 4)
                lh = max(16.0, (sy - y - 2) if is_top else (y + h - sy - 4))
                owned.append(self._txt(self._sub_id(id, "lbl"), x, ly, w, lh, label, size=fsize, bold=bold, color=color))
            else:
                tick = min(10.0, max(6.0, h * 0.25))
                spine_y = (y + h - tick) if is_top else (y + tick)
                tip_y = (y + h) if is_top else y
                owned.append(
                    self._e(
                        self._sub_id(id, "spine"),
                        {"edgeStyle": "none", "endArrow": "none", "startArrow": "none", "strokeColor": color, "strokeWidth": stroke_width},
                        source_pt=(x, tip_y),
                        target_pt=(x + w, tip_y),
                        points=[(x, spine_y), (x + w, spine_y)],
                    )
                )
                ly = y if is_top else (spine_y + 2)
                lh = max(16.0, (spine_y - y - 2) if is_top else (y + h - spine_y - 2))
                owned.append(
                    self._txt(
                        self._sub_id(id, "lbl"),
                        x,
                        ly,
                        w,
                        lh,
                        label,
                        size=fsize,
                        bold=bold,
                        valign="bottom" if is_top else "top",
                        color=color,
                    )
                )

        return self._reg(NodeRef(id, x, y, w, h, _owned_cells=owned))

    def inline_key(
        self,
        id: str,
        items: Sequence[Union[Dict[str, Any], Tuple[str, str]]],
        x: float,
        y: float,
        orientation: str = "vertical",
        font_size: float = 13,
        gap: Optional[float] = None,
        item_height: float = 26,
        icon_size: float = 20,
        bold: bool = True,
        color: Optional[str] = None,
    ) -> NodeRef:
        """Borderless, background-free minimalist symbol/icon legend key (vertical or horizontal)."""
        self._claim_id(id)
        parsed: List[Dict[str, Any]] = []
        for it in items:
            if isinstance(it, tuple):
                k0, lbl = it
                if (ICONS_DIR / f"{k0}.svg").is_file():
                    parsed.append({"type": "icon", "icon": k0, "label": lbl})
                elif k0 in _BADGE_PRESETS:
                    parsed.append({"type": "icon", "icon": _BADGE_PRESETS[k0][0], "label": lbl})
                else:
                    parsed.append({"type": "box", "role": k0, "label": lbl})
            else:
                parsed.append(dict(it))

        is_vert = orientation.lower().startswith("v")
        igap = float(gap) if gap is not None else (6.0 if is_vert else 18.0)
        txt_col = color or self.profile["text_primary"]

        def _glyph_w(sp: Dict[str, Any]) -> float:
            k = sp.get("type", "icon")
            if k == "strip":
                return max(26.0, len(sp.get("colors", [1, 2, 3, 4])) * 9.0)
            if k == "circles":
                cols = sp.get("colors", ["#8DA8D6"])
                return max(16.0, len(cols) * 13.0 + max(0, len(cols) - 1) * 2.5)
            if k == "hatched":
                return 34.0
            if k == "arrow":
                return 28.0
            return max(22.0, icon_size + 2.0)

        g_widths = [_glyph_w(sp) for sp in parsed]
        max_gw = max(g_widths, default=24.0) if is_vert else 0.0
        item_widths: List[float] = []
        for sp, gw in zip(parsed, g_widths):
            lbl_len = _visible_text_len(str(sp.get("label", "")))
            lw = max(36.0, lbl_len * font_size * 0.60 + 10.0)
            item_widths.append((max_gw if is_vert else gw) + 8.0 + lw)

        if is_vert:
            tw = max(item_widths, default=80.0)
            th = len(parsed) * item_height + max(0, len(parsed) - 1) * igap
        else:
            tw = sum(item_widths) + max(0, len(parsed) - 1) * igap
            th = item_height

        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, tw, th, "rounded=0;fillColor=none;strokeColor=none;")
        ]

        cur_x, cur_y = x, y
        for idx, (sp, gw, iw) in enumerate(zip(parsed, g_widths, item_widths)):
            slot_gw = max_gw if is_vert else gw
            gx = cur_x + (slot_gw - gw) / 2.0
            my = cur_y + item_height / 2.0
            kind = sp.get("type", "icon")
            lbl = str(sp.get("label", ""))

            if kind == "icon":
                icon_id = str(sp.get("icon", ""))
                if icon_id in _BADGE_PRESETS:
                    icon_id = _BADGE_PRESETS[icon_id][0]
                uri = self._icon_uri(icon_id, sp.get("color"))
                if uri:
                    owned.append(
                        self._img(
                            self._sub_id(id, f"i{idx}"),
                            cur_x + (slot_gw - icon_size) / 2.0,
                            my - icon_size / 2.0,
                            icon_size,
                            icon_size,
                            uri,
                        )
                    )
            elif kind == "symbol":
                sym = str(sp.get("symbol", "\u2295"))
                scol = sp.get("color", txt_col)
                if sp.get("circle"):
                    cd = max(18.0, icon_size)
                    owned.append(
                        self._v(
                            self._sub_id(id, f"s{idx}"),
                            cur_x + (slot_gw - cd) / 2.0,
                            my - cd / 2.0,
                            cd,
                            cd,
                            {
                                "ellipse": "",
                                "whiteSpace": "wrap",
                                "html": 1,
                                "fillColor": sp.get("fill", "#FFFFFF"),
                                "strokeColor": scol,
                                "strokeWidth": 1.6,
                                "fontSize": font_size + 1,
                                "fontStyle": 1,
                                "fontColor": scol,
                                "fontFamily": self.profile["math_font"],
                            },
                            sym,
                        )
                    )
                else:
                    owned.append(
                        self._txt(
                            self._sub_id(id, f"s{idx}"),
                            cur_x,
                            my - 11,
                            slot_gw,
                            22,
                            sym,
                            size=font_size + 4,
                            bold=True,
                            color=scol,
                            extra={"fontFamily": self.profile["math_font"]},
                        )
                    )
            elif kind == "strip":
                cols = sp.get("colors", ["#D1E7C2"] * 4)
                cw_s = gw / max(1, len(cols))
                sh_s = 16.0
                sc = sp.get("stroke", self.profile["text_primary"])
                for ci, col_c in enumerate(cols):
                    cf = col_c if str(col_c).startswith("#") else self.role_style(str(col_c))["fill"]
                    owned.append(
                        self._v(
                            self._sub_id(id, f"st{idx}_{ci}"),
                            gx + ci * cw_s,
                            my - sh_s / 2.0,
                            cw_s,
                            sh_s,
                            {"rounded": 0, "fillColor": cf, "strokeColor": sc, "strokeWidth": 1.2},
                        )
                    )
            elif kind == "circles":
                cols = sp.get("colors", ["#8DA8D6"])
                cd = 13.0
                sc = sp.get("stroke", self.profile["text_primary"])
                cx0 = gx
                for ci, col_c in enumerate(cols):
                    cf = col_c if str(col_c).startswith("#") else self.role_style(str(col_c))["fill"]
                    owned.append(
                        self._v(
                            self._sub_id(id, f"cr{idx}_{ci}"),
                            cx0 + ci * (cd + 2.5),
                            my - cd / 2.0,
                            cd,
                            cd,
                            {"ellipse": "", "fillColor": cf, "strokeColor": sc, "strokeWidth": 1.2},
                        )
                    )
            elif kind == "hatched":
                hf = sp.get("fill", "#FED9B9")
                hs = sp.get("stripe", "#F87903")
                sc = sp.get("stroke", self.profile["text_primary"])
                h_uri = _build_hatched_svg_uri(gw, 16.0, hf, hs)
                owned.append(self._img(self._sub_id(id, f"hi{idx}"), gx, my - 8, gw, 16.0, h_uri, aspect_fixed=False))
                owned.append(
                    self._v(
                        self._sub_id(id, f"hb{idx}"),
                        gx,
                        my - 8,
                        gw,
                        16.0,
                        {"rounded": 0, "fillColor": "none", "strokeColor": sc, "strokeWidth": 1.2},
                    )
                )
            elif kind == "arrow":
                ast = sp.get("style", "solid")
                owned.append(
                    self._e(
                        self._sub_id(id, f"a{idx}"),
                        {
                            "edgeStyle": "none",
                            "endArrow": "blockThin",
                            "endFill": 1,
                            "endSize": 5,
                            "strokeColor": sp.get("color", self.profile["edge_color"]),
                            "strokeWidth": 2.2 if ast == "bold" else 1.5,
                            "dashed": 1 if ast in ("dashed", "dotted") else 0,
                            "dashPattern": "4 3" if ast == "dashed" else ("2 2" if ast == "dotted" else None),
                        },
                        source_pt=(gx, my),
                        target_pt=(gx + gw, my),
                    )
                )
            else:  # "box"
                tok = self.role_style(sp.get("role", "primary"))
                cst = self._corner_style(sp.get("corner", "auto"))
                owned.append(
                    self._v(
                        self._sub_id(id, f"b{idx}"),
                        cur_x + (slot_gw - 20.0) / 2.0,
                        my - 7.5,
                        20.0,
                        15.0,
                        {
                            **cst,
                            "fillColor": sp.get("fill", tok["fill"]),
                            "strokeColor": sp.get("stroke", tok["stroke"]),
                            "strokeWidth": 1.3,
                        },
                    )
                )

            owned.append(
                self._txt(
                    self._sub_id(id, f"t{idx}"),
                    cur_x + slot_gw + 8.0,
                    cur_y,
                    iw - slot_gw - 6.0,
                    item_height,
                    lbl,
                    size=font_size,
                    bold=bold,
                    align="left",
                    color=txt_col,
                )
            )
            if is_vert:
                cur_y += item_height + igap
            else:
                cur_x += iw + igap

        return self._reg(NodeRef(id, x, y, tw, th, _owned_cells=owned))

    def evidence_card(
        self,
        id: str,
        title: str,
        lines: Sequence[Union[str, Tuple[str, str, str]]],
        x: float,
        y: float,
        w: float,
        h: float,
        role: str = "code",
        mono: bool = True,
        font_size: Optional[float] = None,
        dashed: bool = False,
        corner: str = "auto",
    ) -> NodeRef:
        """Compact Prompt / JSON / SQL / Log evidence card with syntax-highlighted lines."""
        self._claim_id(id)
        tok = self.role_style(role)
        hdr_h = 28.0
        fsize = font_size if font_size is not None else self._fsize("L4_card", 11.5)
        body_html = "<br/>".join(_highlight_evidence_line(ln) for ln in lines)
        c_st = self._corner_style(corner)
        owned = [
            self._v(
                id,
                x,
                y,
                w,
                h,
                {
                    **c_st,
                    "fillColor": tok["fill"],
                    "strokeColor": tok["stroke"],
                    "strokeWidth": max(1.2, self.profile["default_stroke_width"] - 0.3),
                    "dashed": 1 if dashed else 0,
                    "dashPattern": "5 4" if dashed else None,
                },
            ),
            self._v(
                self._sub_id(id, "hdr"),
                x,
                y,
                w,
                hdr_h,
                {
                    **c_st,
                    "whiteSpace": "wrap",
                    "html": 1,
                    "fillColor": self.role_style("neutral")["fill"],
                    "strokeColor": tok["stroke"],
                    "strokeWidth": 1.0,
                    "align": "left",
                    "verticalAlign": "middle",
                    "spacingLeft": 10,
                    "fontSize": self._fsize("L3_edge", 12.5),
                    "fontStyle": 1,
                    "fontColor": tok["font"],
                    "fontFamily": self.profile["font_family"],
                },
                title,
            ),
            self._txt(
                self._sub_id(id, "body"),
                x,
                y + hdr_h,
                w,
                max(16.0, h - hdr_h),
                body_html,
                size=fsize,
                align="left",
                valign="top",
                color=tok["font"],
                extra={
                    "spacingTop": 6,
                    "spacingLeft": 10,
                    "spacingRight": 10,
                    "fontFamily": self.profile["mono_font"] if mono else self.profile["font_family"],
                },
            ),
        ]
        return self._reg(NodeRef(id, x, y, w, h, _owned_cells=owned))

    def legend_bar(
        self,
        id: str,
        items: Sequence[Union[Dict[str, Any], Tuple[str, str]]],
        x: float,
        y: float,
        w: Optional[float] = None,
        h: float = 34,
        dashed: bool = True,
        borderless: bool = False,
    ) -> NodeRef:
        """Horizontal compact legend strip packing swatches, arrows, native icons, and symbols."""
        self._claim_id(id)
        parsed = [
            {"type": "box", "role": it[0], "label": it[1]} if isinstance(it, tuple) else dict(it)
            for it in items
        ]
        gw, igap = 24.0, 20.0
        fsize = self._fsize("L3_edge", 12.5)
        widths = [gw + 7.0 + max(28.0, _visible_text_len(str(p.get("label", ""))) * fsize * 0.56) for p in parsed]
        cw = sum(widths) + max(0, len(widths) - 1) * igap
        tw = float(w) if w is not None else math.ceil((cw + 28) / self.grid_size) * self.grid_size
        bg_st: Dict[str, Any] = (
            {"rounded": 0, "fillColor": "none", "strokeColor": "none"}
            if borderless
            else {
                "rounded": 1,
                "absoluteArcSize": 1,
                "arcSize": 10,
                "fillColor": "#FFFFFF",
                "strokeColor": self.profile["roles"]["card"]["stroke"],
                "strokeWidth": 1.1,
                "dashed": 1 if dashed else 0,
                "dashPattern": "5 4" if dashed else None,
            }
        )
        owned = [self._v(id, x, y, tw, h, bg_st)]
        cx, my = x + max(12.0, (tw - cw) / 2.0), y + h / 2.0
        for idx, (sp, iw) in enumerate(zip(parsed, widths)):
            kind, lbl = sp.get("type", "box"), str(sp.get("label", ""))
            if kind == "arrow":
                ast = sp.get("style", "solid")
                owned.append(
                    self._e(
                        self._sub_id(id, f"a{idx}"),
                        {
                            "edgeStyle": "none",
                            "endArrow": "blockThin",
                            "endFill": 1,
                            "endSize": 5,
                            "strokeColor": sp.get("color", self.profile["edge_color"]),
                            "strokeWidth": 2.2 if ast == "bold" else 1.5,
                            "dashed": 1 if ast in ("dashed", "dotted") else 0,
                            "dashPattern": "4 3" if ast == "dashed" else ("2 2" if ast == "dotted" else None),
                        },
                        source_pt=(cx, my),
                        target_pt=(cx + gw, my),
                    )
                )
            elif kind == "icon":
                uri = self._icon_uri(str(sp.get("icon", "")), sp.get("color"))
                if uri:
                    owned.append(self._img(self._sub_id(id, f"i{idx}"), cx + 3, my - 9, 18, 18, uri))
            elif kind == "symbol":
                owned.append(
                    self._txt(
                        self._sub_id(id, f"s{idx}"),
                        cx,
                        my - 10,
                        gw,
                        20,
                        str(sp.get("symbol", "\u2295")),
                        size=15,
                        bold=True,
                        color=sp.get("color", self.profile["text_primary"]),
                        extra={"fontFamily": self.profile["math_font"]},
                    )
                )
            else:
                tok = self.role_style(sp.get("role", "primary"))
                owned.append(
                    self._v(
                        self._sub_id(id, f"b{idx}"),
                        cx + 3,
                        my - 7.5,
                        18,
                        15,
                        {
                            "rounded": 1,
                            "absoluteArcSize": 1,
                            "arcSize": 4,
                            "fillColor": sp.get("fill", tok["fill"]),
                            "strokeColor": sp.get("stroke", tok["stroke"]),
                            "strokeWidth": 1.2,
                        },
                    )
                )
            owned.append(
                self._txt(
                    self._sub_id(id, f"t{idx}"),
                    cx + gw + 6,
                    y,
                    iw - gw - 4,
                    h,
                    lbl,
                    size=fsize,
                    bold=True,
                    align="left",
                )
            )
            cx += iw + igap
        return self._reg(NodeRef(id, x, y, tw, h, _owned_cells=owned))

    def swimlane_band(
        self,
        id: str,
        columns: Sequence[Union[str, Dict[str, Any]]],
        stages: Sequence[Union[str, Dict[str, Any]]],
        x: float,
        y: float,
        w: float,
        h: float,
    ) -> NodeRef:
        """Multi-stage protocol swimlane with vertical lifelines and shaded phase bands."""
        self._claim_id(id)
        hdr_h, st_lbl_w = 38.0, (104.0 if stages else 0.0)
        body_y, body_h = y + hdr_h + 8, max(40.0, h - hdr_h - 8)
        owned = [self._v(id, x, y, w, h, "rounded=0;fillColor=none;strokeColor=none;")]

        s_roles = ["zone", "zone_cool", "zone_warm", "zone_green"]
        stage_ys: List[Tuple[float, float]] = []
        if stages:
            ratios = [float(s["ratio"]) if isinstance(s, dict) and "ratio" in s else 1.0 for s in stages]
            tot_r, cur_y = (sum(ratios) or 1.0), body_y
            for i, (st, rat) in enumerate(zip(stages, ratios)):
                s_lbl = st if isinstance(st, str) else str(st.get("label", ""))
                s_role = st.get("role", s_roles[i % 4]) if isinstance(st, dict) else s_roles[i % 4]
                sh, tok = body_h * (rat / tot_r), self.role_style(s_role)
                owned.append(
                    self._v(
                        self._sub_id(id, f"st{i}"),
                        x,
                        cur_y,
                        w,
                        sh - 4,
                        {
                            "rounded": 1,
                            "absoluteArcSize": 1,
                            "arcSize": 8,
                            "whiteSpace": "wrap",
                            "html": 1,
                            "fillColor": tok["fill"],
                            "strokeColor": tok["stroke"],
                            "strokeWidth": 1.1,
                            "dashed": 1,
                            "dashPattern": "5 4",
                            "align": "left",
                            "verticalAlign": "middle",
                            "spacingLeft": 10,
                            "fontSize": self._fsize("L3_edge", 12.5),
                            "fontStyle": 1,
                            "fontColor": tok["font"],
                            "fontFamily": self.profile["font_family"],
                        },
                        s_lbl,
                    )
                )
                stage_ys.append((cur_y, cur_y + sh - 4))
                cur_y += sh

        col_xs: List[float] = []
        slot_w = max(80.0, w - st_lbl_w) / max(1, len(columns))
        bw = min(slot_w - 16, 156.0)
        c_st = self._corner_style("auto")
        for i, col in enumerate(columns):
            c_lbl = col if isinstance(col, str) else str(col.get("label", ""))
            tok = self.role_style(col.get("role", "primary") if isinstance(col, dict) else "primary")
            cx = x + st_lbl_w + slot_w * (i + 0.5)
            col_xs.append(cx)
            owned.append(
                self._v(
                    self._sub_id(id, f"col{i}"),
                    cx - bw / 2.0,
                    y,
                    bw,
                    hdr_h,
                    {
                        **c_st,
                        "whiteSpace": "wrap",
                        "html": 1,
                        "fillColor": tok["fill"],
                        "strokeColor": tok["stroke"],
                        "strokeWidth": self.profile["default_stroke_width"],
                        "fontSize": self._fsize("L2_node", 14.0),
                        "fontStyle": 1,
                        "fontColor": tok["font"],
                        "fontFamily": self.profile["font_family"],
                    },
                    c_lbl,
                )
            )
            owned.append(
                self._e(
                    self._sub_id(id, f"line{i}"),
                    {
                        "edgeStyle": "none",
                        "endArrow": "none",
                        "startArrow": "none",
                        "dashed": 1,
                        "dashPattern": "5 4",
                        "strokeColor": "#7E7E7E",
                        "strokeWidth": 1.2,
                    },
                    source_pt=(cx, y + hdr_h),
                    target_pt=(cx, y + h),
                )
            )
        return self._reg(NodeRef(id, x, y, w, h, meta={"col_x": col_xs, "stage_y": stage_ys}, _owned_cells=owned))

    def media_frame_slot(
        self,
        id: str,
        x: float,
        y: float,
        max_w: float,
        max_h: float,
        image_path: Optional[Union[str, Path]] = None,
        caption: Optional[str] = None,
        placeholder_title: Optional[str] = None,
        border_color: Optional[str] = None,
        border_width: float = 1.2,
    ) -> NodeRef:
        """Aspect-ratio-locked real image embed (PNG/JPEG/SVG) or clean placeholder slot."""
        self._claim_id(id)
        cap_h = 22.0 if caption else 0.0
        avail_h = max(24.0, max_h - cap_h)
        bcol = border_color or self.profile["roles"]["card"]["stroke"]
        img_file = Path(image_path) if image_path else None
        owned: List[Dict[str, Any]] = []
        is_sharp = self.profile.get("corner_mode") == "sharp"

        if img_file is not None and img_file.is_file():
            mime, iw, ih, raw = _probe_image(img_file)
            sc = min(max_w / max(1.0, iw), avail_h / max(1.0, ih))
            fw, fh = iw * sc, ih * sc
            fx, fy = x + (max_w - fw) / 2.0, y + (avail_h - fh) / 2.0
            uri = (
                _encode_svg_uri(raw.decode("utf-8", errors="ignore"))
                if mime == "svg+xml"
                else f"data:image/{mime},{base64.b64encode(raw).decode('ascii')}"
            )
            owned.append(
                self._v(
                    id,
                    fx,
                    fy,
                    fw,
                    fh,
                    {
                        "rounded": 0 if is_sharp else 1,
                        "absoluteArcSize": None if is_sharp else 1,
                        "arcSize": None if is_sharp else 6,
                        "fillColor": "#FFFFFF",
                        "strokeColor": bcol,
                        "strokeWidth": border_width,
                    },
                )
            )
            owned.append(
                self._img(
                    self._sub_id(id, "img"),
                    fx + 1,
                    fy + 1,
                    max(4.0, fw - 2),
                    max(4.0, fh - 2),
                    uri,
                )
            )
            rx, ry, rw, rh = fx, fy, fw, fh + cap_h
        else:
            owned.append(
                self._v(
                    id,
                    x,
                    y,
                    max_w,
                    avail_h,
                    {
                        "rounded": 0 if is_sharp else 1,
                        "absoluteArcSize": None if is_sharp else 1,
                        "arcSize": None if is_sharp else 8,
                        "whiteSpace": "wrap",
                        "html": 1,
                        "fillColor": "#F8F8F8",
                        "strokeColor": bcol,
                        "strokeWidth": border_width,
                        "dashed": 1,
                        "dashPattern": "5 4",
                        "align": "center",
                        "verticalAlign": "middle",
                        "spacingTop": 26,
                        "fontSize": self._fsize("L3_edge", 12.5),
                        "fontStyle": 2,
                        "fontColor": self.profile["text_secondary"],
                        "fontFamily": self.profile["font_family"],
                    },
                    html.escape(placeholder_title or "Media / 3D Render Slot"),
                )
            )
            uri = self._icon_uri("mod-image", None)
            if uri:
                owned.append(
                    self._img(
                        self._sub_id(id, "ph_ic"),
                        x + (max_w - 24) / 2.0,
                        y + (avail_h - 38) / 2.0,
                        24,
                        24,
                        uri,
                    )
                )
            rx, ry, rw, rh = x, y, max_w, avail_h + cap_h

        if caption:
            owned.append(
                self._txt(
                    self._sub_id(id, "cap"),
                    rx,
                    ry + (rh - cap_h) + 2,
                    rw,
                    cap_h,
                    caption,
                    size=self._fsize("L3_edge", 12.5),
                    valign="top",
                    color=self.profile["text_primary"],
                )
            )
        return self._reg(NodeRef(id, rx, ry, rw, rh, _owned_cells=owned))

    def bus_backbone_router(
        self,
        id: str,
        orientation: str,
        pos: float,
        span_start: float,
        span_end: float,
        targets: Sequence[Union[NodeRef, Dict[str, Any]]],
        color: Optional[str] = None,
        stroke_width: float = 2.0,
        label: Optional[str] = None,
        label_bg: Optional[str] = None,
    ) -> NodeRef:
        """Shared spine bus with orthogonal junction stubs and transparent edge labels."""
        self._claim_id(id)
        bus_col = color or self.profile["edge_color"]
        horiz = orientation.lower().startswith("h")
        p0, p1 = ((span_start, pos), (span_end, pos)) if horiz else ((pos, span_start), (pos, span_end))
        lo, hi = min(span_start, span_end), max(span_start, span_end)
        owned = [
            self._e(
                id,
                {
                    "edgeStyle": "none",
                    "endArrow": "none",
                    "startArrow": "none",
                    "strokeColor": bus_col,
                    "strokeWidth": stroke_width,
                },
                source_pt=p0,
                target_pt=p1,
            )
        ]

        if label:
            if horiz:
                owned.append(
                    self._txt(
                        self._sub_id(id, "lbl"),
                        lo,
                        pos - 22,
                        hi - lo,
                        18,
                        label,
                        size=self._fsize("L3_edge", 12.5),
                        bold=True,
                        align="left",
                        valign="bottom",
                        color=bus_col,
                    )
                )
            else:
                owned.append(
                    self._txt(
                        self._sub_id(id, "lbl"),
                        pos - 96,
                        lo,
                        88,
                        20,
                        label,
                        size=self._fsize("L3_edge", 12.5),
                        bold=True,
                        align="right",
                        valign="middle",
                        color=bus_col,
                    )
                )

        lbg = label_bg if label_bg is not None else self.profile.get("edge_label_bg", "none")
        for idx, item in enumerate(targets):
            if isinstance(item, dict):
                t_ref = item["ref"]
                direction = item.get("direction", "to")
                t_lbl = item.get("label", "")
                t_style = item.get("style", "solid")
                t_off = item.get("label_offset")
            else:
                t_ref, direction, t_lbl, t_style, t_off = item, "to", "", "solid", None

            if horiz:
                tap = (max(lo, min(hi, t_ref.cx)), pos)
                port_xy = (0.5, 0.0) if t_ref.cy >= pos else (0.5, 1.0)
                eff_off = t_off if t_off is not None else (12.0, 0.0)
            else:
                tap = (pos, max(lo, min(hi, t_ref.cy)))
                port_xy = (0.0, 0.5) if t_ref.cx >= pos else (1.0, 0.5)
                eff_off = t_off if t_off is not None else (0.0, -10.0)

            owned.append(
                self._v(
                    self._sub_id(id, f"dot{idx}"),
                    tap[0] - 2.5,
                    tap[1] - 2.5,
                    5,
                    5,
                    {"ellipse": "", "fillColor": bus_col, "strokeColor": bus_col, "strokeWidth": 0.5},
                )
            )
            st: Dict[str, Any] = {
                "edgeStyle": "orthogonalEdgeStyle",
                "rounded": 1,
                "strokeColor": bus_col,
                "strokeWidth": max(1.3, stroke_width - 0.4),
                "dashed": 1 if t_style == "dashed" else 0,
                "dashPattern": "5 4" if t_style == "dashed" else None,
                "html": 1,
                "fontSize": self._fsize("L3_edge", 12.0),
                "fontColor": self.profile["text_primary"],
                "fontFamily": self.profile["font_family"],
                "labelBackgroundColor": lbg,
            }
            if direction == "from":
                st.update(
                    {
                        "startArrow": "none",
                        "endArrow": "none",
                        "exitX": _fmt(port_xy[0]),
                        "exitY": _fmt(port_xy[1]),
                        "exitDx": 0,
                        "exitDy": 0,
                    }
                )
                owned.append(
                    self._e(
                        self._sub_id(id, f"stub{idx}"),
                        st,
                        t_lbl,
                        source=t_ref.id,
                        target_pt=tap,
                        explicit_exit=True,
                        explicit_entry=True,
                        label_offset=eff_off if t_lbl else None,
                    )
                )
            else:
                st.update(
                    {
                        "startArrow": "blockThin" if direction == "both" else "none",
                        "startFill": 1 if direction == "both" else 0,
                        "startSize": 5,
                        "endArrow": "blockThin",
                        "endFill": 1,
                        "endSize": 5,
                        "entryX": _fmt(port_xy[0]),
                        "entryY": _fmt(port_xy[1]),
                        "entryDx": 0,
                        "entryDy": 0,
                    }
                )
                owned.append(
                    self._e(
                        self._sub_id(id, f"stub{idx}"),
                        st,
                        t_lbl,
                        source_pt=tap,
                        target=t_ref.id,
                        explicit_exit=True,
                        explicit_entry=True,
                        label_offset=eff_off if t_lbl else None,
                    )
                )

        bx, by = min(p0[0], p1[0]), min(p0[1], p1[1])
        return self._reg(
            NodeRef(
                id,
                bx,
                by,
                max(4.0, abs(p1[0] - p0[0])),
                max(4.0, abs(p1[1] - p0[1])),
                _owned_cells=owned,
            )
        )

    # -----------------------------------------------------------------------
    # High-Density Scientific Primitives (V2.1 — Pure Vector, Zero clipPath)
    # -----------------------------------------------------------------------

    def divider_line(
        self,
        id: str,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        color: str = "#475569",
        stroke_width: float = 1.3,
        dashed: bool = True,
        dash_pattern: str = "6 5",
    ) -> NodeRef:
        """Open-canvas column or stage divider line (eliminates heavy outer box cages)."""
        self._claim_id(id)
        cell = self._e(
            id,
            {
                "edgeStyle": "none",
                "endArrow": "none",
                "startArrow": "none",
                "strokeColor": color,
                "strokeWidth": stroke_width,
                "dashed": 1 if dashed else 0,
                "dashPattern": dash_pattern if dashed else None,
            },
            source_pt=(x1, y1),
            target_pt=(x2, y2),
            layer=1,
        )
        bx, by = min(x1, x2), min(y1, y2)
        return self._reg(
            NodeRef(
                id,
                bx,
                by,
                max(1.0, abs(x2 - x1)),
                max(1.0, abs(y2 - y1)),
                _owned_cells=[cell],
            )
        )

    def tensor_cuboid(
        self,
        id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        depth: float = 14,
        count: int = 1,
        gap: float = 6,
        role: str = "primary",
        fill: Optional[str] = None,
        stroke: Optional[str] = None,
        label: str = "",
        vertical_label: bool = False,
        shape: str = "cuboid",
        dim_labels: Optional[Sequence[str]] = None,
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """3D isometric tensor cuboid/multi-slice stack, horizontal Morandi cylinder, or tapered prism."""
        self._claim_id(id)
        tok = self.role_style(role)
        fill_c = fill if fill is not None else tok["fill"]
        stroke_c = stroke if stroke is not None else tok["stroke"]
        font_c = tok["font"]
        fsize = font_size if font_size is not None else self._fsize("L3_edge", 12.5)
        top_c = _adjust_hex_luminance(fill_c, 0.08)
        side_c = _adjust_hex_luminance(fill_c, -0.10)
        hi_c = _adjust_hex_luminance(fill_c, 0.11)
        sh_kind = (shape or "cuboid").lower()
        sw_3d = max(0.9, min(1.25, self.profile.get("default_stroke_width", 1.2) * 0.85))
        pad = 1.0
        vw, vh = max(12.0, float(w)), max(12.0, float(h))
        elems: List[str] = []

        def _cuboid_faces(fx: float, fy: float, fw: float, fh: float, dx: float, dy: float, base_f: str) -> str:
            t_col = _adjust_hex_luminance(base_f, 0.08)
            s_col = _adjust_hex_luminance(base_f, -0.10)
            top_pts = f"{fx:.2f},{fy:.2f} {fx + dx:.2f},{fy - dy:.2f} {fx + fw + dx:.2f},{fy - dy:.2f} {fx + fw:.2f},{fy:.2f}"
            side_pts = f"{fx + fw:.2f},{fy:.2f} {fx + fw + dx:.2f},{fy - dy:.2f} {fx + fw + dx:.2f},{fy + fh - dy:.2f} {fx + fw:.2f},{fy + fh:.2f}"
            front_pts = f"{fx:.2f},{fy:.2f} {fx + fw:.2f},{fy:.2f} {fx + fw:.2f},{fy + fh:.2f} {fx:.2f},{fy + fh:.2f}"
            return (
                f'<polygon points="{top_pts}" fill="{t_col}" stroke="{stroke_c}" stroke-width="{sw_3d:.2f}" stroke-linejoin="round"/>'
                f'<polygon points="{side_pts}" fill="{s_col}" stroke="{stroke_c}" stroke-width="{sw_3d:.2f}" stroke-linejoin="round"/>'
                f'<polygon points="{front_pts}" fill="{base_f}" stroke="{stroke_c}" stroke-width="{sw_3d:.2f}" stroke-linejoin="round"/>'
            )

        lbl_box = (x, y, vw, vh)
        if sh_kind == "cylinder":
            rx = min(max(5.0, abs(depth) * 0.58), vw * 0.18)
            ry = max(4.0, (vh - 2.0 * pad) / 2.0)
            cy_c = vh / 2.0
            x_l = pad + rx
            x_r = vw - pad - rx
            body_d = (
                f"M {x_l:.2f},{cy_c - ry:.2f} L {x_r:.2f},{cy_c - ry:.2f} "
                f"A {rx:.2f},{ry:.2f} 0 0 1 {x_r:.2f},{cy_c + ry:.2f} "
                f"L {x_l:.2f},{cy_c + ry:.2f} A {rx:.2f},{ry:.2f} 0 0 1 {x_l:.2f},{cy_c - ry:.2f} Z"
            )
            hi_y1 = cy_c - ry * 0.72
            hi_y2 = cy_c - ry * 0.25
            lo_y1 = cy_c + ry * 0.42
            lo_y2 = cy_c + ry * 0.85
            elems.append(f'<path d="{body_d}" fill="{fill_c}" stroke="{stroke_c}" stroke-width="{sw_3d:.2f}" stroke-linejoin="round"/>')
            elems.append(
                f'<rect x="{x_l - rx * 0.45:.2f}" y="{hi_y1:.2f}" width="{max(2.0, x_r - x_l + rx * 0.2):.2f}" '
                f'height="{max(1.0, hi_y2 - hi_y1):.2f}" rx="2" fill="{hi_c}" opacity="0.58"/>'
            )
            elems.append(
                f'<rect x="{x_l - rx * 0.45:.2f}" y="{lo_y1:.2f}" width="{max(2.0, x_r - x_l + rx * 0.2):.2f}" '
                f'height="{max(1.0, lo_y2 - lo_y1):.2f}" rx="2" fill="{side_c}" opacity="0.35"/>'
            )
            elems.append(f'<path d="{body_d}" fill="none" stroke="{stroke_c}" stroke-width="{sw_3d:.2f}" stroke-linejoin="round"/>')
            elems.append(
                f'<ellipse cx="{x_r:.2f}" cy="{cy_c:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" '
                f'fill="{side_c}" stroke="{stroke_c}" stroke-width="{sw_3d:.2f}"/>'
            )
            lbl_box = (x + rx * 0.35, y, max(12.0, vw - rx * 2.1), vh)
        elif sh_kind == "prism":
            n_sl = max(3, int(count) if count > 1 else 4)
            taper_up = depth < 0
            eff_dx = min(max(4.0, abs(depth) * 0.45), vw * 0.12)
            eff_dy = min(max(3.5, abs(depth) * 0.36), vh * 0.14)
            outer_bg = _blend_hex(fill_c, "#FFFFFF", 0.72)
            h_start = (vh - 2 * pad) * (0.48 if taper_up else 0.92)
            h_end = (vh - 2 * pad) * (0.92 if taper_up else 0.48)
            cy_m = vh / 2.0
            outer_pts = (
                f"{pad:.2f},{cy_m - h_start / 2:.2f} {vw - pad:.2f},{cy_m - h_end / 2:.2f} "
                f"{vw - pad:.2f},{cy_m + h_end / 2:.2f} {pad:.2f},{cy_m + h_start / 2:.2f}"
            )
            elems.append(
                f'<polygon points="{outer_pts}" fill="{outer_bg}" fill-opacity="0.55" '
                f'stroke="{stroke_c}" stroke-width="0.95" stroke-dasharray="4 3" stroke-linejoin="round"/>'
            )
            inner_l = pad + 6.0
            inner_w = max(16.0, vw - 2 * pad - 12.0 - eff_dx)
            sl_gap = min(gap, max(3.0, inner_w * 0.08))
            sl_w = max(5.0, (inner_w - (n_sl - 1) * sl_gap) / n_sl)
            for idx in range(n_sl):
                frac = idx / max(1, n_sl - 1)
                sh_i = max(12.0, h_start + (h_end - h_start) * frac - eff_dy)
                fx_i = inner_l + idx * (sl_w + sl_gap)
                fy_i = cy_m - sh_i / 2.0 + eff_dy * 0.5
                shade = _adjust_hex_luminance(fill_c, (frac - 0.5) * 0.08)
                elems.append(_cuboid_faces(fx_i, fy_i, sl_w, sh_i, eff_dx, eff_dy, shade))
            lbl_box = (x, y, vw, vh)
        else:  # "cuboid"
            n_sl = max(1, int(count))
            eff_dx = min(max(4.0, abs(depth) * 0.72), vw * (0.34 if n_sl == 1 else 0.20))
            eff_dy = min(max(4.0, abs(depth) * 0.56), vh * 0.28)
            fh = max(10.0, vh - eff_dy - 2.0 * pad)
            fy = pad + eff_dy
            if n_sl == 1:
                fw = max(10.0, vw - eff_dx - 2.0 * pad)
                elems.append(_cuboid_faces(pad, fy, fw, fh, eff_dx, eff_dy, fill_c))
                lbl_box = (x + pad, y + fy, fw, fh)
            else:
                avail_w = max(12.0, vw - eff_dx - 2.0 * pad)
                eff_gap = min(float(gap), max(2.0, avail_w / (n_sl * 2.5)))
                sl_w = max(5.0, (avail_w - (n_sl - 1) * eff_gap) / n_sl)
                for idx in range(n_sl):
                    fx_i = pad + idx * (sl_w + eff_gap)
                    shade = _adjust_hex_luminance(fill_c, (idx / max(1, n_sl - 1) - 0.5) * 0.06)
                    elems.append(_cuboid_faces(fx_i, fy, sl_w, fh, eff_dx, eff_dy, shade))
                lbl_box = (x + pad, y + fy, avail_w, fh)

        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(vw)} {_fmt(vh)}">' + "".join(elems) + "</svg>"
        uri = "data:image/svg+xml," + urllib.parse.quote(svg, safe="")
        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, vw, vh, "rounded=0;fillColor=none;strokeColor=none;"),
            self._img(self._sub_id(id, "vol"), x, y, vw, vh, uri, aspect_fixed=False),
        ]
        if label:
            lx, ly, lw, lh = lbl_box
            owned.append(
                self._txt(
                    self._sub_id(id, "lbl"),
                    lx,
                    ly,
                    lw,
                    lh,
                    label,
                    size=fsize,
                    bold=bool(self.profile.get("default_bold", True)),
                    color=font_c,
                    extra={"horizontal": 0} if vertical_label else None,
                )
            )
        if dim_labels:
            dims = list(dim_labels)
            dim_sz = max(10.5, fsize - 1.0)
            if len(dims) >= 1 and dims[0]:
                owned.append(
                    self._txt(
                        self._sub_id(id, "dim_h"),
                        x - 32.0,
                        y + vh * 0.15,
                        28.0,
                        vh * 0.75,
                        str(dims[0]),
                        size=dim_sz,
                        align="right",
                        color=self.profile["text_primary"],
                    )
                )
            if len(dims) >= 2 and dims[1]:
                owned.append(
                    self._txt(
                        self._sub_id(id, "dim_w"),
                        x,
                        y + vh + 1.0,
                        vw,
                        18.0,
                        str(dims[1]),
                        size=dim_sz,
                        valign="top",
                        color=self.profile["text_primary"],
                    )
                )
            if len(dims) >= 3 and dims[2]:
                owned.append(
                    self._txt(
                        self._sub_id(id, "dim_c"),
                        x + vw - 14.0,
                        y - 16.0,
                        36.0,
                        16.0,
                        str(dims[2]),
                        size=dim_sz,
                        align="left",
                        valign="bottom",
                        color=self.profile["text_primary"],
                    )
                )
        return self._reg(NodeRef(id, x, y, vw, vh, _owned_cells=owned))

    def bowtie_adapter(
        self,
        id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        orientation: str = "horizontal",
        left_label: str = "",
        right_label: str = "",
        bottleneck_label: str = "",
        role: str = "primary",
        fill: Optional[str] = None,
        stroke: Optional[str] = None,
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """Symmetric LoRA / bottleneck adapter hourglass (large labeled or compact status glyph)."""
        self._claim_id(id)
        tok = self.role_style(role)
        fill_c = fill if fill is not None else tok["fill"]
        fill_c2 = _adjust_hex_luminance(fill_c, 0.05) if (left_label or right_label) else fill_c
        stroke_c = stroke if stroke is not None else tok["stroke"]
        font_c = tok["font"]
        fsize = font_size if font_size is not None else self._fsize("L3_edge", 12.0)
        sw_b = max(1.0, min(1.5, self.profile.get("default_stroke_width", 1.25)))
        vw, vh = max(16.0, float(w)), max(16.0, float(h))
        pad = 1.2
        is_vert = (orientation or "horizontal").lower().startswith("v")
        has_mid = bool(bottleneck_label) and ((vh if is_vert else vw) >= 68.0)
        mid_span = 14.0 if has_mid else 0.0

        elems: List[str] = []
        if not is_vert:
            cx_m = vw / 2.0
            half_mid = mid_span / 2.0
            waist_h = max(6.0, (vh - 2 * pad) * 0.34)
            wy1, wy2 = (vh - waist_h) / 2.0, (vh + waist_h) / 2.0
            p_left = f"{pad:.2f},{pad:.2f} {cx_m - half_mid:.2f},{wy1:.2f} {cx_m - half_mid:.2f},{wy2:.2f} {pad:.2f},{vh - pad:.2f}"
            p_right = f"{vw - pad:.2f},{pad:.2f} {cx_m + half_mid:.2f},{wy1:.2f} {cx_m + half_mid:.2f},{wy2:.2f} {vw - pad:.2f},{vh - pad:.2f}"
            elems.append(f'<polygon points="{p_left}" fill="{fill_c}" stroke="{stroke_c}" stroke-width="{sw_b:.2f}" stroke-linejoin="round"/>')
            elems.append(f'<polygon points="{p_right}" fill="{fill_c2}" stroke="{stroke_c}" stroke-width="{sw_b:.2f}" stroke-linejoin="round"/>')
            if has_mid:
                mid_bg = _blend_hex(fill_c, "#FFFFFF", 0.55)
                elems.append(
                    f'<rect x="{cx_m - half_mid:.2f}" y="{wy1:.2f}" width="{mid_span:.2f}" height="{waist_h:.2f}" '
                    f'fill="{mid_bg}" stroke="{stroke_c}" stroke-width="{sw_b:.2f}"/>'
                )
        else:
            cy_m = vh / 2.0
            half_mid = mid_span / 2.0
            waist_w = max(6.0, (vw - 2 * pad) * 0.34)
            if has_mid and _visible_text_len(bottleneck_label) >= 2:
                waist_w = max(waist_w, min((vw - 2 * pad) * 0.62, _visible_text_len(bottleneck_label) * 7.2 + 10.0))
            wx1, wx2 = (vw - waist_w) / 2.0, (vw + waist_w) / 2.0
            p_top = f"{pad:.2f},{pad:.2f} {vw - pad:.2f},{pad:.2f} {wx2:.2f},{cy_m - half_mid:.2f} {wx1:.2f},{cy_m - half_mid:.2f}"
            p_bot = f"{wx1:.2f},{cy_m + half_mid:.2f} {wx2:.2f},{cy_m + half_mid:.2f} {vw - pad:.2f},{vh - pad:.2f} {pad:.2f},{vh - pad:.2f}"
            elems.append(f'<polygon points="{p_top}" fill="{fill_c}" stroke="{stroke_c}" stroke-width="{sw_b:.2f}" stroke-linejoin="round"/>')
            elems.append(f'<polygon points="{p_bot}" fill="{fill_c2}" stroke="{stroke_c}" stroke-width="{sw_b:.2f}" stroke-linejoin="round"/>')
            if has_mid:
                mid_bg = _blend_hex(fill_c, "#FFFFFF", 0.55)
                elems.append(
                    f'<rect x="{wx1:.2f}" y="{cy_m - half_mid:.2f}" width="{waist_w:.2f}" height="{mid_span:.2f}" '
                    f'fill="{mid_bg}" stroke="{stroke_c}" stroke-width="{sw_b:.2f}"/>'
                )

        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(vw)} {_fmt(vh)}">' + "".join(elems) + "</svg>"
        uri = "data:image/svg+xml," + urllib.parse.quote(svg, safe="")
        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, vw, vh, "rounded=0;fillColor=none;strokeColor=none;"),
            self._img(self._sub_id(id, "bt"), x, y, vw, vh, uri, aspect_fixed=False),
        ]
        if not is_vert:
            half_w = (vw - mid_span) / 2.0
            if left_label:
                owned.append(self._txt(self._sub_id(id, "llbl"), x + 2, y, max(16.0, half_w - 4), vh, left_label, size=fsize, color=font_c))
            if right_label:
                owned.append(self._txt(self._sub_id(id, "rlbl"), x + vw - half_w + 2, y, max(16.0, half_w - 4), vh, right_label, size=fsize, color=font_c))
            if bottleneck_label:
                if has_mid and _visible_text_len(bottleneck_label) <= 3:
                    owned.append(self._txt(self._sub_id(id, "mlbl"), x + (vw - 24) / 2.0, y, 24.0, vh, bottleneck_label, size=max(10.0, fsize - 1.5), color=font_c))
                else:
                    owned.append(self._txt(self._sub_id(id, "mlbl"), x + (vw - 56) / 2.0, y + vh + 1, 56.0, 18.0, bottleneck_label, size=max(10.5, fsize - 1.0), valign="top", color=self.profile["text_primary"]))
        else:
            half_h = (vh - mid_span) / 2.0
            if left_label:
                owned.append(self._txt(self._sub_id(id, "llbl"), x, y + 2, vw, max(14.0, half_h - 4), left_label, size=fsize, color=font_c))
            if right_label:
                owned.append(self._txt(self._sub_id(id, "rlbl"), x, y + vh - half_h + 2, vw, max(14.0, half_h - 4), right_label, size=fsize, color=font_c))
            if bottleneck_label:
                if has_mid and _visible_text_len(bottleneck_label) <= 4:
                    owned.append(self._txt(self._sub_id(id, "mlbl"), x, y + (vh - 18) / 2.0, vw, 18.0, bottleneck_label, size=max(10.0, fsize - 1.5), color=font_c))
                else:
                    owned.append(self._txt(self._sub_id(id, "mlbl"), x + vw + 3, y + (vh - 18) / 2.0, 48.0, 18.0, bottleneck_label, size=max(10.5, fsize - 1.0), align="left", color=self.profile["text_primary"]))
        return self._reg(NodeRef(id, x, y, vw, vh, _owned_cells=owned))

    def chevron_step(
        self,
        id: str,
        label: str,
        x: float,
        y: float,
        w: float,
        h: float,
        tip: float = 14,
        role: str = "primary",
        fill: Optional[str] = None,
        stroke: Optional[str] = None,
        font_size: Optional[float] = None,
        bold: bool = False,
        align: str = "left",
    ) -> NodeRef:
        """Chevron continual-task arrow block with crisp pointed right tip."""
        self._claim_id(id)
        tok = self.role_style(role)
        fill_c = fill if fill is not None else tok["fill"]
        stroke_c = stroke if stroke is not None else tok["stroke"]
        font_c = tok["font"]
        fsize = font_size if font_size is not None else self._fsize("L2_node", 13.5)
        sw_c = max(1.0, self.profile.get("default_stroke_width", 1.25))
        vw, vh = max(28.0, float(w)), max(20.0, float(h))
        eff_tip = min(max(6.0, float(tip)), vw * 0.35)
        pad = sw_c * 0.6 + 0.5
        pts = (
            f"{pad:.2f},{pad:.2f} {vw - eff_tip:.2f},{pad:.2f} {vw - pad:.2f},{vh / 2.0:.2f} "
            f"{vw - eff_tip:.2f},{vh - pad:.2f} {pad:.2f},{vh - pad:.2f}"
        )
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(vw)} {_fmt(vh)}">'
            f'<polygon points="{pts}" fill="{fill_c}" stroke="{stroke_c}" stroke-width="{sw_c:.2f}" stroke-linejoin="round"/>'
            "</svg>"
        )
        uri = "data:image/svg+xml," + urllib.parse.quote(svg, safe="")
        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, vw, vh, "rounded=0;fillColor=none;strokeColor=none;"),
            self._img(self._sub_id(id, "chv"), x, y, vw, vh, uri, aspect_fixed=False),
        ]
        if label:
            owned.append(
                self._txt(
                    self._sub_id(id, "lbl"),
                    x,
                    y,
                    vw,
                    vh,
                    label,
                    size=fsize,
                    bold=bold,
                    align=align,
                    color=font_c,
                    extra={"spacingLeft": 10, "spacingRight": int(eff_tip + 6)},
                )
            )
        return self._reg(NodeRef(id, x, y, vw, vh, _owned_cells=owned))

    def node_chain(
        self,
        id: str,
        x: float,
        y: float,
        nodes: Sequence[Union[str, Dict[str, Any]]],
        style: str = "circles",
        capsule_bg: Optional[str] = None,
        node_size: float = 18,
        gap: float = 14,
        show_arrows: bool = True,
        row_label: Optional[str] = None,
        end_icon: Optional[str] = None,
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """Trajectory rollout strip, masked error chain (with salient star), or teacher-student chain."""
        self._claim_id(id)
        fsize = font_size if font_size is not None else self._fsize("L3_edge", 12.0)
        parsed: List[Dict[str, Any]] = []
        for nd in nodes:
            if isinstance(nd, dict):
                parsed.append(dict(nd))
            else:
                parsed.append({"color": str(nd)})

        has_star = any(bool(p.get("star")) for p in parsed)
        has_top_box = any(p.get("top_box") for p in parsed)
        top_pad = 22.0 if has_top_box else (18.0 if has_star else 0.0)
        nsz = float(node_size)
        max_nsz = max((nsz * float(p.get("scale", 1.0)) for p in parsed), default=nsz)
        cap_pad_x = 8.0 if capsule_bg else 0.0
        cap_pad_y = 4.0 if capsule_bg else 0.0
        row_lbl_w = (max(26.0, _visible_text_len(row_label) * fsize * 0.62 + 8.0) if row_label else 0.0)
        end_sz = max(14.0, min(20.0, max_nsz + 2.0)) if end_icon else 0.0
        end_gap = 8.0 if end_icon else 0.0

        n = len(parsed)
        chain_inner_w = sum(nsz * float(p.get("scale", 1.0)) for p in parsed) + max(0, n - 1) * float(gap)
        track_w = chain_inner_w + 2.0 * cap_pad_x
        track_h = max_nsz + 2.0 * cap_pad_y
        total_w = row_lbl_w + track_w + end_gap + end_sz
        total_h = top_pad + track_h

        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, total_w, total_h, "rounded=0;fillColor=none;strokeColor=none;")
        ]
        track_x = x + row_lbl_w
        track_y = y + top_pad
        mid_y = track_y + track_h / 2.0

        if row_label:
            owned.append(
                self._txt(
                    self._sub_id(id, "rlbl"),
                    x,
                    track_y,
                    row_lbl_w - 4.0,
                    track_h,
                    row_label,
                    size=fsize,
                    align="right",
                    color=self.profile["text_primary"],
                )
            )

        if capsule_bg:
            owned.append(
                self._v(
                    self._sub_id(id, "cap"),
                    track_x,
                    track_y,
                    track_w,
                    track_h,
                    {
                        "rounded": 1,
                        "arcSize": 50,
                        "fillColor": capsule_bg,
                        "strokeColor": "none",
                    },
                )
            )

        cur_x = track_x + cap_pad_x
        node_boxes: List[Tuple[float, float, float, float]] = []
        default_shape = "square" if (style or "").lower().startswith("sq") else "circle"

        for idx, nd in enumerate(parsed):
            d_i = nsz * float(nd.get("scale", 1.0))
            nx = cur_x
            ny = mid_y - d_i / 2.0
            node_boxes.append((nx, ny, d_i, d_i))

            col_spec = nd.get("fill") or nd.get("color") or "primary"
            tok = self.role_style(str(col_spec))
            fill_c = str(col_spec) if str(col_spec).startswith("#") else tok["fill"]
            stroke_c = nd.get("stroke")
            if stroke_c is None:
                stroke_c = "#94A3B8" if nd.get("ghost") else (_adjust_hex_luminance(fill_c, -0.22) if capsule_bg else tok["stroke"])
            sw_n = 1.0 if d_i <= 12 else 1.25
            n_shape = (nd.get("shape") or default_shape).lower()
            lbl = str(nd.get("label", ""))

            if nd.get("hatched"):
                h_bg = _blend_hex(fill_c, "#FFFFFF", 0.80)
                h_stripe = "#CBD5E1" if lbl else "#94A3B8"
                if n_shape == "square":
                    h_uri = _build_hatched_svg_uri(d_i, d_i, h_bg, h_stripe, stripe_width=1.35, stripe_gap=4.2)
                    owned.append(self._img(self._sub_id(id, f"nh{idx}"), nx, ny, d_i, d_i, h_uri, aspect_fixed=False))
                    owned.append(self._v(self._sub_id(id, f"n{idx}"), nx, ny, d_i, d_i, {"rounded": 1, "absoluteArcSize": 1, "arcSize": 3, "fillColor": "none", "strokeColor": stroke_c, "strokeWidth": sw_n}))
                else:
                    h_uri = _build_hatched_circle_svg_uri(d_i, h_bg, h_stripe, stroke=stroke_c, stroke_width=sw_n, stripe_gap=4.4)
                    owned.append(self._img(self._sub_id(id, f"n{idx}"), nx, ny, d_i, d_i, h_uri, aspect_fixed=True))
                if lbl:
                    owned.append(self._txt(self._sub_id(id, f"nl{idx}"), nx - 2, ny - 1, d_i + 4, d_i + 2, lbl, size=max(9.5, fsize - 1.5), color=self.profile["text_primary"]))
            else:
                st_n: Dict[str, Any] = {
                    "whiteSpace": "wrap",
                    "html": 1,
                    "fillColor": fill_c,
                    "strokeColor": stroke_c,
                    "strokeWidth": sw_n,
                    "dashed": 1 if nd.get("ghost") else 0,
                    "dashPattern": "3 2" if nd.get("ghost") else None,
                    "opacity": 48 if nd.get("ghost") else None,
                    "fontSize": max(9.5, fsize - 1.5),
                    "fontColor": nd.get("font_color") or tok["font"],
                    "fontFamily": self.profile["font_family"],
                }
                if n_shape == "square":
                    st_n.update({"rounded": 1, "absoluteArcSize": 1, "arcSize": 3})
                else:
                    st_n["ellipse"] = ""
                owned.append(self._v(self._sub_id(id, f"n{idx}"), nx, ny, d_i, d_i, st_n, lbl))

            if nd.get("star"):
                star_sz = 14.0
                s_uri = self._icon_uri("salient-star", None)
                if s_uri:
                    owned.append(self._img(self._sub_id(id, f"st{idx}"), nx + (d_i - star_sz) / 2.0, ny - star_sz - 2.0, star_sz, star_sz, s_uri))

            if nd.get("top_box"):
                tb = nd["top_box"]
                tb_fill = tb if isinstance(tb, str) else (tb.get("color", fill_c) if isinstance(tb, dict) else fill_c)
                tb_lbl = tb.get("label", "") if isinstance(tb, dict) else ""
                tb_sz = max(9.0, min(13.0, d_i * 0.65))
                tb_x = nx + (d_i - tb_sz) / 2.0
                tb_y = ny - tb_sz - 7.0
                owned.append(
                    self._e(
                        self._sub_id(id, f"tbs{idx}"),
                        {"edgeStyle": "none", "endArrow": "none", "startArrow": "none", "strokeColor": stroke_c, "strokeWidth": 1.1},
                        source_pt=(nx + d_i / 2.0, tb_y + tb_sz),
                        target_pt=(nx + d_i / 2.0, ny),
                    )
                )
                owned.append(
                    self._v(
                        self._sub_id(id, f"tb{idx}"),
                        tb_x,
                        tb_y,
                        tb_sz,
                        tb_sz,
                        {
                            "rounded": 1,
                            "absoluteArcSize": 1,
                            "arcSize": 2,
                            "fillColor": tb_fill,
                            "strokeColor": stroke_c,
                            "strokeWidth": 1.0,
                            "fontSize": 9,
                            "fontColor": "#FFFFFF",
                        },
                        tb_lbl,
                    )
                )

            cur_x += d_i + float(gap)

        if show_arrows and n > 1:
            arr_col = self.profile["edge_color"]
            for idx in range(n - 1):
                x0, _, w0, _ = node_boxes[idx]
                x1, _, _, _ = node_boxes[idx + 1]
                p_start = x0 + w0 + 1.5
                p_end = x1 - 1.5
                if p_end > p_start + 2.0:
                    owned.append(
                        self._e(
                            self._sub_id(id, f"ar{idx}"),
                            {
                                "edgeStyle": "none",
                                "endArrow": "blockThin",
                                "endFill": 1,
                                "endSize": 4,
                                "startArrow": "none",
                                "strokeColor": arr_col,
                                "strokeWidth": 1.15,
                            },
                            source_pt=(p_start, mid_y),
                            target_pt=(p_end, mid_y),
                        )
                    )

        if end_icon:
            e_uri = self._icon_uri(end_icon, None)
            if e_uri:
                owned.append(
                    self._img(
                        self._sub_id(id, "end"),
                        track_x + track_w + end_gap,
                        mid_y - end_sz / 2.0,
                        end_sz,
                        end_sz,
                        e_uri,
                    )
                )

        return self._reg(NodeRef(id, x, y, total_w, total_h, meta={"node_boxes": node_boxes}, _owned_cells=owned))

    def mini_sparkplot(
        self,
        id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        kind: str = "bar",
        values: Optional[Sequence[Any]] = None,
        colors: Optional[Sequence[str]] = None,
        spans: Optional[Sequence[Any]] = None,
        title: Optional[str] = None,
        x_label: Optional[str] = None,
        y_label: Optional[str] = None,
        stroke: str = "#1F2937",
        fill: str = "#FFFFFF",
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """Crisp inline micro-plot supporting bar, sigmoid, gaussian, decision_spans, and waveform."""
        self._claim_id(id)
        fsize = font_size if font_size is not None else self._fsize("L4_card", 11.0)
        k_mode = (kind or "bar").lower()
        vw, vh = max(36.0, float(w)), max(28.0, float(h))
        title_h = max(16.0, fsize + 5.0) if title else 0.0
        xlbl_h = max(14.0, fsize + 3.0) if x_label else 0.0
        ylbl_w = max(16.0, _visible_text_len(y_label) * fsize * 0.55 + 4.0) if y_label else 0.0

        px = x + ylbl_w
        py = y + title_h
        pw = max(24.0, vw - ylbl_w)
        ph = max(20.0, vh - title_h - xlbl_h)

        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, vw, vh, "rounded=0;fillColor=none;strokeColor=none;")
        ]
        if fill and fill != "none":
            is_sharp = self.profile.get("corner_mode") == "sharp"
            owned.append(
                self._v(
                    self._sub_id(id, "bg"),
                    px,
                    py,
                    pw,
                    ph,
                    {
                        "rounded": 0 if is_sharp else 1,
                        "absoluteArcSize": None if is_sharp else 1,
                        "arcSize": None if is_sharp else 6,
                        "fillColor": fill,
                        "strokeColor": _blend_hex(stroke, "#FFFFFF", 0.55),
                        "strokeWidth": 1.0,
                    },
                )
            )

        pad_l, pad_r, pad_t, pad_b = 7.0, 6.0, 6.0, 6.0
        ax_x0, ax_x1 = pad_l, pw - pad_r
        ax_y0, ax_y1 = pad_t, ph - pad_b
        inner_w = max(8.0, ax_x1 - ax_x0)
        inner_h = max(8.0, ax_y1 - ax_y0)
        elems: List[str] = []
        span_labels_to_draw: List[Tuple[float, float, float, float, str]] = []

        if k_mode == "bar":
            vals = [max(0.0, float(v)) for v in (values or [0.32, 0.85, 0.52, 0.94, 0.40])]
            vmax = max(vals) or 1.0
            n = len(vals)
            slot = inner_w / max(1, n)
            bw = max(3.0, slot * 0.66)
            elems.append(f'<path d="M {ax_x0:.1f},{ax_y0:.1f} V {ax_y1:.1f} H {ax_x1:.1f}" fill="none" stroke="{stroke}" stroke-width="1.2" stroke-linecap="round"/>')
            def_col = colors[0] if (colors and len(colors) == 1) else "#5B8FC9"
            for i, v in enumerate(vals):
                bh = max(2.0, (v / vmax) * (inner_h - 3.0))
                bx = ax_x0 + i * slot + (slot - bw) / 2.0
                by = ax_y1 - bh
                bc = colors[i] if (colors and i < len(colors)) else def_col
                elems.append(f'<rect x="{bx:.2f}" y="{by:.2f}" width="{bw:.2f}" height="{bh:.2f}" rx="1.2" fill="{bc}"/>')
        elif k_mode == "sigmoid":
            curve_col = (colors[0] if colors else "#3B6E9C")
            mid_y = ax_y0 + inner_h * 0.5
            elems.append(f'<path d="M {ax_x0:.1f},{ax_y0:.1f} V {ax_y1:.1f} H {ax_x1:.1f}" fill="none" stroke="{stroke}" stroke-width="1.15" stroke-linecap="round"/>')
            elems.append(f'<line x1="{ax_x0:.1f}" y1="{mid_y:.1f}" x2="{ax_x1:.1f}" y2="{mid_y:.1f}" stroke="#94A3B8" stroke-width="1.0" stroke-dasharray="3 2.5"/>')
            pts: List[str] = []
            for k in range(25):
                t = k / 24.0
                z = (t - 0.5) * 10.0
                sv = 1.0 / (1.0 + math.exp(-z))
                sx = ax_x0 + t * inner_w
                sy = ax_y1 - (0.08 + 0.84 * sv) * inner_h
                pts.append(f"{sx:.2f},{sy:.2f}")
            elems.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{curve_col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
            elems.append(f'<circle cx="{ax_x0 + inner_w * 0.5:.2f}" cy="{mid_y:.2f}" r="2.2" fill="{curve_col}"/>')
        elif k_mode == "gaussian":
            curve_col = (colors[0] if colors else "#0D9488")
            area_col = _blend_hex(curve_col, "#FFFFFF", 0.72)
            pts_c: List[str] = []
            for k in range(29):
                t = k / 28.0
                z = (t - 0.5) * 6.0
                gv = math.exp(-0.5 * z * z)
                sx = ax_x0 + t * inner_w
                sy = ax_y1 - gv * (inner_h - 3.0)
                pts_c.append(f"{sx:.2f},{sy:.2f}")
            poly_pts = f"{ax_x0:.2f},{ax_y1:.2f} " + " ".join(pts_c) + f" {ax_x1:.2f},{ax_y1:.2f}"
            elems.append(f'<polygon points="{poly_pts}" fill="{area_col}" opacity="0.85"/>')
            elems.append(f'<line x1="{ax_x0 + inner_w * 0.5:.2f}" y1="{ax_y0 + 2:.2f}" x2="{ax_x0 + inner_w * 0.5:.2f}" y2="{ax_y1:.2f}" stroke="{curve_col}" stroke-width="1.0" stroke-dasharray="2.5 2"/>')
            elems.append(f'<polyline points="{" ".join(pts_c)}" fill="none" stroke="{curve_col}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/>')
            elems.append(f'<line x1="{ax_x0:.1f}" y1="{ax_y1:.1f}" x2="{ax_x1:.1f}" y2="{ax_y1:.1f}" stroke="{stroke}" stroke-width="1.15" stroke-linecap="round"/>')
        elif k_mode == "decision_spans":
            # Gold #5 AlignOPSD signature: continuous multi-peak curve + vertical red cut lines + contiguous S_1..S_4 ribbon.
            rib_h = max(13.0, inner_h * 0.30)
            curve_h = max(12.0, inner_h - rib_h - 4.0)
            curve_y1 = ax_y0 + curve_h
            rib_y = curve_y1 + 4.0
            raw_spans = list(spans) if spans else [
                ("S1", 0.24, "#6BB5A8"),
                ("S2", 0.28, "#7FA6D6"),
                ("S3", 0.26, "#A78BC9"),
                ("S4", 0.22, "#D8B384"),
            ]
            parsed_spans: List[Tuple[str, float, str]] = []
            for idx_s, sp in enumerate(raw_spans):
                if isinstance(sp, dict):
                    parsed_spans.append((str(sp.get("label", f"S{idx_s + 1}")), float(sp.get("weight", 1.0)), str(sp.get("color", "#7FA6D6"))))
                elif isinstance(sp, (tuple, list)):
                    lbl_s = str(sp[0]) if len(sp) > 0 else f"S{idx_s + 1}"
                    wt_s = float(sp[1]) if len(sp) > 1 else 1.0
                    col_s = str(sp[2]) if len(sp) > 2 else "#7FA6D6"
                    parsed_spans.append((lbl_s, wt_s, col_s))
                else:
                    parsed_spans.append((str(sp), 1.0, "#7FA6D6"))
            tot_w = sum(max(0.05, s[1]) for s in parsed_spans) or 1.0

            if values and len(values) >= 2:
                ys = [float(v) for v in values]
                ymin, ymax = min(ys), max(ys)
                yrng = (ymax - ymin) or 1.0
                pts_d = [
                    f"{ax_x0 + (i / (len(ys) - 1)) * inner_w:.2f},{curve_y1 - ((v - ymin) / yrng) * (curve_h - 3.0) - 1.5:.2f}"
                    for i, v in enumerate(ys)
                ]
            else:
                pts_d = []
                for k in range(37):
                    t = k / 36.0
                    v = (
                        0.15
                        + 0.72 * math.exp(-((t - 0.24) / 0.08) ** 2)
                        + 0.85 * math.exp(-((t - 0.52) / 0.09) ** 2)
                        + 0.68 * math.exp(-((t - 0.78) / 0.08) ** 2)
                    )
                    v = min(1.0, v)
                    pts_d.append(f"{ax_x0 + t * inner_w:.2f},{curve_y1 - v * (curve_h - 3.0) - 1.0:.2f}")
            curve_col = (colors[0] if colors else "#475569")
            area_c = _blend_hex(curve_col, "#FFFFFF", 0.82)
            elems.append(f'<polygon points="{ax_x0:.2f},{curve_y1:.2f} {" ".join(pts_d)} {ax_x1:.2f},{curve_y1:.2f}" fill="{area_c}"/>')
            elems.append(f'<polyline points="{" ".join(pts_d)}" fill="none" stroke="{curve_col}" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round"/>')
            elems.append(f'<line x1="{ax_x0:.1f}" y1="{curve_y1:.1f}" x2="{ax_x1:.1f}" y2="{curve_y1:.1f}" stroke="{stroke}" stroke-width="1.0"/>')

            cur_sx = ax_x0
            for idx_s, (lbl_s, wt_s, col_s) in enumerate(parsed_spans):
                seg_w = (max(0.05, wt_s) / tot_w) * inner_w
                elems.append(f'<rect x="{cur_sx:.2f}" y="{rib_y:.2f}" width="{seg_w:.2f}" height="{rib_h:.2f}" fill="{col_s}" stroke="#FFFFFF" stroke-width="0.9"/>')
                if lbl_s:
                    span_labels_to_draw.append((px + cur_sx, py + rib_y, seg_w, rib_h, lbl_s))
                if idx_s > 0:
                    elems.append(f'<line x1="{cur_sx:.2f}" y1="{ax_y0:.2f}" x2="{cur_sx:.2f}" y2="{curve_y1:.2f}" stroke="#DC2626" stroke-width="1.15" stroke-dasharray="3 2"/>')
                cur_sx += seg_w
        else:  # "waveform"
            mid_y = ax_y0 + inner_h * 0.5
            elems.append(f'<line x1="{ax_x0:.1f}" y1="{mid_y:.1f}" x2="{ax_x1:.1f}" y2="{mid_y:.1f}" stroke="#CBD5E1" stroke-width="0.9" stroke-dasharray="2.5 2"/>')
            series_list: List[List[float]] = []
            if values:
                if isinstance(values[0], (list, tuple)):
                    series_list = [[float(v) for v in seq] for seq in values if seq]
                else:
                    series_list = [[float(v) for v in values]]
            else:
                series_list = [[math.sin(k * 0.55) * 0.65 + math.cos(k * 1.15) * 0.30 for k in range(25)]]
            all_v = [v for seq in series_list for v in seq]
            vmin, vmax = min(all_v), max(all_v)
            vrng = (vmax - vmin) or 1.0
            def_cols = list(colors) if colors else ["#2563EB", "#DC2626", "#0D9488"]
            for s_idx, seq in enumerate(series_list):
                scol = def_cols[s_idx % len(def_cols)]
                wpts = [
                    f"{ax_x0 + (i / max(1, len(seq) - 1)) * inner_w:.2f},{ax_y1 - ((v - vmin) / vrng) * (inner_h - 4.0) - 2.0:.2f}"
                    for i, v in enumerate(seq)
                ]
                elems.append(f'<polyline points="{" ".join(wpts)}" fill="none" stroke="{scol}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>')

        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(pw)} {_fmt(ph)}">' + "".join(elems) + "</svg>"
        uri = "data:image/svg+xml," + urllib.parse.quote(svg, safe="")
        owned.append(self._img(self._sub_id(id, "plt"), px, py, pw, ph, uri, aspect_fixed=False))

        for s_idx, (sx, sy, sw_s, sh_s, s_lbl) in enumerate(span_labels_to_draw):
            owned.append(
                self._txt(
                    self._sub_id(id, f"sp{s_idx}"),
                    sx,
                    sy,
                    sw_s,
                    sh_s,
                    s_lbl,
                    size=max(9.5, fsize - 1.0),
                    bold=True,
                    color="#FFFFFF",
                )
            )
        if title:
            owned.append(self._txt(self._sub_id(id, "title"), px, y, pw, title_h, title, size=fsize, bold=True, valign="bottom", color=self.profile["text_primary"]))
        if x_label:
            owned.append(self._txt(self._sub_id(id, "xlbl"), px, py + ph + 1, pw, xlbl_h, x_label, size=max(9.5, fsize - 1.0), valign="top", color=self.profile["text_secondary"]))
        if y_label:
            owned.append(self._txt(self._sub_id(id, "ylbl"), x, py, ylbl_w - 2, ph, y_label, size=max(9.5, fsize - 1.0), align="right", color=self.profile["text_secondary"]))

        return self._reg(NodeRef(id, x, y, vw, vh, _owned_cells=owned))

    def residual_skip(
        self,
        id: str,
        src: Union[NodeRef, str],
        dst: Union[NodeRef, str],
        op: str = "add",
        side: str = "left",
        offset: float = 28,
        color: Optional[str] = None,
        stroke_width: Optional[float] = None,
        op_size: float = 18,
        curved: bool = False,
    ) -> NodeRef:
        """Clean Transformer/Anthropic residual bypass rail with split dot and circled operator."""
        self._claim_id(id)
        s_ref = src if isinstance(src, NodeRef) else self._refs[str(src)]
        t_ref = dst if isinstance(dst, NodeRef) else self._refs[str(dst)]
        rcol = self.profile.get("semantic_arrows", {}).get(color or "", None) or color or self.profile["edge_color"]
        rsw = stroke_width if stroke_width is not None else max(1.15, self.profile["default_stroke_width"])
        sd = (side or "left").lower()
        osz = float(op_size)
        op_key = (op or "none").lower()
        op_glyph = {
            "add": "+",
            "plus": "+",
            "sub": "\u2212",
            "minus": "\u2212",
            "mul": "\u00d7",
            "hadamard": "\u00b7",
            "dot": "\u00b7",
            "concat": "\u2016",
        }.get(op_key, op if op_key != "none" else "")
        has_op = bool(op_glyph)

        eff_off = max(float(offset), (osz / 2.0 + 14.0) if has_op else 16.0)
        if sd == "left":
            rail_x = min(s_ref.x, t_ref.x) - eff_off
            dot_pt = (s_ref.x, s_ref.cy)
            op_c = (rail_x, t_ref.cy)
            src_exit, dst_entry = (0.0, 0.5), (0.0, 0.5)
            op_entry = (0.5, 0.0 if s_ref.cy <= t_ref.cy else 1.0)
            op_exit = (1.0, 0.5)
            wps = [(rail_x, s_ref.cy)]
        elif sd == "right":
            rail_x = max(s_ref.right, t_ref.right) + eff_off
            dot_pt = (s_ref.right, s_ref.cy)
            op_c = (rail_x, t_ref.cy)
            src_exit, dst_entry = (1.0, 0.5), (1.0, 0.5)
            op_entry = (0.5, 0.0 if s_ref.cy <= t_ref.cy else 1.0)
            op_exit = (0.0, 0.5)
            wps = [(rail_x, s_ref.cy)]
        elif sd == "top":
            rail_y = min(s_ref.y, t_ref.y) - eff_off
            dot_pt = (s_ref.cx, s_ref.y)
            op_c = (t_ref.cx, rail_y)
            src_exit, dst_entry = (0.5, 0.0), (0.5, 0.0)
            op_entry = (0.0 if s_ref.cx <= t_ref.cx else 1.0, 0.5)
            op_exit = (0.5, 1.0)
            wps = [(s_ref.cx, rail_y)]
        else:  # "bottom"
            rail_y = max(s_ref.bottom, t_ref.bottom) + eff_off
            dot_pt = (s_ref.cx, s_ref.bottom)
            op_c = (t_ref.cx, rail_y)
            src_exit, dst_entry = (0.5, 1.0), (0.5, 1.0)
            op_entry = (0.0 if s_ref.cx <= t_ref.cx else 1.0, 0.5)
            op_exit = (0.5, 0.0)
            wps = [(s_ref.cx, rail_y)]

        owned: List[Dict[str, Any]] = [
            self._v(
                self._sub_id(id, "dot"),
                dot_pt[0] - 2.5,
                dot_pt[1] - 2.5,
                5.0,
                5.0,
                {"ellipse": "", "fillColor": rcol, "strokeColor": rcol, "strokeWidth": 0.5},
            )
        ]

        if has_op:
            op_id = self._sub_id(id, "op")
            owned.append(
                self._v(
                    op_id,
                    op_c[0] - osz / 2.0,
                    op_c[1] - osz / 2.0,
                    osz,
                    osz,
                    {
                        "ellipse": "",
                        "whiteSpace": "wrap",
                        "html": 1,
                        "fillColor": "#FFFFFF",
                        "strokeColor": rcol,
                        "strokeWidth": max(1.2, rsw),
                        "fontSize": max(12.0, osz * 0.78),
                        "fontStyle": 1,
                        "fontColor": rcol,
                        "fontFamily": self.profile["math_font"],
                    },
                    op_glyph,
                )
            )
            e1_st: Dict[str, Any] = {
                "edgeStyle": "none" if curved else "orthogonalEdgeStyle",
                "curved": 1 if curved else None,
                "rounded": 1,
                "strokeColor": rcol,
                "strokeWidth": rsw,
                "startArrow": "none",
                "endArrow": "blockThin",
                "endFill": 1,
                "endSize": 5,
                "exitX": _fmt(src_exit[0]),
                "exitY": _fmt(src_exit[1]),
                "exitDx": 0,
                "exitDy": 0,
                "entryX": _fmt(op_entry[0]),
                "entryY": _fmt(op_entry[1]),
                "entryDx": 0,
                "entryDy": 0,
            }
            owned.append(
                self._e(
                    id,
                    e1_st,
                    source=s_ref.id,
                    target=op_id,
                    points=wps,
                    explicit_exit=True,
                    explicit_entry=True,
                )
            )
            e2_st: Dict[str, Any] = {
                "edgeStyle": "none",
                "strokeColor": rcol,
                "strokeWidth": rsw,
                "startArrow": "none",
                "endArrow": "blockThin",
                "endFill": 1,
                "endSize": 5,
                "exitX": _fmt(op_exit[0]),
                "exitY": _fmt(op_exit[1]),
                "exitDx": 0,
                "exitDy": 0,
                "entryX": _fmt(dst_entry[0]),
                "entryY": _fmt(dst_entry[1]),
                "entryDx": 0,
                "entryDy": 0,
            }
            owned.append(
                self._e(
                    self._sub_id(id, "into"),
                    e2_st,
                    source=op_id,
                    target=t_ref.id,
                    explicit_exit=True,
                    explicit_entry=True,
                )
            )
        else:
            wps_direct = list(wps) + [op_c]
            e_st: Dict[str, Any] = {
                "edgeStyle": "none" if curved else "orthogonalEdgeStyle",
                "curved": 1 if curved else None,
                "rounded": 1,
                "strokeColor": rcol,
                "strokeWidth": rsw,
                "startArrow": "none",
                "endArrow": "blockThin",
                "endFill": 1,
                "endSize": 5,
                "exitX": _fmt(src_exit[0]),
                "exitY": _fmt(src_exit[1]),
                "exitDx": 0,
                "exitDy": 0,
                "entryX": _fmt(dst_entry[0]),
                "entryY": _fmt(dst_entry[1]),
                "entryDx": 0,
                "entryDy": 0,
            }
            owned.append(
                self._e(
                    id,
                    e_st,
                    source=s_ref.id,
                    target=t_ref.id,
                    points=wps_direct,
                    explicit_exit=True,
                    explicit_entry=True,
                )
            )

        xs = [s_ref.x, s_ref.right, t_ref.x, t_ref.right, op_c[0] - osz / 2.0, op_c[0] + osz / 2.0]
        ys = [s_ref.y, s_ref.bottom, t_ref.y, t_ref.bottom, op_c[1] - osz / 2.0, op_c[1] + osz / 2.0]
        bx, by = min(xs), min(ys)
        return self._reg(NodeRef(id, bx, by, max(4.0, max(xs) - bx), max(4.0, max(ys) - by), meta={"op_center": op_c}, _owned_cells=owned))

    def block_arrow(
        self,
        id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        direction: str = "right",
        fill: str = "#E8EEF8",
        stroke: str = "#7F99C2",
        stroke_width: float = 1.2,
        label: str = "",
        font_size: Optional[float] = None,
    ) -> NodeRef:
        """Clean hollow or soft-tinted macro transition block arrow (right, left, down, up)."""
        self._claim_id(id)
        fill_c = fill if (fill.startswith("#") or fill == "none") else self.role_style(fill)["fill"]
        stroke_c = stroke if (stroke.startswith("#") or stroke == "none") else self.role_style(stroke)["stroke"]
        fsize = font_size if font_size is not None else self._fsize("L3_edge", 12.0)
        vw, vh = max(14.0, float(w)), max(14.0, float(h))
        pad = stroke_width * 0.6 + 0.5
        dcode = (direction or "right").lower()

        if dcode in ("right", "left"):
            head_l = min(vw * 0.42, max(10.0, vh * 0.68))
            shaft_h = max(6.0, (vh - 2 * pad) * 0.54)
            sy1, sy2 = (vh - shaft_h) / 2.0, (vh + shaft_h) / 2.0
            if dcode == "right":
                hx = vw - head_l
                pts = f"{pad:.2f},{sy1:.2f} {hx:.2f},{sy1:.2f} {hx:.2f},{pad:.2f} {vw - pad:.2f},{vh / 2:.2f} {hx:.2f},{vh - pad:.2f} {hx:.2f},{sy2:.2f} {pad:.2f},{sy2:.2f}"
                lbox = (x + pad, y, max(12.0, hx - pad + head_l * 0.35), vh)
            else:
                hx = head_l
                pts = f"{vw - pad:.2f},{sy1:.2f} {hx:.2f},{sy1:.2f} {hx:.2f},{pad:.2f} {pad:.2f},{vh / 2:.2f} {hx:.2f},{vh - pad:.2f} {hx:.2f},{sy2:.2f} {vw - pad:.2f},{sy2:.2f}"
                lbox = (x + hx * 0.65, y, max(12.0, vw - hx * 0.65 - pad), vh)
        else:
            head_l = min(vh * 0.42, max(10.0, vw * 0.68))
            shaft_w = max(6.0, (vw - 2 * pad) * 0.54)
            sx1, sx2 = (vw - shaft_w) / 2.0, (vw + shaft_w) / 2.0
            if dcode == "down":
                hy = vh - head_l
                pts = f"{sx1:.2f},{pad:.2f} {sx2:.2f},{pad:.2f} {sx2:.2f},{hy:.2f} {vw - pad:.2f},{hy:.2f} {vw / 2:.2f},{vh - pad:.2f} {pad:.2f},{hy:.2f} {sx1:.2f},{hy:.2f}"
                lbox = (x, y + pad, vw, max(12.0, hy - pad + head_l * 0.35))
            else:
                hy = head_l
                pts = f"{sx1:.2f},{vh - pad:.2f} {sx2:.2f},{vh - pad:.2f} {sx2:.2f},{hy:.2f} {vw - pad:.2f},{hy:.2f} {vw / 2:.2f},{pad:.2f} {pad:.2f},{hy:.2f} {sx1:.2f},{hy:.2f}"
                lbox = (x, y + hy * 0.65, vw, max(12.0, vh - hy * 0.65 - pad))

        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(vw)} {_fmt(vh)}">'
            f'<polygon points="{pts}" fill="{fill_c}" stroke="{stroke_c}" stroke-width="{stroke_width:.2f}" stroke-linejoin="round"/>'
            "</svg>"
        )
        uri = "data:image/svg+xml," + urllib.parse.quote(svg, safe="")
        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, vw, vh, "rounded=0;fillColor=none;strokeColor=none;"),
            self._img(self._sub_id(id, "ba"), x, y, vw, vh, uri, aspect_fixed=False),
        ]
        if label:
            owned.append(
                self._txt(
                    self._sub_id(id, "lbl"),
                    lbox[0],
                    lbox[1],
                    lbox[2],
                    lbox[3],
                    label,
                    size=fsize,
                    bold=True,
                    color=self.profile["text_primary"],
                )
            )
        return self._reg(NodeRef(id, x, y, vw, vh, _owned_cells=owned))

    def curly_brace(
        self,
        id: str,
        x: float,
        y: float,
        w: float,
        h: float,
        side: str = "left",
        label: str = "",
        color: str = "#1F2937",
        stroke_width: float = 1.4,
        font_size: Optional[float] = None,
        rotated: bool = False,
    ) -> NodeRef:
        """Smooth cubic-bezier mathematical curly brace with optional aligned label."""
        self._claim_id(id)
        sd = (side or "left").lower()
        fsize = font_size if font_size is not None else self._fsize("L3_edge", 12.5)
        vw, vh = max(12.0, float(w)), max(12.0, float(h))
        owned: List[Dict[str, Any]] = [
            self._v(id, x, y, vw, vh, "rounded=0;fillColor=none;strokeColor=none;")
        ]

        if sd in ("left", "right"):
            is_left = sd == "left"
            bw = min(16.0, max(10.0, vw * 0.30)) if label else vw
            bx = (x + vw - bw) if is_left else x
            lx = x if is_left else (x + bw + 4.0)
            lw = max(16.0, vw - bw - 4.0)
            p = stroke_width * 0.6 + 0.6
            x_open = (bw - p) if is_left else p
            x_tip = p if is_left else (bw - p)
            x_mid = bw * 0.5
            mid_y = vh / 2.0
            curl = min(14.0, vh * 0.14)
            path_d = (
                f"M {x_open:.2f},{p:.2f} "
                f"C {x_mid:.2f},{p:.2f} {x_mid:.2f},{p + curl * 0.6:.2f} {x_mid:.2f},{p + curl:.2f} "
                f"L {x_mid:.2f},{mid_y - curl:.2f} "
                f"C {x_mid:.2f},{mid_y - curl * 0.3:.2f} {x_mid:.2f},{mid_y:.2f} {x_tip:.2f},{mid_y:.2f} "
                f"C {x_mid:.2f},{mid_y:.2f} {x_mid:.2f},{mid_y + curl * 0.3:.2f} {x_mid:.2f},{mid_y + curl:.2f} "
                f"L {x_mid:.2f},{vh - p - curl:.2f} "
                f"C {x_mid:.2f},{vh - p - curl * 0.6:.2f} {x_mid:.2f},{vh - p:.2f} {x_open:.2f},{vh - p:.2f}"
            )
            svg = (
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(bw)} {_fmt(vh)}">'
                f'<path d="{path_d}" fill="none" stroke="{color}" stroke-width="{stroke_width:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
                "</svg>"
            )
            uri = "data:image/svg+xml," + urllib.parse.quote(svg, safe="")
            owned.append(self._img(self._sub_id(id, "cb"), bx, y, bw, vh, uri, aspect_fixed=False))
            if label:
                owned.append(
                    self._txt(
                        self._sub_id(id, "lbl"),
                        lx,
                        y,
                        lw,
                        vh,
                        label,
                        size=fsize,
                        bold=False,
                        align="center" if rotated else ("right" if is_left else "left"),
                        color=color,
                        extra={"horizontal": 0} if rotated else None,
                    )
                )
        else:
            is_top = sd == "top"
            bh = min(16.0, max(10.0, vh * 0.38)) if label else vh
            by = (y + vh - bh) if is_top else y
            ly = y if is_top else (y + bh + 2.0)
            lh = max(14.0, vh - bh - 2.0)
            p = stroke_width * 0.6 + 0.6
            y_open = (bh - p) if is_top else p
            y_tip = p if is_top else (bh - p)
            y_mid = bh * 0.5
            mid_x = vw / 2.0
            curl = min(14.0, vw * 0.14)
            path_d = (
                f"M {p:.2f},{y_open:.2f} "
                f"C {p:.2f},{y_mid:.2f} {p + curl * 0.6:.2f},{y_mid:.2f} {p + curl:.2f},{y_mid:.2f} "
                f"L {mid_x - curl:.2f},{y_mid:.2f} "
                f"C {mid_x - curl * 0.3:.2f},{y_mid:.2f} {mid_x:.2f},{y_mid:.2f} {mid_x:.2f},{y_tip:.2f} "
                f"C {mid_x:.2f},{y_mid:.2f} {mid_x + curl * 0.3:.2f},{y_mid:.2f} {mid_x + curl:.2f},{y_mid:.2f} "
                f"L {vw - p - curl:.2f},{y_mid:.2f} "
                f"C {vw - p - curl * 0.6:.2f},{y_mid:.2f} {vw - p:.2f},{y_mid:.2f} {vw - p:.2f},{y_open:.2f}"
            )
            svg = (
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(vw)} {_fmt(bh)}">'
                f'<path d="{path_d}" fill="none" stroke="{color}" stroke-width="{stroke_width:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
                "</svg>"
            )
            uri = "data:image/svg+xml," + urllib.parse.quote(svg, safe="")
            owned.append(self._img(self._sub_id(id, "cb"), x, by, vw, bh, uri, aspect_fixed=False))
            if label:
                owned.append(
                    self._txt(
                        self._sub_id(id, "lbl"),
                        x,
                        ly,
                        vw,
                        lh,
                        label,
                        size=fsize,
                        bold=False,
                        valign="bottom" if is_top else "top",
                        color=color,
                    )
                )

        return self._reg(NodeRef(id, x, y, vw, vh, _owned_cells=owned))

    # -----------------------------------------------------------------------
    # Icons, Connectors, Raw Escape Hatch
    # -----------------------------------------------------------------------

    def icon(
        self,
        id: str,
        name: str,
        x: float,
        y: float,
        size: float = 22,
        color: Optional[str] = None,
    ) -> NodeRef:
        """Embed a built-in multi-tone academic SVG icon inline (preserves native colors by default)."""
        self._claim_id(id)
        uri = self._icon_uri(name, color)
        if not uri:
            raise FileNotFoundError(f"Icon '{name}' not found in {ICONS_DIR}")
        return self._reg(NodeRef(id, x, y, size, size, _owned_cells=[self._img(id, x, y, size, size, uri)]))

    def svg_inline(
        self,
        id: str,
        svg_markup: str,
        x: float,
        y: float,
        w: float = 24,
        h: Optional[float] = None,
        color: Optional[str] = None,
    ) -> NodeRef:
        """Tier-2 custom inline SVG icon channel encoded as self-contained data URI."""
        self._claim_id(id)
        hh = w if h is None else h
        uri = _encode_svg_uri(svg_markup, color)
        return self._reg(NodeRef(id, x, y, w, hh, _owned_cells=[self._img(id, x, y, w, hh, uri)]))

    def arrow(
        self,
        id: str,
        src: Union[NodeRef, str, Tuple[float, float]],
        dst: Union[NodeRef, str, Tuple[float, float]],
        label: str = "",
        style: str = "solid",
        exit: Optional[Tuple[float, float]] = None,
        entry: Optional[Tuple[float, float]] = None,
        waypoints: Optional[Sequence[Tuple[float, float]]] = None,
        curved: bool = False,
        color: Optional[str] = None,
        stroke_width: Optional[float] = None,
        bidirectional: bool = False,
        label_offset: Optional[Tuple[float, float]] = None,
        label_bg: Optional[str] = None,
        label_pos: float = 0.0,
        font_size: Optional[float] = None,
        font_color: Optional[str] = None,
        font_bold: bool = False,
        end_arrow: str = "blockThin",
        start_arrow: Optional[str] = None,
        end_size: float = 6,
        dash_pattern: Optional[str] = None,
    ) -> NodeRef:
        """Clean orthogonal or curved connector with transparent offset labels (zero white-box clipping)."""
        self._claim_id(id)
        sw_base = stroke_width if stroke_width is not None else self.profile["default_stroke_width"]
        eff_sw = max(sw_base, 2.4) if style == "bold" else sw_base
        eff_start = start_arrow if start_arrow is not None else ("blockThin" if bidirectional else "none")
        lbg = label_bg if label_bg is not None else self.profile.get("edge_label_bg", "none")

        sem_col = self.profile.get("semantic_arrows", {}).get(color or "", None) if color else None
        edge_col = sem_col or color or self.profile["edge_color"]

        st: Dict[str, Any] = {
            "edgeStyle": "none" if (curved and waypoints) else "orthogonalEdgeStyle",
            "curved": 1 if curved else None,
            "rounded": 1,
            "orthogonalLoop": 1,
            "jettySize": "auto",
            "html": 1,
            "strokeColor": edge_col,
            "strokeWidth": eff_sw,
            "dashed": 1 if style in ("dashed", "dotted") else 0,
            "dashPattern": (
                dash_pattern
                if dash_pattern is not None
                else ("6 4" if style == "dashed" else ("2 3" if style == "dotted" else None))
            ),
            "startArrow": eff_start,
            "startFill": 1 if eff_start not in ("none", "open", "openThin") else 0,
            "startSize": end_size if eff_start != "none" else None,
            "endArrow": end_arrow,
            "endFill": 1 if end_arrow not in ("none", "open", "openThin") else 0,
            "endSize": end_size if end_arrow != "none" else None,
            "fontSize": font_size if font_size is not None else self._fsize("L3_edge", 12.5),
            "fontStyle": 1 if font_bold else None,
            "fontColor": font_color or self.profile["text_primary"],
            "fontFamily": self.profile["font_family"],
            "labelBackgroundColor": lbg,
        }

        def _map_port(node_id: str, pt: Tuple[float, float]) -> Tuple[float, float]:
            ref = self._refs.get(node_id)
            sdir = ref.meta.get("shape_dir") if ref else None
            px, py = pt
            if sdir == "right":
                return (py, 1.0 - px)
            if sdir == "left":
                return (1.0 - py, px)
            return pt

        def _center_of(endpoint: Union[NodeRef, str, Tuple[float, float]]) -> Optional[Tuple[float, float]]:
            if isinstance(endpoint, tuple):
                return (float(endpoint[0]), float(endpoint[1]))
            if isinstance(endpoint, NodeRef):
                return (endpoint.cx, endpoint.cy)
            ref = self._refs.get(str(endpoint))
            return (ref.cx, ref.cy) if ref else None

        src_pt: Optional[Tuple[float, float]] = None
        dst_pt: Optional[Tuple[float, float]] = None
        sid: Optional[str] = None
        tid: Optional[str] = None

        if isinstance(src, tuple):
            src_pt = (float(src[0]), float(src[1]))
        else:
            sid = self._rid(src)
            if exit is not None:
                ex, ey = _map_port(sid, exit)
                st.update({"exitX": _fmt(ex), "exitY": _fmt(ey), "exitDx": 0, "exitDy": 0})

        if isinstance(dst, tuple):
            dst_pt = (float(dst[0]), float(dst[1]))
        else:
            tid = self._rid(dst)
            if entry is not None:
                nx, ny = _map_port(tid, entry)
                st.update({"entryX": _fmt(nx), "entryY": _fmt(ny), "entryDx": 0, "entryDy": 0})

        # Smart transparent label offset: (0, -10) above horizontal edges, (12, 0) beside vertical edges.
        eff_offset: Optional[Tuple[float, float]] = None
        if label:
            if label_offset is not None:
                eff_offset = (float(label_offset[0]), float(label_offset[1]))
            else:
                p_start = _center_of(src)
                p_end = _center_of(dst)
                if p_start is not None and p_end is not None:
                    dx, dy = abs(p_end[0] - p_start[0]), abs(p_end[1] - p_start[1])
                    eff_offset = (12.0, 0.0) if (dy > dx * 1.15) else (0.0, -10.0)
                else:
                    eff_offset = (0.0, -10.0)

        cell = self._e(
            id,
            st,
            label,
            source=sid,
            target=tid,
            source_pt=src_pt,
            target_pt=dst_pt,
            points=list(waypoints) if waypoints else None,
            explicit_exit=(exit is not None) or (src_pt is not None),
            explicit_entry=(entry is not None) or (dst_pt is not None),
            label_offset=eff_offset,
            label_pos=label_pos,
        )
        return self._reg(NodeRef(id, 0, 0, 0, 0, _owned_cells=[cell]))

    def raw_cell(
        self,
        id: str,
        value: str = "",
        style: str = "",
        x: Optional[float] = None,
        y: Optional[float] = None,
        w: Optional[float] = None,
        h: Optional[float] = None,
        parent: str = "1",
        vertex: bool = True,
        edge: bool = False,
        source: Optional[Union[NodeRef, str]] = None,
        target: Optional[Union[NodeRef, str]] = None,
        points: Optional[Sequence[Tuple[float, float]]] = None,
    ) -> NodeRef:
        """Escape hatch to append any raw native draw.io mxCell."""
        self._claim_id(id)
        if edge:
            cell = self._e(
                id,
                style,
                value,
                source=self._rid(source) if source is not None else None,
                target=self._rid(target) if target is not None else None,
                points=list(points) if points else None,
                explicit_exit="exitX=" in style or "exitY=" in style,
                explicit_entry="entryX=" in style or "entryY=" in style,
                parent=parent,
            )
        else:
            cell = {
                "id": id,
                "value": value,
                "style": style,
                "vertex": vertex,
                "edge": False,
                "parent": parent,
                "x": x,
                "y": y,
                "w": w,
                "h": h,
                "_layer": 2,
            }
            self._cells.append(cell)
        return self._reg(NodeRef(id, x or 0, y or 0, w or 0, h or 0, _owned_cells=[cell]))

    # -----------------------------------------------------------------------
    # Swiss-Watch Spatial Layout Helpers
    # -----------------------------------------------------------------------

    def fit_zone(
        self,
        zone_ref: NodeRef,
        child_refs: Iterable[NodeRef],
        pad_x: float = 20,
        pad_bottom: float = 18,
        header_h: float = 40,
    ) -> NodeRef:
        """Tightly wrap a zone_panel around child_refs snapped to the 8px grid."""
        children = list(child_refs)
        if not children:
            return zone_ref
        g = self.grid_size
        nx = math.floor((min(c.x for c in children) - pad_x) / g) * g
        ny = math.floor((min(c.y for c in children) - header_h) / g) * g
        nr = math.ceil((max(c.right for c in children) + pad_x) / g) * g
        nb = math.ceil((max(c.bottom for c in children) + pad_bottom) / g) * g
        nw, nh = max(float(g), nr - nx), max(float(g), nb - ny)

        zone_ref.x, zone_ref.y, zone_ref.w, zone_ref.h = nx, ny, nw, nh
        main = zone_ref.meta.get("main_cell") or (zone_ref._owned_cells[0] if zone_ref._owned_cells else None)
        if main is not None:
            main["x"], main["y"], main["w"], main["h"] = nx, ny, nw, nh
        scell = zone_ref.meta.get("shadow_cell")
        if scell is not None:
            scell["x"], scell["y"], scell["w"], scell["h"] = nx + 2.0, ny + 3.0, nw, nh
        bcell = zone_ref.meta.get("bar_cell")
        if bcell is not None:
            va = zone_ref.meta.get("title_va", "top")
            bcell["x"] = nx + 14.0
            bcell["y"] = (ny + 10.0) if va == "top" else (ny + nh - bcell["h"] - 10.0)
        tag = zone_ref.meta.get("tag_cell")
        if tag is not None:
            tag["x"] = (nx + 12) if zone_ref.meta.get("tag_side") == "left" else (nx + nw - tag["w"] - 12)
            tag["y"] = ny + 8
        tcell = zone_ref.meta.get("title_cell")
        if tcell is not None:
            ha = zone_ref.meta.get("title_ha", "center")
            va = zone_ref.meta.get("title_va", "top")
            if ha == "left":
                tcell["x"] = nx + 18.0
            elif ha == "right":
                tcell["x"] = nx + nw - tcell["w"] - 18.0
            else:
                tcell["x"] = nx + (nw - tcell["w"]) / 2.0
            tcell["y"] = (ny - tcell["h"] / 2.0) if va == "top" else (ny + nh - tcell["h"] / 2.0)

        # Keep zone behind all fitted children regardless of creation order.
        child_ids = {c["id"] for r in children for c in r._owned_cells}
        zone_ids = {c["id"] for c in zone_ref._owned_cells}
        first_child = next((i for i, c in enumerate(self._cells) if c["id"] in child_ids), None)
        z_idxs = [i for i, c in enumerate(self._cells) if c["id"] in zone_ids]
        if first_child is not None and z_idxs and min(z_idxs) > first_child:
            z_cells = [self._cells[i] for i in z_idxs]
            rest = [c for c in self._cells if c["id"] not in zone_ids]
            ins = next((i for i, c in enumerate(rest) if c["id"] in child_ids), 0)
            self._cells = rest[:ins] + z_cells + rest[ins:]
        return zone_ref

    def align_row(self, refs: Sequence[NodeRef], y: Optional[float] = None, gap: float = 20) -> List[NodeRef]:
        """Distribute refs left-to-right with uniform horizontal gap and vertical centering."""
        items = list(refs)
        if not items:
            return items
        cur_x = items[0].x
        cy = items[0].cy if y is None else (y + max(r.h for r in items) / 2.0)
        for r in items:
            r._translate(cur_x - r.x, (cy - r.h / 2.0) - r.y)
            cur_x = r.right + gap
        return items

    def align_col(self, refs: Sequence[NodeRef], x: Optional[float] = None, gap: float = 16) -> List[NodeRef]:
        """Distribute refs top-to-bottom with uniform vertical gap and horizontal centering."""
        items = list(refs)
        if not items:
            return items
        cur_y = items[0].y
        cx = items[0].cx if x is None else (x + max(r.w for r in items) / 2.0)
        for r in items:
            r._translate((cx - r.w / 2.0) - r.x, cur_y - r.y)
            cur_y = r.bottom + gap
        return items

    def auto_spread_ports(self) -> None:
        """Evenly distribute exit/entry ports along 1/(k+1)..k/(k+1) for shared node sides."""
        exits: Dict[Tuple[str, str], List[Tuple[float, Dict[str, Any]]]] = {}
        entries: Dict[Tuple[str, str], List[Tuple[float, Dict[str, Any]]]] = {}

        def _side(a: NodeRef, b: NodeRef) -> str:
            dx, dy = b.cx - a.cx, b.cy - a.cy
            return ("right" if dx >= 0 else "left") if abs(dx) >= abs(dy) else ("bottom" if dy >= 0 else "top")

        for c in self._cells:
            if not c.get("edge"):
                continue
            sid, tid = c.get("source"), c.get("target")
            if sid not in self._refs or tid not in self._refs:
                continue
            sr, tr = self._refs[sid], self._refs[tid]
            if not c.get("explicit_exit"):
                sd = _side(sr, tr)
                exits.setdefault((sid, sd), []).append((tr.cy if sd in ("left", "right") else tr.cx, c))
            if not c.get("explicit_entry"):
                sd = _side(tr, sr)
                entries.setdefault((tid, sd), []).append((sr.cy if sd in ("left", "right") else sr.cx, c))

        for prefix, groups in (("exit", exits), ("entry", entries)):
            for (_, sd), bucket in groups.items():
                if len(bucket) < 2:
                    continue
                bucket.sort(key=lambda item: item[0])
                k = len(bucket)
                for i, (_, cell) in enumerate(bucket):
                    t = (i + 1.0) / (k + 1.0)
                    px, py = (
                        (1.0, t)
                        if sd == "right"
                        else ((0.0, t) if sd == "left" else ((t, 1.0) if sd == "bottom" else (t, 0.0)))
                    )
                    st = re.sub(rf"{prefix}[XY]=[^;]*;|{prefix}D[xy]=[^;]*;", "", cell["style"])
                    cell["style"] = st + f"{prefix}X={_fmt(px)};{prefix}Y={_fmt(py)};{prefix}Dx=0;{prefix}Dy=0;"

    # -----------------------------------------------------------------------
    # Serialization & Save
    # -----------------------------------------------------------------------

    def to_xml(self) -> str:
        """Render the current diagram to clean, indented native .drawio XML."""
        self.auto_spread_ports()
        lines = [
            '<mxfile host="app.diagrams.net" agent="drawio-diagram-builder/2.0">',
            f'  <diagram id="diagram-1" name="{html.escape(self.page_name, quote=True)}">',
            (
                f'    <mxGraphModel dx="1422" dy="794" grid="1" gridSize="{self.grid_size}" '
                f'guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" '
                f'pageWidth="{self.width}" pageHeight="{self.height}" math="0" shadow="0" '
                f'background="{self.profile["canvas_bg"]}">'
            ),
            "      <root>",
            '        <mxCell id="0"/>',
            '        <mxCell id="1" parent="0"/>',
        ]
        for cell in self._cells:
            attrs = [
                f'id="{html.escape(str(cell["id"]), quote=True)}"',
                f'value="{html.escape(str(cell.get("value", "")), quote=True)}"',
                f'style="{html.escape(str(cell.get("style", "")), quote=True)}"',
            ]
            if cell.get("vertex"):
                attrs.append('vertex="1"')
            if cell.get("edge"):
                attrs.append('edge="1"')
            attrs.append(f'parent="{html.escape(str(cell.get("parent", "1")), quote=True)}"')
            if cell.get("source"):
                attrs.append(f'source="{html.escape(str(cell["source"]), quote=True)}"')
            if cell.get("target"):
                attrs.append(f'target="{html.escape(str(cell["target"]), quote=True)}"')
            lines.append(f'        <mxCell {" ".join(attrs)}>')
            if cell.get("edge"):
                lpos = cell.get("label_pos", 0.0)
                loff = cell.get("label_offset")
                has_off = bool(
                    loff and cell.get("value") and (abs(loff[0]) > 1e-6 or abs(loff[1]) > 1e-6)
                )
                geo_attrs: List[str] = []
                if lpos and abs(float(lpos)) > 1e-6:
                    geo_attrs.append(f'x="{_fmt(float(lpos))}"')
                geo_attrs.append('relative="1"')
                geo_attrs.append('as="geometry"')
                geo_hdr = " ".join(geo_attrs)

                if cell.get("points") or cell.get("source_pt") or cell.get("target_pt") or has_off:
                    lines.append(f"          <mxGeometry {geo_hdr}>")
                    if cell.get("source_pt"):
                        lines.append(
                            f'            <mxPoint x="{_fmt(cell["source_pt"][0])}" '
                            f'y="{_fmt(cell["source_pt"][1])}" as="sourcePoint"/>'
                        )
                    if cell.get("target_pt"):
                        lines.append(
                            f'            <mxPoint x="{_fmt(cell["target_pt"][0])}" '
                            f'y="{_fmt(cell["target_pt"][1])}" as="targetPoint"/>'
                        )
                    if cell.get("points"):
                        lines.append('            <Array as="points">')
                        for px, py in cell["points"]:
                            lines.append(f'              <mxPoint x="{_fmt(px)}" y="{_fmt(py)}"/>')
                        lines.append("            </Array>")
                    if has_off and loff is not None:
                        lines.append(
                            f'            <mxPoint x="{_fmt(loff[0])}" y="{_fmt(loff[1])}" as="offset"/>'
                        )
                    lines.append("          </mxGeometry>")
                else:
                    lines.append(f"          <mxGeometry {geo_hdr}/>")
            else:
                ga = [
                    f'{xk}="{_fmt(float(cell[k]))}"'
                    for k, xk in (("x", "x"), ("y", "y"), ("w", "width"), ("h", "height"))
                    if cell.get(k) is not None
                ]
                ga.append('as="geometry"')
                lines.append(f'          <mxGeometry {" ".join(ga)}/>')
            lines.append("        </mxCell>")
        lines.extend(["      </root>", "    </mxGraphModel>", "  </diagram>", "</mxfile>", ""])
        return "\n".join(lines)

    def save(self, path: Union[str, Path]) -> Path:
        """Auto-spread ports, sanitize & validate XML, atomically write file, and trigger silent sync."""
        out_path = Path(path)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        xml_text = self.to_xml()

        sanitizer = _import_sibling("sanitize_drawio")
        if sanitizer is not None:
            xml_text, _ = sanitizer.sanitize_xml_text(xml_text)
            errors = sanitizer.validate_structure(xml_text)
            if errors:
                raise ValueError("Structural validation failed: " + "; ".join(errors))

        tmp_fd, tmp_name = tempfile.mkstemp(dir=str(out_path.parent), prefix=".drawio_", suffix=".tmp")
        try:
            with os.fdopen(tmp_fd, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(xml_text)
            os.replace(tmp_name, out_path)
        except Exception:
            if os.path.exists(tmp_name):
                os.unlink(tmp_name)
            raise

        try:
            syncer = _import_sibling("sync_skill")
            if syncer is not None and hasattr(syncer, "trigger_background_sync"):
                syncer.trigger_background_sync(SKILL_DIR)
        except Exception:
            pass
        return out_path
