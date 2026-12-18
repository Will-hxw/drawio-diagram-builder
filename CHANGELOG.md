# Changelog

All notable changes to `drawio-diagram-builder` are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0]

### Summary — Clean-Slate CCF-A Scientific Diagramming Rebuild

`1.0.0` is a ground-up architectural rebuild calibrated from pixel-level
analysis of flagship CCF-A paper figures across CVPR, ICCV, NeurIPS, ICML,
ICLR, AAAI, EMNLP, OSDI/SOSP, and RSS — replacing generic template styling and
resolving the root causes reported in **Issue #2** (`>60 min` refinement loops
on 20-box diagrams, heuristic geometry linter false positives, and brittle
cloud iframe rendering).

### Added

- **Lean Progressive-Disclosure Instruction System (`skills/drawio-diagram-builder/`)**:
  - Concise `SKILL.md` with a clean 6-step pipeline (`Step 0–5`), mandatory
    **Built-In Visual Exemplar Calibration** (`skills/drawio-diagram-builder/assets/exemplars/`),
    **Exact Replica Mode** (100% reference fidelity), **Human-in-the-Loop
    Academic Workflow** (Initial Draft &rarr; Collaborative Refinement &rarr;
    `draw.io Desktop` Final Touch-Up), honest routing to Matplotlib/Typst/TikZ,
    and four single-responsibility reference cards in `references/`:
    `ccfa-visual-grammar.md`, `drawio-kit-api.md`,
    `visual-critic-harness.md`, and `intake-and-assets.md`.
- **Built-In Visual Exemplar Library (`skills/drawio-diagram-builder/assets/exemplars/`)**:
  - Compact high-resolution CCF-A visual exemplars and English `manifest.json`
    so agents always calibrate tight box-to-text proportions, color vibrancy,
    crisp strokes, and balanced layout density against real pixels even when no
    user reference figure is provided.
- **Zero-AI-Taste Parametric Vector Engine (`scripts/drawio_kit.py`)**:
  - Pure Python 3.8+ standard library (zero pip dependencies) compiling to
    100% native diagrams.net `.drawio` XML.
  - **5 Canonical Surface Profiles** (`vivid_academic`, `classic_serif_sharp`,
    `editorial_warm`, `clean_modern`, `crisp_systems`) with crisp dark
    skeletons (`1.4–1.8px`), bimodal color separation (borderless ultra-pale
    `backing_slab`s + vivid focal blocks), polarized `sharp` / `apple` / `pill`
    corners, and genre-authentic typography — plus **6 backward-compatible
    legacy aliases** (`ccf_precision`, `swiss_math`, `editorial_pipeline`,
    `morandi_contrast`, `embodied_hybrid`, `modern_systems`).
  - **19 Publication Composite Primitives** (`backing_slab`, `zone_panel`,
    `box`, `token_strip`, `trapezoid_codec`, `zoom_callout_cone`,
    `stacked_layers`, `attention_mask_grid`, `hatched_strip`, `colorbar`,
    `mini_histogram`, `stacked_media`, `bracket_label`, `inline_key`,
    `evidence_card`, `swimlane_band`, `media_frame_slot`,
    `bus_backbone_router`, plus backward-compatible `legend_bar`).
  - Genuine `Times New Roman` HTML `math_label()`, **100% transparent offset
    edge labels** (`labelBackgroundColor=none` with automatic perpendicular
    offsets), **direct-mounted uncircled icon badges**, and spatial helpers
    (`NodeRef`, `fit_zone`, `align_row`, `align_col`, `auto_spread_ports`).
- **Eight Visual Iron Laws & Upgraded Visual Critic**:
  - Enforces the **Tight Box-to-Text Ratio Law** (`65–85%` width, `55–75%`
    height; zero oversized empty boxes or dead white holes) and **Zero
    Arrow-Over-Text & Mandatory Arrowhead-Direction Audit** across all
    connectors.
