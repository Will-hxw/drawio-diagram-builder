<div align="center">

<img src="./assets/brand/logo.svg" width="116" alt="drawio-diagram-builder Logo" />

<h1>drawio-diagram-builder</h1>

<p><strong>顶会级精密审美，原生可编辑矢量。</strong></p>

<p>
面向 2026 前沿编程 Agent（GPT-5/6、Claude Opus、Gemini）的零依赖、彻底零 AI 味 CCF-A 科研绘图 Skill。<br />
一分钟内将论文、代码库、真实实验素材与参考图转化为 100% 原生可编辑 <code>.drawio</code>、高清 2&times; <code>.png</code> 与 LaTeX 单页裁边矢量 <code>.pdf</code>。
</p>

<p>
  <a href="#快速开始">快速开始</a> &middot;
  <a href="#顶会实战画廊">顶会画廊</a> &middot;
  <a href="#系统架构">系统架构</a> &middot;
  <a href="#实证量化对比">实证对比</a> &middot;
  <a href="#顶会视觉预设">视觉预设</a> &middot;
  <a href="#静默同步与隐私保障">静默更新</a> &middot;
  <a href="#参与贡献">参与贡献</a>
</p>

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-0969da?style=flat-square" alt="MIT License" /></a>
  <a href="./CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.0.0-2563eb?style=flat-square" alt="Version 1.0.0" /></a>
  <a href="./tests/test_suite.py"><img src="https://img.shields.io/badge/tests-22%2F22%20passing-16a34a?style=flat-square" alt="Tests 22/22 Passing" /></a>
  <img src="https://img.shields.io/badge/Python-%3E%3D3.8%20zero--deps-334155?style=flat-square" alt="Python >=3.8 zero-deps" />
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-334155?style=flat-square" alt="Windows | macOS | Linux" />
  <img src="https://img.shields.io/badge/Agents-Codex%20%C2%B7%20Claude%20Code%20%C2%B7%20Antigravity%20%C2%B7%20Cursor-4f46e5?style=flat-square" alt="Supported Agents" />
</p>

<p><a href="./README.md">English</a> | <strong>简体中文</strong></p>

</div>

---

## 为什么选择 `drawio-diagram-builder`？

即便面对 2026 年最前沿的大模型，绘制一张可直接投稿 NeurIPS、CVPR、ICLR、ICML、OSDI 或 RSS 的方法架构图，依然常年踩中四大顽疾：

- **一眼穿帮的 Tailwind「AI 味」**：普通大模型千篇一律输出灰蒙蒙的 Slate（`#64748B`）细描边、全图 Inter 字体、平庸的 `8px` 糖果浅色框、遮挡箭头的白底贴纸标签、被关在白圆圈里的僵硬图标，以及浪费 15% 高度的臃肿虚线图例框。
- **裸写 XML 极易二维漂移**：语言模型心算像素极易导致方框重叠、斜箭头穿框，缩印至双栏论文后字迹模糊难辨。
- **端到端生图模型完全不可编辑**：截稿前只要错了一个公式下标或指反一条箭头，纯位图只能整张重抽或手动 PS 涂改，根本无法精准修改。
- **旧式重规则 Skill 陷入官僚死循环**：近 3 万 Token 的臃肿指令与误报频发的启发式静态几何脚本，会把一张 20 框小图拖入 60 分钟以上的无休止重试。

`drawio-diagram-builder v1.0` 以 **「零 AI 味参数化矢量引擎 + 1.3 秒零依赖离线双轨渲染 + 7 维像素 Critic 与外科手术级修补」** 彻底破局——全套工具仅依赖 Python 3.8+ 标准库，直接产出 100% 原生 diagrams.net `.drawio` 矢量文件，既有一眼惊艳的顶会印刷级质感，又保留截稿前随时拖拽修改每一个矩阵格、公式与箭头的完全自由。

