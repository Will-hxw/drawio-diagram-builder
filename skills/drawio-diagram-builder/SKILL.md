---
name: drawio-diagram-builder
description: >-
  Design original, high-density publication-grade scientific figures (Nature,
  Science, NeurIPS, CVPR, ICLR, ICML, OSDI, SOSP, ISCA, RSS) as natively
  editable .drawio files plus 2x PNG previews and cropped LaTeX vector PDFs.
  Supports original creation from papers/math/code/media, style transfer, exact
  reference reproduction, and surgical human-in-the-loop editing in draw.io.
metadata:
  version: "2.9.0"
---

# Draw.io Scientific Publication Diagram Builder

Act as a **Scientific Visual Director & Vector Architect**. Turn manuscripts,
equations, codebases, and experimental media into **100% natively editable
`.drawio` figures** with **authentic visual diversity, ultra-high visual
encoding density, Fill-the-Box typography, genuine media, and fast surgical
self-auditing** — NEVER rigid template clones or sparse text-box flowcharts.

## Core Philosophy: Divergent Taste, Original Creation & High Density

1. **Study Divergently Before Planning (Never Clone One Skeleton)**:
   Open `assets/exemplars/inspiration_sheet.png` or the domain contact sheet
   (`sheet_1_architectures_pipelines.png` #01-#09,
   `sheet_2_mechanisms_math_circuits.png` #10-#18,
   `sheet_3_systems_3d_embodied.png` #19-#27) and `read_file` **2-3 contrasting
   full-res exemplars** (`assets/exemplars/<file>.jpg`). Study how different
   papers vary **macro topology, typography, surface texture, borders, corners,
   arrows, and inner micro-components** — then invent a **bespoke original
   figure** tailored to the user's paper (reserve 1:1 skeleton copying strictly
   for explicit Exact Replica mode). Keep full visual context in the primary
   authoring thread; never offload drawing to context-starved workers.
2. **#1 Law — Visual Graphics First, Never Box-Walls (`< 35%` Plain Boxes)**:
   A figure's essence is **VISUAL GRAPHICS**, never a wall of rectangles packed
   with text! Ban BOTH hollow sparse boxes AND "fake density" nested rectangles
   stuffed with prose specs. Encode mechanism directly via
   `references/component-design-vocabulary.md`: 3D stacks, trapezoids, matrices,
   histograms, Gantt timelines, circular rings, waveforms/curves, bipartite
   graphs, recurrence arcs, physical silicon/robot graphics, and real photos.
3. **Never Be Monotonous (Divergent Component & Surface Variety)**:
   One scientific concept has 4-6 distinct ways to be drawn (e.g., a Router can
   be a thresholded bar histogram, Voronoi k-means partition, switch gate, or
   binary mask strip; a surface can be pure `#FFFFFF` with dashed rules,
   borderless gray slabs, 45-deg hatching, alternating tonal bands, radial glow,
   sunlit-amber zoom cards, matte Bento, or sharp `0px` deep-navy hardware).
   Choose deliberately per component to fit the manuscript's exact narrative.

## 9 Hard Non-Negotiable Anti-Slop Vetoes

1. **Zero Box-Wall Prose Slop (`< 35%` Plain Boxes) & Zero Fake 3D/Optics SVG**:
   Ban BOTH sparse empty boxes AND nested walls of rectangles packed with text!
   Use authentic graphical encodings + concise `1-4` word labels; embed real
   aspect-locked studio photos/renders (`aspect=fixed`) or Desktop drop slots
   for physical optics, 3D scenes, human/robot poses, or photo strips.
2. **Zero AI Pastel-Fill+Dark-Colored-Border Boxes, Excess Roundness & Muddy Surfaces**:
   NEVER draw light pastel fill + darker colored stroke; keep strict `0px` sharp
   corners on hardware, matrices, tables, memory pools, and systems (never round
   every container!); ZERO muddy gray cylinders or cheap gradients. Anchor on
   `#000000`/`#172B51` ink or borderless slabs (`strokeColor=none`); soft tint
   is allowed ONLY on dashed outer stages or tricolor dash-dot swimlanes.
