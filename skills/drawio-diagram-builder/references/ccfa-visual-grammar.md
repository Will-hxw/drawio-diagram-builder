# Composable Publication Aesthetics & Scientific Visual Grammar

Publication aesthetics across *Nature*, *Science*, NeurIPS, CVPR, ICLR, ICML,
ACL, OSDI/SOSP, ISCA/MICRO, and RSS **never collapse into a fixed number of
rigid presets** (not 5, not 6, not 10). Flagship figures are composed freely
across **independent visual design axes** so every visual choice amplifies the
paper's core scientific claim.

---

## 1. First-Principles Foundation (*Nature Methods*, Scale & Density)

Every publication-grade scientific figure obeys four discipline-agnostic laws:

1. **Salience Matches Relevance (Bang Wong, *Nature Methods*)**: Visual weight
   (contrast, saturation, stroke thickness, spatial isolation) must track
   scientific importance. Background groupings recede into pure `#FFFFFF` ground
   or borderless pale slabs (`strokeColor=none`); only the paper's novel
   mechanism claims peak visual focus.
2. **Gestalt Before Cages**: Establish hierarchy through alignment, proximity,
   vertical dashed open-canvas dividers, and borderless pale slabs (`V > 0.94`)
   before reaching for nested frames. Maintain `52-80%` clean canvas ground so
   a reviewer grasps the macro backbone in `< 5s`.
3. **Color Restraint & Double Encoding**: Limit semantic hue families to 2-4
   roles (or monochrome + 1 focal spotlight). Never rely on red-vs-green alone —
   pair hue with stroke pattern (solid vs. dashed), silhouette, or luminance;
   import `OKABE_ITO_PALETTE` whenever strict color-blind safety is required.
4. **Figure-Scale Adaptation & Font-to-Canvas Scale Law**: Not every figure is
   a 100-box teaser — many iconic papers rely on **compact, focused single-column
   or half-page module, kernel, or hardware figures** (e.g., vault `#13`
   `13_scholarly_serif_backbone_blocks.jpg`, `#17`
   `17_single_accent_sparse_kernel.jpg`, `#27`
   `27_sharp_navy_hardware_three_buses.jpg`, `#29`
   `29_gpu_memory_pyramid_kv_kernels.jpg`). Anchor layout to journal column
   budgets (`Nature/IEEE` 1-col `89 mm` -> `AR 0.85-1.25`; 1.5-col `120-136 mm`
   -> `AR 1.40-1.75`; 2-col `182-184 mm` -> `AR 1.80-2.55`; never `> 3.2`
   ant-text strips) and venue panel markers (`Nature` lowercase bold `a, b`;
   `Science` uppercase bold `A, B`; CS/IEEE `(a), (b)`).
   - **Hard Font-to-Canvas Scale Law**: Match canvas width tightly to scope —
     **compact focused figures `900-1250px` wide**; **dense multi-panel main
     frameworks `1250-1520px` wide** (never bloated `1650px+` canvases). Size
     primary module text at **`~1.4%-2.2%` of canvas width** (`15-22px` module
     labels, `24-30px` on hardware/SoC blocks, `18-26px` panel headers,
     `13-16px` math/annotations) hugged snugly by compact boxes — NEVER `10-12px`
     ant text swimming in oversized empty boxes.

---

## 2. Seven Freely Composable Visual Design Axes

Never force a paper into a canned template. Ground your taste in the
**30-exemplar visual vault** (`assets/exemplars/inspiration_sheet.png` and
`sheet_1..3_*.png`), then mix freely across these **seven orthogonal axes**:

