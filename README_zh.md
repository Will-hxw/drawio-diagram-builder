<div align="center">

<img src="./assets/brand/logo.svg" width="112" alt="drawio-diagram-builder Logo" />

<h1>drawio-diagram-builder</h1>

<p><strong>顶刊级科研制图，原生可编辑矢量。</strong></p>

<p>
面向顶会与顶刊科研论文的原创矢量绘图 Skill，原生适配 Claude Code、Codex、Cursor 与 Antigravity。<br />
将论文手稿、数学公式、真实实验素材与代码库转化为原生可编辑的 <code>.drawio</code> 源文件、高清预览图与适用于 LaTeX 的裁边矢量 PDF，兼顾高信息密度与学术出版美学。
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

`drawio-diagram-builder` 将 **原生 `.drawio` 矢量图语义** 与 **交互式视觉导演协同、超高信息密度编码** 有机结合。工具以 **面向论文手稿、数学推导、实验素材与研究构想的原创科研制图** 为核心定位——**绝非空洞的文字方框流程图**，而是将抽象算法具象为 **矩阵色标、概率直方图、信号波形、时序展开轨迹、三维特征棱柱与真实写实渲染画面**；同时在您提供参考论文配图时，亦可精准对齐其排版气质与版面节奏。最终交付物保持 **100% 原生矢量可编辑性**，具备自动吸附的正交连线、**Git 友好的纯文本版本控制**、**draw.io Desktop 与 VS Code** 无缝二次精修能力，以及可直接插入 LaTeX 的 **无损裁边矢量 PDF**。

<img src="./assets/showcase/comparison_before_after.png" width="100%" alt="普通大模型输出与 drawio-diagram-builder 生成效果对比" />

---

## 核心优势

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>内置 27 幅高信息密度顶会视觉范例</h3>
      以 <strong>27 幅严选零瑕疵、高信息密度的顶会视觉范例</strong> 锚定审美基准，覆盖方法总览、数学机理、神经回路、物理光学、三维视觉、具身机器人与 GPU 系统架构。<strong>字体层级、色彩体系、容器框架、圆角几何与连线语法自由组合</strong>，面向每篇论文的叙事逻辑量身合成拓扑，拒绝套用空洞模板。
    </td>
    <td width="50%" valign="top">
      <h3>以图显意的高密度视觉编码与真实实验媒体</h3>
      彻底告别大框配少字的空洞流程图，在模块内部嵌入 <strong>真实数学与结构微组件</strong>——相似度矩阵与色标、概率条形直方图、轨迹节点链、连续波形、二分注意力图、三维棱柱，以及 <strong>锁定比例的实拍照片或写实渲染图</strong>，杜绝廉价的几何渐变替代。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>100 枚无黑边学术、机器人与官方 AI 品牌图标 + 满格可编辑文字</h3>
      内置 <strong>100 枚无黑边纯色学术、机器人、三维几何与纯墨算子图标</strong>，涵盖 <strong>7 枚官方 AI 与机器学习生态品牌标识</strong>；搭配 <strong>满格高可读比例的原生可编辑矢量文字与标准衬线数学公式</strong>，在 draw.io 与导出 PDF 中始终保持清晰锐利、可自由选改。
    </td>
    <td width="50%" valign="top">
      <h3>本地 2&times; 高清视觉审校与定点自动修复</h3>
      依托本地 draw.io Desktop 或无头 Chrome/Edge 离线渲染 <strong>2&times; 高清预览图</strong>，对局部放大切片逐项审校信息密度、可读性、对齐精度、连线避让与图层遮挡，并实施 <strong>不扰动既有优质区域的定点微调修复</strong>，高效支撑投稿冲刺与审稿返修。
    </td>
  </tr>
</table>

---

## 作品展示

