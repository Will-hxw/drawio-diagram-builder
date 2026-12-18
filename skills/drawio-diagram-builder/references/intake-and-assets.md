# Interactive Visual Director, Open Exemplars & 80-Icon Asset Guide

---

## 1. Open Visual Exemplars & Inspiration Sheet (`assets/exemplars/`)

The built-in gallery (`assets/exemplars/manifest.json`) showcases **six wildly
contrasting visual languages** plus a 2x3 contact sheet
(`assets/exemplars/inspiration_sheet.png`). Treat them strictly as **open
composable starting points** — never a closed menu of fixed templates.

- **For the Agent (Calibration Gate)**: When the user provides no reference
  figure, inspect `assets/exemplars/manifest.json` and call `read_file` on the
  closest exemplar PNG before writing coordinates so proportions, whitespace,
  typography, and primitive craft are grounded in real pixels.
- **For the User (Open Visual Browsing)**: During consultation, share both local
  paths and public GitHub preview URLs so researchers can visually compare
  aesthetic directions even inside text-only CLIs, freely mix axes across
  examples, or send their own favorite paper figure.

### Built-In Exemplars & Public Preview Map

| Local Exemplar Path | Public GitHub Preview URL | Starter Seed | Contrasting Aesthetic & Craft to Study |
| :--- | :--- | :--- | :--- |
| `assets/exemplars/inspiration_sheet.png` | *(2x3 contact sheet combining all 6 below)* | All 6 seeds | Fast side-by-side visual overview of contrasting whitespace, color temperature, framing, and primitives |
| `assets/exemplars/vivid_multipanel.png` | `https://github.com/Will-hxw/drawio-diagram-builder/blob/main/assets/showcase/ccf_adapter_architecture.png` | `vivid_academic` | Multi-panel `(a)-(d)` anatomy, borderless pale slabs, vivid focal fills, crisp `#000` strokes, `zoom_callout_cone`, stacked media, minimal icon key |
| `assets/exemplars/editorial_pipeline.png` | `https://github.com/Will-hxw/drawio-diagram-builder/blob/main/assets/showcase/rl_training_pipeline.png` | `editorial_warm` | Warm ivory/terracotta vs. cool sky-blue multi-stage RL/SFT storyboard, underlined border-break headers, real prompt/JSON `evidence_card`s |
| `assets/exemplars/serif_matrix_mechanism.png` | `https://github.com/Will-hxw/drawio-diagram-builder/blob/main/assets/showcase/knowledge_mining_mechanism.png` | `classic_serif_sharp` | Strict `0px` sharp geometry, full `Times New Roman`, grayscale similarity matrices + colorbar, horizontal histogram, 45-deg `hatched_strip`, timeline |
| `assets/exemplars/editorial_credit_plots.png` | `https://github.com/Will-hxw/drawio-diagram-builder/blob/main/assets/showcase/agentic_credit_assignment.png` | `editorial_narrative` | Dual-hue teal-and-violet editorial cards, top-level `left_bar` serif headers, hollow `block_arrow`s, trajectory `node_chain`s, heatmap, JSD `mini_sparkplot`, tree |
| `assets/exemplars/isometric_morandi_3d.png` | `https://github.com/Will-hxw/drawio-diagram-builder/blob/main/assets/showcase/isometric_vision_restoration.png` | `isometric_morandi` | Low-saturation Morandi palette, delicate tinted strokes, full serif hierarchy, 3D isometric `tensor_cuboid` prisms/cylinders, `bowtie_adapter`, real photos, community graph & coding tree |
| `assets/exemplars/clean_systems_swimlane.png` | `https://github.com/Will-hxw/drawio-diagram-builder/blob/main/assets/showcase/disaggregated_llm_serving.png` | `crisp_systems` | `70%+` crisp white canvas, colored dash-dot horizontal swimlanes, 2.5D stacked GPU nodes, Paged KV grids, compute-RDMA overlap Gantt, optimization brackets |

---

## 2. Interactive Visual Director Consultation

### Honest Routing Gate
- **Quantitative plots** (bar, line, scatter, ROC, ablation curves, CSV
  heatmaps) -> Recommend **Matplotlib / Seaborn / Plotly**.
