# Draw.io Kit API, CLI Toolchain & Raw XML Escape Hatch

All scripts in `scripts/` use Python 3.8+ standard library only (zero pip
dependencies) and emit 100% standard, natively editable `.drawio` XML. Every
signature below matches `scripts/drawio_kit.py` AST verbatim.

---

## 1. `scripts/drawio_kit.py` Core API

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path("skills/drawio-diagram-builder/scripts")))
from drawio_kit import Diagram, math_label

d = Diagram(width=1560, height=760, profile="vivid_academic")
z = d.zone_panel("z_enc", "(a) Vision Encoder", 32, 32, 480, 280, variant="neutral")
slab = d.backing_slab("s_cool", 48, 84, 440, 196, color="cool", radius=16)
b1 = d.box("b_vit", f"ViT Backbone<br/>{math_label(r'\mathbb{R}^{B \times N \times D}')}",
           64, 112, 184, 60, role="neutral", corner="apple", badge="frozen")
b2 = d.trapezoid_codec("b_proj", "Down Proj", b1.right + 48, b1.y, 156, 60,
                       direction="down", role="primary", badge="trainable")
d.fit_zone(z, [slab, b1, b2])
d.arrow("e1", b1, b2, label=math_label(r"\mathbf{Z}_v"))  # transparent offset label
d.inline_key("k1", [("frozen", "Frozen"), ("trainable", "Tunable")], 1340, 680)
d.save("architecture.drawio")
```

### Constructor, Profiles, Roles & `NodeRef`
- `Diagram(width=1480, height=740, profile="vivid_academic", page_name="Page-1", grid_size=8)`
- **`CANONICAL_PROFILES`** (5 zero-AI-taste profiles): `vivid_academic`,
  `classic_serif_sharp`, `editorial_warm`, `clean_modern`, `crisp_systems`.
- **`LEGACY_PROFILE_ALIASES`** (6 backward-compatible aliases registered in
  `PROFILES`): `ccf_precision -> vivid_academic`,
  `editorial_pipeline -> editorial_warm`, `swiss_math -> classic_serif_sharp`,
  `morandi_contrast -> clean_modern`, `embodied_hybrid -> clean_modern`,
  `modern_systems -> crisp_systems`.
- **Roles & Backing Slabs**: Pass any profile role name (`primary`, `secondary`,
  `accent`, `success`, `neutral`, `danger`, `purple`, `zone`, `zone_warm`,
  `zone_cool`, `zone_green`, `card`, `code`, plus profile-specific roles like
  `warm_pill`, `cool_pill`, `beige_pill`, `lime`, `lemon`, `baseline`,
  `hist_bar`, `primary_hi`, `orchid`, `cream`) or any `#RRGGBB` hex. Look up
  via `d.role_style(role) -> {"fill", "stroke", "font"}` and
  `d.backing_color(color) -> "#RRGGBB"`.
- **`NodeRef(id, x, y, w, h, meta={})`**: Returned by every primitive.
  Read-only properties: `.right`, `.bottom`, `.cx`, `.cy`. Useful `.meta` keys:
  `strip_box` (`token_strip`/`hatched_strip`), `grid_box` (`attention_mask_grid`),
  `bar_box` (`colorbar`), `box` (`mini_histogram`), `col_x` & `stage_y` (`swimlane_band`).

### 19 Composite Primitives (All Return `NodeRef`)

1. `d.backing_slab(id, x, y, w, h, color="neutral", radius=14, opacity=100, label="", label_color=None, font_size=None)`
   - Borderless (`strokeColor=none`) ultra-pale rounded grouping slab; auto-sinks
     to `_layer=1` (strictly above `zone_panel` `_layer=0` and behind all
     foreground nodes `_layer=2`). `color` accepts profile `backing_colors` keys
     (`warm`, `cool`, `green`, `neutral`, `pink`, `blue`, `amber`, `lavender`,
     `mint`, `rose`, etc.), role names, or `#RRGGBB`.
2. `d.zone_panel(id, title, x, y, w, h, variant="neutral", dashed=True, section_tag=None, title_pos="top_left", title_underline=False, title_on_border=False, dash_pattern=None, stroke_width=None, fill=None, stroke=None, font_color=None, font_size=None, corner="auto")`
   - `variant`: `"neutral"|"warm"|"cool"|"green"` or any role; `title_pos`:
     `"top_left"|"top_center"|"top_right"|"bottom_left"|"bottom_center"`.
     Supports underlined headers (`title_underline=True`), border-break floating
     headers (`title_on_border=True`), and `corner="auto"|"sharp"|"apple"`.
