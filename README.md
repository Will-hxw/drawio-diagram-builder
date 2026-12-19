<div align="center">

<img src="./assets/brand/logo.svg" width="112" alt="drawio-diagram-builder Logo" />

<h1>drawio-diagram-builder</h1>

<p><strong>Publication-Grade Scientific Figures. Native Editable Vectors.</strong></p>

<p>
An original scientific diagramming skill for top-tier research papers, built for Claude Code, Codex, Cursor, and Antigravity.<br />
Transform paper drafts, mathematical formulations, experimental media, and codebases into natively editable <code>.drawio</code> source files, crisp previews, and LaTeX-ready cropped vector PDFs — engineered for high visual density and publication aesthetics.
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

`drawio-diagram-builder` solves both bottlenecks by pairing **native `.drawio` vector graph semantics** with **interactive visual direction and ultra-high visual encoding density**. Engineered primarily for **original scientific creation** directly from paper drafts, mathematical formulations, experimental media, and ideas — **not merely imitating existing figures** — it translates abstract mechanisms into **matrices, histograms, signal waveforms, unrolled temporal tracks, 3D prisms, and genuine studio renders** rather than sparse boxes with text labels. Every deliverable remains **100% natively editable** with attached orthogonal routing in **draw.io Desktop and VS Code**, **Git-friendly plain-text version control**, and **lossless cropped vector PDFs** ready for LaTeX.

<img src="./assets/showcase/comparison_before_after.png" width="100%" alt="Before and after comparison showing raw LLM diagram output versus drawio-diagram-builder" />

---

## Core Strengths

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>27 Curated High-Density Top-Venue Visual Exemplars</h3>
      Grounds visual judgment in <strong>27 zero-blemish, ultra-high-density visual exemplars</strong> spanning architectures, mathematical mechanisms, neural circuits, physical optics, 3D vision, embodied robotics, and GPU systems. <strong>Typography, palette, surface framing, corner geometry, and connector syntax compose freely</strong> to synthesize manuscript-specific topologies rather than cloning sparse templates.
    </td>
    <td width="50%" valign="top">
      <h3>Show-Never-Label Visual Density &amp; Authentic Media</h3>
      Replaces hollow text-box flowcharts with <strong>genuine visual encodings inside every module</strong> — similarity matrices with colorbars, probability bar histograms, trajectory dot-chains, waveforms, bipartite token graphs, 3D prisms, and <strong>aspect-locked real photos or photorealistic studio renders</strong> instead of crude geometric approximations.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>100 Borderless Academic, Robotics &amp; Official AI Brand Icons + Fill-the-Box Editable Text</h3>
      Includes <strong>100 borderless pure-color academic, robotics, 3D-geometry, and pure-ink operator icons</strong> — featuring <strong>7 official AI and ML ecosystem brand marks</strong> — paired with <strong>generously scaled, box-filling natively editable vector text and genuine serif mathematical typesetting</strong> so every label stays sharp in draw.io and PDF.
    </td>
    <td width="50%" valign="top">
      <h3>Offline 2&times; Visual Critique &amp; Surgical Auto-Repair</h3>
      Renders <strong>local 2&times; high-resolution previews</strong> via draw.io Desktop or headless Chrome/Edge to inspect zoomed crops for encoding density, legibility, alignment, routing, and layering, then applies <strong>targeted surgical repairs</strong> that leave verified regions untouched across late-stage edits and rebuttal cycles.
    </td>
  </tr>
</table>

---

## Showcase Gallery

Scientific visual design spans **both full-width framework teasers and compact focused mechanism, kernel, physics, and hardware figures** — never confined to a single house style. All **22 showcase figures below are 100%-editable `.drawio` diagrams** crafted with `drawio-diagram-builder`, demonstrating **22 distinct high-density topologies, visual languages, and scientific domains**. Open any `.drawio` source file to inspect and edit every block, matrix cell, equation, curve, optical ray, and connector natively.

