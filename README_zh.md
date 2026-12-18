<div align="center">

<img src="./assets/brand/logo.svg" width="112" alt="drawio-diagram-builder Logo" />

<h1>drawio-diagram-builder</h1>

<p><strong>顶刊级科研制图，原生可编辑矢量。</strong></p>

<p>
面向顶会与顶刊科研论文的原创矢量绘图 Skill，原生适配 Codex、Claude Code、Antigravity 与 Cursor。<br />
将论文手稿、数学公式与真实实验素材转化为可自由编辑的原生 <code>.drawio</code> 源文件、高清预览图与 LaTeX 裁边矢量 PDF，精准契合您的科研审美与叙事逻辑。
</p>

<p>
  <a href="#快速开始">快速开始</a> &middot;
  <a href="#为什么选择-drawio-diagram-builder">核心优势</a> &middot;
  <a href="#作品展示">作品展示</a> &middot;
  <a href="#工作流程">工作流程</a> &middot;
  <a href="#参与贡献">参与贡献</a>
</p>

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-0969da?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Agents-Codex%20%7C%20Claude%20Code%20%7C%20Antigravity%20%7C%20Cursor-4f46e5?style=flat-square" alt="Supported Agents" />
  <img src="https://img.shields.io/badge/Output-.drawio%20%7C%20PNG%20%7C%20Vector%20PDF-0f766e?style=flat-square" alt="Output Formats" />
  <img src="https://img.shields.io/badge/Runtime-Python%20%3E%3D3.8%20%C2%B7%20Zero%20Deps-334155?style=flat-square" alt="Zero Dependencies" />
</p>

<p><a href="./README.md">English</a> | <strong>简体中文</strong></p>

</div>

---

## 快速开始

### 方式一 · 命令行一键安装

```bash
npx skills add Will-hxw/drawio-diagram-builder
```

### 方式二 · 一句话指令安装

将以下提示词直接发送给 Codex、Claude Code、Antigravity 或 Cursor 即可完成配置：

```text
请从 https://github.com/Will-hxw/drawio-diagram-builder 为我安装 drawio-diagram-builder Skill，用于生成原生可编辑的 .drawio 科研论文配图。
```

**运行环境**：需具备 `Python 3.8+`，并配置本机 **draw.io Desktop** 或 **Chrome / Edge** 浏览器，用于本地离线预览渲染。

### 提示词示例

- **基于论文手稿与公式原创绘图**：
  > *「请阅读 `method.tex`，设计一张双栏方法总览图，清晰呈现视觉编码器、跨模态融合模块与训练目标，输出可编辑的 `.drawio` 源文件、高清 PNG 预览图与适用于 LaTeX 的裁边矢量 PDF。」*
- **融合矢量架构图与真实实验图像**：
  > *「依据我们的具身操控方案绘制架构图，在左侧按原始比例自然嵌入 `./frames/third_person.png`、`./frames/wrist.png` 与 `./frames/pointcloud.png` 三幅真实观测图像。」*
- **定制视觉语言或借鉴参考论文配图**：
  > *「参考 `reference_paper_fig2.png` 的字体层级、色彩克制感与版面节奏，将我们的三阶段对齐管线绘制为原生可编辑的 `.drawio` 矢量图。」*
- **面向审稿意见的局部定向修订**：
  > *「保持 `overview.drawio` 其余模块的既有布局不变，修订底部损失函数符号，为解码器补充一条残差跳跃连接，并重新导出高清预览图与裁边矢量 PDF。」*

---

## 为什么选择 `drawio-diagram-builder`

在撰写 NeurIPS、CVPR、ICLR、ICML、OSDI 或 RSS 等高水平论文时，传统制图路线普遍存在结构性局限。**PowerPoint 本质上服务于演示文稿而非图拓扑**：调整模块位置易导致 **连线脱落**，二进制 `.pptx` 归档 **无法纳入 Git 比对或由智能体定点修订**，导出 PDF 亦常伴随字体漂移与边距失衡。**光栅 AI 生图模型** 则存在更深层的学术瓶颈——像素合成容易 **引发数学符号失真与因果箭头错位**，一旦审稿阶段需要修订符号下标或增补方法分支，便只能 **全盘重绘**。

