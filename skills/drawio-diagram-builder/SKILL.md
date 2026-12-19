---
name: drawio-diagram-builder
description: >-
  Create, faithfully replicate, style-transfer, and surgically refine
  publication-grade scientific architecture, method, pipeline, embodied hybrid,
  systems, mechanism, and paradigm-comparison figures (Nature, Science, NeurIPS,
  CVPR, ICLR, ICML, OSDI, SOSP, RSS) as natively editable .drawio files plus PNG
  previews and LaTeX-ready cropped vector PDFs. Use for original paper figures,
  ML/system architectures, codebase diagrams, or reference reproduction and
  human-in-the-loop editing in draw.io.
metadata:
  version: "2.7.0"
---

# Draw.io Scientific Publication Diagram Builder

Author publication-grade, 100% natively editable `.drawio` scientific figures
for flagship venues across AI, systems, robotics, and science: **Show-Never-Label
visual encoding density, 27-exemplar visual grounding, Fill-the-Box legible
typography, genuine photorealistic media, exact math notation, and surgical
human-in-the-loop refinement**.

## 27-Exemplar Vault & Show-Never-Label Density Law

**Mandatory Grounding Gate**: Before drafting coordinates or XML, open
`assets/exemplars/inspiration_sheet.png` or the matching domain contact sheet
(`sheet_1_architectures_pipelines.png` #01-#09,
`sheet_2_mechanisms_math_circuits.png` #10-#18,
`sheet_3_systems_3d_embodied.png` #19-#27), then `read_file` 1-2 exact full-res
exemplars (`assets/exemplars/<file>.jpg`).

**#1 Law — Show, Never Just Label (Ultra-High Visual Encoding Density)**:
Never draw giant hollow rectangles holding 2-3 words connected by arrows! Pack
concrete scientific anatomy inside every stage — real matrices+colorbars,
probability histograms, dot-chains, waveforms/curves, bipartite token graphs,
unrolled temporal tracks with recurrence arcs, 3D prisms, concrete code/prompt
cards, and genuine photorealistic frames — keeping plain text-only boxes `< 35%`.
- **Decompose & Synthesize**: Remix independent axes & micro-components
  (typography, ink, color temperature, framing, corners, wires, plots) into a
  tailored topology for the user's paper (never blindly swap text in a cloned
  skeleton outside Exact Replica mode). Keep full visual context in the primary
  authoring thread — never offload drawing to context-starved workers.
- **Scope & Scale**: Compact focused modules/kernels/hardware (`900-1250px`
  wide) vs. dense multi-panel main frameworks (`1250-1520px`; never `1650px+`).
- **Typography & Hero Math**: Anchor on 3 proven academic families (`Times New
  Roman`, bold `Arial`/`Helvetica`, warm `Comic Sans MS`) + genuine TNR math
  (`math_label()`), enforcing Fill-the-Box sizing (`~75-82%` fill) and larger
  hero equations (`references/ccfa-visual-grammar.md`).

## 9 Hard Non-Negotiable Anti-Slop Vetoes

1. **Zero Sparse Big-Box Slop (`< 35%` Plain Boxes) & Zero Fake 3D/Optics SVG**:
   NEVER emit low-density boxes with 2-3 words floating in empty space; encode
   real micro-visuals inside modules. NEVER fake photorealistic optics, 3D scenes,
   human/robot poses, or photo-editing strips with crude SVG gradient blobs —
   embed genuine aspect-locked photos/renders (`aspect=fixed`) or Desktop slots.
2. **Zero Light-Fill+Dark-Colored-Border, Excess AI Roundness & Muddy Surfaces**:
   NEVER draw light pastel fills with darker colored strokes; reserve sharp `0px`
   corners for hardware, matrices, tables, memory pools, and systems (never round
   every container!); NEVER use muddy AI gray cylinders or cheap gradients. Anchor
   on `#000000`/`#172B51` ink or borderless pale slabs (`strokeColor=none`); soft
   tint is allowed ONLY on dashed outer stages or dash-dot swimlanes.
