# Contributing to `drawio-diagram-builder`

Thank you for your interest in improving `drawio-diagram-builder`! We welcome
contributions of multi-tone academic micro-icons, domain Surface Profiles,
editable CCF-A `.drawio` examples, rendering fixes, and documentation
refinements.

---

## 1. Development Environment & Running Tests

All runtime scripts and tests rely strictly on **Python 3.8+ standard library**
with **zero third-party pip packages**.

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

Please keep these repository invariants intact in every pull request (all
enforced automatically by `tests/test_suite.py`):

1. **Zero External Dependencies**: Files under
   `skills/drawio-diagram-builder/scripts/` and `tests/` must import Python
   standard library modules only (optional `PIL` fallback is allowed only where
   graceful degradation is preserved).
2. **100% English Skill Core (`CJK = 0`)**: `skills/drawio-diagram-builder/SKILL.md`,
   all `references/*.md`, `scripts/*.py` comments/docstrings,
   `skills/drawio-diagram-builder/assets/icons/manifest.json`,
   `skills/drawio-diagram-builder/assets/exemplars/manifest.json`,
   `skill-meta.json`, and `agents/openai.yaml` must remain pure English.
   Bilingual documentation belongs in root `README.md` / `README_zh.md`.
3. **Lean Progressive-Disclosure Budget**: Keep `SKILL.md` concise (`<= 170`
   lines and `<= 11,000` characters). Place detailed visual grammars, API
   tables, and asset catalogs in `references/`.
4. **Compact Visual Exemplar Assets**: Every exemplar registered in
   `skills/drawio-diagram-builder/assets/exemplars/manifest.json` must exist on
   disk and stay lightweight (`< 600 KB` per PNG) so the skill package stays
   fast to install and inspect.
5. **Zero False-Positive Structural Checks**: `sanitize_drawio.py` validates
   deterministic XML/ID/reference invariants only — never add heuristic
   geometry/overlap/aesthetic rules to static validators.
6. **Three-Way Version Parity**: Whenever releasing a new version, update
   `VERSION`, `skill-meta.json`, and `SKILL.md` frontmatter `metadata.version`
   together.
7. **Zero Legacy Duplicate Directories**: Never commit duplicate asset trees,
   temporary PNG tiles (`*_tile*.png`), `__pycache__/`, or local working corpora
   (`_research_corpus/`).

---

## 3. Adding a Multi-Tone Academic SVG Micro-Icon (50-Icon Spec)

All **50** built-in icons in `skills/drawio-diagram-builder/assets/icons/<id>.svg`
follow our unified **duotone academic flat** specification (`manifest.json`):

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none"
     stroke-linecap="round" stroke-linejoin="round">
  <!-- Keep all geometry inside [2..22] for a 2px safety margin -->
  <rect x="4" y="4" width="16" height="16" rx="3"
        fill="#DBEAFE" stroke="#1E293B" stroke-width="1.75" data-tint="fill"/>
  <path d="M8 12h8M12 8v8"
        stroke="#2563EB" stroke-width="1.75" data-tint="stroke"/>
</svg>
```

- **Strict CI Constraints**:
  - Exact `viewBox="0 0 24 24"` with `2px` safe margin (`[2..22]`) and
    `stroke-width="1.75"` (`round` caps & joins).
  - Native multi-tone duotone colors by default + at least one semantic
    `data-tint="fill"|"stroke"|"both"` attribute for optional recoloring via
    `d.icon(..., color="#RRGGBB")`.
  - File size `< 1.5 KB` (`1,536 B` hard CI cap; prefer `< 1.2 KB`), zero
    `<text>` elements, zero embedded raster `<image>`, zero external `http(s)://`
    URLs, and designed for **direct corner mounting with zero white-circle cages**.
- **Registry Parity**: Register every new icon in
  `skills/drawio-diagram-builder/assets/icons/manifest.json` (incrementing
  `count`) and list its exact `` `id` `` in
  `skills/drawio-diagram-builder/references/intake-and-assets.md`.

---

## 4. Adding or Tuning a Surface Profile

Our **5 canonical Surface Profiles** (`vivid_academic`, `classic_serif_sharp`,
`editorial_warm`, `clean_modern`, `crisp_systems`) eliminate monotonous
template styling. Every profile added to or tuned in `scripts/drawio_kit.py`
must satisfy our empirical visual invariants:

1. **Crisp Structural Ink**: Anchor boxes and edges with pure `#000000` or deep
   ink (`#19212D`) at `1.4–1.8px` (or deliberate editorial semantic strokes),
   never washed-out Slate (`#64748B`) 1.0px outlines.
2. **Bimodal Color Separation**: Define ultra-pale `backing_colors` (`V > 0.94`,
   borderless `backing_slab`) paired with high-clarity focal `roles` (`primary`,
   `secondary`, `accent`, `success`, `neutral`, `danger`, `zone`, `zone_warm`,
   `zone_cool`, `zone_green`, `card`, `code`).
3. **Polarized Corners & Distinct Typography**: Commit cleanly to `sharp`
   (`0px`/`4px`), `apple` (`16–18px`), or `pill` (`50%`) corners — never timid
   `6–10px` defaults. Provide a genre-authentic `font_family`, mandatory
   `math_font: "Times New Roman"`, `edge_label_bg: "none"`, and legible print
   hierarchy (`font_scale["L1_panel"] >= 18`).
4. **Backward Compatibility & Documentation**: Preserve all 6 legacy aliases in
   `LEGACY_PROFILE_ALIASES` and document exact HEX tokens, fonts, and domain
   routing in `skills/drawio-diagram-builder/references/ccfa-visual-grammar.md`.

---

## 5. Submitting a Pull Request

Before opening a pull request, verify:

- [ ] `python -B tests/test_suite.py -v` passes all automated tests with zero
      errors or leftover files.
- [ ] Any new or modified `.drawio` files in `examples/` (such as
      `examples/ccf_adapter_architecture.drawio`,
      `examples/rl_training_pipeline.drawio`, or
      `examples/knowledge_mining_mechanism.drawio`) pass
      `python skills/drawio-diagram-builder/scripts/sanitize_drawio.py <file> --json`
      and have been visually inspected via `render_drawio.py`.
- [ ] All relative file, image, and section anchor links in `README.md`,
      `README_zh.md`, `CHANGELOG.md`, and `CONTRIBUTING.md` resolve cleanly.
- [ ] No `__pycache__/`, temporary scratch files, PNG tiles, or local caches
      are staged.
