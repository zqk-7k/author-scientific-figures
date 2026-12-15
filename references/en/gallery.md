# From study design to results

[中文画廊](../gallery.md) · [Field guide](field-guide.md) · [Library credits](../../OPEN_SOURCE.md) · [Plotting code](../../scripts/results.py)

Each example pairs a question about the design with a result a reader can verify. The SVGs are editable diagrams. The five result figures use English labels. Iris uses a public dataset. The other four examples are simulations for teaching.

## 1 · Absorbance and calibration

**What produces each calibration point?**

Follow the light to the slit and sample. The exchange of cuvettes shows that blank and sample use the same path. The absorbance equation defines the vertical axis below. The schematic shows one diffraction order.

<img src="../../assets/optics.svg" width="100%" alt="Source, grating, slit, exchangeable cuvettes, detector and absorbance equation">

[Editable methods diagram · SVG](../../assets/optics.svg)　[Results figure · PNG](../../assets/results/optics.png)　[optics()](../../scripts/results.py)

![Six mean spectra with scan-level calibration and residuals at 540 nm](../../assets/results/optics.png)

Three simulated scans at each of six concentrations yield six mean spectra from 400 to 720 nm. The calibration and residual panels retain all 18 readings at 540 nm. The zero line helps reveal any systematic departure at high concentration. Residuals equal observed minus fitted absorbance.

**Local data files**　`optics.csv` · `calibration.csv`

## 2 · Repeated river sampling

**How many sites produced nine readings?**

The river shows where the sites lie. Follow C to its three bottles and then to C1, C2 and C3 in the same row. These visits share a site. Preserve that pairing in the analysis.

<img src="../../assets/sampling-design.svg" width="100%" alt="Three river sites, three bottles from C and the site-by-visit matrix">

[Editable methods diagram · SVG](../../assets/sampling-design.svg)　[Results figure · PNG](../../assets/results/river.png)　[river()](../../scripts/results.py)

![Conductivity trajectories by site alongside changes from baseline](../../assets/results/river.png)

Trajectories retain absolute conductivity. The matrix subtracts each site’s own first visit. At C, 207, 214 and 193 µS/cm give 0, +7 and −14. Each cell contains a single simulated sample, so within-cell variability cannot be estimated.

**Local data files**　`river.csv`

## 3 · Grouped cross-validation

**Are both models tested on the same observations?**

Each row assigns nine groups to training and three to testing. Reading down each column confirms that each group is held out once. Matching the 16 observations to both predictions gives one difference in mean absolute error per group.

<img src="../../assets/validation.svg" width="100%" alt="Four folds and the calculation of paired errors for two models">

[Editable methods diagram · SVG](../../assets/validation.svg)　[Results figure · PNG](../../assets/results/validation.png)　[validation()](../../scripts/results.py)

![Cumulative errors and paired differences for all twelve groups](../../assets/results/validation.png)

The simulated data contain 192 observations. Empirical cumulative distributions summarize held-out errors. The paired plot shows MAE(B) − MAE(A) by group. Quadratic model B has lower error in eight groups and higher error in groups 04, 06, 09 and 11. The group plot reveals variation hidden in the pooled curves.

**Local data files**　`predictions.csv` · `group_mae.csv`

## 4 · Plant morphometry

**How do floral measurements become columns?**

The botanical drawing locates petals and sepals. Dimension lines define length and width for each organ. Species symbols carry through to the scatterplot. The drawing is schematic and has no physical scale.

<img src="../../assets/iris.svg" width="100%" alt="Petals, sepals, four linear dimensions and species counts">

[Editable methods diagram · SVG](../../assets/iris.svg)　[Results figure · PNG](../../assets/results/iris.png)　[iris()](../../scripts/results.py)

![Petal length and width by species, alongside cumulative sepal width](../../assets/results/iris.png)

The public Iris dataset contains 50 records per species. Some points coincide in the petal scatterplot. The right panel answers a different question. For any sepal width on the horizontal axis, the curve gives the fraction of that species at or below that width.

**Local data files**　`iris.csv`

The script uses the [scikit-learn distribution](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html), which includes corrections relative to the UCI files. The scatterplot and empirical distributions derive from these measurements. Fisher, R. A. (1936). [Iris](https://doi.org/10.24432/C56C76). [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/53/iris). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## 5 · Image segmentation and error localization

**Which local errors can a single overlap score hide?**

Compare reference and prediction on one coordinate system. Their overlap is the matched foreground. Reference-only pixels are missed and prediction-only pixels are extra. These three areas correspond to the terms in the Dice equation. The diagram illustrates the definitions.

<img src="../../assets/segmentation.svg" width="100%" alt="How mask overlap, missed pixels and extra pixels enter Dice">

[Editable methods diagram · SVG](../../assets/segmentation.svg)　[Results figure · PNG](../../assets/results/segmentation.png)　[segmentation()](../../scripts/results.py)

![Matched field, reference, Otsu mask and pixel errors](../../assets/results/segmentation.png)

One synthetic 216 × 216 field contains nine ellipses. Gaussian smoothing and Otsu thresholding yield 9,557 matched, 730 missed and 429 extra pixels, giving Dice 0.943. The error map locates misses near the dim central object. A single numerical phantom cannot establish clinical performance.

**Local data files**　`phantom.npz` · `segmentation.csv`

## Reproduce the five results

Run from the repository root. Use a new output directory. The script writes five figures in each requested format, seven CSV tables and one compressed array archive. Regenerate plots from the data when changing the analysis. Edit the methods SVGs separately and recheck every shared identifier.

~~~sh
python -m pip install -r scripts/requirements-gallery.txt
python scripts/results.py --out gallery-build --formats png svg pdf
~~~