| Design Axis | Composable Publication Spectrum (Mix Freely per Paper) | Craft Guidance |
| :--- | :--- | :--- |
| **1. Figure Scope & Breathing Space** | **Compact focused** (`900-1250px`: block anatomy, sparse kernel, hardware die) vs. **dense multi-panel** (`1250-1520px`: full teaser, RL pipeline, serving cluster) · Open `#FFFFFF` (`52-80%`) · Matte cool-gray Bento ground (`#26`) | Never bloat canvases past `1520px` or pad compact modules into sparse rectangles. Pack every scale tightly with intentional negative space and zero hollow margins. |
| **2. Typography & Math Voice** | Anchor on **3 proven academic families**: **scholarly `Times New Roman` serif** (`#04,#05,#08,#11,#13,#16,#19,#21,#27`), **bold `Arial`/`Helvetica` sans** (`#01,#07,#12,#17,#20,#23,#26,#29`), or **warm editorial `Comic Sans MS`** (`#02,#03,#06`) · Optional monospace for code/JSON cards | ALWAYS render math, tensors, losses, and Greek symbols in genuine `Times New Roman` via `math_label()`. Use natural Regular-vs-Bold contrast (never all-bold everywhere) and obey the `1.4%-2.2%` Font-to-Canvas Scale Law. |
| **3. Palette & Visual Mood** | **Vivid focal fills** on borderless pale slabs (`#01`) · **Monochrome + single spotlight accent** (`#17,#30`) · **Muted Morandi** (`#14,#21`) · **Two-tone hardware roles** (`#27,#29`) · **Warm radial glow centerpiece** (`#06`) · **Vertical pastel washes** (`#22`) · **Okabe-Ito** | Match saturation to narrative density: monochrome + 1 focal hue shines for kernels/backbones; crisp neutral surfaces let 3D renders and semantic wires pop (`#20,#26`). Never ship washed-out Tailwind/SaaS cards. |
| **4. Borders & Surfaces (Veto #1)** | **Crisp `#000000` ink (`1.1-1.8px`)** · **Deep navy `#172B51` structural borders** (`#27`) · **Pure borderless flat/pale slabs (`strokeColor=none`)** & matte white Bento cards (`#26`) · **Soft low-opacity elevation** (`soft_shadow=True`) · **45-deg diagonal hatching** (`#06,#11,#14`) | **STRICT VETO #1**: NEVER draw "light pastel fill + darker colored border" AI boxes (e.g., light-blue fill + dark-blue border, light-orange + dark-orange, light-green + dark-green). Module boxes MUST use crisp `#000000`/`#172B51` ink OR `strokeColor=none`! Only subtle dashed outer stage containers or tricolor dash-dot swimlanes may carry soft editorial tint. |
| **5. Corners & Functional Silhouettes** | **Strict `0px` Swiss sharp** (`#11,#24,#27,#29`: matrices, math, hardware) · **Clean uniform `6-10px` geometric** (`#13,#16,#19`) · **Deliberate hierarchy** (`0px` sharp vs. `14-18px` apple vs. `50%` pills) + **functional silhouettes** | Encode computation directly in shape: trapezoids = encode/decode projections (`trapezoid_codec`); bowties = LoRA/low-rank adapters (`bowtie_adapter`); chevrons = continual task flows (`chevron_step`); 3D prisms/cuboids/cylinders = feature volumes (`tensor_cuboid`). |
| **6. Container & Framing Language** | **Open canvas (zero outer cages)** (`#16,#17,#25`) · **Vertical dashed `divider_line`s** (`#05,#10,#13`) · **Borderless `backing_slab`s / vertical washes** (`#01,#15,#22`) · **Matte Bento white cards** (`#26`) · **Solid `pill_banner` / top-level `left_bar` headers** (`#03,#04`) · **Dashed stage frames / tricolor dash-dot swimlanes** (`#02,#23`) | Retire the cookie-cutter gray dashed box habit. Pick the lightest frame that separates stages cleanly. Connectors crossing opaque frames MUST sit AFTER opaque frames in XML Z-order. |
| **7. Arrows, Semantic Wires & Micro-Components** | **Orthogonal crisp ink** · **Smooth semantic curves** · **Hollow/tinted macro `block_arrow`s** · **Residual skip rails** (`residual_skip`) · **Color-coded typed wires** (`#20`: vector/matrix/read/write; `#27`: inter/intra/control buses) · **`< 45%` plain text boxes** | Translate algorithms into real micro-components: similarity matrices + colorbars (`#11`), inline waveforms/histograms/sparkplots (`#03,#17,#18`), 3D prisms/cylinders (`#21,#22`), Voronoi clusters (`#14`), bowties (`#05`), micro-graphs (`#13,#21`), hatched pools (`#06`), token strips, switch gates, and aspect-locked real media. |

---

## 3. Eight Hard Non-Negotiable Anti-Slop Vetoes vs. Celebrated Craft

High taste separates **hard publication vetoes** from **legitimate editorial
diversity**:

### The 8 Hard Anti-Slop Vetoes (Zero Exceptions)

1. **Veto #1 — ZERO "Light Pastel Fill + Darker Colored Border" AI Boxes**:
   NEVER draw light-blue fill + dark-blue stroke, light-orange fill +
   dark-orange stroke, light-green fill + dark-green stroke, or light-purple
   fill + dark-purple stroke on module boxes. ALWAYS use **crisp `#000000` or
   deep navy `#172B51` structural borders** OR **pure borderless flat/pale slabs
   (`strokeColor=none`)**. Only subtle dashed outer stage containers (or
   tricolor dash-dot system swimlanes) may carry a soft editorial tint.
2. **Veto #2 — ZERO Two-Tier `<b>Bold</b><br/>Regular` Subtitle Cards**:
   Never stack a bold title over a muted/regular subtitle line inside module
   boxes (catch even subtle variants like `<b>Grounded Answer</b><br/>Faithfulness
   >= 96%` or `<b>Intent & Topology</b><br/>Alignment`). Use concise single-tier
   labels fitted tightly inside compact boxes.
3. **Veto #3 — Font-to-Canvas Scale Law & Anti-Empty-Box Density**:
   Keep canvases compact (`900-1250px` focused, `1250-1520px` dense multi-panel;
   never `1650px+`). Size primary module text at `~1.4%-2.2%` of canvas width
   (`15-22px`, or `24-30px` on hardware blocks; `18-26px` panel headers;
   `13-16px` math/annotations). NEVER ship `10-12px` ant text inside giant
   sparse boxes.
4. **Veto #4 — Pure Borderless Icons & Authentic Brand Marks**:
   NEVER use clunky dark-outlined (`#1E293B`) cartoon sticker icons or
   white-circle cages; reserve crisp pure `#000000` line-art strictly for
   math/circuit operators (`op-*`, `pos-sinusoid`, `bowtie-adapter`,
   `switch-gate`). NEVER hand-approximate official AI/ML brand logos — use our
   7 verified `brand-*` icons (`brand-qwen`, `brand-deepseek`, `brand-claude`,
   `brand-openai`, `brand-gemini`, `brand-pytorch`, `brand-hf`) or neutral
   icons (`llm-spark`, `agent-brain`) when brand-agnostic.
5. **Veto #5 — ZERO Top Figure Banner Titles Inside Canvas**:
   Figure titles and captions belong in LaTeX `\caption{}` (`Figure N:`). Use
   clean venue sub-panel markers (`a, b` / `A, B` / `(a), (b)`) or compact
   stage tags instead.
6. **Veto #6 — ZERO Arrow Legends**:
   Arrows must self-explain in flow. Ban generic software arrow legends
   (`-> Sync`, `--> Async`, `-> Data Path`). Permit ONLY compact `< 8%` inline
   symbol keys (`inline_key`) or explicit multi-bus hardware/circuit keys when
   `>= 3` genuinely non-obvious glyphs, hatchings, or typed buses exist (`#05`,
   `#20`, `#27`).
7. **Veto #7 — Strict Z-Order, Routing & Geometry Integrity**:
   Connectors crossing opaque stage frames or slabs MUST appear **AFTER** those
   opaque frames in `<root>` XML so lines never disappear behind panels. Zero
   arrow-over-text, zero arrow-through-box/pill, zero white-box edge cutouts
   (always `labelBackgroundColor=none` + perpendicular `label_offset`), zero
   inverted causal arrowheads, zero icon-on-border overlap, zero dead whitespace.
8. **Veto #8 — 100% Native Editable Text (`svg_with_text == 0`) & Aspect-Locked
   Real Media (`aspect=fixed`)**:
   Every word, equation, and tick label must be native draw.io HTML text (zero
   `<text>` tags inside embedded SVGs), and every embedded real photo, render,
   or video frame must preserve its native aspect ratio via `aspect=fixed`
   (`media_frame_slot` / `stacked_media`).

### Explicitly Celebrated Publication Craft (Never Penalize)
- Crisp hairline (`1.1-1.3px`) or bold (`1.5-1.8px`) `#000000` and `#172B51`
  structural ink paired with legible `15-22px` typography and snug box fit.
- Pure borderless (`strokeColor=none`) pale/gray stage slabs, full-height
  vertical washes (`#22`), and matte cool-gray Bento card layouts (`#26`).
- Subtle soft editorial tint on **dashed outer stage containers** or tricolor
  **dash-dot system swimlanes** (`#02`, `#23`).
- Restrained Morandi, monochrome + single spotlight accent, scholarly serif,
  warm radial focal halos (`#06`), 45-degree diagonal hatching, subtle
  low-opacity card elevation (`soft_shadow=True`), and natural Regular-vs-Bold
  typographic hierarchy.
- Compact `< 8%` inline symbol/bus keys when clarifying `>= 3` genuinely
  non-obvious visual encodings.

---

## 4. Open Starter Seeds (`drawio_kit.py`), `theme_overrides` & Paper Style Lock

The 8 Starter Seeds in `scripts/drawio_kit.py` accelerate initial setup — treat
them strictly as **starting points** and override any axis via `theme_overrides`
(always enforcing Veto #1 on module boxes via `#000000`/`#172B51` ink or
`stroke="none"` borderless slabs):

| Starter Seed *(Legacy Alias)* | Visual Voice & Ground | Font Family | Corners & Default Stroke | Role Palette Direction |
| :--- | :--- | :--- | :--- | :--- |
| **`vivid_academic`** *(`ccf_precision`)* | High-contrast multi-panel anatomy (`50-58%` white + pale slabs) | `Arial` Bold / TNR Math | `apple` (`16`) + `pill` (`50`), `1.8px #000000` | `#7FBAFF`, `#F29B9E`, `#FFECC1`, `#BCDBA6`, `#EBEBEB` |
| **`editorial_narrative`** | Dual-hue editorial cards & soft elevation (`58-72%` white) | `Times New Roman` or `Arial` override / TNR Math | `apple` (`14`) + `pill_banner`, `soft_shadow=True` *(set module `stroke="#172B51"` or `"none"`)* | Emerald `#346959`, plum `#6B4C88`, teal `#2B7A78` framing + clean cards |
| **`editorial_warm`** *(`editorial_pipeline`)* | Warm multi-stage storyboard (`65-75%` white) | `Comic Sans MS` / TNR Math | `apple` (`16`), tinted **dashed outer stages** *(use `#000000` or `"none"` on inner modules)* | Warm ivory/terracotta Stage 2 vs. cool ice-blue Stage 1 |
| **`classic_serif_sharp`** *(`swiss_math`)* | Swiss-sharp algorithmic, matrix & hardware precision (`52-62%` white) | Full `Times New Roman` | `sharp` (`0`), `1.5-1.8px #000000` or `#172B51` | `#BED7EF`, `#FFC025`, `#F87903`, `#65A33F`, grayscale ramps |
| **`scholarly_minimalist`** | LaTeX/TikZ & Transformer minimalism (`70-84%` white) | `Times New Roman` (`default_bold=False`) | `geometric` (`8`), hairline `1.1px #000000`/`#172B51` | Pale `#DCEBF8`, `#FCE4D6`, `#FFF3CC`, `#E2F0D9`, wine `#7C3A45` rail |
| **`isometric_morandi`** | Low-saturation Morandi 3D & graph craft (`55-68%` white) | `Times New Roman` | `geometric` (`8`), crisp ink or borderless 3D faces + subtle dashed zoom frames | Sage `#D3E7E3`, rose `#D6B8B8`, steel `#BBC8D4`, terracotta `#E6C3A5`, olive `#D7DAB9` |
| **`clean_modern`** *(`morandi_contrast`, `embodied_hybrid`)* | Clean borderless washes, radial halos, Bento & real media (`60-72%` white) | `Helvetica, Arial` / TNR Math | `apple` (`18`), crisp `#000000`/`#172B51` or `stroke="none"` | `#83CAEB`, `#FFD0D7`, `#F3B183`, `#EDE3FF`, `#8ED973` |
| **`crisp_systems`** *(`modern_systems`)* | Monochrome baseline + single focal spotlight (`70%+` white) | `Arial, Helvetica` / TNR Math | `sharp` (`0-4`), `1.6px #000000` | `#FFFFFF`/`#CFD2D5` baselines, mint `#C0E7B8`, steel `#D7E2EB`, navy `#172B51` |

- **Color-Blind-Safe Constant**: Import `OKABE_ITO_PALETTE` (`orange #E69F00`,
  `sky_blue #56B4E9`, `bluish_green #009E73`, `yellow #F0E442`, `blue #0072B2`,
  `vermilion #D55E00`, `reddish_purple #CC79A7`, `black #000000`).
- **Composable `theme_overrides` Example (Veto #1 Compliant)**:
  ```python
  d = Diagram(width=1240, height=580, profile="scholarly_minimalist", theme_overrides={
      "font_family": "Times New Roman", "corner_mode": "geometric", "arc_size": 8,
      "stroke_color": "#172B51", "stroke_width": 1.2, "default_bold": False,
  })
  ```
- **Multi-Figure Paper Style Lock**: Reuse one 5-key `PAPER_STYLE_LOCK` dict
  (`profile`, `theme_overrides`, `panel_labels`, `accent_hex`, `arrow_style`)
  across `Fig. 1-N` for journal-wide visual coherence.
