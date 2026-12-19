# Divergent Component-Level Visual Design Vocabulary

Never reduce a paper's modules to monotonous identical rectangles with text
labels! Every scientific concept can be visually encoded in **multiple distinct
publication-grade ways**. Use this playbook during Step 1 (Design Blueprint)
and Step 2 (Authoring) to think divergently, match visual form to scientific
meaning, and achieve **Show-Never-Label ultra-high visual density (`< 35%`
plain boxes)** across every diagram.

---

## 1. Inputs, Multi-Modal Streams & Datasets

| Visual Encoding Option | When It Shines | Vault Exemplar | Craft Recipe (`drawio_kit` / Vector) |
| :--- | :--- | :---: | :--- |
| **Cascading Real Photo / Frame Stack** | Video clips, multi-view robotics, RGB+IR pairs | `#01,#06,#24` | `stacked_media` (`aspect=fixed`), color-coded RGB vs. thermal-IR frames |
| **Pure-White Pose / Action Sequence** | Humanoid retargeting, embodied rollouts | `#07` | Studio cutouts seamlessly blended on `#FFFFFF` with translucent text pill |
| **Task Progression Chevrons + Crops** | Continual learning, curriculum streams | `#04,#08` | `chevron_step` headers paired with aligned thumbnail crops |
| **45-Deg Diagonally Hatched Data Pools** | Pretraining/SFT/RL corpora, filtered buckets | `#05,#08,#10` | `hatched_strip` or clipped SVG diagonal polygon fills (zero `<clipPath>`) |
| **Concrete Code / Prompt Evidence Cards** | Agentic coding, LLM verification, reasoning | `#02` | `evidence_card` with monospace repo snippets, assertions & test traces |
| **2.5D Stacked Multi-Head Token Capsules** | Token streams, hidden states, KV sequences | `#14` | Layered rounded capsules holding discrete circles + ellipsis dots |

---

## 2. Encoders, Decoders, Backbones & Projections

| Visual Encoding Option | When It Shines | Vault Exemplar | Craft Recipe |
| :--- | :--- | :---: | :--- |
| **Tapered Trapezoid Codec** | Down/up projection, encoder/decoder bottlenecks | `#01,#06,#08` | `trapezoid_codec` (encode narrowing right/down, decode widening) |
| **Low-Rank Bowtie Adapter (`A | B`)** | LoRA, rank-`r` shift estimation, dual adapters | `#04,#08` | `bowtie_adapter` with explicit `(d x r)` / `(r x d)` bottleneck gap |
| **Isometric 3D Feature Prisms** | CNN/ViT spatial feature pyramids, 3D vision | `#19,#20` | `tensor_cuboid(shape="prism")` showing depth & channel compression |
| **Vertical Macro Stack + Sunlit Micro Zooms** | Foundation models, hybrid MoE/SSM backbones | `#16,#18` | Tall monochrome macro tower + straight diagonal rays into amber zoom cards |
| **Open-Canvas 3-Column Backbone + Zooms** | Neural codecs, graph-state architectures | `#12` | Pure `#FFFFFF` split by vertical dashed `divider_line`s + stacked fractions |
| **Cross-Layer Residual Bus + Ghost Experts** | Hyper-connections, sparse MoE routing | `#16` | Parallel burgundy highway + `ghost=True` faded inactive experts |

---

## 3. Attention, Routing, Selection & Matching

| Visual Encoding Option | When It Shines | Vault Exemplar | Craft Recipe |
| :--- | :--- | :---: | :--- |
| **Grayscale / Heat Matrix + Colorbar** | Similarity, causal mask, prompt alignment | `#10,#14` | `attention_mask_grid` (`0px` sharp) + vertical `colorbar` (`1 -> 0`) |
| **Thresholded Score Bar Histogram + Binary Mask** | Top-`k` KV page routing, pruning, confidence gates | `#14,#03` | Inline 8-12 bar SVG + dashed red threshold `tau_k` + `[1|0|1|...]` mask strip |
| **Bipartite Query-to-Token Aggregation Graph** | Cross-attention, query-driven pooling, OT | `#06,#11` | Top query squares wired to active/pruned bottom token squares |
| **Rotary Phase Attention Arcs** | Temporal RoPE alignment, multi-frame attention | `#06` | Curved arcs spanning `t-1`, `t`, `t+1` real frames or token pills |
| **Voronoi Dashed Cluster Partition** | MoE local routing, k-means prototype assignment | `#04,#08` | Colored polygonal regions split by dashed bisectors + pentagon centroids |
| **Explicit Switch / Selector Gate** | Online consolidation, branch routing | `#04` | `switch-gate` pure-ink operator switching dual trajectories |

