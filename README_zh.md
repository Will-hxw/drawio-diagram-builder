<div align="center">

<img src="./assets/brand/logo.svg" width="112" alt="drawio-diagram-builder Logo" />

<h1>drawio-diagram-builder</h1>

<p><strong>顶刊级科研制图，原生可编辑矢量。</strong></p>

<p>
面向顶会与顶刊科研论文的原创矢量绘图 Skill，原生适配 Claude Code、Codex、Cursor 与 Antigravity。<br />
将论文手稿、数学公式、真实实验素材与代码库转化为原生可编辑的 <code>.drawio</code> 源文件、高清预览图与适用于 LaTeX 的裁边矢量 PDF，精准契合您的学术审美与叙事逻辑。
</p>

<p>
  <a href="#快速开始">快速开始</a> &middot;
  <a href="#为什么选择-drawio以及-drawio-diagram-builder">设计理念</a> &middot;
  <a href="#核心优势">核心优势</a> &middot;
  <a href="#作品展示">作品展示</a> &middot;
  <a href="#工作流程">工作流程</a> &middot;
  <a href="#参与贡献">参与贡献</a>
</p>

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-0969da?style=flat-square" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/agents-Claude%20%C2%B7%20Codex%20%C2%B7%20Cursor%20%C2%B7%20Antigravity-4f46e5?style=flat-square" alt="Supported Agents" />
  <img src="https://img.shields.io/badge/output-Editable%20.drawio%20%C2%B7%20PNG%20%C2%B7%20PDF-0f766e?style=flat-square" alt="Output Formats" />
  <img src="https://img.shields.io/badge/python-3.8%2B%20stdlib%20only-334155?style=flat-square" alt="Python 3.8+ stdlib only" />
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

将以下提示词直接发送给 Claude Code、Codex、Cursor 或 Antigravity 即可完成配置：

```text
请从 https://github.com/Will-hxw/drawio-diagram-builder 为我安装 drawio-diagram-builder Skill，用于创作原生可编辑的 .drawio 科研论文配图。
```

**运行环境**：需具备 `Python 3.8+`（仅依赖标准库），并配置本机 **draw.io Desktop** 或 **Chrome / Edge** 浏览器，用于本地离线预览渲染。

### 提示词示例

- **基于论文手稿与公式原创绘图**：
  > *「请阅读 `method.tex`，设计一张双栏方法总览图，清晰呈现视觉编码器、跨模态路由模块与训练目标，输出可编辑的 `.drawio` 源文件、高清 PNG 预览图与适用于 LaTeX 的裁边矢量 PDF。」*
- **融合矢量架构图与真实实验图像**：
  > *「依据我们的具身操控实验记录绘制方法架构图，在左侧按自然长宽比嵌入 `./frames/third-person.png`、`./frames/wrist.png` 与 `./frames/pointcloud.png` 三幅真实观测图像。」*
- **对齐指定参考论文的视觉语言**：
  > *「参考 `reference-fig2.png` 的衬线字体层级、色彩克制感与版面节奏，将我们的三阶段对齐管线绘制为原生可编辑的 `.drawio` 矢量图。」*
- **面向审稿意见的局部定点修订**：
  > *「保持 `overview.drawio` 其余模块的既有布局不变，更新底部目标函数表达式，为解码器增补一条残差跳跃连接，并重新导出高清预览图与裁边矢量 PDF。」*

---

## 为什么选择 `draw.io`，以及 `drawio-diagram-builder`？

在撰写 NeurIPS、CVPR、ICLR、ICML、OSDI 或 RSS 等高水平论文时，传统制图工作流存在难以回避的结构性瓶颈。**PowerPoint 本质上服务于演示幻灯片而非图拓扑结构**：调整模块位置往往导致 **连线脱落**，二进制 `.pptx` 归档 **无法纳入 Git 文本比对或执行局部增量修补**，导出 PDF 亦常伴随字体漂移与边距失衡。**光栅 AI 生图模型** 在学术出版场景下更具局限性——像素级合成极易 **造成数学符号失真与因果箭头错位**，一旦审稿人要求微调符号下标或增补消融分支，作者便不得不 **全盘重绘**。

