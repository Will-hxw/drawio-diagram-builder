# Draw.io Kit API, CLI Toolchain & Raw XML Escape Hatch

All scripts in `scripts/` use Python 3.8+ standard library only (zero pip
dependencies) and emit 100% standard, natively editable `.drawio` XML. Every
constant, method signature, and default below matches `scripts/drawio_kit.py`
AST verbatim.

---

## 1. `scripts/drawio_kit.py` Core API

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path("skills/drawio-diagram-builder/scripts")))
from drawio_kit import Diagram, OKABE_ITO_PALETTE, math_label

d = Diagram(
    width=1560, height=760, profile="scholarly_minimalist",
    theme_overrides={"stroke_color": "#334155", "stroke_width": 1.15, "arc_size": 8},
)
z = d.zone_panel("z_enc", "a  Encoder", 32, 32, 480, 280, header_style="left_bar", dashed=False)
b1 = d.box("b_vit", f"ViT Backbone<br/>{math_label(r'\mathbb{R}^{B \times N \times D}')}",
           64, 104, 184, 58, role="neutral", badge="frozen")
b2 = d.bowtie_adapter("b_lora", b1.right + 48, b1.y, 136, 58,
                      left_label="A", right_label="B", bottleneck_label="r", role="primary")
d.fit_zone(z, [b1, b2])
d.arrow("e1", b1, b2, label=math_label(r"\mathbf{Z}_v"))
d.residual_skip("r1", b1, b2, op="add", side="bottom", offset=24)
d.save("architecture.drawio")
```

### Constructor, Starter Seeds, `theme_overrides`, `OKABE_ITO_PALETTE` & `NodeRef`
- `Diagram(width=1480, height=740, profile="vivid_academic", page_name="Page-1", grid_size=8, theme_overrides=None)`
- **`CANONICAL_PROFILES`** (5): `vivid_academic`, `classic_serif_sharp`,
  `editorial_warm`, `clean_modern`, `crisp_systems`.
- **`V2_STARTER_SEEDS`** (3): `scholarly_minimalist`, `isometric_morandi`,
  `editorial_narrative`.
- **`STARTER_SEEDS`** (8 = `CANONICAL_PROFILES + V2_STARTER_SEEDS`): Open
  composable starting points — never a closed set.
- **`LEGACY_PROFILE_ALIASES`** (6 registered in `PROFILES`):
  `ccf_precision -> vivid_academic`, `editorial_pipeline -> editorial_warm`,
  `swiss_math -> classic_serif_sharp`, `morandi_contrast -> clean_modern`,
  `embodied_hybrid -> clean_modern`, `modern_systems -> crisp_systems`.
- **`OKABE_ITO_PALETTE`**: Color-blind-safe 8-color dict: `orange` `#E69F00`,
  `sky_blue` `#56B4E9`, `bluish_green` `#009E73`, `yellow` `#F0E442`, `blue`
  `#0072B2`, `vermilion` `#D55E00`, `reddish_purple` `#CC79A7`, `black` `#000000`.
- **`theme_overrides`**: Non-mutating deep-merge dict overriding any design axis
  on the diagram instance: `font_family`, `math_font`, `text_primary`,
  `text_secondary`, `edge_color`, `stroke_color` (updates `edge_color` and all
  non-`none` role strokes), `stroke_width` (syncs `default_stroke_width`),
  `corner_mode` (`"sharp"|"geometric"|"apple"|"pill"`), `arc_size`,
  `zone_arc_size`, `default_bold`, `soft_shadow`, `font_scale`,
  `backing_colors`, `roles`, `semantic_arrows`.
- **Roles & Backing Colors**: Look up with `d.role_style(role) -> {"fill", "stroke", "font"}`
  and `d.backing_color(color) -> "#RRGGBB"`. Accepts profile role names or any `#RRGGBB`.
- **`NodeRef(id, x, y, w, h, meta={})`**: Returned by every primitive. Read-only
  properties: `.right`, `.bottom`, `.cx`, `.cy`. Useful `.meta` keys:
  `strip_box` (`token_strip`/`hatched_strip`), `grid_box` (`attention_mask_grid`),
  `bar_box` (`colorbar`), `box` (`mini_histogram`), `col_x` & `stage_y`
  (`swimlane_band`), `node_boxes` (`node_chain`), `op_center` (`residual_skip`).

### 28 Composite Primitives (All Return `NodeRef`)