---

## 4. Sequences, Trajectories & Unrolled Dynamics

| Visual Encoding Option | When It Shines | Vault Exemplar | Craft Recipe |
| :--- | :--- | :---: | :--- |
| **On-Policy Pass/Fail Trajectory Dot-Chains** | Agentic RL groups, salient error selection | `#03` | `node_chain(style="circles")` with pass/fail icons + star error markers |
| **Interleaved State-Action Memory Strip** | Offline trajectories `(s_0, a_0, s_1, a_1...)` | `#07` | Contiguous `0px` sharp alternating olive/blue state-action cells |
| **Unrolled Temporal Track + Parabolic Recurrence Ribbons** | Sim2Real RL, RNN/SSM unrolling, delta-action | `#07` | 4-column unrolled bars + soft translucent `#E5E7EB` parabolic arcs |
| **Continuous Multi-Channel Signal Waveforms** | Time-series forecasting, audio, transient optics | `#01,#15,#22` | `mini_sparkplot(kind="waveform")` or stacked transient decay curves |

---

## 5. Distributions, Uncertainty, Manifolds & Optimization

| Visual Encoding Option | When It Shines | Vault Exemplar | Craft Recipe |
| :--- | :--- | :---: | :--- |
| **Paired Student vs. Teacher Probability Histograms** | Distillation, KL divergence, policy alignment | `#03` | Twin mini bar-charts per action token (`a_1..a_4`) in contrasting hues |
| **Inline Sigmoid / Length-Bonus Curve** | Gating, efficiency rewards, calibration | `#03,#14` | `mini_sparkplot(kind="sigmoid")` with crisp axis & inflection marker |
| **Dirichlet Simplex & 3D Uncertainty Cube** | Evidential learning, multi-way uncertainty | `#11` | Isometric tetrahedron / 3x3x3 partitioned cube + scatter quadrants |
| **Radial Probability Clouds + Velocity Parallelograms** | Diffusion, rectified flow, ODE vs. FlowEdit | `#23` | Soft radial Gaussian blobs + curved ODE arrows + vector-difference vectors |

---

## 6. Memory, Caching, Hardware & Distributed Systems (Open Sculptural Silicon)

Express hardware physically and spatially on open white or whisper-light washes
rather than trapping subsystems inside header-bar boxes or oversized clipart:

| Visual Encoding Option | When It Shines | Vault Exemplar | Craft Recipe |
| :--- | :--- | :---: | :--- |
| **Heat-Gradient Bandwidth Pyramid + Latency Bars** | GPU memory walls, RMEM/SMEM/L2/HBM specs | `#26,#27` | Open-canvas clip-proof 4-tier pyramid (gold->coral->rose) + matching cycle-latency bars |
| **Linear-vs-XOR Bank-Swizzle Latin Square** | Shared-memory bank conflicts, tensor tiling | `#27` | Side-by-side 4x4 grids comparing conflicting column vs. conflict-free `col xor row` permutation |
| **4-Track Async Warp-Group Gantt Pipeline** | Producer-consumer overlap, TMA/MMA/SFU hiding | `#27` | Horizontal `WG0`-`WG3` swim-tracks with staggered bars + curved dashed `mbarrier` handoffs |
| **Fanned 3D Isometric Bank Blades & Tensor Slabs** | Multi-bank SRAM (`B0..B7`), HBM3e, packed INT4 weights | `#25,#27` | Standing 3D silicon slices over a swizzle bus rail + tilted striped 3D matrix slabs (zero outer box) |
| **Open Crossbar Lattice, VLIW Ribbon & MAC Tree** | CXL switches, VLIW dispatch, SIMD reduction, SFU | `#25` | Bare 4x4 wire lattice + crosspoints, segmented bit-field ribbon, center-to-center `x/+` tree + open L-axis curve |
| **Physical DRAM Silicon Dies + Sunlit Bank Zoom** | ISCA/ASPLOS CXL/PIM accelerators, near-memory | `#25` | Open 4-BG DRAM arrays on 3D sand substrate + dashed zoom into sunlit-cream 16-wide SIMD micro-circuit |
| **Tricolor Dash-Dot Swimlanes + Stacked KV Pools** | OSDI/SOSP/MLSys disaggregated LLM serving | `#21` | Horizontal Prefill / KV / Decode dash-dot lanes + `0px` GPU/CPU/SSD stacks & SLO brackets |