<div align="center">
  <img src="./assets/showcase/comparison_before_after.png" width="100%" alt="前后效果对比：Raw LLM Tailwind AI Slop vs. drawio-diagram-builder v1.0 vivid_academic" />
  <p><em>同一套 Multimodal RAG Agent 架构：左为普通大模型直出 / 泛灰 Tailwind AI 味痛点，右为 <code>drawio-diagram-builder v1.0</code> <code>vivid_academic</code> 零 AI 味精工产出（<strong>5.00 / 5.0</strong> Critic PASS：纯黑 <code>#000000</code> 锐利骨架、无框淡彩分区衬板、真 <code>Times New Roman</code> 公式、无白圈多色调图标与 100% 透明偏移边标签）。</em></p>
</div>

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>零 AI 味参数化矢量引擎（<code>drawio_kit.py</code>）</h3>
      基于 8px 栅格、<code>NodeRef</code> 相对锚点、<code>fit_zone</code> 自动贴合与多边自动端口分流；内置 <strong>5 套彻底去 AI 味视觉预设</strong>（<code>vivid_academic</code>、<code>classic_serif_sharp</code>、<code>editorial_warm</code>、<code>clean_modern</code>、<code>crisp_systems</code>）、<strong>19 个顶会级复合原语</strong>（<code>backing_slab</code>、<code>hatched_strip</code>、<code>colorbar</code>、<code>mini_histogram</code>、<code>stacked_media</code>、<code>bracket_label</code>、<code>inline_key</code>、<code>trapezoid_codec</code> 等）、<strong>50 枚多色调 24&times;24 学术 SVG 图标</strong>（无白圈直贴）、真 <code>Times New Roman</code> HTML <code>math_label()</code> 与 100% 透明偏移边标签。
    </td>
    <td width="50%" valign="top">
      <h3>1.3 秒零依赖离线双轨渲染 + 单页裁边 PDF</h3>
      自动探测本地 <code>draw.io</code> Desktop CLI（支持 Windows 注册表 / macOS / Linux，内置 <code>--libavoid</code> 版本护栏），无桌面端时 <code>1.3s</code> 无缝降级为系统无头 Chrome/Edge + 本地缓存 <code>viewer-static.min.js</code>。一次直出 2&times; 纯画布 PNG、<strong>1 页精准裁边 LaTeX 矢量 PDF</strong>、独立 SVG 与 15% 重叠超宽高清切片（<code>--tiles auto</code>），<strong>100% 离线</strong>。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>7 维像素 Critic 与外科手术级 <code>patch_drawio.py</code></h3>
      彻底清零启发式几何 Linter 误报与虚假缺陷配额。针对全图与原生分辨率切片开展 7 维反 AI 味顶会审校（复刻场景启用双图逐区 <strong>Exact Replica Diff</strong>），随后通过 <code>patch_drawio.py</code> 按 <code>cell_id</code> 执行字节级保真局部修补，严格封顶 <strong>&le;2 轮</strong>。
    </td>
    <td width="50%" valign="top">
      <h3>人机协同写作闭环与 0.2ms 静默失败开放同步</h3>
      贴合真实论文写作三阶段：<strong>v1 初稿 &rarr; v2 局部精准修补 &rarr; draw.io Desktop 终稿微调</strong>；同时诚实路由统计图表至 Matplotlib、形式化交换图至 Typst/TikZ。内置 <code>0.2ms</code> 暖缓存 ETag 自动同步（<code>sync_skill.py</code>），永不阻塞工作流且自动保护本地开发 git 仓库。
    </td>
  </tr>
</table>

---

## 顶会实战画廊

以下 5 张博物馆级作品横跨 **5 种截然不同的顶会视觉语言，彻底告别千图一面的 AI 味**。全部作品均由 `drawio-diagram-builder v1.0` 端到端生成，同步导出 2&times; 高清 PNG 与 1 页裁边 LaTeX 矢量 PDF，并通过独立美术总监 7 维像素 Critic 终审（**4.95–5.00 / 5.0 PASS**）。点击任意 `.drawio` 源文件即可在 draw.io 中原生打开并自由编辑每一个模块、矩阵单元、公式与箭头。