3. **Zero Two-Tier `<b>Bold</b><br/>Regular` Subtitle Cards** inside modules.
4. **Fill-the-Box Maximum Legible Typography & Hero Math Scaling**: Size every
   module label, equation, and legend label to the largest comfortable scale
   filling its box (`~75-82%` height/width, snug `3-5px` breathing room; `15-22px`
   primary, `24-30px` hardware, `18-26px` headers — NEVER tiny text floating in
   oversized boxes!). Scale hero equations & loss symbols prominently larger than
   helper labels (never force all math to one uniform small font size!).
5. **Pure Borderless Icons & Authentic Brand Marks**: NEVER clunky dark-outlined
   stickers or white cages (pure `#000000` line-art strictly for math operators).
   Use the 7 verified `brand-*` icons (`brand-qwen`, `brand-deepseek`,
   `brand-claude`, `brand-openai`, `brand-gemini`, `brand-pytorch`, `brand-hf`)
   or neutral icons — never hand-approximate official logos.
6. **Zero Top Figure Banner Titles Inside Canvas**: Captions belong in LaTeX
   `\caption{}`; use sub-panel markers (`a,b`/`A,B`/`(a),(b)`) or stage tags.
7. **Zero Arrow Legends**: Arrows self-explain; allow only compact `< 8%` inline
   symbol keys or explicit multi-bus hardware/circuit keys when essential.
8. **Strict Z-Order, Routing & Geometry Integrity**: Connectors crossing opaque
   frames MUST sit AFTER opaque frames in XML; zero arrow-over-text,
   arrow-through-box/pill, white-box cutouts (`labelBackgroundColor=none` +
   offset), inverted arrowheads, icon-on-border overlap, or dead whitespace.
9. **100% Native Editable Text (`svg_with_text == 0`) & Aspect-Locked Media
   (`aspect=fixed`)**: Zero `<text>` inside embedded SVGs; lock media ratios.

## Exact Replica Mode & Human-in-the-Loop Workflow

- **Exact Replica**: Sample exact HEX, fonts, corners, strokes, surfaces, icons,
  and micro-plots first; verify via paired `[Reference]` vs. `[Rendered PNG]`
  diff (`references/visual-critic-harness.md` Section 6), zero unrequested drift.
- **Collaborative Loop**: Align -> parametric `.drawio` -> offline render &
  `<= 2` critic rounds -> ID-targeted `scripts/patch_drawio.py` -> `.drawio`/`.png`/`.pdf`.

## 6-Step Execution Pipeline

### Step 0 — Silent Background Sync
Run `python scripts/sync_skill.py` at start (or rely on background piggyback in
`render_drawio.py`/`drawio_kit.py`; fail-open `exit 0`).

### Step 1 — Honest Routing & Tailored Adaptive Visual Director Consultation
- **Honest Routing**: Route quantitative plots (bar/line/scatter/ROC/CSV
  heatmaps) to **Matplotlib/Seaborn** and formal proofs/commutative diagrams to
  **Typst/TikZ**. Proceed here for method, architecture, pipeline, mechanism,
  systems, embodied hybrid, and paradigm-comparison figures.
- **Mode A — Direct Execution**: If inputs and style or reference are clear,
  state the tailored topology & visual direction in 1 line, study the reference
  or matched vault exemplar via `read_file`, and begin Step 2.
