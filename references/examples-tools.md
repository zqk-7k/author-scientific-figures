# 寻找同领域论文和可改造的开源实例

## 从当前论文出发查图

1. 从题目、摘要、数据字典和主要终点提取研究对象、取样层级、对照、方法和读者任务。分别构造“同领域同实验”“同统计设计”“同目标期刊近期原著”三组检索。优先用已有参考文献、数据原论文和目标期刊近期公开全文，再看跨领域表达技巧。用户要求只用本地资料时限定在提供的材料中。
2. 使用学科词与图形任务组合检索。检索时只用公开关键词。可参考以下组合替换核心词。
   - 临床研究可用 `multicentre external validation calibration plot patient cohort`。
   - 显微或组织影像可用 `immunofluorescence matched fields scale bar quantification`。
   - 材料实验可用 `in situ diffraction operando peak shift residual profile`。
   - 机器学习可用 `domain generalization leave one site out ablation architecture`。
   - 工程仿真可用 `finite element validation full field strain experiment residual map`。
   - 地学可用 `regional anomaly map uncertainty common colour scale`。
   - 社科可用 `event study coefficient plot reference period confidence intervals`。
3. 在 [PubMed Central](https://pmc.ncbi.nlm.nih.gov/)、[Europe PMC](https://europepmc.org/)、[PLOS](https://journals.plos.org/)、[arXiv](https://arxiv.org/)、[CVF Open Access](https://openaccess.thecvf.com/) 或期刊网站打开原文。用图注关键词定位图号，放大查看完整面板、材料与方法。只有摘要时不评价其图面。预印本与正式版本分开记录。
4. 按需要选少量互补范例。例如一篇借鉴实验设计，一篇借鉴数据表达，一篇借鉴印刷版式。来源要可靠、能看清图和图注，优先于单纯追求刊名。若涉及当前政策，查目标期刊作者指南原页，记录查询日期和要求的适用范围。
5. 每个候选记录“文献和原文链接、图号、图在回答什么、可以借鉴的具体关系、有哪些条件不同、本研究怎么画”。若用户要求找图，交付这张对照表和推荐理由。区分亲眼查过的面板、只核过的图注及未访问的候选链接。若图序或 DOI 不确定，说明缺口。
6. 将借鉴转成操作，例如“原图以同一受试者编号串联影像与量化，本图改用标本编号，保留同一视野和标尺，按患者而非像素统计”。不要直接复制图片、标志性插画、原图数据或没有依据的类别。复用和改编需单独核实权利。

## 可用来练习读图的文献

要找方法图，请先按 [方法图选型与 17 个论文图例](method-styles.md) 确定阅读任务，再找与当前学科和实验设计贴近的例子。

这些是教学入口。新任务仍应检索真正同领域的研究。

| 原文 | 建议定位 | 学习重点 |
|---|---|---|
| [Weissgerber 等，PLOS Biology](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128) | 图 1 | 同一柱状摘要可对应不同分布，考虑如何保留个体信息 |
| [Creating clear and informative image-based figures](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3001161) | 图 2 | 影像信号与文字、箭头、颜色如何共存 |
| [Saito 与 Rehmsmeier，PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432) | 图 5 | 同一分类问题在类别比例变化下怎样选择图形 |
| [Attention Is All You Need](https://arxiv.org/pdf/1706.03762) | 图 1 | 共享模块、不同支路、重复次数的表示，注意不能照搬网络结构 |
| [RamanSPy](https://pmc.ncbi.nlm.nih.gov/articles/PMC11140669/) | 图 1 | 从方法流程中识别操作层次，按本研究保留必要节点 |
| [Blake 等，食管拉曼多中心研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC11523930/) | 图 1 | 比较分组均值和变异，核对预处理和单位后再考虑迁移 |

## 直接调用的开源库

[结果图脚本](../scripts/results.py) 调用 NumPy、SciPy、Matplotlib、scikit-learn 和 scikit-image。[PDF 预检](../scripts/preflight.py) 调用 PyMuPDF。见 [工具分工与上游项目](../OPEN_SOURCE.md) 和 [画廊](gallery.md)。

## 可选工具与实例索引

按需要选用。先看维护状态、示例、许可、依赖与本地环境。公开仓库内的论文插图、字体、数据和代码可能适用不同许可。不要把使用工具的授权等同于上传稿件、花费 API 额度或发布数据的授权。

| 任务 | 仓库或资源 | 借鉴重点 |
|---|---|---|
| 整体审图 | [Ten Simple Rules](https://github.com/rougier/ten-rules) · [论文](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003833) | 比较同一信息的不同画法 |
| 细节、排版、图形编程 | [Scientific Visualization](https://github.com/rougier/scientific-visualization-book) | 从示例回看 Matplotlib 实现，挑选需要的轴、字、层次 |
| 组图设计 | [Fundamentals of Data Visualization 源码](https://github.com/clauswilke/dataviz) · [多面板章节](https://clauswilke.com/dataviz/multi-panel-figures.html) | 学习何时共用坐标与图例 |
| 期刊印刷参考 | [Nature 图形指南](https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/) | 依据最终版面反推字号、对比度、文件类型，具体数值勿套用其他期刊 |
| 方法图概念 | [PaperBanana 原仓库](https://github.com/dwzhu-pku/PaperBanana) | 探索布局、视觉批评与局部构思，核对实际可用的模型和调用费用 |
| 流程草图 | [Mermaid](https://github.com/mermaid-js/mermaid) · [Graphviz](https://graphviz.org/) | 先校正数据依赖与读图方向，成图再精排 |
| 矢量与数据层 | [Inkscape](https://gitlab.com/inkscape/inkscape) · [FigureFirst](https://github.com/FlyRanch/figurefirst) | 用 SVG 划定区域，程序填入真实图层，保持图文可编辑 |
| 科研插画与符号 | [Bioicons](https://github.com/duerrsimon/bioicons) · [Servier Medical Art](https://smart.servier.com/) | 按具体素材核对许可和署名，匹配观察角度、线宽与比例 |
| 三维示意与装配 | [Blender](https://www.blender.org/) · [FreeCAD](https://github.com/FreeCAD/FreeCAD) | 按真实结构确定视角、剖切位置、装配轴与需要说明的简化 |
| 显微图像与区域核对 | [Fiji](https://fiji.sc/) · [QuPath](https://github.com/qupath/qupath) | 检查真实图像、颜色通道、标尺和区域坐标，再合成矢量标注 |
| Python 定量作图 | [Matplotlib](https://github.com/matplotlib/matplotlib) · [示例库](https://matplotlib.org/stable/gallery/index.html) · [SciencePlots](https://github.com/garrettj403/SciencePlots) | 显式控制尺寸、字体和导出。样式包检查 TeX 依赖和字体覆盖 |
| R 统计与组图 | [ggplot2](https://github.com/tidyverse/ggplot2) · [patchwork](https://github.com/thomasp85/patchwork) · [ggrepel](https://github.com/slowkow/ggrepel) | 分层映射、组合轴与标签避让。检查标签是否被自动隐藏 |
| 连续色图 | [cmcrameri](https://github.com/callumrollo/cmcrameri) | 选择感知均匀色图，核对方向、零点和截断 |
| 影像与多维数据 | [napari](https://github.com/napari/napari) | 检查图层、空间尺度、掩膜与同一视野 |
| 化学与材料 | [RDKit](https://github.com/rdkit/rdkit) · [RamanSPy](https://github.com/barahona-research-group/RamanSPy) | 结构式渲染、信号分布。采用论文真实分析参数 |
| 高维矩阵和组学 | [ComplexHeatmap](https://github.com/jokergoo/ComplexHeatmap) · [ggtree](https://github.com/YuLab-SMU/ggtree) | 行列注释、树结构与分组对应 |
| 物理和工程 | [PyVista](https://github.com/pyvista/pyvista) | 网格、截面、矢量场及相机位置的可复现设置 |
| 地图与空间 | [GeoPandas](https://github.com/geopandas/geopandas) | 核对坐标参考系、空间连接和底图来源 |

政策查询可从 [Elsevier 期刊生成式 AI 政策](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals) 等出版商页面进入，再核对具体期刊。出版社的通用页面不能替代实际投稿要求。