### 1. OmniRoute — Multi-Panel Vision–Audio Gating Architecture with Zoom Callouts

Unites a **multi-panel cross-modal overview** with color-coded zoomed architectural insets linked by a dashed callout cone, pairing **vivid bold sans-serif hierarchy and crisp black structural ink** with aspect-locked robotics video clips and dual-scale audio waveforms.
[Editable `.drawio`](./examples/prism_multimodal_router.drawio)

<img src="./assets/showcase/prism_multimodal_router.png" width="100%" alt="OmniRoute multi-panel vision-audio gating architecture with zoom callouts" />

### 2. CodeForge-RL — Two-Stage Cold-Start Distillation & Execution-Verified RL Pipeline

Frames a two-stage post-training workflow in **warm editorial typography on an airy pure-white canvas**, connecting **underlined stage headers** with **concrete code repository context, verified execution traces, and multi-objective verification cards** along a strict left-to-right causal flow.
[Editable `.drawio`](./examples/verifiable_code_rl_pipeline.drawio)

<img src="./assets/showcase/verifiable_code_rl_pipeline.png" width="100%" alt="CodeForge-RL two-stage cold-start distillation and execution-verified RL pipeline" />

### 3. Reusable Knowledge Mining & Alignment-Guided Continual Prompt Learning

Applies **strict zero-radius sharp geometry and unified serif mathematical typesetting** across a dual-stage continual learning mechanism, packing **six-by-six grayscale similarity and difference matrices with continuous colorbars, a horizontal score histogram, diagonal-hatched prompt strips, and exact inline equations**.
[Editable `.drawio`](./examples/knowledge_mining_mechanism.drawio)

<img src="./assets/showcase/knowledge_mining_mechanism.png" width="100%" alt="Reusable knowledge mining and alignment-guided continual prompt learning mechanism" />

### 4. Self-Bootstrapped Selective Distillation & Efficiency-Aware GRPO

Pairs **deep-teal and deep-plum solid pill headers** over crisp white analytical cards, encoding **on-policy trajectory dot-chains, salient error markers, Student-versus-Teacher token probability bar histograms, an inline sigmoid length-bonus curve, and full joint training objectives**.
[Editable `.drawio`](./examples/agentic_selective_distillation.drawio)

<img src="./assets/showcase/agentic_selective_distillation.png" width="100%" alt="Self-bootstrapped selective distillation and efficiency-aware GRPO architecture" />

### 5. Continual Embodied Policy & Intra-Group Bowtie Consolidation

Partitions **continual training and online deployment** across a crisp vertical dashed divider in **classic serif notation**, combining **real embodied task frames, frozen-versus-trainable bowtie adapters, a Voronoi skill-cluster map, and a switch-gated consolidation inset**.
[Editable `.drawio`](./examples/continual_embodied_policy.drawio)

<img src="./assets/showcase/continual_embodied_policy.png" width="100%" alt="Continual embodied policy and intra-group bowtie consolidation framework" />

### 6. OmniDoc — Closed-Loop Document Curation & Verification Data Engine

Centers a **three-stage scientific corpus engine** around a **warm radial glow and diagonally hatched pretraining and fine-tuning pools**, uniting numbered crimson stage flags, document thumbnails, multi-model verification gates, and high-precision annotation loops.
[Editable `.drawio`](./examples/omnidoc_curation_engine.drawio)

<img src="./assets/showcase/omnidoc_curation_engine.png" width="100%" alt="OmniDoc closed-loop document curation and verification data engine" />

### 7. Multi-Stage RGB & Thermal-IR Video Condensation and Fusion

Stacks **Training Stage I, Training Stage II, and the test-time Inference Pipeline** under **slate metallic stage headers**, combining **real RGB and thermal-infrared frame stacks, learnable spatiotemporal grids, bipartite query-aggregation graphs, rotary temporal arcs, and a translucent stage zoom cone**.
[Editable `.drawio`](./examples/video_condensation_fusion.drawio)

