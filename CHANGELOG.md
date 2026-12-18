# Changelog

All notable changes to `drawio-diagram-builder` are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-18

### Summary — Zero-AI-Taste Clean-Slate Rebuild for 2026 Frontier Agents

`v1.0.0` is a ground-up architectural rebuild calibrated from pixel-level
quantitative telemetry across **3 top-venue gold benchmarks** (`Gold #1`
CCF-Adapter, `Gold #2` Handdrawn RL, `Gold #3` Knowledge Mining) and **10
curated 2025–2026 S-tier CCF-A figures** — directly eliminating washed-out
Tailwind "AI slop" and resolving the root causes reported in **Issue #2**
(`>60 min` refinement loops on 20-box diagrams, `396` heuristic geometry linter
false positives, and brittle `embed.diagrams.net` iframe rendering).

### Added

- **Lean Progressive-Disclosure Instruction System (`skills/drawio-diagram-builder/`)**:
  - `SKILL.md` (`155` lines, `~1.6k` tokens, `-73%` vs. legacy v0.4) with a clean
    6-step pipeline (`Step 0–5`), **Exact Replica Mode** (100% reference
    fidelity), **Human-in-the-Loop Academic Workflow** (`v1` Draft &rarr; `v2`
    Surgical Patch &rarr; `draw.io Desktop` Final Touch-Up), honest routing to
    Matplotlib/Typst/TikZ, and a 4-card progressive reference map (`755` lines,
    `~7.9k` tokens total, `-73%` vs. legacy v0.4).
  - Four single-responsibility reference cards in `references/`:
    `ccfa-visual-grammar.md`, `drawio-kit-api.md`,
    `visual-critic-harness.md`, and `intake-and-assets.md`.
- **Zero-AI-Taste Parametric Vector Engine (`scripts/drawio_kit.py`)**:
  - Pure Python 3.8+ standard library (zero pip dependencies) compiling to
    100% native diagrams.net `.drawio` XML.
  - **5 Canonical Zero-AI-Taste Surface Profiles** (`vivid_academic`,
    `classic_serif_sharp`, `editorial_warm`, `clean_modern`, `crisp_systems`)
    with crisp pure-black/deep-ink skeletons (`1.4–1.8px`), bimodal color
    separation (borderless ultra-pale `backing_slab`s + vivid focal blocks),
    polarized `sharp` (`0px`/`4px`) / `apple` (`16–18px`) / `pill` (`50%`)
    corners, and distinct genre-authentic typography — plus **6 backward-compatible
    legacy aliases** (`ccf_precision`, `swiss_math`, `editorial_pipeline`,
    `morandi_contrast`, `embodied_hybrid`, `modern_systems`).
  - **19 Publication Composite Primitives** (18 zero-AI-taste primary
    primitives: `backing_slab`, `zone_panel`, `box`, `token_strip`,
    `trapezoid_codec`, `zoom_callout_cone`, `stacked_layers`,
    `attention_mask_grid`, `hatched_strip`, `colorbar`, `mini_histogram`,
    `stacked_media`, `bracket_label`, `inline_key`, `evidence_card`,
    `swimlane_band`, `media_frame_slot`, `bus_backbone_router`, plus
    backward-compatible `legend_bar`).
  - Genuine `Times New Roman` HTML `math_label()` (`\mathbf`, `\boldsymbol`,
    `\mathscr`/`\mathcal`, `\mathbb`, `\dfrac` stacked fractions, overlines,
    and accents), **100% transparent offset edge labels**
    (`labelBackgroundColor=none` with automatic perpendicular offsets),
    **direct-mounted uncircled icon badges**, and spatial helpers (`NodeRef`,
    `fit_zone`, `align_row`, `align_col`, `auto_spread_ports`).
- **50 Multi-Tone Academic SVG Icons & Brand Identity**:
  - Handcrafted **50-icon** `24x24` duotone academic flat SVG library
    (`manifest.json` `v2.0.0`, `28.5 KB` total, `< 1.5 KB` each / max `1,135 B`,
    `stroke-width="1.75"`, native multi-tone default + selective
    `data-tint="fill"|"stroke"|"both"` recoloring, zero white-circle cages) in
    `skills/drawio-diagram-builder/assets/icons/`.
  - Custom geometric vector brand emblem in `assets/brand/logo.svg`.
