---
name: drawio-diagram-builder
description: >-
  Create, faithfully replicate, style-transfer, and surgically refine
  publication-grade scientific architecture, method, pipeline, embodied hybrid,
  systems, mechanism, and paradigm-comparison figures (Nature, Science, NeurIPS,
  CVPR, ICLR, ICML, OSDI, SOSP, RSS) as natively editable .drawio files plus PNG
  previews and LaTeX-ready cropped vector PDFs. Use for original paper figures,
  ML/system architectures, codebase diagrams, or reference reproduction and
  human-in-the-loop editing in draw.io. Prefer a subagent for one-shot builds.
metadata:
  version: "2.5.14"
---

# Draw.io Scientific Publication Diagram Builder

Author publication-grade, 100% natively editable `.drawio` scientific figures
for flagship venues across AI, systems, robotics, and science: **30-exemplar
visual grounding, freely composable design axes, high encoding density, exact
math notation, and surgical human-in-the-loop refinement** in draw.io.

## 30-Exemplar Visual Vault & Composable Publication Taste

**Mandatory Grounding Gate**: Before drafting coordinates or XML, open
`assets/exemplars/inspiration_sheet.png` (top-12 3x4 sampler across all 3
domains) or the matching `2x5` domain sheet
(`sheet_1_architectures_pipelines.png` #01-#10,
`sheet_2_mechanisms_math_circuits.png` #11-#20,
`sheet_3_systems_3d_embodied.png` #21-#30), then call `read_file` on 1-2 exact
full-res exemplars from `assets/exemplars/<file>.jpg` (or the user's reference).

Top-venue aesthetics are **freely composable design axes — never rigid presets**
(`references/ccfa-visual-grammar.md`). Mix axes per paper and figure role:
- **Scope & Scale**: Compact focused modules/kernels/hardware (`900-1250px`
  wide) vs. dense multi-panel main frameworks (`1250-1520px`; never `1650px+`).
- **Typography**: Anchor on 3 proven academic families — `Times New Roman`,
  bold `Arial`/`Helvetica`, or warm `Comic Sans MS` — with genuine `Times New
  Roman` math (`math_label()`) and natural Regular-vs-Bold contrast.
- **Palette, Framing & Borders**: Open `#FFFFFF` (`52-80%` ground), borderless
  flat/pale slabs (`strokeColor=none`), vertical dashed dividers, matte Bento,
  single-accent spotlight, Morandi, radial glow, or Okabe-Ito; borders strictly
  `0px` Swiss sharp or crisp `#000000`/`#172B51` ink, or borderless slabs.
- **Arrows & High-Density Micro-Components (`< 45%` Plain Boxes)**: Orthogonal
  crisp ink, smooth curves, hollow/tinted block arrows, residual bypass rails,
  typed semantic wires; matrices+colorbars, waveforms/histograms, 3D
  prisms/cylinders, Voronoi clusters, bowties, micro-graphs, hatched pools.

## 8 Hard Non-Negotiable Anti-Slop Vetoes

1. **Zero "Light Pastel Fill + Darker Colored Border" AI Boxes**: NEVER draw
   light-blue+dark-blue, light-orange+dark-orange, light-green+dark-green boxes.
   ALWAYS use crisp `#000000` or deep navy `#172B51` borders OR borderless
   flat/pale slabs (`strokeColor=none`). Only subtle dashed outer stage frames
   (or dash-dot swimlanes) may carry soft editorial tint.
2. **Zero Two-Tier `<b>Bold</b><br/>Regular` Subtitle Cards** inside modules.
3. **Font-to-Canvas Scale Law & Anti-Empty-Box Density**: Size primary module
   text at `~1.4-2.2%` of canvas width (`15-22px`, or `24-30px` on hardware
   blocks; headers `18-26px`, math `13-16px`) inside snug compact boxes — NEVER
   tiny `10-12px` ant text inside giant sparse boxes.
4. **Pure Borderless Icons & Authentic Brand Marks**: NEVER clunky dark-outlined
   cartoon stickers or white cages (pure `#000000` line-art strictly for math
   operators). NEVER approximate official brand logos — use the 7 verified
   `brand-*` icons (`brand-qwen`, `brand-deepseek`, `brand-claude`,
   `brand-openai`, `brand-gemini`, `brand-pytorch`, `brand-hf`) or neutral icons.
5. **Zero Top Figure Banner Titles Inside Canvas**: Captions belong in LaTeX
   `\caption{}`; use sub-panel markers (`a,b`/`A,B`/`(a),(b)`) or stage tags.
6. **Zero Arrow Legends**: Arrows self-explain; permit only compact `< 8%`
   inline symbol keys or explicit multi-bus hardware/circuit keys when essential.
7. **Strict Z-Order, Routing & Geometry Integrity**: Connectors crossing stage
   frames MUST sit AFTER opaque frames in XML; zero arrow-over-text,
   arrow-through-box/pill, white-box cutouts (`labelBackgroundColor=none` +
   offset), inverted arrows, icon-on-border overlap, or dead whitespace.
8. **100% Native Editable Text (`svg_with_text == 0`) & Aspect-Locked Media
   (`aspect=fixed`)**: Zero `<text>` inside embedded SVGs; lock media ratios.

## Exact Replica Mode & Human-in-the-Loop Workflow

- **Exact Replica**: Sample exact HEX, fonts, corners, strokes, surfaces, icons,
  and micro-plots first; verify via paired `[Reference]` vs. `[Rendered PNG]`
  diff (`references/visual-critic-harness.md` Section 6), zero unrequested drift.
- **Collaborative Loop**: Align -> draft parametric `.drawio` -> offline render
  & `<= 2` surgical critic rounds -> apply user edits via ID-targeted
  `scripts/patch_drawio.py` -> deliver self-contained `.drawio` + `.png` + `.pdf`.

## 6-Step Execution Pipeline

### Step 0 — Silent Background Sync
Run `python scripts/sync_skill.py` at task start (or rely on automatic
background piggyback in `render_drawio.py`/`drawio_kit.py`; fail-open `exit 0`).

### Step 1 — Honest Routing & Deep Visual Director Consultation
- **Honest Routing**: Route quantitative plots (bar/line/scatter/ROC/CSV
  heatmaps) to **Matplotlib/Seaborn** and formal proofs/commutative diagrams to
  **Typst/TikZ**. Proceed here for method, architecture, pipeline, mechanism,
  systems, embodied hybrid, and paradigm-comparison figures.
- **Mode A — Direct Execution**: If inputs and style or reference are clear,
  state the tailored direction in 1 line, study the reference or matched vault
  exemplar via `read_file`, and begin Step 2.
- **Mode B — Visual Director Consultation (1-2 Crisp Turns)**: Before writing
  XML for an original figure without a reference, lead a fast, high-signal
  consultation (`references/intake-and-assets.md`) with concrete defaults:
  1. **Scope, Flow & Scale**: Confirm narrative backbone, column AR, and canvas
     width (`900-1250px` compact module vs. `1250-1520px` full-width overview).
  2. **Decomposed Visual Axes**: Confirm **Typography** (3 proven families + TNR
     math), **Palette & Framing**, **Borders & Corners** (`0px` Swiss sharp vs.
     crisp `#000`/`#172B51` ink vs. borderless slabs vs. pills/dashed stages),
     **Arrows & Semantic Wires**, **Micro-Components**, and **Icons/Real Media**.
  3. **Visual Inspiration**: Share local vault sheets
     (`assets/exemplars/inspiration_sheet.png`, `sheet_1..3_*.png`) AND
     clickable raw GitHub URLs to our 12 editable showcase styles
     (`https://raw.githubusercontent.com/Will-hxw/drawio-diagram-builder/main/assets/showcase/<name>.png`)
     so the researcher can browse styles, mix axes, or drop in a reference.

### Step 2 — Composable Vector Authoring & 3-Tier Assets
- **Authoring**: Prefer parametric Python with `scripts/drawio_kit.py` (8 open
  Starter Seeds + `theme_overrides` + `OKABE_ITO_PALETTE` + 28 primitives +
  `NodeRef`/`fit_zone` + `math_label()`). Load `references/ccfa-visual-grammar.md`
  and `references/drawio-kit-api.md`. Raw XML only for `<= 10`-box drafts;
  `scripts/patch_drawio.py` for surgical edits.
- **3-Tier Assets** (`references/intake-and-assets.md`):
  1. **Tier 1 (Built-in)**: **90** `24x24` SVG icons in `assets/icons/` (pure
     borderless pictorials + pure `#000000` math operators + 7 `brand-*` marks).
  2. **Tier 2 (Custom SVG)**: Inline `24x24` SVG (`<1.5 KB`, zero `<text>`/URLs,
     borderless, `data-tint`) via `d.svg_inline(...)`.
  3. **Tier 3 (Real Media)**: Aspect-locked Base64 PNG/JPG/SVG via
     `media_frame_slot`/`stacked_media` or Desktop drop slots (never fake photos).

### Step 3 — Fast Offline Render (`render_drawio.py`)
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --tiles auto
```
Auto-heals/validates XML, renders pure-canvas PNG offline (`draw.io` CLI or
headless Chrome/Edge), and slices overlapping tiles when width `> 1800px`.

### Step 4 — 7-Axis Visual Critic & Surgical Patching (`<= 2` Rounds)
1. Audit `<name>.png` (and tiles) with fresh reviewer eyes (prefer a subagent)
   against all **8 Hard Vetoes** + 7 axes (`references/visual-critic-harness.md`).
2. **Zero defect quotas**: Stop immediately if Round 1 passes cleanly; otherwise
   apply ID-targeted patches (`<= 2` rounds; `0-1` in Quick):
```bash
python scripts/patch_drawio.py <name>.drawio --inspect
python scripts/patch_drawio.py <name>.drawio --ops ops.json
```

### Step 5 — Publication 3-Piece Delivery & Collaborative Handoff
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --pdf <name>.pdf
```
Deliver `.drawio` (editable source), `.png` (preview), and `.pdf` (LaTeX-ready
cropped vector); offer `scripts/preview_drawio.py` (or `--web`) for touch-ups.

## Progressive Disclosure Reference Map

| When You Need | Load Reference |
| :--- | :--- |
| Composable axes, 8 anti-slop vetoes, Font-to-Canvas Law, 8 Seeds, `theme_overrides` | `references/ccfa-visual-grammar.md` |
| Deep Visual Director intake, 30 exemplars + 4 sheets, 12 showcase URLs, 90 icon IDs | `references/intake-and-assets.md` |
| `drawio_kit.py` & `patch_drawio.py` verbatim AST (28 primitives, `math_label`), CLI, XML | `references/drawio-kit-api.md` |
| 8-veto gate, 7-axis Critic rubric, XML Z-order audit, tile pass, Exact Replica Diff | `references/visual-critic-harness.md` |
