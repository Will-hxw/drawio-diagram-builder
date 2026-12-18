# CCF-A Publication Taste, Visual Grammar & 5 Canonical Surface Profiles

Calibrated from pixel-level study of flagship CCF-A paper figures across CVPR,
ICCV, NeurIPS, ICML, ICLR, AAAI, EMNLP, OSDI/SOSP, and RSS — anchored directly
to the built-in high-resolution exemplars in `assets/exemplars/`.

> **Read This as Design Craft, Not a Mechanical Checklist**: Before drawing a
> single box, open the closest built-in exemplar (`vivid_multipanel.png`,
> `editorial_pipeline.png`, `serif_matrix_mechanism.png`,
> `embodied_hybrid.png`, or `crisp_systems.png` in `assets/exemplars/`) via
> `read_file` and study *why* every component feels unmistakably
> publication-grade: clean single-tier labels tightly hugged by crisp boxes,
> luminous harmonious color, sharp mathematical matrices, purposeful corner
> radii, and zero wasted canvas.

---

## 1. Publication Taste & Zero-AI-Slop Craft Principles

Why default LLM diagrams immediately betray themselves as generic AI output:
they put a giant banner title across the top of the image, fill every module
with a SaaS-style "big bold title + tiny muted subtitle" two-tier card, draw a
legend explaining arrow styles, wrap tiny labels inside huge empty rectangles,
use washed-out Slate (`#64748B`) or muddy gray/garish palettes, draw crude
pastel checkerboards instead of precision matrices, and let arrows graze across
titles. Replace every single one of those habits with genuine CCF-A craft:

1. **Single-Tier Crisp Box Typography (Ban Big-Title + Tiny-Subtitle AI Cards)**:
   - Stacking a large bold heading on line 1 above a small muted/non-bold
     subtitle on line 2 inside every node is the #1 unmistakable AI-slop tell
     (UI-card aesthetics leaking into scientific figures).
   - Study `vivid_multipanel.png`, `editorial_pipeline.png`, and
     `serif_matrix_mechanism.png`: real top-venue modules use **clean,
     single-tier, uniform-weight labels** (1-2 compact lines at generous
     `14-16px` legibility) tightly hugged by compact boxes. Every secondary
     detail (telemetry, action chunks, prompt/JSON lines, matrix ticks) stays
     crisp and effortlessly readable at print scale — never dim micro-captions.
2. **Zero Figure-Level Top Banner Titles Inside the Canvas**:
   - Real CCF-A paper figures **NEVER** place a giant title banner across the
     top of the drawing canvas (e.g., no `"Overview of..."`, `"End-to-End..."`,
     or `"System Architecture..."` header bar). The figure title lives in the
     paper's LaTeX `Figure N:` caption beneath the graphic.
   - Use only clean in-panel sub-figure labels (`(a) ...`, `(b) ...`) or
     compact stage headers where structurally natural.
3. **Zero Arrow Legends & Restrained Borderless Symbol Keys**:
   - **NEVER draw an arrow legend** explaining connector styles (`-> Sync`,
     `--> Async`, `-> Baseline Data`, `-> Control Path`, etc.). Top-venue
     papers make flow semantics self-evident through layout, clean color
     separation, and transparent inline edge labels — never an arrow legend.
   - **Ban bloated bottom dashed legend boxes** that waste 12-15% of canvas
     height repeating module names. Use a compact borderless `inline_key` ONLY
     for genuinely non-obvious symbolic glyphs (e.g., frozen snowflake,
     trainable flame, circled math operator, hatched fused prompt) — and omit
     it entirely when every glyph is already obvious.
4. **Luminous Color Harmony & Crisp Dark Skeleton (`#000000` x `1.5-1.9px`)**:
   - Reject washed-out Slate (`#475569`/`#64748B`), muddy hospital grays, and
     garish neon accents. Study `vivid_multipanel.png` and
     `serif_matrix_mechanism.png`: anchor structure with razor-sharp `#000000`
     (or deep ink `#19212D`) `1.5-1.9px` linework, then pair **borderless
     ultra-pale backing slabs** (`V > 0.94`, `stroke=none`, e.g., `#FFEFE9`,
     `#E6F0FA`, `#E4F1DB`, `#F3F7FC`, `#F6FFFB`) with **luminous, harmonious
     focal fills** (`p90_S = 0.50-0.85`, e.g., sky blue `#7FBAFF`, coral
     `#F29B9E`, emerald `#65A33F`, amber `#FFC025`, warm orange `#F87903`,
     fresh mint `#C0E7B8`, cyan `#83CAEB`).
