# Visual Exemplar Calibration, Human-in-the-Loop Intake & 3-Tier Asset Guide

---

## 1. Mandatory Built-In Visual Exemplar Study (`assets/exemplars/`)

Text rules alone cannot prevent aesthetic drift when a user provides no
reference figure. **Golden Rule**: whenever the user does NOT supply a
reference image, **before writing any layout code you MUST read
`assets/exemplars/manifest.json` and call `read_file` on the closest matching
high-resolution CCF-A exemplar PNG in `assets/exemplars/`**.

Study every component's authentic craft pixel by pixel (not as a dry mechanical
checklist) before laying out your first box:
- **Single-tier compact box typography**: Notice how every module uses crisp,
  uniform-weight 1-2 line labels tightly hugged by its box (`65-85%` width,
  `55-75%` height) — **zero SaaS-style "big bold title + tiny muted subtitle"
  AI cards** and zero oversized boxes with tiny floating text.
- **No top figure banners & no arrow legends**: Real CCF-A figures sit above a
  LaTeX `Figure N:` caption, so they never put a giant banner title across the
  top of the canvas and never draw legends explaining arrow types (`-> Sync`,
  `--> Async`, etc.).
- **Luminous color harmony**: Borderless ultra-pale backing slabs paired with
  crisp `#000000` / deep-ink strokes and balanced, high-contrast focal fills —
  never muddy grays, washed-out Slate, or garish neon.
- **High-craft matrices & purposeful corners**: Observe exact `0px sharp`
  corners on matrices, dense inner blocks, and formula strips versus generous
  `16-18px` rounded corners or `50%` pills on major modules/operators, plus
  sharp black-bordered matrices, histograms, and hatched strips.
- **Clean connectors & restrained icon keys**: Zero arrows grazing titles or
  labels, verified causal arrowhead directions, direct-mounted duotone icons
  (no white-circle cages), and borderless `inline_key` only for genuinely
  non-obvious symbolic glyphs.

### Built-In Exemplars (`assets/exemplars/manifest.json`)

All five canonical Surface Profiles are backed by a compact high-resolution
built-in PNG exemplar in `assets/exemplars/`:

| Exemplar File | Matched Profile | Best For | Component Craft to Study Pixel by Pixel |
| :--- | :--- | :--- | :--- |
| `assets/exemplars/vivid_multipanel.png` | `vivid_academic` | Multi-panel neural/multimodal architectures, cross-modal adapters, encoder-decoder & zoom-in hierarchies | Pure `#000000` strokes (`1.6-2.0px`), luminous semantic fills, borderless pale backing slabs, purposeful pill + rounded corners, tight single-tier bold `Arial` labels, un-caged badges, zoom callout cone, minimal icon-only borderless key (zero arrow legend, zero top banner) |
| `assets/exemplars/editorial_pipeline.png` | `editorial_warm` | Multi-stage LLM post-training (SFT, RL, DPO, GRPO), synthetic data curation, agent workflows | Warm ivory/terracotta vs. cool sky-blue stages, title-on-border dashed enclosures with underlined stage headers, authentic legible Prompt/JSON/ranked evidence cards, clean left-to-right flow with zero top banner or arrow legend |
| `assets/exemplars/serif_matrix_mechanism.png` | `classic_serif_sharp` | High-density algorithms, continual learning, prompt/knowledge mining, matrix & math derivations | Strict `0px sharp` corners, pure `#000000` strokes, zero dead voids, unified `Times New Roman` headers & stacked fractions, razor-sharp grayscale matrices + gradient colorbar + luminous emerald/amber strips + embedded histogram + 45-deg hatched strips |
| `assets/exemplars/embodied_hybrid.png` | `clean_modern` | Dual-frequency embodied VLA, robotics manipulation, world models & real-photo hybrid architectures | Aspect-locked real camera/point-cloud observations paired with luminous vector modules, sharp `0px` `Prefix-Causal Mask` + `Times New Roman` loss block + crisp metrics grid, clean cross-frequency and closed-loop feedback corridors, borderless frozen/tunable key only |
| `assets/exemplars/crisp_systems.png` | `crisp_systems` | Distributed LLM serving, disaggregated P/D clusters, RDMA networking & tiered memory hierarchies | Luminous academic harmony on ultra-pale zones (zero muddy hospital gray), rounded software/control blocks vs. sharp `0px` hardware tiers & compute-RDMA overlap Gantt chart, unobstructed transparent offset edge labels, clean PCIe/CXL bus backbone with zero pill piercing |

