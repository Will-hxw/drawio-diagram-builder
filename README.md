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
      <h3>30 Built-In Top-Venue Visual Exemplars &amp; Composable Taste</h3>
      Grounds visual judgment in <strong>30 curated top-venue visual exemplars</strong> spanning architectures, mathematical mechanisms, neural circuits, 3D geometry, hardware, and distributed systems. <strong>Typography, palette, surface framing, corner geometry, and connector syntax compose freely</strong> to fit each paper rather than locking you into rigid presets.
    </td>
    <td width="50%" valign="top">
      <h3>Interactive Visual Direction Before Drawing</h3>
      Leads a focused consultation on <strong>narrative topology, canvas scale, typography, color temperature, framing, and domain micro-components</strong> before writing a single shape — turning manuscripts, experimental media, and codebases into bespoke original figures with immediate aesthetic alignment.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>90 Borderless Academic &amp; Official AI Brand Icons + 100% Editable Text</h3>
      Includes <strong>90 borderless pure-color academic micro-icons and pure-ink operators</strong> — featuring <strong>7 official AI and ML ecosystem brand marks</strong> — alongside <strong>100% natively editable vector text and genuine serif mathematical typesetting</strong> so every label stays sharp and selectable in draw.io and PDF.
    </td>
    <td width="50%" valign="top">
      <h3>Offline 2&times; Visual Critique &amp; Surgical Auto-Repair</h3>
      Renders <strong>local 2&times; high-resolution previews</strong> via draw.io Desktop or headless Chrome/Edge to inspect zoomed crops for legibility, alignment, routing, and layering, then applies <strong>targeted surgical repairs</strong> that leave verified regions untouched across late-stage edits and rebuttal cycles.
    </td>
  </tr>
</table>

---

## Showcase Gallery

Scientific visual design spans **both full-width framework teasers and compact focused mechanism, kernel, and hardware figures** — never confined to a single house template. All **12 showcase figures below are completely original, 100%-editable `.drawio` diagrams** authored with `drawio-diagram-builder`, demonstrating **12 distinct visual styles and diagram types**. Open any `.drawio` source file to inspect and edit every block, matrix cell, equation, waveform, and connector natively.

### 1. OmniRoute — Multi-Panel Vision–Audio Gating Architecture with Zoom Callouts

Unites a **multi-panel cross-modal overview** with color-coded zoomed architectural insets linked by a dashed callout cone, pairing **vivid bold sans-serif hierarchy and crisp black structural ink** with aspect-locked robotics video clips and dual-scale audio waveforms.
[Editable `.drawio`](./examples/prism_multimodal_router.drawio)

<img src="./assets/showcase/prism_multimodal_router.png" width="100%" alt="OmniRoute multi-panel vision-audio gating architecture with zoom callouts" />

### 2. CodeForge-RL — Two-Stage Cold-Start Distillation & Execution-Verified RL Pipeline

Frames a two-stage post-training workflow in **warm editorial typography on an airy pure-white canvas**, connecting **underlined stage headers** with **concrete code repository, execution trace, and multi-objective verification cards** along a strict left-to-right causal flow.
[Editable `.drawio`](./examples/verifiable_code_rl_pipeline.drawio)

<img src="./assets/showcase/verifiable_code_rl_pipeline.png" width="100%" alt="CodeForge-RL two-stage cold-start distillation and execution-verified RL pipeline" />

### 3. SpecMem — Spectral Basis Mining & Online Subspace Alignment Mechanism

Applies **Swiss-sharp zero-radius geometry** and **full serif academic typesetting** to integrate **grayscale affinity matrices, a continuous colorbar, a spectral energy histogram, and diagonally hatched basis strips** at high information density.
[Editable `.drawio`](./examples/spectral_memory_mechanism.drawio)

<img src="./assets/showcase/spectral_memory_mechanism.png" width="100%" alt="SpecMem spectral basis mining and online subspace alignment mechanism" />

### 4. HybGraph-SSM — Hierarchical Dual-Path Graph–State Backbone Anatomy

Distills a dual-path graph and state-space architecture into **scholarly minimalist serif clarity**, partitioning an **open white canvas with vertical dashed dividers** to present **stacked fractional tensor dimensions, residual skip loops, and embedded local-to-global topology micro-graphs**.
[Editable `.drawio`](./examples/hybrid_state_transformer.drawio)

<img src="./assets/showcase/hybrid_state_transformer.png" width="100%" alt="HybGraph-SSM hierarchical dual-path graph-state backbone anatomy" />

### 5. SkillWeave — Continual Embodied Manipulation Policy with Train / Deploy Split

Combines **aspect-locked real robot manipulation imagery** along a continual task timeline with a **Voronoi skill-cluster map**, color-coded **frozen and trainable bowtie adapters**, and a **switchable consolidation inset** separating offline training from live deployment.
[Editable `.drawio`](./examples/embodied_continual_policy.drawio)

<img src="./assets/showcase/embodied_continual_policy.png" width="100%" alt="SkillWeave continual embodied manipulation policy with train and deploy split" />

### 6. FlashScout — Block-Adaptive Grouped-Query Sparse Attention Kernel