5. **Purposeful Corner-Radius Grammar (Zero Timid `6-10px` Rounding)**:
   - Study *where* the exemplars place each corner family so every choice feels
     deliberate and refined:
     - **`0px sharp` (`rounded=0`)**: Matrices, dense algorithmic inner blocks,
       formula/token strips, histograms, and formal theory (`classic_serif_sharp`;
       crisp `4px` chamfer in `crisp_systems`).
     - **`16-18px apple` (`absoluteArcSize=1;arcSize=16..18`)**: Major
       architectural modules, multi-line containers, and backing slabs.
     - **`50% pill` (`arcSize=50`)**: Compact operators (`Adapter`,
       `LayerNorm`, `GELU`, stage tags).
   - Never fall back to timid, uniform `6-10px` generic rounding everywhere.
6. **Tight Box-to-Text Ratio Law & Zero Dead White Voids**:
   - Size every box snugly around its text + icon so **text spans 65-85% of box
     width and 55-75% of box height** (`8-14px` horizontal, `6-10px` vertical
     padding). Never strand 1-2 short lines inside a bloated `260x100` box or a
     wide empty capsule.
   - Target golden aspect ratios (`AR 1.80-2.55` 2-col panorama, `1.40-1.75`
     multi-panel, `0.85-1.25` 1-col stack; never `> 3.2` ant-text strips), snap
     to the 8px grid, pack panels tightly with `fit_zone`, and eliminate dead
     white holes (`> 18-20%` blank voids) inside panels or between columns.
7. **Exemplar-Grade Quantitative Primitives, TNR Math & Direct-Mounted Icons**:
   - **High-Craft Matrices & Visual Evidence**: Study `serif_matrix_mechanism.png`
     — render matrices (`attention_mask_grid`) with razor-sharp `#000000`
     cell borders, calibrated grayscale ramps, luminous emerald/amber/gold row
     strips, black-framed gradient `colorbar`, crisp `mini_histogram`, pure
     45-deg `hatched_strip`, cascading `stacked_media`, aspect-locked
     `media_frame_slot`, and authentic `evidence_card`s. Never draw crude
     low-craft pastel checkerboards or fake robots/scenes from plain boxes.
   - **Authentic Fonts & Mandatory `Times New Roman` Math**: Match body font to
     paper genre (`Arial` bold, full `Times New Roman`, warm `Comic Sans MS`,
     or `Helvetica, Arial`), and **always render math via `math_label()` in
     genuine `Times New Roman`** (italic scalars, bold `\mathbf` vectors,
     script `\mathscr{L}`, blackboard `\mathbb{R}`, stacked `\dfrac`). Keep
     print hierarchy generous on `1460-1700px` canvases (`L1 18px Bold`, `L2
     14-16px Bold`, `L3 12-13px`, `L4 11-11.5px`; hard floor `10.5px`).
   - **Direct-Mounted Icons**: Mount duotone 24x24 icons directly on module
     corners/edges — **never lock icons inside stiff white circular cages**.
8. **Zero Arrow-Over-Text, Transparent Offset Labels & Arrowhead-Direction Audit**:
   - **Transparent Edge Labels**: Always use `labelBackgroundColor=none` with
     perpendicular offset (`(0, -10)` horizontal, `(12, 0)` vertical) — never
     opaque `#FFFFFF` sticker cutouts clipping arrows or borders.
   - **Zero Arrow-Over-Text**: Route every connector (primary path, dashed
     cross-panel skip, feedback loop, bus stub) along clean corridors so **zero
     shafts or arrowheads cross, clip, or graze any title, module label,
     equation, or edge label — not even a single letter**.
   - **Mandatory Arrowhead-Direction Audit**: Trace every arrow end-to-end
     against the paper's true dataflow and causal order (`source -> target`,
     exact port placement, strict causal arrowhead orientation) — zero inverted
     or backward arrows.
   - **Hard Bans**: Card left accent stripes, heavy drop shadows (`shadow=1`),
     neon glow, cartoon clipart/emojis, baked raster text, plain rectangles
     `>= 50%` of visual elements, and flat Tailwind gray-blue clones.

---