`drawio-diagram-builder` 将 **原生 `.drawio` XML 图语义模型** 与 **交互式视觉咨询** 深度结合，以 **科研配图原创设计** 为核心定位。工具从您的论文手稿、数学推导、实验素材与代码库出发，在绘制前协同确立 **布局拓扑、字体排版、色彩体系、几何语言与核心组件视觉编码**，避免将研究内容束缚于僵化模板，同时亦可按需支持参考风格迁移与高精度还原。最终成品保持 **100% 原生矢量可编辑性**，具备自动吸附的正交连线、**Git 友好的文本版本控制**、**draw.io Desktop 与 VS Code** 无缝二次精修能力，以及可直接嵌入 LaTeX 的 **无损裁边矢量 PDF**。

<img src="./assets/showcase/comparison_before_after.png" width="100%" alt="普通大模型输出与 drawio-diagram-builder 生成效果对比" />

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>交互式视觉咨询，专注原创科研表达</h3>
      围绕您的论文论点、数学公式与代码库，协同校准 <strong>构图拓扑、字体层级、色温对比、几何轮廓与领域原语</strong>，以开放可组合的视觉语言量身定制每一幅配图，彻底告别僵化的通用模板。
    </td>
    <td width="50%" valign="top">
      <h3>原生图模型矢量，契合 LaTeX 出版标准</h3>
      所有模块、数学符号、学术微图标与连接线均为 <strong>原生 draw.io 矢量对象</strong>，调整布局时正交连线自动跟随；纯文本 XML 支持 <strong>Git 版本管理</strong>，兼容 <strong>draw.io Desktop 与 VS Code</strong> 随时精修，并输出 <strong>无损裁边矢量 PDF</strong>。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>本地离线视觉审校与定点微调</h3>
      自动渲染 <strong>本地离线预览图</strong>，对文字清晰度、空间均衡、视觉对比与因果箭头方向进行系统核查；通过 <strong>精准的局部增量修补</strong> 保留既有优质排版，高效响应论文修订与审稿回复。
    </td>
    <td width="50%" valign="top">
      <h3>多模态实验素材融合与跨图风格统一</h3>
      自然嵌入 <strong>真实相机观测图、3D 点云重建结果与实验图表</strong> 并严格锁定原始长宽比；按需吸收参考图视觉特征，在多图论文中持续保持 <strong>一致的学术视觉语言</strong>。
    </td>
  </tr>
</table>

---

## 作品展示

优秀的科研视觉设计 **从不受限于固定数量的风格预设**，而是依据每篇论文的学科语境与核心论点，在 **字体层级、色彩明度、线宽描边、容器框架与领域原语** 等维度之间 **自由组合**。以下 **六幅视觉气质迥异的作品** 横跨计算机视觉、大模型后训练、持续学习、智能体强化学习、具身机器人与分布式推理系统。点击任意 `.drawio` 源文件链接，即可在 draw.io 中原生打开并编辑每一处模块、矩阵单元、数学公式与连接路径。

### 多面板跨模态适配器架构

结合 **顶层宏观总览面板** 与通过虚线视锥关联的 **彩色局部放大解剖视图**，将 **高对比焦点色块**、**精密衬线数学排版**、真实视频帧序列与紧凑的冻结/可训练参数微图标有机统一。
[下载 `.drawio` 源文件](./examples/ccf_adapter_architecture.drawio)

<img src="./assets/showcase/ccf_adapter_architecture.png" width="100%" alt="多面板跨模态适配器架构" />

### 两阶段微调与多目标强化学习管线

