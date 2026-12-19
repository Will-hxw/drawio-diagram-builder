# Changelog

All notable changes to `drawio-diagram-builder` are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0]

### Summary — Composable Publication-Grade Scientific Diagramming Architecture

`1.0.0` delivers a ground-up scientific diagramming system calibrated against
top-venue CCF-A and flagship journal figures across CVPR, ICCV, NeurIPS, ICML,
ICLR, AAAI, ACL/EMNLP, OSDI/SOSP, and RSS — pairing **open composable visual
design axes** with **100% native editable `.drawio` XML** and resolving the root
causes reported in **Issue #2** (`>60 min` refinement loops on multi-module
diagrams, heuristic geometry linter false positives, and brittle cloud iframe
rendering).

### Added

- **Lean Progressive-Disclosure Instruction System (`skills/drawio-diagram-builder/`)**:
  - Concise pure-English `SKILL.md` (`<= 165` lines) featuring **Interactive
    Visual Director Consultation** (aligning on topology, palette, typography,
    geometry, framing, and component visual encodings with clickable local and
    remote visual inspiration anchors), Direct Execution fast lane, faithful
    reference adaptation and reproduction, Human-in-the-Loop roundtrip editing in
    `draw.io Desktop` / VS Code, honest routing to Matplotlib/Typst/TikZ for
    pure data charts, and four focused reference cards in `references/`:
    `ccfa-visual-grammar.md`, `drawio-kit-api.md`,
    `visual-critic-harness.md`, and `intake-and-assets.md`.
- **Open Built-In Visual Exemplar Library & Contact Sheet (`skills/drawio-diagram-builder/assets/exemplars/`)**:
  - **8 contrasting high-resolution visual exemplars** (`vivid_multipanel.png`,
    `editorial_pipeline.png`, `serif_matrix_mechanism.png`,
    `scholarly_serif_glic.png`, `continual_bowtie_iga.png`,
    `sparse_kernel_single_accent.png`, `hardware_block_cxl_pim.png`,
    `data_engine_radial_hatch.png`) spanning both full-width framework overviews
    and compact focused component, kernel, and hardware figures, paired with a
    **`2x4` Visual Inspiration Contact Sheet** (`inspiration_sheet.png`) and
    pure-English `manifest.json` (`version: 2.2.0`), framed strictly as open
    composable starting points rather than fixed presets.
- **Composable Parametric Vector Engine (`scripts/drawio_kit.py`)**:
  - Pure Python 3.8+ standard library (zero pip dependencies) compiling to
    100% native diagrams.net `.drawio` XML.
  - **Open Composable Design Axes** via non-mutating `theme_overrides`, **8
    starter seeds** (`vivid_academic`, `classic_serif_sharp`, `editorial_warm`,
    `clean_modern`, `crisp_systems`, `scholarly_minimalist`,
    `isometric_morandi`, `editorial_narrative`), color-blind-safe
    `OKABE_ITO_PALETTE`, and **6 backward-compatible legacy aliases**
    (`ccf_precision`, `editorial_pipeline`, `swiss_math`, `morandi_contrast`,
    `embodied_hybrid`, `modern_systems`).
  - **28 Publication Vector Primitives** covering structural framing,
    typography, matrices, scientific micro-plots, 3D geometry, and media:
    `backing_slab`, `zone_panel`, `box`, `token_strip`, `trapezoid_codec`,
    `zoom_callout_cone`, `stacked_layers`, `attention_mask_grid`,
    `hatched_strip`, `colorbar`, `mini_histogram`, `stacked_media`,
    `bracket_label`, `inline_key`, `evidence_card`, `swimlane_band`,
    `media_frame_slot`, `bus_backbone_router`, `legend_bar`, plus **9 new
    scientific primitives**: `divider_line`, `tensor_cuboid`, `bowtie_adapter`,
    `chevron_step`, `node_chain`, `mini_sparkplot`, `residual_skip`,
    `block_arrow`, and `curly_brace`.
  - Surface extensions including vertical fade gradients (`gradient_color`),
    subtle card elevation (`soft_shadow`), editorial left accent bars
    (`left_bar_color`), ghosted states (`ghost`, `ghost_indices`), hatched
    token indices (`hatched_indices`), and `pill_banner` / `left_bar` zone
    headers.
  - Genuine `Times New Roman` HTML `math_label()`, 100% transparent offset
    edge labels (`labelBackgroundColor=none`), direct-mounted uncircled icon
    badges, and spatial layout helpers (`NodeRef`, `fit_zone`, `align_row`,
    `align_col`, `auto_spread_ports`).