3. `d.box(id, label, x, y, w, h, role="primary", rounded=None, font_size=None, bold=True, icon=None, badge=None, step_num=None, dashed=False, align="center", corner="auto", badge_pos="tr", badge_size=None, icon_color=None, fill=None, stroke=None, font_color=None, stroke_width=None, dash_pattern=None, valign="middle")`
   - `corner`: `"auto"` (follows profile `corner_mode`), `"sharp"` (`rounded=0`),
     `"apple"` (`absoluteArcSize=1;arcSize=16..18`), or `"pill"` (`arcSize=50`
     semicircular capsule).
   - **Tight Box-to-Text Sizing**: Pick `w` and `h` tightly around the label so
     text fills `65-85%` of width and `55-75%` of height (`8-14px` horizontal,
     `6-10px` vertical padding); avoid oversized boxes around tiny labels.
   - `badge`: `"frozen"|"trainable"|"tunable"|"locked"|"stop_grad"` or any icon
     ID — **direct-mounted full-color SVG with zero white-circle cage**;
     `badge_pos`: `"tr"|"tl"|"br"|"bl"|"ml"|"mr"|"tc"|"bc"|"outer_tr"|"outer_tl"`.
     `step_num`: `1..9` circled numeral (top-left).
4. `d.token_strip(id, x, y, colors, cell_w=18, cell_h=22, gap=4, ellipsis_after=None, label=None, vertical=False, dim_label=None, stroke=None, stroke_width=None, corner="auto", font_size=None, label_pos="top")`
   - `label_pos`: `"top"|"bottom"|"left"|"right"`.
5. `d.trapezoid_codec(id, label, x, y, w, h, direction="down", role="primary", badge=None, badge_pos="tr", badge_size=None, font_size=None, bold=True, fill=None, stroke=None, font_color=None, stroke_width=None, taper=0.18, rounded=False)`
   - `direction`: `"down"` (wide top), `"up"` (wide bottom), `"right"`, `"left"`.
     Auto-insets direct-mounted badges along slanted trapezoid edges.
6. `d.zoom_callout_cone(id, src_ref, dst_zone_ref, side="right", color="#64748B", magnifier=True, magnifier_size=28, stroke_width=1.4)`
   - `side`: `"right"|"left"|"bottom"|"top"`. Direct-mounts brass `magnifier-zoom`.
7. `d.stacked_layers(id, label, x, y, w, h, count=3, role="primary", repeat_tag="×N", offset=6, corner="auto", font_size=None)`
8. `d.attention_mask_grid(id, x, y, rows, cols, pattern="causal", cell_size=16, palette=None, row_labels=None, col_labels=None, title=None, col_circles=None, row_strips=None, grid_stroke=None, grid_stroke_width=1.2, title_pos="top", cell_w=None, cell_h=None, row_strip_w=None, row_strip_gap=6.0, col_circle_gap=5.0, font_size=None)`
   - `pattern`: `"causal"|"block_sparse"|"sliding"|"full"` or 2D array of palette
     keys, `#RRGGBB` hex strings, or float grayscale values in `[0.0, 1.0]`.
     Supports top `col_circles`, left `row_strips`, and `title_pos="top"|"bottom"`.
9. `d.hatched_strip(id, x, y, n_cells, cell_w=16, cell_h=24, fill="#F4B183", stripe="#D96B27", stroke="#000000", stroke_width=1.4, label=None, label_pos="bottom", vertical=False, stripe_width=3.0, stripe_gap=6.5, font_size=None)`
   - Multi-cell strip with pure-polygon 45-deg diagonal hatching (zero
     `<clipPath>`, artifact-free in CLI/Chrome/PDF). `fill` also accepts profile
     `hatched_presets` keys (`"fused_orange"`, `"aligned_gold"`).
10. `d.colorbar(id, x, y, w=14, h=54, top_label="1", bottom_label="0", title=None, top_color="#000000", bottom_color="#FFFFFF", stroke="#000000", stroke_width=1.4, title_pos="left", font_size=None)`
    - Crisp black-framed vertical gradient bar with numeric ticks and `title_pos="left"|"top"|"bottom"`.
11. `d.mini_histogram(id, x, y, w, h, values, colors=None, axis_label="H", title=None, orientation="horizontal", threshold=None, stroke="#000000", fill="#FFFFFF", left_strips=None, font_size=None)`
    - Embedded horizontal or vertical histogram with `Times New Roman` axis
      symbol, optional crimson dashed `threshold` (`float` or `(val, label)`),
      and optional color-coded `left_strips` paired to rows.
12. `d.stacked_media(id, x, y, w, h, image_paths, offset=6, caption=None, border_color=None, border_width=1.5, direction="dr", placeholder_titles=None)`
    - Cascading stack of aspect-locked real PNG/JPEG/SVG frames (or clean
      placeholder frames when `None`); `direction`: `"dr"|"dl"|"ur"|"ul"`.