### 第一部分 · 顶会金标准图 100% 原生可编辑复刻（3 张金标准）

#### Gold #1 · 粗细粒度跨模态适配器（CCF-Adapter） — `vivid_academic` · **5.00 / 5.0**
> **244 个原生可编辑图元**（`3145×2157`）· 粗体 `Arial` 标题 + 真 `Times New Roman` 公式（$\bar{\mathbf{v}}_i^{coar}, \mathscr{L}_{fine}, \mathscr{L}_{coarse}$）· 胶囊 `pill`（`50%`）与大圆角 `Apple`（`16px`）几何分化 · 无框淡彩分区衬板 `backing_slab` · 纯黑 `#000000` `1.8px` 锐利描边 · 叠层视频帧 `stacked_media` · 铜色放大镜锥 `zoom_callout_cone` · 对称升降维梯形 `trapezoid_codec` · 无白圈高彩 ❄️/🔥 直贴徽标 · 极简无框 `inline_key`。
> 可编辑源文件：[`examples/gold_1_ccf_adapter.drawio`](./examples/gold_1_ccf_adapter.drawio)

<img src="./assets/showcase/gold_1_ccf_adapter.png" width="100%" alt="Gold #1 CCF-Adapter 100% 原生可编辑复刻（vivid_academic）" />

#### Gold #2 · 冷启动 SFT 与多目标强化学习流水线 — `editorial_warm` · **4.95 / 5.0**
> **117 个原生可编辑图元**（`3240×1392`）· 温暖叙事编辑风 `Comic Sans MS` + `Times New Roman` 数学符号（$\mathrm{RM}\ r_1\dots r_5$）· 下划线阶段主标题（`Stage 1: Cold-start SFT` 与 `Stage 2: Multi-objective RL`）· 绯红 `#B5150B` 重点强调 · 真实语法高亮 Prompt / Instruction / JSON / 候选标题 `evidence_card` · 多色调 `llm-spark`、`doc-search`、`book-bulb` 微图标。
> 可编辑源文件：[`examples/gold_2_rl_pipeline.drawio`](./examples/gold_2_rl_pipeline.drawio)

<img src="./assets/showcase/gold_2_rl_pipeline.png" width="100%" alt="Gold #2 两阶段 SFT 与多目标 RL 流水线复刻（editorial_warm）" />

#### Gold #3 · 持续学习可复用知识挖掘与提示对齐 — `classic_serif_sharp` · **5.00 / 5.0**
> **599 个原生可编辑图元**（`3584×2159`）· 严格 `0px sharp` 直角几何 · 全图 100% `Times New Roman` 学术排印（含真横线叠式 `\dfrac` 分式与花体算子 $\Psi_{\mathcal{M}}, \Psi_{\mathcal{L}}, \mathcal{M}_t$）· 4 组灰度相似度/差分/分配/记忆矩阵（`attention_mask_grid`）· 黑框渐变 `colorbar` · 内嵌水平直方图 `mini_histogram` · 纯多边形 45&deg; 斜纹融合提示条 `hatched_strip` · 域时间轴跨度括号 `bracket_label`。
> 可编辑源文件：[`examples/gold_3_knowledge_mining.drawio`](./examples/gold_3_knowledge_mining.drawio)

<img src="./assets/showcase/gold_3_knowledge_mining.png" width="100%" alt="Gold #3 599 图元持续学习知识挖掘原生复刻（classic_serif_sharp）" />

### 第二部分 · 跨领域 CCF-A 原创标杆（2 张跨学科旗舰）

