# Zero-AI-Taste CCF-A Visual Grammar & 5 Canonical Surface Profiles

Calibrated from pixel-level quantitative analysis of 3 gold benchmark figures
(`Gold #1` CCF-Adapter, `Gold #2` Handdrawn RL, `Gold #3` Knowledge Mining) and
10 curated S-tier 2025-2026 CCF-A figures (CVPR, ICCV, AAAI, EMNLP, NeurIPS,
ICML, arXiv systems/VLA/diffusion papers).

---

## 1. Seven Zero-AI-Taste Visual Iron Laws

Why legacy LLM diagrams look unmistakably like cheap "AI slop": they collapse
into Tailwind UI defaults — washed-out Slate (`#475569`/`#64748B`) 1.1px
strokes, Inter-only text, timid `6-10px` rounded rectangles, flat 100-level
pastel fills with 500-level borders, white sticker boxes clipping arrows, icons
trapped inside white circles, and bloated dashed bottom legends. Break every
single one of those habits with these seven empirical laws:

1. **Crisp Pure-Black / Deep-Ink Structural Skeleton (`#000000` x `1.5-1.9px`)**:
   Across all 13 top-conference benchmarks, 100% of primary ink and structural
   linework is pure `#000000` (or deep ink `#19212D`) at authoritative
   `1.5-1.9px` logical stroke width (`2-3px` at print resolution). Pure black
   stays razor-sharp at 2-column print scale; washed-out Tailwind Slate lines
   blur into low-contrast gray haze.
2. **Bimodal Color Separation (Borderless Ultra-Pale Backing Slabs + Vivid Focal Blocks)**:
   Split color strictly into two poles instead of painting the entire canvas in
   flat mid-pastel boxes:
   - **Structural Grouping (`backing_slab`)**: Borderless (`stroke=none`) or
     whisper-light dashed containers with ultra-high value and minimal chroma
     (`V > 0.94`, `S = 0.04-0.12`), e.g., `#FFEFE9`, `#E6F0FA`, `#E4F1DB`,
     `#F1F2F1`, `#F3F7FC`, `#F6FFFB`.
   - **Core Functional & Innovation Blocks**: High-clarity, decisive fills
     (`p90_S = 0.50-0.85`), e.g., sky blue `#7FBAFF`, coral `#F29B9E`, emerald
     `#65A33F`, amber `#FFC025`, vivid orange `#F87903`, signal mint `#C0E7B8`,
     or cyan `#83CAEB`. Reserve vibrant color for mechanisms and innovations;
     keep baseline infrastructure neutral white or silver-gray.
3. **Polarized Corner Geometry (`0px sharp` / `16-18px Apple` / `50% pill`)**:
   Eliminate timid `6-10px` AI-default corners. Commit decisively to a geometry:
   - **`sharp` (`rounded=0`)**: Pure 0px right angles for matrix algebra,
     continual learning, and formal systems (`classic_serif_sharp`; crisp `4px`
     industrial chamfer in `crisp_systems`).
   - **`apple` (`absoluteArcSize=1;arcSize=16..18`)**: Generous, distortion-free
     corner arcs for architectural containers, slabs, and multi-line modules.
   - **`pill` (`arcSize=50`)**: True semicircular capsules for compact operators
     (`Adapter`, `LayerNorm`, `GELU`, `CCF Adapter`, stage tags).
