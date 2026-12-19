# 7-Axis Visual Critic Harness, 8 Hard Vetoes & Exact Replica Diff Protocol

Inspect the rendered pure-canvas PNG with fresh reviewer eyes (prefer an
independent subagent to eliminate author bias) alongside the paper/prompt spec
and `python scripts/patch_drawio.py <file>.drawio --inspect`. Judge against the
agreed visual direction, user reference, or matched 30-exemplar vault reference
in `assets/exemplars/` — enforcing all **8 Hard Anti-Slop Vetoes** without
imposing rigid style dogma.

---

## 1. Non-Negotiable Critic Discipline

- **Zero Defect Quotas**: Never invent nitpicks to fill a report. If all 8 hard
  vetoes and passing gates hold on Round 1, emit `verdict: "PASS"` and stop.
- **Zero Silent Content Loss**: Never drop real modules, math symbols, tensor
  shapes, matrix entries, or requested branches just to create empty space.
- **Surgical Patches Only**: Cite exact `cell_ids` and minimal coordinate,
  style, Z-order, or waypoint edits for `patch_drawio.py`. Emit `"MAJOR_REWORK"`
  only when macro topology, visual encoding density, or border/palette grammar
  is fundamentally broken.
- **Hard Cap**: At most **2 autonomous visual patch rounds** (`0-1` in Quick
  mode) before delivering the initial draft.
- **Taste Without Dogma**: Celebrate genuine publication variety — crisp
  hairline (`1.1-1.3px`) or bold (`1.5-1.8px`) `#000000`/`#172B51` ink, pure
  borderless flat/pale slabs (`strokeColor=none`), matte Bento white cards,
  subtle soft editorial tint on **dashed outer stage frames** or tricolor
  dash-dot swimlanes, restrained Morandi/serif/single-accent minimalism, warm
  radial glows, subtle soft elevation, natural Regular-vs-Bold contrast, and
  compact `< 8%` inline symbol/bus keys — while **strictly blocking** all 8
  hard vetoes below.

---

## 2. Fast Pre-Check: 8 Hard Non-Negotiable Anti-Slop Vetoes

Any violation of Vetoes #1-#8 is an **instant `BLOCKER`** (cannot pass):

1. **Veto #1 — ZERO "Light Pastel Fill + Darker Colored Border" AI Boxes**:
   Any module/component box with light-blue fill + dark-blue stroke, light-orange
   + dark-orange stroke, light-green + dark-green stroke, etc. Module boxes MUST
   use crisp `#000000` or deep navy `#172B51` structural borders OR pure
   borderless flat/pale slabs (`strokeColor=none`). Only subtle dashed outer
   stage containers (or dash-dot swimlanes) may carry soft editorial tint.
2. **Veto #2 — ZERO Two-Tier `<b>Bold</b><br/>Regular` Subtitle Cards**:
   Any bold title stacked above a regular/muted subtitle inside a module box.
3. **Veto #3 — Font-to-Canvas Scale Law & Anti-Empty-Box Density**:
   Bloated `1650px+` canvases, hollow padded containers, or tiny `10-12px` ant
   text swimming inside oversized boxes. Require `900-1250px` (compact focused)
   or `1250-1520px` (dense multi-panel) with primary text `~1.4-2.2%` of canvas
   width (`15-22px`, or `24-30px` on hardware blocks).
4. **Veto #4 — Pure Borderless Icons & Authentic Brand Marks**:
   Any thick dark-outlined (`#1E293B`) cartoon sticker icon, white-circle icon
   cage, or hand-approximated brand logo (must use the 7 verified `brand-*`
   icons or neutral icons; pure `#000000` line-art strictly for math operators).
5. **Veto #5 — ZERO Top Figure Banner Titles Inside Canvas**:
   Any large figure-level banner title inside the canvas (captions belong in
   LaTeX `\caption{}`).
6. **Veto #6 — ZERO Arrow Legends**:
   Any generic software arrow legend (`-> Sync`, `--> Async`, `-> Data Path`).
   Allow only compact `< 8%` inline symbol keys or explicit multi-bus
   hardware/circuit legends when `>= 3` genuinely non-obvious encodings exist.
7. **Veto #7 — Strict Z-Order, Routing & Geometry Integrity**:
   Any connector crossing an opaque stage frame or slab that sits BEFORE that
   frame in `<root>` XML (causing clipped/hidden lines), any arrow-over-text,
   arrow-through-box/pill, white-box edge cutout (`labelBackgroundColor=#FFFFFF`),
   inverted causal arrowhead, icon-on-border overlap, clipped subscript/overline,
   or dead whitespace hole.