#### Containers, Framing & Core Blocks
1. `d.backing_slab(id, x, y, w, h, color="neutral", radius=14, opacity=100, label="", label_color=None, font_size=None)`
   - Borderless (`strokeColor=none`) pale grouping slab; auto-sinks to `_layer=1`
     (above `zone_panel` `_layer=0`, behind foreground `_layer=2`).
2. `d.zone_panel(id, title, x, y, w, h, variant="neutral", dashed=True, section_tag=None, title_pos="top_left", title_underline=False, title_on_border=False, dash_pattern=None, stroke_width=None, fill=None, stroke=None, font_color=None, font_size=None, corner="auto", header_style=None, soft_shadow=False, header_color=None)`
   - `variant`: `"neutral"|"warm"|"cool"|"green"|"purple"` or any role; `title_pos`:
     `"top_left"|"top_center"|"top_right"|"bottom_left"|"bottom_center"`.
   - `header_style`: `"plain"|"underline"|"border"|"pill_banner"|"left_bar"`
     (optional `header_color` tints pill banners and top-level left accent bars);
     `soft_shadow=True` adds subtle low-opacity elevation.
3. `d.divider_line(id, x1, y1, x2, y2, color="#475569", stroke_width=1.3, dashed=True, dash_pattern="6 5")`
   - Clean open-canvas column or stage separator eliminating heavy outer cages.
4. `d.box(id, label, x, y, w, h, role="primary", rounded=None, font_size=None, bold=None, icon=None, badge=None, step_num=None, dashed=False, align="center", corner="auto", badge_pos="tr", badge_size=None, icon_color=None, fill=None, stroke=None, font_color=None, stroke_width=None, dash_pattern=None, valign="middle", gradient_color=None, gradient_direction="south", soft_shadow=None, left_bar_color=None, ghost=False)`
   - `bold=None` inherits profile `default_bold` (`False` in `scholarly_minimalist`,
     `True` elsewhere). `corner`: `"auto"|"sharp"|"geometric"|"apple"|"pill"`.
   - Surface upgrades: `gradient_color="white"` or `#RRGGBB` (`gradient_direction`
     `"south"|"north"|"east"|"west"`), `soft_shadow=True|False` (defaults to
     profile), `left_bar_color="#RRGGBB"` (narrow left bar for header cards),
     `ghost=True` (50% opacity dashed ghost state for evicted/inactive blocks).
   - `badge`: `"frozen"|"trainable"|"tunable"|"locked"|"stop_grad"` or any icon
     ID (direct-mounted, zero white cages); `badge_pos`:
     `"tr"|"tl"|"br"|"bl"|"ml"|"mr"|"tc"|"bc"|"outer_tr"|"outer_tl"`.
5. `d.swimlane_band(id, columns, stages, x, y, w, h)`
   - `columns`/`stages`: strings or `{"label", "role", "ratio"}` dicts.
6. `d.evidence_card(id, title, lines, x, y, w, h, role="code", mono=True, font_size=None, dashed=False, corner="auto")`
   - `lines`: strings (auto-highlights `[Tag]`, JSON keys, `PASS`/`FAIL`) or
     `(prefix, body, color)` tuples.

#### Functional Silhouettes, 3D Volumes & Architecture Primitives
7. `d.trapezoid_codec(id, label, x, y, w, h, direction="down", role="primary", badge=None, badge_pos="tr", badge_size=None, font_size=None, bold=True, fill=None, stroke=None, font_color=None, stroke_width=None, taper=0.18, rounded=False)`
   - `direction`: `"down"|"up"|"right"|"left"`. Auto-insets badges on slanted edges.
8. `d.bowtie_adapter(id, x, y, w, h, orientation="horizontal", left_label="", right_label="", bottleneck_label="", role="primary", fill=None, stroke=None, font_size=None)`
   - Symmetric LoRA / low-rank bottleneck hourglass (`orientation`: `"horizontal"|"vertical"`).
9. `d.tensor_cuboid(id, x, y, w, h, depth=14, count=1, gap=6, role="primary", fill=None, stroke=None, label="", vertical_label=False, shape="cuboid", dim_labels=None, font_size=None)`
   - Pure-vector 3D isometric stack (`shape="cuboid"`), horizontal Morandi
     cylinder (`shape="cylinder"`), or tapered encoder/decoder frustum
     (`shape="prism"`). Optional `dim_labels=(H, W, C)`.
10. `d.chevron_step(id, label, x, y, w, h, tip=14, role="primary", fill=None, stroke=None, font_size=None, bold=False, align="left")`
    - Pointed-right continual-learning / staged timeline chevron arrow block.
