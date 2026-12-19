<div align="center">

<img src="./assets/brand/logo.svg" width="112" alt="drawio-diagram-builder Logo" />

<h1>drawio-diagram-builder</h1>

<p><strong>Publication-Grade Scientific Figures. Native Editable Vectors.</strong></p>

<p>
An original scientific diagramming skill for top-tier research papers, built for Claude Code, Codex, Cursor, and Antigravity.<br />
Transform paper drafts, mathematical formulations, experimental media, and codebases into natively editable <code>.drawio</code> source files, crisp previews, and LaTeX-ready cropped vector PDFs — aligned to your exact visual taste.
</p>

<p>
  <a href="#quick-start">Quick Start</a> &middot;
  <a href="#why-drawio--and-why-drawio-diagram-builder">Why</a> &middot;
  <a href="#core-strengths">Core Strengths</a> &middot;
  <a href="#showcase-gallery">Showcase</a> &middot;
  <a href="#how-it-works">How It Works</a> &middot;
  <a href="#contributing">Contributing</a>
</p>

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-0969da?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/agents-Claude%20%C2%B7%20Codex%20%C2%B7%20Cursor%20%C2%B7%20Antigravity-4f46e5?style=flat-square" alt="Supported Agents" />
  <img src="https://img.shields.io/badge/output-Editable%20.drawio%20%C2%B7%20PNG%20%C2%B7%20PDF-0f766e?style=flat-square" alt="Output Formats" />
  <img src="https://img.shields.io/badge/python-3.8%2B%20stdlib%20only-334155?style=flat-square" alt="Python 3.8+ stdlib only" />
</p>

<p><strong>English</strong> | <a href="./README_zh.md">简体中文</a></p>

</div>

---

## Quick Start

### Option 1 · One-Line CLI

```bash
npx skills add Will-hxw/drawio-diagram-builder
```

### Option 2 · Prompt Your AI

Send this one-sentence prompt directly to Claude Code, Codex, Cursor, or Antigravity:

```text
Install the drawio-diagram-builder skill from https://github.com/Will-hxw/drawio-diagram-builder into my agent skills directory so I can author editable .drawio scientific figures.
```

**Requirements**: `Python 3.8+` (standard library only), plus local **draw.io Desktop** or **Chrome / Edge** for offline preview rendering.

### Example Prompts

- **Create an original figure from paper drafts & equations**:
  > *"Read `method.tex` and design a two-column framework overview depicting our vision encoder, cross-modal fusion router, and training objectives. Deliver an editable `.drawio` source, a crisp PNG preview, and a cropped vector PDF for LaTeX."*
- **Combine vector diagrams with real experimental media**:
  > *"Design an embodied manipulation architecture from our experiment notes and embed `./frames/third-person.png`, `./frames/wrist.png`, and `./frames/pointcloud.png` on the left while preserving their natural aspect ratios."*
- **Match a reference figure's visual language**:
  > *"Adopt the crisp serif typography, restrained palette, and spatial rhythm of `reference-fig2.png` to illustrate our three-stage alignment pipeline as a natively editable `.drawio` figure."*
- **Apply targeted revisions during peer review**:
  > *"Keep the existing layout of `overview.drawio` intact, update the bottom objective term, add a residual skip connection into the decoder, and re-export the PNG preview and cropped vector PDF."*

---

## Why `draw.io` — and Why `drawio-diagram-builder`?

Authoring camera-ready figures for NeurIPS, CVPR, ICLR, ICML, OSDI, or RSS exposes fundamental friction in conventional workflows. **PowerPoint is built for presentation slides rather than graph topologies**: shifting a module **detaches connectors**, binary `.pptx` archives **cannot be diffed in Git or surgically patched**, and PDF export frequently introduces font drift and uneven margins. **Raster image AI** breaks down even earlier in scientific publishing — pixel synthesis **corrupts mathematical notation**, misroutes causal arrows, and **forces full regeneration** whenever a reviewer requests a renamed symbol or an extra ablation branch.

`drawio-diagram-builder` solves both bottlenecks by pairing **native `.drawio` vector graph semantics** with **interactive visual direction**. Engineered primarily for **original scientific creation** directly from paper drafts, mathematical formulations, experimental results, and ideas — **not merely copying reference figures** — it helps you compose a visual language tailored to your manuscript's exact narrative, while also supporting visual-style alignment with any reference figure on demand. Every deliverable remains **100% natively editable** with attached orthogonal routing in **draw.io Desktop and VS Code**, **Git-friendly plain-text version control**, and **lossless cropped vector PDFs** ready for LaTeX.

<img src="./assets/showcase/comparison_before_after.png" width="100%" alt="Before and after comparison showing raw LLM diagram output versus drawio-diagram-builder" />

---

