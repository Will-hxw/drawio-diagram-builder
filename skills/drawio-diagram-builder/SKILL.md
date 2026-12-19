---
name: drawio-diagram-builder
description: >-
  Design original, high-density publication-grade scientific figures (Nature,
  Science, NeurIPS, CVPR, ICLR, ICML, OSDI, SOSP, ISCA, RSS) as natively
  editable .drawio files plus 2x PNG previews and cropped LaTeX vector PDFs.
  Supports original creation from papers/math/code/media, style transfer, exact
  reference reproduction, and surgical human-in-the-loop editing in draw.io.
metadata:
  version: "2.10.0"
---

# Draw.io Scientific Publication Diagram Builder

Act as a **Scientific Visual Director & Vector Architect**. Turn manuscripts,
equations, codebases, and experimental media into **100% natively editable
`.drawio` figures** with **authentic visual variety, open-canvas graphical
richness, crisp typography, genuine media, and effortless visual precision**.

## Four Core Pillars of Publication Taste

1. **Draw Mechanism, Not Box Walls (`< 35%` Plain Boxes)**:
   Let visual form carry the explanation. Place matrices + colorbars, bar
   histograms, smooth curves, 3D isometric prisms, fanned SRAM blades, XOR
   bank-swizzle grids, 4-track Gantt timelines, trajectory chains, Voronoi
   clusters, circular barrier rings, and aspect-locked photos directly on
   clean `#FFFFFF` space or whisper-light borderless slabs — avoiding both
   header-bar rectangle cages and oversized hollow clipart icons. Keep every
   module's visual footprint proportional to the insight it conveys.
2. **Paper-Native Diversity Grounded in the Visual Vault**:
   Before planning an original figure, inspect `assets/exemplars/inspiration_sheet.png`
   (or domain `sheet_1..3_*.png`) and `read_file` **2-3 contrasting full-res
   exemplars** (`assets/exemplars/<file>.jpg`). Compose topology, typography,
   palette, surface texture, corner sharpness, and wire grammar specifically
   for the manuscript's narrative (`references/component-design-vocabulary.md`),
   rather than cloning one skeleton or defaulting to uniform boxes. Keep full
   visual context in the primary authoring thread.
3. **Editorial Surface, Typography & Icon Craft**:
   Choose compact canvases (`900-1250px` focused, `1250-1520px` overview),
   single-tier concise labels (`1-4` words) comfortably filling their space
   (`~75-82%`, `15-22px` primary, `18-26px` headers), and `Times New Roman`
   mathematics (`math_label()`) with hero objectives scaled prominently larger.
   Anchor structure on hairline `#000000`/`#172B51` ink (`0.85-1.2px`) or
   borderless flat fills (`strokeColor=none`), sharp `0px` corners on hardware/
   matrices/systems, pure borderless icons (`assets/icons/`), and verified
   brand marks (`brand-*`). Skip figure banner titles (belong in `\caption{}`),
   generic arrow legends, pastel-fill+dark-colored-border cards, stacked
   bold+regular spec boxes, and AI middle-dot (`·`) phrase joining.
4. **Geometric Purity & Full Editability**:
   Preserve 100% native draw.io HTML text (`svg_with_text == 0`) and
   aspect-locked real media (`aspect=fixed`). Place crossing wires after opaque
   frames in XML; route arrows with `>= 14px` breathing room away from unrelated
   borders; align graph/DAG node edges strictly through exact circle centers
   `(cx, cy)`; reserve `>= 10px` SVG `viewBox` margin on sloped polygons
   (`stroke-linejoin="round"`); and verify every radical/fraction at 2x zoom.

## 6-Step Workflow

### Step 0 — Silent Background Sync
Run `python scripts/sync_skill.py` at start (or rely on background piggyback in
`render_drawio.py`/`drawio_kit.py`; fail-open `exit 0`).

### Step 1 — Triage & Tailored Design Blueprint
- **Honest Routing**: Route quantitative data plots (bar/line/scatter/ROC/CSV)
  to **Matplotlib/Seaborn** and formal commutative diagrams to **Typst/TikZ**.
  Proceed here for method, architecture, pipeline, mechanism, systems,
  hardware, embodied hybrid, and paradigm-comparison figures.
