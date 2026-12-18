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

- **Canvas Breathing Space & Color Strategy**: Keep `52-80%` crisp white or
  warm-paper ground (never choked 5-color candy soup). Match palette to the
  claim — low-saturation Morandi, monochrome + single focal accent, dual-hue
  narrative, soft fade-to-white gradients, vivid focal fills on pale slabs, or
  Okabe-Ito color-blind-safe encoding.
- **Typography & Natural Weight Hierarchy**: Choose the paper's voice — full
  serif (`Times New Roman`), serif headers + clean sans body, humanist sans,
  warm narrative, or monospace tech accents. Use natural Regular-vs-Bold
  contrast (never shouting all-bold everywhere) and render all math in genuine
  `Times New Roman` (`math_label()`).
- **Stroke, Surface, Corner & Framing Grammar**: Never force heavy `1.8px #000`
  cages or generic dashed boxes on every diagram. Mix delicate `1.0-1.3px`
  tinted borders, hairline academic ink, borderless fade-to-white gradients, and
  subtle soft card elevation; choose `0px` sharp, clean uniform `6-10px`
  geometric rounding, or deliberate `sharp`/`apple`/`pill` hierarchy; frame with
  open whitespace, vertical `divider_line`s, pale slabs, `pill_banner`s,
  top-level `left_bar` serif headers, or colored dash-dot swimlanes.
- **High-Density Scientific Encodings (`< 45%` Plain Boxes)**: Replace empty
  text rectangles with real encodings — similarity/mask matrices, inline
  sparkplots, trajectory chains, 3D cuboids/cylinders/prisms, bowtie adapters,
  chevrons, similarity graphs, coding trees, Paged KV grids, or real media.
- **Open Inspiration Anchors**: Treat the 6 built-in exemplars + 2x3
  `inspiration_sheet.png` in `assets/exemplars/` and the 8 Starter Seeds in
  `drawio_kit.py` strictly as composable starting points, never closed skins.
  When no user reference is supplied, inspect the closest exemplar via
  `read_file` before writing coordinates.
- **Universal Anti-Slop Invariants**: Zero two-tier SaaS subtitle cards inside
  modules; zero figure-level top banner titles; zero arrow legends; zero
  white-box edge-label cutouts (`labelBackgroundColor=none` + offset); zero
  arrow-over-text or arrow-through-box/pill; zero inverted causal arrows;
  direct-mounted duotone icons (no white-circle cages); compact `< 8%`
  symbol-only keys only when non-obvious shapes/textures/glyphs truly need them.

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
  1. Propose a tailored visual direction grounded in the paper's core claim and
     information density.
  2. **Openly expose visual inspiration**: share clickable local paths
     (`assets/exemplars/inspiration_sheet.png` + individual exemplars) AND
     public GitHub preview URLs
     (`https://github.com/Will-hxw/drawio-diagram-builder/blob/main/assets/showcase/<name>.png`)
     so the researcher can visually compare contrasting styles, freely mix axes,
     or send their own favorite paper figure.
  3. Align concisely on high-leverage craft choices (with concrete defaults):
     topology & narrative flow, palette & whitespace mood, typography &
     panel-label convention (`a,b` / `A,B` / `(a),(b)`), border/corner/arrow
     style, component visual encodings, and optional paper-wide style lock
     (`Fig. 1-N`).

### Step 2 — Composable Vector Authoring & 3-Tier Assets
- **Authoring Path**: Prefer a parametric Python script with
  `scripts/drawio_kit.py` (8 open Starter Seeds + `theme_overrides` +
  `OKABE_ITO_PALETTE` + 28 scientific primitives + `NodeRef`/`fit_zone` +
  `math_label()` -> 100% native `.drawio`). Load
  `references/ccfa-visual-grammar.md` and `references/drawio-kit-api.md`. Use
  raw XML only for tiny `<= 10`-box drafts, and `scripts/patch_drawio.py` for
  targeted edits.
- **3-Tier Assets** (`references/intake-and-assets.md`):
  1. **Tier 1 (Built-in)**: 80 duotone 24x24 SVG icons in `assets/icons/`.
  2. **Tier 2 (Custom Vector)**: Inline 24x24 SVG (`<1.5 KB`, zero `<text>`/URLs,
     `data-tint`) via `d.svg_inline(...)`.
  3. **Tier 3 (Real Media / Slots)**: Aspect-locked Base64 PNG/JPG/SVG via
     `media_frame_slot` / `stacked_media`, or clean Desktop-ready placeholders.
     Never fake real scenes or robots from plain boxes.

### Step 3 — Fast Offline Render (`render_drawio.py`)
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --tiles auto
```
Auto-heals/validates XML, renders pure-canvas PNG offline (`draw.io` CLI or
headless Chrome/Edge), and slices overlapping tiles when width `> 1800px`.

### Step 4 — De-Dogmatized 7-Axis Visual Critic & Surgical Patching (<= 2 Rounds)
1. Inspect `<name>.png` (and tiles on wide figures) with fresh reviewer eyes
   (prefer a subagent) using `references/visual-critic-harness.md`. Enforce
   genuine universal vetoes while respecting intentional restraint (delicate
   tinted strokes, Morandi minimalism, uniform `6-10px` corners, soft elevation,
   Regular-vs-Bold contrast, compact `<8%` symbol keys).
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
| Composable design axes, first-principles taste, 8 Starter Seeds, `theme_overrides` | `references/ccfa-visual-grammar.md` |
| Interactive Visual Director intake, 6 exemplars + contact sheet, all 80 icon IDs, Tier-2/3 assets | `references/intake-and-assets.md` |
| `drawio_kit.py` & `patch_drawio.py` verbatim AST (28 primitives, `math_label`), CLI, raw XML | `references/drawio-kit-api.md` |
| De-dogmatized 7-axis Critic rubric, universal vetoes, tile pass, Exact Replica Diff | `references/visual-critic-harness.md` |
