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
      <h3>内置 30 幅顶会视觉范例与开放可组合审美</h3>
      以 <strong>30 幅精选顶会科研范例</strong> 锚定视觉审美基准，覆盖方法总览、数学机理、神经回路、3D 几何、硬件架构与分布式系统。<strong>字体层级、色彩体系、容器框架、圆角几何与连线语法自由组合</strong>，摆脱千篇一律的僵化模板。
    </td>
    <td width="50%" valign="top">
      <h3>落笔前的交互式视觉导演协同</h3>
      在生成图形之前先行开展高信息密度的结构化视觉对齐，明确 <strong>叙事拓扑、画幅尺度、字体家族、色温对比、边框语言与领域微组件</strong>，将论文手稿、实验素材与代码库转化为高度契合稿件气质的原创插图。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>90 枚无黑边学术与官方 AI 品牌图标 + 100% 原生可编辑文字</h3>
      内置 <strong>90 枚无黑边纯色学术微图标与纯墨算子符号</strong>，涵盖 <strong>7 枚官方 AI 与机器学习生态品牌标识</strong>；全部文字与 <strong>标准衬线数学公式均为原生可编辑矢量</strong>，在 draw.io 与导出 PDF 中始终保持清晰锐利、可自由选改。
    </td>
    <td width="50%" valign="top">
      <h3>本地 2&times; 高清视觉审校与定点自动修复</h3>
      依托本地 draw.io Desktop 或无头 Chrome/Edge 离线渲染 <strong>2&times; 高清预览图</strong>，对局部放大切片逐项审校可读性、对齐精度、连线避让与图层遮挡，并实施 <strong>不扰动既有优质区域的定点微调修复</strong>，高效支撑投稿冲刺与审稿返修。
    </td>
  </tr>
</table>

---

## 作品展示

优秀的科研视觉表达 **贯通全景双栏方法总览图与紧凑聚焦的算子、机理及硬件剖析图**，从不受限于单一固定版式。以下 **12 幅作品均为 `drawio-diagram-builder` 原创绘制的 100% 原生可编辑 `.drawio` 科研配图**，涵盖 **12 种截然不同的视觉风格与图表类型**。点击任意 `.drawio` 源文件链接，即可在 draw.io 中原生打开并修改每一处模块、矩阵单元、数学公式、信号波形与连接路径。

### 1. OmniRoute — 带放大视锥的多面板视听门控架构

将 **跨模态宏观总览面板** 与虚线视锥关联的局部放大解剖视图融为一体，以 **高对比粗体无衬线层级与锐利纯黑结构线** 统领全局，自然嵌入锁定比例的机器人视频帧序列与双尺度音频波形。
[可编辑 `.drawio` 源文件](./examples/prism_multimodal_router.drawio)

<img src="./assets/showcase/prism_multimodal_router.png" width="100%" alt="OmniRoute 带放大视锥的多面板视听门控架构" />

### 2. CodeForge-RL — 两阶段冷启动蒸馏与执行验证强化学习管线

在 **舒展纯白画布上以暖调编辑排版** 呈现两阶段代码模型后训练流程，借助 **下划线阶段标题** 与 **真实代码仓库上下文、执行轨迹及多目标验证卡片**，清晰贯穿自左向右的严格因果闭环。
[可编辑 `.drawio` 源文件](./examples/verifiable_code_rl_pipeline.drawio)

<img src="./assets/showcase/verifiable_code_rl_pipeline.png" width="100%" alt="CodeForge-RL 两阶段冷启动蒸馏与执行验证强化学习管线" />

### 3. SpecMem — 谱基挖掘与在线子空间对齐机制

依托 **瑞士风格利落零圆角直角几何** 与 **全衬线学术排版**，以极高信息密度精密整合 **灰度亲和矩阵、连续渐变色标、谱能量直方图以及斜纹谱基条带**，精准表达在线子空间对齐机制。
[可编辑 `.drawio` 源文件](./examples/spectral_memory_mechanism.drawio)

<img src="./assets/showcase/spectral_memory_mechanism.png" width="100%" alt="SpecMem 谱基挖掘与在线子空间对齐机制" />

### 4. HybGraph-SSM — 层次化双路径图–状态空间主干解剖

以 **极简克制的纯衬线学术视觉语言** 刻画双路径主干网络，通过 **垂直长虚线分割留白画布**，利落组织 **堆叠分式张量维度标注、残差跳跃环路以及内嵌局部与全局拓扑微图**。
[可编辑 `.drawio` 源文件](./examples/hybrid_state_transformer.drawio)

<img src="./assets/showcase/hybrid_state_transformer.png" width="100%" alt="HybGraph-SSM 层次化双路径图–状态空间主干解剖" />

### 5. SkillWeave — 训练与部署分离的持续具身操控策略

在持续任务时间轴中 **严格锁定原始比例嵌入真实机械臂操控照片**，有机结合 **Voronoi 技能聚类分布图**、色彩分明的 **冻结与可训练蝴蝶结适配器** 以及清晰区分训练与部署态的 **可切换巩固放大视图**。
[可编辑 `.drawio` 源文件](./examples/embodied_continual_policy.drawio)

<img src="./assets/showcase/embodied_continual_policy.png" width="100%" alt="SkillWeave 训练与部署分离的持续具身操控策略" />

### 6. FlashScout — 块自适应分组查询稀疏注意力算子内核