13. `d.bracket_label(id, x, y, w, h, label, side="left", color="#000000", stroke_width=1.6, font_size=None, style="square", fill=None, bold=True, rotated=None)`
    - `side`: `"left"|"right"|"top"|"bottom"`; `style`: `"square"`,
      `"arrow_span"` (shaded span band + arrow + tick delimiters), or `"curly"`.
14. `d.inline_key(id, items, x, y, orientation="vertical", font_size=13, gap=None, item_height=26, icon_size=20, bold=True, color=None)`
    - Borderless, background-free minimalist symbol/icon key (preferred over
      boxed legends). `orientation`: `"vertical"|"horizontal"`. `items` accept
      `(icon_or_badge_or_role, label)` tuples or dicts with `type` in
      `"icon"|"symbol"|"strip"|"circles"|"hatched"|"arrow"|"box"`.
15. `d.evidence_card(id, title, lines, x, y, w, h, role="code", mono=True, font_size=None, dashed=False, corner="auto")`
    - `lines`: strings (auto-highlights `[Tag]`, JSON keys, `Key:`, `PASS`/`FAIL`)
      or `(prefix, body, color)` tuples.
16. `d.legend_bar(id, items, x, y, w=None, h=34, dashed=True, borderless=False)`
    - Horizontal compact strip (`borderless=True` drops outer frame; prefer
      `inline_key` for modern zero-AI-taste diagrams).
17. `d.swimlane_band(id, columns, stages, x, y, w, h)`
    - `columns`/`stages`: strings or `{"label", "role", "ratio"}` dicts.
18. `d.media_frame_slot(id, x, y, max_w, max_h, image_path=None, caption=None, placeholder_title=None, border_color=None, border_width=1.2)`
    - Locks native PNG/JPEG/GIF/WEBP/SVG aspect ratio and embeds self-contained
      Base64; renders a dashed placeholder when `image_path=None`.
19. `d.bus_backbone_router(id, orientation, pos, span_start, span_end, targets, color=None, stroke_width=2.0, label=None, label_bg=None)`
    - `orientation`: `"horizontal"|"vertical"`; `label_bg=None` defaults to
      transparent `"none"` with offset stub labels. `targets`: `NodeRef` or
      `{"ref", "direction": "to"|"from"|"both", "label", "style": "solid"|"dashed", "label_offset": (dx, dy)}`.

### Icons, Transparent Arrows, Layout Helpers & Export
- `d.icon(id, name, x, y, size=22, color=None)` — embeds `assets/icons/<name>.svg`.
  Preserves native duotone colors when `color=None`; selectively tints
  `data-tint="fill"|"stroke"` elements when `color="#RRGGBB"` is passed.
- `d.svg_inline(id, svg_markup, x, y, w=24, h=None, color=None)` — Tier-2 custom SVG.
- `d.arrow(id, src, dst, label="", style="solid", exit=None, entry=None, waypoints=None, curved=False, color=None, stroke_width=None, bidirectional=False, label_offset=None, label_bg=None, label_pos=0.0, font_size=None, font_color=None, font_bold=False, end_arrow="blockThin", start_arrow=None, end_size=6, dash_pattern=None)`
  - `src`/`dst`: `NodeRef`, cell ID `str`, or explicit `(x, y)` point tuple.
  - `style`: `"solid"|"dashed"|"dotted"|"bold"`; `color` also resolves profile
    `semantic_arrows` keys (e.g., `"coarse"`, `"fine"`, `"innovation"`, `"control"`).
  - **Transparent Offset Labels & Clean Corridors**: `label_bg=None` emits
    `labelBackgroundColor=none` and auto-offsets `(0, -10)` above horizontal
    edges or `(12, 0)` beside vertical edges (override with `label_offset=(dx, dy)`
    or `label_pos` in `[-1, 1]`). Use explicit `exit`/`entry` ports and
    `waypoints` for cross-panel skips or feedback loops so no shaft crosses
    titles/labels and every arrowhead strictly matches real dataflow direction.
- `d.raw_cell(id, value="", style="", x=None, y=None, w=None, h=None, parent="1", vertex=True, edge=False, source=None, target=None, points=None)`
- `d.fit_zone(zone_ref, child_refs, pad_x=20, pad_bottom=18, header_h=40) -> NodeRef`
- `d.align_row(refs, y=None, gap=20)` / `d.align_col(refs, x=None, gap=16)`
- `d.auto_spread_ports()` (runs automatically in `to_xml()`/`save()`).
- `d.to_xml() -> str` / `d.save(path) -> Path` (sanitizes, validates, writes atomically).

---

## 2. Genuine `Times New Roman` Math (`math_label`)

```python
math_label(expr, font_family="Times New Roman", color=None, size=None, display=False) -> str
```

