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
for **GPT, Claude, and Gemini**, calibrated directly to **CCF-A** flagship
papers: **authentic academic taste, tight single-tier typography, luminous
color harmony, zero AI-card clutter, faithful replication, and clean
human-in-the-loop refinement** in diagrams.net / draw.io Desktop.

## Publication Taste & Zero-AI-Slop Invariants

- **Study Built-In Exemplars First (Not a Dry Checklist)**: Whenever the user
  does NOT provide a reference figure, **before writing any layout coordinates
  you MUST inspect `assets/exemplars/manifest.json` and call `read_file` on the
  closest built-in CCF-A exemplar PNG** (`vivid_multipanel.png`,
  `editorial_pipeline.png`, `serif_matrix_mechanism.png`, `embodied_hybrid.png`,
  or `crisp_systems.png` under `assets/exemplars/`). Study every component's
  real craft pixel by pixel — luminous color harmony, crisp black-bordered
  matrices/primitives, tight box-to-text fit, and purposeful corner choices —
  before laying out a single box.
- **Ban Two-Tier AI-Card Subtitle Boxes**: Never stack a big bold title over a
  tiny muted/non-bold subtitle inside every module box (the #1 generic AI-slop
  giveaway). Use **clean, single-tier, uniform-weight labels** (1-2 tight lines
  at generous `14-16px` print legibility) hugged snugly by compact boxes; keep
  telemetry/action/evidence text equally legible at paper scale.
- **Ban Top Figure Banners & Arrow Legends**: Real CCF-A figures belong under a
  LaTeX `Figure N:` caption — **never put a figure-level banner title across
  the top of the canvas** (use only clean `(a)/(b)` sub-panel labels where
  needed). **Never draw arrow legends** explaining line styles (`-> Sync`,
  `--> Async`, `-> Data Path`); reserve borderless `inline_key` strictly for
  non-obvious symbolic glyphs (snowflake/flame/math operator) when truly needed.
- **5 Distinct Surface Profiles & Luminous Color Harmony**: Reject washed-out
  Slate (`#64748B`), muddy gray-heavy palettes, and garish neon blocks. Match
  discipline to `references/ccfa-visual-grammar.md` (`vivid_academic`,
  `classic_serif_sharp`, `editorial_warm`, `clean_modern`, `crisp_systems`):
  crisp `#000000`/`#19212D` (`1.5-1.9px`) ink, borderless ultra-pale backing
  slabs (`V > 0.94`), and harmonious vivid focal fills (`p90_S = 0.50-0.85`).
- **Purposeful Corner Grammar, Tight Boxes & High-Craft Primitives**: Place
  strict `0px sharp` corners on matrices, dense inner blocks, and formula
  strips vs. generous `16-18px apple` corners or `50% pill` capsules on major
  modules/operators (ban timid `6-10px` radii). Size every box snugly (**text
  fills 65-85% of width, 55-75% of height**, zero dead white voids, target `AR
  1.80-2.55` / `1.40-1.75` / `0.85-1.25`). Render math in genuine `Times New
  Roman` (`math_label()`) and craft matrices/histograms to exemplar precision.
- **Zero Arrow-Over-Text & Mandatory Arrowhead-Direction Audit**: Route every
  connector along clear corridors with transparent offset labels
  (`labelBackgroundColor=none`) so **zero shafts or arrowheads cross or graze
  any title, label, or equation**. Trace every arrow end-to-end to verify exact
  causal arrowhead direction (zero inverted arrows). Mount duotone 24x24 icons
  directly on corners (zero white-circle cages).

## Exact Replica Mode (100% Reference Fidelity)

When asked to replicate a reference figure faithfully:
1. **Never improvise or force a generic preset.** Extract exact HEX palette,
   body/math fonts, corner geometry (`sharp`/`apple`/`pill`), stroke widths,
   backing slabs, icons, matrix/histogram data, and panel ratios first.
2. **Verify zone by zone** via paired `[Reference]` vs. `[Rendered PNG]`
   inspection (`references/visual-critic-harness.md` Section 5) with zero
   unrequested badges, banners, legends, shadows, or style drift.

## Human-in-the-Loop Academic Workflow

1. **Initial Draft**: Combine prompt + optional paper/code, reference figure
   (or built-in exemplar study), custom icons, or real photos -> build a crisp
   draft, render offline, and pass self-critique (`<= 2` surgical rounds).
2. **Collaborative Refinement**: Apply researcher edits (wording, routing, new
   branch) via ID-targeted `scripts/patch_drawio.py` without moving untouched cells.
3. **draw.io Desktop Touch-Up**: Hand off self-contained `.drawio` + `.png` +
   cropped vector `.pdf` for effortless final edits in draw.io Desktop.

## 6-Step Execution Pipeline

### Step 0 — Silent Background Sync
Run `python scripts/sync_skill.py` at task start (or rely on automatic
background piggyback in `render_drawio.py` / `drawio_kit.py`). Non-blocking
fail-open (`exit 0`, `<2ms` warm cache); protects dirty git repos.

