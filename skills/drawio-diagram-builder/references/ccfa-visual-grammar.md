# Composable Publication Aesthetics & Scientific Visual Grammar

Publication aesthetics across *Nature*, *Science*, NeurIPS, CVPR, ICLR, ICML,
ACL, OSDI/SOSP, and RSS **never collapse into a fixed number of rigid presets**
(not 5, not 6, not 10). Real flagship figures are composed situationally across
**independent visual design axes** so every visual choice amplifies the paper's
core scientific claim.

---

## 1. First-Principles Foundation (*Nature Methods* & Data-Ink)

Every high-taste scientific figure obeys four discipline-agnostic laws:

1. **Salience Matches Relevance (Bang Wong, *Nature Methods*)**: Visual weight
   (contrast, saturation, stroke thickness, spatial isolation) must track
   scientific importance. Background groupings recede into crisp whitespace or
   ultra-pale washes; only the paper's novel mechanism claims peak visual focus.
2. **Gestalt Before Cages**: Establish hierarchy through alignment, proximity,
   shared geometry, and borderless pale slabs (`V > 0.94`) before reaching for
   nested boxes. Keep negative space generous (`52-80%` open canvas ground) so
   the reader grasps the backbone in `< 5s`.
3. **Color Restraint & Double Encoding**: Limit semantic hue families to 2-4
   roles (or monochrome + 1 focal accent). Never rely on red-vs-green alone —
   pair color with line style (solid vs. dashed), icon, shape, or luminance
   contrast; use `OKABE_ITO_PALETTE` whenever strict color-blind safety is needed.
4. **Publication Scale & Direct Labeling**: Anchor layout to journal column
   budgets (`Nature/IEEE` single column `89 mm` -> `AR 0.85-1.25`; 1.5-col
   `120-136 mm` -> `AR 1.40-1.75`; double column `182-184 mm` -> `AR 1.80-2.55`;
   never `> 3.2` ant-text strips). Match panel labels to venue convention
   (`Nature` lowercase bold `a, b`; `Science` uppercase bold `A, B`; CS/IEEE
   `(a), (b)`). On `1460-1700px` canvases, keep labels legible at print scale
   (`L1 18px`, `L2 14-15px`, `L3 12-13px`, `L4 11-11.5px`; hard floor `10.5px`)
   and label streams directly rather than forcing lookup-table legends.

---

## 2. Seven Composable Visual Design Axes

Instead of picking a canned skin, compose each figure freely across these
**seven orthogonal axes**:

| Design Axis | Composable Publication Spectrum (Mix Freely per Paper) | Craft Guidance |
| :--- | :--- | :--- |
| **1. Canvas Breathing Space** | Open crisp `#FFFFFF` (`65-82%` ground) · Warm paper `#FBF7F3` · Ultra-pale borderless slabs (`52-65%` white) | Target `52-80%` crisp ground (unless large real photos dominate). Never choke the canvas (`< 42%` ground) with wall-to-wall tinted boxes and 5-color rainbow soup. |
| **2. Color Temperature & Saturation** | **Morandi low-saturation** (`SatMean 12-22%`) · **Monochrome + single focal accent** (DeepSeek / Anthropic) · **Dual-hue narrative** (emerald vs. violet, teal vs. plum) · **Soft fade-to-white gradients** (`gradient_color="white"`) · **Vivid focal fills** on pale slabs · **Okabe-Ito** color-blind-safe | Match saturation to narrative density: vivid focal blocks work only when surrounded by ample white ground and borderless pale slabs; systems and theory shine with monochrome + 1 innovation hue. |
| **3. Typography & Weight Hierarchy** | **Full scholarly serif** (`Times New Roman`) · **Serif headers + clean sans body** · **Humanist sans** (`Trebuchet MS`, `Helvetica`, `Arial`) · **Warm narrative** · **Monospace code accents** | Use **natural Regular-vs-Bold contrast** — reserve Bold for headers and key anchors; never shout all-bold across every sub-label. Render all math, Greek, vectors, and loss symbols in genuine `Times New Roman` via `math_label()`. |
| **4. Stroke, Surface & Elevation** | **Delicate `1.0-1.3px` tinted borders** (20-30% darker than fill) · **Hairline `#000000`/`#2D3748` (`1.0-1.25px`)** · **Crisp `#000000` (`1.5-1.8px`)** · **Borderless fade-to-white gradient cards** · **Subtle soft card elevation** (`soft_shadow=True`) · **45-deg hatching & ghost opacity** | **Never force heavy `1.8px #000000` cages on every diagram.** Tinted hairline borders, borderless soft gradients, and low-opacity card elevation produce editorial polish without visual heaviness. Ban harsh default `shadow=1` drop shadows. |
| **5. Corner & Functional Geometry** | **Strict `0px` sharp** (matrices, formal math, hardware tiers) · **Clean uniform `6-10px` geometric** (*Attention Is All You Need* / DeepMind / Anthropic) · **Deliberate hierarchy** (`0px` sharp vs. `14-18px` apple vs. `50%` pill) + **functional silhouettes** | Encode computation directly in shape: trapezoids = encode/decode projections (`trapezoid_codec`); bowties = LoRA/low-rank adapters (`bowtie_adapter`); chevrons = continual task flows (`chevron_step`); 3D cuboids/cylinders/prisms = tensors/modules (`tensor_cuboid`). |
| **6. Container & Framing Language** | **Open canvas (zero outer cages)** · **Single vertical dashed `divider_line`s** · **Borderless pale `backing_slab`s** · **Solid `pill_banner` headers** · **Top-level `left_bar` serif headers** · **Colored dash-dot swimlanes + optimization brackets** · **Dashed `zoom_callout_cone`s** | Retire the cookie-cutter "(a)(b)(c)(d) gray dashed pastel box" habit. Choose the lightest container that clarifies boundaries; reserve `left_bar` for top-level zone headers only (never arbitrary per-card UI accent bars). |
| **7. Arrow Grammar & Visual Encodings** | **Orthogonal crisp lines** · **Smooth semantic curves** · **Hollow/tinted macro `block_arrow`s** · **Residual bypass rails** (`residual_skip`) · **High-density scientific primitives** (`< 45%` plain text rectangles) | Keep plain text boxes strictly `< 45%` of visual elements. Translate algorithms into matrices (`attention_mask_grid`), sparkplots (`mini_sparkplot`), trajectory chains (`node_chain`), 3D cuboids/prisms, similarity graphs, coding trees, bowties, Paged KV grids, or real media. |

---

## 3. Universal Anti-Slop Invariants vs. Explicitly Celebrated Craft

High taste means distinguishing **universal visual defects** from **legitimate
editorial variety**:

### Universal Hard Vetoes (Apply to Every Discipline & Style)
- **Zero Two-Tier SaaS Subtitle Cards**: Never stack a big bold heading over a
  tiny muted subtitle inside every module box; use clean, compact single-tier
  labels hugged snugly by their boxes (zero hollow desert rectangles).
- **Zero Figure-Level Top Banner Titles**: The title lives in LaTeX `Figure N:`.
  Use only clean sub-panel markers (`a, b` / `A, B` / `(a), (b)`) or stage tags.
- **Zero Arrow Legends**: Never draw a legend explaining line styles (`-> Sync`,
  `--> Async`, `-> Control`). Make flow semantics clear via layout, color, and
  transparent inline labels.
- **Zero White-Box Edge Cutouts & Zero Arrow-Over-Text / Arrow-Through-Box**:
  Always set `labelBackgroundColor=none` with perpendicular `label_offset`. Keep
  every shaft and arrowhead clear of all text, pills, and unrelated boxes, and
  verify causal arrowhead orientation end-to-end.
- **Zero Choked Candy-Soup Clones & Zero Text-Box Flowchart Disease**: Never
  stamp the same 5 high-saturation colors onto unrelated domains or fill `> 45%`
  of a figure with uniform text-plus-sticker rectangles.
- **Direct-Mounted Icons**: Mount 24x24 duotone icons directly on corners/edges
  with zero stiff white-circle cages.

### Explicitly Celebrated Publication Craft (Never Penalize)
- Delicate `1.0-1.3px` tinted borders and zero-black editorial palettes.
- Restrained Morandi, DeepMind, Anthropic, and *Attention Is All You Need*
  minimalism with `65-84%` crisp white ground.
- Clean uniform `6-10px` geometric corners when consistent across the figure.
- Subtle low-opacity card elevation (`soft_shadow=True`), borderless fade-to-white
  gradients, and top-level `left_bar` serif section headers.
- Natural Regular-vs-Bold typographic contrast (Regular body labels with Bold
  panel headers or key anchors).
- Compact symbol-only legends (`<= 6-8%` canvas height/area, borderless
  `inline_key` or crisp thin corner box) when clarifying `>= 3` genuinely
  non-obvious shapes, hatchings, or glyphs.

