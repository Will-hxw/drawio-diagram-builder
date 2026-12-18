# 7-Axis Publication-Taste Visual Critic Harness & Exact Replica Diff Protocol

Inspect the rendered pure-canvas PNG with fresh eyes (use an independent
subagent whenever available to eliminate author bias) alongside the source
paper/prompt specification and the cell manifest from
`python scripts/patch_drawio.py <file>.drawio --inspect`. When reviewing a
newly designed figure with no user reference image, **ALWAYS open the closest
matching built-in CCF-A exemplar in `assets/exemplars/` alongside the render**
so color harmony, box-to-text craft, matrix precision, and corner taste are
judged directly against real publication pixels — not a mechanical checklist.

---

## 1. Non-Negotiable Critic Discipline

- **Zero Defect Quotas**: Never invent nitpicks to fill a list. If all hard
  taste vetoes and passing gates are satisfied on Round 1, emit
  `verdict: "PASS"` and stop immediately.
- **Zero Silent Content Loss**: Never drop real scientific modules, math
  symbols, tensor dimensions, matrix entries, or requested branches to loosen
  spacing.
- **Surgical Patches Only**: Target concrete `cell_ids` with minimal coordinate,
  style, or waypoint edits for `patch_drawio.py`. Emit `"MAJOR_REWORK"` only if
  the global macro topology, palette harmony, or box typography style is
  fundamentally broken.
- **Hard Cap**: At most **2 autonomous visual patch rounds** (`0-1` in Quick
  mode) before delivering the initial draft; subsequent user-directed feedback
  runs as surgical follow-up patches.

---

## 2. Seven Evaluation Axes (1.0-5.0 Each) & Instant-Reject Taste Vetoes

1. **`faithfulness` — Content Faithfulness, Scientific Rigor & Arrowhead-Direction Audit**:
   - Every module name, tensor shape, equation, matrix/histogram pattern, and
     technical spelling matches the source paper/prompt with zero hallucinated
     blocks or missing branches.
   - **Mandatory Arrowhead-Direction Audit (Automatic `BLOCKER`)**: Trace
     **every single arrow** end-to-end from `source` to `target` and verify the
     arrowhead orientation matches true dataflow and causal order (including
     cross-panel skips and feedback loops). Any inverted, backward, or
     misdirected arrow is an instant `BLOCKER`.
2. **`topology_flow` — Macro Topology, Canvas Restraint & Reading Flow**:
   - Core narrative reads in `<= 5s` along a unified L->R or B->T backbone;
     macro `(a)` vs. micro `(b)/(c)/(d)` zoom panels separate cleanly with zero
     ambiguous detours.
   - **Zero Figure-Level Top Banner Title (Automatic `BLOCKER`)**: Real CCF-A
     figures belong above a LaTeX `Figure N:` caption. Any large banner title
     spanning the top of the drawing canvas (e.g., `"End-to-End..."`,
     `"Disaggregated Serving Architecture..."`) is an instant `BLOCKER`. Only
     clean sub-panel labels (`(a) ...`, `(b) ...`) or compact stage titles are
     allowed inside the diagram.
3. **`compactness_balance` — Tight Box-to-Text Ratio, Aspect Ratio & Zero Dead Voids**:
   - **Tight Box-to-Text Ratio Law (Automatic `BLOCKER`)**: Inspect every box
     and capsule. Text MUST span **65-85% of box width** and **55-75% of box
     height** with crisp compact padding. Any oversized rectangle or bloated
     wide pill surrounding tiny floating text is an instant `BLOCKER`.
   - **Zero Dead Voids & Golden Aspect Ratios**: Aspect ratio fits column
     budget (`AR 1.80-2.55` 2-col panorama, `1.40-1.75` multi-panel,
     `0.85-1.25` 1-col stack; never `> 3.2` ant-text strips). Quadrant and
     intra-panel occupancy are balanced with zero awkward white holes (`> 18%`
     dead regions) and no suffocated boxes.
4. **`color_hierarchy` — Luminous Publication Color Harmony & Contrast**:
   - Compare directly against `assets/exemplars/vivid_multipanel.png` and
     `serif_matrix_mechanism.png`: reject washed-out Slate (`#475569`/`#64748B`),
     muddy gray-heavy hospital palettes, garish neon/fluorescent blocks, flat
     uniform 100-level pastel clones, and monotonous SaaS blue-gray styling.
   - Verify razor-sharp `#000000` / deep-ink (`1.5-1.9px`) linework, clean
     borderless ultra-pale backing slabs (`V > 0.94`, `stroke=none`), luminous
     harmonious focal accents (`p90_S = 0.50-0.85`), and zero card side stripes
     or heavy `shadow=1` drop shadows.
5. **`typography_alignment` — Single-Tier Box Craft, `Times New Roman` Math & Legibility**:
   - **Zero Two-Tier AI-Card Subtitle Boxes (Automatic `BLOCKER`)**: Stacking a
     big bold title on line 1 over a tiny muted/non-bold subtitle on line 2
     inside boxes is the #1 AI-slop giveaway. Modules MUST use clean,
     single-tier, uniform-weight crisp labels tightly hugged by their boxes.
   - **Flag Non-TNR Math & Small Secondary Text**: Every equation, variable,
     vector, loss symbol, and tensor dimension MUST render in genuine `Times
     New Roman`. Verify generous print legibility across ALL text — including
     telemetry, action chunks, evidence cards, and matrix ticks (`L1 18px
     Bold`, `L2 14-16px Bold`, `L3 12-13px`, `L4 11-11.5px`; flag anything
     `< 10.5px` or faint at 75% zoom), plus 8px grid alignment.