## Core Strengths

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>44 Built-In Top-Venue &amp; Composable Visual Exemplars</h3>
      Grounds visual judgment in <strong>44 curated top-venue and original composable visual exemplars</strong> spanning architectures, mathematical mechanisms, neural circuits, optics, 3D geometry, hardware, and distributed systems. <strong>Typography, palette, surface framing, corner geometry, and connector syntax compose freely</strong> to synthesize bespoke manuscript-specific topologies rather than cloning fixed templates.
    </td>
    <td width="50%" valign="top">
      <h3>Interactive Tailored Visual Direction Before Drawing</h3>
      Leads a focused consultation on <strong>narrative topology, canvas scale, typography, color temperature, framing, corner sharpness, and domain micro-components</strong> before writing a single shape — turning manuscripts, experimental media, and codebases into bespoke original figures with immediate aesthetic alignment.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>100 Borderless Academic, Robotics &amp; Official AI Brand Icons + Fill-the-Box Editable Text</h3>
      Includes <strong>100 borderless pure-color academic, robotics, 3D-geometry, and pure-ink operator icons</strong> — featuring <strong>7 official AI and ML ecosystem brand marks</strong> — paired with <strong>generously scaled, box-filling natively editable vector text and genuine serif mathematical typesetting</strong> so every label stays sharp and readable in draw.io and PDF.
    </td>
    <td width="50%" valign="top">
      <h3>Offline 2&times; Visual Critique &amp; Surgical Auto-Repair</h3>
      Renders <strong>local 2&times; high-resolution previews</strong> via draw.io Desktop or headless Chrome/Edge to inspect zoomed crops for legibility, alignment, routing, and layering, then applies <strong>targeted surgical repairs</strong> that leave verified regions untouched across late-stage edits and rebuttal cycles.
    </td>
  </tr>
</table>

---

## Showcase Gallery

Scientific visual design spans **both full-width framework teasers and compact focused mechanism, kernel, physics, and hardware figures** — never confined to a single house template. All **16 showcase figures below are genuinely original, 100%-editable `.drawio` diagrams** authored with `drawio-diagram-builder`, demonstrating **16 distinct topologies, visual languages, and diagram types**. Open any `.drawio` source file to inspect and edit every block, matrix cell, equation, waveform, optical ray, and connector natively.

### 1. OmniRoute — Multi-Panel Vision–Audio Gating Architecture with Zoom Callouts

Unites a **multi-panel cross-modal overview** with color-coded zoomed architectural insets linked by a dashed callout cone, pairing **vivid bold sans-serif hierarchy and crisp black structural ink** with aspect-locked robotics video clips and dual-scale audio waveforms.
[Editable `.drawio`](./examples/prism_multimodal_router.drawio)

<img src="./assets/showcase/prism_multimodal_router.png" width="100%" alt="OmniRoute multi-panel vision-audio gating architecture with zoom callouts" />

### 2. CodeForge-RL — Two-Stage Cold-Start Distillation & Execution-Verified RL Pipeline

Frames a two-stage post-training workflow in **warm editorial typography on an airy pure-white canvas**, connecting **underlined stage headers** with **concrete code repository context, verified execution traces, and multi-objective verification cards** along a strict left-to-right causal flow.
[Editable `.drawio`](./examples/verifiable_code_rl_pipeline.drawio)

<img src="./assets/showcase/verifiable_code_rl_pipeline.png" width="100%" alt="CodeForge-RL two-stage cold-start distillation and execution-verified RL pipeline" />

### 3. HybGraph-SSM — Hierarchical Dual-Path Graph–State Backbone Anatomy

Distills a dual-path graph and state-space architecture into **scholarly minimalist serif clarity**, partitioning an **open white canvas with vertical dashed dividers** to present **stacked fractional tensor dimensions, residual skip loops, and embedded local-to-global topology micro-graphs**.
[Editable `.drawio`](./examples/hybrid_state_transformer.drawio)

<img src="./assets/showcase/hybrid_state_transformer.png" width="100%" alt="HybGraph-SSM hierarchical dual-path graph-state backbone anatomy" />

### 4. TrajCraft — Three-Stage Trajectory Rollout, Skill Pyramid & Calibrated RL

Structures a three-column agentic RL workflow under **jewel-toned solid pill stage headers on borderless pale slabs**, pairing **pass-and-fail multi-turn trajectory rollouts** with a **three-tier trapezoidal skill pyramid**, an inline **shorter-trajectory sigmoid bonus curve**, and a step-level calibrated policy objective.
[Editable `.drawio`](./examples/trajectory_curriculum_agent.drawio)

<img src="./assets/showcase/trajectory_curriculum_agent.png" width="100%" alt="TrajCraft three-stage trajectory rollout, skill pyramid and calibrated RL" />