<img src="./assets/showcase/video_condensation_fusion.png" width="100%" alt="Multi-stage RGB and thermal-IR video condensation and fusion pipeline" />

### 8. Sim-to-Real Humanoid Motion Tracking & Delta-Action Policy Fine-Tuning

Composes an **open four-panel robotics framework divided by crisp dashed rules**, integrating **studio human-to-humanoid retargeting pose sequences, unrolled temporal dynamics tracks with translucent parabolic recurrence ribbons, golden bidirectional reward arrows, and a diagonal zoom cone into aligned simulation physics**.
[Editable `.drawio`](./examples/sim2real_humanoid_motion_rl.drawio)

<img src="./assets/showcase/sim2real_humanoid_motion_rl.png" width="100%" alt="Sim-to-real humanoid motion tracking and delta-action policy fine-tuning" />

### 9. Earthy Continual Drift Calibration & MoE Voronoi Partitioning

Combines **earthy olive, ochre, and terracotta academic styling** with **45-degree diagonally hatched model trapezoids**, pairing a **low-rank bowtie shift estimator**, a **three-region Voronoi k-means MoE router**, **rotated real-photo pixel fusion**, and **fused-prototype nearest-class-mean inference**.
[Editable `.drawio`](./examples/continual_drift_calibration.drawio)

<img src="./assets/showcase/continual_drift_calibration.png" width="100%" alt="Earthy continual drift calibration and MoE Voronoi partitioning architecture" />

### 10. HybGraph-SSM — Hierarchical Dual-Path Graph–State Backbone Anatomy

Distills a dual-path graph and state-space architecture into **scholarly minimalist serif clarity**, partitioning an **open white canvas with vertical dashed dividers** to present **stacked fractional tensor dimensions, residual skip loops, and embedded local-to-global topology micro-graphs**.
[Editable `.drawio`](./examples/hybrid_state_transformer.drawio)

<img src="./assets/showcase/hybrid_state_transformer.png" width="100%" alt="HybGraph-SSM hierarchical dual-path graph-state backbone anatomy" />

### 11. Disentangled Invariant Graph Encoder & Curriculum SuperNet NAS

Structures a three-stage graph architecture search framework across **borderless cool-gray architectural slabs**, pairing **colored community graphs, a braided disentanglement helix, a Weight-share SuperNet, and a three-stage progressive curriculum search timeline**.
[Editable `.drawio`](./examples/invariant_graph_nas_framework.drawio)

<img src="./assets/showcase/invariant_graph_nas_framework.png" width="100%" alt="Disentangled invariant graph encoder and curriculum SuperNet NAS framework" />

### 12. Hierarchical Block-Sparse Router & Fused Flash-GQA Attention Kernel

Maps a **left-to-right dual-lane sparse attention architecture** in a **refined cool-tone glacier-sky, periwinkle, and seafoam academic palette**, uniting **stacked multi-head token capsules, a four-by-six paged KV memory bank, a ten-bar thresholded importance histogram, a binary Top-k mask strip, a six-by-six block-sparse causal matrix, stacked-fraction attention equations, online Log-Sum-Exp merging, and a sigmoid output gate**.
[Editable `.drawio`](./examples/dynamic_kv_indexer_kernel.drawio)

<img src="./assets/showcase/dynamic_kv_indexer_kernel.png" width="100%" alt="Hierarchical block-sparse router and fused Flash-GQA attention kernel" />

### 13. Dual-Path Temporal Codebook Quantization & Residual Forecaster

Integrates **patch-wise quantization, dual-path residual forecasting, and reliability-aware codebook clustering** across borderless pale-gray stage slabs, embedding **continuous multi-channel signal waveforms, residual addition nodes, and codebook cluster updates**.
[Editable `.drawio`](./examples/temporal_codebook_forecaster.drawio)

