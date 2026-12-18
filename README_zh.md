<div align="center">

<img src="./assets/brand/logo.svg" width="112" alt="drawio-diagram-builder Logo" />

<h1>drawio-diagram-builder</h1>

<p><strong>顶会级精密审美，原生可编辑矢量。</strong></p>

<p>
面向 CCF-A 科研论文配图的专业绘图 Skill，助力 GPT、Claude 与 Gemini 摆脱廉价 AI 模板味。<br />
直接生成可自由拖拽编辑的原生 <code>.drawio</code> 源文件、高清预览图与可直接插进 LaTeX 的裁边矢量 PDF。
</p>

<p>
  <a href="#快速开始">快速开始</a> &middot;
  <a href="#为什么选择-drawio-diagram-builder">为什么选择它</a> &middot;
  <a href="#作品展示">作品展示</a> &middot;
  <a href="#工作流程">工作流程</a> &middot;
  <a href="#参与贡献">参与贡献</a>
</p>

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-0969da?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Agents-Codex%20%7C%20Claude%20Code%20%7C%20Antigravity%20%7C%20Cursor-4f46e5?style=flat-square" alt="Agents: Codex | Claude Code | Antigravity | Cursor" />
  <img src="https://img.shields.io/badge/Python-%3E%3D3.8-334155?style=flat-square" alt="Python >=3.8" />
  <a href="https://github.com/Will-hxw/drawio-diagram-builder/actions/workflows/ci.yml"><img src="https://github.com/Will-hxw/drawio-diagram-builder/actions/workflows/ci.yml/badge.svg" alt="CI Status" /></a>
</p>

<p><a href="./README.md">English</a> | <strong>简体中文</strong></p>

</div>

---

## 快速开始

### 方式一 · 命令行一键安装

```bash
npx skills add Will-hxw/drawio-diagram-builder
```

### 方式二 · 直接发一句话给 AI 安装

复制下面这段话发给 Codex、Claude Code、Antigravity 或 Cursor 即可完成安装：

```text
请从 https://github.com/Will-hxw/drawio-diagram-builder 为我安装 drawio-diagram-builder Skill，方便后续直接生成可编辑的 .drawio 科研论文配图。
```

**环境要求**：需要 `Python 3.8+`，以及本机已安装的 **draw.io Desktop** 或 **Chrome / Edge** 浏览器（用于本地可视化预览渲染）。

### 实用提示词示例

- **从论文或思路画框架图**：
  > *「请读一下 `method.tex`，帮我画一张双栏方法总览图，展示视觉编码器、跨模态融合模块和训练目标，输出可编辑的 `.drawio`、高清预览 PNG 和可直接插进 LaTeX 的裁边矢量 PDF。」*
- **带真实实验图片画具身 / 视觉混合图**：
  > *「根据我们的具身智能方案画一张双频控制架构图，左侧按原始比例自然嵌入 `./frames/third_person.png`、`./frames/wrist.png` 和 `./frames/pointcloud.png` 三张真实观测图。」*
- **参考已有顶会论文图风格绘图**：
  > *「请参考 `reference_paper_fig2.png` 的配色质感、字体层次和紧凑版面节奏，把我们的三阶段对齐训练流程画成原生可编辑的 `.drawio` 图。」*
- **定向微调某个局部细节**：
  > *「保持 `overview.drawio` 里其他模块位置不变，只修改底部损失函数标签、给解码器补一条残差连线，然后重新导出预览图和矢量 PDF。」*

---

## 为什么选择 `drawio-diagram-builder`

写 NeurIPS、CVPR、ICLR、ICML、OSDI 或 RSS 论文时，配图往往让人陷入两难：让普通大模型直接出图，通常色彩发灰、字小框空、线条杂乱，带着一眼就能看出的廉价 AI 模板味；用端到端生图模型虽然初看热闹，却完全没法改字挪框，截稿前只要改一个符号下标或调整一条箭头，就只能推倒重抽。

科研作者真正需要的，是**一眼顶会质感、且截稿前随时能用鼠标拖拽微调并导出高清矢量 PDF 进论文**的配图。`drawio-diagram-builder` 正是为此而生——让 AI 输出结构严谨、紧致明快、原生可编辑的 `.drawio` 矢量图，把专业审美和可控自由同时交还给作者。

