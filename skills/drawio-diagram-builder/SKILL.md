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
  version: "1.0.0"
---

# Draw.io Scientific Publication Diagram Builder

Author publication-grade, 100% natively editable `.drawio` scientific figures
for flagship venues across AI, systems, robotics, and science: **composable
editorial taste, high visual encoding density, natural typographic hierarchy,
exact math notation, and surgical human-in-the-loop refinement** in draw.io.

## Composable Publication Taste (Not Fixed Style Buckets)

Top-venue aesthetics **never fit into a fixed set of rigid presets** (not 5, not
6, not 10). Compose every figure situationally from independent visual design
axes (`references/ccfa-visual-grammar.md`):

- **Figure Scale, Scope & Palette**: Match canvas width to scope — **compact
  local/component/kernel/hardware figures `900-1250px` wide**
  (`scholarly_serif_glic.png`, `sparse_kernel_single_accent.png`,
  `hardware_block_cxl_pim.png`) vs. **dense multi-panel frameworks `1250-1520px`
  wide** (never bloated `1650px+` canvases). Keep every scale equally dense and
  tight (`52-80%` open ground; zero hollow padding) with claim-matched palettes
  (Morandi, monochrome + single accent, dual-hue, soft gradients/radial glows,
  vivid focal fills, or Okabe-Ito).
- **Hard Font-to-Canvas Scale Law & Typography**: Size text at **`~1.4-2.2%` of
  canvas width** (`15-22px` module labels, `18-26px` panel headers, `13-16px`
  math/annotations) hugged snugly by compact boxes — never `10-12px` ant text in
  oversized canvases. Match voice (serif `Times New Roman`, serif+sans, humanist
  sans, monospace) with natural Regular-vs-Bold contrast and genuine TNR math
  (`math_label()`).
- **Stroke, Surface, Corner & Framing Grammar**: Mix delicate `1.0-1.3px` tinted
  borders, hairline ink, crisp `#000`, radial glows, diagonally hatched cards,
  and subtle soft elevation (never force heavy `1.8px #000` cages everywhere).
  Choose `0px` sharp, uniform `6-10px` geometric, or deliberate hierarchy; frame
  via open whitespace, `divider_line`s, pale slabs, `pill_banner`s, `left_bar`
  headers, or dash-dot swimlanes.
- **High-Density Encodings (`< 45%` Plain Boxes)**: Use real encodings —
  matrices, sparkplots, histograms, micro-graphs, stacked vectors, 3D
  cuboids/prisms, bowties, switch gates, chevrons, hatched cards, or real media.
- **Open Inspiration Anchors**: Treat the **8 built-in exemplars + 2x4
  `inspiration_sheet.png`** in `assets/exemplars/` (full frameworks + compact
  component/kernel/hardware figures) and 8 Starter Seeds in `drawio_kit.py` as
  open starting points. Without a user reference, inspect the closest exemplar
  via `read_file` before coding.
- **Universal Anti-Slop Invariants**: **Zero two-tier subtitle boxes** inside
  modules (catch even subtle bold+regular stacks like
  `<b>Grounded Answer</b><br/>Faithfulness >= 96%` or
  `<b>Intent & Topology</b><br/>Alignment`); **zero pale AI-SaaS clones**
  (washed-out `#DBEAFE`/`#D1FAE5`/`#FFEDD5` boxes with faint strokes and giant
  margins posing as minimalism); zero top banners, software arrow legends,
  white-box edge cutouts (`labelBackgroundColor=none` + offset), arrow-over-text,
  arrow-through-box/pill, or inverted arrows; direct-mounted **pure-color
  borderless pictorial icons** (zero `#1E293B` sticker outlines or white cages;
  pure `#000000` line-art strictly for math/circuit operators); `< 8%` symbol/bus
  keys only when needed.

## Exact Replica Mode (100% Reference Fidelity)

Extract exact HEX palette, fonts, corners, strokes, backing surfaces, icons,
plots/matrices, and panel ratios first — never force an unrelated starter seed.
Verify zone by zone via paired `[Reference]` vs. `[Rendered PNG]` diff
(`references/visual-critic-harness.md` Section 5) with zero unrequested changes.

## Human-in-the-Loop Academic Workflow

1. **Initial Draft**: Align visually -> synthesize natively editable `.drawio`
   -> render offline -> pass `<= 2` surgical self-critique rounds.
2. **Surgical Refinement**: Apply researcher edits (notation, emphasis, new
   branch, routing) via ID-targeted `scripts/patch_drawio.py` without disturbing
   untouched cells.
3. **Desktop / IDE Touch-Up**: Hand off self-contained `.drawio` + `.png` +
   cropped vector `.pdf` for effortless final edits in draw.io Desktop or VS Code.

## 6-Step Execution Pipeline