11. `d.stacked_layers(id, label, x, y, w, h, count=3, role="primary", repeat_tag="×N", offset=6, corner="auto", font_size=None)`
12. `d.zoom_callout_cone(id, src_ref, dst_zone_ref, side="right", color="#64748B", magnifier=True, magnifier_size=28, stroke_width=1.4)`
    - `side`: `"right"|"left"|"bottom"|"top"`. Direct-mounts `magnifier-zoom`.

#### Matrices, Micro-Plots, Trajectories, Tokens & Media
13. `d.attention_mask_grid(id, x, y, rows, cols, pattern="causal", cell_size=16, palette=None, row_labels=None, col_labels=None, title=None, col_circles=None, row_strips=None, grid_stroke=None, grid_stroke_width=1.2, title_pos="top", cell_w=None, cell_h=None, row_strip_w=None, row_strip_gap=6.0, col_circle_gap=5.0, font_size=None)`
    - `pattern`: `"causal"|"block_sparse"|"sliding"|"full"` or 2D array of keys,
      `#RRGGBB`, or `[0.0, 1.0]` floats. `title_pos`: `"top"|"bottom"`.
14. `d.mini_sparkplot(id, x, y, w, h, kind="bar", values=None, colors=None, spans=None, title=None, x_label=None, y_label=None, stroke="#1F2937", fill="#FFFFFF", font_size=None)`
    - Inline scientific micro-plot: `kind` in `"bar"|"sigmoid"|"gaussian"|"decision_spans"|"waveform"`.
      `spans` accepts `{"label", "weight", "color"}` dicts or `(label, weight, color)` tuples;
      `waveform` accepts 1D or list-of-series `values`.
15. `d.mini_histogram(id, x, y, w, h, values, colors=None, axis_label="H", title=None, orientation="horizontal", threshold=None, stroke="#000000", fill="#FFFFFF", left_strips=None, font_size=None)`
    - Supports `orientation="horizontal"|"vertical"`, dashed `threshold` (`float`
      or `(val, label)`), and row-paired `left_strips`.
16. `d.node_chain(id, x, y, nodes, style="circles", capsule_bg=None, node_size=18, gap=14, show_arrows=True, row_label=None, end_icon=None, font_size=None)`
    - Trajectory rollout strip, masked error chain, or teacher-student chain.
      `nodes`: color strings or dicts (`color`/`fill`, `stroke`, `label`,
      `shape="circle"|"square"`, `scale`, `star=True`, `top_box=...`,
      `hatched=True`, `ghost=True`, `font_color`); `end_icon` mounts an icon ID.
17. `d.token_strip(id, x, y, colors, cell_w=18, cell_h=22, gap=4, ellipsis_after=None, label=None, vertical=False, dim_label=None, stroke=None, stroke_width=None, corner="auto", font_size=None, label_pos="top", hatched_indices=None, ghost_indices=None)`
    - `label_pos`: `"top"|"bottom"|"left"|"right"`. Supports 45-deg hatched
      cells (`hatched_indices`) and 48%-opacity dashed cells (`ghost_indices`).
18. `d.hatched_strip(id, x, y, n_cells, cell_w=16, cell_h=24, fill="#F4B183", stripe="#D96B27", stroke="#000000", stroke_width=1.4, label=None, label_pos="bottom", vertical=False, stripe_width=3.0, stripe_gap=6.5, font_size=None)`
    - Pure-polygon 45-deg diagonal hatching (zero `<clipPath>`). `fill` accepts
      `hatched_presets` keys (`"fused_orange"`, `"aligned_gold"`).
19. `d.colorbar(id, x, y, w=14, h=54, top_label="1", bottom_label="0", title=None, top_color="#000000", bottom_color="#FFFFFF", stroke="#000000", stroke_width=1.4, title_pos="left", font_size=None)`
20. `d.media_frame_slot(id, x, y, max_w, max_h, image_path=None, caption=None, placeholder_title=None, border_color=None, border_width=1.2)`
    - Aspect-locked Base64 PNG/JPEG/GIF/WEBP/SVG embed (or dashed placeholder).
21. `d.stacked_media(id, x, y, w, h, image_paths, offset=6, caption=None, border_color=None, border_width=1.5, direction="dr", placeholder_titles=None)`
    - Cascading frame stack; `direction`: `"dr"|"dl"|"ur"|"ul"`.