Focuses on **single-kernel algorithmic anatomy** using **ultra-clean monochrome academic ink** elevated by a **single emerald spotlight path**, uniting stacked multi-head latent vectors, rotary position pathways, and an **inline top-k selection histogram**.
[Editable `.drawio`](./examples/dynamic_kv_indexer_kernel.drawio)

<img src="./assets/showcase/dynamic_kv_indexer_kernel.png" width="100%" alt="FlashScout block-adaptive grouped-query sparse attention kernel" />

### 7. MatrixFlow — Dual-Stream Neural State Circuit & Signature Modules

Models a **precision mechanistic neural circuit** whose **semantic wires are color-coded by token, state, read, and write pathways**, decomposing signature gating and recurrence sub-modules with uncluttered signal clarity.
[Editable `.drawio`](./examples/neural_circuit_mechanisms.drawio)

<img src="./assets/showcase/neural_circuit_mechanisms.png" width="100%" alt="MatrixFlow dual-stream neural state circuit and signature modules" />

### 8. TensorCXL — Heterogeneous CXL Near-Memory Systolic Accelerator

Presents a **compact sharp-cornered hardware block diagram** built from **deep-navy zero-radius blocks and bold oversized serif labels**, organizing parallel near-memory systolic arrays across **three cleanly separated inter-device, intra-device, and control bus tiers**.
[Editable `.drawio`](./examples/hetero_cxl_accelerator.drawio)

<img src="./assets/showcase/hetero_cxl_accelerator.png" width="100%" alt="TensorCXL heterogeneous CXL near-memory systolic accelerator" />

### 9. SciCorpus-Engine — Three-Stage Multimodal Scientific Corpus Curation Pipeline

Maps a **modern three-stage data-engineering workflow** anchored by a **soft radial focal glow**, pairing **diagonally hatched multimodal data pools** and metric-gated screening loops with **pure borderless icons** and crisp stage progression.
[Editable `.drawio`](./examples/omnidoc_curation_engine.drawio)

<img src="./assets/showcase/omnidoc_curation_engine.png" width="100%" alt="SciCorpus-Engine three-stage multimodal scientific corpus curation pipeline" />

### 10. WaveBook — Dual-Path Temporal Codebook Forecasting & Online Refinement

Organizes a dual-path time-series forecasting framework on **borderless cool-gray stage slabs**, seamlessly combining **crisp inline multi-channel signal waveforms**, quantized codebook lookup blocks, and **organic latent cluster hulls**.
[Editable `.drawio`](./examples/temporal_codebook_forecaster.drawio)

<img src="./assets/showcase/temporal_codebook_forecaster.png" width="100%" alt="WaveBook dual-path temporal codebook forecasting and online refinement" />

### 11. IsoField — Adaptive 3D Isometric Scene Decomposition & Coding-Tree Synthesis

Pairs **muted mineral 3D isometric prisms, stacked feature slabs, and specialist cylinders** with **real multi-view RGB and 3D point-cloud frames**, projecting down via dashed callout rays into a **similarity graph-to-hierarchical coding-tree reduction**.
[Editable `.drawio`](./examples/isometric_3d_scene_pipeline.drawio)

<img src="./assets/showcase/isometric_3d_scene_pipeline.png" width="100%" alt="IsoField adaptive 3D isometric scene decomposition and coding-tree synthesis" />

### 12. KVFabric — Disaggregated Prefill–Decode Cluster & Elastic RDMA Memory Fabric

Separates a distributed LLM serving cluster with **crisp pure-white dash-dot architectural swimlanes**, showcasing **2.5D stacked prefill and decode GPU pools**, tiered **HBM, DRAM, and NVMe memory racks** over a shared RDMA transfer fabric, and right-aligned **SLO optimization brackets**.
[Editable `.drawio`](./examples/disaggregated_gpu_serving.drawio)

<img src="./assets/showcase/disaggregated_gpu_serving.png" width="100%" alt="KVFabric disaggregated prefill-decode cluster and elastic RDMA memory fabric" />

---

## How It Works

[Editable `.drawio`](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder end-to-end workflow" />

1. **Interactive Taste Alignment** — Distills your paper draft, codebase, real experimental media, or optional reference figure alongside the built-in 30-exemplar visual vault, locking in **topology, typography, palette, borders, geometry, and visual density** before synthesis begins.
2. **Composable Vector Synthesis** — Constructs a clean, grid-aligned **native `.drawio` graph** combining genuine serif mathematical notation, affinity matrices, waveforms, histograms, 3D geometry, borderless academic and AI brand icons, and **aspect-locked real media** with unobstructed orthogonal routing.
3. **Offline 2× Visual Audit, Surgical Repair & Export** — Validates XML structure, renders **local 2× previews** offline via draw.io Desktop or headless Chrome/Edge, inspects zoomed crops to apply **targeted surgical repairs** without disturbing verified regions, and delivers **`.drawio`, crisp PNG, and cropped LaTeX vector PDF** files ready for roundtrip refinement in draw.io Desktop or VS Code.

---

## Contributing

Contributions — borderless academic micro-icons, original editable `.drawio` figures across new domains, rendering improvements, and documentation refinements — are warmly welcomed. Please review [CONTRIBUTING.md](./CONTRIBUTING.md) before opening a pull request.

## License

Released under the [MIT License](./LICENSE).
