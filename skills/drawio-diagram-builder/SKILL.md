---
name: drawio-diagram-builder
description: >-
  Create, faithfully replicate, style-transfer, and surgically refine
  publication-grade CCF-A (NeurIPS, CVPR, ICLR, ICML, OSDI, SOSP, USENIX
  Security, RSS) scientific architecture, method, pipeline, VLA/embodied hybrid,
  systems, mechanism, and paradigm-comparison diagrams as natively editable
  .drawio files plus PNG previews and LaTeX-ready cropped vector PDFs. Use for
  paper figures, ML/system architectures, repository diagrams, or reference
  figure reproduction and iterative human-in-the-loop editing in draw.io. For
  one-shot builds, prefer a subagent to keep the main context lean.
metadata:
  version: "1.0.0"
---

# Draw.io Publication Diagram Builder

Author publication-grade, 100% natively editable `.drawio` scientific figures
calibrated directly to 2025-2026 CCF-A flagship papers: **crisp ink contrast,
distinct visual styles, zero Tailwind AI-slop, faithful replication, and clean
human-in-the-loop refinement** in diagrams.net / draw.io Desktop.

## Zero-AI-Taste Design Invariants

- **5 Distinct Surface Profiles (Ban Tailwind Pastel Monotony)**: Never default
  to washed-out Slate (`#64748B`) strokes, Inter-only text, and generic 100/500
  pastel boxes. Choose the discipline-matched profile from
  `references/ccfa-visual-grammar.md`: `vivid_academic`, `classic_serif_sharp`,
  `editorial_warm`, `clean_modern`, or `crisp_systems`.
- **Crisp Skeleton + Bimodal Color**: Anchor structure with pure-black or
  deep-ink linework (`#000000` / `#19212D`, `1.5-1.9px`). Pair borderless
  ultra-pale backing slabs (`V > 0.94`, `stroke=none`) with vivid, high-contrast
  focal blocks (`p90_S = 0.50-0.85`).
- **Polarized Corners & Distinct Typography**: Use deliberate corner geometry
  (`0px sharp`, `16-18px apple`, or `50% pill` — ban timid `6-10px` radii). Pair
  profile-authentic body fonts (`Arial`, `Times New Roman`, `Comic Sans MS`,
  `Helvetica`) with mandatory `Times New Roman` HTML math (`math_label()`) and
  generous legibility (`L1 18px`, `L2 14-14.5px`, `L3 12-12.5px`, `L4 11-11.5px`).
- **Direct-Mounted Icons & Transparent Edge Labels**: Mount duotone 24x24 icons
  directly on module corners (zero white-circle cages). Float edge labels
  transparently (`labelBackgroundColor=none`) with clean perpendicular offset
  so white boxes never clip arrows or borders. Omit bloated bottom legend boxes;
  use borderless `inline_key` only for non-obvious symbols.
- **Faithfulness & Golden Aspect Ratios**: Preserve every real module, tensor
  shape, equation, and arrow direction. Target `AR 1.80-2.55` (2-col panorama),
  `1.40-1.75` (multi-panel), or `0.85-1.25` (1-col stack); zero dead voids.

## Exact Replica Mode (100% Reference Fidelity)

When the user asks to replicate a reference figure faithfully:
1. **Never improvise or force a generic preset.** Extract the reference's exact
   HEX palette, body/math font families, corner geometry (`sharp`/`apple`/`pill`),
   stroke widths, borderless backing slabs, icon styling, matrix/histogram data,
   and panel proportions before coding.
2. **Verify zone by zone against the reference** using paired `[Reference]` vs.
   `[Rendered PNG]` inspection (`references/visual-critic-harness.md` Section 5).
   Zero unrequested badges, legends, shadows, or style drift.

## Human-in-the-Loop Academic Workflow

Built for real paper authoring across three natural stages:
1. **v1 Authoring**: Combine prompt + optional paper/code, reference figure,
   custom icons, or real experiment photos -> build crisp v1, render offline,
   and pass self-critique (`<= 2` surgical rounds).
2. **v2 Collaborative Refinement**: Receive researcher feedback (wording,
   emphasis, routing, extra ablation branch) -> apply surgical ID-targeted
   patches via `scripts/patch_drawio.py` without disturbing untouched cells.
3. **draw.io Desktop Final Touch-Up**: Hand off standard self-contained
   `.drawio` (plus `.png` and cropped vector `.pdf`) so the user can open it
   in draw.io Desktop with zero broken links for final camera-ready tweaks.

## 6-Step Execution Pipeline

### Step 0 — Silent Background Sync

Run `python scripts/sync_skill.py` at task start (or rely on automatic
background piggyback in `render_drawio.py` and `drawio_kit.py`). Strictly
non-blocking fail-open (`exit 0`, `<2ms` warm cache); protects dirty git repos.

