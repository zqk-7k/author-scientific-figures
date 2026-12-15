# 科研论文绘图与审图

**author-scientific-figures** 是一个中文 Codex Skill，适用于跨学科论文的方法图、实验图、统计图、组合图与投稿前检查。可以从一张已有的图开始，也可以从方法段、原始数据和读者需要看懂的问题开始。

[按论文方向选画法](references/field-guide.md) · [17 个方法图图例](references/method-styles.md) · [绘制方法](references/methods.md) · [实测数据和选图](references/evidence.md) · [审图与修改](references/visual-review.md) · [工具与同行实例](references/examples-tools.md) · [投稿检查](references/delivery.md)

先确定这篇论文要读者相信什么，再分别选择方法图和结果图。同样是影像数据，研究采样代表性时，适合用全景与局部框选说明取样，再展示各区域的覆盖差异。研究分割算法时，更有用的是训练与独立验证的划分，以及原图、标注、预测和误差的同视野对照。两种研究都可以保留学科惯用的比例尺、通道和方向。

## 一幅方法图怎样讲清设计

![可编辑的河流采样设计示意图](assets/sampling-design.svg)

[打开分层 SVG 示例](assets/sampling-design.svg)。这是一幅假设的采样设计图，用来说明空间位置、采样时点和矩阵之间的关系。可用 Inkscape 等矢量编辑器修改。替换研究对象时，矩阵、编号与对应关系也要跟着核对。

方法图优先结合科研插画、真实观测和矢量排版，尽量避免用 Python 包办整幅方法图。Python、R 或领域工具可以生成可复现的曲线、统计量和数据图层。没有插画条件时，直接使用可编辑的 SVG 示意。独立结果图按证据和分析任务选工具。

## 安装

下载仓库并解压，将包含 `SKILL.md` 的整个目录命名为 `author-scientific-figures`，放入 Codex 的 skills 目录。保留 `agents`、`assets`、`references` 和 `scripts` 子目录。使用默认的个人目录时也可以直接克隆。

~~~sh
git clone https://github.com/zqk-7k/author-scientific-figures.git "$HOME/.codex/skills/author-scientific-figures"
~~~

若自定义了 `CODEX_HOME`，使用其下的 `skills` 目录。已有同名自定义版本时，先保留本地修改。重启 Codex 后，在对话里用 `$author-scientific-figures` 调用。

## 可以直接试的请求

> 用 $author-scientific-figures 根据方法段画一张方法图。先判断哪一步最容易误读，参考两张真实同行图例，再交付英文标注、可编辑矢量源和中文图注。先给预览。

> 用 $author-scientific-figures 检查这张四联图。保留 a、c，只修改 b、d。检查配对、分母、误差区间、颜色含义以及缩到单栏后能否读清。

> 用 $author-scientific-figures 按真实数据画结果图。给出每个面板的来源、分析单位和变换，核对图注与正文的数字。

## 可选的本地 PDF 预检

只有 [预检脚本](scripts/preflight.py) 需要 Python 和 PyMuPDF。以下示例在仓库根目录运行，假设待检文件为独立图件，输出目录尚不存在。

~~~sh
python -m pip install PyMuPDF
python scripts/preflight.py Fig1.pdf --out proof --width-mm 180 --min-pt 7 --min-dpi 300
~~~

脚本在本地生成彩色预览、灰度预览和检查报告。数值仅作试排示例，按期刊要求调整。对于整篇论文，可用 `--pages 2 5` 指定页面并省略 `--width-mm`。检查报告不能替代读图或原始数据核验。

## 素材与隐私

图例索引链接到论文原图和图注。原图、字体与第三方素材的许可分别适用，转载前请核对。图像生成工具属于可选项，使用时应核实目标期刊政策和披露要求。不要在公开仓库、提示词或第三方服务中提交未经授权的研究资料、参与者信息或密钥。