8. **Veto #8 — 100% Native Editable Text (`svg_with_text == 0`) & Aspect-Locked
   Real Media (`aspect=fixed`)**:
   Any `<text>` inside embedded `data:image/svg+xml` payloads or stretched
   non-aspect-locked real photos/renders.

---

## 3. Seven Evaluation Axes (1.0-5.0)

1. **`faithfulness` — Scientific Rigor & Mandatory Arrowhead-Direction Audit**:
   - Every module name, equation, tensor shape, matrix/plot pattern, and branch
     matches the paper/prompt with zero hallucination.
   - **Mandatory Arrowhead-Direction Audit (`BLOCKER`)**: Trace every connector
     end-to-end (`source -> target`) across forward flows, skips, and feedback
     loops. Any inverted or causally backward arrowhead is an instant `BLOCKER`.
2. **`topology_flow` — Macro Flow & Canvas Framing Restraint**:
   - Core narrative reads in `<= 5s` along a coherent backbone (`L->R`, `B->T`,
     dual-branch, or macro + zoom panels) without tangled detours.
   - **Enforce Veto #5 (`BLOCKER`)**: Zero figure-level top banner titles inside
     the canvas; encourage clean venue sub-panel markers (`a, b` / `A, B` /
     `(a), (b)`) and compact stage headers.
3. **`compactness_balance` — Scope-Matched Canvas, Tight Fit & Golden AR**:
   - **Enforce Veto #3 (`BLOCKER`)**: Verify canvas width matches scope —
     **compact focused module/kernel/hardware figures `900-1250px` wide** (e.g.,
     vault `#13`, `#17`, `#27`, `#29`) vs. **dense multi-panel main frameworks
     `1250-1520px` wide**. Reject `1650px+` canvases and empty padded boxes.
   - Maintain `52-80%` clean canvas ground (unless large real photos dominate),
     zero dead whitespace holes, and publication-ready aspect ratios (`0.85-1.25`
     1-col, `1.40-1.75` 1.5-col, `1.80-2.55` 2-col; never `> 3.2` strips).
4. **`color_hierarchy` — Border Discipline (Veto #1) & Salience Harmony**:
   - **Enforce Veto #1 (`BLOCKER`)**: Inspect every single module box for
     AI-slop "light pastel fill + darker colored border" (light-blue+dark-blue,
     light-orange+dark-orange, light-green+dark-green, light-purple+dark-purple).
     Require crisp `#000000` or deep navy `#172B51` structural borders OR pure
     borderless flat/pale slabs (`strokeColor=none`). Allow soft editorial tint
     ONLY on subtle dashed outer stage containers or dash-dot swimlanes.
   - Also reject washed-out pale Tailwind SaaS dashboard clones, 5-color
     candy-soup clutter, neon glare, and harsh `shadow=1` drop shadows.
5. **`typography_alignment` — Scale Law, Single-Tier Craft, TNR Math & Native Text**:
   - **Enforce Veto #3 (`BLOCKER`)**: Primary module text `~1.4-2.2%` of canvas
     width (`15-22px`, or `24-30px` on hardware blocks; headers `18-26px`; math
     `13-16px`); zero `10-12px` ant text inside oversized boxes.
   - **Enforce Veto #2 (`BLOCKER`)**: Zero two-tier `<b>Bold</b><br/>Regular`
     subtitle stacks inside module boxes.
   - **Enforce Veto #8 (`BLOCKER`)**: 100% native editable draw.io text
     (`svg_with_text == 0`), anchored on the 3 proven academic font families
     (`Times New Roman`, bold `Arial`/`Helvetica`, warm `Comic Sans MS`) plus
     genuine `Times New Roman` math (`math_label()`), natural Regular-vs-Bold
     contrast, and crisp 8px grid alignment.
6. **`visual_grammar` — High-Density Encodings, Borderless Icons & Clean Keys**:
   - **Enforce Veto #6 (`BLOCKER`)**: Zero generic software arrow legends;
     compact `< 8%` inline symbol keys or explicit multi-bus hardware/circuit
     wire keys celebrated when clarifying `>= 3` non-obvious encodings.
   - **Enforce Veto #4 (`BLOCKER`)**: Pure borderless flat/multi-tone pictorial
     icons (zero `#1E293B` cartoon sticker outlines or white-circle cages), pure
     `#000000` line-art strictly for math operators, and authentic 7 `brand-*`
     marks (never approximated logos).
   - **Anti-Text-Box Flowchart Disease (`BLOCKER` if `> 45%` Plain Boxes)**:
     Verify real micro-components (matrices+colorbars, waveforms/histograms, 3D
     prisms/cylinders, Voronoi clusters, bowties, micro-graphs, hatched pools,
     real media) and **Veto #8** aspect-locked media (`aspect=fixed`).
7. **`physical_geometry` — Strict Z-Order & Zero-Defect Geometry (`BLOCKER`s)**:
   - **Enforce Veto #7 (`BLOCKER`)**:
     - **XML Z-Order Audit**: Verify every connector crossing an opaque stage
       frame or slab appears **AFTER** that frame in `<root>` XML so zero line
       segments vanish behind backgrounds.
     - **Zero Arrow-Over-Text & Zero Arrow-Through-Box/Pill**: Every shaft, skip
       jumper, bus stub, and arrowhead clears all text, pills, badges, and
       unrelated boxes.
     - **Zero White-Box Edge Cutouts**: Enforce `labelBackgroundColor=none` +
       clean perpendicular `label_offset`.
     - **Zero Icon-on-Border Overlap**, zero clipped text/subscripts/overlines,
       zero colliding sibling cards, and zero cropped canvas edges.

---

## 4. Passing Gate & Output Schema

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
      "dimension": "color_hierarchy",
      "location": "Panel b Router Modules",
      "cell_ids": ["b_router", "b_gate"],
      "issue": "Veto #1 hit: light-blue fill paired with darker blue border on module boxes.",
      "minimal_patch": "Set strokeColor=#172B51 (or strokeColor=none for borderless slabs) on b_router and b_gate."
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

## 5. Ultra-Wide Tile Inspection (`--tiles auto`)

When PNG width exceeds `1800px`, `render_drawio.py --tiles auto` slices
15%-overlapping horizontal crops (`*_tile1.png`, `*_tile2.png`, ...):
1. **Global Pass (Full PNG)**: Audit scope-matched canvas width (`900-1250px`
   compact vs. `1250-1520px` overview), Font-to-Canvas Scale Law (`15-22px`
   labels, `24-30px` hardware), breathing space (`52-80%`), Veto #1 (zero
   pastel-fill+colored-border module boxes), Veto #5 (no top banner), Veto #6
   (no arrow legend), encoding density (`< 45%` plain boxes), and aspect ratio.