<img src="./assets/showcase/temporal_codebook_forecaster.png" width="100%" alt="Dual-path temporal codebook quantization and residual forecaster" />

### 14. Residual-Bus Hybrid Attention & Sparse Mixture-of-Experts Backbone

Presents a tall **LaTeX-serif vertical hybrid stack** alongside a **parallel burgundy cross-layer residual highway**, clearly distinguishing **shared experts, active routed experts, and ghost inactive experts** with crisp hairline ink and an inline router gate distribution.
[Editable `.drawio`](./examples/residual_bus_moe_architecture.drawio)

<img src="./assets/showcase/residual_bus_moe_architecture.png" width="100%" alt="Residual-bus hybrid attention and sparse Mixture-of-Experts backbone" />

### 15. Dual-Stream Neural Circuit Mechanisms & Causal Intervention Pathways

Illustrates a **mechanistic dual-stream neural circuit** using **strict semantic wire color coding** to separate vector streams, matrix streams, write gates, and read heads across stacked attention and feed-forward sub-layers with compact tensor signatures.
[Editable `.drawio`](./examples/neural_circuit_mechanisms.drawio)

<img src="./assets/showcase/neural_circuit_mechanisms.png" width="100%" alt="Dual-stream neural circuit mechanisms and causal intervention pathways" />

### 16. Morandi Isometric 3D Feature Prisms & 2D Structural-Entropy Coding Tree

Combines **low-saturation Morandi 3D isometric encoder-decoder prisms** with **real degraded-to-restored imagery, six parallel restoration orderings, evolving feature-similarity graphs, and a 2D structural-entropy coding tree** unified under serif notation.
[Editable `.drawio`](./examples/isometric_3d_restoration_tree.drawio)

<img src="./assets/showcase/isometric_3d_restoration_tree.png" width="100%" alt="Morandi isometric 3D feature prisms and 2D structural-entropy coding tree" />

### 17. Disaggregated Prefill–Decode GPU Serving & Tiered KV-Cache Cluster

Organizes a **disaggregated LLM serving system** across **tricolor dash-dot horizontal swimlanes and sharp zero-radius hardware stacks**, connecting cache-aware schedulers, **stacked GPU/CPU/SSD KV-cache pools, a central RDMA transfer hub, and explicit latency-throughput SLO formulations**.
[Editable `.drawio`](./examples/disaggregated_gpu_serving.drawio)

<img src="./assets/showcase/disaggregated_gpu_serving.png" width="100%" alt="Disaggregated prefill-decode GPU serving and tiered KV-cache cluster" />

### 18. Physically-Based Time-Resolved Neural Rendering & Transient Radiance Curves

Pairs a **photorealistic dark-studio Cornell-box glass-and-mirror render** overlaid with **collinear multi-bounce optical rays, pulsed emitter rings, and zoomed surface insets** alongside **strict zero-radius equation cards and stacked direct-versus-indirect transient radiance curves**.
[Editable `.drawio`](./examples/time_resolved_neural_rendering.drawio)

<img src="./assets/showcase/time_resolved_neural_rendering.png" width="100%" alt="Physically-based time-resolved neural rendering and transient radiance curves" />

### 19. Geometric Manifold Comparison of ODE Inversion & FlowEdit

Contrasts **three generative image-editing formulations across an open white three-column canvas** split by crisp vertical dashed dividers, uniting **translucent radial manifold clouds, curved ODE trajectories, tangent velocity-subtraction parallelograms, and photorealistic five-frame Tiger-to-Cat filmstrips**.
[Editable `.drawio`](./examples/manifold_flow_editing_mechanism.drawio)

<img src="./assets/showcase/manifold_flow_editing_mechanism.png" width="100%" alt="Geometric manifold comparison of ODE inversion and FlowEdit" />

### 20. CXL 3.0 & GDDR6-PIM Sculptural 3D Near-Memory Silicon Architecture