## 2. Five Canonical Zero-AI-Taste Surface Profiles

Exact calibrated HEX tokens implemented in `scripts/drawio_kit.py`:

| Profile ID *(Legacy Alias)* | Exemplar / Reference DNA | Body Font / Math Font | Corners (`arc_size`) | Default Stroke & Ink | Backing Slabs (`backing_colors`) | Signature Semantic Roles (Fill / Stroke / Font) | Target Disciplines |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`vivid_academic`** *(`ccf_precision`)* | `vivid_multipanel.png` (CCF-Adapter), CronusVLA, ReCast | `Arial` (Bold) / `Times New Roman` | `apple` (`16`) + `pill` (`50`), zone `18` | `1.8px` `#000000` (zone `1.6px`) | Borderless `#FFEFE9` (warm/pink), `#E6F0FA` (cool/blue), `#E4F1DB` (green), `#FFF8E7` (amber), `#F3EEFA` (lavender), `#F1F2F1` (neutral) | `primary` `#7FBAFF`/`#000`, `secondary` `#F29B9E`/`#000`, `accent` `#FFECC1`/`#000`, `accent_alt` `#FFF3B0`/`#000`, `warm_pill` `#F3B59B`, `cool_pill` `#BDDCF7`, `beige_pill` `#EFDECF`, `success` `#BCDBA6`, `lime` `#E5F3A6`, `lemon` `#FEFCC1`, `neutral` `#EBEBEB`, `coarse_box` `#FFF9F3`/`#EB918B`, `fine_box` `#EFF6F9`/`#6089BD`, `danger` `#FFF0F0`/`#C00000` | Flagship CV, multimodal architectures, adapters, Transformer/module zoom anatomy |
| **`classic_serif_sharp`** *(`swiss_math`)* | `serif_matrix_mechanism.png` (Knowledge Mining), Metis Fig. 2 | `Times New Roman` / `Times New Roman` | `sharp` (`0`), inner zone `8` | `1.5px` `#000000` (inner dashed `#737373`) | `#F8F8F8` (neutral), `#F2F2F2` (inner), `#FDF6EE` (warm), `#EEF4FB` (cool), `#F1F6EC` (green), `#FBF7E9` (amber) | `primary` `#BED7EF`/`#000`, `secondary` `#D7DDEC`/`#000`, `accent` `#FFC025`/`#000`, `accent_org` `#F87903`/`#000`, `success` `#65A33F`/`#000`, `neutral` `#F1F2ED`/`#000`, `hist_bar` `#D2D2E6`/`#000`, `domain_prev/cur/next` `#D2CECF`/`#DBE4F2`/`#E5ECDE`, `danger` `#FCE8E8`/`#B5150B`; 3-step green/yellow/orange ramps & 45-deg `hatched_presets` | Theory, continual learning, prompt mining, matrix derivations, math-dense algorithms |
| **`editorial_warm`** *(`editorial_pipeline`)* | `editorial_pipeline.png` (Two-Stage SFT/RL), VideoSearcher, Metis | `Comic Sans MS` / `Times New Roman` | `apple` (`16`) + `pill` (`50`), zone `18` | `1.6px` semantic colored strokes; edges `#7F7F7F` | `#FEFBF6` (warm), `#EBF2FC` (cool), `#EEF7E8` (green), `#F2F2F2` (neutral), `#FBE9EB` (rose), `#FEF3CF` (amber) | `primary` `#EBF5FE`/`#4C72A0`/`#1B4F72`, `primary_hi` `#DAE1F4`/`#205E93`, `secondary` `#FBE1D4`/`#C09C89`, `accent` `#FEFBF6`/`#D4A790`/`#D97228`, `success` `#FFFFFF`/`#6A884E`, `success_bg` `#EEF5E9`/`#6A884E`, `neutral` `#F2F2F2`/`#7E7E7E`, `danger` `#FFFFFF`/`#B5150B`/`#B5150B`, `purple` `#F5F2F7`/`#6762E3`, `highlight` `#E6F0F9`/`none` | LLM Agents, RLHF/RLVR pipelines, data synthesis, RAG/search traces, GUI & video agents |
| **`clean_modern`** *(`morandi_contrast`, `embodied_hybrid`)* | Z-Image Fig. 10, RayZer Fig. 3, MinerU2.5, EponaX | `Helvetica, Arial` / `Times New Roman` | `apple` (`18`), zone `22`, `pill` (`50`) | `1.4px` `#19212D` (zone `1.3px`) | `#F3F7FC` (cool), `#F6FFFB` (mint), `#FAF6FF` (lavender), `#FFF7F2` (warm), `#F2F2F2` (neutral), `#FAFAFA` (grid) | `primary` `#83CAEB`/`#19212D`, `primary_lt` `#D2DDFF`, `secondary` `#FFD0D7`, `orchid` `#E49EDD`/`#D76DCC`/`#FFF`, `accent` `#F3B183`, `cream` `#FFF0DC`, `success` `#8ED973`/`#47B636`/`#FFF`, `success_lt` `#BAD6A9`, `purple` `#EDE3FF`, `neutral` `#D9D9D9`, `danger` `#FFE3E6`/`#C00000`, `card` `#FFFFFF`/`#314B70` | Diffusion, world models, 3D/4D reconstruction, embodied VLA, VLM & paradigm comparisons |
| **`crisp_systems`** *(`modern_systems`)* | DeepSeek-V3.2 Fig. 2, ReCast, OSDI/SOSP MLSys | `Arial, Helvetica` / `Times New Roman` | `sharp` (`4`), zone `10` | `1.6px` `#000000` (zone `1.4px`) | 70%+ `#FFFFFF` ground + `#F1F2F1` (neutral), `#EFF4FA` (cool), `#EFF9ED` (green), `#FBF4F0` (warm) | `baseline` `#FFFFFF`/`#000`, `neutral` `#CFD2D5`/`#000`, `primary` `#C0E7B8`/`#000` (signature innovation green), `primary_hi` `#DAFB84`/`#000`, `success` `#C0E7B8`/`#2F701A`, `secondary` `#D7E2EB`/`#162C51`, `accent` `#2D75B6`/`#162C51`/`#FFF`, `danger` `#FFFFFF`/`#C00000`, `purple` `#E8E4F3`/`#3F3A68`; semantic arrows `baseline` `#000`, `innovation` `#9EDB95`, `control` `#2D75B6`, `gradient` `#C00000` | MLSys, LLM serving, KV-cache & sparse attention kernels, distributed training, security & HW stacks |

