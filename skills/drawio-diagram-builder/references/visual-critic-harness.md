# 7-Axis Zero-AI-Taste Visual Critic Harness & Exact Replica Diff Protocol

Inspect the rendered pure-canvas PNG with fresh eyes (use an independent
subagent whenever available to eliminate author bias) alongside the source
paper/prompt specification and the cell manifest from
`python scripts/patch_drawio.py <file>.drawio --inspect`.

---

## 1. Non-Negotiable Critic Discipline

- **Zero Defect Quotas**: Never invent nitpicks to fill a list. If the passing
  gate is satisfied on Round 1, emit `verdict: "PASS"` and stop immediately.
- **Zero Silent Content Loss**: Never drop real scientific modules, math
  symbols, tensor dimensions, matrix entries, or requested branches to loosen
  spacing.
- **Surgical Patches Only**: Target concrete `cell_ids` with minimal coordinate,
  style, or waypoint edits for `patch_drawio.py`. Emit `"MAJOR_REWORK"` only if
  the global macro topology or profile identity is fundamentally broken.
- **Hard Cap**: At most **2 autonomous visual patch rounds** (`0-1` in Quick
  mode) before delivering v1; subsequent user-directed feedback runs as
  surgical v2 edits.

---

## 2. Seven Evaluation Axes (1.0-5.0 Each)

1. **`faithfulness` — Content Faithfulness & Scientific Rigor**:
   Every module name, arrow direction, tensor shape, equation, matrix/histogram
   pattern, and technical spelling matches the source paper/prompt with zero
   hallucinated blocks, missing branches, or reversed causality.
2. **`topology_flow` — Macro Topology & Reading Flow**:
   Core narrative reads in `<= 5s` along a unified L->R or B->T backbone; macro
   overview `(a)` vs. micro zoom-in panels `(b)/(c)/(d)` are cleanly separated
   with zero ambiguous detours.
3. **`compactness_balance` — Compactness, Aspect Ratio & Zero Dead Voids**:
   Aspect ratio fits column budget (`AR 1.80-2.55` 2-col panorama, `1.40-1.75`
   multi-panel, `0.85-1.25` 1-col stack; never `> 3.2` ant-text strips).
   Quadrant occupancy is balanced with no `> 20%` dead white holes and no
   suffocated boxes.
4. **`color_hierarchy` — Zero-AI-Taste Contrast & Bimodal Color Hierarchy**:
   - **Flag Tailwind AI-Slop**: Explicitly penalize washed-out Slate/gray
     outlines (`#475569`/`#64748B` at weak `1.0-1.1px`), flat uniform 100-level
     pastel fills paired with 500-level borders, and monotonous blue-gray SaaS
     styling across unrelated domains.
   - **Verify Top-Conference DNA**: Crisp `#000000` / deep-ink (`1.5-1.9px`)
     structural linework, clean bimodal separation between borderless ultra-pale
     backing slabs (`V > 0.94`, `stroke=none`) and vivid focal/innovation
     blocks (`p90_S = 0.50-0.85`), plus zero card side accent stripes or heavy
     `shadow=1` drop shadows.
5. **`typography_alignment` — Publication Typography, `Times New Roman` Math & Alignment**:
   - **Flag Non-TNR Math & Ant Text**: Every equation, variable, vector, loss
     symbol, and tensor dimension MUST render in genuine `Times New Roman`
     (italic scalars, upright bold vectors, script losses, clean sub/superscripts
     and overlines) — never bare sans-serif math!
   - **Verify Legible Scale**: On `1500-1700px` canvases, verify generous print
     hierarchy (`L1 18px Bold`, `L2 14-14.5px Bold`, `L3 12-12.5px`, `L4
     11-11.5px`; flag anything `< 10.5px` or faint/blurry at 75% zoom), true
     profile font identity, and 8px grid alignment across siblings.
6. **`visual_grammar` — Anti-AI-Slop Geometry, Direct Icons & Minimal Keys**:
   - **Flag Timid AI Corners**: Penalize generic `6-10px` rounded rectangles;
     verify polarized geometry (`0px sharp`, `16-18px apple`, or `50% pill`).
   - **Flag White-Circle Icon Cages**: Icons (snowflake, flame, magnifier,
     operators) MUST mount directly on corners/edges in full duotone color —
     never locked inside stiff white circular/elliptical cages.
   - **Flag Bloated Bottom Legend Boxes**: Penalize large dashed bottom legend
     frames repeating self-explanatory module text. Legends should be omitted
     when self-evident or rendered as compact borderless `inline_key` strips
     only for non-obvious symbols.
   - **Rich Visual Variety**: Plain text rectangles `< 50%`; use fitting
     primitives (`backing_slab`, `trapezoid_codec`, `token_strip`,
     `hatched_strip`, `attention_mask_grid`, `colorbar`, `mini_histogram`,
     `stacked_media`, `bracket_label`, `evidence_card`) and undistorted media.