6. **`visual_grammar` — Purposeful Corners, High-Craft Primitives & Zero Arrow Legends**:
   - **Zero Arrow Legends (Automatic `BLOCKER`)**: NEVER allow a legend box or
     inline key explaining arrow types (`-> Sync`, `--> Async`, `-> Data Path`,
     etc.). Also ban bloated bottom dashed legend frames; allow compact
     borderless `inline_key` strips ONLY for genuinely non-obvious icon glyphs
     (snowflake, flame, math operator, hatched prompt).
   - **Purposeful Corner-Radius Grammar**: Penalize timid `6-10px` rounding;
     verify intentional contrast between strict `0px sharp` corners (matrices,
     dense inner blocks, formula strips) and generous `16-18px apple` / `50%
     pill` corners (major modules, capsules, containers).
   - **High-Craft Matrices & Direct-Mounted Icons**: Matrices, histograms,
     hatched strips, and colorbars MUST match the sharp precision of
     `serif_matrix_mechanism.png` (reject low-craft pastel checkerboard grids).
     Icons mount directly on corners/edges in full duotone color with zero
     white-circle cages; plain text rectangles `< 50%` of visual elements.
7. **`physical_geometry` — Zero-Defect Physical Geometry & Zero Arrow-Over-Text (Hard Floor)**:
   **Automatic `BLOCKER`** on any of:
   - **Zero Arrow-Over-Text**: Any arrow shaft, dashed cross-panel jumper,
     feedback loop, bus stub, or arrowhead crossing, clipping, or grazing even
     a single letter of any panel title, module label, formula, or edge label.
   - **White-Background Edge-Label Cutout**: Any opaque
     `labelBackgroundColor=#FFFFFF` sticker box hiding an arrow shaft, clipping
     an arrowhead, or carving a notch out of an adjacent box border (enforce
     `labelBackgroundColor=none` with clean perpendicular `label_offset`).
   - Any clipped, wrapped-out, or overflowing text/math subscript/superscript.
   - Any arrow piercing an unrelated node, badge, or icon.
   - Any overlapping sibling boxes, colliding badges/icons, or cropped canvas edge.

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
      "dimension": "typography_alignment",
      "location": "Panel (b) Planner & Controller modules",
      "cell_ids": ["box_vlm", "box_dit"],
      "issue": "Two-tier AI-card boxes (big bold title + small muted subtitle) with large empty margins.",
      "minimal_patch": "Replace with single-tier uniform 15px Bold 2-line labels and shrink box width from 240px to 168px."
    }
  ],
  "high_value_polish": [
    {
      "dimension": "visual_grammar",
      "cell_ids": ["arrow_legend_strip"],
      "suggestion": "Delete the arrow-type legend; flow direction and color semantics are already self-evident."
    }
  ]
}
```

---

## 4. Ultra-Wide Tile Inspection (`--tiles auto`)

When PNG width exceeds `1800px`, `render_drawio.py --tiles auto` slices
15%-overlapping horizontal zoom crops (`*_tile1.png`, `*_tile2.png`, ...):
1. **Global Pass (Full PNG)**: Audit macro topology, absence of top banner
   titles and arrow legends, luminous color harmony vs. built-in exemplars,
   single-tier box craft, tight box-to-text ratios, aspect ratio, and zero dead
   voids.
2. **Detail Pass (Every Tile)**: Audit native-scale tiles for arrow-over-text
   grazing, every arrowhead direction, legible secondary/telemetry/card text,
   clipped TNR subscripts/overlines, transparent edge-label offsets, badge
   clearances, matrix/histogram precision, and port spacing.

---

## 5. Exact Replica Side-by-Side Diff Review Protocol

For 100% reference replication (and style-transfer verification), ALWAYS open
**`[Reference Image]`** and **`[Rendered PNG]`** (or a stacked comparison
sheet) side by side and audit all six diff checkpoints before passing:

1. **Macro Grid, Proportions & Backing Slabs**: Match exact canvas aspect ratio,
   panel split coordinates, tight box-to-text proportions, dashed vs. solid
   outer frames, and borderless pale backing slabs.
2. **Color & Saturation Fidelity**: Compare sampled HEX fills and strokes side
   by side. Reject washed-out, muddy, or desaturated approximations — vivid
   blocks in the reference MUST be equally luminous in the replica.
3. **Corner & Stroke Exactness**: Match corner character 1:1 (`0px sharp`
   matrices/blocks vs. `16-18px apple` cards vs. `50% pill` capsules), stroke
   weights, and dash patterns.
4. **Typography & Genuine `Times New Roman` Math**: Match body font family,
   single-tier label weights, and crisp `Times New Roman` formulas with
   matching font sizes, overlines, scripts, and bold/italic conventions.
5. **Verbatim Text, Matrices, Histograms & Arrow Audit**: Diff every label
   string, grayscale matrix cell intensity, histogram bar height ratio, 45-deg
   hatched strip, colorbar tick, arrow routing, exact arrowhead direction, and
   transparent edge label.
6. **Direct-Mounted Icons & Anti-Embellishment Iron Law**: Confirm every icon
   sits at the exact anchor corner/edge with zero white-circle cages. **Never
   add unrequested top banners, arrow legends, two-tier subtitles, extra
   badges, drop shadows, or generic profile colors that contradict the
   reference**, and never omit any reference panel, arrow, or symbol. Any
   missing component or inverted arrow is a `faithfulness` `BLOCKER`; any
   color/corner/font drift is a `color_hierarchy`/`visual_grammar` `BLOCKER`.
