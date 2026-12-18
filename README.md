<div align="center">

<img src="./assets/brand/logo.svg" width="112" alt="drawio-diagram-builder Logo" />

<h1>drawio-diagram-builder</h1>

<p><strong>Publication-Grade Scientific Figures. Native Editable Vectors.</strong></p>

<p>
An original scientific diagramming skill for top-tier research papers, built for Codex, Claude Code, Antigravity, and Cursor.<br />
Translate paper drafts, mathematical formulations, and experimental media into natively editable <code>.drawio</code> source files, crisp previews, and LaTeX-ready cropped vector PDFs — aligned to your exact visual taste.
</p>

<p>
  <a href="#quick-start">Quick Start</a> &middot;
  <a href="#why-drawio-diagram-builder">Why</a> &middot;
  <a href="#showcase">Showcase</a> &middot;
  <a href="#how-it-works">How It Works</a> &middot;
  <a href="#contributing">Contributing</a>
</p>

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-0969da?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Agents-Codex%20%7C%20Claude%20Code%20%7C%20Antigravity%20%7C%20Cursor-4f46e5?style=flat-square" alt="Supported Agents" />
  <img src="https://img.shields.io/badge/Output-.drawio%20%7C%20PNG%20%7C%20Vector%20PDF-0f766e?style=flat-square" alt="Output Formats" />
  <img src="https://img.shields.io/badge/Runtime-Python%20%3E%3D3.8%20%C2%B7%20Zero%20Deps-334155?style=flat-square" alt="Zero Dependencies" />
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

Copy and send this prompt directly to Codex, Claude Code, Antigravity, or Cursor:

```text
Install the drawio-diagram-builder skill from https://github.com/Will-hxw/drawio-diagram-builder into my agent skills directory so I can author editable .drawio scientific figures.
```

**Requirements**: `Python 3.8+`, along with local **draw.io Desktop** or **Chrome / Edge** for offline preview rendering.

### Example Prompts

- **Original figure from paper drafts & equations**:
  > *"Read `method.tex` and design a two-column framework overview depicting our vision encoder, cross-modal fusion module, and training objectives. Deliver an editable `.drawio` source, a crisp PNG preview, and a cropped vector PDF for LaTeX."*
- **Combining vector diagrams with real experimental media**:
  > *"Build an embodied manipulation architecture from our notes and embed `./frames/third_person.png`, `./frames/wrist.png`, and `./frames/pointcloud.png` on the left while preserving their original aspect ratios."*
- **Customizing visual language or adapting a reference figure**:
  > *"Adopt the clean typography, restrained palette, and spatial rhythm of `reference_paper_fig2.png` to illustrate our three-stage alignment pipeline as a natively editable `.drawio` figure."*
- **Targeted surgical revision during review**:
  > *"Preserve the existing layout of `overview.drawio`, revise the bottom loss term, add a residual skip connection into the decoder, and re-export the PNG preview and cropped vector PDF."*

---

## Why `drawio-diagram-builder`

Authoring camera-ready figures for NeurIPS, CVPR, ICLR, ICML, OSDI, or RSS exposes a structural limitation in conventional tools. **PowerPoint is engineered for slides rather than graph topologies**: repositioning a module **detaches connectors**, binary `.pptx` archives **cannot be diffed in Git or surgically patched**, and PDF export frequently introduces font drift and uneven margins. **Raster AI image generators** carry a deeper flaw — pixel synthesis **hallucinates mathematical notation**, misdirects causal arrows, and **forces full regeneration** whenever a reviewer requests a renamed symbol or new branch.

`drawio-diagram-builder` eliminates both bottlenecks by pairing **native `.drawio` XML graph semantics** with **interactive visual consultation**. Engineered primarily for **original scientific diagramming**, it translates your paper drafts, equations, experimental imagery, and codebase into bespoke figures — aligning with you on **topology, typography, palette, geometry, and component visual encoding** rather than confining your manuscript to rigid templates, while also supporting reference style adaptation and faithful reproduction whenever needed. Every figure remains **100% natively editable** with attached orthogonal routing in **draw.io Desktop and VS Code**, **Git-friendly version control**, and **lossless cropped vector PDF** output for LaTeX.

<img src="./assets/showcase/comparison_before_after.png" width="100%" alt="Before and after comparison showing raw LLM diagram output versus drawio-diagram-builder" />

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Original Creation via Interactive Consultation</h3>
      Aligns on <strong>topology, typography, color temperature, geometry, and visual encoding</strong> directly from your paper or codebase — composing bespoke figures tailored to each manuscript rather than enforcing rigid AI templates.
    </td>
    <td width="50%" valign="top">
      <h3>Native Graph Vectors &amp; LaTeX-Ready PDF</h3>
      Every block, formula, micro-icon, and connector is a <strong>native draw.io vector object</strong> with attached orthogonal routing, <strong>Git-diffable XML</strong>, seamless editing in <strong>draw.io Desktop or VS Code</strong>, and <strong>lossless cropped vector PDFs</strong> for LaTeX.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Offline Visual Audit &amp; Surgical Revision</h3>
      Renders <strong>local offline previews</strong> so your agent audits legibility, contrast, spatial balance, and causal arrow direction — applying <strong>targeted surgical patches</strong> that keep untouched regions intact across late-stage edits and rebuttal cycles.
    </td>
    <td width="50%" valign="top">
      <h3>Real Experimental Media &amp; Style Continuity</h3>
      Integrates <strong>real camera frames, 3D point clouds, plots, and reference cues</strong> with aspect-locked precision, adapts to reference visual styles on demand, and maintains <strong>consistent visual identity</strong> across multi-figure manuscripts.
    </td>
  </tr>