`drawio-diagram-builder` 将 **原生 `.drawio` 矢量图语义** 与 **交互式视觉导演协同** 有机结合。工具以 **面向论文、实验数据与研究构想的原创科研制图** 为核心定位——**绝非仅用于模仿参考图**，而是从您的论点与结构出发量身构建专属视觉语言；同时在您提供参考论文配图时，亦可精准对齐其排版气质与版面节奏。最终交付物保持 **100% 原生矢量可编辑性**，具备自动吸附的正交连线、**Git 友好的纯文本版本控制**、**draw.io Desktop 与 VS Code** 无缝二次精修能力，以及可直接插入 LaTeX 的 **无损裁边矢量 PDF**。

<img src="./assets/showcase/comparison_before_after.png" width="100%" alt="普通大模型输出与 drawio-diagram-builder 生成效果对比" />

---

## 核心优势

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>内置 44 幅顶会与可组合视觉范例</h3>
      以 <strong>44 幅精选顶会与原创可组合科研范例</strong> 锚定视觉审美基准，覆盖方法总览、数学机理、神经回路、光学物理、3D 几何、硬件架构与分布式系统。<strong>字体层级、色彩体系、容器框架、圆角几何与连线语法自由组合</strong>，面向每篇论文的叙事逻辑量身合成原创拓扑，拒绝套用僵化模板。
    </td>
    <td width="50%" valign="top">
      <h3>落笔前的定制化交互式视觉导演协同</h3>
      在生成图形之前先行开展高信息密度的结构化视觉对齐，明确 <strong>叙事拓扑、画幅尺度、字体家族、色温对比、边框与锐角语言及领域微组件</strong>，将论文手稿、实验素材与代码库转化为高度契合稿件气质的原创插图。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>100 枚无黑边学术、机器人与官方 AI 品牌图标 + 满格可编辑文字</h3>
      内置 <strong>100 枚无黑边纯色学术、机器人、三维几何与纯墨算子图标</strong>，涵盖 <strong>7 枚官方 AI 与机器学习生态品牌标识</strong>；搭配 <strong>满格高可读比例的原生可编辑矢量文字与标准衬线数学公式</strong>，在 draw.io 与导出 PDF 中始终保持清晰锐利、可自由选改。
    </td>
    <td width="50%" valign="top">
      <h3>本地 2&times; 高清视觉审校与定点自动修复</h3>
      依托本地 draw.io Desktop 或无头 Chrome/Edge 离线渲染 <strong>2&times; 高清预览图</strong>，对局部放大切片逐项审校可读性、对齐精度、连线避让与图层遮挡，并实施 <strong>不扰动既有优质区域的定点微调修复</strong>，高效支撑投稿冲刺与审稿返修。
    </td>
  </tr>
</table>

---

## 作品展示

优秀的科研视觉表达 **贯通全景双栏方法总览图与紧凑聚焦的算子、机理、光学及硬件剖析图**，从不受限于单一固定版式。以下 **16 幅作品均为 `drawio-diagram-builder` 原创绘制的 100% 原生可编辑 `.drawio` 科研配图**，涵盖 **16 种截然不同的空间拓扑、视觉风格与图表类型**。点击任意 `.drawio` 源文件链接，即可在 draw.io 中原生打开并修改每一处模块、矩阵单元、数学公式、光路、波形与连接路径。

### 1. OmniRoute — 带放大视锥的多面板视听门控架构

将 **跨模态宏观总览面板** 与虚线视锥关联的局部放大解剖视图融为一体，以 **高对比粗体无衬线层级与锐利纯黑结构线** 统领全局，自然嵌入锁定比例的机器人视频帧序列与双尺度音频波形。
[可编辑 `.drawio` 源文件](./examples/prism_multimodal_router.drawio)