3. **Zero Two-Tier `<b>Bold</b><br/>Regular` Subtitle Cards & Zero AI Middle-Dot (`·`) Joining**:
   NEVER stack a bold title over regular prose/spec lines inside a box, and NEVER
   join phrases with AI middle-dots (`A · B · C`, `&middot;`, `•`) anywhere in a
   figure! Keep labels single-tier, concise, and mathematically pure.
4. **Fill-the-Box Maximum Legible Typography & Hero Math Scaling**:
   Compact canvas (`900-1250px` focused, `1250-1520px` overview; never `1650px+`).
   Fill `~75-82%` of box height/width (`3-5px` snug margin; `15-22px` primary,
   `24-30px` hardware, `18-26px` headers). Render math in `Times New Roman`
   (`math_label()`), scaling hero equations prominently larger than helper notes.
5. **Pure Borderless Icons & Authentic Brand Marks**:
   No dark-outlined cartoon stickers or white cages (`#000` line-art strictly
   for math operators). Use verified `brand-*` logos (`brand-qwen`,
   `brand-deepseek`, `brand-claude`, `brand-openai`, `brand-gemini`,
   `brand-pytorch`, `brand-hf`) or neutral icons — never hand-approximate logos.
6. **Zero Top Figure Banner Titles Inside Canvas**: Use LaTeX `\caption{}`;
   keep only concise panel markers (`a,b` / `A,B` / `(a),(b)`) or stage tags.
7. **Zero Generic Arrow Legends**: Arrows self-explain; allow only `< 8%`
   inline symbol keys or explicit multi-bus hardware/circuit keys when needed.
8. **Zero Visual Collisions, Edge-Grazing Arrows, Z-Order Occlusion & Broken Math**:
   Never let slabs overlap stage headers or obscure edges (place crossing edges
   AFTER opaque frames in XML); keep `>= 14px` clearance so arrows NEVER graze
   box borders; zero arrow-over-text, inverted arrowheads, white-box edge
   cutouts (`labelBackgroundColor=none` + offset), clipped text, icon clashes,
   or clipped HTML `&radic;` radicals (prefer verified stacked `math_label()`).
9. **100% Native Editable Text (`svg_with_text == 0`) & Aspect-Locked Media**:
   Zero `<text>` inside embedded SVGs; lock media aspect ratios (`aspect=fixed`).

## 6-Step Execution Pipeline

### Step 0 — Silent Background Sync
Run `python scripts/sync_skill.py` at start (or rely on background piggyback in
`render_drawio.py`/`drawio_kit.py`; fail-open `exit 0`).

### Step 1 — Input Triage & Multi-Granular Visual Director Consultation
- **Honest Routing**: Route quantitative data plots (bar/line/scatter/ROC/CSV)
  to **Matplotlib/Seaborn** and formal proofs/commutative diagrams to
  **Typst/TikZ**. Proceed here for method, architecture, pipeline, mechanism,
  systems, hardware, embodied hybrid, and paradigm-comparison figures.
- **Input & Asset Triage**: Inventory user inputs — paper/LaTeX, math, code,
  raw ideas, experimental photos/renders, custom icons, or optional reference.
- **Mode A — Direct Execution**: If inputs and style or reference are clear,
  state your tailored topology & component design plan in 1-2 lines, study the
  reference or 2 contrasting vault exemplars via `read_file`, and begin Step 2.