---

## 4. Open Composable Starter Seeds (`drawio_kit.py`) & `theme_overrides`

The 8 Starter Seeds in `scripts/drawio_kit.py` are **calibrated starting points**
to accelerate setup — override any axis freely via `theme_overrides`:

| Starter Seed *(Legacy Alias)* | Visual Voice & Ground | Font / Weight | Corners & Stroke | Signature Role Palette |
| :--- | :--- | :--- | :--- | :--- |
| **`vivid_academic`** *(`ccf_precision`)* | High-contrast multi-panel anatomy (`50-58%` white + pale slabs) | `Arial` Bold / TNR Math | `apple` (`16`) + `pill` (`50`), `1.8px #000` | `#7FBAFF`, `#F29B9E`, `#FFECC1`, `#BCDBA6`, `#EBEBEB` |
| **`editorial_narrative`** | Dual-hue editorial cards & soft elevation (`58-72%` white) | `Trebuchet MS` / TNR Math | `apple` (`14`) + `pill_banner`, `1.15px` tinted, `soft_shadow=True` | Emerald `#346959`/`#E9F4EE`, plum `#6B4C88`/`#F3EDF9`, teal `#2B7A78` |
| **`editorial_warm`** *(`editorial_pipeline`)* | Warm approachable multi-stage storyboard (`65-75%` white) | `Comic Sans MS` / TNR Math | `apple` (`16`), `1.6px` semantic strokes, `#7F7F7F` edges | `#EBF5FE`/`#4C72A0`, `#FBE1D4`/`#C09C89`, `#FEFBF6`/`#D4A790` |
| **`classic_serif_sharp`** *(`swiss_math`)* | Swiss-sharp algorithmic & matrix precision (`52-62%` white) | Full `Times New Roman` | `sharp` (`0`), `1.5px #000` | `#BED7EF`, `#FFC025`, `#F87903`, `#65A33F`, grayscale ramps |
| **`scholarly_minimalist`** | LaTeX/TikZ & Transformer minimalism (`70-84%` white) | `Times New Roman` (`default_bold=False`) | `geometric` (`8`), hairline `1.1px #2D3748` | Pale `#DCEBF8`, `#FCE4D6`, `#FFF3CC`, `#E2F0D9`, `#E6E2F5`; wine `#7C3A45` rail |
| **`isometric_morandi`** | Low-saturation Morandi 3D & graph craft (`55-68%` white) | `Times New Roman` / tinted ink | `geometric` (`8`), `1.1px` tinted strokes | Sage `#D3E7E3`/`#6E9A92`, rose `#D6B8B8`, steel `#BBC8D4`, terracotta `#E6C3A5`, olive `#D7DAB9` |
| **`clean_modern`** *(`morandi_contrast`, `embodied_hybrid`)* | Clean pastel washes + real media hybrid (`60-72%` white) | `Helvetica, Arial` / TNR Math | `apple` (`18`), `1.4px #19212D` | `#83CAEB`, `#FFD0D7`, `#F3B183`, `#EDE3FF`, `#8ED973` |
| **`crisp_systems`** *(`modern_systems`)* | Monochrome baseline + crisp innovation accent (`70%+` white) | `Arial, Helvetica` / TNR Math | `sharp` (`4`), `1.6px #000` | `#FFFFFF`/`#CFD2D5` baselines, mint `#C0E7B8`, steel `#D7E2EB`, navy `#2D75B6` |

- **Color-Blind-Safe Constant**: Import `OKABE_ITO_PALETTE` (`orange #E69F00`,
  `sky_blue #56B4E9`, `bluish_green #009E73`, `yellow #F0E442`, `blue #0072B2`,
  `vermilion #D55E00`, `reddish_purple #CC79A7`, `black #000000`) for strict
  accessibility.
- **Free Axis Composition (`theme_overrides`)**: Mix any seed with custom axes:
  ```python
  d = Diagram(width=1560, height=760, profile="scholarly_minimalist", theme_overrides={
      "font_family": "Helvetica, Arial", "corner_mode": "geometric", "arc_size": 8,
      "stroke_color": "#334155", "stroke_width": 1.15, "default_bold": False,
  })
  ```
- **Multi-Figure Paper Lock**: When authoring `Fig. 1-N` for one paper, reuse a
  5-key `PAPER_STYLE_LOCK` dict (`profile`, `theme_overrides`, `panel_labels`,
  `accent_hex`, `arrow_style`) across figure scripts for journal-grade coherence.
