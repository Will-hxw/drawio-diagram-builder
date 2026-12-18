# De-Dogmatized 7-Axis Visual Critic Harness & Exact Replica Diff Protocol

Inspect the rendered pure-canvas PNG with fresh reviewer eyes (prefer an
independent subagent to eliminate author bias) alongside the paper/prompt spec
and `python scripts/patch_drawio.py <file>.drawio --inspect`. Judge against the
figure's chosen visual direction, user reference, or closest built-in exemplar
in `assets/exemplars/` — enforcing genuine publication laws while respecting
intentional stylistic restraint.

---

## 1. Non-Negotiable Critic Discipline

- **Zero Defect Quotas**: Never invent nitpicks to fill a report. If all hard
  vetoes and passing gates hold on Round 1, emit `verdict: "PASS"` and stop.
- **Zero Silent Content Loss**: Never drop real modules, math symbols, tensor
  shapes, matrix entries, or requested branches just to create empty room.
- **Surgical Patches Only**: Cite exact `cell_ids` and minimal coordinate,
  style, or waypoint edits for `patch_drawio.py`. Emit `"MAJOR_REWORK"` only
  when macro topology, visual encoding density, or palette harmony is broken.
- **Hard Cap**: At most **2 autonomous visual patch rounds** (`0-1` in Quick
  mode) before delivering the initial draft.
- **Taste Without Dogma**: Never penalize restrained editorial craftsmanship —
  delicate `1.0-1.3px` tinted borders, Morandi / DeepMind / Anthropic /
  *Attention Is All You Need* minimalism, clean uniform `6-10px` geometric
  corners, subtle low-opacity card elevation, natural Regular-vs-Bold contrast,
  or compact `< 8%` symbol-only legends.

---

## 2. Seven Evaluation Axes (1.0-5.0) & Universal Hard Vetoes

1. **`faithfulness` — Scientific Rigor & Mandatory Arrowhead-Direction Audit**:
   - Every module name, equation, tensor dimension, matrix/plot pattern, and
     branch matches the source paper/prompt with zero hallucination.
   - **Mandatory Arrowhead-Direction Audit (`BLOCKER`)**: Trace every connector
     end-to-end (`source -> target`) across primary paths, skips, and feedback
     loops. Any inverted or causally backward arrowhead is an instant `BLOCKER`.
2. **`topology_flow` — Macro Flow & Canvas Framing Restraint**:
   - Core narrative reads in `<= 5s` along a coherent backbone (`L->R`, `B->T`,
     symmetric dual-branch, or macro + zoom panels) without tangled detours.
   - **Zero Figure-Level Top Banner Title (`BLOCKER`)**: Real figures sit above
     a LaTeX `Figure N:` caption. Any large banner title spanning the top of the
     canvas is an instant `BLOCKER`. Clean venue-appropriate sub-panel labels
     (`a, b` / `A, B` / `(a), (b)`) and compact stage headers are encouraged.
3. **`compactness_balance` — Breathing Space, Tight Fit & Golden Aspect Ratio**:
   - **Canvas Breathing Space**: Maintain `52-80%` crisp white or warm-paper
     ground (except when large real experimental photos dominate). Flag choked
     wall-to-wall tinted canvases (`< 42%` ground) AND awkward unbalanced dead
     holes — while **celebrating intentional negative space** in minimalist
     architectures.
   - **Snug Box Fit & Column Proportions**: Size boxes cleanly around their
     labels (reject hollow oversized boxes with tiny floating text, without
     mechanically penalizing compact narrow-tall blocks or equation pills).
     Keep aspect ratio publication-ready (`AR 1.80-2.55` 2-col, `1.40-1.75`
     multi-panel, `0.85-1.25` 1-col; never `> 3.2` ant-text strips).
4. **`color_hierarchy` — Salience-to-Relevance & Composable Palette Harmony**:
   - **Explicitly Celebrate**: Delicate `1.0-1.3px` tinted borders, restrained
     Morandi / DeepMind / Anthropic minimalism, monochrome + single focal accent,
     dual-hue narrative cards, borderless fade-to-white gradients, subtle soft
     card elevation, vivid focal fills on ample pale ground, and Okabe-Ito
     color-blind-safe schemes.
   - **Instant Reject (`BLOCKER`)**: Choked 5-color candy-soup clones stamped
     across unrelated domains, muddy unhierarchical default Tailwind gray-blue
     clones, heavy `1.8px #000000` cages clashing with pastel/editorial cards,
     garish neon glare, or harsh `shadow=1` drop shadows.
5. **`typography_alignment` — Single-Tier Box Craft, Natural Contrast & TNR Math**:
   - **Zero Two-Tier AI-Card Subtitle Boxes (`BLOCKER`)**: Stacking a big bold
     title above a tiny muted subtitle inside modules is an instant `BLOCKER`.
     Use clean, compact single-tier labels tightly matched to their boxes.
   - **Natural Regular-vs-Bold Contrast & TNR Math**: Celebrate natural
     Regular-vs-Bold typographic hierarchy (never require shouting all-bold
     everywhere). Verify genuine `Times New Roman` for all math/symbols, crisp
     print legibility (`>= 10.5px` floor, including secondary telemetry/evidence
     text), and 8px grid alignment.