2. **Detail Pass (Every Tile)**: Audit native-scale tiles + XML `--inspect` for
   Z-order occlusion across stage frames, arrow-over-text, arrow-through-box,
   every causal arrowhead direction, zero two-tier subtitles, borderless icons
   & authentic `brand-*` marks, icon-on-border clearance, TNR math subscripts,
   transparent edge-label offsets, `svg_with_text == 0`, and `aspect=fixed`.

---

## 6. Exact Replica Side-by-Side Diff Review Protocol

For 100% reference reproduction (and style-transfer verification), ALWAYS
inspect **`[Reference Image]`** and **`[Rendered PNG]`** side by side across
six diff checkpoints before passing:

1. **Macro Grid, Proportions & Ground**: Match exact aspect ratio, panel splits,
   whitespace balance, open vs. framed boundaries, and backing surfaces.
2. **Color, Border & Elevation Fidelity**: Match sampled HEX fills, `#000`/`#172B51`
   vs. borderless slab grammar, gradients, and soft elevation 1:1 — zero
   washed-out drift or unrequested colored pastel strokes.
3. **Corner & Silhouette Exactness**: Match sharp vs. geometric vs. apple/pill
   radii, functional shapes (trapezoids, bowties, chevrons, 3D prisms), and
   dash patterns.
4. **Typography & `Times New Roman` Math**: Match font family, Regular vs. Bold
   weights, panel-label format, `svg_with_text == 0`, and TNR formulas
   (overlines, scripts, stacked fractions).
5. **Verbatim Labels, Micro-Components & Arrows**: Diff every string, matrix
   intensity, curve/bar ratio, hatching, trajectory chain, connector Z-order and
   path, causal arrowhead direction, and transparent edge label.
6. **Icons, Real Media & Anti-Embellishment Iron Law**: Verify borderless
   pictorial icons, pure-ink math operators, authentic `brand-*` marks, and
   `aspect=fixed` media. **Never add unrequested top banners, arrow legends,
   two-tier subtitles, pastel-fill+colored-border drift, extra badges, drop
   shadows, or unrelated seed colors**, and never omit any reference element.
   Missing components or inverted arrows are `faithfulness` `BLOCKER`s; style
   drift is a `color_hierarchy`/`visual_grammar` `BLOCKER`.