4. **Authentic Body Font Differentiation + Mandatory `Times New Roman` Math + Publication Scale**:
   Break all-Inter homogeneity by matching typography to paper genre: bold
   `Arial` for high-impact CV/multimodal systems, full-figure `Times New Roman`
   for LaTeX-native theory/matrix figures, warm `Comic Sans MS` for editorial
   Agent/RL narratives, or crisp `Helvetica, Arial` for modern 3D/diffusion/VLA
   architectures. **Always render mathematical symbols and equations in genuine
   `Times New Roman`** via `math_label()` (italic scalar variables, upright bold
   vectors `\mathbf`, bold-italic tensors `\boldsymbol`, script losses
   `\mathscr{L}`, blackboard sets `\mathbb{R}`, stacked `\dfrac`). Enforce
   generous print-ready sizes on `1500-1700px` canvases: **L1 Panel Title**
   `18px Bold`, **L2 Module Node** `14-14.5px Bold`, **L3 Edge / Inline Key**
   `12-12.5px`, **L4 Dense Card / Matrix Tick** `11-11.5px` (hard floor `10.5px`).
5. **Direct-Mounted Multi-Tone Icons & Authentic Evidence (Zero White-Circle Cages)**:
   Mount rich duotone 24x24 academic icons (icy snowflake, vivid crimson-gold
   flame, brass magnifier, print math operators) directly on module corners or
   edges — **never lock icons inside stiff white circular cages**. Pair vector
   modules with real evidence carriers: cascading photo/video frames
   (`stacked_media`), aspect-locked experimental images (`media_frame_slot`),
   syntax-highlighted Prompt/JSON cards (`evidence_card`), grayscale matrices
   (`attention_mask_grid`), 45-deg hatched strips (`hatched_strip`), gradient
   colorbars (`colorbar`), and embedded histograms (`mini_histogram`).
6. **100% Transparent Offset Edge Labels & Borderless Minimal Inline Keys**:
   - **Edges**: Every arrow and bus stub defaults to `labelBackgroundColor=none`
     with automatic perpendicular offset (`(0, -10)` above horizontal lines,
     `(12, 0)` beside vertical lines). Never stamp opaque `#FFFFFF` sticker
     boxes across arrows or neighboring node outlines (preventing label-cutout
     collisions such as the classic `KV Gen` clipping failure).
   - **Legends**: **Ban bloated bottom dashed legend boxes** that waste 12-15%
     of canvas height repeating self-explanatory node labels. Only explain
     non-obvious glyphs (e.g., frozen snowflake, trainable flame, hatched fused
     prompt, circled sum/star operator) using a compact borderless `inline_key`
     tucked cleanly into a natural corner or header strip.
7. **Zero Dead Voids, Golden Aspect Ratios & Anti-AI-Slop Redlines**:
   - Target `AR 1.80-2.55` for 2-column panoramas (`1480x700-1720x760`),
     `AR 1.40-1.75` for multi-panel overviews (`1568x1080`, `1804x1076`), and
     `AR 0.85-1.25` for 1-column stacks; never emit `> 3.2` ant-text strips.
   - Snap to the 8px grid, keep quadrant whitespace balanced (no `> 20%` dead
     corners), follow one primary axis (L->R or B->T), spread multi-edge ports,
     and keep uniform plain rectangles `< 50%` of visual elements.
   - **Hard Bans**: Card left accent stripes, heavy drop shadows (`shadow=1`),
     neon glow, informal cartoon clipart/emojis, baked raster text, and flat
     Tailwind gray-blue clones.

---

## 2. Five Canonical Zero-AI-Taste Surface Profiles

Exact calibrated HEX tokens implemented in `scripts/drawio_kit.py`:

| Profile ID *(Legacy Alias)* | Benchmark DNA | Body Font / Math Font | Corners (`arc_size`) | Default Stroke & Ink | Backing Slabs (`backing_colors`) | Signature Semantic Roles (Fill / Stroke / Font) | Target Disciplines |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`vivid_academic`** *(`ccf_precision`)* | Gold #1 CCF-Adapter, CronusVLA, ReCast | `Arial` (Bold) / `Times New Roman` | `apple` (`16`) + `pill` (`50`), zone `18` | `1.8px` `#000000` (zone `1.6px`) | Borderless `#FFEFE9` (warm/pink), `#E6F0FA` (cool/blue), `#E4F1DB` (green), `#FFF8E7` (amber), `#F3EEFA` (lavender), `#F1F2F1` (neutral) | `primary` `#7FBAFF`/`#000`, `secondary` `#F29B9E`/`#000`, `accent` `#FFECC1`/`#000`, `accent_alt` `#FFF3B0`/`#000`, `warm_pill` `#F3B59B`, `cool_pill` `#BDDCF7`, `beige_pill` `#EFDECF`, `success` `#BCDBA6`, `lime` `#E5F3A6`, `lemon` `#FEFCC1`, `neutral` `#EBEBEB`, `coarse_box` `#FFF9F3`/`#EB918B`, `fine_box` `#EFF6F9`/`#6089BD`, `danger` `#FFF0F0`/`#C00000` | Flagship CV, multimodal architectures, adapters, Transformer/module zoom anatomy |
| **`classic_serif_sharp`** *(`swiss_math`)* | Gold #3 Knowledge Mining, Metis Fig2 | `Times New Roman` / `Times New Roman` | `sharp` (`0`), inner zone `8` | `1.5px` `#000000` (inner dashed `#737373`) | `#F8F8F8` (neutral), `#F2F2F2` (inner), `#FDF6EE` (warm), `#EEF4FB` (cool), `#F1F6EC` (green), `#FBF7E9` (amber) | `primary` `#BED7EF`/`#000`, `secondary` `#D7DDEC`/`#000`, `accent` `#FFC025`/`#000`, `accent_org` `#F87903`/`#000`, `success` `#65A33F`/`#000`, `neutral` `#F1F2ED`/`#000`, `hist_bar` `#D2D2E6`/`#000`, `domain_prev/cur/next` `#D2CECF`/`#DBE4F2`/`#E5ECDE`, `danger` `#FCE8E8`/`#B5150B`; 3-step green/yellow/orange ramps & 45-deg `hatched_presets` | Theory, continual learning, prompt mining, matrix derivations, math-dense algorithms |
| **`editorial_warm`** *(`editorial_pipeline`)* | Gold #2 Handdrawn RL, VideoSearcher, Metis | `Comic Sans MS` / `Times New Roman` | `apple` (`16`) + `pill` (`50`), zone `18` | `1.6px` semantic colored strokes; edges `#7F7F7F` | `#FEFBF6` (warm), `#EBF2FC` (cool), `#EEF7E8` (green), `#F2F2F2` (neutral), `#FBE9EB` (rose), `#FEF3CF` (amber) | `primary` `#EBF5FE`/`#4C72A0`/`#1B4F72`, `primary_hi` `#DAE1F4`/`#205E93`, `secondary` `#FBE1D4`/`#C09C89`, `accent` `#FEFBF6`/`#D4A790`/`#D97228`, `success` `#FFFFFF`/`#6A884E`, `success_bg` `#EEF5E9`/`#6A884E`, `neutral` `#F2F2F2`/`#7E7E7E`, `danger` `#FFFFFF`/`#B5150B`/`#B5150B`, `purple` `#F5F2F7`/`#6762E3`, `highlight` `#E6F0F9`/`none` | LLM Agents, RLHF/RLVR pipelines, data synthesis, RAG/search traces, GUI & video agents |
| **`clean_modern`** *(`morandi_contrast`, `embodied_hybrid`)* | Z-Image Fig10, RayZer Fig3, MinerU2.5, EponaX | `Helvetica, Arial` / `Times New Roman` | `apple` (`18`), zone `22`, `pill` (`50`) | `1.4px` `#19212D` (zone `1.3px`) | `#F3F7FC` (cool), `#F6FFFB` (mint), `#FAF6FF` (lavender), `#FFF7F2` (warm), `#F2F2F2` (neutral), `#FAFAFA` (grid) | `primary` `#83CAEB`/`#19212D`, `primary_lt` `#D2DDFF`, `secondary` `#FFD0D7`, `orchid` `#E49EDD`/`#D76DCC`/`#FFF`, `accent` `#F3B183`, `cream` `#FFF0DC`, `success` `#8ED973`/`#47B636`/`#FFF`, `success_lt` `#BAD6A9`, `purple` `#EDE3FF`, `neutral` `#D9D9D9`, `danger` `#FFE3E6`/`#C00000`, `card` `#FFFFFF`/`#314B70` | Diffusion, world models, 3D/4D reconstruction, embodied VLA, VLM & paradigm comparisons |
| **`crisp_systems`** *(`modern_systems`)* | DeepSeek-V3.2 Fig2, ReCast, OSDI/SOSP MLSys | `Arial, Helvetica` / `Times New Roman` | `sharp` (`4`), zone `10` | `1.6px` `#000000` (zone `1.4px`) | 70%+ `#FFFFFF` ground + `#F1F2F1` (neutral), `#EFF4FA` (cool), `#EFF9ED` (green), `#FBF4F0` (warm) | `baseline` `#FFFFFF`/`#000`, `neutral` `#CFD2D5`/`#000`, `primary` `#C0E7B8`/`#000` (signature innovation green), `primary_hi` `#DAFB84`/`#000`, `success` `#C0E7B8`/`#2F701A`, `secondary` `#D7E2EB`/`#162C51`, `accent` `#2D75B6`/`#162C51`/`#FFF`, `danger` `#FFFFFF`/`#C00000`, `purple` `#E8E4F3`/`#3F3A68`; semantic arrows `baseline` `#000`, `innovation` `#9EDB95`, `control` `#2D75B6`, `gradient` `#C00000` | MLSys, LLM serving, KV-cache & sparse attention kernels, distributed training, security & HW stacks |

