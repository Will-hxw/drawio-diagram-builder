# Composable Publication Aesthetics & Scientific Visual Grammar

Publication aesthetics across *Nature*, *Science*, NeurIPS, CVPR, ICLR, ICML,
ACL, OSDI/SOSP, ISCA/MICRO, and RSS **never collapse into a fixed number of
rigid presets** (not 5, not 6, not 10). Flagship figures are composed freely
across **independent visual design axes** and **ultra-high visual encoding
density** so every pixel carries authentic scientific structure.

---

## 1. First-Principles Foundation (*Nature Methods*, Show-Never-Label & Fill-the-Box)

Every publication-grade scientific figure obeys five discipline-agnostic laws:

1. **Visual Graphics First — True Graphical Density, NEVER Box-Wall Prose Slop (#1 Law)**:
   A scientific figure is a **GRAPHIC**, not a wall of nested rectangles packed
   with prose explanations! Ban **both** extremes of AI slop:
   - *Sparse Empty Boxes*: giant rectangles holding 2-3 words linked by arrows.
   - *Fake-Density Box Walls*: dozens of nested sharp rectangles stuffed with
     `Bold Title + regular spec list` prose and AI middle-dots (`A · B · C`).
   Instead, convey rich scientific information **visually**: 3D silicon/memory
   stacks, staggered Gantt execution timelines, circular state rings, similarity
   matrices + colorbars, probability bar histograms, dot-chains, waveforms &
   curves, bipartite token graphs, trapezoids, bowties, pure-ink math operators,
   and genuine aspect-locked photos/renders — keeping plain rectangular text
   boxes strictly **`< 35%`** of visual elements, with concise `1-4` word
   single-tier labels!
2. **Salience Matches Relevance & Gestalt Before Cages (Bang Wong, *Nature Methods*)**:
   Visual weight (contrast, saturation, stroke thickness, spatial isolation) must
   track scientific importance. Establish hierarchy through alignment, proximity,
   vertical dashed open-canvas dividers, and borderless pale slabs (`V > 0.94`,
   `strokeColor=none`) before reaching for nested frames. Maintain `52-76%` clean
   canvas ground so a reviewer grasps the macro backbone in `< 5s`.
3. **Color Restraint & Double Encoding**: Limit semantic hue families to 2-4
   roles (or monochrome + 1 focal spotlight). Never rely on red-vs-green alone —
   pair hue with stroke pattern (solid vs. dashed), silhouette, or luminance;
   import `OKABE_ITO_PALETTE` whenever strict color-blind safety is required.
4. **Fill-the-Box Maximum Legible Typography & Hero Math Scaling Law**:
   - **Scope-Matched Canvas & Column Budgets**: Not every figure is a 100-box
     teaser — many iconic papers rely on compact single-column or half-page
     module, kernel, or hardware figures (`#12`, `#14`, `#25`, `#26`, `#27`).
     Anchor layout to journal column budgets (`Nature/IEEE` 1-col `89 mm` ->
     `AR 0.85-1.25`; 1.5-col `120-136 mm` -> `AR 1.40-1.75`; 2-col `182-184 mm`
     -> `AR 1.80-2.55`; never `> 3.2` ant-text strips) and venue panel markers
     (`Nature` lowercase bold `a, b`; `Science` uppercase bold `A, B`; CS/IEEE
     `(a), (b)`). Keep canvases compact: **`900-1250px`** for focused modules /
     kernels / hardware and **`1250-1520px`** for dense multi-panel frameworks
     (never bloated `1650px+` canvases).
   - **Fill-the-Box Law**: Size every module label, equation, and legend label
     to the **largest comfortable scale that cleanly fills its box** (`~75-82%`
     of box height/width, snug `3-5px` breathing room — NEVER tiny `10-12px` text
     floating inside oversized boxes!). Target `~1.4%-2.2%` of canvas width
     (`15-22px` primary labels, `24-30px` on hardware/SoC blocks, `18-26px` panel
     headers).
   - **Hero Math Hierarchy**: Scale hero equations, display objectives, and key
     loss symbols prominently larger (`16-22px+`) than inline annotations or
     helper labels (`13-15px`) — **NEVER force all math to one uniform small
     font size!**
5. **Divergent Original Synthesis, Surface Variety & Real Media Fidelity**:
   Never become trapped in one monotonous style of uniform boxes and fixed
   colors! Study 2-3 **contrasting** exemplars from the **27-exemplar vault**
   plus `references/component-design-vocabulary.md`, decompose into independent
   axes & micro-components, and vary surfaces deliberately per paper (pure
   `#FFFFFF` open canvas, borderless gray slabs, 45-deg hatching, alternating
   tonal bands, radial glow, vertical washes, sunlit-amber zoom panels, matte
   Bento, or strict `0px` deep-navy hardware). Always invent a bespoke spatial
   topology for the user's paper outside explicit Exact Replica mode, and embed
   **real studio renders or photos (`aspect=fixed`)** for physical optics, 3D
   scenes, human/robot poses, or photo strips — NEVER fake them in SVG!

---

## 2. Seven Freely Composable Visual Design Axes

Never force a paper into a canned template or cloned skeleton. Ground your taste
in the **27-exemplar visual vault** (`assets/exemplars/inspiration_sheet.png`
and `sheet_1..3_*.png`), decompose into independent axes, and remix freely:

| Design Axis | Composable Publication Spectrum (Mix Freely per Paper) | Craft Guidance |
| :--- | :--- | :--- |
| **1. Scope, Bespoke Topology & Density** | **Compact focused** (`900-1250px`: block anatomy, sparse kernel, hardware die) vs. **dense multi-panel** (`1250-1520px`: full teaser, RL pipeline, serving fabric) · Open `#FFFFFF` (`52-76%`) · Matte cool-gray Bento ground (`#24`) | Synthesize a topology matching the paper's true dataflow (multi-stage, asymmetric train/infer, 4-panel unrolled tracks, macro+zoom tower, 3-col geometric manifolds, Bento). Pack rich internal visuals (`< 35%` plain boxes). |
| **2. Typography, Fill-the-Box & Hero Math** | Anchor on **3 proven academic families**: **scholarly `Times New Roman` serif** (`#04,#07,#10,#12,#13,#16,#19,#22,#23,#25,#27`), **bold `Arial`/`Helvetica` sans** (`#01,#03,#06,#11,#14,#17,#18,#24`), or **warm editorial `Comic Sans MS`** (`#02,#05`) · Optional monospace for code/JSON cards | Obey the **Fill-the-Box Law** (`~75-82%` box height/width, `3-5px` snug breathing room). Render all math in genuine `Times New Roman` via `math_label()`, scaling hero equations & loss symbols prominently larger than helper labels (never uniform tiny math). |
| **3. Palette, Mood & Surface Cleanliness** | **Vivid focal fills** on borderless pale slabs (`#01`) · **Monochrome + single spotlight / sunlit amber accent** (`#14,#18`) · **Muted Morandi** (`#08,#19`) · **Two-tone hardware roles** (`#25,#26,#27`) · **Warm radial glow** (`#05`) · **Vertical washes** (`#20`) · **Okabe-Ito** | Match saturation to narrative density: crisp neutral surfaces let 3D geometry, photorealistic frames, and semantic wires pop (`#17,#22,#23,#24`). NEVER use muddy default AI gray cylinders, cheap plastic gradients, or washed-out SaaS cards. |
| **4. Borders & Surfaces (Veto #2)** | **Crisp `#000000` ink (`1.1-1.8px`)** · **Deep navy `#172B51` structural borders** (`#25,#27`) · **Pure borderless flat/pale slabs (`strokeColor=none`)** & matte white Bento cards (`#13,#24`) · **Soft low-opacity elevation** (`soft_shadow=True`) · **45-deg diagonal hatching** (`#05,#08,#10`) | **STRICT VETO #2**: NEVER draw light pastel fills with darker colored borders (light-blue+dark-blue, light-orange+dark-orange, light-green+dark-green, light-purple+dark-purple), muddy AI gray cylinders, or cheap gradients. Module boxes MUST use crisp `#000000`/`#172B51` ink OR `strokeColor=none`! Soft tint is allowed ONLY on dashed outer stages or dash-dot swimlanes. |
| **5. Corners & Functional Silhouettes (Zero Excess AI Roundness)** | **Strict `0px` Swiss sharp** (`#10,#21,#22,#25,#26,#27`: hardware, matrices, tables, memory pools, systems) · **Clean `6-10px` geometric** (`#07,#12,#16`) · **Selective `14-18px` apple / `50%` pills** + **functional silhouettes** | **Zero Excess AI Roundness**: Reserve sharp `0px` corners for hardware, matrices, tables, memory pools, tensor grids, and system racks — NEVER put rounded corners on every container! Encode computation in shape: trapezoids (`trapezoid_codec`), bowties (`bowtie_adapter`), chevrons (`chevron_step`), 3D prisms (`tensor_cuboid`). |
| **6. Container & Framing Language** | **Open canvas (zero outer cages)** (`#07,#14,#23`) · **Vertical dashed `divider_line`s** (`#04,#07,#12,#23`) · **Borderless `backing_slab`s / vertical washes** (`#01,#09,#13,#20`) · **Matte Bento white cards** (`#24`) · **Deep-teal/plum pill or metallic caps** (`#03,#06`) · **Dashed stages / dash-dot swimlanes** (`#02,#21`) | Retire the cookie-cutter gray dashed box habit. Pick the lightest frame that separates stages cleanly. Connectors crossing opaque frames MUST sit AFTER opaque frames in XML Z-order. |
| **7. Arrows, Semantic Wires & High-Density Micro-Visuals** | **Orthogonal crisp ink** · **Straight diagonal callouts & optical rays** (`#18,#22`) · **Translucent recurrence arcs & zoom cones** (`#06,#07`) · **Color-coded typed wires** (`#17,#25,#27`) · **`< 35%` plain text boxes** | Use `references/component-design-vocabulary.md` to translate algorithms into authentic micro-visuals: matrices+colorbars (`#10,#14`), thresholded histograms & binary masks (`#03,#14`), waveforms & radiance curves (`#15,#22`), 3D prisms & manifolds (`#11,#19,#23`), Voronoi clusters (`#08`), bowties (`#04`), bank-swizzle & systolic grids (`#25,#27`), SuperNet DAGs & coding trees (`#13,#19`), and photorealistic media (`#06,#07,#22,#23,#24`). |

---

## 3. Nine Hard Non-Negotiable Anti-Slop Vetoes vs. Celebrated Craft

High taste separates **hard publication vetoes** from **legitimate editorial
diversity**:

### The 9 Hard Anti-Slop Vetoes (Zero Exceptions)

1. **Veto #1 — ZERO Box-Wall Prose Slop (`< 35%` Plain Boxes) & ZERO Fake Geometric 3D/Optics SVG**:
   - NEVER draw hollow sparse boxes OR walls of nested rectangles packed with
     multi-line prose! Replace rectangular text blocks with true graphical forms
     (3D stacks, trapezoids, matrices, Gantt timelines, circular rings, curves,
     histograms, physical silicon/robot graphics, real media) so plain text
     rectangles stay strictly `< 35%`.
   - NEVER fake photorealistic optics/Cornell renders, 3D scenes, human/robot
     pose sequences, or photographic editing strips using cartoon SVG gradient
     shapes — embed genuine studio renders/photos (`aspect=fixed`) or Desktop
     drop slots!
2. **Veto #2 — ZERO Light-Fill+Dark-Colored-Border AI Boxes, Excess AI Roundness & Muddy AI Surfaces**:
   - NEVER draw light pastel fills with darker colored strokes (light-blue+dark-blue,
     light-orange+dark-orange, light-green+dark-green, light-purple+dark-purple).
   - **Zero Excess AI Roundness**: Reserve sharp `0px` corners for hardware,
     matrices, tables, memory pools, and systems — NEVER put rounded corners on
     every container!
   - NEVER use muddy AI gray 3D cylinders or cheap plastic gradients.
   - Module boxes MUST anchor on **crisp `#000000` or deep navy `#172B51` ink**
     OR **pure borderless flat/pale slabs (`strokeColor=none`)**. Soft editorial
     tint is allowed ONLY on subtle dashed outer stage frames or tricolor
     dash-dot system swimlanes.
3. **Veto #3 — ZERO Two-Tier `<b>Bold</b><br/>Regular` Subtitle Cards & ZERO AI Middle-Dot (`·`) Joining**:
   - NEVER stack a bold title over regular/muted subtitle lines or bullet specs
     inside a module box! Use concise single-tier `1-4` word labels.
   - NEVER join phrases or specs with AI middle-dots (`·`, `&middot;`, `•`, e.g.
     `compute · 8.4x fewer FLOPs` or `128B Swizzle · Multicast · Zero-Reg`). That
     is an unmistakable AI copywriting tell banned from publication figures!
4. **Veto #4 — Fill-the-Box Maximum Legible Typography & Hero Math Scaling**:
   Keep canvases compact (`900-1250px` focused, `1250-1520px` dense multi-panel;
   never `1650px+`). Size every module label, equation, and legend label to the
   **largest comfortable scale that cleanly fills its box** (`~75-82%` of box
   height/width, snug `3-5px` breathing room; `15-22px` primary labels,
   `24-30px` hardware blocks, `18-26px` panel headers — NEVER tiny `10-12px` ant
   text floating inside oversized boxes!). Scale **hero equations & loss
   symbols** prominently larger (`16-22px+`) than helper labels (`13-15px`) —
   never force all math to one uniform small font size!
5. **Veto #5 — Pure Borderless Icons & Authentic Brand Marks**:
   NEVER use clunky dark-outlined (`#1E293B`) cartoon sticker icons or
   white-circle cages; reserve crisp pure `#000000` line-art strictly for
   math/circuit operators (`op-*`, `pos-sinusoid`, `bowtie-adapter`,
   `switch-gate`, `hierarchy-tree`). NEVER hand-approximate official AI/ML brand
   logos — use the 7 verified `brand-*` icons (`brand-qwen`, `brand-deepseek`,
   `brand-claude`, `brand-openai`, `brand-gemini`, `brand-pytorch`, `brand-hf`)
   or neutral icons (`llm-spark`, `agent-brain`).
6. **Veto #6 — ZERO Top Figure Banner Titles Inside Canvas**:
   Figure titles and captions belong in LaTeX `\caption{}` (`Figure N:`). Use
   clean venue sub-panel markers (`a, b` / `A, B` / `(a), (b)`) or compact
   stage tags instead.
7. **Veto #7 — ZERO Arrow Legends**:
   Arrows must self-explain in flow. Ban generic software arrow legends
   (`-> Sync`, `--> Async`, `-> Data Path`). Permit ONLY compact `< 8%` inline
   symbol keys (`inline_key`) or explicit multi-bus hardware/circuit keys when
   `>= 3` genuinely non-obvious glyphs, hatchings, or typed buses exist (`#04`,
   `#17`, `#25`, `#27`).
8. **Veto #8 — Strict Z-Order, Routing Clearance, Arrowheads & Verified Math Glyphs**:
   Connectors crossing opaque stage frames or slabs MUST appear **AFTER** those
   opaque frames in `<root>` XML so lines never disappear behind panels. Maintain
   `>= 14px` clearance so arrows NEVER graze or hug unrelated box borders; zero
   arrow-over-text, zero arrow-through-box/pill, zero white-box edge cutouts
   (always `labelBackgroundColor=none` + perpendicular `label_offset`), zero
   inverted causal arrowheads, zero icon-on-border overlap, and zero broken
   HTML `&radic;` radicals (verify every square root/fraction at 2x zoom; prefer
   stacked `math_label()` / `d^{1/2}`).
9. **Veto #9 — 100% Native Editable Text (`svg_with_text == 0`) & Aspect-Locked
   Real Media (`aspect=fixed`)**:
   Every word, equation, and tick label must be native draw.io HTML text (zero
   `<text>` tags inside embedded SVGs), and every embedded real photo, render,
   or video frame must preserve its native aspect ratio via `aspect=fixed`
   (`media_frame_slot` / `stacked_media`).

### Explicitly Celebrated Publication Craft (Never Penalize)
- Strict `0px` sharp geometry on hardware dies, matrices, tables, memory pools,
  and cluster racks paired with oversized print-proof labels (`#10,#21,#22,#25,#26,#27`).
- Ultra-high visual encoding density packing concrete sub-cards, matrices,
  histograms, dot-strips, curves, recurrence arcs, and authentic studio renders.
- Fill-the-Box legible typography (`~75-82%` fill, `3-5px` padding) with hero
  equations scaled prominently larger than helper annotations.
- Crisp hairline (`1.1-1.3px`) or bold (`1.5-1.8px`) `#000000`/`#172B51` ink,
  pure borderless (`strokeColor=none`) pale/gray stage slabs, full-height
  vertical washes (`#20`), sunlit-amber zoom callouts (`#18`), and matte cool-gray
  Bento cards (`#24`).
- Subtle soft editorial tint on **dashed outer stage containers** or tricolor
  **dash-dot system swimlanes** (`#02`, `#21`).
- Restrained Morandi, monochrome + single spotlight accent, scholarly serif,
  warm radial focal halos (`#05`), 45-degree diagonal hatching, subtle
  low-opacity card elevation (`soft_shadow=True`), and compact `< 8%` inline
  symbol/bus keys when clarifying `>= 3` genuinely non-obvious encodings.

---

## 4. Open Starter Seeds (`drawio_kit.py`), `theme_overrides` & Paper Style Lock

The 8 Starter Seeds in `scripts/drawio_kit.py` accelerate initial setup — treat
them strictly as **starting points** and override any axis via `theme_overrides`
(always enforcing Veto #2 on module boxes via `#000000`/`#172B51` ink or
`stroke="none"` slabs, and setting `corner_mode="sharp"` / `arc_size=0` on
hardware, matrices, tables, memory pools, and systems):

| Starter Seed *(Legacy Alias)* | Visual Voice & Ground | Font Family | Corners & Default Stroke | Role Palette Direction |
| :--- | :--- | :--- | :--- | :--- |
| **`vivid_academic`** *(`ccf_precision`)* | High-contrast multi-panel anatomy (`50-58%` white + pale slabs) | `Arial` Bold / TNR Math | `apple` (`16`) + `pill` (`50`), `1.8px #000000` *(use `0px` on matrices/tables)* | `#7FBAFF`, `#F29B9E`, `#FFECC1`, `#BCDBA6`, `#EBEBEB` |
| **`editorial_narrative`** | Dual-hue editorial cards & soft elevation (`58-72%` white) | `Times New Roman` or `Arial` override / TNR Math | `geometric`/`apple` + `pill_banner`, `soft_shadow=True` *(set module `stroke="#172B51"` or `"none"`)* | Emerald `#346959`, plum `#6B4C88`, teal `#2B7A78` framing + clean cards |
| **`editorial_warm`** *(`editorial_pipeline`)* | Warm multi-stage storyboard (`65-75%` white) | `Comic Sans MS` / TNR Math | `apple` (`16`), tinted **dashed outer stages** *(use `#000000` or `"none"` on inner modules)* | Warm ivory/terracotta Stage 2 vs. cool ice-blue Stage 1 |
| **`classic_serif_sharp`** *(`swiss_math`)* | Swiss-sharp algorithmic, matrix & hardware precision (`52-62%` white) | Full `Times New Roman` | `sharp` (`0`), `1.5-1.8px #000000` or `#172B51` | `#BED7EF`, `#FFC025`, `#F87903`, `#65A33F`, grayscale ramps |
| **`scholarly_minimalist`** | LaTeX/TikZ & Transformer minimalism (`70-84%` white) | `Times New Roman` (`default_bold=False`) | `geometric` (`8`), hairline `1.1px #000000`/`#172B51` | Pale `#DCEBF8`, `#FCE4D6`, `#FFF3CC`, `#E2F0D9`, wine `#7C3A45` rail |
| **`isometric_morandi`** | Low-saturation Morandi 3D & graph craft (`55-68%` white) | `Times New Roman` | `geometric` (`8`), crisp ink or borderless 3D faces + subtle dashed zoom frames | Sage `#D3E7E3`, rose `#D6B8B8`, steel `#BBC8D4`, terracotta `#E6C3A5`, olive `#D7DAB9` |
| **`clean_modern`** *(`morandi_contrast`, `embodied_hybrid`)* | Clean borderless washes, radial halos, Bento & real media (`60-72%` white) | `Helvetica, Arial` / TNR Math | `geometric`/`apple` or `0px` sharp, crisp `#000000`/`#172B51` or `stroke="none"` | `#83CAEB`, `#FFD0D7`, `#F3B183`, `#EDE3FF`, `#8ED973` |
| **`crisp_systems`** *(`modern_systems`)* | Monochrome baseline + single focal spotlight (`70%+` white) | `Arial, Helvetica` / TNR Math | `sharp` (`0`), `1.6px #000000` or `#172B51` | `#FFFFFF`/`#CFD2D5` baselines, mint `#C0E7B8`, steel `#D7E2EB`, navy `#172B51` |

- **Color-Blind-Safe Constant**: Import `OKABE_ITO_PALETTE` (`orange #E69F00`,
  `sky_blue #56B4E9`, `bluish_green #009E73`, `yellow #F0E442`, `blue #0072B2`,
  `vermilion #D55E00`, `reddish_purple #CC79A7`, `black #000000`).
- **Composable `theme_overrides` Example (Veto #2 & Sharp Hardware Compliant)**:
  ```python
  d = Diagram(width=1240, height=580, profile="crisp_systems", theme_overrides={
      "font_family": "Times New Roman", "corner_mode": "sharp", "arc_size": 0,
      "stroke_color": "#172B51", "stroke_width": 1.4, "default_bold": False,
  })
  ```
- **Multi-Figure Paper Style Lock**: Reuse one 5-key `PAPER_STYLE_LOCK` dict
  (`profile`, `theme_overrides`, `panel_labels`, `accent_hex`, `arrow_style`)
  across `Fig. 1-N` for journal-wide visual coherence.
