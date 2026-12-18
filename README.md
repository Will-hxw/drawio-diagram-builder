<div align="center">

<img src="./assets/brand/logo.svg" width="116" alt="drawio-diagram-builder Logo" />

<h1>drawio-diagram-builder</h1>

<p><strong>Top-Venue Precision. Editable Native Vectors.</strong></p>

<p>
A zero-dependency, zero-AI-taste CCF-A scientific diagramming skill for 2026 frontier coding agents (GPT-5/6, Claude Opus, Gemini).<br />
Turn papers, codebases, real experiment media, and reference figures into 100% natively editable <code>.drawio</code> sources, crisp 2&times; <code>.png</code> previews, and 1-page LaTeX cropped vector <code>.pdf</code>s in under a minute.
</p>

<p>
  <a href="#quick-start">Quick Start</a> &middot;
  <a href="#showcase">Showcase</a> &middot;
  <a href="#architecture">Architecture</a> &middot;
  <a href="#benchmarks">Benchmarks</a> &middot;
  <a href="#surface-profiles">Surface Profiles</a> &middot;
  <a href="#auto-sync--privacy">Auto-Sync</a> &middot;
  <a href="#contributing">Contributing</a>
</p>

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-0969da?style=flat-square" alt="MIT License" /></a>
  <a href="./CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.0.0-2563eb?style=flat-square" alt="Version 1.0.0" /></a>
  <a href="./tests/test_suite.py"><img src="https://img.shields.io/badge/tests-22%2F22%20passing-16a34a?style=flat-square" alt="Tests 22/22 Passing" /></a>
  <img src="https://img.shields.io/badge/Python-%3E%3D3.8%20zero--deps-334155?style=flat-square" alt="Python >=3.8 zero-deps" />
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-334155?style=flat-square" alt="Windows | macOS | Linux" />
  <img src="https://img.shields.io/badge/Agents-Codex%20%C2%B7%20Claude%20Code%20%C2%B7%20Antigravity%20%C2%B7%20Cursor-4f46e5?style=flat-square" alt="Supported Agents" />
</p>

<p><strong>English</strong> | <a href="./README_zh.md">简体中文</a></p>

</div>

---

## Why `drawio-diagram-builder`?

Even 2026 frontier LLMs fail predictably when asked to produce camera-ready NeurIPS, CVPR, ICLR, ICML, OSDI, or RSS figures:

- **Washed-out Tailwind "AI slop"** — generic LLMs default to faint Slate (`#64748B`) strokes, Inter-only text, timid `8px` pastel boxes, white sticker labels clipping arrowheads, icons locked inside white circles, and bloated dashed bottom legends.
- **2D coordinate drift in raw XML** — mental pixel arithmetic produces overlapping nodes, crossing diagonal arrows, and unreadable ant-sized text once shrunk to two-column LaTeX width.
- **Uneditable raster generators** — end-to-end image models look flashy until a single misspelled math subscript or reversed arrow before a deadline forces a full re-roll or Photoshop surgery.
- **Legacy rule-heavy skills trap agents in hour-long loops** — bloated 30k-token prompts and brittle heuristic geometry linters emit hundreds of false positives and burn an hour on a 20-box figure.

`drawio-diagram-builder v1.0` solves all four with a **zero-AI-taste parametric vector engine + 1.3s offline dual-tier renderer + 7-axis pixel Critic & surgical patcher** — written in pure Python 3.8+ standard library, outputting 100% native diagrams.net XML that researchers can drag, refine, and re-export effortlessly.