### 5. SpecAlign — Quadrant Causal Affinity, Divergence Segmentation & Spectral Credit Allocation

Organizes a four-quadrant mathematical alignment mechanism with **color-coded vertical left-bar headers and full serif typesetting**, integrating a **grayscale cross-turn affinity matrix with continuous colorbar**, a **divergence segmentation curve**, an **episode-to-span allocation tree**, and a **spectral cutoff importance histogram**.
[Editable `.drawio`](./examples/spectral_causal_alignment.drawio)

<img src="./assets/showcase/spectral_causal_alignment.png" width="100%" alt="SpecAlign quadrant causal affinity, divergence segmentation and spectral credit allocation" />

### 6. ClipDistill — Three-Column Dark-Metallic Multi-View Video Condensation Architecture

Composes a three-column multimodal condensation architecture under **dark slate-metallic stage caps**, linking **aspect-locked multi-view robotics RGB frames and filmstrip timelines** through **tapered temporal-merge and spatial-prune trapezoids**, a **cross-frame attention heatmap**, and a **3D point-cloud trajectory reconstruction**.
[Editable `.drawio`](./examples/multimodal_video_condenser.drawio)

<img src="./assets/showcase/multimodal_video_condenser.png" width="100%" alt="ClipDistill three-column dark-metallic multi-view video condensation architecture" />

### 7. GraphIndex — Split Dual-Phase Community Graph Indexing & Hop-Bounded Evidence Retrieval

Separates offline indexing from online multi-hop retrieval via a **clean vertical split and border-straddling pill titles**, pairing a **three-community knowledge skeleton graph and quantized dense vector store** with **numbered step badges, hop-bounded subgraph pruning, and a thresholded score bar chart**.
[Editable `.drawio`](./examples/twophase_graph_retrieval.drawio)

<img src="./assets/showcase/twophase_graph_retrieval.png" width="100%" alt="GraphIndex split dual-phase community graph indexing and hop-bounded evidence retrieval" />

### 8. MotionLoop — Closed-Loop Sim-to-Real Residual Adaptation & Bilevel Force-Position Control

Connects stacked **borderless pastel simulation and deployment stages** through a **right-side crimson calibration feedback loop**, uniting **frozen-versus-trainable bowtie residual adapters**, **real wrist-camera and 3D point-cloud observations**, dual-rate control badges, and an **online contact-spike force tracking plot**.
[Editable `.drawio`](./examples/sim2real_embodied_world.drawio)

<img src="./assets/showcase/sim2real_embodied_world.png" width="100%" alt="MotionLoop closed-loop sim-to-real residual adaptation and bilevel force-position control" />

### 9. LatentFlow — Geometric Rectified Transport Manifold & Multi-Scale Velocity DiT Backbone

Contrasts a **left-side open-canvas rectified versus curved diffusion transport manifold** with a **right-side multi-scale velocity Transformer backbone**, pairing **stippled Gaussian noise and concentric structured token strips** with a crisp **crimson time-conditioning bus** and unified serif equations.
[Editable `.drawio`](./examples/progressive_flow_diffusion.drawio)

<img src="./assets/showcase/progressive_flow_diffusion.png" width="100%" alt="LatentFlow geometric rectified transport manifold and multi-scale velocity DiT backbone" />

### 10. DraftVerify — Left-to-Right Speculative Draft Tree, Causal Mask & Rejection Commit Circuit

Traces a left-to-right speculative decoding circuit in **crisp monochrome academic ink accented by a single emerald commitment path**, unifying a **branching candidate draft tree**, a **seven-by-seven causal tree attention mask**, and a **thresholded rejection-sampling probability histogram** committing verified tokens alongside a bonus token.
[Editable `.drawio`](./examples/speculative_tree_kernel.drawio)

<img src="./assets/showcase/speculative_tree_kernel.png" width="100%" alt="DraftVerify left-to-right speculative draft tree, causal mask and rejection commit circuit" />

### 11. WarpTile — Sharp-Navy GPU Memory Hierarchy Pyramid & SM Warp-Tile Execution Fabric

Renders a **strict zero-radius deep-navy hardware blueprint** linking a **four-tier GPU memory bandwidth pyramid** to a **Streaming Multiprocessor execution fabric**, organizing asynchronous loaders, **banked SRAM tiles**, a **two-by-two Tensor Core array**, and **three color-coded data and warp-barrier synchronization buses**.
[Editable `.drawio`](./examples/gpu_tensor_memory_hierarchy.drawio)

<img src="./assets/showcase/gpu_tensor_memory_hierarchy.png" width="100%" alt="WarpTile sharp-navy GPU memory hierarchy pyramid and SM warp-tile execution fabric" />

### 12. HyperTower — Vertical Macro Hybrid Tower with Dual Zoomed Sparse-MoE & Linear-SSM Cores

