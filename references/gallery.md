# 从研究设计到结果图

[English gallery](en/gallery.md) · [按研究方向选图](field-guide.md) · [开源库分工](../OPEN_SOURCE.md) · [结果图源代码](../scripts/results.py)

每组图都围绕一个容易误读的问题。方法图提供可编辑的矢量源，结果图展示如何核对读数。图内统一英文标注。鸢尾花使用公开测量数据，其余四组使用教学模拟数据。

## 1 · 吸收光谱与校准

**光走过哪里，校准点从哪里来？**

先让读者沿光路找到狭缝和样品，再用两个比色皿的替换关系说明空白与样品共用光路。右侧的吸光度公式把测量过程接到结果图的纵轴。光路为原理示意，仅画出一个衍射级次。

<img src="../assets/optics.svg" width="100%" alt="光源、光栅、狭缝、可交换的比色皿、检测器及吸光度的定义">

[可编辑方法图 · SVG](../assets/optics.svg)　[结果图 · PNG](../assets/results/optics.png)　[optics()](../scripts/results.py)

![六条平均吸收谱与 540 nm 的逐次扫描校准和残差](../assets/results/optics.png)

六个浓度各模拟三次扫描。左图展示 400–720 nm 的平均谱，右图保留 18 次扫描各自在 540 nm 的读数和残差。残差为观测值减去拟合值，零线便于查看高浓度端是否系统偏离。浓度水平和扫描次数需要分别报告。

**本地导出数据**　`optics.csv` · `calibration.csv`

## 2 · 河流重复采样

**九次测量来自几个地点？**

河流分支明确地点关系。沿 C 点的引线找到三个采样瓶，再看矩阵中同一行的 C1、C2、C3。三次访问共享同一个地点，后续作图要保留这层配对。

<img src="../assets/sampling-design.svg" width="100%" alt="三处河流采样点、C 点的三个样本及地点与访问矩阵">

[可编辑方法图 · SVG](../assets/sampling-design.svg)　[结果图 · PNG](../assets/results/river.png)　[river()](../scripts/results.py)

![按地点连接的电导率与相对首次访问的变化值](../assets/results/river.png)

模拟电导率的折线保留各地点的绝对水平，右侧矩阵展示相对该地点首次访问的变化。C 点从 207 到 214 再到 193 µS/cm，与右侧的 0、+7、−14 对应。每个格子只有一个样本，因此没有画重复测量的误差条。

**本地导出数据**　`river.csv`

## 3 · 分组交叉验证

**模型比较是否使用同一批留出观测？**

横向读每一折，九组训练、三组测试。纵向读每一列，同一组只参加一次测试。右侧对齐观测值和两套预测的顺序，再将每组 16 次观测汇总成一个平均绝对误差差值。

<img src="../assets/validation.svg" width="100%" alt="四折分组留出设计和两模型配对误差的计算">

[可编辑方法图 · SVG](../assets/validation.svg)　[结果图 · PNG](../assets/results/validation.png)　[validation()](../scripts/results.py)

![两种模型的累积误差分布和全部十二个组的配对差值](../assets/results/validation.png)

模拟数据共 192 行。左图比较两种模型留出绝对误差的经验累积分布。右图使用组内配对差值 MAE(B) − MAE(A)。二次模型 B 在 8 组误差较小，在第 04、06、09、11 组较大。两幅图分别回答总体分布和组间差异问题。

**本地导出数据**　`predictions.csv` · `group_mae.csv`

## 4 · 植物形态测量

**花瓣和萼片的尺寸如何进入数据表？**

用解剖示意定位花瓣和萼片，分别标注长度与宽度。结果图沿用三种物种的颜色和点形。示意图不按比例绘制，无法从图上量取实际长度。

<img src="../assets/iris.svg" width="100%" alt="鸢尾花花瓣与萼片的四项测量及物种样本数">

[可编辑方法图 · SVG](../assets/iris.svg)　[结果图 · PNG](../assets/results/iris.png)　[iris()](../scripts/results.py)

![三个物种的花瓣长宽散点和萼片宽度累积分布](../assets/results/iris.png)

公开 Iris 数据包含三个物种各 50 条记录。左图查看花瓣长度与宽度的联合分布，部分点坐标重合。右图单独比较萼片宽度。在横轴任选宽度，曲线高度表示该物种中萼片宽度不超过该值的比例。

**本地导出数据**　`iris.csv`

脚本读取 [scikit-learn 随附的校订版本](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html)，据此绘制散点和经验累积分布。 Fisher, R. A. (1936). [Iris](https://doi.org/10.24432/C56C76). [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/53/iris). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## 5 · 图像分割与误差定位

**一个重叠分数会掩盖哪些局部误差？**

在同一坐标系比较参考区域与预测区域。重叠处是命中的前景，只有参考区域覆盖的部分为漏检，只有预测区域覆盖的部分为误检。将这三块区域与 Dice 公式逐项对应。方法图只演示定义。

<img src="../assets/segmentation.svg" width="100%" alt="掩模重叠区域、漏检和误检与 Dice 的关系">

[可编辑方法图 · SVG](../assets/segmentation.svg)　[结果图 · PNG](../assets/results/segmentation.png)　[segmentation()](../scripts/results.py)

![相同视野的数值图像、参考掩模、Otsu 掩模和像素误差](../assets/results/segmentation.png)

在同一幅 216 × 216 像素的数值图像里构造九个椭圆，平滑后进行 Otsu 阈值分割。命中 9,557 像素，漏检 730 像素，误检 429 像素，Dice 为 0.943。误差图能定位中央偏暗区域的漏检。该案例只有一幅模拟图像，不能据此评价临床性能。

**本地导出数据**　`phantom.npz` · `segmentation.csv`

## 复现五组结果图

在仓库根目录运行以下命令，使用新的输出目录。每种指定格式会得到五张结果图，同时生成七份 CSV 和一个压缩数组文件。变更分析时从数据重新绘图。方法图的 SVG 可独立编辑，改后要检查分组、计量单位和编号是否继续对应。

~~~sh
python -m pip install -r scripts/requirements-gallery.txt
python scripts/results.py --out gallery-build --formats png svg pdf
~~~