6. **`visual_grammar` — High-Density Encodings, Intentional Geometry & Clean Keys**:
   - **Zero Arrow Legends (`BLOCKER`)**: Never allow a legend explaining arrow
     styles (`-> Sync`, `--> Async`, `-> Data Path`).
   - **Compact Symbol-Only Legends (`< 8%` area) Celebrated When Helpful**:
     Allow and celebrate clean borderless `inline_key` strips or thin-framed
     corner keys (`<= 6-8%` height/area) when genuinely clarifying `>= 3`
     non-obvious shapes, hatchings, or glyphs (frozen/tunable, bowties, hatched
     tokens, dustbins); omit when symbols are already self-evident.
   - **Anti-Text-Box Flowchart Disease (`BLOCKER` if `> 45%` Plain Boxes)**:
     Verify real domain visual encodings (matrices, sparkplots, trajectory
     chains, 3D cuboids/cylinders/prisms, bowties, similarity graphs, coding
     trees, Paged KV grids, real media) rather than uniform text boxes with
     20px sticker icons. Direct-mounted duotone icons only (zero white-circle
     cages).
   - **Intentional Corner & Framing Grammar**: Celebrate clean uniform `6-10px`
     geometric corners, strict `0px` sharp geometry, or deliberate
     `sharp`/`apple`/`pill` hierarchy; celebrate open canvases, `divider_line`s,
     `pill_banner`s, and top-level `left_bar` serif headers (still ban arbitrary
     per-card SaaS left accent stripes).
7. **`physical_geometry` — Zero-Defect Geometry Floor (Automatic `BLOCKER`s)**:
   - **Zero Arrow-Over-Text**: Any arrow shaft, skip jumper, feedback loop, bus
     stub, or arrowhead crossing or grazing even a single letter of any title,
     label, equation, or edge label.
   - **Zero Arrow-Through-Box / Arrow-Through-Pill**: Any connector piercing an
     unrelated box, pill, badge, or icon.
   - **Zero White-Box Edge-Label Cutouts**: Any opaque `labelBackgroundColor=#FFFFFF`
     sticker hiding a connector or notching a border (enforce `none` + clean
     perpendicular `label_offset`).
   - Zero clipped/overflowing text or math subscripts/overlines, zero colliding
     sibling boxes or badges, and zero cropped canvas edges.

---

## 3. Passing Gate & Output Schema

**Pass when**: `blockers == []` **AND** `overall_score >= 4.4` **AND**
`faithfulness >= 4.5` **AND** `compactness_balance >= 4.4` **AND**
`physical_geometry >= 4.7` **AND** `color_hierarchy >= 4.4` **AND**
`typography_alignment >= 4.4`.

Otherwise patch every `blocker` plus at most 1-2 top `high_value_polish` items:

```json
{
  "verdict": "PASS | PATCH_REQUIRED | MAJOR_REWORK",
  "overall_score": 4.8,
  "scores": {
    "faithfulness": 5.0, "topology_flow": 4.8, "compactness_balance": 4.7,
    "color_hierarchy": 4.8, "typography_alignment": 4.8,
    "visual_grammar": 4.8, "physical_geometry": 4.9
  },
  "blockers": [
    {
      "dimension": "visual_grammar",
      "location": "Panel b Routing Stage",
      "cell_ids": ["b_router", "b_pool"],
      "issue": "Over 50% plain text rectangles; routing step lacks visual encoding.",
      "minimal_patch": "Replace b_router text box with a compact mini_sparkplot + bowtie_adapter."
    }
  ],
  "high_value_polish": [
    {
      "dimension": "physical_geometry",
      "cell_ids": ["e_skip"],
      "suggestion": "Shift waypoint y from 212 to 196 for wider clearance above label."
    }
  ]
}
```

---

## 4. Ultra-Wide Tile Inspection (`--tiles auto`)

When PNG width exceeds `1800px`, `render_drawio.py --tiles auto` slices
15%-overlapping horizontal crops (`*_tile1.png`, `*_tile2.png`, ...):
1. **Global Pass (Full PNG)**: Audit macro topology, canvas breathing space
   (`52-80%`), absence of top banners and arrow legends, palette coherence,
   visual encoding density (`< 45%` plain boxes), and aspect ratio.
2. **Detail Pass (Every Tile)**: Audit native-scale tiles for arrow-over-text,
   arrow-through-box/pill, every causal arrowhead direction, legible secondary
   text, TNR math subscripts/overlines, transparent label offsets, badge
   clearances, and matrix/sparkplot/3D precision.

---

## 5. Exact Replica Side-by-Side Diff Review Protocol

For 100% reference reproduction (and style-transfer verification), ALWAYS inspect
**`[Reference Image]`** and **`[Rendered PNG]`** side by side across six diff
checkpoints before passing:

1. **Macro Grid, Proportions & Ground**: Match exact aspect ratio, panel splits,
   whitespace balance, open vs. framed boundaries, and backing surfaces.
2. **Color, Stroke & Elevation Fidelity**: Match sampled HEX fills, tinted vs.
   black strokes, gradients, and soft elevation 1:1 — zero washed-out drift.
3. **Corner & Silhouette Exactness**: Match sharp vs. geometric vs. apple/pill
   radii, functional shapes (trapezoids, bowties, chevrons, 3D cuboids), and
   dash patterns.
4. **Typography & `Times New Roman` Math**: Match body font family, Regular vs.
   Bold weights, panel-label format, and TNR formulas (overlines, scripts,
   stacked fractions).
5. **Verbatim Labels, Visual Encodings & Arrows**: Diff every string, matrix
   intensity, plot curve/bar ratio, hatching, trajectory chain, connector path,
   causal arrowhead direction, and transparent edge label.
6. **Icons & Anti-Embellishment Iron Law**: Verify exact direct-mounted icon
   placements (zero white cages). **Never add unrequested top banners, arrow
   legends, two-tier subtitles, extra badges, drop shadows, or unrelated starter
   seed colors**, and never omit any reference element. Missing components or
   inverted arrows are `faithfulness` `BLOCKER`s; style drift is a
   `color_hierarchy`/`visual_grammar` `BLOCKER`.
