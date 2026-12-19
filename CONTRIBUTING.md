# Contributing to `drawio-diagram-builder`

Thank you for your interest in improving `drawio-diagram-builder`! We welcome
contributions of borderless pure-color and pure-ink academic micro-icons,
composable visual primitives, original editable cross-domain `.drawio` examples,
rendering fixes, and documentation refinements.

---

## 1. Development Environment & Running Tests

All runtime scripts and tests rely strictly on the **Python 3.8+ standard
library** with **zero third-party pip packages**.

```bash
git clone https://github.com/Will-hxw/drawio-diagram-builder.git
cd drawio-diagram-builder

# Run the full zero-dependency verification suite
python -B tests/test_suite.py -v
```

> Note: `sync_skill.py` automatically detects git checkouts and skips
> auto-updating whenever your working tree is dirty or not on `main`.
> You can also set `DRAWIO_SKILL_NO_AUTO_UPDATE=1` during development.

---

## 2. Core Engineering Invariants

Please preserve these repository invariants in every pull request (verified
automatically by `tests/test_suite.py` and `.github/workflows/ci.yml` on
`ubuntu-latest` and `windows-latest` across Python `3.10` and `3.12` using
`actions/checkout@v7` and `actions/setup-python@v7`):

1. **Zero External Dependencies**: Files under
   `skills/drawio-diagram-builder/scripts/` and `tests/` must import Python
   standard library modules only (optional `PIL` fallback is allowed only where
   graceful degradation is preserved).
2. **100% English Skill Core (`CJK = 0`)**:
   `skills/drawio-diagram-builder/SKILL.md`, all `references/*.md`,
   `scripts/*.py` comments/docstrings,
   `skills/drawio-diagram-builder/assets/icons/manifest.json`,
   `skills/drawio-diagram-builder/assets/exemplars/manifest.json`,
   `skills/drawio-diagram-builder/skill-meta.json`, and
   `skills/drawio-diagram-builder/agents/openai.yaml` must remain pure English.
   Bilingual user documentation belongs in root `README.md` / `README_zh.md`.
3. **Lean Progressive-Disclosure Budget**: Keep `SKILL.md` concise (`<= 165`
   lines and `<= 10,500` characters; hard CI ceiling `170` lines / `11,000`
   characters). Place detailed visual grammars, API references, and asset
   catalogs in `references/`.
4. **Compact Visual Exemplar Vault**: All **27 built-in zero-blemish,
   ultra-high-density visual exemplars** (`01_multipanel_vivid_adapter.jpg`
   through `27_gpu_tensor_memory_hierarchy.jpg`) and all **4 visual contact
   sheets** (`inspiration_sheet.png`, `sheet_1_architectures_pipelines.png`,
   `sheet_2_mechanisms_math_circuits.png`, `sheet_3_systems_3d_embodied.png`)
   registered in `skills/drawio-diagram-builder/assets/exemplars/manifest.json`
   must exist on disk, match the exact directory listing, and remain compact
   (crisp JPEGs on pure `#FFFFFF` grounds; contact-sheet PNGs `< 650 KB` each;
   total `assets/exemplars/` footprint `< 7.5 MB`).
5. **Zero False-Positive Structural Checks**: `sanitize_drawio.py` validates
   deterministic XML/ID/reference invariants only — never add heuristic
   geometry, overlap, or aesthetic rules to static validators.
6. **Four-Way Version Parity**: Whenever releasing a new version, update
   `skills/drawio-diagram-builder/VERSION`,
   `skills/drawio-diagram-builder/skill-meta.json`,
   `skills/drawio-diagram-builder/SKILL.md` frontmatter `metadata.version`, and
   `skills/drawio-diagram-builder/assets/exemplars/manifest.json` `version`
   together.
7. **Clean Repository Hygiene**: Never commit legacy duplicate asset trees,
   obsolete showcase clones, temporary PNG tiles (`*_tile*.png`),
   `__pycache__/`, or local working corpora (`_research_corpus/`).

---

## 3. Adding a Borderless Pure-Color or Pure-Ink Academic Micro-Icon (100-Icon Spec)

All **100** built-in icons (`version: "2.3.0"`) across **7 categories**
(`status`, `math`, `modality`, `agent`, `hardware`, `robotics`, and `brands`)
in `skills/drawio-diagram-builder/assets/icons/<id>.svg` follow our unified
**borderless pure-color pictorial + pure-ink operator + official brand mark**
specification (`manifest.json`):

```xml
<!-- Pictorial icon: borderless pure-color multi-tone silhouette (no dark outline) -->
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none">
  <!-- Keep all geometry inside [2..22] for a 2px safety margin -->
  <rect x="4" y="4" width="16" height="16" rx="3" fill="#93C5FD"/>
  <rect x="7" y="7" width="10" height="10" rx="2" fill="#2563EB" data-tint="fill"/>
  <path d="M9.5 12h5M12 9.5v5" stroke="#FFFFFF" stroke-width="1.75"
        stroke-linecap="round"/>
</svg>
```