### Step 0 — Silent Background Sync
Run `python scripts/sync_skill.py` at task start (or rely on automatic
background piggyback in `render_drawio.py` / `drawio_kit.py`; fail-open `exit 0`).

### Step 1 — Honest Routing & Interactive Visual Director Consultation
- **Honest Routing**: Route quantitative data plots (bar/line/scatter/ROC/CSV
  heatmaps) to **Matplotlib/Seaborn** and formal proofs/commutative diagrams to
  **Typst/TikZ**. Proceed here for method, architecture, pipeline, mechanism,
  systems, embodied hybrid, and paradigm-comparison figures.
- **Mode A — Direct Execution**: If paper/code inputs and style or reference
  direction are already clear, skip ceremony, state your tailored design
  direction in 1 line, study the closest exemplar/reference, and start Step 2.
- **Mode B — Interactive Aesthetic Consultation (1-2 Crisp Turns)**: When
  creating an original figure without a fixed reference, act as a sharp
  **Scientific Visual Director** (`references/intake-and-assets.md`):
  1. Propose a tailored visual direction grounded in the paper's core claim.
  2. **Openly expose visual inspiration**: share clickable local paths
     (`assets/exemplars/inspiration_sheet.png` + individual exemplars) AND
     public GitHub preview URLs
     (`https://github.com/Will-hxw/drawio-diagram-builder/blob/main/assets/showcase/<name>.png`)
     so the researcher can compare styles, mix axes, or share a reference.
  3. Align concisely (with defaults): scope/scale (`900-1250px` compact vs.
     `1250-1520px` overview) & topology, palette/whitespace, typography & panel
     markers (`a,b`/`A,B`/`(a),(b)`), borders/corners/arrows, visual encodings,
     and optional paper-wide style lock (`Fig. 1-N`).

### Step 2 — Composable Vector Authoring & 3-Tier Assets
- **Authoring Path**: Prefer a parametric Python script with
  `scripts/drawio_kit.py` (8 open Starter Seeds + `theme_overrides` +
  `OKABE_ITO_PALETTE` + 28 scientific primitives + `NodeRef`/`fit_zone` +
  `math_label()` -> 100% native `.drawio`). Load
  `references/ccfa-visual-grammar.md` and `references/drawio-kit-api.md`. Use
  raw XML only for tiny `<= 10`-box drafts, and `scripts/patch_drawio.py` for
  targeted edits.
- **3-Tier Assets** (`references/intake-and-assets.md`):
  1. **Tier 1 (Built-in)**: 80 24x24 SVG icons in `assets/icons/` (borderless
     pure-color pictorial silhouettes + pure `#000000` math/circuit operators).
  2. **Tier 2 (Custom Vector)**: Inline 24x24 SVG (`<1.5 KB`, zero `<text>`/URLs,
     borderless pure-color or pure-ink math, `data-tint`) via `d.svg_inline(...)`.
  3. **Tier 3 (Real Media)**: Aspect-locked Base64 PNG/JPG/SVG via
     `media_frame_slot` / `stacked_media`, or clean Desktop slots (never fake
     real scenes or robots from plain boxes).

### Step 3 — Fast Offline Render (`render_drawio.py`)
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --tiles auto
```
Auto-heals/validates XML, renders pure-canvas PNG offline (`draw.io` CLI or
headless Chrome/Edge), and slices overlapping tiles when width `> 1800px`.

### Step 4 — De-Dogmatized 7-Axis Visual Critic & Surgical Patching (<= 2 Rounds)
1. Inspect `<name>.png` (and tiles on wide figures) with fresh reviewer eyes
   (prefer a subagent) via `references/visual-critic-harness.md`. Enforce the
   Font-to-Canvas Scale Law, zero subtle two-tier subtitles, and zero pale
   AI-SaaS clones while respecting true minimalism (delicate tinted strokes,
   Morandi/serif restraint, `6-10px` corners, soft elevation, `<8%` keys).
2. **Zero defect quotas**: Stop immediately if Round 1 passes cleanly. Fix real
   defects via ID-targeted patches (`<= 2` rounds; `0-1` in Quick):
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
| Composable design axes, Font-to-Canvas Scale Law, figure scope, 8 Starter Seeds, `theme_overrides` | `references/ccfa-visual-grammar.md` |
| Interactive Visual Director intake, 8 exemplars + 2x4 contact sheet, all 80 icon IDs, Tier-2/3 assets | `references/intake-and-assets.md` |
| `drawio_kit.py` & `patch_drawio.py` verbatim AST (28 primitives, `math_label`), CLI, raw XML | `references/drawio-kit-api.md` |
| De-dogmatized 7-axis Critic rubric, scale & anti-SaaS vetoes, tile pass, Exact Replica Diff | `references/visual-critic-harness.md` |