优秀的科研视觉表达 **贯通全景双栏方法总览图与紧凑聚焦的算子、机理、光学及硬件剖析图**，从不受限于单一固定版式。以下 **22 幅作品均为 `drawio-diagram-builder` 绘制的 100% 原生可编辑 `.drawio` 科研配图**，涵盖 **22 种截然不同的高信息密度空间拓扑、视觉语言与学科领域**。点击任意 `.drawio` 源文件链接，即可在 draw.io 中原生打开并修改每一处模块、矩阵单元、数学公式、光路、波形与连接路径。

### 1. OmniRoute — 带放大视锥的多面板视听门控架构

将 **跨模态宏观总览面板** 与虚线视锥关联的局部放大解剖视图融为一体，以 **高对比粗体无衬线层级与锐利纯黑结构线** 统领全局，自然嵌入锁定比例的机器人视频帧序列与双尺度音频波形。
[可编辑 `.drawio` 源文件](./examples/prism_multimodal_router.drawio)

<img src="./assets/showcase/prism_multimodal_router.png" width="100%" alt="OmniRoute 带放大视锥的多面板视听门控架构" />

### 2. CodeForge-RL — 两阶段冷启动蒸馏与执行验证强化学习管线

在 **舒展纯白画布上以暖调编辑排版** 呈现两阶段代码模型后训练流程，借助 **下划线阶段标题** 与 **真实代码仓库上下文、通过验证的执行轨迹及多目标验证卡片**，清晰贯穿自左向右的严格因果闭环。
[可编辑 `.drawio` 源文件](./examples/verifiable_code_rl_pipeline.drawio)

<img src="./assets/showcase/verifiable_code_rl_pipeline.png" width="100%" alt="CodeForge-RL 两阶段冷启动蒸馏与执行验证强化学习管线" />

### 3. 可复用知识挖掘与对齐引导持续提示学习机制

在双阶段持续学习机制中贯彻 **严格零圆角锐利几何与全衬线数学排版**，精密排布 **带连续渐变色标的六阶灰度相似度与差分矩阵、横向评分直方图、斜纹融合提示条带及密集内联推导公式**。
[可编辑 `.drawio` 源文件](./examples/knowledge_mining_mechanism.drawio)

<img src="./assets/showcase/knowledge_mining_mechanism.png" width="100%" alt="可复用知识挖掘与对齐引导持续提示学习机制" />

### 4. 自举选择性蒸馏与效率感知群体相对策略优化

以 **深青与深紫实心胶囊阶段栏** 统领净白分析卡片，高密度呈现 **在线策略轨迹节点链、关键错误步标记、师生令牌概率条形直方图、内联 S 形长度奖励曲线与联合训练目标方程**。
[可编辑 `.drawio` 源文件](./examples/agentic_selective_distillation.drawio)

<img src="./assets/showcase/agentic_selective_distillation.png" width="100%" alt="自举选择性蒸馏与效率感知群体相对策略优化架构" />

### 5. 持续具身策略学习与组内蝴蝶结适配器融合

以 **垂直长虚线与经典纯衬线排版** 清晰划分持续训练阶段与在线部署阶段，整合 **真实具身任务图像序列、冻结与可训练蝴蝶结适配器、Voronoi 技能聚类视图及开关门控合并放大面板**。
[可编辑 `.drawio` 源文件](./examples/continual_embodied_policy.drawio)

<img src="./assets/showcase/continual_embodied_policy.png" width="100%" alt="持续具身策略学习与组内蝴蝶结适配器融合框架" />

### 6. OmniDoc — 闭环文档语料筛选与验证数据引擎

围绕 **柔暖径向焦晕与斜纹预训练/微调数据集池** 构建三阶段科学语料工程闭环，有机结合 **深红编号阶段旗标、多模态文档缩略图、多模型质量校验门与高精度标注筛选流水线**。
[可编辑 `.drawio` 源文件](./examples/omnidoc_curation_engine.drawio)

<img src="./assets/showcase/omnidoc_curation_engine.png" width="100%" alt="OmniDoc 闭环文档语料筛选与验证数据引擎" />

### 7. 多阶段 RGB 与热红外视频浓缩及跨模态融合框架