- **1.3s Zero-Dep Dual-Tier Offline Renderer (`scripts/render_drawio.py`)**:
  - Tier 1: Auto-discovers local `draw.io` Desktop CLI (Windows Registry,
    macOS, Linux) with safe `--libavoid` version guard (`>= 31.6`).
  - Tier 2: Zero-dependency headless Chrome/Edge + cached
    `viewer-static.min.js` exporting 2x pure-canvas PNGs, 1-page cropped
    LaTeX vector PDFs, standalone SVGs, and 15%-overlapping `--tiles auto`
    zoom crops for wide figures (`>1800px`).
- **Zero-False-Positive Sanitizer & Byte-Faithful Patcher**:
  - `scripts/sanitize_drawio.py`: auto-heals markdown fences, bare `<`/orphan
    `&` inside XML attributes, and self-referential `id="1" parent="1"` cells;
    checks strict structural invariants only (`0` false positives).
  - `scripts/patch_drawio.py`: compact `--inspect` cell manifest plus 6
    ID-targeted JSON patch operations preserving all untouched XML cells
    byte-for-byte.
- **Zero-Blocking Fail-Open Sync & Local Preview**:
  - `scripts/sync_skill.py`: `0.2 ms` warm-cache ETag update checker (`6h` TTL,
    `2h` offline backoff), automatic dirty-git dev-repo guard, atomic
    `os.replace()` installation, and `DRAWIO_SKILL_NO_AUTO_UPDATE=1` opt-out.
  - `scripts/preview_drawio.py`: opens `.drawio` natively in Desktop or via a
    local origin-checked browser preview (`--web`).
- **Museum-Grade Showcase, Editable Examples & 22-Test Cross-OS CI**:
  - 3 **100% Faithful Editable Gold Benchmark Replicas**
    (`examples/gold_1_ccf_adapter.drawio`, `examples/gold_2_rl_pipeline.drawio`,
    `examples/gold_3_knowledge_mining.drawio` with 599 editable cells), 2
    **Original Cross-Domain CCF-A Flagships**
    (`examples/b2_embodied_vla_hybrid.drawio`,
    `examples/b3_mlsys_distributed.drawio`), dogfooded
    `examples/skill_architecture.drawio`, and 7 Critic-audited 2x showcase PNGs
    including `assets/showcase/comparison_before_after.png` (`4.95–5.00 / 5.0`).
  - **22-test** zero-dependency stdlib `unittest` suite (`tests/test_suite.py`)
    and cross-OS GitHub Actions workflow (`.github/workflows/ci.yml`).

### Removed / Fixed (Resolving Issue #2 & Eliminating AI Slop)

- **Eliminated Tailwind "AI slop" defaults**: replaced washed-out Slate strokes,
  Inter-only text, timid `6–10px` pastel boxes, opaque `#FFFFFF` edge-label
  cutouts (`KV Gen` clipping failure), white-circle icon cages, and bloated
  dashed bottom legends with the 7 Zero-AI-Taste visual iron laws.
- **Removed brittle heuristic geometry linters** that produced `396` false
  positives on valid multi-panel diagrams and trapped agents in hour-long
  fix-rewrite loops.
- **Removed mandatory multi-round defect quotas** (replaced by a fresh-eyes
  7-axis Visual Critic + Side-by-Side Exact Replica Diff with zero defect
  quotas, surgical ID patching, and a hard `<= 2` round cap).
- **Removed `embed.diagrams.net` cloud iframe screenshot dependency** (prone
  to HTTP 403 and 25s timeouts), replacing it with 100% local offline
  rendering.
- **Removed legacy duplicate directories and obsolete AI-slop examples**,
  cutting total skill markdown footprint by `-73%` (`~29.2k` &rarr; `~7.9k`
  tokens across 5 progressive-disclosure files).