#### B2 · 双频具身智能 VLA（矢量骨架 + 真实机器人图像混合图） — `clean_modern` · **4.98 / 5.0**
> **167 个原生可编辑图元**（`3250×1690`）· 2 Hz 慢速自回归 VLM 规划器 + 50 Hz 快速 DiT 流匹配动作专家 · 左侧通过 `media_frame_slot` 锁死原始纵横比自包含 Base64 内嵌 **3 张真实机器人视角与 3D 点云轨迹图** · 无框柔彩 `backing_slab` 分区 · 真 `Times New Roman` 流匹配目标 $\mathscr{L}_{\mathrm{FM}}$ · 无白圈 `rob-*` 具身图标 · 实时控制遥测卡与右上角极简无框 `inline_key`。
> 可编辑源文件：[`examples/b2_embodied_vla_hybrid.drawio`](./examples/b2_embodied_vla_hybrid.drawio)

<img src="./assets/showcase/b2_embodied_vla_hybrid.png" width="100%" alt="B2 双频具身智能 VLA 混合架构图（clean_modern）" />

#### B3 · 预填充-解码分离推理系统与 RDMA 分层 KV 架构 — `crisp_systems` · **5.00 / 5.0**
> **137 个原生可编辑图元**（`3368×1662`）· 高对比纯白底板 + 银灰基线模块 + 标志性 `#C0E7B8` 信号绿零拷贝 RDMA 创新路径 · `§3.1–§3.5` 章节锚点与 `①–⑤` 生命周期编号 · 主机侧 PCIe Gen5/CXL 分层 KV 共享总线（`bus_backbone_router`）· 内嵌矢量延迟柱状图 `mini_histogram` 与零拷贝描述符卡 · **全部 19 条连线 100% 透明偏移标签**（彻底杜绝白底遮挡箭头与边框）。
> 可编辑源文件：[`examples/b3_mlsys_distributed.drawio`](./examples/b3_mlsys_distributed.drawio)

<img src="./assets/showcase/b3_mlsys_distributed.png" width="100%" alt="B3 预填充-解码分离推理系统架构图（crisp_systems）" />

---

## 系统架构

