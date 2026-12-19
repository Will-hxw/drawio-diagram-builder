# Composable Publication Aesthetics & Scientific Visual Grammar

Great figures in *Nature*, *Science*, NeurIPS, CVPR, ICLR, ICML, ACL,
OSDI/SOSP, ISCA/MICRO, and RSS never come from a fixed list of rigid templates.
They emerge by composing **independent visual axes** around a manuscript's exact
mechanism so every square inch communicates structure effortlessly.

---

## 1. Five Positive Principles of Publication Visual Craft

1. **Draw Mechanism Directly on Open Space (Proportional Graphical Density)**:
   A scientific figure is a **visual model**, not an outline wrapped in boxes.
   Keep plain rectangular text boxes under **`35%`** of elements and resist
   three common failure modes simultaneously:
   - *Sparse boxes* floating in empty whitespace;
   - *Prose-stuffed box walls* (header-bar cards packed with multi-line specs);
   - *Oversized hollow clipart* (a `150x140` chip or pancake icon conveying one
     shallow phrase).
   Let matrices + colorbars, bar histograms, smooth curves, 3D isometric prisms,
   fanned SRAM blades, Linear-vs-XOR bank-swizzle grids, 4-track Gantt
   timelines, trajectory dot-chains, Voronoi clusters, circular barrier rings,
   and aspect-locked real photos sit freely on open `#FFFFFF` ground or
   whisper-light borderless slabs — matching footprint tightly to insight.
2. **Salience Tracks Importance; Gestalt Before Cages** (*Nature Methods*):
   Use alignment, proximity, vertical dashed open-canvas dividers, and
   borderless pale washes (`strokeColor=none`) to organize stages before
   reaching for enclosing borders. Preserve `52-76%` breathing ground so a
   reviewer reads the core contribution in under five seconds.
3. **Restrained Color & Double Encoding**:
   Limit semantic hue families to 2-4 roles (or monochrome plus one focal
   spotlight). Pair hue with line style (solid vs. dashed), geometry, or value
   contrast so meaning survives grayscale printing and color-vision deficiency
   (`OKABE_ITO_PALETTE` is built in).
4. **Compact Canvases, Fill-the-Box Legibility & Hero Math Hierarchy**:
   - **Scope-Matched Proportions**: Keep canvases compact — **`900-1250px`**
     for focused kernels, blocks, and hardware dies; **`1250-1520px`** for
     multi-panel overviews (avoid bloated `1650px+` sheets). Match journal
     columns (`1-col AR 0.85-1.25`, `1.5-col 1.40-1.75`, `2-col 1.80-2.55`) and
     venue markers (`Nature a, b`; `Science A, B`; CS/IEEE `(a), (b)`).
   - **Fill-the-Box Sizing**: Scale concise single-tier labels (`1-4` words) to
     comfortably fill `~75-82%` of their slot (`3-5px` snug padding; `15-22px`
     primary, `18-26px` headers) so text remains crisp when shrunk to print.
   - **Hero Math Contrast**: Render mathematics in genuine `Times New Roman`
     (`math_label()`), scaling hero objectives and loss formulas prominently
     larger (`16-22px+`) than helper subscripts (`12-15px`).
5. **Paper-Native Diversity & Authentic Physical Media**:
   Study **2-3 contrasting exemplars** from the 27-exemplar vault plus
   `references/component-design-vocabulary.md`, then synthesize an original
   composition tailored to the paper — never repeating one house look across
   unrelated domains. Embed genuine aspect-locked photos or studio renders
   (`aspect=fixed`) for physical optics, 3D scenes, human/robot poses, or
   photographic strips rather than cartoon SVG approximations.

---

## 2. Seven Freely Composable Visual Design Axes

Decompose taste into seven independent axes and combine them deliberately:

| Design Axis | Publication Spectrum (Mix Freely per Paper) | Craft Guidance |
| :--- | :--- | :--- |
| **1. Topology & Open Ground** | Compact focused (`900-1250px`) vs. multi-panel overview (`1250-1520px`) · Open `#FFFFFF` (`52-76%`) · Borderless slabs · Matte cool-gray Bento (`#24`) | Let the algorithm's causal flow dictate layout (L->R multi-stage, train/infer split, 4-panel unrolled tracks, macro+zoom tower, 3-col manifolds, sculptural silicon). |
| **2. Typography & Math** | Scholarly `Times New Roman` (`#04,#07,#10,#12,#13,#16,#19,#22,#23,#25,#27`) · Bold `Arial`/`Helvetica` (`#01,#03,#06,#11,#14,#17,#18,#24`) · Warm editorial `Comic Sans MS` (`#02,#05`) | Single-tier concise labels (`1-4` words) at Fill-the-Box scale. Genuine `Times New Roman` math (`math_label()`) with clear hero-vs-helper scale contrast. |
| **3. Color Mood** | Vivid focal fills on pale slabs (`#01`) · Monochrome + single spotlight / sunlit amber (`#14,#18`) · Muted Morandi (`#08,#19,#25`) · Heat-gradient memory hierarchy (`#26,#27`) · Warm radial halo (`#05`) · Okabe-Ito | Keep neutral surfaces crisp so 3D prisms, heatmaps, photorealistic frames, and typed signal wires carry immediate visual authority. |
| **4. Borders & Surfaces** | Hairline `#000000`/`#172B51` ink (`0.85-1.2px`) · Pure borderless flat/pale slabs (`strokeColor=none`) · 45-deg diagonal hatching (`#05,#08,#10`) · Soft elevation (`soft_shadow=True`) | Prefer borderless soft tints for stage tags, headers, and backing groups, and crisp hairline black/navy where sharp edges add clarity. Reserve soft colored strokes strictly for dashed outer stages or tricolor dash-dot swimlanes. |
| **5. Corners & Silhouettes** | Strict `0px` sharp (`#06,#10,#21,#22,#25,#26,#27`: hardware, matrices, tables, systems) · Subtle `6-10px` geometric (`#07,#12,#16`) · Selective `14-18px` / `50%` pills + functional shapes | Encode computation in silhouette: trapezoids (`trapezoid_codec`), bowties (`bowtie_adapter`), chevrons (`chevron_step`), 3D prisms & fanned bank blades (`tensor_cuboid`). |
| **6. Stage Framing** | Open canvas with vertical dashed rules (`#04,#07,#12,#23,#27`) · Borderless washes (`#01,#13,#20,#25`) · Solid pill or slate metallic caps (`#03,#06`) · Sunlit zoom panels (`#18,#25`) · Matte Bento (`#24`) | Reach for the lightest framing that clarifies stages — avoid wrapping every sub-component inside a bordered header-bar box. |
| **7. Wires & Micro-Visuals** | Crisp orthogonal ink · Straight diagonal callouts & optical rays (`#18,#22`) · Translucent recurrence ribbons & zoom cones (`#06,#07`) · Typed semantic buses (`#17,#25,#27`) | Translate abstractions directly via `references/component-design-vocabulary.md`: matrices+colorbars, threshold histograms, waveforms, 3D prisms, XOR swizzle grids, SuperNet DAGs, coding trees, and real media. |

---

## 3. Craft Hygiene at a Glance (What Shines vs. What Breaks Taste)

| Aspect | Publication-Grade Craft (Aim Here) | AI Tells & Visual Defects (Avoid) |
| :--- | :--- | :--- |
| **Visual Density** | Compact, rich graphical primitives floating on clean space (`< 35%` plain boxes); footprint matches real insight | Sparse empty boxes, header-bar prose-box walls, or giant hollow clipart icons saying 1-2 words |
| **Borders & Corners** | Borderless flat/pale slabs + crisp hairline `#000`/`#172B51` ink (`0.85-1.2px`); `0px` sharp on matrices/hardware/systems | Pastel fills paired with darker colored strokes, heavy rounded borders on every card/legend, muddy gray cylinders |
| **Text & Copy** | Concise `1-4` word single-tier labels; clean math & natural technical phrases; captions live in LaTeX `\caption{}` | Stacked `<b>Bold</b><br/>Regular` subtitle prose cards, AI middle-dot (`A · B · C`) joining, top banner titles inside canvas |
| **Icons & Brands** | Pure borderless flat icons (`assets/icons/`), `#000` line-art solely for math ops, verified `brand-*` logos | Thick dark-outlined stickers, white circular icon cages, hand-approximated brand logos |
| **Keys & Legends** | Self-explaining flow arrows; optional `< 8%` compact borderless symbol/bus key only for `>= 3` non-obvious encodings | Generic boxed arrow legends (`-> Data`, `--> Sync`) eating corner space |
| **Geometry & Editability** | Crossing edges after opaque frames; `>= 14px` wire clearance; exact circle-center `(cx, cy)` graph rays; `>= 10px` SVG `viewBox` margin (`stroke-linejoin="round"`); verified `math_label()`; `svg_with_text == 0`; `aspect=fixed` | Hidden lines behind slabs, edge-grazing arrows, off-center graph lines missing sphere centers, clipped polygon corners or `&radic;` glyphs, raw `<b>` tags (`html=1;` missing), embedded SVG `<text>` |