---

## 7. Graphs, Trees & Architecture Search

| Visual Encoding Option | When It Shines | Vault Exemplar | Craft Recipe |
| :--- | :--- | :---: | :--- |
| **Colored Community Graphs + Braided Helix** | Graph disentanglement, invariant features | `#13` | Node-edge clusters in distinct pastel tints + intertwined variant/invariant lanes |
| **Weight-Share SuperNet + Curriculum DAGs** | Neural Architecture Search, progressive pruning | `#13` | Multi-layer operator mesh with straight diagonal edges + 3-stage timeline |
| **Evolving Similarity Graphs + 2D Coding Trees** | Structural entropy, hierarchical clustering | `#19` | 3-step graph coarsening paired with matching tree collapse below |
| **Dual-Stream Typed-Wire Neural Circuits** | Mechanistic interpretability, read/write heads | `#17` | Strict semantic wire colors (black vector, violet matrix, blue write, red read) |

---

## 8. Surfaces, Backings & Stage Framing Variety (Anti-Monotony Menu)

Mix surfaces intentionally — **NEVER trap every figure in identical gray dashed boxes**:
1. **Pure Open `#FFFFFF` + Vertical Dashed Dividers** (`#04,#07,#12,#23`): Maximum scholarly clarity for multi-column anatomy or theoretical comparisons.
2. **Borderless Pale Architectural Slabs (`strokeColor=none`)** (`#01,#09,#13,#14,#15`): Whisper-quiet cool-gray or ice-blue grouping with zero cage clutter.
3. **Jewel-Toned Solid Pill Caps or Slate Metallic Caps** (`#03,#06`): Crisp high-contrast visual anchors separating sequential training/inference stages.
4. **Warm Radial Focal Glow + 45-Deg Hatched Pools** (`#05`): Luminous centerpiece directing immediate eye flow toward the core data asset.
5. **Sunlit-Amber Crimson-Dashed Micro Zoom Panels** (`#18`): Dramatic monochrome-vs-warm contrast spotlighting internal layer innovations.
6. **Matte Cool-Gray Ground + Borderless White Bento Cards** (`#24`): Modern CVPR/CoRL showcase framing ideal for real 3D/robotic imagery.
7. **Full-Height Vertical Pastel Washes** (`#20`): Soft column gradients tracking multi-view inputs into 3D reconstruction.
8. **Strict `0px` Deep-Navy `#172B51` Hardware Frames & Tricolor Dash-Dot Swimlanes** (`#21,#25,#27`): Authoritative computer-architecture & MLSys clarity.

---

## 9. Zooms, Callouts, Equations, Media & Compact Keys

- **Multi-Scale Zoom Links**: Choose among translucent slate trapezoidal wedges (`#06,#07`), dashed frustum cones (`#01`), circular optical zoom lenses (`#24`), crisp straight diagonal callout rays (`#18,#22`), or sunlit-cream dashed micro-circuit insets (`#25`).
- **Hero Equations**: Always render in genuine `Times New Roman` (`math_label()`), scaling primary objectives & loss strips prominently larger (`16-22px`) than inline variable tags (`13-15px`), with exact stacked fractions, overlines, and subscripts (`#03,#10,#17,#22`).
- **Authentic Physical Media**: For optical boxes, 3D scenes, human/robot poses, or photo-editing strips (`#06,#07,#22,#23,#24`), embed aspect-locked real photos or studio renders (`aspect=fixed`) — NEVER cartoon SVG gradient fakes.
- **Keys & Corner Badges**: Never draw arrow legends; allow compact `< 8%` borderless symbol keys (`#04,#08,#14`) or explicit multi-bus hardware keys (`#17,#25,#27`), and mount borderless status icons (`trainable-flame`, `frozen-snowflake`, `locked-padlock`, `salient-star`) directly without white cages.