- **Strict CI Constraints**:
  - Exact `viewBox="0 0 24 24"` with a `2px` safe margin (`[2..22]`).
  - Use **borderless pure-color flat/multi-tone silhouettes** for pictorial icons
    (`status`, `modality`, `agent`, `hardware`, `robotics` — zero dark cartoon
    sticker outlines), reserve **crisp pure-ink `#000000` line-art** strictly
    for mathematical and circuit operators (`op-*`, `pos-sinusoid`,
    `bowtie-adapter`, `switch-gate`, `hierarchy-tree`), and source `brands`
    entries (`brand-qwen`, `brand-deepseek`, `brand-claude`, `brand-openai`,
    `brand-gemini`, `brand-pytorch`, `brand-hf`) strictly from authentic
    official geometry.
  - Include at least one semantic `data-tint="fill"|"stroke"|"both"` attribute
    for selective recoloring via `d.icon(..., color="#RRGGBB")`.
  - File size `< 1.5 KB` (`1,536 B` hard CI cap; prefer `< 1.2 KB`), zero
    `<text>` elements, zero embedded raster `<image>`, zero external `http(s)://`
    URLs, and designed for **direct corner mounting without white-circle cages**.
- **Registry Parity**: Register every new icon in
  `skills/drawio-diagram-builder/assets/icons/manifest.json` (updating `count`
  and category metadata) and list its exact `` `id` `` in
  `skills/drawio-diagram-builder/references/intake-and-assets.md`.

---

## 4. Extending Composable Design Axes & Starter Seeds

`drawio-diagram-builder` treats publication aesthetics as **open composable
design axes** rather than a closed list of fixed presets. In
`skills/drawio-diagram-builder/scripts/drawio_kit.py`, our **8 starter seeds**
(`vivid_academic`, `classic_serif_sharp`, `editorial_warm`, `clean_modern`,
`crisp_systems`, `scholarly_minimalist`, `isometric_morandi`,
`editorial_narrative`), non-mutating `theme_overrides`, and color-blind-safe
`OKABE_ITO_PALETTE` allow agents and researchers to combine visual choices
freely per manuscript.

When contributing a starter seed, visual primitive, or axis option:

1. **Preserve Composable Non-Mutation**: Any `theme_overrides` or seed helper
   must deep-copy defaults so one diagram configuration never mutates shared
   module state.
2. **Respect Fill-the-Box Legibility & Border Discipline**: Scale labels and
   hero equations cleanly to fill their boxes (`~75–82%` height/width with snug
   margins), support deliberate contrast across canvas breathing space and
   color temperature, and enforce crisp structural borders (`#000000` or deep
   navy `#172B51`) or borderless flat/pale slabs (**never** light-pastel-fill +
   darker-colored-border AI boxes), natural regular-vs-bold typography, genuine
   `Times New Roman` math rendering, and transparent offset edge labels
   (`edge_label_bg: "none"`).
3. **Commit to Coherent Geometry & Original Topology Synthesis**: Reserve
   Swiss-sharp `0px` right angles for hardware, matrices, tables, memory pools,
   and systems (avoiding excess AI roundness across every container), support
   clean uniform rounding (`6–10px`) where appropriate, and compose original
   manuscript-specific topologies rather than cloning reference skeletons.
4. **Backward Compatibility & Documentation**: Preserve all **6 legacy profile
   aliases** in `LEGACY_PROFILE_ALIASES` (`ccf_precision`, `editorial_pipeline`,
   `swiss_math`, `morandi_contrast`, `embodied_hybrid`, `modern_systems`) and
   document exact API signatures and usage guidance in
   `skills/drawio-diagram-builder/references/drawio-kit-api.md` and
   `skills/drawio-diagram-builder/references/ccfa-visual-grammar.md`.

---

## 5. Submitting a Pull Request

Before opening a pull request, verify:

- [ ] `python -B tests/test_suite.py -v` passes all automated tests with zero
      errors or leftover temporary files.
- [ ] Any new or modified `.drawio` files among our **23 canonical editable
      examples** in `examples/` (`prism_multimodal_router.drawio`,
      `verifiable_code_rl_pipeline.drawio`, `knowledge_mining_mechanism.drawio`,
      `agentic_selective_distillation.drawio`,
      `continual_embodied_policy.drawio`, `omnidoc_curation_engine.drawio`,
      `video_condensation_fusion.drawio`, `sim2real_humanoid_motion_rl.drawio`,
      `continual_drift_calibration.drawio`, `hybrid_state_transformer.drawio`,
      `invariant_graph_nas_framework.drawio`,
      `dynamic_kv_indexer_kernel.drawio`, `temporal_codebook_forecaster.drawio`,
      `residual_bus_moe_architecture.drawio`, `neural_circuit_mechanisms.drawio`,
      `isometric_3d_restoration_tree.drawio`, `disaggregated_gpu_serving.drawio`,
      `time_resolved_neural_rendering.drawio`,
      `manifold_flow_editing_mechanism.drawio`,
      `cxl_pim_accelerator_fabric.drawio`,
      `gpu_tensor_memory_hierarchy.drawio`,
      `vertical_macro_micro_tower.drawio`, `skill_architecture.drawio`) pass
      `python skills/drawio-diagram-builder/scripts/sanitize_drawio.py <file> --json`
      with zero embedded SVG `<text>` elements and have been visually audited
      via `render_drawio.py --scale 2`, with all **24 showcase PNGs** in
      `assets/showcase/` (`22` high-density showcase figures plus
      `architecture.png` and `comparison_before_after.png`) up to date.
- [ ] All relative file, image, and Markdown section anchor links across
      `README.md`, `README_zh.md`, `CHANGELOG.md`, and `CONTRIBUTING.md`
      resolve cleanly.
- [ ] No `__pycache__/`, temporary scratch files, PNG tiles, or local caches
      are staged.