7. **`physical_geometry` — Zero-Defect Physical Geometry (Hard Floor)**:
   **Automatic `BLOCKER`** on any of:
   - **White-Background Edge-Label Cutout (`KV Gen` Failure Mode)**: Any opaque
     `labelBackgroundColor=#FFFFFF` sticker box hiding an arrow shaft, clipping
     an arrowhead, or carving a notch out of an adjacent box border (enforce
     `labelBackgroundColor=none` with clean perpendicular `label_offset`).
   - Any clipped, wrapped-out, or overflowing text/math subscript/superscript.
   - Any arrow piercing an unrelated node, badge, or text label.
   - Any overlapping sibling boxes, colliding badges/icons, or cropped canvas edge.

---

## 3. Passing Gate & Output Schema

**Pass when**: `blockers == []` **AND** `overall_score >= 4.4` **AND**
`faithfulness >= 4.5` **AND** `physical_geometry >= 4.7` **AND**
`color_hierarchy >= 4.4`.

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
      "dimension": "physical_geometry",
      "location": "Prefill-to-Decode KV transfer arrow",
      "cell_ids": ["edge_kv_gen"],
      "issue": "Opaque labelBackgroundColor=#FFFFFF clips arrowhead and overlaps target border (KV Gen failure mode).",
      "minimal_patch": "Set labelBackgroundColor=none and offset label mxPoint y=-12 above the horizontal shaft."
    }
  ],
  "high_value_polish": [
    {
      "dimension": "visual_grammar",
      "cell_ids": ["legacy_legend_box"],
      "suggestion": "Remove redundant bottom dashed legend frame; keep only a borderless 2-item inline_key for Frozen/Tunable badges."
    }
  ]
}
```

---

## 4. Ultra-Wide Tile Inspection (`--tiles auto`)

When PNG width exceeds `1800px`, `render_drawio.py --tiles auto` slices
15%-overlapping horizontal zoom crops (`*_tile1.png`, `*_tile2.png`, ...):
1. **Global Pass (Full PNG)**: Audit macro topology, profile authenticity,
   bimodal contrast, aspect ratio, quadrant balance, and legend restraint.
2. **Detail Pass (Every Tile)**: Audit native-scale tiles for clipped TNR
   subscripts/overlines, transparent edge-label offsets, badge/text clearances,
   diagonal hatch sharpness, matrix/histogram precision, and port spacing.

---

## 5. Exact Replica Side-by-Side Diff Review Protocol

For 100% reference replication (and style-transfer verification), ALWAYS open
**`[Reference Image]`** and **`[Rendered PNG]`** (or a stacked comparison
sheet) side by side and audit all six diff checkpoints before passing:

1. **Macro Grid, Proportions & Backing Slabs**: Match exact canvas aspect ratio,
   panel split coordinates, dashed vs. solid outer frames, and borderless pale
   backing slabs (`#FFEFE9`, `#E6F0FA`, `#E4F1DB`, `#F8F8F8`, `#FEFBF6`, etc.).
2. **Color & Saturation Fidelity**: Compare sampled HEX fills and strokes side
   by side. Reject washed-out, desaturated, or grayed-out approximations — vivid
   blocks in the reference MUST be equally vivid in the replica.
3. **Corner & Stroke Exactness**: Match corner character 1:1 (`0px sharp`
   matrices/blocks vs. `16-18px apple` cards vs. `50% pill` capsules), stroke
   weights, and dash patterns.
4. **Typography & Genuine `Times New Roman` Math**: Match body font family
   (bold sans / full serif / editorial script) and verify every formula renders
   in crisp `Times New Roman` with matching font sizes, overlines, scripts, and
   bold/italic conventions.
5. **Verbatim Text, Matrices, Histograms & Arrows**: Diff every label string,
   grayscale matrix cell intensity, histogram bar height ratio, 45-deg hatched
   strip, colorbar tick, arrow routing/direction, and transparent edge label.
6. **Direct-Mounted Icons & Anti-Embellishment Iron Law**: Confirm every icon
   sits at the exact anchor corner/edge with zero white-circle cages. **Never
   add unrequested badges, extra bottom legends, drop shadows, or generic
   profile colors that contradict the reference**, and never omit any reference
   panel, arrow, or symbol. Any missing component is a `faithfulness` `BLOCKER`;
   any color/corner/font drift is a `color_hierarchy`/`visual_grammar` `BLOCKER`.