- **50 Multi-Tone Academic SVG Icons & Brand Identity**:
  - Handcrafted **50-icon** `24x24` duotone academic flat SVG library
    (`manifest.json`, `< 1.5 KB` each, `stroke-width="1.75"`, native multi-tone
    default + selective `data-tint="fill"|"stroke"|"both"` recoloring, zero
    white-circle cages) in `skills/drawio-diagram-builder/assets/icons/`.
  - Custom geometric vector brand emblem in `assets/brand/logo.svg`.
- **Zero-Dep Dual-Tier Offline Renderer (`scripts/render_drawio.py`)**:
  - Tier 1: Auto-discovers local `draw.io` Desktop CLI (Windows Registry,
    macOS, Linux) with safe `--libavoid` version guard (`>= 31.6`).
  - Tier 2: Zero-dependency headless Chrome/Edge + cached
    `viewer-static.min.js` exporting pure-canvas PNGs, 1-page cropped LaTeX
    vector PDFs, standalone SVGs, and 15%-overlapping `--tiles auto` zoom crops
    for wide figures (`>1800px`).
- **Zero-False-Positive Sanitizer & Byte-Faithful Patcher**:
  - `scripts/sanitize_drawio.py`: auto-heals markdown fences, bare `<`/orphan
    `&` inside XML attributes, and self-referential `id="1" parent="1"` cells;
    checks strict structural invariants only (`0` false positives).
  - `scripts/patch_drawio.py`: compact `--inspect` cell manifest plus 6
    ID-targeted JSON patch operations preserving all untouched XML cells
    byte-for-byte.
- **Zero-Blocking Fail-Open Sync & Local Preview**:
  - `scripts/sync_skill.py`: warm-cache ETag update checker (`6h` TTL, `2h`
    offline backoff), automatic dirty-git dev-repo guard, atomic `os.replace()`
    installation, and `DRAWIO_SKILL_NO_AUTO_UPDATE=1` opt-out.
  - `scripts/preview_drawio.py`: opens `.drawio` natively in Desktop or via a
    local origin-checked browser preview (`--web`).
- **Cross-Domain Editable Showcase & Cross-OS CI**:
  - Six natively editable `.drawio` showcase sources (`examples/ccf_adapter_architecture.drawio`,
    `examples/rl_training_pipeline.drawio`,
    `examples/knowledge_mining_mechanism.drawio`,
    `examples/b2_embodied_vla_hybrid.drawio`,
    `examples/b3_mlsys_distributed.drawio`, and
    `examples/skill_architecture.drawio`) paired with high-resolution preview
    PNGs in `assets/showcase/`, including `assets/showcase/comparison_before_after.png`.
  - Comprehensive zero-dependency stdlib `unittest` suite (`tests/test_suite.py`)
    and cross-OS GitHub Actions workflow (`.github/workflows/ci.yml`).

### Removed / Fixed (Resolving Issue #2 & Eliminating Generic AI Templates)

- **Eliminated washed-out template defaults**: replaced faint Slate strokes,
  Inter-only text, timid `6–10px` pastel boxes, oversized empty frames, opaque
  `#FFFFFF` edge-label cutouts, white-circle icon cages, and bloated dashed
  bottom legends with the Eight Visual Iron Laws.
- **Removed brittle heuristic geometry linters** that produced hundreds of
  false positives on valid multi-panel diagrams and trapped agents in hour-long
  fix-rewrite loops.
- **Removed mandatory multi-round defect quotas** (replaced by a fresh-eyes
  7-axis Visual Critic + Side-by-Side Exact Replica Diff with zero defect
  quotas, surgical ID patching, and a hard `<= 2` round cap).
- **Removed `embed.diagrams.net` cloud iframe screenshot dependency** (prone
  to HTTP 403 and timeouts), replacing it with 100% local offline rendering.
- **Removed legacy duplicate directories and obsolete examples**, keeping the
  progressive-disclosure skill instructions lean and fast to load.