通过 **岩灰金属质感阶段顶帽** 纵向串联训练阶段一、训练阶段二与测试期推理管线，融合 **真实 RGB 与热红外图像帧栈、可学习时空浓缩网格、查询驱动二分聚合图、旋转时序对齐弧线与半透明阶段放大视锥**。
[可编辑 `.drawio` 源文件](./examples/video_condensation_fusion.drawio)

<img src="./assets/showcase/video_condensation_fusion.png" width="100%" alt="多阶段 RGB 与热红外视频浓缩及跨模态融合框架" />

### 8. 人形机器人仿真到实机运动跟踪与增量动作微调

在 **粗虚线划分的四面板开放纯白画布** 上以全衬线排版刻画人形控制闭环，融合 **纯白背景人机动作重定向序列、带半透明抛物循环弧线的四步时序展开轨、金色双向奖励箭头与对齐物理仿真斜向放大视锥**。
[可编辑 `.drawio` 源文件](./examples/sim2real_humanoid_motion_rl.drawio)

<img src="./assets/showcase/sim2real_humanoid_motion_rl.png" width="100%" alt="人形机器人仿真到实机运动跟踪与增量动作微调框架" />

### 9. 橄榄赭石持续表示漂移校准与混合专家 Voronoi 分区

采用 **典雅橄榄绿、赭石黄与陶土棕大地色系** 及 **45 度斜纹模型梯形**，有机串联 **低秩蝴蝶结全局漂移估计器、三区域 Voronoi 局部聚类路由器、旋转像素融合真实图像** 与右侧 **融合原型最近类均值推理模块**。
[可编辑 `.drawio` 源文件](./examples/continual_drift_calibration.drawio)

<img src="./assets/showcase/continual_drift_calibration.png" width="100%" alt="橄榄赭石持续表示漂移校准与混合专家 Voronoi 分区架构" />

### 10. HybGraph-SSM — 层次化双路径图–状态空间主干解剖

以 **极简克制的纯衬线学术视觉语言** 刻画双路径主干网络，通过 **垂直长虚线分割留白画布**，利落组织 **堆叠分式张量维度标注、残差跳跃环路以及内嵌局部与全局拓扑微图**。
[可编辑 `.drawio` 源文件](./examples/hybrid_state_transformer.drawio)

<img src="./assets/showcase/hybrid_state_transformer.png" width="100%" alt="HybGraph-SSM 层次化双路径图–状态空间主干解剖" />

### 11. 解耦不变图编码器与课程超网神经架构搜索

在 **无边框浅灰建筑底板** 上展开三阶段图神经架构搜索框架，细腻呈现 **彩色社区拓扑图、双股解耦螺旋结构、权重共享超网算子矩阵与三阶段渐进式课程搜索演进路径**。
[可编辑 `.drawio` 源文件](./examples/invariant_graph_nas_framework.drawio)

<img src="./assets/showcase/invariant_graph_nas_framework.png" width="100%" alt="解耦不变图编码器与课程超网神经架构搜索框架" />

### 12. 层次化块稀疏路由器与融合 Flash-GQA 注意力核

以 **克制雅致的冰蓝、淡紫灰与青瓷冷色调学术配色** 自左向右展开双路稀疏注意力计算图，高密度整合 **多头堆叠令牌胶囊、四乘六分页键值缓存库、十柱阈值重要性直方图、二进制 Top-k 掩码条、六阶块稀疏因果矩阵、标准堆叠分式方程、在线对数和指数融合与 Sigmoid 门控输出**。
[可编辑 `.drawio` 源文件](./examples/dynamic_kv_indexer_kernel.drawio)

<img src="./assets/showcase/dynamic_kv_indexer_kernel.png" width="100%" alt="层次化块稀疏路由器与融合 Flash-GQA 注意力核" />

### 13. 双路径时序码本量化与残差预测架构