> **Profile Diversity & Taste Harmony Rule**: Never force the same palette
> across unrelated papers, and never let systems or VLA figures slip into muddy
> hospital gray or neon glare. When authoring a systems or hybrid figure, pair
> crisp `#000000` borders with luminous borderless pastel slabs and harmonious
> high-contrast focal fills matching the aesthetic refinement of
> `vivid_multipanel.png` and `serif_matrix_mechanism.png`.

---

## 3. Domain-to-Topology Routing Matrix

| Domain / Figure Role | Recommended Topology | Target AR | Canonical Profile | Signature Primitives |
| :--- | :--- | :---: | :--- | :--- |
| Flagship CV / Multimodal Overview + Zoom | Top macro `(a)` + bottom `(b)(c)(d)` zoom slabs | `1.4-2.3` | `vivid_academic` | `backing_slab`, `box(corner="pill")`, `trapezoid_codec`, `zoom_callout_cone`, `stacked_media`, `inline_key` |
| Theory / Continual / Matrix-Dense Method | Framed panels + sharp matrices + histograms | `1.5-1.9` | `classic_serif_sharp` | `attention_mask_grid`, `hatched_strip`, `colorbar`, `mini_histogram`, `bracket_label`, `math_label` |
| LLM Agent / RLVR / Data Synthesis Pipeline | 3-4 stage dashed flow + underlined headers + evidence | `1.9-2.5` | `editorial_warm` | `zone_panel(title_underline=True)`, `evidence_card`, `box(corner="pill")`, `llm-spark`/`doc-search`/`book-bulb` |
| Diffusion / World Model / 3D / VLA Hybrid | Clean pastel washes + framed real media + stacks | `1.8-2.6` | `clean_modern` | `backing_slab`, `media_frame_slot`, `stacked_media`, `stacked_layers`, `token_strip`, `rob-*`/`sci-*` |
| MLSys / Inference / Sparse Attention / HW | White ground + luminous tinted zones + crisp innovation path | `1.5-2.2` *(or `0.9-1.2`)* | `crisp_systems` | `zone_panel(section_tag=...)`, `swimlane_band`, `bus_backbone_router`, `mini_histogram`, `hw-*`/`net-*` |
