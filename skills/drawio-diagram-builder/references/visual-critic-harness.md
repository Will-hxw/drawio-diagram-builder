# Fast Two-Pass Visual Self-Audit, 6 Fatal Micro-Bugs & Exact Replica Diff

Keep visual quality inspection **fast, lethal, and zero-bloat**: NEVER waste
turns on heavyweight JSON bureaucracy or invented nitpicks, and NEVER ship a
figure without personally inspecting the rendered 2x PNG via `read_file` against
both global publication taste and concrete pixel-level collisions.

---

## 1. Zero-Bloat Audit Discipline

- **Fast & Direct**: If Pass 1 (Global Taste & Density) and Pass 2 (6 Fatal
  Micro-Bugs) are clean on Round 1, **STOP immediately and deliver** — zero
  redundant loops, zero padded reports.
- **Hard Cap**: At most **2 surgical patch rounds** (`0-1` in Quick mode) using
  ID-targeted `scripts/patch_drawio.py` so untouched cells stay byte-identical.
- **Zero Silent Content Loss**: Fix collisions by adjusting coordinates,
  waypoints, spacing, or font sizes — NEVER silently delete real modules,
  equations, or branches.
- **Taste Without Dogma**: Celebrate genuine publication variety — strict `0px`
  sharp geometry on hardware/matrices/systems, pure `#FFFFFF` open canvases,
  borderless gray slabs, 45-deg hatching, sunlit-amber zooms, matte Bento cards,
  soft editorial outer stages, Fill-the-Box typography, and compact `< 8%`
  inline keys — while **ruthlessly blocking** every fatal defect below.

---

## 2. Pass 1 — Global Composition & Anti-Slop Scan (Full PNG, ~5 Seconds)

Inspect the full rendered 2x PNG at once and verify ALL 6 global gates:

1. **Visual Graphics First — ZERO Box-Wall Prose Slop (`< 35%` Plain Boxes)**:
   Check BOTH failure modes immediately (`MAJOR_REWORK` if violated):
   - *Sparse Empty Boxes*: giant hollow rectangles holding 2-3 words.
   - *Fake-Density Box Walls*: walls of nested rectangles stuffed with multi-line
     prose explanations and specs!
   Verify authentic graphical encodings dominate (3D stacks, trapezoids, Gantt
   timelines, circular rings, matrices, histograms, curves, physical silicon/
   robot graphics, real photos) with concise `1-4` word single-tier labels!
2. **Visual Variety & Non-Stereotyped Craft**:
   Are surfaces, shapes, palette, and component encodings thoughtfully matched
   to the manuscript (NOT monotonous rectangles in the same flat colors)? Verify
   zero cartoon SVG gradient fakes for photorealistic optics, 3D scenes,
   human/robot poses, or photo-editing strips.
3. **Zero AI Pastel-Fill+Dark-Colored-Border Boxes, Excess Roundness & Muddy Cylinders**:
   Reject light-blue+dark-blue / light-orange+dark-orange / light-green+dark-green
   / light-purple+dark-purple module boxes, rounded corners on hardware /
   matrices / tables / memory pools / systems (must be `0px` sharp!), and muddy
   gray 3D cylinders or cheap gradients. Module ink MUST be `#000000`/`#172B51`
   or borderless `strokeColor=none` (soft tint ONLY on dashed outer stages or
   tricolor dash-dot swimlanes).
4. **Fill-the-Box Typography, Hero Math, ZERO Two-Tier Subtitles & ZERO AI Middle-Dots (`·`)**:
   Compact canvas (`900-1250px` focused, `1250-1520px` multi-panel; never
   `1650px+`). Labels fill `~75-82%` of box height/width (`3-5px` margin;
   `15-22px` primary, `24-30px` hardware, `18-26px` headers). Scale hero
   equations prominently larger than helper tags. **STRICT BLOCKER**: Zero
   two-tier `<b>Bold</b><br/>Regular` subtitle stacks inside boxes, AND zero
   AI middle-dot (`·`, `&middot;`, `•`) phrase joining anywhere in the figure!
5. **Clean Academic Framing**:
   Zero top figure banner title inside canvas (captions belong in LaTeX
   `\caption{}`), zero generic software arrow legend (`-> Sync`, `--> Data`),
   and balanced `52-76%` breathing ground with zero dead whitespace holes.
6. **Pure Borderless Icons & Authentic Brands**:
   Zero thick dark-outlined cartoon stickers, zero white-circle icon cages,
   pure `#000` line-art strictly for math operators, and authentic `brand-*`
   marks (never hand-approximated official logos).