<div align="center">
  <img src="./assets/showcase/comparison_before_after.png" width="100%" alt="Before vs. After: Raw LLM Tailwind AI Slop vs. drawio-diagram-builder v1.0 vivid_academic" />
  <p><em>Same Multimodal RAG Agent architecture — Raw LLM / Washed-Out Tailwind AI Slop (left) vs. <code>drawio-diagram-builder v1.0</code> in <code>vivid_academic</code> (right, <strong>5.00 / 5.0</strong> Critic PASS: pure <code>#000000</code> strokes, borderless tinted slabs, genuine <code>Times New Roman</code> math, uncircled duotone icons, and 100% transparent offset edge labels).</em></p>
</div>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Zero-AI-Taste Vector Engine (<code>drawio_kit.py</code>)</h3>
      Parametric 8px-grid layout with <code>NodeRef</code> relative anchors, <code>fit_zone</code> auto-packing, and automatic port spreading. Ships <strong>5 Non-AI Surface Profiles</strong> (<code>vivid_academic</code>, <code>classic_serif_sharp</code>, <code>editorial_warm</code>, <code>clean_modern</code>, <code>crisp_systems</code>), <strong>19 Publication Primitives</strong> (<code>backing_slab</code>, <code>hatched_strip</code>, <code>colorbar</code>, <code>mini_histogram</code>, <code>stacked_media</code>, <code>bracket_label</code>, <code>inline_key</code>, <code>trapezoid_codec</code>, etc.), <strong>50 Multi-Tone 24&times;24 Academic SVG Icons</strong> (direct-mounted with zero white-circle cages), genuine <code>Times New Roman</code> HTML <code>math_label()</code>, and 100% transparent offset edge labels.
    </td>
    <td width="50%" valign="top">
      <h3>1.3s Zero-Dep Offline Render + Cropped LaTeX PDF</h3>
      Auto-detects local <code>draw.io</code> Desktop CLI (Windows Registry / macOS / Linux, with safe <code>--libavoid</code> version guard) or falls back seamlessly in <code>1.3s</code> to system headless Chrome/Edge + cached <code>viewer-static.min.js</code>. Exports crisp 2&times; pure-canvas PNGs, <strong>1-page cropped LaTeX vector PDFs</strong>, standalone SVGs, and 15%-overlap zoom tiles (<code>--tiles auto</code>) — <strong>100% offline</strong>.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>7-Axis Pixel Critic &amp; Surgical <code>patch_drawio.py</code></h3>
      Zero heuristic geometry linter false positives and zero fake defect quotas. Audits full PNGs and native-scale zoom tiles across 7 anti-AI-slop CCF-A axes (plus side-by-side <strong>Exact Replica Diff</strong>), then applies byte-faithful ID-targeted XML patches via <code>patch_drawio.py</code> — hard-capped at <strong>&le;2 rounds</strong>.
    </td>
    <td width="50%" valign="top">
      <h3>Human-in-the-Loop Workflow &amp; 0.2ms Fail-Open Sync</h3>
      Designed for real paper authoring across <strong>v1 Draft &rarr; v2 Surgical Patch &rarr; draw.io Desktop Fine-Tune</strong>, with honest routing to Matplotlib/Typst/TikZ when better suited. Stays fresh via a <code>0.2ms</code> warm-cache ETag auto-sync (<code>sync_skill.py</code>) that never blocks or overwrites dirty git repos.
    </td>
  </tr>
</table>

---

## Showcase

All five museum-grade figures below span **5 completely distinct visual styles with zero AI-slop monotony**. Every figure was built end-to-end with `drawio-diagram-builder v1.0`, exported to 2&times; PNG and 1-page cropped LaTeX vector PDF, and independently audited under our 7-Axis Visual Critic (**4.95–5.00 / 5.0 PASS**). Click any `.drawio` source link to open and edit every box, matrix cell, equation, and connector natively in draw.io.

### Part I · 100% Faithful Editable Replicas of Top-Venue Gold Benchmarks

#### Gold #1 · Coarse-Cross-Fine (CCF) Video-Text Adapter — `vivid_academic` · **5.00 / 5.0**
> **244 editable cells** (`3145×2157`) · Bold `Arial` headers + genuine `Times New Roman` math ($\bar{\mathbf{v}}_i^{coar}, \mathscr{L}_{fine}, \mathscr{L}_{coarse}$) · polarized `pill` (`50%`) & `Apple` (`16px`) corners · borderless pale tinted `backing_slab`s · pure `#000000` `1.8px` strokes · cascading `stacked_media` frames · brass `zoom_callout_cone` · symmetric `trapezoid_codec` layers · direct-mounted uncircled duotone ❄️/🔥 badges · minimalist borderless `inline_key`.
> Editable Source: [`examples/gold_1_ccf_adapter.drawio`](./examples/gold_1_ccf_adapter.drawio)

<img src="./assets/showcase/gold_1_ccf_adapter.png" width="100%" alt="Gold #1 CCF-Adapter 100% Editable Native Replica (vivid_academic)" />

#### Gold #2 · Cold-Start SFT & Multi-Objective RL Pipeline — `editorial_warm` · **4.95 / 5.0**
> **117 editable cells** (`3240×1392`) · Warm editorial `Comic Sans MS` narrative voice + `Times New Roman` notation ($\mathrm{RM}\ r_1\dots r_5$) · underlined stage headers (`Stage 1: Cold-start SFT` & `Stage 2: Multi-objective RL`) · crimson `#B5150B` accent titles · authentic Prompt / Instruction / JSON / ranked Title `evidence_card`s · multi-tone `llm-spark`, `doc-search`, and `book-bulb` icons.
> Editable Source: [`examples/gold_2_rl_pipeline.drawio`](./examples/gold_2_rl_pipeline.drawio)

<img src="./assets/showcase/gold_2_rl_pipeline.png" width="100%" alt="Gold #2 Two-Stage SFT and Multi-Objective RL Pipeline Replica (editorial_warm)" />

#### Gold #3 · Reusable Knowledge Mining & Continual Prompt Learning — `classic_serif_sharp` · **5.00 / 5.0**
> **599 editable cells** (`3584×2159`) · Strict `0px sharp` right-angle corners · 100% `Times New Roman` typography throughout (including stacked `\dfrac` fractions & script symbols $\Psi_{\mathcal{M}}, \Psi_{\mathcal{L}}, \mathcal{M}_t$) · 4 grayscale similarity/difference/assignment/memory matrices (`attention_mask_grid`) · black-framed vertical gradient `colorbar` · horizontal `mini_histogram` · pure-polygon 45&deg; `hatched_strip` fused prompts · `bracket_label` domain spans.
> Editable Source: [`examples/gold_3_knowledge_mining.drawio`](./examples/gold_3_knowledge_mining.drawio)

<img src="./assets/showcase/gold_3_knowledge_mining.png" width="100%" alt="Gold #3 Reusable Knowledge Mining 599-Cell Editable Replica (classic_serif_sharp)" />

### Part II · Original Cross-Domain CCF-A Flagships

#### B2 · Dual-Frequency Embodied VLA (Hybrid Vector + Real Robotics Frames) — `clean_modern` · **4.98 / 5.0**
> **167 editable cells** (`3250×1690`) · 2 Hz Autoregressive VLM Planner + 50 Hz DiT Flow-Matching Action Expert · embeds **3 aspect-ratio-locked real robot & 3D point-cloud frames** as self-contained Base64 (`media_frame_slot`) · borderless pastel `backing_slab` washes · genuine `Times New Roman` $\mathscr{L}_{\mathrm{FM}}$ objective · uncircled `rob-*` icons · live Control Telemetry card · clean top-right borderless `inline_key`.
> Editable Source: [`examples/b2_embodied_vla_hybrid.drawio`](./examples/b2_embodied_vla_hybrid.drawio)

<img src="./assets/showcase/b2_embodied_vla_hybrid.png" width="100%" alt="B2 Dual-Frequency Embodied VLA Hybrid Diagram (clean_modern)" />

#### B3 · Disaggregated Prefill-Decode LLM Serving & RDMA KV Fabric — `crisp_systems` · **5.00 / 5.0**
> **137 editable cells** (`3368×1662`) · Crisp white-ground + silver-gray baseline + signature `#C0E7B8` signal-green zero-copy RDMA innovation path · `§3.1–§3.5` section tags & `①–⑤` lifecycle badges · Host-Side PCIe Gen5/CXL Tiered KV Cache `bus_backbone_router` · inline `mini_histogram` & Zero-Copy KV Descriptor card · **100% transparent offset edge labels** (zero white-box occlusion across all 19 connectors).
> Editable Source: [`examples/b3_mlsys_distributed.drawio`](./examples/b3_mlsys_distributed.drawio)

<img src="./assets/showcase/b3_mlsys_distributed.png" width="100%" alt="B3 Disaggregated Prefill-Decode MLSys Serving Architecture (crisp_systems)" />

---

## Architecture

*Dogfooded: generated 100% by `drawio-diagram-builder v1.0` itself (`clean_modern` · **4.95 / 5.0** Critic PASS · 102 editable cells).*
Editable Source: [`examples/skill_architecture.drawio`](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder v1.0 End-to-End System Architecture" />

---

## Benchmarks

### Legacy v0.4 vs. v1.0 Clean-Slate Rebuild

Every figure below is measured directly against the current repository and automated test suite:

| Metric | Legacy v0.4 | `v1.0` Rebuild | Delta |
| :--- | :---: | :---: | :---: |
| `SKILL.md` instruction budget | `~5,908 tok` | **`~1.6k tok`** (`155 lines`) | **-73%** |
| Total Skill Markdown footprint | `~29,232 tok` | **`~7.9k tok`** (`5 files`, `755 lines`, on-demand) | **-73%** |
| Static pre-check false positives | `396 FAIL` | **`0`** (structural XML invariants only) | **-100%** |
| Surface Profiles & Academic Icons | Generic pastels / web icons | **`5` non-AI profiles (+6 aliases) · `50` multi-tone SVGs** | **Zero AI-slop** |
| Render pipeline & latency | `embed.diagrams.net` HTTP 403 / `25s` timeout | **`1.3s–2.3s` 100% offline** (CLI / Chrome + PDF + tiles) | **~12&times; faster** |
| Warm-cache auto-sync overhead | None | **`0.2 ms`** fail-open ETag (`dev-repo` protected) | **Zero-blocking** |
| End-to-end 20-box paper figure | `>60 min` loop *(Issue #2)* | **`<45s`** (&le;2 surgical `patch_drawio.py` rounds) | **>80&times; faster** |
| Automated verification suite | Broken | **`22 / 22 PASS`** (Ubuntu / Windows / macOS CI) | **100% green** |
| Runtime external dependencies | Node / Playwright / cloud iframe | **`0 pip / 0 Node / 0 GPU`** (Python 3.8+ stdlib) | **Zero friction** |

### Ecosystem Comparison

| Solution | Editable Native Vectors | Zero-AI-Taste CCF-A Grammar | 100% Reference Replica | Real-Image Hybrid | Offline 1–2s Critic Loop | 1-Page Cropped LaTeX PDF | Zero Heavy Deps |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`drawio-diagram-builder v1.0`** | **Yes (`.drawio`)** | **Yes (5 Profiles)** | **Yes (Side-by-Side Diff)** | **Yes (Aspect-Locked)** | **Yes (CLI / Chrome)** | **Yes (Vector)** | **Yes (Python stdlib)** |
| Pure Frontier LLM (Raw XML) | Partial (drifts) | No (Tailwind slop) | Low fidelity | Manual | No | No | Yes |
| `next-ai-draw-io` | Yes (Web/Desktop) | Generic | Manual | Manual | Human UI loop | Manual export | No (Next.js/Electron) |
| `jgraph/drawio-mcp` | Yes (`libavoid`/ELK) | Generic | Manual | Manual | No built-in Critic | CLI export | Partial (MCP/Node) |
| `PaperBanana` / Nano Banana | No (raster PNG) | Strong raster | Raster only | Baked raster | Cloud VLM loop | Raster only | Cloud API |
| `AutoFigure-Edit` / `Edit-Banana` | Reconstructed SVG | Strong | Partial | SAM3 cutout | Heavy pipeline | Partial | No (GPU/SAM3/CUDA) |
| Code-Generated PPTX | Weak connectors | Slide-oriented | Low fidelity | Yes | LibreOffice (4–8s) | Font-drift risk | No (LibreOffice/Poppler) |

---

## Surface Profiles

Calibrated from pixel-level quantitative telemetry across **3 gold-standard benchmarks and 10 curated 2025–2026 S-tier CCF-A figures** (see [`ccfa-visual-grammar.md`](./skills/drawio-diagram-builder/references/ccfa-visual-grammar.md)). All five canonical profiles enforce crisp pure-black/deep-ink skeletons (`1.4–1.8px`), bimodal color separation (borderless ultra-pale `backing_slab`s + vivid focal blocks), mandatory `Times New Roman` math (`math_label()`), direct-mounted multi-tone icons, and 100% transparent offset edge labels:

| Canonical Profile | Benchmark DNA | Body / Math Font | Corner Geometry | Ink & Stroke | Backing Slabs & Vivid Focal Palette | Target Disciplines |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`vivid_academic`** | Gold #1 CCF-Adapter, CronusVLA, ReCast | `Arial` (Bold) / `Times New Roman` | `apple` (`16px`) + `pill` (`50%`) | `1.8px` `#000000` | Borderless `#FFEFE9`, `#E6F0FA`, `#E4F1DB` + vivid `#7FBAFF`, `#F29B9E`, `#FFECC1`, `#BCDBA6` | Flagship CV, multimodal overviews, adapters & zoom anatomy |
| **`classic_serif_sharp`** | Gold #3 Knowledge Mining, Metis Fig. 2 | `Times New Roman` / `Times New Roman` | `sharp` (`0px`) | `1.5px` `#000000` | `#F8F8F8`, `#EEF4FB`, `#FDF6EE` + `#BED7EF`, `#FFC025`, `#F87903`, `#65A33F` + 45&deg; hatches | Theory, continual learning, prompt mining, matrix derivations |
| **`editorial_warm`** | Gold #2 Handdrawn RL, VideoSearcher | `Comic Sans MS` / `Times New Roman` | `apple` (`16px`) + `pill` (`50%`) | `1.6px` colored; `#7F7F7F` edges | `#FEFBF6`, `#EBF2FC`, `#EEF7E8` + `#EBF5FE`/`#4C72A0`, `#FBE1D4`/`#C09C89`, `#B5150B` crimson | LLM Agents, RLHF/RLVR pipelines, data synthesis & RAG traces |
| **`clean_modern`** | Z-Image, RayZer, MinerU2.5, EponaX | `Helvetica, Arial` / `Times New Roman` | `apple` (`18px`) + `pill` (`50%`) | `1.4px` `#19212D` | `#F3F7FC`, `#F6FFFB`, `#FAF6FF`, `#FFF7F2` + `#83CAEB`, `#FFD0D7`, `#8ED973`, `#F3B183` | Diffusion, world models, 3D/4D vision, embodied VLA & comparisons |
| **`crisp_systems`** | DeepSeek-V3.2 Fig. 2, OSDI/SOSP MLSys | `Arial, Helvetica` / `Times New Roman` | `sharp` (`4px` chamfer) | `1.6px` `#000000` | 70%+ `#FFFFFF` + `#F1F2F1` + `#CFD2D5` baseline + `#C0E7B8` signal-green innovation & `#2D75B6` control | MLSys serving, KV-cache & sparse kernels, distributed & HW stacks |

> **Backward-Compatible Legacy Aliases (6)**: Existing scripts using v0.x/early names resolve automatically in `drawio_kit.py`:
> `ccf_precision` &rarr; `vivid_academic` &middot; `swiss_math` &rarr; `classic_serif_sharp` &middot; `editorial_pipeline` &rarr; `editorial_warm` &middot; `morandi_contrast` / `embodied_hybrid` &rarr; `clean_modern` &middot; `modern_systems` &rarr; `crisp_systems`.

---

## Quick Start

### 1. Install in One Command

```bash
npx skills add Will-hxw/drawio-diagram-builder
```

Or install manually for your agent platform:

| Agent Platform | Install Path / Method |
| :--- | :--- |
| **OpenAI Codex** | `npx skills add Will-hxw/drawio-diagram-builder` (auto-loads `agents/openai.yaml` + `SKILL.md`) |
| **Claude Code** | Copy `skills/drawio-diagram-builder/` into `~/.claude/skills/drawio-diagram-builder/` |
| **Antigravity** | Copy `skills/drawio-diagram-builder/` into `~/.agents/skills/drawio-diagram-builder/` |
| **Cursor / Custom** | Clone this repo and register `skills/drawio-diagram-builder/SKILL.md` in your workspace skills |

> **Requirements**: Python 3.8+ (zero `pip install` needed). For local offline rendering, having **either** **draw.io Desktop** *or* **Google Chrome / Microsoft Edge / Chromium** installed is sufficient.

### 2. Three Battle-Tested Real-World Prompts

- **Mode 1 · 100% Exact Reference Figure Replica (Side-by-Side Diff)**:
  > *"Faithfully replicate `ref_method.png` as a 100% natively editable `.drawio` figure. Match its exact HEX palette, font family, sharp/pill corners, grayscale matrices, `Times New Roman` equations, and arrow routing — add zero unrequested badges or extra legends — and verify side by side."*
- **Mode 2 · Paper + Real Robotics / 3D Experiment Media (Hybrid Vector + Photos)**:
  > *"Build a 2-column RSS VLA architecture from `method.tex` using `clean_modern`. Embed `./frames/rgb_3p.png`, `./frames/wrist.png`, and `./frames/pcd.png` with locked aspect ratios on the left, add the flow-matching loss in `Times New Roman`, and deliver `.drawio`, 2&times; `.png`, and 1-page cropped `.pdf`."*
- **Mode 3 · Human-in-the-Loop Authoring (v1 Draft &rarr; v2 Surgical Patch &rarr; Desktop Fine-Tune)**:
  > *"Draft a `crisp_systems` OSDI serving architecture for our disaggregated KV fabric (`v1`). After I review the PNG, patch only the RDMA bandwidth label and add a Flash offload branch via `patch_drawio.py` without moving untouched boxes (`v2`), then open it in draw.io Desktop for my final camera-ready tweaks."*

### 3. Hands-On Verification & CLI Toolchain

Clone the repository and verify all 22 zero-dependency checks (profiles, 50 icons, `Times New Roman` math, transparent edges, surgical patching, offline rendering, auto-sync, and all 6 `.drawio` examples):

```bash
git clone https://github.com/Will-hxw/drawio-diagram-builder.git
cd drawio-diagram-builder

# Verify all 22 zero-dependency tests (asserts 22 / 22 PASS, zero side effects)
python -B tests/test_suite.py -v
```

Core CLI commands you or your agent can run directly on any `.drawio` file:

```bash
# Render pure-canvas 2x PNG + auto zoom tiles (>1800px) + 1-page cropped LaTeX vector PDF
python skills/drawio-diagram-builder/scripts/render_drawio.py examples/gold_1_ccf_adapter.drawio --out preview.png --pdf preview.pdf --tiles auto

# Inspect compact cell IDs & apply byte-faithful surgical patches (untouched cells stay byte-identical)
python skills/drawio-diagram-builder/scripts/patch_drawio.py figure.drawio --inspect
python skills/drawio-diagram-builder/scripts/patch_drawio.py figure.drawio --ops patch_ops.json

# Standalone zero-false-positive XML auto-heal & structural invariant check
python skills/drawio-diagram-builder/scripts/sanitize_drawio.py figure.drawio --in-place

# Open interactively in local draw.io Desktop (or local origin-checked browser via --web)
python skills/drawio-diagram-builder/scripts/preview_drawio.py examples/gold_3_knowledge_mining.drawio
```

---

## Auto-Sync & Privacy

- **Zero-Blocking Background Sync (`sync_skill.py`)**: Checks `skill-meta.json` using conditional `ETag` caching (`6h` TTL, `2h` offline backoff). Warm-cache checks finish in **`0.2 ms`**, network/offline errors fail open silently (`exit 0`, empty `stderr`), and updates install atomically via `os.replace()`.
- **Dev-Repo Safety Guard**: Automatically detects git checkouts and skips overwriting whenever the working tree is dirty or not on `main` (`skipped_dev_repo`).
- **Instant Opt-Out**: Set `DRAWIO_SKILL_NO_AUTO_UPDATE=1` (automatically disabled under `CI=true` or `GITHUB_ACTIONS=true`).
- **100% Local Offline Privacy**: All `.drawio` XML generation, sanitization, 2&times; PNG / 1-page vector PDF rendering, and Desktop/web preview run strictly on your local machine — **unpublished manuscripts, equations, and experimental photos are never uploaded to third-party servers**.

---

## Repository Layout

```text
drawio-diagram-builder/
├── .github/workflows/ci.yml                 # Cross-OS CI (Ubuntu / Windows / macOS, Python 3.9 & 3.12)
├── .gitignore                               # Excludes local caches, temp artifacts & private corpora
├── assets/
│   ├── brand/logo.svg                       # Custom geometric vector brand emblem (128x128 viewBox)
│   └── showcase/                            # 7 Critic-audited 2x showcase PNGs
│       ├── comparison_before_after.png      # Raw LLM Tailwind AI slop vs. vivid_academic (5.00/5)
│       ├── gold_1_ccf_adapter.png           # Gold #1 CCF-Adapter replica — vivid_academic (5.00/5)
│       ├── gold_2_rl_pipeline.png           # Gold #2 SFT+RL pipeline replica — editorial_warm (4.95/5)
│       ├── gold_3_knowledge_mining.png      # Gold #3 Knowledge Mining replica — classic_serif_sharp (5.00/5)
│       ├── b2_embodied_vla_hybrid.png       # B2 Embodied VLA hybrid media — clean_modern (4.98/5)
│       ├── b3_mlsys_distributed.png         # B3 Disaggregated MLSys serving — crisp_systems (5.00/5)
│       └── architecture.png                 # Dogfooded Skill v1.0 architecture — clean_modern (4.95/5)
├── examples/                                # 6 natively editable .drawio showcase sources
│   ├── gold_1_ccf_adapter.drawio            # 244 editable mxCells
│   ├── gold_2_rl_pipeline.drawio            # 117 editable mxCells
│   ├── gold_3_knowledge_mining.drawio       # 599 editable mxCells
│   ├── b2_embodied_vla_hybrid.drawio        # 167 editable mxCells (3 Base64 aspect-locked frames)
│   ├── b3_mlsys_distributed.drawio          # 137 editable mxCells (100% transparent offset edges)
│   └── skill_architecture.drawio            # 102 editable mxCells
├── skills/drawio-diagram-builder/
│   ├── SKILL.md                             # 155-line (~1.6k tok) core workflow & progressive routing hub
│   ├── VERSION                              # 1.0.0
│   ├── skill-meta.json                      # Lightweight release manifest for silent auto-sync
│   ├── agents/openai.yaml                   # OpenAI Codex skill metadata
│   ├── assets/icons/                        # 50 duotone 24x24 academic SVG icons (28.5 KB) + manifest.json
│   ├── references/
│   │   ├── ccfa-visual-grammar.md           # 7 Zero-AI-Taste laws + 5 canonical Surface Profiles
│   │   ├── drawio-kit-api.md                # Exact Python/CLI API (19 primitives, TNR math) + raw XML
│   │   ├── intake-and-assets.md             # v1->v2->Desktop workflow + 50 icon IDs + 3-tier media spec
│   │   └── visual-critic-harness.md         # 7-axis anti-AI-slop Critic + Exact Replica Side-by-Side Diff
│   └── scripts/
│       ├── drawio_kit.py                    # Parametric vector builder (5 profiles + 6 aliases, 19 primitives)
│       ├── render_drawio.py                 # Dual-tier offline renderer (CLI / 1.3s Chrome + PDF + tiles)
│       ├── patch_drawio.py                  # Byte-faithful ID-targeted XML surgical patcher (6 ops)
│       ├── sanitize_drawio.py               # Zero-false-positive XML auto-healer & structural validator
│       ├── sync_skill.py                    # Fail-open 0.2ms warm-cache ETag background auto-sync
│       └── preview_drawio.py                # Local Desktop / origin-checked web preview helper
├── tests/test_suite.py                      # 22-test zero-dependency stdlib unittest suite
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── README_zh.md
```

---

## Contributing

Contributions — new duotone `24×24` academic SVG icons, domain Surface Profiles, editable top-venue `.drawio` examples, and rendering improvements — are warmly welcome! Please read [CONTRIBUTING.md](./CONTRIBUTING.md) and confirm all 22 zero-dependency tests pass before opening a pull request:

```bash
python -B tests/test_suite.py -v
```

See [CHANGELOG.md](./CHANGELOG.md) for the complete `v1.0.0` release notes.

---

## License

Released under the [MIT License](./LICENSE). Copyright &copy; 2026 HuaXW.