---

## 2. Realistic Human-in-the-Loop Academic Workflow

Publication figures are rarely static one-shots. Structure collaboration around
three clean, predictable stages so researchers stay in full control:

1. **Stage 1 — High-Craft Initial Draft**:
   Accept the user's prompt plus optional source paper/LaTeX, codebase, style
   or exact-replica reference figure, custom SVG icons, or real experiment
   photos. When no reference image is given, study the closest built-in
   exemplar in `assets/exemplars/` via `read_file`. Lock topology, Surface
   Profile (`vivid_academic`, `classic_serif_sharp`, `editorial_warm`,
   `clean_modern`, `crisp_systems`), and target AR; author with `drawio_kit.py`,
   render offline, pass `<= 2` self-critique rounds, and deliver the editable
   `.drawio` + `.png` + cropped vector `.pdf`.
2. **Stage 2 — Targeted Collaborative Patching**:
   Collect the user's concrete edits (renamed notation, shifted emphasis, added
   ablation branch, adjusted arrow routing, swapped photo). Inspect IDs with
   `patch_drawio.py --inspect` and apply byte-faithful surgical patches so
   untouched elements remain intact, then re-export synchronized `.png`/`.pdf`.
3. **Stage 3 — draw.io Desktop Final Touch-Up**:
   Because every output is 100% standard self-contained `.drawio` XML with
   meaningful cell IDs, native HTML text, embedded Base64 media/SVGs, and zero
   external links, the researcher can open the file directly in draw.io Desktop
   (or `python scripts/preview_drawio.py <file>.drawio`) for effortless final
   camera-ready adjustments.

---

## 3. Adaptive Consultant Intake & Honest Routing

### Honest Routing Gate
- **Quantitative plots** (bar, line, scatter, ROC, ablation curves, CSV
  heatmaps) -> Advise **Matplotlib / Seaborn / Plotly**.
- **Formal commutative diagrams / math proofs** -> Advise **Typst (CeTZ /
  Fletcher)** or **TikZ**.
- **Method, architecture, pipeline, mechanism, systems, embodied hybrid, or
  paradigm-comparison figures** -> Proceed with `drawio-diagram-builder`.

### Mode A — Direct Execution (Complete Inputs)
When paper/code details and style intent (or exact-replica reference) are
already clear: skip lengthy interviews, state topology + Surface Profile (or
Exact Replica DNA) + target AR in 1-2 lines, inspect the matched built-in
exemplar if no reference figure was provided, and start authoring immediately.

### Mode B — Single-Turn Senior Visual Consultant (Underspecified Request)
**Lead with concrete defaults first**, then clarify only missing high-leverage
inputs in **one crisp turn**:
1. **Concrete Proposal**: Best topology, matched Surface Profile (calibrated
   to a built-in `assets/exemplars/` PNG when no user reference exists), target
   AR, and 2-3 signature primitives (`backing_slab`, `trapezoid_codec`,
   `hatched_strip`, `stacked_media`, `mini_histogram`, `inline_key`).
2. **Clarify Only Missing Inputs**:
   - *Source Material*: Paper section/LaTeX, codebase path, or module/equation list?
   - *Style vs. Exact Replica*: Use proposed Surface Profile, style-transfer a
     reference, or execute **100% Exact Replica Mode**?
   - *3-Tier Visual Assets*: Confirm whether built-in 50 icons cover everything,
     whether any custom domain symbol needs Tier-2 vector synthesis, and whether
     real experimental photos / 3D renders / UI captures / lab logos exist
     locally (or should be left as clean Desktop-ready placeholders).
   - *Pace*: **Quick** (`0-1` QA round), **Publication** (default: `<= 2` Critic
     rounds + `.drawio`/`.png`/`.pdf`), or **Exact Replica** (strict side-by-side
     zone diff).

---

## 4. Tier 1 — Built-In Duotone Academic Icon Library (50 Icons)