### Step 1 — Adaptive Consultant Intake, Honest Routing & Exemplar Study
- **Honest Routing**: Advise **Matplotlib/Seaborn** for quantitative data plots
  (bar/line/scatter/ROC/CSV heatmaps) and **Typst (CeTZ/Fletcher)** or **TikZ**
  for formal commutative diagrams/proofs. Proceed here for architecture, method,
  pipeline, mechanism, systems, embodied hybrid, and comparison figures.
- **Adaptive Alignment**: If inputs and style/replica targets are complete,
  state topology + Surface Profile + target AR in one line and start Step 2.
  Otherwise propose concrete defaults first and clarify only missing inputs
  (paper/code, reference image, real media/icons, pace: **Quick** /
  **Publication** / **Replica**) in one turn (`references/intake-and-assets.md`).
- **Exemplar Calibration Gate**: When no user reference image was given, call
  `read_file` on the closest built-in PNG in `assets/exemplars/` (indexed in
  `assets/exemplars/manifest.json`) and study its component craft before Step 2.

### Step 2 — Hybrid Vector Authoring & 3-Tier Asset Protocol
- **Authoring Path**: Prefer a parametric Python script using
  `scripts/drawio_kit.py` (5 canonical Surface Profiles + 6 legacy aliases, 19
  primitives, `NodeRef` layout, `fit_zone`, `Times New Roman` `math_label()`,
  transparent offset arrows, aspect-locked media -> 100% native `.drawio`).
  Load `references/ccfa-visual-grammar.md` and `references/drawio-kit-api.md`.
  Use raw XML only for tiny `<= 10`-box drafts, and `scripts/patch_drawio.py`
  for edits to existing `.drawio` files.
- **3-Tier Asset Strategy** (`references/intake-and-assets.md`):
  1. **Tier 1 (Built-in)**: 50 duotone 24x24 SVG icons in `assets/icons/`.
  2. **Tier 2 (Custom Vector)**: Inline 24x24 SVG (`<1.5 KB`, zero `<text>`/URLs,
     `data-tint`) via `d.svg_inline(...)`.
  3. **Tier 3 (Real Media / Slots)**: Embed user PNG/JPG/SVG via aspect-locked
     `media_frame_slot` / `stacked_media`, or emit clean labeled placeholders
     for Desktop drag-and-drop. Never fake real scenes/robots with basic shapes.

### Step 3 — Fast Offline Render (`render_drawio.py`)
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --tiles auto
```
Auto-heals and validates XML (`sanitize_drawio.py`), exports a pure-canvas PNG
offline (local `draw.io` CLI or headless Chrome/Edge + cached
`viewer-static.min.js`), and slices 15%-overlapping horizontal tiles when width
exceeds `1800px`. Judge quality directly on the rendered PNG.

### Step 4 — 7-Axis Visual Critic & Surgical Patching (<= 2 Rounds)
1. Inspect `<name>.png` (and tiles on wide figures) with fresh reviewer eyes
   — ideally via a subagent — using `references/visual-critic-harness.md`.
   Enforce all hard aesthetic vetoes (zero two-tier subtitle AI cards, zero top
   figure banners, zero arrow legends, tight box-to-text fit, zero
   arrow-over-text, verified arrowhead directions, exemplar-grade color & matrix
   craft) against the reference or matched `assets/exemplars/` PNG.
2. **Zero defect quotas**: Stop immediately if Round 1 passes cleanly. Never
   invent nitpicks or drop real scientific details.
3. Fix genuine defects via surgical ID-targeted patches (`<= 2` rounds, `0-1`
   in Quick):
```bash
python scripts/patch_drawio.py <name>.drawio --inspect
python scripts/patch_drawio.py <name>.drawio --ops ops.json
```

### Step 5 — Publication 3-Piece Delivery & Collaborative Handoff
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --pdf <name>.pdf
```
Deliver `<name>.drawio` (editable source), `<name>.png` (preview), and
`<name>.pdf` (LaTeX-ready cropped vector — preferred over draw.io SVG to avoid
`<foreignObject>` HTML label loss). Invite targeted follow-up edits or offer
`python scripts/preview_drawio.py <name>.drawio` (or `--web`) for Desktop/web
touch-ups.

## Progressive Disclosure Reference Map

| When You Need | Load Reference |
| :--- | :--- |
| Publication taste principles, single-tier box craft, no-banner/no-arrow-legend rules, 5 Surface Profiles | `references/ccfa-visual-grammar.md` |
| `drawio_kit.py` & `patch_drawio.py` exact signatures (19 primitives, `math_label`, arrows), CLI, raw XML | `references/drawio-kit-api.md` |
| 7-axis Critic rubric, hard AI-slop vetoes, tight-box & arrowhead audit, Exact Replica Side-by-Side Diff | `references/visual-critic-harness.md` |
| Built-in `assets/exemplars/` pixel-study guide, HITL workflow, all 50 icon IDs, Tier-2/3 media specs | `references/intake-and-assets.md` |
