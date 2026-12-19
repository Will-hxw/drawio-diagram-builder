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
4. **Figure-Scale Adaptation, Font-to-Canvas Scale Law & Direct Labeling**:
   Not every paper figure is a 100-box full-width architecture — many iconic
   top-venue figures are **compact, focused single-column or half-page
   component, kernel, or hardware block diagrams** (e.g.,
   `scholarly_serif_glic.png`, `sparse_kernel_single_accent.png`,
   `hardware_block_cxl_pim.png`). Anchor layout to journal column budgets
   (`Nature/IEEE` single column `89 mm` -> `AR 0.85-1.25`; 1.5-col `120-136 mm`
   -> `AR 1.40-1.75`; double column `182-184 mm` -> `AR 1.80-2.55`; never
   `> 3.2` ant-text strips) and venue panel markers (`Nature` lowercase bold
   `a, b`; `Science` uppercase bold `A, B`; CS/IEEE `(a), (b)`).
   - **Hard Font-to-Canvas Scale Law**: Match canvas width tightly to figure
     scope — **compact local/component/kernel/hardware figures `900-1250px`
     wide**; **dense multi-panel main frameworks `1250-1520px` wide** (never
     bloated `1650px+` canvases with `10-12px` ant text). Size typography
     generously at **`~1.4%-2.2%` of canvas width** (`15-22px` module labels,
     `18-26px` panel headers, `13-16px` math/annotations) hugged snugly by
     compact boxes, keeping every scale equally dense, crisp, and tight with
     zero hollow padding. Label streams directly rather than forcing
     lookup-table legends.

---

## 2. Seven Composable Visual Design Axes

Instead of picking a canned skin, compose each figure freely across these
**seven orthogonal axes**:

| Design Axis | Composable Publication Spectrum (Mix Freely per Paper) | Craft Guidance |
| :--- | :--- | :--- |
| **1. Figure Scope & Breathing Space** | **Compact focused** (`900-1250px`: component, kernel, hardware) vs. **dense multi-panel** (`1250-1520px`) · Open `#FFFFFF` (`65-82%` ground) · Warm paper `#FBF7F3` · Pale slabs (`52-65%` white) | Never bloat canvases past `1520px` or pad compact figures into oversized rectangles. Target `52-80%` crisp ground with tight, high-craft packing at every scale — zero hollow voids or wall-to-wall candy soup. |
| **2. Color Temperature & Saturation** | **Morandi low-saturation** (`SatMean 12-22%`) · **Monochrome + single focal accent** (DeepSeek / Anthropic) · **Dual-hue narrative** · **Soft gradients & warm radial focal glows** · **Vivid focal fills** on pale slabs · **Okabe-Ito** | Match saturation to narrative density: vivid focal blocks or radial glows work when framed by ample crisp ground; kernels and hardware shine with monochrome + 1-2 crisp role hues. Never ship washed-out pale Tailwind/SaaS pastel boxes as "minimalism". |
| **3. Typography, Scale & Weight** | **Full scholarly serif** (`Times New Roman`) · **Serif headers + clean sans body** · **Humanist sans** (`Trebuchet MS`, `Helvetica`, `Arial`) · **Warm narrative** · **Monospace code accents** | Obey the **Font-to-Canvas Scale Law** (`~1.4-2.2%` canvas width: `15-22px` labels, `18-26px` headers, `13-16px` math/annotations). Use natural Regular-vs-Bold contrast (never all-bold everywhere) and genuine `Times New Roman` math via `math_label()`. |
| **4. Stroke, Surface & Elevation** | **Delicate `1.0-1.3px` tinted borders** (20-30% darker than fill) · **Hairline `#000000`/`#2D3748` (`1.0-1.25px`)** · **Crisp `#000000` (`1.5-1.8px`)** · **Borderless fade-to-white gradients & radial glows** · **Subtle soft elevation** (`soft_shadow=True`) · **45-deg hatching** | **Never force heavy `1.8px #000000` cages on every diagram.** Pair high-contrast crisp ink with sharp/scholarly figures and delicate tinted borders or soft elevation with editorial figures. Ban harsh default `shadow=1` drop shadows. |
| **5. Corner & Functional Geometry** | **Strict `0px` sharp** (matrices, formal math, hardware blocks) · **Clean uniform `6-10px` geometric** (*Attention Is All You Need* / DeepMind / Anthropic) · **Deliberate hierarchy** (`0px` sharp vs. `14-18px` apple vs. `50%` pill) + **functional silhouettes** | Encode computation directly in shape: trapezoids = encode/decode projections (`trapezoid_codec`); bowties = LoRA/low-rank adapters (`bowtie_adapter`); chevrons = continual task flows (`chevron_step`); 3D cuboids/cylinders/prisms = tensors/modules (`tensor_cuboid`). |
| **6. Container & Framing Language** | **Open canvas (zero outer cages)** · **Single vertical dashed `divider_line`s** · **Borderless pale `backing_slab`s** · **Solid `pill_banner` / numbered stage headers** · **Top-level `left_bar` serif headers** · **Colored dash-dot swimlanes** · **Dashed `zoom_callout_cone`s** | Retire the cookie-cutter "(a)(b)(c)(d) gray dashed pastel box" habit. Choose the lightest container that clarifies boundaries; reserve `left_bar` for top-level zone headers only (never arbitrary per-card UI accent bars). |
| **7. Arrow Grammar & Visual Encodings** | **Orthogonal crisp lines** · **Smooth semantic curves** · **Hollow/tinted macro `block_arrow`s** · **Residual bypass rails** (`residual_skip`) · **High-density scientific primitives** (`< 45%` plain text rectangles) | Keep plain text boxes strictly `< 45%` of visual elements. Translate algorithms into matrices (`attention_mask_grid`), sparkplots/histograms, micro-graphs, stacked multi-head vectors, switch gates, 3D cuboids/prisms, bowties, diagonally hatched dataset cards, or real media. |