- **Mode B — Collaborative Design Blueprint (1-2 Crisp Turns)**: Before writing
  XML for an original figure without a reference, propose smart, paper-specific
  defaults (`references/intake-and-assets.md`) covering:
  1. **Original Topology & Canvas Scope** (`900-1250px` vs. `1250-1520px`, AR).
  2. **Style & Surface Variety**: Typography (`Times New Roman`, bold `Arial`,
     or warm `Comic Sans MS`), color mood, surface texture, border/corner mix,
     and arrow grammar.
  3. **Component-Level Visual Encodings**: Explicitly state *how* each key
     module will be visually drawn (`references/component-design-vocabulary.md`)
     plus icons and real media to embed.
  4. **Visual Inspiration**: Share local 4 vault sheets (`inspiration_sheet.png`,
     `sheet_1..3_*.png`) AND 2-3 clickable raw GitHub showcase URLs
     (`https://raw.githubusercontent.com/Will-hxw/drawio-diagram-builder/main/assets/showcase/<name>.png`) so the researcher can customize any detail before authoring.

### Step 2 — Parametric Vector Authoring & 3-Tier Assets
- **Authoring**: Prefer parametric Python (`scripts/drawio_kit.py`: 8 Starter
  Seeds + `theme_overrides` + `OKABE_ITO_PALETTE` + 28 primitives + `NodeRef`/
  `fit_zone` + `math_label()`). Raw XML only for `<= 10`-box drafts.
- **3-Tier Assets** (`references/intake-and-assets.md`):
  1. **Tier 1**: **100** borderless/pure-ink/brand `24x24` SVGs (`assets/icons/`).
  2. **Tier 2**: Inline `24x24` SVG (`<1.5 KB`, zero `<text>`/URLs, borderless)
     via `d.svg_inline(...)` (never fake photorealistic scenes!).
  3. **Tier 3**: Aspect-locked real media (`media_frame_slot`/`stacked_media`)
     or clean Desktop drop slots.

### Step 3 — Fast Offline 2x Render (`render_drawio.py`)
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --scale 2 --tiles auto
```

### Step 4 — Fast, Zero-Bloat Two-Pass Self-Audit (`<= 2` Surgical Rounds)
Inspect `<name>.png` (and tiles) personally (`references/visual-critic-harness.md`)
without bloated JSON theater:
- **Pass 1 (Global, 5s)**: Verify high density (`< 35%` plain boxes), visual
  variety (non-stereotyped palette/surfaces), Fill-the-Box typography, hero
  math scale, zero AI borders/excess roundness, zero top banner/arrow legend.
- **Pass 2 (Micro-Bug Sweep, 10s)**: Hunt the 6 fatal bugs — header/slab
  Z-order occlusion, arrow-over-text / arrow-through-box, wrong causal
  arrowhead, clipped/wrapped text, icon-on-border / white cutout, SVG `<text>`
  or distorted media. If clean -> **STOP & SHIP**. Else patch by ID (`<= 2` rounds):
```bash
python scripts/patch_drawio.py <name>.drawio --inspect
python scripts/patch_drawio.py <name>.drawio --ops ops.json
```

### Step 5 — Publication 3-Piece Delivery & Iterative Handoff
```bash
python scripts/render_drawio.py <name>.drawio --out <name>.png --pdf <name>.pdf
```
Deliver `.drawio`, `.png`, and cropped vector `.pdf`; support subsequent
human-in-the-loop edits via `patch_drawio.py` or `scripts/preview_drawio.py`.

## Progressive Disclosure Reference Map

| When You Need | Load Reference |
| :--- | :--- |
| **Divergent component encodings (12 concepts x 4-6 styles)** | `references/component-design-vocabulary.md` |
| Composable visual axes, surface variety, 9 vetoes, 8 Starter Seeds | `references/ccfa-visual-grammar.md` |
| Input triage, blueprint consultation, 27 exemplars, 22 showcases, 100 icons | `references/intake-and-assets.md` |
| `drawio_kit.py` & `patch_drawio.py` API (28 primitives, `math_label`), CLI | `references/drawio-kit-api.md` |
| Fast two-pass visual self-audit, 6 fatal micro-bugs & Exact Replica Diff | `references/visual-critic-harness.md` |