> **Profile Diversity Rule**: Never use the same profile across unrelated papers.
> Match `classic_serif_sharp` to matrix/theory papers, `editorial_warm` to
> Agent/RL/data narratives, `clean_modern` to 3D/diffusion/VLA media-rich
> pipelines, `crisp_systems` to white-ground + single-accent systems figures,
> and `vivid_academic` to bold multi-panel vision/architecture anatomy.

---

## 3. Domain-to-Topology Routing Matrix

| Domain / Figure Role | Recommended Topology | Target AR | Canonical Profile | Signature Primitives |
| :--- | :--- | :---: | :--- | :--- |
| Flagship CV / Multimodal Overview + Zoom | Top macro `(a)` + bottom `(b)(c)(d)` zoom slabs | `1.4-2.3` | `vivid_academic` | `backing_slab`, `box(corner="pill")`, `trapezoid_codec`, `zoom_callout_cone`, `stacked_media`, `inline_key` |
| Theory / Continual / Matrix-Dense Method | Framed panels + sharp matrices + histograms | `1.5-1.9` | `classic_serif_sharp` | `attention_mask_grid`, `hatched_strip`, `colorbar`, `mini_histogram`, `bracket_label`, `math_label` |
| LLM Agent / RLVR / Data Synthesis Pipeline | 3-4 stage dashed flow + underlined headers + evidence | `1.9-2.5` | `editorial_warm` | `zone_panel(title_underline=True)`, `evidence_card`, `box(corner="pill")`, `llm-spark`/`doc-search`/`book-bulb` |
| Diffusion / World Model / 3D / VLA Hybrid | Clean pastel washes + framed real media + stacks | `1.8-2.6` | `clean_modern` | `backing_slab`, `media_frame_slot`, `stacked_media`, `stacked_layers`, `token_strip`, `rob-*`/`sci-*` |
| MLSys / Inference / Sparse Attention / HW | White ground + silver baseline + single-hue innovation path | `1.5-2.2` *(or `0.9-1.2`)* | `crisp_systems` | `zone_panel(section_tag=...)`, `swimlane_band`, `bus_backbone_router`, `mini_histogram`, `hw-*`/`net-*` |