---

## 10. Signature Micro-Craft & Intuitive Visual Devices (Deep Study of All 27 Exemplars)

Great figures feel alive because they combine **structural rhythm devices** with
**intuitive visual storytelling** rather than uniform rectangles and arrows.
Inspect the full-resolution exemplar files (`assets/exemplars/*.jpg`) via
`read_file` to internalize these signature moves and remix them freely:

| Craft Device | Exemplars | Why It Elevates Taste & Intuitive Clarity |
| :--- | :---: | :--- |
| **Rotated Vertical Zone Labels & Curly Grouping Braces `{`** | `#03,#05,#13,#21` | Replaces heavy nested sub-boxes (`Trajectories Collection`, SLO constraint brackets, branching refinement brackets, auxiliary input braces) with airy editorial rhythm. |
| **Triple-Chevron Progress Marks `>>>` & Sweeping Curved Transition Arrows** | `#03,#05` | Signals stage transitions and state-to-trajectory handoffs dramatically more vividly than plain thin black arrows. |
| **State-Machine Trajectory Chains + Error Stars -> Skill Docs** | `#03` | Turns abstract credit assignment (`a_0 -> a_1 -> a_2 -> ...`) into an immediately legible visual narrative with highlighted error nodes dropping down to extracted skill artifacts (`S_2, S_5`). |
| **Twin Student/Teacher Token Probability Histograms** | `#03` | Places discrete token chips (`a_1..a_4`) directly above contrasting mini probability bar charts so KL/distillation alignment needs zero prose explanation. |
| **Warm Radial Glow Halo + 45-Deg Diagonally Hatched Data Pools** | `#05,#08,#10` | Creates an unmistakable luminous focal centerpiece while visually separating raw, deduplicated, pretraining, and alignment corpora by hatch angle and color. |
| **Translucent Parabolic Temporal Recurrence Ribbons + Golden Reward Arrows** | `#07` | Communicates multi-step rollout recursion and policy reward signals cleanly over open `#FFFFFF` space without cluttering step boxes. |
| **Swiss-Sharp 6x6 Matrices + Colorbar + Column Projections + Horizontal Histograms** | `#10` | Packs dense linear algebra (base matrix, difference matrix, column-wise max, cumulative score bars, hatched prompt fusion, inline derivations) into razor-sharp `0px` perfection. |
| **3D Dirichlet Simplices, 3D Uncertainty Cubes, Scatter Quadrants & OT Dustbin** | `#11` | Shows multi-axis epistemic/aleatoric uncertainty, belief fusion, and optimal-transport token matching purely through rich geometric & mathematical diagrams. |
| **Multi-Channel Waveforms, Ghost Experts & Semantic-Colored Circuit Buses** | `#15,#16,#17` | Encodes time-series patching, sparse expert activation (faded ghosts vs. vivid active experts), and mechanistic read/write intervention paths with instant visual clarity. |
| **Monochrome Macro Tower -> Sunlit-Amber Crimson-Dashed Micro Zoom Panels** | `#18` | Pairs clean black-and-white global backbone legibility with warm high-salience internal layer spotlights linked by straight diagonal rays. |
| **Morandi 3D Prisms + Evolving Similarity Graphs + 2D Coding Trees** | `#19` | Traces 3D tensor compression through parallel restoration paths into coarsening graphs and matching hierarchical coding trees without boxed-card clutter. |
| **Open Gaussian Manifold Clouds + Curved ODE Paths + Velocity Parallelograms + Real Strips** | `#23` | The pinnacle of intuitive visual semantics: explains ODE inversion vs. FlowEdit purely via translucent radial manifolds, curved trajectories, tangent vector differences, and aligned real photo strips — ZERO text boxes. |
| **Sculptural 3D Silicon Blades, Heat-Gradient Pyramids & Linear-vs-XOR Latin Squares** | `#25,#27` | Replaces hardware box-walls and giant hollow clipart with fanned 3D SRAM blades, 3D packed INT4 prisms, warm-to-cool memory speed pyramids, side-by-side bank-conflict grids, 4-track Gantt timelines, and sunlit zoomed single-bank circuits. |