- **80 Borderless Pure-Color & Pure-Ink Academic SVG Micro-Icons & Brand Identity**:
  - Handcrafted **80-icon** (`version: 2.1.0`) `24x24` academic SVG library
    across six categories (`status`, `math`, `modality`, `agent`, `hardware`,
    `robotics`) in `skills/drawio-diagram-builder/assets/icons/`
    (`manifest.json`, `< 1.5 KB` each) — pairing **borderless pure-color
    flat/multi-tone silhouettes** for pictorial icons (zero dark cartoon
    sticker outlines) with **crisp pure-ink `#000000` line-art** strictly for
    mathematical and circuit operators, selective
    `data-tint="fill"|"stroke"|"both"` recoloring, zero `<text>`, and zero
    white-circle cages.
  - Custom geometric vector brand emblem in `assets/brand/logo.svg`.
- **Zero-Dep Dual-Tier Offline Renderer (`scripts/render_drawio.py`)**:
  - Tier 1: Auto-discovers local `draw.io` Desktop CLI (Windows Registry,
    macOS, Linux) with safe `--libavoid` version guard (`>= 31.6`).
  - Tier 2: Zero-dependency headless Chrome/Edge + cached
    `viewer-static.min.js` exporting pure-canvas PNGs, 1-page cropped LaTeX
    vector PDFs, standalone SVGs, and 15%-overlapping `--tiles auto` zoom crops
    for wide figures (`>1800px`).
- **Zero-False-Positive Sanitizer, Byte-Faithful Patcher & Local Preview**:
  - `scripts/sanitize_drawio.py`: auto-heals markdown fences, bare `<`/orphan
    `&` inside XML attributes, and self-referential `id="1" parent="1"` cells;
    checks deterministic structural invariants only (`0` false positives).
  - `scripts/patch_drawio.py`: compact `--inspect` cell manifest plus 6
    ID-targeted JSON patch operations preserving untouched XML cells
    byte-for-byte with atomic rollback on error.
  - `scripts/sync_skill.py` & `scripts/preview_drawio.py`: warm-cache ETag
    update checker (`6h` TTL, `2h` offline backoff, dirty-git dev-repo guard,
    `DRAWIO_SKILL_NO_AUTO_UPDATE=1` opt-out) and native Desktop / origin-checked
    browser preview.
- **9 Canonical Editable Examples, 10 Showcase Assets & Actions v7 Cross-OS CI**:
  - **9 canonical editable `.drawio` files** in `examples/` (`8` showcase
    research figures plus `skill_architecture.drawio`):
    `ccf_adapter_architecture.drawio`, `rl_training_pipeline.drawio`,
    `knowledge_mining_mechanism.drawio`, `glic_graph_transformer.drawio`,
    `continual_grounding_iga.drawio`, `sparse_attention_kernel.drawio`,
    `cxl_pim_hardware_arch.drawio`, `mineru_data_engine.drawio`, and
    `skill_architecture.drawio`.
  - **10 showcase PNGs** in `assets/showcase/` covering all eight contrasting
    research figures (spanning both full-width frameworks and compact focused
    component, kernel, and hardware architectures), the end-to-end
    `architecture.png` workflow diagram, and `comparison_before_after.png`.
  - Zero-dependency stdlib `unittest` suite (`tests/test_suite.py`) and
    cross-OS GitHub Actions workflow (`.github/workflows/ci.yml`) running
    `actions/checkout@v7` and `actions/setup-python@v7` on `ubuntu-latest` and
    `windows-latest` across Python `3.10` and `3.12`.

### Removed / Fixed (Resolving Issue #2 & Eliminating Rigid AI Templates)

- **Eliminated rigid AI template defaults**: replaced monotonous washed-out
  boxes, forced heavy dark borders, opaque white edge-label cutouts,
  white-circle icon cages, and bloated arrow legends with open composable
  visual design axes and universal publication readability invariants.
- **Removed brittle heuristic geometry linters** that produced false positives
  on valid multi-panel diagrams and trapped agents in prolonged rewrite loops.
- **Removed mandatory multi-round defect quotas** in favor of a fresh-eyes,
  de-dogmatized Visual Critic with ID-targeted surgical patching and a strict
  `<= 2` autonomous revision round cap.
- **Removed `embed.diagrams.net` cloud iframe screenshot dependency** (prone
  to HTTP 403 and timeouts), replacing it with 100% local offline rendering.
- **Removed obsolete showcase clones and duplicate asset trees**, keeping the
  repository lean, cohesive, and fast to install.
