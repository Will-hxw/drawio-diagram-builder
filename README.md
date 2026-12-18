<div align="center">

<img src="./assets/brand/logo.svg" width="112" alt="drawio-diagram-builder Logo" />

<h1>drawio-diagram-builder</h1>

<p><strong>Top-Venue Precision. Editable Native Vectors.</strong></p>

<p>
A scientific diagramming skill for CCF-A research papers, built for GPT, Claude, and Gemini.<br />
Generate publication-ready architectures, pipelines, and system figures as natively editable <code>.drawio</code> source files, crisp previews, and LaTeX-ready cropped vector PDFs — without generic AI template aesthetics.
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
  <img src="https://img.shields.io/badge/Agents-Codex%20%7C%20Claude%20Code%20%7C%20Antigravity%20%7C%20Cursor-4f46e5?style=flat-square" alt="Agents: Codex | Claude Code | Antigravity | Cursor" />
  <img src="https://img.shields.io/badge/Python-%3E%3D3.8-334155?style=flat-square" alt="Python >=3.8" />
  <a href="https://github.com/Will-hxw/drawio-diagram-builder/actions/workflows/ci.yml"><img src="https://github.com/Will-hxw/drawio-diagram-builder/actions/workflows/ci.yml/badge.svg" alt="CI Status" /></a>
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

Copy and send this message directly to Codex, Claude Code, Antigravity, or Cursor:

```text
Install the drawio-diagram-builder skill from https://github.com/Will-hxw/drawio-diagram-builder into my agent skills directory so I can use it to create editable .drawio scientific figures.
```

**Requirements**: `Python 3.8+`, along with local **draw.io Desktop** or **Chrome / Edge** for visual preview rendering.

### Example Prompts

- **From a paper or rough idea**:
  > *"Read `method.tex` and design a two-column framework overview figure showing our encoder, cross-modal fusion module, and training objectives. Deliver an editable `.drawio`, a crisp PNG preview, and a cropped vector PDF for LaTeX."*
- **Combining diagrams with real experimental images**:
  > *"Build a dual-frequency embodied robot architecture from our notes and embed `./frames/third_person.png`, `./frames/wrist.png`, and `./frames/pointcloud.png` on the left with their original proportions preserved."*
- **Matching a reference figure's visual style**:
  > *"Use `reference_paper_fig2.png` as our visual style anchor and draw our three-stage alignment pipeline in the same crisp typography, color contrast, and clean layout rhythm."*
- **Targeted local refinement**:
  > *"Keep the rest of `overview.drawio` untouched, rename the bottom loss label, add a skip connection to the decoder, and re-export the preview and cropped PDF."*

---

## Why `drawio-diagram-builder`

Creating camera-ready figures for NeurIPS, CVPR, ICLR, ICML, OSDI, or RSS usually forces an uncomfortable trade-off. Asking a general-purpose model to draw a diagram directly often yields muted gray boxes, oversized containers around tiny labels, tangled arrows, and an unmistakable boilerplate AI look. End-to-end image generators can look lively at first glance, yet leave you stuck the night before a deadline when a single renamed symbol, adjusted loss term, or shifted module means starting over.

`drawio-diagram-builder` bridges that gap: figures carry the crisp contrast, tight visual density, and stylistic range of top-venue papers, while staying 100% natively editable in draw.io so you can drag any block, refine any equation, and export a cropped vector PDF straight into LaTeX.