</table>

---

## Showcase

Scientific visual design is **freely composable**, never confined to a fixed catalog of presets. **Typography, color temperature, line weight, container framing, and domain primitives** combine organically to serve each paper's exact argument. The **six contrasting figures** below span computer vision, post-training, continual learning, agentic reinforcement learning, embodied robotics, and distributed inference systems. Download any `.drawio` source file to inspect and edit every component, matrix cell, equation, and connector natively.

### Multi-Panel Cross-Modal Adapter Architecture

Pairs a **macro overview panel** with color-coded **zoomed architectural insets** linked by a dashed callout cone, uniting **vivid focal contrast**, **crisp serif mathematical notation**, stacked video frames, and direct-mounted frozen/tunable parameter cues.
[Download `.drawio`](./examples/ccf_adapter_architecture.drawio)

<img src="./assets/showcase/ccf_adapter_architecture.png" width="100%" alt="Multi-Panel Cross-Modal Adapter Architecture" />

### Two-Stage SFT & Multi-Objective RL Pipeline

Structures a two-stage post-training workflow in a **warm editorial narrative style**, combining **underlined stage framing** and restrained pastel accents with **concrete prompt, structured JSON rollout, and multi-objective reward evidence cards**.
[Download `.drawio`](./examples/rl_training_pipeline.drawio)

<img src="./assets/showcase/rl_training_pipeline.png" width="100%" alt="Two-Stage SFT and Multi-Objective RL Pipeline" />

### Continual Knowledge Mining & Prompt Learning

Employs **Swiss-sharp right-angle geometry** and **full serif academic typesetting** to integrate **grayscale similarity matrices, continuous colorbars, cumulative histograms, diagonally hatched prompt strips**, and domain-iteration timeline rails at high information density.
[Download `.drawio`](./examples/knowledge_mining_mechanism.drawio)

<img src="./assets/showcase/knowledge_mining_mechanism.png" width="100%" alt="Continual Knowledge Mining and Prompt Learning" />

### Decision-Aligned Agentic RL & Hierarchical Credit Assignment

Organizes a dense agentic RL framework inside **dual-tone teal-and-violet editorial cards**, uniting **teacher–student trajectory chains**, a **cross-rollout alignment heatmap**, a **continuous JSD decision-span profile curve**, and a **Semi-Markov episode hierarchy tree**.
[Download `.drawio`](./examples/agentic_credit_assignment.drawio)

<img src="./assets/showcase/agentic_credit_assignment.png" width="100%" alt="Decision-Aligned Agentic RL and Hierarchical Credit Assignment" />

### 3D-Aware Embodied Scene Restoration & Structural-Entropy Routing

Balances a **low-saturation Morandi palette** and **pure serif hierarchy** with **3D isometric encoder/decoder prisms**, **horizontal restoration cylinders**, a **low-rank bowtie adapter**, **aspect-locked multi-view camera and 3D point-cloud observations**, and a **feature similarity graph paired with its 2D structural-entropy coding tree**.
[Download `.drawio`](./examples/isometric_vision_restoration.drawio)

<img src="./assets/showcase/isometric_vision_restoration.png" width="100%" alt="3D-Aware Embodied Scene Restoration and Structural-Entropy Routing" />

### KVCache-Centric Disaggregated LLM Serving

Maps a distributed inference architecture with **airy minimalist systems precision**, integrating **three color-coded dash-dot swimlanes**, **2.5D stacked GPU instance nodes**, **Paged KV page tables**, a **layer-pipelined compute–RDMA overlap Gantt chart**, a **block-sparse decode mask**, and right-hand **optimization brackets**.
[Download `.drawio`](./examples/disaggregated_llm_serving.drawio)

<img src="./assets/showcase/disaggregated_llm_serving.png" width="100%" alt="KVCache-Centric Disaggregated LLM Serving" />

---

## How It Works

[Editable `.drawio`](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder end-to-end workflow" />

1. **Interactive Aesthetic Consultation** — Distills your paper, codebase, experimental media, or optional reference figure into a tailored visual plan, aligning on **topology, palette, typography, geometry, and component visual encoding** before synthesis begins.
2. **Composable Vector Synthesis** — Constructs a clean, grid-aligned **native `.drawio` graph** combining mathematical notation, scientific micro-icons, matrices, micro-plots, 3D geometric primitives, and **aspect-locked experimental imagery** with unobstructed orthogonal routing.
3. **Offline Visual Audit, Surgical Patching & Export** — Renders **local offline previews** to verify legibility, spatial balance, and causal arrow accuracy, applies **targeted surgical patches** without disturbing verified regions, and delivers **`.drawio`, crisp PNG, and cropped LaTeX vector PDF** outputs ready for roundtrip refinement in draw.io Desktop or VS Code.

---

## Contributing

Contributions — academic micro-icons, cross-domain editable paper figures, rendering refinements, and documentation improvements — are warmly welcomed. Please review [CONTRIBUTING.md](./CONTRIBUTING.md) before opening a pull request.

## License

Released under the [MIT License](./LICENSE).