在无边框浅灰阶段板上串联 **切片量化、双路径残差预测与可靠性感知码本增量更新**，内嵌 **连续多通道时序波形切片、残差求和节点与伪码本聚类分布视图**。
[可编辑 `.drawio` 源文件](./examples/temporal_codebook_forecaster.drawio)

<img src="./assets/showcase/temporal_codebook_forecaster.png" width="100%" alt="双路径时序码本量化与残差预测架构" />

### 14. 跨层残差总线混合注意力与稀疏专家主干

以 **LaTeX 衬线纵向主干栈** 搭配左侧 **酒红色跨层残差高速总线**，利落区分 **共享专家、激活路由专家与半透明休眠幽灵专家**，并以内联门控直方图呈现动态路由权重。
[可编辑 `.drawio` 源文件](./examples/residual_bus_moe_architecture.drawio)

<img src="./assets/showcase/residual_bus_moe_architecture.png" width="100%" alt="跨层残差总线混合注意力与稀疏专家主干" />

### 15. 双流神经回路机理与因果读写干预通路

面向机制可解释性研究，以 **严格语义分色总线** 清晰区隔向量流、矩阵流、写入门控与读取头，串联堆叠注意力与前馈子层、矩阵网格及读写子模块签名。
[可编辑 `.drawio` 源文件](./examples/neural_circuit_mechanisms.drawio)

<img src="./assets/showcase/neural_circuit_mechanisms.png" width="100%" alt="双流神经回路机理与因果读写干预通路" />

### 16. 莫兰迪等轴三维特征棱柱与二维结构熵编码树

以 **低饱和莫兰迪色调与等轴测三维编解码特征棱柱** 融合 **真实退化至复原热红外图像、六种并行复原排序通路、动态演化的特征相似度图与二维结构熵编码树**。
[可编辑 `.drawio` 源文件](./examples/isometric_3d_restoration_tree.drawio)

<img src="./assets/showcase/isometric_3d_restoration_tree.png" width="100%" alt="莫兰迪等轴三维特征棱柱与二维结构熵编码树" />

### 17. 预填充与解码分离式 GPU 推理及分级缓存集群

在纯白画布上以 **三色点划线水平泳道与严格零圆角硬件节点栈** 刻画分离式大模型推理系统，连通缓存感知调度器、**堆叠 GPU/CPU/SSD 分级缓存池、中央高速 RDMA 传输引擎与显式延迟吞吐约束公式**。
[可编辑 `.drawio` 源文件](./examples/disaggregated_gpu_serving.drawio)

<img src="./assets/showcase/disaggregated_gpu_serving.png" width="100%" alt="预填充与解码分离式 GPU 推理及分级缓存集群" />

### 18. 物理时域神经渲染与多跳瞬态辐射衰减曲线

左侧将 **写实暗室康奈尔盒玻璃球与陶瓷镜渲染画面** 与 **共线多跳光线路径、脉冲光源同心波环及双局部放大框** 精密叠加，右侧以 **严格零圆角学术公式面板** 展开渲染积分方程与堆叠直达/间接瞬态辐射曲线。
[可编辑 `.drawio` 源文件](./examples/time_resolved_neural_rendering.drawio)

<img src="./assets/showcase/time_resolved_neural_rendering.png" width="100%" alt="物理时域神经渲染与多跳瞬态辐射衰减曲线" />

### 19. 常微分反演与流编辑机制的三列几何流形对比

在 **垂直虚线划分的三列留白纯白画布** 上系统对比三种生成图像编辑理论，将 **半透明径向概率流形云、弯曲传输轨迹、切向速度差平行四边形** 与下方 **写实五帧猛虎到橘猫渐变胶片条** 精确对齐。
[可编辑 `.drawio` 源文件](./examples/manifold_flow_editing_mechanism.drawio)

<img src="./assets/showcase/manifold_flow_editing_mechanism.png" width="100%" alt="常微分反演与流编辑机制的三列几何流形对比" />

### 20. CXL 3.0 与 GDDR6-PIM 立体三维近存加速芯片架构