聚焦 **核心算子内部计算流解剖**，在 **极净黑白学术墨线基线** 之上以 **单一祖母绿焦点路径** 醒目标示块自适应稀疏索引分支，整合堆叠多头潜在向量、旋转位置编码与 **内联 top-k 得分直方图**。
[可编辑 `.drawio` 源文件](./examples/dynamic_kv_indexer_kernel.drawio)

<img src="./assets/showcase/dynamic_kv_indexer_kernel.png" width="100%" alt="FlashScout 块自适应分组查询稀疏注意力算子内核" />

### 7. MatrixFlow — 双流神经状态回路与特征子模块

构建 **精密机理神经回路图**，按 **令牌流、状态流、读取与写入通路对信号导线实施语义分色编码**，以通透明晰的走线层级逐一拆解核心门控与循环状态子模块。
[可编辑 `.drawio` 源文件](./examples/neural_circuit_mechanisms.drawio)

<img src="./assets/showcase/neural_circuit_mechanisms.png" width="100%" alt="MatrixFlow 双流神经状态回路与特征子模块" />

### 8. TensorCXL — 异构 CXL 近存脉动阵列加速器

采用 **深海蓝零圆角直角硬件框图语言** 搭配 **高辨识度大号粗体衬线标签**，规整排布阵列化近存脉动计算通道，并清晰分层刻画 **跨设备数据、片内数据与控制三套独立总线层级**。
[可编辑 `.drawio` 源文件](./examples/hetero_cxl_accelerator.drawio)

<img src="./assets/showcase/hetero_cxl_accelerator.png" width="100%" alt="TensorCXL 异构 CXL 近存脉动阵列加速器" />

### 9. SciCorpus-Engine — 三阶段多模态科学语料治理引擎

以 **柔和径向焦晕视觉锚点** 贯穿三阶段多模态科学语料治理流程，融合 **斜纹填充数据池卡片**、指标驱动的难例筛选闭环、编号阶段导引以及 **纯色无黑边现代扁平图标**。
[可编辑 `.drawio` 源文件](./examples/omnidoc_curation_engine.drawio)

<img src="./assets/showcase/omnidoc_curation_engine.png" width="100%" alt="SciCorpus-Engine 三阶段多模态科学语料治理引擎" />

### 10. WaveBook — 双路径时序码本预测与在线精修框架

借助 **无边框冷灰阶段衬板** 串联双路径时间序列预测与在线精修流程，在同一紧凑画幅内自然融合 **锐利的多通道内联信号波形**、量化码本查表单元以及 **有机形态的隐空间聚类包络**。
[可编辑 `.drawio` 源文件](./examples/temporal_codebook_forecaster.drawio)

<img src="./assets/showcase/temporal_codebook_forecaster.png" width="100%" alt="WaveBook 双路径时序码本预测与在线精修框架" />

### 11. IsoField — 自适应 3D 等轴测场景分解与编码树合成

以 **低饱和矿物色调的 3D 等轴测棱柱、堆叠特征片层与专家圆柱算子** 承接 **真实多视角 RGB 图像与 3D 点云重建结果**，借虚线投射视锥向下展开 **相似度图向层次编码树的约简演进过程**。
[可编辑 `.drawio` 源文件](./examples/isometric_3d_scene_pipeline.drawio)

<img src="./assets/showcase/isometric_3d_scene_pipeline.png" width="100%" alt="IsoField 自适应 3D 等轴测场景分解与编码树合成" />

### 12. KVFabric — 预填充与解码分离集群及弹性 RDMA 内存织网

在纯净白底上以 **利落的点划线架构泳道** 界定全局前缀路由、**2.5D 堆叠预填充与解码 GPU 算力池** 及跨越共享 RDMA 织网的 **HBM / DRAM / NVMe 分层存储阵列**，并在右侧配以清晰的 **SLO 约束优化括号**。
[可编辑 `.drawio` 源文件](./examples/disaggregated_gpu_serving.drawio)

<img src="./assets/showcase/disaggregated_gpu_serving.png" width="100%" alt="KVFabric 预填充与解码分离集群及弹性 RDMA 内存织网" />

---

## 工作流程

[可编辑 `.drawio` 源文件](./examples/skill_architecture.drawio)

<img src="./assets/showcase/architecture.png" width="100%" alt="drawio-diagram-builder 端到端工作流程" />

1. **交互式审美对齐** — 解析您的论文手稿、代码库、真实实验图像或可选参考图，结合内置 30 幅顶会范例库，在落笔前协同锁定 **拓扑结构、字体层级、色彩体系、边框语言、几何轮廓与信息密度**。
2. **可组合矢量合成** — 按严谨栅格构建 **原生 `.drawio` 图模型**，精准排布标准衬线数学公式、亲和矩阵、信号波形、直方图、3D 几何原语、无黑边学术与 AI 品牌图标及 **锁定比例的真实实验媒体**，确保正交连线通透无遮挡。
3. **本地 2× 视觉审校、定点修复与导出** — 校验 XML 结构完整性，通过本地 draw.io Desktop 或无头 Chrome/Edge 离线渲染 **2× 高清预览图**，针对放大切片实施 **不扰动已验证区域的定点微调修复**，最终交付 **`.drawio` 源文件、高清 PNG 与 LaTeX 裁边矢量 PDF**，并支持在 draw.io Desktop 或 VS Code 中持续双向精修。

---

## 参与贡献

欢迎贡献无黑边学术微图标、跨学科原创可编辑 `.drawio` 论文配图、离线渲染优化与文档完善。提交 Pull Request 前请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md)。

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源。