---

## 3. Pass 2 — Fatal Micro-Bug Collision Sweep (Zoomed Tiles / Full-Res, ~10 Seconds)

When width `> 1800px`, inspect `render_drawio.py --tiles auto` overlapping
crops alongside `patch_drawio.py <file>.drawio --inspect`. Systematically hunt
these **6 exact fatal micro-bugs** (ANY hit is an instant `BLOCKER`):

1. **Header / Slab / Layer Z-Order Occlusion**:
   - Check EVERY stage header cap, pill banner, and section tag against nearby
     interior slabs/cards (e.g., an interior pale-green slab overlapping the
     bottom corner of a stage title cap!).
   - Check EVERY edge crossing an opaque stage frame or backing slab — it MUST
     sit **AFTER** that frame in `<root>` XML so zero line segments vanish!
2. **Arrow-Over-Text, Arrow-Through-Box & Arrow-Grazing-Box-Edge**:
   - Trace every connector shaft, skip jumper, bus stub, and callout ray: zero
     line crossing a variable (`rho x rho`, `s_t`, `K, V`), stage header, badge,
     or unrelated box, AND keep `>= 14px` whitespace corridor so no arrow grazes
     or hugs an unrelated box border (and zero disconnected floating bus taps!).
3. **Wrong or Inverted Causal Arrowhead Direction**:
   - Trace every `source -> target` head along forward passes, residual skips,
     loss updates, and feedback loops. Fix any backward or ambiguous arrowhead!
4. **Clipped Text, Broken Math Radicals (`&radic;`), or Tight Margins**:
   - Scan every box, pyramid tier, and equation for text grazing borders,
     unintended 2-line wraps, clipped subscripts/overlines, or broken/clipped
     HTML `&radic;` square-root glyphs (use crisp stacked `math_label()` /
     `d^{1/2}` verified at 2x zoom)!
5. **Icon-on-Border Overlap & White-Box Edge Cutouts**:
   - Verify every icon clears borders cleanly and every edge label uses
     `labelBackgroundColor=none` with clean perpendicular `label_offset` (zero
     white rectangular holes punched through arrows!).
6. **Distorted Real Media (`aspect=fixed`) & Embedded SVG `<text>`**:
   - Verify `svg_with_text == 0` (100% native editable draw.io text) and zero
     stretched/squashed embedded photos, robot frames, or renders.

---

## 4. Fast Surgical Patch Execution

When Pass 1 or Pass 2 flags concrete bugs, skip essays — list ONLY the exact
`cell_ids` and minimal coordinate/style/Z-order fixes, apply them cleanly, and
re-render:

```bash
python scripts/patch_drawio.py <file>.drawio --inspect
python scripts/patch_drawio.py <file>.drawio --ops ops.json
python scripts/render_drawio.py <file>.drawio --out <file>.png --scale 2 --tiles auto
```

Re-inspect the patched region via `read_file` to confirm the defect is 100%
resolved before delivering `.drawio` + `.png` + cropped vector `.pdf`.

---

## 5. Exact Replica Side-by-Side Diff Protocol

Exact Replica is the **only mode permitted to replicate a reference figure's
spatial skeleton 1:1**. Inspect **`[Reference Image]`** and **`[Rendered PNG]`**
side by side across six checkpoints before passing:

1. **Macro Grid, Proportions & Ground**: Exact aspect ratio, panel splits,
   whitespace balance, and backing surfaces.
2. **Color, Border & Surface Fidelity**: Sampled HEX fills, `#000`/`#172B51`
   vs. borderless slab grammar, subtle elevation, zero pastel-border drift.
3. **Corner & Silhouette Exactness**: Exact sharp `0px` vs. geometric vs.
   apple/pill radii and functional shapes (trapezoids, bowties, 3D prisms).
4. **Typography, Fill-the-Box & `Times New Roman` Math**: Exact font family,
   box-fill scale, hero-vs-helper math hierarchy, Regular vs. Bold contrast,
   `svg_with_text == 0`, and TNR formulas.
5. **Verbatim Labels, Micro-Components & Arrows**: Diff every string, matrix
   intensity, curve/bar ratio, hatching, connector Z-order/path, and arrowhead.
6. **Icons, Real Media & Anti-Embellishment**: Borderless pictorial icons,
   pure-ink math operators, authentic `brand-*` marks, `aspect=fixed` media,
   and ZERO unrequested additions or silent omissions.