<img src="./assets/showcase/prism_multimodal_router.png" width="100%" alt="OmniRoute 带放大视锥的多面板视听门控架构" />

### 2. CodeForge-RL — 两阶段冷启动蒸馏与执行验证强化学习管线

在 **舒展纯白画布上以暖调编辑排版** 呈现两阶段代码模型后训练流程，借助 **下划线阶段标题** 与 **真实代码仓库上下文、通过验证的执行轨迹及多目标验证卡片**，清晰贯穿自左向右的严格因果闭环。
[可编辑 `.drawio` 源文件](./examples/verifiable_code_rl_pipeline.drawio)

<img src="./assets/showcase/verifiable_code_rl_pipeline.png" width="100%" alt="CodeForge-RL 两阶段冷启动蒸馏与执行验证强化学习管线" />

### 3. HybGraph-SSM — 层次化双路径图–状态空间主干解剖

以 **极简克制的纯衬线学术视觉语言** 刻画双路径主干网络，通过 **垂直长虚线分割留白画布**，利落组织 **堆叠分式张量维度标注、残差跳跃环路以及内嵌局部与全局拓扑微图**。
[可编辑 `.drawio` 源文件](./examples/hybrid_state_transformer.drawio)

<img src="./assets/showcase/hybrid_state_transformer.png" width="100%" alt="HybGraph-SSM 层次化双路径图–状态空间主干解剖" />

### 4. TrajCraft — 三阶段轨迹采样、技能金字塔与校准强化学习框架

在 **无边框淡色底板与宝石色实心胶囊阶段栏** 之上串联三列智能体强化学习闭环，有机结合 **成败多轮轨迹采样池**、**三层梯形技能金字塔**、内联 **短轨迹奖励 S 形曲线** 与步级优势掩码策略更新。
[可编辑 `.drawio` 源文件](./examples/trajectory_curriculum_agent.drawio)

<img src="./assets/showcase/trajectory_curriculum_agent.png" width="100%" alt="TrajCraft 三阶段轨迹采样、技能金字塔与校准强化学习框架" />

### 5. SpecAlign — 四象限因果亲和矩阵、散度分段与谱归因权重分配

采用 **分色竖条左标与全衬线学术排版** 构筑四象限数学对齐机理图，精密融合 **带连续渐变色标的跨轮次灰度亲和矩阵**、**散度跃迁分段曲线**、**片段至轮次层次归因树** 与 **谱截断权重直方图**。
[可编辑 `.drawio` 源文件](./examples/spectral_causal_alignment.drawio)

<img src="./assets/showcase/spectral_causal_alignment.png" width="100%" alt="SpecAlign 四象限因果亲和矩阵、散度分段与谱归因权重分配" />

### 6. ClipDistill — 深色金属质感三列多视角视频浓缩架构

以 **深岩灰金属质感阶段顶帽** 统领三列多视角视频浓缩架构，将 **锁定比例的第三视角与腕部相机实拍帧及胶片时间条** 经由 **时序合并与空间剪枝梯形算子**、**跨帧注意力热力图** 与压缩隐空间网格无缝推进至 **3D 点云与轨迹重建输出**。
[可编辑 `.drawio` 源文件](./examples/multimodal_video_condenser.drawio)

<img src="./assets/showcase/multimodal_video_condenser.png" width="100%" alt="ClipDistill 深色金属质感三列多视角视频浓缩架构" />

### 7. GraphIndex — 双阶段社区知识图索引与跳数受限证据检索

借助 **利落垂直中线与跨边框胶囊标题** 清晰区隔离线图索引与在线多跳证据检索，左侧呈现 **三社区知识骨架图与稠密向量库**，右侧以 **编号流程徽章** 串联双种子匹配、**跳数受限子图剪枝** 与 **阈值评分条形图**。
[可编辑 `.drawio` 源文件](./examples/twophase_graph_retrieval.drawio)

<img src="./assets/showcase/twophase_graph_retrieval.png" width="100%" alt="GraphIndex 双阶段社区知识图索引与跳数受限证据检索" />