以 **去框化的开放画布与低饱和莫兰迪三维硅片造型** 刻画近存加速芯片：左侧串联 **三维 CXL 3.0 Flit 切片、开放四乘四交叉开关格栅与分段 VLIW 指令带**，中上部以 **三维压缩 INT4 权重棱柱、开放四路乘加归约树、SFU 激活曲线与八片等轴测三维共享 SRAM 硅片阵列** 构成核心通路，下方排布 **三层齐平总线、十六通道物理 DRAM 存算晶片** 及暖米黄 **单 Bank 16 宽 PIM 微电路放大视窗**。
[可编辑 `.drawio` 源文件](./examples/cxl_pim_accelerator_fabric.drawio)

<img src="./assets/showcase/cxl_pim_accelerator_fabric.png" width="100%" alt="CXL 3.0 与 GDDR6-PIM 立体三维近存加速芯片架构" />

### 21. GPU 显存热力金字塔、128B XOR 银行交错与开放画布 SM 注意力数据流

在 **单一垂直虚线划分的纯粹开放纯白画布** 上摆脱传统方框围栏，左侧高密度排布 **金–橙–珊瑚–绛红热力渐变四层带宽金字塔与延迟条、线性冲突与无冲突 XOR 银行映射拉丁方阵及四轨异步 Warp-Group 流水时间轴**；右侧自然串联 **倾斜三维 HBM3e 矩阵切片、浮动 TMA 漏斗、四阶段屏障环与相位位、乒乓 XOR 交错 SMEM 瓦片、双组三维 WGMMA 脉动阵列、六阶因果得分热力矩阵与色标、Online Softmax 曲线、闭环重缩放递推及三维合并输出棱柱**。
[可编辑 `.drawio` 源文件](./examples/gpu_tensor_memory_hierarchy.drawio)

<img src="./assets/showcase/gpu_tensor_memory_hierarchy.png" width="100%" alt="GPU 显存热力金字塔、128B XOR 银行交错与开放画布 SM 注意力数据流" />

### 22. 纵向宏观混合主干塔与双层暖金微架构放大面板

左侧构建 **黑白极简纵向大模型主干塔、嵌套倍乘环路与七条直连斜向规格标注**，右侧展开 **两幅深红虚线暖金微架构放大面板**，详尽解剖 **共享与路由混合专家层及门控线性注意力核心**。
[可编辑 `.drawio` 源文件](./examples/vertical_macro_micro_tower.drawio)

<img src="./assets/showcase/vertical_macro_micro_tower.png" width="100%" alt="纵向宏观混合主干塔与双层暖金微架构放大面板" />

---

## 工作流程

[可编辑 `.drawio` 源文件](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder 端到端工作流程" />

1. **交互式审美对齐** — 解析您的论文手稿、代码库、真实实验图像或可选参考图，结合内置 27 幅高信息密度顶会范例库，在落笔前协同锁定 **叙事拓扑、视觉编码密度、字体层级、色彩体系、边框与锐角语言**。
2. **可组合矢量合成** — 按严谨栅格构建 **原生 `.drawio` 图模型**，精准排布满格高可读文字、标准衬线数学公式、亲和矩阵、信号波形、直方图、光学路径、3D 几何原语、100 枚无黑边学术、机器人与 AI 品牌图标及 **锁定比例的真实实验媒体**，确保正交连线通透无遮挡。
3. **本地 2× 视觉审校、定点修复与导出** — 校验 XML 结构完整性，通过本地 draw.io Desktop 或无头 Chrome/Edge 离线渲染 **2× 高清预览图**，针对放大切片实施 **不扰动已验证区域的定点微调修复**，最终交付 **`.drawio` 源文件、高清 PNG 与 LaTeX 裁边矢量 PDF**，并支持在 draw.io Desktop 或 VS Code 中持续双向精修。

---

## 参与贡献

欢迎贡献无黑边学术微图标、跨学科高信息密度可编辑 `.drawio` 论文配图、离线渲染优化与文档完善。提交 Pull Request 前请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md)。

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源。