---

## 4. 8 Starter Seeds (`drawio_kit.py`), `theme_overrides` & Paper Style Lock

Treat the 8 Starter Seeds in `scripts/drawio_kit.py` as fast starting points
and customize any axis freely via `theme_overrides`:

| Starter Seed *(Legacy Alias)* | Visual Voice & Ground | Font Family | Corners & Default Stroke | Role Palette Direction |
| :--- | :--- | :--- | :--- | :--- |
| **`vivid_academic`** *(`ccf_precision`)* | High-contrast multi-panel anatomy (`50-58%` white + pale slabs) | `Arial` Bold / TNR Math | `apple` (`16`) + `pill` (`50`), crisp `#000000` *(use `0px` on matrices/tables)* | `#7FBAFF`, `#F29B9E`, `#FFECC1`, `#BCDBA6`, `#EBEBEB` |
| **`editorial_narrative`** | Dual-hue editorial cards & soft elevation (`58-72%` white) | `Times New Roman` or `Arial` / TNR Math | `geometric`/`apple` + `pill_banner`, `soft_shadow=True` | Emerald `#346959`, plum `#6B4C88`, teal `#2B7A78` framing + clean cards |
| **`editorial_warm`** *(`editorial_pipeline`)* | Warm multi-stage storyboard (`65-75%` white) | `Comic Sans MS` / TNR Math | `apple` (`16`), tinted dashed outer stages | Warm ivory/terracotta Stage 2 vs. cool ice-blue Stage 1 |
| **`classic_serif_sharp`** *(`swiss_math`)* | Swiss-sharp algorithmic, matrix & hardware precision (`52-62%` white) | Full `Times New Roman` | `sharp` (`0`), hairline `#000000` or `#172B51` | `#BED7EF`, `#FFC025`, `#F87903`, `#65A33F`, grayscale ramps |
| **`scholarly_minimalist`** | LaTeX/TikZ & Transformer minimalism (`70-84%` white) | `Times New Roman` (`default_bold=False`) | `geometric` (`8`), hairline `0.95-1.1px #000000` | Pale `#DCEBF8`, `#FCE4D6`, `#FFF3CC`, `#E2F0D9`, wine `#7C3A45` rail |
| **`isometric_morandi`** | Low-saturation Morandi 3D silicon, prisms & graphs (`55-68%` white) | `Times New Roman` | `sharp`/`geometric`, crisp ink or borderless 3D faces + sunlit zoom | Slate-teal `#547996`, terracotta `#C96D42`, sage `#5B8466`, sand `#EFE4D2`, cream `#FDF8EC` |
| **`clean_modern`** *(`morandi_contrast`, `embodied_hybrid`)* | Clean borderless washes, radial halos, Bento & real media (`60-72%` white) | `Helvetica, Arial` / TNR Math | `sharp` or `geometric`, hairline ink or `stroke="none"` | `#83CAEB`, `#FFD0D7`, `#F3B183`, `#EDE3FF`, `#8ED973` |
| **`crisp_systems`** *(`modern_systems`)* | Open-canvas systems & heat-gradient memory hierarchies (`68%+` white) | `Times New Roman` or `Arial` | `sharp` (`0`), hairline `#18181B` or `#172B51` | Sunlit gold `#FEF3B0`, apricot `#FCD59C`, coral `#F8ABA6`, rose `#D46A6A`, seafoam `#99F6E4` |

- **Color-Blind-Safe Constant**: Import `OKABE_ITO_PALETTE` (`orange #E69F00`,
  `sky_blue #56B4E9`, `bluish_green #009E73`, `yellow #F0E442`, `blue #0072B2`,
  `vermilion #D55E00`, `reddish_purple #CC79A7`, `black #000000`).
- **Composable `theme_overrides` Example**:
  ```python
  d = Diagram(width=1180, height=528, profile="isometric_morandi", theme_overrides={
      "font_family": "Times New Roman", "corner_mode": "sharp", "arc_size": 0,
      "stroke_color": "#18181B", "stroke_width": 0.95, "default_bold": False,
  })
  ```
- **Multi-Figure Paper Style Lock**: Reuse one 5-key `PAPER_STYLE_LOCK` dict
  (`profile`, `theme_overrides`, `panel_labels`, `accent_hex`, `arrow_style`)
  across all figures in the same manuscript so a paper reads as one coherent visual world.
