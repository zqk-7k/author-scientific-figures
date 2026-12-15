**简体中文** · [English](README.en.md)

# 科研论文绘图与审图

**author-scientific-figures** 是一个中英双语 Codex Skill。可以从方法段、数据表或现有图稿开始，按研究问题设计方法图、绘制结果图、核对统计和图注，最后检查投稿尺寸下的可读性。

[五组完整图例](references/gallery.md) · [14 个研究方向](references/field-guide.md) · [17 个论文图例](references/method-styles.md) · [开源库与工具分工](OPEN_SOURCE.md) · [完整指南](SKILL.md)

**脚本直接使用的开源库**　[NumPy](https://github.com/numpy/numpy) 和 [SciPy](https://github.com/scipy/scipy) 负责计算，[scikit-learn](https://github.com/scikit-learn/scikit-learn) 提供示例数据与回归模型，[scikit-image](https://github.com/scikit-image/scikit-image) 处理图像分割，[Matplotlib](https://github.com/matplotlib/matplotlib) 绘制结果图，[PyMuPDF](https://github.com/pymupdf/PyMuPDF) 预检 PDF。

## 一次光谱测量怎样变成校准点？

从[可编辑的光路图](assets/optics.svg)沿光束看过去，可以看到仪器怎样选择波长、空白和样品如何在同一光路上替换。右侧公式将光强比换算为下一幅图纵轴上的吸光度。

<img src="assets/optics.svg" width="100%" alt="波长选择、空白与样品的替换关系和吸光度计算">

[教学模拟](scripts/results.py)中每个浓度扫描三次。左图用六条平均谱呈现浓度变化，右图保留全部 18 次扫描在 540 nm 的读数和残差，读者可以直接检查重复扫描之间的差异。

![教学模拟的吸收谱、540 nm 校准点及逐次残差](assets/results/optics.png)

## 另外四组方法图与结果图

打开[完整画廊](references/gallery.md)可查看大图、设计理由、可编辑源文件和绘图数据文件名。图内统一使用英文，中文和英文各有一套图注与解读。

| 方法图 · 可编辑 SVG | 结果图 · 可复现 PNG |
|---|---|
| **河流重复采样**<br>![三处河流采样点、C 点的三个样本及地点与访问矩阵](assets/sampling-design.svg) | **电导率轨迹和相对首次访问的变化**<br>![按地点连接的电导率与相对首次访问的变化值](assets/results/river.png) |
| **分组交叉验证**<br>![四折分组留出设计和两模型配对误差的计算](assets/validation.svg) | **留出误差分布和逐组配对差值**<br>![两种模型的累积误差分布和全部十二个组的配对差值](assets/results/validation.png) |
| **植物形态测量**<br>![鸢尾花花瓣与萼片的四项测量及物种样本数](assets/iris.svg) | **花瓣长宽关系和萼片宽度分布**<br>![三个物种的花瓣长宽散点和萼片宽度累积分布](assets/results/iris.png) |
| **图像分割与误差定位**<br>![掩模重叠区域、漏检和误检与 Dice 的关系](assets/segmentation.svg) | **同视野掩模与像素误差定位**<br>![相同视野的数值图像、参考掩模、Otsu 掩模和像素误差](assets/results/segmentation.png) |

鸢尾花图使用 [Fisher 鸢尾花数据集](https://doi.org/10.24432/C56C76)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）的 [scikit-learn 版本](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html)。其余四组采用教学模拟数据。五张方法图均为原创示意。

## 怎样为自己的论文选图

同一批影像，如果研究采样代表性，就展示全景、取样位置和各区域覆盖程度。如果研究分割算法，就交代训练与测试划分，再并排展示同一视野的参考标注、预测和误差。图中保留本学科需要的比例尺、方向和分组。

- [设计方法图](references/methods.md)时结合科学插画、适用的实测素材和矢量排版，尽量避免用 Python 包办整张方法图。Python 和 R 适合绘制定量图层。示例 SVG 可直接编辑。
- 按照[证据和数据类型选图](references/evidence.md)，再做[逐面板审图](references/visual-review.md)和[投稿前检查](references/delivery.md)。
- [查找同领域论文与工具](references/examples-tools.md)。PaperBanana、Inkscape、FigureFirst、Bioicons 和 R 绘图包均属可选工具。[开源清单](OPEN_SOURCE.md)列出了仓库直接调用的库、对应函数和工具分工。

## 安装 Skill

可直接克隆到新目录，或下载仓库并解压，把包含 `SKILL.md` 的整个文件夹放到 Codex 主目录下的 `skills/author-scientific-figures`。已有同名版本时先保留本地修改。

~~~sh
git clone https://github.com/zqk-7k/author-scientific-figures.git "$HOME/.codex/skills/author-scientific-figures"
~~~

若已自定义 `CODEX_HOME`，使用其下的 `skills` 目录。重启 Codex 后可以直接尝试以下请求。

> 用 $author-scientific-figures 根据方法段画一张方法图。参考两张同领域论文图例，先给英文标注和中文图注的预览，保留可编辑矢量源文件。

> 用 $author-scientific-figures 检查这张四联图。保留 a、c，只修改 b、d。检查配对、分母、误差区间、颜色含义以及缩到单栏后能否读清。

> 用 $author-scientific-figures 按真实数据画结果图。给出每个面板的来源、分析单位和变换，核对图注与正文的数字。

## 复现画廊与检查 PDF

阅读指南和查看图片无需安装依赖。以下命令按需使用，在仓库根目录运行。两个脚本分别写入新目录。依赖安装后都可以离线运行，无需 API 密钥。

~~~sh
python -m pip install -r scripts/requirements-gallery.txt
python scripts/results.py --out gallery-build --formats png svg pdf
python -m pip install PyMuPDF
python scripts/preflight.py gallery-build/optics.pdf --out proof --width-mm 180 --min-pt 7 --min-dpi 300
~~~

[结果图脚本](scripts/results.py)会导出五张结果图及绘图数据。[预检脚本](scripts/preflight.py)生成彩色预览、灰度预览和检查报告。根据期刊要求调整示例阈值。对于整篇论文，可用 `--pages 2 5` 指定页面并省略 `--width-mm`。仍需人工读图和核对原始数据。

## 素材与隐私

转载或改编前请核对原图、字体和数据的许可。使用图像生成工具前，先核实目标期刊政策和披露要求。不要将未经授权的研究资料、参与者信息或密钥提交到公开仓库或第三方服务。