采用 **暖调编辑叙事风格** 梳理两阶段后训练流程，以下划线阶段标题与柔和分区框架串联起 **真实提示词、结构化 JSON 输出采样与多目标奖励模型评估卡片**。
[下载 `.drawio` 源文件](./examples/rl_training_pipeline.drawio)

<img src="./assets/showcase/rl_training_pipeline.png" width="100%" alt="两阶段微调与多目标强化学习管线" />

### 持续知识挖掘与提示学习机制

依托 **瑞士风格利落直角几何** 与 **全衬线学术排版**，以高信息密度精密整合 **灰度相似度矩阵、连续渐变色标、累计分布直方图、斜纹融合提示条** 以及跨领域时间轴与迭代轨道。
[下载 `.drawio` 源文件](./examples/knowledge_mining_mechanism.drawio)

<img src="./assets/showcase/knowledge_mining_mechanism.png" width="100%" alt="持续知识挖掘与提示学习机制" />

### 决策对齐智能体强化学习与分层信用分配

以 **青绿与淡紫双色调编辑卡片** 构建高密度智能体强化学习框架，集成 **师生交互轨迹链**、**跨轨迹对齐热力矩阵**、**连续 JSD 决策区间划分曲线** 以及 **半马尔可夫回合分层树**。
[下载 `.drawio` 源文件](./examples/agentic_credit_assignment.drawio)

<img src="./assets/showcase/agentic_credit_assignment.png" width="100%" alt="决策对齐智能体强化学习与分层信用分配" />

### 3D 感知具身场景恢复与结构熵路由

在 **低饱和莫兰迪色调** 与 **纯衬线文字层级** 下，融汇 **3D 等轴测编解码棱柱**、**水平圆柱恢复模块**、**低秩蝴蝶结适配结构**、**锁定原始比例的多视角相机与 3D 点云真实观测**，以及 **特征相似度图与二维结构熵编码树演化过程**。
[下载 `.drawio` 源文件](./examples/isometric_vision_restoration.drawio)

<img src="./assets/showcase/isometric_vision_restoration.png" width="100%" alt="3D 感知具身场景恢复与结构熵路由" />

### 以 KVCache 为中心的分离式大模型推理系统

以 **通透克制的系统架构语言** 刻画分布式推理拓扑，清晰呈现 **三色点划线功能泳道**、**2.5D 堆叠 GPU 节点**、**分页 KV 页表矩阵**、**计算与 RDMA 通信重叠甘特图**、**块稀疏解码掩码** 及右侧 **目标优化括号**。
[下载 `.drawio` 源文件](./examples/disaggregated_llm_serving.drawio)

<img src="./assets/showcase/disaggregated_llm_serving.png" width="100%" alt="以 KVCache 为中心的分离式大模型推理系统" />

---

## 工作流程

[下载可编辑 `.drawio`](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder 端到端工作流程" />

1. **交互式审美咨询** — 解析您的论文手稿、代码结构、真实实验素材或可选参考图，在绘制前协同确立 **布局拓扑、色彩体系、字体层级、几何语言与核心组件视觉编码**。
2. **可组合矢量合成** — 按严谨栅格构建 **原生 `.drawio` 图模型**，精准排布数学公式、学术微图标、矩阵、微图表、3D 几何原语与 **保持原始比例的真实实验图像**，确保连线路径通透无遮挡。
3. **离线视觉审校、定向修补与导出** — 在本地渲染 **离线预览图** 以核查文字清晰度、空间均衡与因果箭头方向，通过 **局部定点修补** 精准修正细节而不扰动既有版面，最终交付 **`.drawio` 源文件、高清 PNG 与 LaTeX 裁边矢量 PDF**，并支持在 draw.io Desktop 或 VS Code 中随时二次精修。

---

## 参与贡献

欢迎贡献学术微图标、跨学科可编辑论文配图示例、渲染管线优化及文档完善。提交前请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md)。

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源。