Wraps deterministic HTML math inside `<font face="Times New Roman">` so offline
CLI/Chrome/PDF exports never drop or clip formulas regardless of node body font:
- **Font styling**: `\mathbf` (upright bold vectors), `\boldsymbol`/`\bm`
  (bold-italic tensors), `\mathscr`/`\mathcal` (full Unicode script A-Z, e.g.,
  `ℒ`), `\mathbb` (blackboard bold A-Z, e.g., `ℝ`), `\mathrm`/`\text`/`\operatorname`,
  `\mathit`.
- **Accents & fractions**: `\bar`/`\overline` (CSS overline), `\hat`
  (precomposed where available), `\tilde`, `\dot`, `\ddot`, `\vec`, `\sqrt`,
  `\dfrac` (or `\frac` with `display=True`) for true stacked horizontal-bar
  fractions.
- **Operators & symbols**: Upright `\min`, `\max`, `\arg`, `\argmin`, `\argmax`,
  `\exp`, `\log`, `\softmax`, `\sigmoid`, `\concat`, `\mean`, `\var`, `\diag`;
  Greek `\alpha..\Omega`; `\oplus`, `\otimes`, `\odot`, `\circledast`, `\nabla`,
  `\sum`, `\prod`, `\in`, `\top`, `\leq`, `\geq`, `\times`, `\cdot`, `^{...}`, `_{...}`.

---

## 3. CLI Toolchain

- **Render & Export**:
  `python scripts/render_drawio.py input.drawio [--out preview.png] [--pdf out.pdf] [--svg out.svg] [--scale 2] [--border 16] [--engine auto|cli|chrome] [--tiles auto|0|2|3] [--libavoid] [--json]`
- **Inspect & Surgical Patch**:
  - `python scripts/patch_drawio.py diagram.drawio --inspect [--json]`
  - `python scripts/patch_drawio.py diagram.drawio --ops ops.json [--out out.drawio] [--json]`
  - Atomic write, untouched cells stay byte-identical, rejects dangling refs.
    Supported `op`: `update_value`, `update_geo`, `update_style`,
    `set_waypoints`, `add_cell`, `delete_cell`.
- **Sanitize / Sync / Preview**:
  - `python scripts/sanitize_drawio.py file.drawio [--in-place] [--json]`
  - `python scripts/sync_skill.py [--skill-dir PATH] [--force] [--json]`
  - `python scripts/preview_drawio.py input.drawio [--web] [--host 127.0.0.1] [--port 8765] [--out preview.html] [--no-open]`

---

## 4. 10-Line Raw `.drawio` XML Escape Hatch

For tiny `<= 10`-box drafts or direct XML edits:
1. Wrap cells in `<mxfile><diagram name="Page-1"><mxGraphModel pageWidth="1480" pageHeight="740" background="#FFFFFF"><root>...</root></mxGraphModel></diagram></mxfile>`.
2. Always begin `<root>` with `<mxCell id="0"/><mxCell id="1" parent="0"/>`.
3. Place `zone_panel` and borderless `backing_slab` cells earlier in `<root>` so foreground nodes render on top; keep every `id` unique.
4. Vertex: `<mxCell id="n1" value="Encoder" style="rounded=1;absoluteArcSize=1;arcSize=16;whiteSpace=wrap;html=1;fillColor=#7FBAFF;strokeColor=#000000;strokeWidth=1.8;fontFamily=Arial;fontSize=14;fontStyle=1;fontColor=#000000;" vertex="1" parent="1"><mxGeometry x="60" y="80" width="160" height="56" as="geometry"/></mxCell>`.
5. Transparent offset edge: `<mxCell id="e1" value="z" style="edgeStyle=orthogonalEdgeStyle;html=1;exitX=1;exitY=0.5;entryX=0;entryY=0.5;labelBackgroundColor=none;strokeColor=#000000;strokeWidth=1.8;endArrow=blockThin;endFill=1;" edge="1" parent="1" source="n1" target="n2"><mxGeometry relative="1" as="geometry"><mxPoint y="-10" as="offset"/></mxGeometry></mxCell>`.
6. Add waypoints via `<Array as="points"><mxPoint x="320" y="140"/></Array>` inside edge `<mxGeometry>`.
7. Escape `&` as `&amp;` and `<`/`>` inside `value="..."`; keep `html=1;whiteSpace=wrap;`.
8. Never set `shadow=1`, white edge-label stickers (`labelBackgroundColor=#FFFFFF`), or dangling `source`/`target`/`parent` IDs.
9. Embed custom SVGs via `shape=image;image=data:image/svg+xml,<url-encoded-svg>;` (never unencoded `#`).
10. Run `python scripts/render_drawio.py <file>.drawio` to auto-heal and visually inspect.