All **50** icons in `assets/icons/<id>.svg` (`assets/icons/manifest.json`) use
a high-contrast duotone academic flat style on a unified `24x24` `viewBox`
(`stroke-width="1.75"`, round caps/joins, `2px` safe margin, `< 1.5 KB` / max
`1135 B`, zero `<text>`, zero external URLs).
- **Direct Mounting**: Badges mount directly on module corners/edges with zero
  white-circle cages.
- **Native Multi-Tone + `data-tint`**: Passing `color=None` (default) preserves
  rich native multi-tone colors; passing `color="#RRGGBB"` selectively recolors
  semantic `data-tint="fill"|"stroke"` elements.

Use only exact IDs verified 50/50 against `assets/icons/manifest.json`:

| Category | Count | Exact Icon IDs |
| :--- | :---: | :--- |
| **1. Status & Ops** | 8 | `frozen-snowflake`, `trainable-flame`, `locked-padlock`, `stop-gradient`, `magnifier-zoom`, `cycle-refresh`, `check-pass`, `cross-reject` |
| **2. Math & Tensor** | 7 | `op-add`, `op-mul`, `op-star`, `op-concat`, `pos-sinusoid`, `gaussian-bell`, `distribution-hist` |
| **3. Modality & Data** | 10 | `mod-text`, `mod-image`, `mod-audio`, `mod-video`, `mod-code`, `mod-prompt`, `mod-database`, `mod-pdf-corpus`, `doc-search`, `dataset-stack` |
| **4. Agent & Safety** | 10 | `agent-brain`, `agent-robot-head`, `human-user`, `tool-wrench`, `web-globe`, `terminal-cli`, `security-shield`, `judge-scale`, `llm-spark`, `book-bulb` |
| **5. Hardware & Sys** | 8 | `hw-gpu-card`, `hw-cpu-chip`, `hw-memory-ram`, `hw-ssd-disk`, `net-server-rack`, `net-router-switch`, `sys-sandbox-box`, `sys-clock-gauge` |
| **6. Robotics & Sci** | 7 | `rob-arm`, `rob-gripper`, `rob-humanoid`, `rob-camera-frustum`, `rob-3d-axes`, `sci-molecule`, `sci-helix` |

---

## 5. Tier 2 — Custom 24x24 Duotone Inline SVG Spec

When a needed domain glyph is absent from the 50 built-in icons (e.g., LiDAR
beam, FPGA tile, radar antenna, crystal lattice), synthesize a crisp inline SVG
and embed via `d.svg_inline(...)`:

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none"
     stroke-linecap="round" stroke-linejoin="round">
  <!-- Keep all geometry inside [2..22]; use duotone fills + crisp #1E293B/#000000 1.75px strokes -->
  <rect x="4" y="4" width="16" height="16" rx="3" fill="#DBEAFE" stroke="#1E293B" stroke-width="1.75" data-tint="fill"/>
  <path d="M8 12h8M12 8v8" stroke="#2563EB" stroke-width="1.75" data-tint="stroke"/>
</svg>
```

Keep `< 1.5 KB` (prefer `< 1.2 KB`), zero external URLs, zero `<text>` font
dependencies, zero raster `<image>`, and mount directly without white cages.

---

## 6. Tier 3 — Real Media, `media_frame_slot`, and `stacked_media` Protocol

- **Single Experimental Image / Render / Logo**: Ask for local `PNG`/`JPEG`/`SVG`
  paths and embed via `d.media_frame_slot(id, x, y, max_w, max_h, image_path=..., caption=...)`
  for automatic aspect-ratio locking and self-contained Base64 storage (zero
  broken links when moved to draw.io Desktop).
- **Video Clips & Multi-Image Datasets**: Use `d.stacked_media(id, x, y, w, h, image_paths=[...], offset=6, caption=..., direction="dr")`
  for authentic cascading frame stacks.
- **Assets Not Yet Available**: Emit clean dashed placeholders
  (`image_path=None` with clear `placeholder_title`, or `image_paths=[None, None, None]`
  with `placeholder_titles`) and explicitly tell the user which slots are ready
  for drag-and-drop replacement in draw.io Desktop. **Never fabricate realistic
  robots, real-world scenes, molecules, or UI screenshots from stacked basic rectangles.**