### 8. MotionLoop — 闭环仿真到实机残差适应与双层力位控制

通过 **右侧深红在线校准闭环** 连通上下两层 **无边框淡彩仿真与实机部署阶段板**，将 **冻结基座与可训练残差蝴蝶结适配器**、**真实腕部视觉与 3D 点云观测**、双频阻抗控制徽标及 **在线接触力尖峰跟踪曲线** 融为一体。
[可编辑 `.drawio` 源文件](./examples/sim2real_embodied_world.drawio)

<img src="./assets/showcase/sim2real_embodied_world.png" width="100%" alt="MotionLoop 闭环仿真到实机残差适应与双层力位控制" />

### 9. LatentFlow — 几何拉直传输流形与多尺度速度场扩散主干

左侧在 **开放留白画布上直觉对比拉直流轨迹与弯曲扩散常微分路径**，右侧展开 **多尺度速度场扩散 Transformer 主干**，以 **斑点高斯噪声与同心结构化令牌条带** 配合 **深红时间条件总线** 与全衬线公式清晰表达生成传输机理。
[可编辑 `.drawio` 源文件](./examples/progressive_flow_diffusion.drawio)

<img src="./assets/showcase/progressive_flow_diffusion.png" width="100%" alt="LatentFlow 几何拉直传输流形与多尺度速度场扩散主干" />

### 10. DraftVerify — 自左向右投机草稿树、因果掩码与拒绝提交电路

在 **极净黑白学术墨线基线** 之上以 **单一祖母绿采纳路径** 贯穿自左向右的投机解码验证电路，紧凑整合 **树状候选草稿展开**、**七阶树形因果注意力掩码矩阵** 以及 **带拒绝阈值的采样概率直方图**，清晰呈现缓存提交与奖励令牌生成。
[可编辑 `.drawio` 源文件](./examples/speculative_tree_kernel.drawio)

<img src="./assets/showcase/speculative_tree_kernel.png" width="100%" alt="DraftVerify 自左向右投机草稿树、因果掩码与拒绝提交电路" />

### 11. WarpTile — 深海军蓝锐角 GPU 显存层次金字塔与流式多处理器执行阵列

以 **全图严格零圆角深海军蓝硬件蓝图语言** 贯通左侧 **四层 GPU 显存带宽金字塔** 与右侧 **流式多处理器执行阵列**，规整排布异步张量加载、**分体 SRAM 瓦片**、**二乘二张量核心阵列** 及 **三层语义分色数据与线程束同步总线**。
[可编辑 `.drawio` 源文件](./examples/gpu_tensor_memory_hierarchy.drawio)

<img src="./assets/showcase/gpu_tensor_memory_hierarchy.png" width="100%" alt="WarpTile 深海军蓝锐角 GPU 显存层次金字塔与流式多处理器执行阵列" />

### 12. HyperTower — 纵向混合主干塔与双层稀疏混合专家及线性状态空间放大核心

左侧构建 **自底向上的混合大模型主干塔与酒红跨层残差脊总线**，右侧通过虚线呼出展开 **上下双层横向解剖面板**，分别刻画 **含内联门控直方图与休眠幽灵专家的细粒度稀疏混合专家层** 以及 **门控线性状态空间循环核心**。
[可编辑 `.drawio` 源文件](./examples/vertical_macro_micro_tower.drawio)

<img src="./assets/showcase/vertical_macro_micro_tower.png" width="100%" alt="HyperTower 纵向混合主干塔与双层稀疏混合专家及线性状态空间放大核心" />

### 13. RayTrace-Diff — 多跳光学传输、时域辐射衰减与神经材质积分

左侧在 **开放光学平台上精准绘制脉冲光源、镜面反射瓣、次级反弹面与针孔相机传感器的多跳光路传输**，右侧以 **利落零圆角双层学术面板** 依次呈现 **渲染积分方程、飞行时间直达与间接衰减曲线** 及 **哈希网格神经材质体渲染积分管线**。
[可编辑 `.drawio` 源文件](./examples/physics_neural_radiance_optics.drawio)