*自举验证（Dogfooding）：下图 100% 由 `drawio-diagram-builder v1.0` 自身生成（`clean_modern` · **4.95 / 5.0** Critic PASS · 102 个可编辑图元）。*
可编辑源文件：[`examples/skill_architecture.drawio`](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder v1.0 端到端系统架构图" />

---

## 实证量化对比

### 旧版 v0.4 vs. v1.0 彻底重构实测

以下全部指标均直接采集自当前磁盘仓库与自动化回归套件：

| 对比维度 | 旧版 Legacy v0.4 | `v1.0` 彻底重构 | 提升幅度 |
| :--- | :---: | :---: | :---: |
| 主 `SKILL.md` 上下文预算 | `~5,908 tok` | **`~1.6k tok`**（`155 行`） | **-73%** |
| Skill 全部 Markdown 总量 | `~29,232 tok` | **`~7.9k tok`**（`5 文件`，`755 行`，按需披露） | **-73%** |
| 静态预检假阳性误报 | `396 FAIL` | **`0`**（仅检查确定性 XML 结构不变量） | **彻底清零** |
| 视觉预设与学术图标体系 | 泛灰浅色 / 网页图标 | **`5` 套零 AI 味预设（+6 旧别名）· `50` 枚多色调 SVG** | **彻底去 AI 味** |
| 渲染链路与单次耗时 | `embed.diagrams.net` HTTP 403 / `25s` 超时 | **`1.3s–2.3s` 100% 离线直出**（CLI / Chrome + PDF + 切片） | **提速 ~12&times;** |
| 暖缓存静默同步开销 | 无 | **`0.2 ms`** 失败开放 ETag（自动保护本地 git 仓库） | **零阻塞无感** |
| 20 框论文图端到端耗时 | `>60 min` 死循环 *（Issue #2）* | **`<45s`**（&le;2 轮 `patch_drawio.py` 局部修补） | **提速 >80&times;** |
| 自动化测试套件 | 失效 | **`22 / 22 PASS`**（Ubuntu / Windows / macOS CI） | **100% 全绿** |
| 运行时外部依赖 | Node / Playwright / 云端 iframe | **`0 pip / 0 Node / 0 GPU`**（纯 Python 3.8+ 标准库） | **零摩擦开箱** |

### 横向开源生态对比矩阵

| 方案 | 原生可编辑矢量 | 零 AI 味顶会视觉语法 | 100% 参考图复刻 | 实拍/3D 混合嵌图 | 1–2s 离线视觉闭环 | LaTeX 单页裁边 PDF | 零重型依赖 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`drawio-diagram-builder v1.0`** | **支持（`.drawio`）** | **内置 5 套零 AI 预设** | **支持（双图逐区 Diff）** | **支持（锁纵横比）** | **支持（CLI / Chrome）** | **支持（纯矢量）** | **纯 Python 标准库** |
| 前沿模型裸写 XML | 部分（易漂移） | 无（典型 Tailwind AI 味） | 还原度低 | 手动 | 无 | 无 | 是 |
| `next-ai-draw-io` | 支持（Web/桌面） | 通用图表 | 手动 | 手动 | 依赖人工交互 | 手动导出 | 否（Next.js/Electron） |
| `jgraph/drawio-mcp` | 支持（`libavoid`/ELK） | 通用图表 | 手动 | 手动 | 无内置审美 Critic | CLI 导出 | 部分（MCP/Node） |
| `PaperBanana` / Nano Banana | 否（不可编辑位图） | 栅格颜值高 | 仅位图 | 融死于位图 | 云端多轮 VLM | 仅位图 | 依赖云端 API |
| `AutoFigure-Edit` / `Edit-Banana` | 逆向重建 SVG | 较强 | 部分 | SAM3 抠图 | 重型多阶段链路 | 部分 | 否（GPU/SAM3/CUDA） |
| 代码生成 PPTX | 连线避障弱 | 偏向幻灯片 | 还原度低 | 支持 | LibreOffice（4–8s） | 易字宽漂移 | 否（LibreOffice/Poppler） |

---

## 顶会视觉预设

基于 **3 张顶会金标准图与 10 张 2025–2026 S 级 CCF-A 精选论文图** 的像素级定量测量标定（完整色值与法则见 [`ccfa-visual-grammar.md`](./skills/drawio-diagram-builder/references/ccfa-visual-grammar.md)）。5 套标准零 AI 味预设全部强制采用纯黑/深墨锐利骨架（`1.4–1.8px`）、双极色彩分离（无框极浅 `backing_slab` + 高清主功能块）、真 `Times New Roman` 数学公式（`math_label()`）、无白圈直贴多色调图标与 100% 透明偏移边标签：

| 标准预设 ID | 标杆论文 DNA | 正文 / 公式字体 | 圆角几何 | 墨色与线宽 | 无框衬板与高彩核心色板 | 适用学科与场景 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`vivid_academic`** | Gold #1 CCF-Adapter、CronusVLA、ReCast | `Arial`（粗体）/ `Times New Roman` | `apple`（`16px`）+ `pill`（`50%`） | `1.8px` `#000000` | 无框 `#FFEFE9`、`#E6F0FA`、`#E4F1DB` + 高彩 `#7FBAFF`、`#F29B9E`、`#FFECC1`、`#BCDBA6` | 旗舰 CV、多模态总览、适配器与模块放大解剖 |
| **`classic_serif_sharp`** | Gold #3 知识挖掘、Metis Fig. 2 | `Times New Roman` / `Times New Roman` | `sharp`（`0px` 纯直角） | `1.5px` `#000000` | `#F8F8F8`、`#EEF4FB`、`#FDF6EE` + `#BED7EF`、`#FFC025`、`#F87903`、`#65A33F` + 45&deg; 斜纹 | 理论算法、持续学习、提示挖掘、矩阵推导图 |
| **`editorial_warm`** | Gold #2 手绘风 RL、VideoSearcher | `Comic Sans MS` / `Times New Roman` | `apple`（`16px`）+ `pill`（`50%`） | `1.6px` 语义彩边；`#7F7F7F` 连线 | `#FEFBF6`、`#EBF2FC`、`#EEF7E8` + `#EBF5FE`/`#4C72A0`、`#FBE1D4`/`#C09C89`、`#B5150B` 绯红 | LLM Agent、RLHF/RLVR 流水线、数据合成与 RAG 轨迹 |
| **`clean_modern`** | Z-Image、RayZer、MinerU2.5、EponaX | `Helvetica, Arial` / `Times New Roman` | `apple`（`18px`）+ `pill`（`50%`） | `1.4px` `#19212D` | `#F3F7FC`、`#F6FFFB`、`#FAF6FF`、`#FFF7F2` + `#83CAEB`、`#FFD0D7`、`#8ED973`、`#F3B183` | 扩散模型、世界模型、3D/4D 视觉、具身 VLA 与范式对比 |
| **`crisp_systems`** | DeepSeek-V3.2 Fig. 2、OSDI/SOSP MLSys | `Arial, Helvetica` / `Times New Roman` | `sharp`（`4px` 工业微倒角） | `1.6px` `#000000` | 70%+ `#FFFFFF` 白底 + `#F1F2F1` + `#CFD2D5` 基线 + `#C0E7B8` 信号绿创新路径与 `#2D75B6` 控制流 | MLSys 推理、KV-Cache 与稀疏算子、分布式与硬件栈 |

> **向后兼容旧别名（6 个）**：沿用早期名称的脚本会在 `drawio_kit.py` 中自动无缝映射，零破坏性升级：
> `ccf_precision` &rarr; `vivid_academic` &middot; `swiss_math` &rarr; `classic_serif_sharp` &middot; `editorial_pipeline` &rarr; `editorial_warm` &middot; `morandi_contrast` / `embodied_hybrid` &rarr; `clean_modern` &middot; `modern_systems` &rarr; `crisp_systems`。

---

## 快速开始

### 1. 一键安装

```bash
npx skills add Will-hxw/drawio-diagram-builder
```

或按你使用的 Agent 平台手动安装：

| Agent 平台 | 安装方式 / 目录 |
| :--- | :--- |
| **OpenAI Codex** | 运行 `npx skills add Will-hxw/drawio-diagram-builder`（自动识别 `agents/openai.yaml` 与 `SKILL.md`） |
| **Claude Code** | 将 `skills/drawio-diagram-builder/` 复制到 `~/.claude/skills/drawio-diagram-builder/` |
| **Antigravity** | 将 `skills/drawio-diagram-builder/` 复制到 `~/.agents/skills/drawio-diagram-builder/` |
| **Cursor / 其他** | 克隆仓库并将 `skills/drawio-diagram-builder/SKILL.md` 引入工作区 Skill 目录 |

> **环境要求**：Python 3.8+（零 `pip install` 依赖）。本机装有 **draw.io Desktop** *或* **Google Chrome / Microsoft Edge / Chromium** 任意其一即可完成 100% 离线渲染。

### 2. 三种高频实战 Prompt

- **场景一 · 100% 原生复刻顶会参考图（双图逐区 Diff 模式）**：
  > *「请把 `ref_method.png` 100% 复刻为原生可编辑 `.drawio` 文件。严格还原它的 HEX 配色、字体家族、直角/胶囊圆角、灰度矩阵、`Times New Roman` 公式与箭头路由——不要额外添加参考图里没有的徽章或底部图例框——并与原图逐区对照验收。」*
- **场景二 · 论文源码 + 本地实拍 / 3D 实验素材（矢量与实拍混合模式）**：
  > *「基于 `method.tex` 用 `clean_modern` 风格绘制一张双栏 RSS VLA 框架图，左侧按原始比例自包含嵌入 `./frames/rgb_3p.png`、`./frames/wrist.png` 和 `./frames/pcd.png`，用真 `Times New Roman` 排版流匹配损失，交付 `.drawio`、2&times; `.png` 与 1 页裁边 `.pdf`。」*
- **场景三 · 真实论文人机协同（v1 初稿 &rarr; v2 局部修补 &rarr; draw.io Desktop 终调）**：
  > *「先用 `crisp_systems` 画出我们分布式 KV 架构的 `v1` 图；我看完 PNG 反馈后，只用 `patch_drawio.py` 修改 RDMA 带宽标签并新增一条 Flash 卸载支路（不要动其他模块坐标，`v2`），最后在 draw.io Desktop 里打开方便我做截稿前微调。」*

### 3. 手把手实操验收与核心 CLI 工具链

克隆本仓库，一行命令完成全部 22 项零依赖出厂验收（覆盖 5 预设 + 6 别名、50 图标、`Times New Roman` 公式、透明偏移边标签、19 原语、字节级局部修补、离线双轨渲染、0.2ms 同步及全部 6 份 `.drawio` 示例）：

```bash
git clone https://github.com/Will-hxw/drawio-diagram-builder.git
cd drawio-diagram-builder

# 运行全部 22 项零依赖测试（断言 22 / 22 PASS，无任何本地脏文件残留）
python -B tests/test_suite.py -v
```

常用单文件 CLI 工具链速查：

```bash
# 渲染 2x 纯画布 PNG + 超宽高清切片（>1800px）+ 1 页裁边 LaTeX 矢量 PDF
python skills/drawio-diagram-builder/scripts/render_drawio.py examples/gold_1_ccf_adapter.drawio --out preview.png --pdf preview.pdf --tiles auto

# 查看紧凑 cell ID 清单并执行字节级保真局部修补（未涉及图元字节级零改动）
python skills/drawio-diagram-builder/scripts/patch_drawio.py figure.drawio --inspect
python skills/drawio-diagram-builder/scripts/patch_drawio.py figure.drawio --ops patch_ops.json

# 独立运行零假阳性 XML 自动修复与结构不变量校验
python skills/drawio-diagram-builder/scripts/sanitize_drawio.py figure.drawio --in-place

# 在本地 draw.io Desktop 打开交互微调（或加 --web 启动 Origin 校验本地浏览器预览）
python skills/drawio-diagram-builder/scripts/preview_drawio.py examples/gold_3_knowledge_mining.drawio
```

---

## 静默同步与隐私保障

- **零阻塞后台同步（`sync_skill.py`）**：基于轻量 `skill-meta.json` 与条件 `ETag` 缓存（成功冷却 `6h`，离线退避 `2h`）。暖缓存路径仅耗时 **`0.2 ms`**，离线/网络异常静默失败开放（恒返回 `exit 0`、零 `stderr` 噪音），更新过程采用 `os.replace()` 原子替换。
- **开发仓库安全护栏**：自动探测 git 仓库；只要工作区存在未提交修改或不在 `main` 分支，立即返回 `skipped_dev_repo`，绝不覆盖你的本地开发代码。
- **一键静音关闭**：设置 `DRAWIO_SKILL_NO_AUTO_UPDATE=1` 即可完全停用（在 `CI=true` 或 `GITHUB_ACTIONS=true` 环境下自动静音）。
- **100% 本地离线渲染与科研隐私**：从 `.drawio` XML 生成、清洗、2&times; PNG / 1 页矢量 PDF 导出到本地交互预览全部在你的本机离线完成——**尚未投稿的论文方法图、公式与实验照片绝不上传任何第三方云端服务**。

---

## 仓库目录结构

```text
drawio-diagram-builder/
├── .github/workflows/ci.yml                 # 三平台自动化 CI（Ubuntu / Windows / macOS，Python 3.9 & 3.12）
├── .gitignore                               # 忽略本地缓存、临时产物与私有研究语料
├── assets/
│   ├── brand/logo.svg                       # 定制几何矢量品牌徽标（128x128 viewBox）
│   └── showcase/                            # 7 张终审通过的 2x 展示图
│       ├── comparison_before_after.png      # 普通大模型 AI 味 vs. vivid_academic 降维对比（5.00/5）
│       ├── gold_1_ccf_adapter.png           # Gold #1 CCF-Adapter 复刻 — vivid_academic（5.00/5）
│       ├── gold_2_rl_pipeline.png           # Gold #2 SFT+RL 流水线复刻 — editorial_warm（4.95/5）
│       ├── gold_3_knowledge_mining.png      # Gold #3 知识挖掘 599 图元复刻 — classic_serif_sharp（5.00/5）
│       ├── b2_embodied_vla_hybrid.png       # B2 具身 VLA 混合实拍图 — clean_modern（4.98/5）
│       ├── b3_mlsys_distributed.png         # B3 分布式推理系统架构 — crisp_systems（5.00/5）
│       └── architecture.png                 # Skill v1.0 自举系统架构图 — clean_modern（4.95/5）
├── examples/                                # 6 份 100% 原生可编辑 .drawio 展示源文件
│   ├── gold_1_ccf_adapter.drawio            # 244 个可编辑 mxCell
│   ├── gold_2_rl_pipeline.drawio            # 117 个可编辑 mxCell
│   ├── gold_3_knowledge_mining.drawio       # 599 个可编辑 mxCell
│   ├── b2_embodied_vla_hybrid.drawio        # 167 个可编辑 mxCell（含 3 张 Base64 锁纵横比实拍/3D 帧）
│   ├── b3_mlsys_distributed.drawio          # 137 个可编辑 mxCell（100% 透明偏移边标签）
│   └── skill_architecture.drawio            # 102 个可编辑 mxCell
├── skills/drawio-diagram-builder/
│   ├── SKILL.md                             # 155 行（~1.6k tok）核心工作流与渐进披露入口
│   ├── VERSION                              # 1.0.0
│   ├── skill-meta.json                      # 静默自动同步轻量发布清单
│   ├── agents/openai.yaml                   # OpenAI Codex Skill 标准元数据
│   ├── assets/icons/                        # 50 枚多色调 24x24 学术 SVG 图标（28.5 KB）+ manifest.json
│   ├── references/
│   │   ├── ccfa-visual-grammar.md           # 7 条零 AI 味铁律 + 5 套标准顶会视觉预设
│   │   ├── drawio-kit-api.md                # 精准 Python/CLI API（19 原语、TNR 公式）+ 10 行原生 XML
│   │   ├── intake-and-assets.md             # v1->v2->Desktop 协作流 + 50 图标 ID 表 + 三级素材协议
│   │   └── visual-critic-harness.md         # 7 维反 AI 味 Critic 协议 + 双图逐区复刻核查
│   └── scripts/
│       ├── drawio_kit.py                    # 参数化矢量引擎（5 预设 + 6 别名、19 原语、TNR math_label）
│       ├── render_drawio.py                 # 双轨离线渲染器（本地 CLI / 1.3s Chrome + PDF + 切片）
│       ├── patch_drawio.py                  # 按 ID 字节级保真局部修补引擎（6 种原子操作）
│       ├── sanitize_drawio.py               # 零假阳性 XML 自动修复与结构不变量校验
│       ├── sync_skill.py                    # 失败开放 0.2ms 暖缓存 ETag 后台静默同步
│       └── preview_drawio.py                # 本地桌面端 / Origin 校验本地浏览器预览助手
├── tests/test_suite.py                      # 22 项纯标准库零依赖 unittest 自动化测试套件
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── README_zh.md
```

---

## 参与贡献

欢迎提交 PR 贡献新的多色调 `24×24` 学术微图标、垂类零 AI 味视觉预设、跨领域可编辑 `.drawio` 示例或渲染器优化！请先阅读 [CONTRIBUTING.md](./CONTRIBUTING.md)，并在提交前运行零依赖测试套件确认全部 22 项通过：

```bash
python -B tests/test_suite.py -v
```

完整 `v1.0.0` 重构日志与 Issue #2 根治详情请参阅 [CHANGELOG.md](./CHANGELOG.md)。

---

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源。Copyright &copy; 2026 HuaXW.