### Step 1 — Adaptive Consultant Intake & Honest Routing

- **Honest Routing**: Advise **Matplotlib/Seaborn** for quantitative data plots
  (bar/line/scatter/ROC/CSV heatmaps) and **Typst (CeTZ/Fletcher)** or **TikZ**
  for formal commutative diagrams/proofs. Proceed here for architecture, method,
  pipeline, mechanism, systems, embodied hybrid, and comparison figures.
- **Adaptive Alignment**: If inputs and style/replica targets are complete,
  state topology + Surface Profile + target AR in one line and start Step 2.
  Otherwise propose defaults first and clarify only missing high-leverage inputs
  (source paper/code, reference image, real media/icons, pace: **Quick** /
  **Publication** / **Replica**) in one crisp turn (`references/intake-and-assets.md`).

### Step 2 — Hybrid Vector Authoring & 3-Tier Asset Protocol

- **Authoring Path**: Prefer a parametric Python script with
  `scripts/drawio_kit.py` (5 canonical zero-AI-taste Surface Profiles + 6 legacy
  aliases, 19 composite primitives, `NodeRef` relative layout, `fit_zone`,
  `Times New Roman` `math_label()`, transparent offset arrows, aspect-locked
  media -> 100% native `.drawio`). Load `references/ccfa-visual-grammar.md` and
  `references/drawio-kit-api.md`. Use raw `.drawio` XML only for tiny `<= 10`-box
  drafts, and `scripts/patch_drawio.py` for edits to existing `.drawio` files.
- **3-Tier Visual Asset Strategy** (`references/intake-and-assets.md`):
  1. **Tier 1 (Built-in)**: 50 duotone academic 24x24 SVG icons in
     `assets/icons/` (native multi-tone by default; `data-tint` recolorable).
  2. **Tier 2 (Custom Vector)**: Clean 24x24 inline SVG (`<1.5 KB`, zero
     `<text>`/URLs, `data-tint`) via `d.svg_inline(...)`.
  3. **Tier 3 (Real Media / Slots)**: Embed user PNG/JPG/SVG via aspect-locked
     `media_frame_slot` / `stacked_media`, or emit clean labeled placeholders
     for Desktop drag-and-drop. Never fake real scenes/robots with basic shapes.

### Step 3 — Fast Offline Render (`render_drawio.py`)

```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --tiles auto
```

Runs zero-false-positive XML auto-healing and validation (`sanitize_drawio.py`),
exports a pure-canvas PNG in ~1.3-2.3s (local `draw.io` CLI or headless Chrome
+ cached `viewer-static.min.js`), and slices 15%-overlapping horizontal tiles
(`*_tile*.png`) when width exceeds `1800px`. Judge quality directly on the PNG.

### Step 4 — 7-Axis Visual Critic & Surgical Patching (<= 2 Rounds)

1. Inspect `<name>.png` (and every tile on wide figures) with fresh reviewer
   eyes — ideally via a fresh-eyes subagent — using
   `references/visual-critic-harness.md`. Compare side by side for replicas.
2. **Zero defect quotas**: Stop immediately if Round 1 passes cleanly. Never
   invent nitpicks or drop real scientific details.
3. Fix genuine defects with surgical ID-targeted patches (never rewrite whole
   XML unless global topology failed; hard cap `<= 2` rounds, `0-1` in Quick):

```bash
python scripts/patch_drawio.py <name>.drawio --inspect
python scripts/patch_drawio.py <name>.drawio --ops ops.json
```

### Step 5 — Publication 3-Piece Delivery & v2 Handoff

```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --pdf <name>.pdf
```

Deliver `<name>.drawio` (editable source of truth), `<name>.png` (preview), and
`<name>.pdf` (LaTeX-ready cropped vector — preferred over draw.io SVG to avoid
`<foreignObject>` HTML label loss). Invite targeted v2 feedback or offer
`python scripts/preview_drawio.py <name>.drawio` (or `--web`) for Desktop/web
touch-ups.

## Progressive Disclosure Reference Map

| When You Need | Load Reference |
| :--- | :--- |
| 7 Zero-AI-Taste visual laws, 5 canonical Surface Profiles (exact HEX/fonts/corners/strokes), domain routing | `references/ccfa-visual-grammar.md` |
| `drawio_kit.py` & `patch_drawio.py` exact signatures (19 primitives, `math_label`, transparent arrows), CLI, raw XML | `references/drawio-kit-api.md` |
| 7-axis anti-AI-slop Critic rubric, white-label/cage/legend checks, Exact Replica Side-by-Side Diff protocol | `references/visual-critic-harness.md` |
| Human-in-the-loop v1->v2->Desktop workflow, all 50 built-in icon IDs, Tier-2 custom SVG, Tier-3 real media | `references/intake-and-assets.md` |
