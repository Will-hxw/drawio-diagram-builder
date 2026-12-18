# Human-in-the-Loop Intake & 3-Tier Visual Asset Guide

---

## 1. Realistic Human-in-the-Loop Academic Workflow

Publication figures are rarely static one-shots. Structure collaboration around
three clean, predictable stages so researchers stay in full control:

1. **Stage 1 — High-Craft v1 Draft**:
   Accept the user's prompt plus optional source paper/LaTeX, codebase, style
   or exact-replica reference figure, custom SVG icons, or real experiment
   photos. Propose (or lock) the topology, one of the 5 distinct zero-AI-taste
   Surface Profiles (`vivid_academic`, `classic_serif_sharp`, `editorial_warm`,
   `clean_modern`, `crisp_systems`), and target AR; author with `drawio_kit.py`,
   render offline, pass `<= 2` self-critique rounds, and deliver v1
   (`.drawio` + `.png` + cropped vector `.pdf`).
2. **Stage 2 — Targeted v2 Human-Guided Patching**:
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

## 2. Adaptive Consultant Intake & Honest Routing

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
Exact Replica DNA) + target AR in 1-2 lines, and start authoring immediately.

### Mode B — Single-Turn Senior Visual Consultant (Underspecified Request)
**Lead with concrete defaults first**, then clarify only missing high-leverage
inputs in **one crisp turn**:
1. **Concrete Proposal**: Best topology, matched zero-AI-taste Surface Profile
   (explicitly avoiding generic Tailwind gray-blue clones), target AR, and 2-3
   signature primitives (`backing_slab`, `trapezoid_codec`, `hatched_strip`,
   `stacked_media`, `mini_histogram`, `inline_key`).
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

## 3. Tier 1 — Built-In Duotone Academic Icon Library (50 Icons)

All **50** icons in `assets/icons/<id>.svg` (`manifest.json` v2.0.0) use a
high-contrast duotone academic flat style on a unified `24x24` `viewBox`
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

## 4. Tier 2 — Custom 24x24 Duotone Inline SVG Spec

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

## 5. Tier 3 — Real Media, `media_frame_slot`, and `stacked_media` Protocol

- **Single Experimental Image / Render / Logo**: Ask for local `PNG`/`JPEG`/`SVG`
  paths and embed via `d.media_frame_slot(id, x, y, max_w, max_h, image_path=..., caption=...)`
  for automatic aspect-ratio locking and self-contained Base64 storage (zero
  broken links when moved to draw.io Desktop).
- **Video Clips & Multi-Image Datasets**: Use `d.stacked_media(id, x, y, w, h, image_paths=[...], offset=6, caption=..., direction="dr")`
  for authentic cascading frame stacks (Gold #1 / CronusVLA / Gold #3 style).
- **Assets Not Yet Available**: Emit clean dashed placeholders
  (`image_path=None` with clear `placeholder_title`, or `image_paths=[None, None, None]`
  with `placeholder_titles`) and explicitly tell the user which slots are ready
  for drag-and-drop replacement in draw.io Desktop. **Never fabricate realistic
  robots, real-world scenes, molecules, or UI screenshots from stacked basic rectangles.**