Depicts a **zero-box-wall CXL 3.0 and GDDR6-PIM silicon architecture on a clean open canvas**, pairing **three-dimensional CXL flit slabs, an unboxed four-by-four crossbar lattice, a segmented VLIW ribbon, a three-dimensional packed INT4 weight prism, an open four-lane MAC reduction tree with SFU curve, eight standing three-dimensional SRAM bank blades, sixteen physical four-bank-group DRAM dies on a silicon substrate, and a sunlit-cream zoomed single-bank SIMD micro-circuit**.
[Editable `.drawio`](./examples/cxl_pim_accelerator_fabric.drawio)

<img src="./assets/showcase/cxl_pim_accelerator_fabric.png" width="100%" alt="CXL 3.0 and GDDR6-PIM sculptural 3D near-memory silicon architecture" />

### 21. GPU Memory Bandwidth Hierarchy, 128B XOR Bank Swizzle & Open-Canvas SM FlashAttention

Unites a **pure open-white heat-gradient memory bandwidth pyramid with matching latency bars, a Linear-versus-XOR bank-conflict Latin square, and a four-track asynchronous warp-group execution timeline** on the left with an **unboxed Streaming Multiprocessor FlashAttention pipeline** on the right featuring **tilted three-dimensional HBM3e tensor slabs, a floating TMA funnel, a circular four-stage barrier ring with phase bits, ping-pong swizzled SRAM tile grids, dual three-dimensional WGMMA systolic arrays, a six-by-six causal score heatmap with colorbar, Online Softmax running statistics, a closed rescaling recurrence loop, and a three-dimensional coalesced output prism**.
[Editable `.drawio`](./examples/gpu_tensor_memory_hierarchy.drawio)

<img src="./assets/showcase/gpu_tensor_memory_hierarchy.png" width="100%" alt="GPU memory bandwidth hierarchy, 128B XOR bank swizzle and open-canvas SM FlashAttention" />

### 22. Vertical Macro Hybrid Tower with Dual Sunlit-Amber Micro Zoom Panels

Pairs a **monochrome vertical macro language-model tower, nested loop markers, and straight diagonal specification callouts** on the left with **two sunlit-amber crimson-dashed micro expansion panels** on the right detailing **shared-plus-routed SwiGLU MoE and a gated linear-attention kernel**.
[Editable `.drawio`](./examples/vertical_macro_micro_tower.drawio)

<img src="./assets/showcase/vertical_macro_micro_tower.png" width="100%" alt="Vertical macro hybrid tower with dual sunlit-amber micro zoom panels" />

---

## How It Works

[Editable `.drawio`](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder end-to-end workflow" />

1. **Interactive Taste Alignment** — Distills your paper draft, codebase, real experimental media, or optional reference figure alongside the built-in 27-exemplar high-density vault, locking in **topology, visual encoding density, typography, palette, borders, and corner sharpness** before synthesis begins.
2. **Composable Vector Synthesis** — Constructs a clean, grid-aligned **native `.drawio` graph** combining box-filling legible labels, genuine serif mathematical notation, affinity matrices, waveforms, histograms, optical paths, 3D geometry, 100 borderless academic, robotics, and AI brand icons, and **aspect-locked real media** with unobstructed orthogonal routing.
3. **Offline 2× Visual Audit, Surgical Repair & Export** — Validates XML structure, renders **local 2× previews** offline via draw.io Desktop or headless Chrome/Edge, inspects zoomed crops to apply **targeted surgical repairs** without disturbing verified regions, and delivers **`.drawio`, crisp PNG, and cropped LaTeX vector PDF** files ready for roundtrip refinement in draw.io Desktop or VS Code.

---

## Contributing

Contributions — borderless academic micro-icons, high-density editable `.drawio` figures across new domains, rendering improvements, and documentation refinements — are warmly welcomed. Please review [CONTRIBUTING.md](./CONTRIBUTING.md) before opening a pull request.

## License

Released under the [MIT License](./LICENSE).