---

## 3. Universal Anti-Slop Invariants vs. Explicitly Celebrated Craft

High taste means distinguishing **universal visual defects** from **legitimate
editorial variety**:

### Universal Hard Vetoes (Apply to Every Discipline & Style)
- **Zero Ant-Text on Bloated Canvases**: Never place `10-12px` text inside
  bloated `1650px+` canvases or oversized hollow boxes. Enforce `900-1250px`
  (compact) or `1250-1520px` (multi-panel) with `15-22px` labels (`~1.4-2.2%`
  of canvas width) hugged snugly by compact boxes.
- **Zero Two-Tier SaaS Subtitle Cards (Zero Tolerance)**: Never stack a bold
  title above a regular/muted subtitle inside module boxes — catch even subtle
  regressions (`<b>Grounded Answer</b><br/>Faithfulness >= 96%` or
  `<b>Intent & Topology</b><br/>Alignment`). Use compact single-tier labels.
- **Zero Pale AI-SaaS Dashboard Clones**: Explicitly reject washed-out pale
  Tailwind/SaaS pastel boxes (`#DBEAFE`/`#D1FAE5`/`#FFEDD5` with faint strokes
  and giant empty margins) masquerading as "minimalism", as well as choked
  5-color candy-soup clones or `> 45%` text-box flowcharts.
- **Zero Figure-Level Top Banner Titles & Zero Software Arrow Legends**: The
  title belongs in LaTeX `Figure N:` (use clean sub-panel markers `a, b` /
  `A, B` / `(a), (b)` or stage tags). Never add generic software arrow legends
  (`-> Sync`, `--> Async`, `-> Data Path`).
- **Zero White-Box Edge Cutouts & Zero Arrow-Over-Text / Arrow-Through-Box**:
  Always set `labelBackgroundColor=none` with perpendicular `label_offset`. Keep
  every shaft and arrowhead clear of all text, pills, and unrelated boxes, and
  verify causal arrowhead orientation end-to-end.
- **Pure-Color Borderless Pictorial Icons vs. Pure-Ink Math Glyphs**: Use clean
  **pure-color borderless flat/multi-tone silhouettes** for pictorial icons
  (status, reward, modality, agent, hardware, robotics — zero thick dark
  `#1E293B` cartoon sticker outlines and zero white-circle cages); reserve
  crisp pure `#000000` line-art strictly for math/circuit operators (`op-*`,
  `pos-sinusoid`, `bowtie-adapter`, `switch-gate`).

### Explicitly Celebrated Publication Craft (Never Penalize)
- Delicate `1.0-1.3px` tinted borders and zero-black editorial palettes (when
  paired with generous `15-22px` legible text and tight box fit — never pale
  washed-out SaaS cards).
- Restrained Morandi, DeepMind, Anthropic, and *Attention Is All You Need*
  minimalism with `65-84%` crisp white ground.
- Clean uniform `6-10px` geometric corners when consistent across the figure.
- Subtle low-opacity card elevation (`soft_shadow=True`), borderless fade-to-white
  gradients, warm radial focal glows, diagonally hatched dataset cards, and
  top-level `left_bar` serif section headers.
- Natural Regular-vs-Bold typographic contrast (Regular body labels with Bold
  panel headers or key anchors).
- Compact symbol/bus keys (`<= 6-8%` canvas height/area, borderless `inline_key`
  or crisp thin corner box) when clarifying `>= 3` genuinely non-obvious shapes,
  hatchings, glyphs, or physical hardware bus protocols.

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
  d = Diagram(width=1240, height=600, profile="scholarly_minimalist", theme_overrides={
      "font_family": "Helvetica, Arial", "corner_mode": "geometric", "arc_size": 8,
      "stroke_color": "#334155", "stroke_width": 1.15, "default_bold": False,
  })
  ```
- **Multi-Figure Paper Lock**: When authoring `Fig. 1-N` for one paper, reuse a
  5-key `PAPER_STYLE_LOCK` dict (`profile`, `theme_overrides`, `panel_labels`,
  `accent_hex`, `arrow_style`) across figure scripts for journal-grade coherence.
