# 开源库与工具分工 · Open-source libraries and credits

[中文使用指南](SKILL.md) · [English guide](references/en/guide.md) · [图例](references/gallery.md) · [Gallery](references/en/gallery.md)

## 脚本直接调用的库 · Direct dependencies

阅读指南、查看图片和编辑方法图 SVG 都可以独立进行。复现结果图时安装前五项。检查 PDF 单独安装最后一项。

Reading the guides and viewing the gallery require no Python packages. The results script imports the first five libraries. The independent PDF check uses the sixth.

| 上游项目 · Project | 仓库中的实际用途 | What runs here | 代码 · Code |
|---|---|---|---|
| [NumPy](https://github.com/numpy/numpy) | 组织测量矩阵，生成带固定种子的模拟数据，计算差值与像素计数 | Arrays, seeded simulation, paired changes and pixel counts | [results.py](scripts/results.py) · `river`, `optics`, `validation`, `iris`, `segmentation` |
| [SciPy](https://github.com/scipy/scipy) | 在 540 nm 拟合校准直线，对数值图像做高斯平滑 | Least-squares calibration and Gaussian filtering | [results.py](scripts/results.py) · `linregress`, `gaussian_filter` |
| [Matplotlib](https://github.com/matplotlib/matplotlib) | 绘制五组结果，排版图例、量纲、坐标和误差图，导出 PNG、SVG、PDF | Quantitative panels, axes, legends and file export | [results.py](scripts/results.py) · `spread`, `savefig` |
| [scikit-learn](https://github.com/scikit-learn/scikit-learn) | 读取鸢尾花数据，按预设分组切分，拟合线性和二次回归 | Iris data, grouped folds and polynomial regression | [results.py](scripts/results.py) · `load_iris`, `PredefinedSplit`, `PolynomialFeatures`, `LinearRegression` |
| [scikit-image](https://github.com/scikit-image/scikit-image) | 构造椭圆区域，核对连通域，计算 Otsu 阈值 | Synthetic regions, connected components and threshold selection | [results.py](scripts/results.py) · `ellipse`, `label`, `threshold_otsu` |
| [PyMuPDF](https://github.com/pymupdf/PyMuPDF) | 在指定印刷宽度检查 PDF 字号和位图分辨率，生成彩色与灰度预览 | Text size and raster resolution at print width, colour and greyscale proofs | [preflight.py](scripts/preflight.py) · `pymupdf` / `fitz` |

[结果图依赖文件 · Gallery requirements](scripts/requirements-gallery.txt) 给出安装范围。下列命令在仓库根目录运行，输出目录应为新目录。安装依赖后，示例使用本地数据，不需要 API 密钥。

Run from the repository root with fresh output directories. After installation, the examples run offline without an API key. The requirement ranges allow library updates. Fonts and rendering may vary across systems.

~~~sh
python -m pip install -r scripts/requirements-gallery.txt
python scripts/results.py --out gallery-build --formats png svg pdf
python -m pip install PyMuPDF
python scripts/preflight.py gallery-build/optics.pdf --out proof --width-mm 180 --min-pt 7 --min-dpi 300
~~~

## 设计时可选用的工具 · Optional design tools

以下项目供作者按任务选用。仓库脚本没有调用它们，也没有打包它们的程序、模型、图标或字体。方法图示例由可编辑的 SVG 图形与文字组成。

These projects are workflow suggestions. The scripts do not invoke them or include their software, models, artwork or fonts. The methods examples use editable SVG shapes and text.

| 项目 · Project | 适合的环节 | When to use it |
|---|---|---|
| [PaperBanana](https://github.com/dwzhu-pku/PaperBanana) | 探索方法图构图，比较阅读顺序和局部放大方案。先核查服务费用、数据权限和期刊政策 | Explore layouts and alternative reading orders. Check provider costs, permissions and journal policies first. |
| [Mermaid](https://github.com/mermaid-js/mermaid) · [Graphviz](https://graphviz.org/) | 梳理数据流向、分支和依赖关系 | Sketch dependencies, branching and data flow. |
| [Inkscape](https://gitlab.com/inkscape/inkscape) · [FigureFirst](https://github.com/FlyRanch/figurefirst) | 调整矢量版式，在预留位置嵌入定量图层 | Edit SVG layouts and place quantitative panels in reserved regions. |
| [Bioicons](https://github.com/duerrsimon/bioicons) · [Blender](https://www.blender.org/) · [FreeCAD](https://github.com/FreeCAD/FreeCAD) | 绘制科学对象、设备和空间结构，使用图标时逐项核对授权 | Illustrate objects, instruments and spatial relationships. Check each asset’s licence. |
| [Fiji](https://fiji.sc/) · [QuPath](https://github.com/qupath/qupath) · [napari](https://github.com/napari/napari) | 核查图像通道、视野、掩模和比例尺 | Inspect channels, masks, matched fields and scale bars. |
| [ggplot2](https://github.com/tidyverse/ggplot2) · [patchwork](https://github.com/thomasp85/patchwork) · [ggrepel](https://github.com/slowkow/ggrepel) | 在 R 中绘图、组合面板、减少标注重叠 | Plot in R, compose panels and position labels. |
| [RDKit](https://github.com/rdkit/rdkit) · [RamanSPy](https://github.com/barahona-research-group/RamanSPy) · [GeoPandas](https://github.com/geopandas/geopandas) | 分别处理化学结构、拉曼光谱和地理数据 | Work with chemical structures, Raman spectra and geographic data, respectively. |

更多领域工具和论文图例见[中文选型指南](references/examples-tools.md)和[英文选型指南](references/en/examples-tools.md)。The [English tool guide](references/en/examples-tools.md) lists further specialist software and published examples.

## 数据与图形出处 · Data and artwork

鸢尾花案例使用 [scikit-learn 随附版本](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html)，从中绘制散点和经验累积分布。该版本与 UCI 原始文件有少量记录差异。其余四组结果由脚本构造，用于教学。所有方法图均为本仓库绘制的示意图。指南中的同行论文保留原文链接，图片权利归各自权利人。

The Iris example transforms the [scikit-learn copy](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html) into a scatterplot and empirical distributions. This copy has minor corrections relative to the UCI files. The remaining four examples use simulated data. The methods diagrams are original schematics. The guides link to published figures at their sources.

**Iris** · Fisher, R. A. (1936). [Iris](https://doi.org/10.24432/C56C76) [Dataset]. [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/53/iris). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