#### Flows, Braces, Buses & Compact Keys
22. `d.residual_skip(id, src, dst, op="add", side="left", offset=28, color=None, stroke_width=None, op_size=18, curved=False)`
    - Transformer/Anthropic residual bypass rail with split dot + circled
      operator (`op`: `"add"|"sub"|"mul"|"hadamard"|"concat"|"none"`, `side`:
      `"left"|"right"|"top"|"bottom"`).
23. `d.block_arrow(id, x, y, w, h, direction="right", fill="#E8EEF8", stroke="#7F99C2", stroke_width=1.2, label="", font_size=None)`
    - Soft-tinted or hollow macro stage transition block arrow (`direction`:
      `"right"|"left"|"down"|"up"`).
24. `d.curly_brace(id, x, y, w, h, side="left", label="", color="#1F2937", stroke_width=1.4, font_size=None, rotated=False)`
    - Smooth cubic-bezier mathematical curly brace (`side`: `"left"|"right"|"top"|"bottom"`).
25. `d.bracket_label(id, x, y, w, h, label, side="left", color="#000000", stroke_width=1.6, font_size=None, style="square", fill=None, bold=True, rotated=None)`
    - `side`: `"left"|"right"|"top"|"bottom"`; `style`: `"square"|"arrow_span"|"curly"`.
26. `d.bus_backbone_router(id, orientation, pos, span_start, span_end, targets, color=None, stroke_width=2.0, label=None, label_bg=None)`
    - `orientation`: `"horizontal"|"vertical"`; `targets`: `NodeRef` or
      `{"ref", "direction": "to"|"from"|"both", "label", "style": "solid"|"dashed", "label_offset": (dx, dy)}`.
27. `d.inline_key(id, items, x, y, orientation="vertical", font_size=13, gap=None, item_height=26, icon_size=20, bold=True, color=None)`
    - Borderless compact symbol key (`orientation`: `"vertical"|"horizontal"`).
      `items`: `(icon_or_badge_or_role, label)` tuples or dicts (`type` in
      `"icon"|"symbol"|"strip"|"circles"|"hatched"|"arrow"|"box"`). Never use as
      an arrow legend.
28. `d.legend_bar(id, items, x, y, w=None, h=34, dashed=True, borderless=False)`
    - Compact horizontal symbol key (`<= 6-8%` height; prefer `inline_key`).

### Icons, Transparent Arrows, Layout Helpers & Export
- `d.icon(id, name, x, y, size=22, color=None)` — embeds one of 100 built-in borderless/pure-ink/brand SVGs.
- `d.svg_inline(id, svg_markup, x, y, w=24, h=None, color=None)` — Tier-2 inline SVG.
- `d.arrow(id, src, dst, label="", style="solid", exit=None, entry=None, waypoints=None, curved=False, color=None, stroke_width=None, bidirectional=False, label_offset=None, label_bg=None, label_pos=0.0, font_size=None, font_color=None, font_bold=False, end_arrow="blockThin", start_arrow=None, end_size=6, dash_pattern=None)`
  - `src`/`dst`: `NodeRef`, cell ID `str`, or `(x, y)` tuple. `style`:
    `"solid"|"dashed"|"dotted"|"bold"`. `color` also resolves profile
    `semantic_arrows`. `label_bg=None` emits `labelBackgroundColor=none` with
    automatic perpendicular offset (`(0, -10)` horizontal, `(12, 0)` vertical).
- `d.raw_cell(id, value="", style="", x=None, y=None, w=None, h=None, parent="1", vertex=True, edge=False, source=None, target=None, points=None)`
- `d.fit_zone(zone_ref, child_refs, pad_x=20, pad_bottom=18, header_h=40) -> NodeRef`
- `d.align_row(refs, y=None, gap=20)` / `d.align_col(refs, x=None, gap=16)`
- `d.auto_spread_ports()` (called automatically inside `to_xml()`/`save()`).
- `d.to_xml() -> str` / `d.save(path) -> Path` (sanitizes, validates, atomic write).

---

## 2. Genuine `Times New Roman` Math (`math_label`)

```python
math_label(expr, font_family="Times New Roman", color=None, size=None, display=False) -> str
```