<img src="./assets/showcase/physics_neural_radiance_optics.png" width="100%" alt="RayTrace-Diff 多跳光学传输、时域辐射衰减与神经材质积分" />

### 14. SceneCraft-3D — 非对称哑光便当盒三维实例重建、光学放大镜与空间接触图

采用 **非对称哑光便当盒网格布局** 嵌入 **五幅锁定原始比例的多视角实景与 3D 点云渲染图**，借助 **双圆形光学放大镜** 将单体三维网格精准映射至组合场景，并在右下方通过 **语义分色空间接触图与符号距离场物理约束** 完成防穿透与稳定性优化。
[可编辑 `.drawio` 源文件](./examples/bento_3d_scene_composer.drawio)

<img src="./assets/showcase/bento_3d_scene_composer.png" width="100%" alt="SceneCraft-3D 非对称哑光便当盒三维实例重建、光学放大镜与空间接触图" />

### 15. CorpusForge — 四阶段径向焦晕语义去重与课程分装语料引擎

沿纯净水平流线展开 **四阶段大规模科学语料工程引擎**，由多源采集汇入带 **柔粉径向焦晕、斜纹边界与三簇 Voronoi 划分的语义去重池**，继而穿越 **级联验证漏斗与难度阈值直方图**，最终分装为 **斜纹预训练与强化学习课程池** 送入训练集群。
[可编辑 `.drawio` 源文件](./examples/adaptive_data_curriculum_engine.drawio)

<img src="./assets/showcase/adaptive_data_curriculum_engine.png" width="100%" alt="CorpusForge 四阶段径向焦晕语义去重与课程分装语料引擎" />

### 16. MeshServe — 严格零圆角三列分离式 GPU 推理与分层 RDMA 内存织网

在纯白画布上以 **严格零圆角三列点划线架构栏** 刻画 **预填充与解码分离式大模型推理集群**，将 **前缀基数树路由与准入闸门** 经由中轴对称 **高速全互联交换矩阵** 串联 **堆叠预填充与解码 GPU 算力池**、**三层分离式存储阵列** 及右下 **服务等级约束优化模块**。
[可编辑 `.drawio` 源文件](./examples/elastic_cluster_fabric.drawio)

<img src="./assets/showcase/elastic_cluster_fabric.png" width="100%" alt="MeshServe 严格零圆角三列分离式 GPU 推理与分层 RDMA 内存织网" />

---

## 工作流程

[可编辑 `.drawio` 源文件](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder 端到端工作流程" />

1. **交互式审美对齐** — 解析您的论文手稿、代码库、真实实验图像或可选参考图，结合内置 44 幅顶会与原创可组合范例库，在落笔前协同锁定 **原创拓扑结构、字体层级、色彩体系、边框与锐角语言及信息密度**。
2. **可组合矢量合成** — 按严谨栅格构建 **原生 `.drawio` 图模型**，精准排布满格高可读文字、标准衬线数学公式、亲和矩阵、信号波形、直方图、光学路径、3D 几何原语、100 枚无黑边学术、机器人与 AI 品牌图标及 **锁定比例的真实实验媒体**，确保正交连线通透无遮挡。
3. **本地 2× 视觉审校、定点修复与导出** — 校验 XML 结构完整性，通过本地 draw.io Desktop 或无头 Chrome/Edge 离线渲染 **2× 高清预览图**，针对放大切片实施 **不扰动已验证区域的定点微调修复**，最终交付 **`.drawio` 源文件、高清 PNG 与 LaTeX 裁边矢量 PDF**，并支持在 draw.io Desktop 或 VS Code 中持续双向精修。

---

## 参与贡献

欢迎贡献无黑边学术微图标、跨学科原创可编辑 `.drawio` 论文配图、离线渲染优化与文档完善。提交 Pull Request 前请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md)。

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源。