<img src="./assets/showcase/comparison_before_after.png" width="100%" alt="普通大模型直出图与 drawio-diagram-builder 生成效果的前后对比" />

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>顶会级质感，告别 AI 模板味</h3>
      以真实顶会高清范例校准视觉审美，采用高对比亮丽配色、恰到好处的圆角与直角、严谨清晰的数学排版与紧致有序的版面密度，彻底告别千篇一律的发灰淡彩框。
    </td>
    <td width="50%" valign="top">
      <h3>原生可编辑矢量，直出论文 PDF</h3>
      每一个模块框、文字、公式、微图标和连接线都是原生 draw.io 矢量对象，拖框不断线；同时一键导出高清预览图与无损缩放的裁边矢量 PDF，直接插进 LaTeX。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>内置视觉审稿与精准局部微调</h3>
      自动离线渲染本地预览图，由多模态视觉检查文字清晰度、配色对比、框字紧致度与连线遮挡，只做精准局部修补而不推倒重写，快速收敛不卡死。
    </td>
    <td width="50%" valign="top">
      <h3>适配你的素材与人机协作节奏</h3>
      想法粗糙时主动给出专业构图建议，有参考图或真实实验照片时自然融合嵌入；从初稿生成、对话微调，到最后在 draw.io Desktop 里顺手精修，全程顺畅衔接。
    </td>
  </tr>
</table>

---

## 作品展示

以下 5 张涵盖不同科研领域的作品均由 `drawio-diagram-builder` 生成。点击任意 `.drawio` 源文件链接，即可直接在 draw.io 中打开并自由编辑每一个模块、矩阵单元、公式与连线。

### 多面板跨模态适配器架构

结合顶部宏观总览与底部多视角细节放大面板，通过明快分区、清晰数学公式与紧凑微图标，一目了然呈现冻结主干与可训练适配层。
[下载 `.drawio` 源文件](./examples/ccf_adapter_architecture.drawio)

<img src="./assets/showcase/ccf_adapter_architecture.png" width="100%" alt="多面板跨模态适配器架构" />

### 两阶段微调与多目标强化学习管线

以清新暖调的编辑叙事风格梳理两阶段后训练流程，将醒目的阶段主标题与真实提示词、结构化输出及多目标奖励卡片自然融合。
[下载 `.drawio` 源文件](./examples/rl_training_pipeline.drawio)

<img src="./assets/showcase/rl_training_pipeline.png" width="100%" alt="两阶段微调与多目标强化学习管线" />

### 持续知识挖掘与提示学习机制

采用利落的直角几何与衬线数学排版，高密度整合相似度矩阵、渐变色标、分布柱状图、斜纹融合提示条与跨阶段时间括号，严谨克制而层次分明。
[下载 `.drawio` 源文件](./examples/knowledge_mining_mechanism.drawio)

<img src="./assets/showcase/knowledge_mining_mechanism.png" width="100%" alt="持续知识挖掘与提示学习机制" />

### 双频具身智能 VLA 混合架构

清晰刻画慢速视觉语言规划器与快速流匹配动作专家的双频协作，并在左侧按原始比例自然嵌入真实第三视角、腕部视角与 3D 点云观测图像。
[下载 `.drawio` 源文件](./examples/b2_embodied_vla_hybrid.drawio)

<img src="./assets/showcase/b2_embodied_vla_hybrid.png" width="100%" alt="双频具身智能 VLA 混合架构" />

### 预填充与解码分离的大模型推理系统

完整展示分布式推理集群中预填充节点、高速显存传输路径、解码池、控制面调度与主机侧分层缓存拓扑，所有边标签清晰通透、零遮挡。
[下载 `.drawio` 源文件](./examples/b3_mlsys_distributed.drawio)

<img src="./assets/showcase/b3_mlsys_distributed.png" width="100%" alt="预填充与解码分离的大模型推理系统" />

---

## 工作流程

[下载可编辑 `.drawio`](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder 端到端工作流程" />

1. **构图对齐与视觉定标** — 从你的论文、思路或真实素材中梳理清晰构图，并依据你的参考图或内置顶会视觉范例校准比例、紧致度与配色质感。
2. **结构化矢量合成** — 按栅格构建原生 `.drawio` 矢量骨架，精准排布模块、数学公式、学术微图标与保持原始比例的实验图像。
3. **本地预览、视觉审校与导出** — 在本地离线渲染预览图，视觉核查文字清晰度、版面紧致度与连线流向，按需局部精修，最终交付 `.drawio`、高清 PNG 与可直接插进 LaTeX 的裁边矢量 PDF。

---

## 参与贡献

欢迎贡献新的学术微图标、跨领域可编辑论文配图示例、渲染体验优化与文档改进！提交前请先阅读 [CONTRIBUTING.md](./CONTRIBUTING.md)。

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源。