Wraps deterministic HTML math inside `<font face="Times New Roman">` so CLI,
Chrome, and PDF exports never drop formulas: `\mathbf`, `\boldsymbol`/`\bm`,
`\mathscr`/`\mathcal` (`ℒ`), `\mathbb` (`ℝ`), `\mathrm`/`\text`/`\operatorname`,
`\mathit`, `\bar`/`\overline`, `\hat`, `\tilde`, `\dot`, `\ddot`, `\vec`,
`\sqrt`, `\dfrac` (or `\frac` with `display=True` for stacked fractions),
upright operators (`\min`, `\max`, `\argmin`, `\argmax`, `\exp`, `\log`,
`\softmax`, `\sigmoid`, `\concat`, `\mean`, `\var`, `\diag`), Greek `\alpha..\Omega`,
`\oplus`, `\otimes`, `\odot`, `\circledast`, `\nabla`, `\sum`, `\prod`, `\in`,
`\top`, `\leq`, `\geq`, `\times`, `\cdot`, `^{...}`, `_{...}`.

---

## 3. CLI Toolchain

- **Render & Ultra-HD Publication Export**:
  - `python scripts/render_drawio.py input.drawio [--out preview.png] [--pdf out.pdf] [--svg out.svg] [--publish] [--scale 3] [--border 16] [--engine auto|cli|chrome] [--tiles auto|0|2|3] [--libavoid] [--json]`
  - Default `--scale` is **`3.0`** (3x ultra-HD retina PNG; use `--scale 2` for rapid drafts or `--scale 4` for 4K/poster crispness). Pass **`--publish`** to export the full publication bundle (ultra-HD PNG + cropped lossless vector PDF + standalone vector SVG) in one command.
- **Inspect & Surgical Patch**:
  - `python scripts/patch_drawio.py diagram.drawio --inspect [--json]`
  - `python scripts/patch_drawio.py diagram.drawio --ops ops.json [--out out.drawio] [--json]`
  - Atomic write, untouched cells stay byte-identical; `op` in `update_value`,
    `update_geo`, `update_style`, `set_waypoints`, `add_cell`, `delete_cell`.
- **Sanitize / Sync / Preview**:
  - `python scripts/sanitize_drawio.py file.drawio [--in-place] [--json]` (also auto-injects missing `html=1;` on HTML-formatted labels and exposes `count_embedded_svg_text(xml)`).
  - `python scripts/sync_skill.py [--skill-dir PATH] [--force] [--json]`
  - `python scripts/preview_drawio.py input.drawio [--web] [--host 127.0.0.1] [--port 8765] [--out preview.html] [--no-open]`

---

## 4. 10-Line Raw `.drawio` XML Escape Hatch

For tiny `<= 10`-box drafts or direct XML edits:
1. Wrap cells in `<mxfile><diagram name="Page-1"><mxGraphModel pageWidth="1480" pageHeight="740" background="#FFFFFF"><root>...</root></mxGraphModel></diagram></mxfile>`.
2. Begin `<root>` with `<mxCell id="0"/><mxCell id="1" parent="0"/>`.
3. Place `zone_panel` and borderless `backing_slab` cells earlier in `<root>` so foreground nodes render on top; keep every `id` unique.
4. Vertex: `<mxCell id="n1" value="Encoder" style="rounded=1;absoluteArcSize=1;arcSize=8;whiteSpace=wrap;html=1;fillColor=#DCEBF8;strokeColor=#2D3748;strokeWidth=1.1;fontFamily=Times New Roman;fontSize=14;fontColor=#111827;" vertex="1" parent="1"><mxGeometry x="60" y="80" width="160" height="54" as="geometry"/></mxCell>`.
5. Transparent offset edge: `<mxCell id="e1" value="z" style="edgeStyle=orthogonalEdgeStyle;html=1;exitX=1;exitY=0.5;entryX=0;entryY=0.5;labelBackgroundColor=none;strokeColor=#1F2937;strokeWidth=1.2;endArrow=blockThin;endFill=1;" edge="1" parent="1" source="n1" target="n2"><mxGeometry relative="1" as="geometry"><mxPoint y="-10" as="offset"/></mxGeometry></mxCell>`.
6. Add waypoints via `<Array as="points"><mxPoint x="320" y="140"/></Array>` inside edge `<mxGeometry>`.
7. Escape `&` as `&amp;` and `<`/`>` inside `value="..."`; keep `html=1;whiteSpace=wrap;`.
8. Never set harsh `shadow=1`, opaque `#FFFFFF` edge-label cutouts, or dangling `source`/`target`/`parent` IDs.
9. Embed custom SVGs via `shape=image;image=data:image/svg+xml,<url-encoded-svg>;` (never unencoded `#`).
10. Run `python scripts/render_drawio.py <file>.drawio` to auto-heal and inspect.