- **Formal commutative diagrams / proofs** -> Recommend **Typst (CeTZ/Fletcher)**
  or **TikZ**.
- **Method, architecture, pipeline, mechanism, systems, embodied hybrid, or
  paradigm-comparison figures** -> Proceed with `drawio-diagram-builder`.

### Mode A — Direct Execution (Inputs & Style Already Clear)
When paper/code details and style intent (or a reference image for style
transfer / Exact Replica) are already provided: skip bureaucracy, state your
tailored design direction in 1 line (topology, visual axes, target AR, key
primitives), inspect the matched exemplar or reference, and build immediately.

### Mode B — Interactive Aesthetic Consultation (1-2 Crisp Turns)
When designing an original figure from a paper, idea, or codebase without a
fixed reference, act as a sharp **Scientific Visual Director**:

1. **Lead with a Tailored Proposal**: Ground a specific visual direction in the
   paper's core scientific claim and information density (never ask a blank
   "what style do you want?").
2. **Expose Visual Inspiration Openly**: Share the local paths
   (`assets/exemplars/inspiration_sheet.png` and the 2-3 most relevant
   exemplars) alongside their public GitHub preview URLs above so the researcher
   can inspect contrasting aesthetics, mix axes freely (e.g., "Morandi palette
   from #5 + open minimal framing + serif math"), or drop in their own favorite
   paper figure.
3. **Align Crisply on High-Leverage Craft Choices** (provide concrete defaults
   so the user can reply "looks great, go" or tweak 1-2 knobs):
   - **Topology & Narrative Flow**: Macro backbone (`L->R`, `B->T`, dual-branch,
     macro + zoom panels) and target column aspect ratio.
   - **Palette & Whitespace Mood**: Breathing space (`52-80%` ground), color
     temperature (Morandi, monochrome + focal accent, dual-hue, soft gradient,
     vivid focal, or Okabe-Ito color-blind-safe).
   - **Typography & Panel-Label Convention**: Serif / serif+sans / clean sans /
     warm narrative; venue panel markers (`Nature a,b` / `Science A,B` /
     `(a),(b)`).
   - **Border, Corner & Arrow Style**: Delicate tinted borders vs. hairline ink
     vs. borderless gradients; `0px` sharp vs. uniform `6-10px` geometric vs.
     mixed hierarchy; orthogonal vs. curved vs. hollow block arrows.
   - **Component Visual Encodings**: Identify which concepts become 3D prisms,
     matrices, trajectory chains, micro-plots, bowties, Paged KV grids, or real
     experimental media (and ask for local photos/renders if available).
   - **Optional Paper-Wide Style Lock**: If this is part of a multi-figure paper
     (`Fig. 1-N`), offer to lock a reusable 5-key style contract across figures.

---

## 3. Human-in-the-Loop Academic Workflow

1. **Initial Draft**: Align visually -> synthesize parametric `.drawio` ->
   render offline -> pass `<= 2` surgical self-critique rounds -> deliver
   `.drawio` + `.png` + cropped vector `.pdf`.
2. **Targeted Patching**: Apply researcher edits (renamed symbols, added branch,
   re-routed edge, swapped photo) via `patch_drawio.py --inspect` and `--ops` so
   untouched cells stay byte-identical.
3. **Desktop / IDE Polish**: Every file is 100% standard self-contained XML
   (Base64 icons/media, native HTML text, zero external links) ready for direct
   touch-up in draw.io Desktop, VS Code, or `scripts/preview_drawio.py`.

---

## 4. Tier 1 — Built-In Duotone Academic Icon Library (80 Icons)

All **80** icons in `assets/icons/<id>.svg` (`assets/icons/manifest.json`,
`version: "2.1.0"`) use a unified `24x24` `viewBox` (`stroke-width="1.75"`,
round caps/joins, `2px` safe margin, `< 1.5 KB`, zero `<text>`, zero URLs).
Mount directly on corners/edges (zero white-circle cages). `color=None` keeps
native multi-tone colors; `color="#RRGGBB"` selectively tints `data-tint` paths.

All 80 exact IDs verified 80/80 against `assets/icons/manifest.json`:

| Category | Count | Exact Icon IDs |
| :--- | :---: | :--- |
| **1. Status & Control** | 16 | `frozen-snowflake`, `trainable-flame`, `locked-padlock`, `stop-gradient`, `magnifier-zoom`, `cycle-refresh`, `check-pass`, `cross-reject`, `bowtie-adapter`, `switch-gate`, `reward-trophy`, `reward-medal`, `warning-alert`, `salient-star`, `goal-target`, `flag-marker` |
| **2. Math & Tensor** | 16 | `op-add`, `op-mul`, `op-star`, `op-concat`, `pos-sinusoid`, `gaussian-bell`, `distribution-hist`, `op-sub`, `op-hadamard`, `op-sigmoid`, `op-rope-rotate`, `op-compress`, `op-slide-window`, `op-merge-arc`, `mlp-network`, `cluster-nodes` |
| **3. Modality & Data** | 16 | `mod-text`, `mod-image`, `mod-audio`, `mod-video`, `mod-code`, `mod-prompt`, `mod-database`, `mod-pdf-corpus`, `doc-search`, `dataset-stack`, `skill-scroll`, `chat-bubble`, `folder-archive`, `data-cube-3d`, `data-bucket`, `tag-label` |
| **4. Agents & Tools** | 15 | `agent-brain`, `agent-robot-head`, `human-user`, `tool-wrench`, `web-globe`, `terminal-cli`, `security-shield`, `judge-scale`, `llm-spark`, `book-bulb`, `filter-funnel`, `moe-router-tree`, `idea-lightbulb`, `agent-headset`, `graduation-cap` |
| **5. Hardware & Sys** | 10 | `hw-gpu-card`, `hw-cpu-chip`, `hw-memory-ram`, `hw-ssd-disk`, `net-server-rack`, `net-router-switch`, `sys-sandbox-box`, `sys-clock-gauge`, `kv-paged`, `rdma-link` |
| **6. Robotics & Sci** | 7 | `rob-arm`, `rob-gripper`, `rob-humanoid`, `rob-camera-frustum`, `rob-3d-axes`, `sci-molecule`, `sci-helix` |

**Optional External Tier-2/3 Open-Source Icon Sources** (fetch on demand rather
than bloating the built-in pack):
- **AI/LLM Brand Logos**: `LobeHub Icons` (`lobehub/lobe-icons`, MIT SVG) for model/framework emblems.
- **Life Sciences & Wet Lab**: `Bioicons` (`bioicons.com`, CC0/CC-BY/MIT, native draw.io library) & `SciDraw` (`scidraw.io`, CC-BY scientific illustrations).
- **Minimal Engineering & Duotone UI**: `Tabler Icons` (MIT, 24x24) & `Phosphor Icons` (MIT, native duotone).

---

## 5. Tier 2 — Custom 24x24 Duotone Inline SVG Spec

When a niche symbol is outside the 80 built-in icons, synthesize a clean inline
SVG and embed via `d.svg_inline(...)`:

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none"
     stroke-linecap="round" stroke-linejoin="round">
  <rect x="4" y="4" width="16" height="16" rx="3" fill="#DBEAFE" stroke="#1E293B" stroke-width="1.75" data-tint="fill"/>
  <path d="M8 12h8M12 8v8" stroke="#2563EB" stroke-width="1.75" data-tint="stroke"/>
</svg>
```

Keep `< 1.5 KB` (target `< 1.2 KB`), geometry inside `[2..22]`, zero external
URLs, zero `<text>` tags, zero raster `<image>`, and mount without white cages.

---

## 6. Tier 3 — Real Media, `media_frame_slot` & `stacked_media`

- **Single Experimental Image / Render / Logo**: Embed local `PNG`/`JPEG`/`SVG`
  via `d.media_frame_slot(id, x, y, max_w, max_h, image_path=..., caption=...)`
  for automatic aspect-ratio locking and self-contained Base64 storage.
- **Video Clips & Multi-Frame Stacks**: Use `d.stacked_media(id, x, y, w, h, image_paths=[...], offset=6, caption=..., direction="dr")`.
- **Assets Not Yet Ready**: Pass `image_path=None` (`placeholder_title=...`) or
  `image_paths=[None, ...]` (`placeholder_titles=[...]`) to emit clean dashed
  Desktop drop slots. **Never fake real scenes, robots, molecules, or UI
  screenshots out of basic rectangles.**