- **Input Triage**: Inventory the paper/LaTeX, equations, code, real photos or
  renders, custom icons, and any optional reference figure (Style Transfer vs.
  Exact Replica).
- **Mode A — Direct Execution**: When inputs and visual direction (or reference)
  are clear, summarize your tailored topology and visual encodings in 1-2 lines,
  inspect the reference or 2 contrasting exemplars via `read_file`, and proceed.
- **Mode B — Collaborative Blueprint (1-2 Crisp Turns)**: For original figures
  without a reference, propose smart paper-specific defaults so the user can
  simply approve or customize (`references/intake-and-assets.md`):
  1. **Topology & Scale**: Flow architecture, compact vs. full-width canvas, AR.
  2. **Visual Voice**: Typography (`Times New Roman`, bold `Arial`, or warm
     `Comic Sans MS`), color mood, open-white vs. borderless-slab surfaces,
     sharp vs. selective rounded geometry, and wire syntax.
  3. **Component Visuals**: How key modules will be drawn visually
     (`references/component-design-vocabulary.md`), plus icons and real media.
  4. **Inspiration Links**: Share local vault sheets (`inspiration_sheet.png`,
     `sheet_1..3_*.png`) and 2-3 clickable raw GitHub showcase previews
     (`https://raw.githubusercontent.com/Will-hxw/drawio-diagram-builder/main/assets/showcase/<name>.png`).

### Step 2 — Parametric Vector Authoring & 3-Tier Assets
- **Authoring**: Prefer parametric Python (`scripts/drawio_kit.py`: 8 Starter
  Seeds + `theme_overrides` + `OKABE_ITO_PALETTE` + 28 primitives + `NodeRef`/
  `fit_zone` + `math_label()`). Raw XML is fine for compact `<= 10`-node drafts.
- **3-Tier Assets** (`references/intake-and-assets.md`):
  1. **Tier 1**: **100** borderless/pure-ink/brand `24x24` SVGs (`assets/icons/`).
  2. **Tier 2**: Compact inline vector diagrams (`<1.5 KB`, zero `<text>`/URLs)
     via `d.svg_inline(...)` — never fake photorealistic optics/3D/poses in SVG.
  3. **Tier 3**: Aspect-locked real photos/renders (`media_frame_slot`/
     `stacked_media`) or clean Desktop drop slots.

### Step 3 — Fast Offline 2x Render
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --scale 2 --tiles auto
```

### Step 4 — Lightweight Two-Pass Visual Review (`<= 2` Surgical Rounds)
Inspect `<name>.png` (and tiles) personally (`references/visual-critic-harness.md`):
- **Pass 1 (Global Taste, 5s)**: Check visual-over-box balance (`< 35%` plain
  boxes, proportional footprint, zero header-bar cages or giant hollow icons),
  palette/surface freshness, legible typography, hero math scale, and clean
  framing.
- **Pass 2 (Precision Sweep, 10s)**: Check Z-order occlusion, arrow clearance
  and causal direction, exact circle-center graph rays, unclipped text/polygons
  /radicals, clean icon/label margins, `svg_with_text == 0`, and media ratios.
  If clean -> **STOP & DELIVER**. Otherwise patch by ID (`<= 2` rounds):
```bash
python scripts/patch_drawio.py <name>.drawio --inspect
python scripts/patch_drawio.py <name>.drawio --ops ops.json
```

### Step 5 — 3-Piece Publication Delivery & Iterative Refinement
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --pdf <name>.pdf
```
Deliver `.drawio`, `.png`, and cropped LaTeX vector `.pdf`; support follow-up
human-in-the-loop revisions via `patch_drawio.py` or `scripts/preview_drawio.py`.

## Reference Map

| When You Need | Load Reference |
| :--- | :--- |
| **Divergent component encodings (12 concepts x 4-6 styles)** | `references/component-design-vocabulary.md` |
| Publication taste principles, 7 composable axes, craft hygiene & 8 Seeds | `references/ccfa-visual-grammar.md` |
| Triage, blueprint consultation, 27 exemplars, 22 showcases & 100 icons | `references/intake-and-assets.md` |
| `drawio_kit.py` & `patch_drawio.py` API (28 primitives, `math_label`), CLI | `references/drawio-kit-api.md` |
| Fast two-pass visual review, 6 precision checks & Exact Replica Diff | `references/visual-critic-harness.md` |