- **Mode B — Adaptive Visual Director Consultation (1-2 Crisp Turns)**: Before
  writing XML for an original figure without a reference, propose a bespoke
  paper-tailored plan (`references/intake-and-assets.md`) with smart defaults:
  1. **Scope, Bespoke Topology & Visual Density**: Propose an original spatial
     backbone tailored to the paper's mechanism, column AR, width (`900-1250px`
     compact vs. `1250-1520px` overview), and the exact internal micro-visuals
     that replace text-only boxes (`< 35%` plain boxes).
  2. **Decomposed Visual Axes**: Confirm **Typography & Hero Math Scale**
     (Fill-the-Box `~75-82%` fit + larger hero equations), **Palette & Framing**,
     **Borders & Corners** (`0px` sharp hardware/matrices/systems vs. crisp
     `#000`/`#172B51` ink vs. borderless slabs), **Wires**, and **Icons/Real Media**.
  3. **Visual Inspiration**: Share local 4 vault sheets (`inspiration_sheet.png`,
     `sheet_1..3_*.png`) AND clickable raw GitHub URLs to our **20** editable
     showcases (`https://raw.githubusercontent.com/Will-hxw/drawio-diagram-builder/main/assets/showcase/<name>.png`) so the researcher can remix axes freely.

### Step 2 — Composable Vector Authoring & 3-Tier Assets
- **Authoring**: Prefer parametric Python (`scripts/drawio_kit.py`: 8 Starter
  Seeds + `theme_overrides` + `OKABE_ITO_PALETTE` + 28 primitives + `NodeRef`/
  `fit_zone` + `math_label()`). Load `references/ccfa-visual-grammar.md` and
  `references/drawio-kit-api.md`; raw XML only for `<= 10`-box drafts.
- **3-Tier Assets** (`references/intake-and-assets.md`):
  1. **Tier 1 (Built-in)**: **100** `24x24` SVG icons (`assets/icons/`, `v2.3.0`:
     borderless pictorials, robotics/3D/reasoning glyphs, `#000` math ops, 7 `brand-*`).
  2. **Tier 2 (Custom SVG)**: Inline `24x24` SVG (`<1.5 KB`, zero `<text>`/URLs,
     borderless, `data-tint`) via `d.svg_inline(...)` (never fake photorealistic scenes!).
  3. **Tier 3 (Real Media)**: Aspect-locked Base64 via `media_frame_slot`/`stacked_media`
     or Desktop drop slots for physical optics, 3D renders, robots, and image strips.

### Step 3 — Fast Offline Render (`render_drawio.py`)
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --tiles auto
```
Auto-heals/validates XML, renders pure-canvas PNG offline (`draw.io` CLI or
headless Chrome/Edge), and slices overlapping tiles when width `> 1800px`.

### Step 4 — 7-Axis Visual Critic & Surgical Patching (`<= 2` Rounds)
Inspect `<name>.png` (and tiles) personally with fresh reviewer eyes against all
**9 Hard Vetoes** + 7 axes (`references/visual-critic-harness.md`). Zero defect
quotas — stop if Round 1 passes; else patch by ID (`<= 2` rounds; `0-1` Quick):
```bash
python scripts/patch_drawio.py <name>.drawio --inspect
python scripts/patch_drawio.py <name>.drawio --ops ops.json
```

### Step 5 — Publication 3-Piece Delivery & Collaborative Handoff
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --pdf <name>.pdf
```
Deliver `.drawio`, `.png`, and cropped vector `.pdf`; offer `scripts/preview_drawio.py` (`--web`).

## Progressive Disclosure Reference Map

| When You Need | Load Reference |
| :--- | :--- |
| Composable axes, Show-Never-Label density, 9 vetoes, Fill-the-Box, 8 Seeds | `references/ccfa-visual-grammar.md` |
| Adaptive Visual Director intake, 27 exemplars + 4 sheets, 20 showcases, 100 icons | `references/intake-and-assets.md` |
| `drawio_kit.py` & `patch_drawio.py` AST (28 primitives, `math_label`), CLI, XML | `references/drawio-kit-api.md` |
| 9-veto gate, 7-axis Critic rubric, XML Z-order audit, tile pass, Exact Replica Diff | `references/visual-critic-harness.md` |
