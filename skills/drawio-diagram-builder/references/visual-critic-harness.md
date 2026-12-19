# Fast Two-Pass Visual Self-Audit & Exact Replica Diff

Keep visual review **fast, discerning, and zero-bloat**: skip heavyweight JSON
bureaucracy and invented nitpicks, and always inspect the rendered 2x PNG
personally via `read_file` before delivering.

---

## 1. Review Rhythm

- **Stop When Clean**: If Pass 1 (Global Taste) and Pass 2 (Precision Sweep)
  are clean on Round 1, **deliver immediately**.
- **Surgical Cap (`<= 2` Rounds)**: Fix real defects via ID-targeted
  `scripts/patch_drawio.py` so verified regions stay byte-identical (`0-1`
  round in Quick mode).
- **Preserve Scientific Fidelity**: Resolve collisions by tuning spacing,
  waypoints, or font size — never silently drop modules, math, or branches.

---

## 2. Pass 1 — Global Taste & Composition Check (Full 2x PNG, ~5 Seconds)

Step back and view the full figure as a top-venue reviewer:

1. **Open-Canvas Visual Balance (`< 35%` Plain Boxes & Proportional Footprint)**:
   Does the figure explain mechanism *visually* (matrices, histograms, curves,
   3D prisms, fanned bank blades, XOR swizzle grids, Gantt timelines, circular
   rings, real media) rather than trapping every module inside header-bar boxes,
   sparse empty rectangles, or giant hollow clipart icons?
2. **Surface & Palette Craft**:
   Do palette, typography, corner sharpness (`0px` on hardware/matrices/systems),
   and surfaces (open white, borderless slabs, hatching, sunlit zooms, Bento)
   feel bespoke to this paper — free of pastel-fill+dark-colored-border cards,
   excess roundness, or muddy gray cylinders?
3. **Typography, Copy & Framing**:
   Are labels single-tier (`1-4` words, zero stacked bold+regular prose cards,
   zero AI middle-dot `·` phrasing), comfortably sized (`~75-82%` fill), with
   prominently scaled `Times New Roman` hero equations? Is the canvas compact
   (`900-1520px`) with zero top banner title and zero generic arrow legend?
4. **Icons & Media Authenticity**:
   Are icons borderless and clean (verified `brand-*` marks where relevant),
   and are optics, 3D scenes, or robot/human frames genuine aspect-locked media?

---

## 3. Pass 2 — 6-Point Geometric Precision Sweep (Full-Res / Tiles, ~10 Seconds)

When width `> 1800px`, inspect `render_drawio.py --tiles auto` overlapping
crops alongside `patch_drawio.py <file>.drawio --inspect`:

1. **Z-Order & Header Occlusion**:
   Every stage cap, title, and crossing connector sits cleanly above opaque
   slabs (crossing edges placed AFTER opaque frames in `<root>` XML).
2. **Wire Clearance & Exact Graph/DAG Centers**:
   Zero arrow crossing text, boxes, or unrelated borders (`>= 14px` corridor);
   every edge connecting circular graph or DAG nodes aims strictly through exact
   circle centers `(cx, cy)` (drawn center-to-center behind opaque circles or
   trimmed along exact unit vectors).
3. **Causal Arrowhead Accuracy**:
   Every forward pass, residual skip, loss update, and recurrence loop points
   unambiguously in its true causal direction.
4. **Text, Polygon & Math Rendering Fidelity**:
   Zero clipped text, unintended line wraps, raw HTML tags (verify `html=1;` on
   formatted labels!), acute SVG polygon/pyramid vertices clipped by a tight
   `viewBox` (reserve `>= 10px` margin + `stroke-linejoin="round"`), or broken
   HTML `&radic;` radicals (use verified stacked `math_label()` / `d^{1/2}`).
5. **Icon & Edge-Label Cleanliness**:
   Icons clear all borders comfortably; edge labels use `labelBackgroundColor=none`
   with clean perpendicular offsets (no white rectangles punching holes in arrows).
6. **Editable Purity & Media Ratios**:
   Confirm `svg_with_text == 0` (100% native editable draw.io text) and locked
   native aspect ratios (`aspect=fixed`) on every embedded image.

---

## 4. Surgical Patch Loop

List only the specific `cell_ids` and minimal coordinate/style/Z-order fixes,
patch, re-render, and visually re-verify the affected area:

```bash
python scripts/patch_drawio.py <file>.drawio --inspect
python scripts/patch_drawio.py <file>.drawio --ops ops.json
python scripts/render_drawio.py <file>.drawio --out <file>.png --scale 3 --tiles auto
```

---

## 5. Exact Replica Side-by-Side Diff Protocol

Exact Replica is the **only mode permitted to reproduce a reference figure's
spatial skeleton 1:1**. Inspect **`[Reference Image]`** and **`[Rendered PNG]`**
side by side across all six checkpoints before delivering:

1. **Macro Grid & Ground**: Exact aspect ratio, panel splits, breathing space,
   and backing surfaces.
2. **Color, Border & Surface Fidelity**: Sampled HEX fills, hairline ink vs.
   borderless slabs, subtle elevation, and zero palette drift.
3. **Corner & Silhouette Exactness**: Exact sharp `0px` vs. geometric vs.
   apple/pill radii and functional shapes (trapezoids, bowties, 3D prisms).
4. **Typography & Math Fidelity**: Exact font family, Fill-the-Box sizing,
   hero-vs-helper math scale, `svg_with_text == 0`, and `Times New Roman` formulas.
5. **Verbatim Labels, Micro-Visuals & Wires**: Diff every string, matrix pattern,
   curve/bar ratio, hatching, wire Z-order/path, and arrowhead.
6. **Icons, Real Media & Strict Anti-Embellishment**: Borderless pictorial
   icons, pure-ink math operators, authentic `brand-*` marks, `aspect=fixed`
   media, and **ZERO unrequested additions or silent omissions**.