<img src="./assets/showcase/comparison_before_after.png" width="100%" alt="Before and after comparison showing raw LLM diagram output versus drawio-diagram-builder" />

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Publication Aesthetics, Not AI Templates</h3>
      High-contrast luminous color palettes, deliberate sharp and rounded geometry, clear mathematical typography, and tight spatial density calibrated against real top-venue visual exemplars — instead of repetitive gray-washed boxes.
    </td>
    <td width="50%" valign="top">
      <h3>100% Editable Vectors &amp; LaTeX-Ready PDF</h3>
      Every box, label, equation, micro-icon, and connector is a native draw.io vector object whose arrows stay attached as you move blocks, alongside crisp preview renders and lossless cropped vector PDFs ready for LaTeX.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Built-In Visual Review &amp; Surgical Refinement</h3>
      Renders local offline previews automatically so your agent inspects typography, contrast, tightness, and arrow routing with fresh eyes — applying targeted local patches rather than rewriting from scratch and converging cleanly.
    </td>
    <td width="50%" valign="top">
      <h3>Adapts to Your Workflow &amp; Assets</h3>
      Offers concrete layout suggestions when your idea is still evolving, naturally embeds real experimental photos or adapts to reference figures when provided, and flows smoothly from first draft to conversational edits to final polish in draw.io Desktop.
    </td>
  </tr>
</table>

---

## Showcase

Every figure below was authored with `drawio-diagram-builder` across distinct research domains and visual styles. Download any `.drawio` source file to open and edit every module, matrix cell, formula, and connector natively in draw.io.

### Multi-Panel Cross-Modal Adapter Architecture

Combines a macro overview panel with color-coded zoomed module views, clean geometric hierarchy, clear mathematical notation, and compact visual cues for frozen and trainable components.
[Download `.drawio`](./examples/ccf_adapter_architecture.drawio)

<img src="./assets/showcase/ccf_adapter_architecture.png" width="100%" alt="Multi-Panel Cross-Modal Adapter Architecture" />

### Two-Stage SFT & Multi-Objective RL Pipeline

Illustrates a two-stage post-training workflow in a warm editorial style, pairing clear underlined stage headers with concrete prompt, structured output, and reward evaluation cards.
[Download `.drawio`](./examples/rl_training_pipeline.drawio)

<img src="./assets/showcase/rl_training_pipeline.png" width="100%" alt="Two-Stage SFT and Multi-Objective RL Pipeline" />

### Continual Knowledge Mining & Prompt Learning

Uses sharp right-angle geometry and serif mathematical typesetting to organize similarity matrices, color scales, distribution bars, diagonal hatched prompts, and multi-domain brackets at high information density.
[Download `.drawio`](./examples/knowledge_mining_mechanism.drawio)

<img src="./assets/showcase/knowledge_mining_mechanism.png" width="100%" alt="Continual Knowledge Mining and Prompt Learning" />

### Dual-Frequency Embodied VLA System

Pairs a slow vision-language planner with a fast flow-matching action expert while cleanly embedding real third-person camera, wrist view, and 3D point-cloud observations with preserved aspect ratios.
[Download `.drawio`](./examples/b2_embodied_vla_hybrid.drawio)

<img src="./assets/showcase/b2_embodied_vla_hybrid.png" width="100%" alt="Dual-Frequency Embodied VLA System" />

### Disaggregated Prefill–Decode LLM Serving

Maps a distributed inference topology across prefill workers, high-speed memory transfer, decode clusters, control-plane routing, and tiered host caching with clean, unobstructed edge labels.
[Download `.drawio`](./examples/b3_mlsys_distributed.drawio)

<img src="./assets/showcase/b3_mlsys_distributed.png" width="100%" alt="Disaggregated Prefill-Decode LLM Serving" />

---

## How It Works

[Editable `.drawio`](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder end-to-end workflow" />

1. **Design & Visual Calibration** — Aligns on diagram structure from your paper, rough notes, or real assets, calibrating proportion, tightness, and palette against your reference image or built-in top-venue visual exemplars.
2. **Structured Vector Synthesis** — Authors a clean, grid-aligned native `.drawio` figure with crisp typography, mathematical notation, academic micro-icons, and aspect-locked experimental media.
3. **Local Preview, Visual Review & Export** — Renders offline previews locally to verify layout tightness, legibility, and arrow routing, makes targeted local adjustments when needed, and delivers `.drawio`, PNG, and cropped vector PDF outputs ready for LaTeX and draw.io Desktop.

---

## Contributing

Contributions — academic micro-icons, editable paper figure examples, rendering improvements, and documentation refinements — are always welcome. Please see [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines.

## License

Released under the [MIT License](./LICENSE).