Pairs a **bottom-up vertical hybrid language-model tower and burgundy multi-hop residual spine** on the left with **two stacked horizontal zoomed cores** on the right, detailing **active-versus-ghost sparse Mixture-of-Experts routing with an inline gate histogram** above a **gated linear state-space recurrence core**.
[Editable `.drawio`](./examples/vertical_macro_micro_tower.drawio)

<img src="./assets/showcase/vertical_macro_micro_tower.png" width="100%" alt="HyperTower vertical macro hybrid tower with dual zoomed sparse-MoE and linear-SSM cores" />

### 13. RayTrace-Diff — Multi-Bounce Optical Transport, Temporal Radiance Decay & Neural BRDF

Combines an **open-canvas multi-bounce optical transport schematic** featuring a **pulsed light emitter, specular reflection lobe, and pinhole camera sensor** with right-hand **zero-radius sharp panels** for the **rendering integral, time-of-flight direct-versus-indirect radiance decay curves, and a hash-grid neural material integrator**.
[Editable `.drawio`](./examples/physics_neural_radiance_optics.drawio)

<img src="./assets/showcase/physics_neural_radiance_optics.png" width="100%" alt="RayTrace-Diff multi-bounce optical transport, temporal radiance decay and neural BRDF" />

### 14. SceneCraft-3D — Asymmetric Matte Bento 3D Instance Lifting with Zoom Lenses & Contact Graph

Arranges an **asymmetric matte Bento grid** embedding **five aspect-locked multi-view RGB and 3D point-cloud renders**, using **dual circular optical zoom lenses** to map lifted object meshes into a composed scene before enforcing **anti-penetration and static-stability constraints** via a typed spatial contact graph.
[Editable `.drawio`](./examples/bento_3d_scene_composer.drawio)

<img src="./assets/showcase/bento_3d_scene_composer.png" width="100%" alt="SceneCraft-3D asymmetric matte Bento 3D instance lifting with zoom lenses and contact graph" />

### 15. CorpusForge — Four-Stage Radial-Halo Semantic Deduplication & Curriculum Packaging Engine

Maps a **four-stage horizontal data-engineering pipeline** from multi-source harvesting through a **soft-pink radial-halo semantic pool with diagonal hatching and a three-cluster Voronoi partition**, advancing into a **cascaded verifier funnel, a difficulty cutoff histogram**, and **hatched curriculum packaging pools**.
[Editable `.drawio`](./examples/adaptive_data_curriculum_engine.drawio)

<img src="./assets/showcase/adaptive_data_curriculum_engine.png" width="100%" alt="CorpusForge four-stage radial-halo semantic deduplication and curriculum packaging engine" />

### 16. MeshServe — Sharp Zero-Radius Three-Column Disaggregated GPU & Tiered RDMA Memory Fabric

Partitions a **disaggregated LLM serving cluster** across **three sharp zero-radius dash-dot architectural columns**, connecting a **prefix radix trie router** through a **mirrored high-speed crossbar** between **stacked prefill and decode GPU pools**, **three-tier disaggregated memory racks**, and a **crisp service-level constraint box**.
[Editable `.drawio`](./examples/elastic_cluster_fabric.drawio)

<img src="./assets/showcase/elastic_cluster_fabric.png" width="100%" alt="MeshServe sharp zero-radius three-column disaggregated GPU and tiered RDMA memory fabric" />

---

## How It Works

[Editable `.drawio`](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder end-to-end workflow" />

1. **Interactive Taste Alignment** — Distills your paper draft, codebase, real experimental media, or optional reference figure alongside the built-in 44-exemplar visual vault, locking in **original topology, typography, palette, borders, corner sharpness, and visual density** before synthesis begins.
2. **Composable Vector Synthesis** — Constructs a clean, grid-aligned **native `.drawio` graph** combining box-filling legible labels, genuine serif mathematical notation, affinity matrices, waveforms, histograms, optical paths, 3D geometry, 100 borderless academic, robotics, and AI brand icons, and **aspect-locked real media** with unobstructed orthogonal routing.
3. **Offline 2× Visual Audit, Surgical Repair & Export** — Validates XML structure, renders **local 2× previews** offline via draw.io Desktop or headless Chrome/Edge, inspects zoomed crops to apply **targeted surgical repairs** without disturbing verified regions, and delivers **`.drawio`, crisp PNG, and cropped LaTeX vector PDF** files ready for roundtrip refinement in draw.io Desktop or VS Code.

---

## Contributing

Contributions — borderless academic micro-icons, original editable `.drawio` figures across new domains, rendering improvements, and documentation refinements — are warmly welcomed. Please review [CONTRIBUTING.md](./CONTRIBUTING.md) before opening a pull request.

## License

Released under the [MIT License](./LICENSE).
