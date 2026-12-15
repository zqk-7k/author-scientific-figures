[简体中文](README.md) · **English**

# Scientific figures for research papers

**author-scientific-figures** is a bilingual Codex skill for designing methods diagrams, plotting measurements, reviewing statistical figures and preparing artwork for publication. Start with a methods section, a dataset or a draft figure. The research question determines the layout.

[Five illustrated examples](references/en/gallery.md) · [14 research areas](references/en/field-guide.md) · [17 published examples](references/en/method-styles.md) · [Open-source credits](OPEN_SOURCE.md) · [Full guide](references/en/guide.md)

**Libraries used by the scripts**　[NumPy](https://github.com/numpy/numpy) and [SciPy](https://github.com/scipy/scipy) handle the calculations. [scikit-learn](https://github.com/scikit-learn/scikit-learn) provides the Iris data and regression models. [scikit-image](https://github.com/scikit-image/scikit-image) handles image segmentation. [Matplotlib](https://github.com/matplotlib/matplotlib) draws the results. [PyMuPDF](https://github.com/pymupdf/PyMuPDF) checks the PDF.

## How does a measurement become a calibration point?

The [editable optical diagram](assets/optics.svg) shows how the instrument selects a wavelength and how a sample replaces the blank in the same beam. The intensity ratio defines the absorbance plotted below.

<img src="assets/optics.svg" width="100%" alt="Optical path, blank and sample exchange, and absorbance">

The [simulation](scripts/results.py) has three scans per concentration. Averaging makes six spectra legible. Plotting all 18 readings in the calibration and residual panels preserves the variation between scans.

![Simulated mean spectra, 540 nm calibration and signed residuals](assets/results/optics.png)

## Four more designs and their results

Open the [full gallery](references/en/gallery.md) for large figures, interpretation, editable methods artwork and data file names. The plots use English labels. Both languages include captions and instructions.

| Methods · editable SVG | Results · reproducible PNG |
|---|---|
| **Repeated river sampling**<br>![Three river sites, three bottles from C and the site-by-visit matrix](assets/sampling-design.svg) | **Site trajectories and changes from baseline**<br>![Conductivity trajectories by site alongside changes from baseline](assets/results/river.png) |
| **Grouped cross-validation**<br>![Four folds and the calculation of paired errors for two models](assets/validation.svg) | **Held-out errors and paired differences**<br>![Cumulative errors and paired differences for all twelve groups](assets/results/validation.png) |
| **Plant morphometry**<br>![Petals, sepals, four linear dimensions and species counts](assets/iris.svg) | **Petal dimensions and sepal width**<br>![Petal length and width by species, alongside cumulative sepal width](assets/results/iris.png) |
| **Image segmentation and error localization**<br>![How mask overlap, missed pixels and extra pixels enter Dice](assets/segmentation.svg) | **Matched masks and pixel errors**<br>![Matched field, reference, Otsu mask and pixel errors](assets/results/segmentation.png) |

The Iris plots use the [scikit-learn copy](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html) of [Fisher’s Iris dataset](https://doi.org/10.24432/C56C76) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The other four datasets are simulated for teaching. All five methods diagrams are original schematics.

## Choosing a figure for a paper

The same images can support different questions. To explain sampling, show the full field, selected regions and coverage. To evaluate segmentation, show the split between training and test data, then align the reference, prediction and errors on the same field. Preserve the units, orientation and grouping that matter to the reader.

- [Design a methods figure](references/en/methods.md) with scientific illustration, appropriate observations and editable vector layout. Use Python or R for data-derived layers. The example SVGs can be edited without running Python.
- [Choose evidence and plots](references/en/evidence.md), [review figures](references/en/visual-review.md) and [prepare files for submission](references/en/delivery.md).
- [Find published examples and tools](references/en/examples-tools.md). PaperBanana, Inkscape, FigureFirst, Bioicons and the R packages are optional workflow suggestions. See the [dependency and credit tables](OPEN_SOURCE.md) for the exact functions used.

## Install the skill

Clone into a fresh directory or download the repository and place the complete folder containing `SKILL.md` under `skills/author-scientific-figures` in your Codex home. Preserve local edits before replacing an existing copy.

~~~sh
git clone https://github.com/zqk-7k/author-scientific-figures.git "$HOME/.codex/skills/author-scientific-figures"
~~~

If you set `CODEX_HOME`, use its `skills` directory. Restart Codex and try one of these prompts.

> Use $author-scientific-figures to design a methods figure from this paragraph. Find two relevant examples in my field. Show a preview with English labels and a Chinese caption. Keep the vector source editable.

> Use $author-scientific-figures to revise panels b and d only. Check paired observations, denominators, intervals and colour meanings at single-column width.

> Use $author-scientific-figures to plot these measurements. Trace each panel to its data and analysis unit. Verify the numbers against the caption and text.

## Reproduce the gallery and check a PDF

Reading the guides and viewing figures require no setup. Run the optional commands below from the repository root. Each script writes to a new directory. After installation both work offline without API keys.

~~~sh
python -m pip install -r scripts/requirements-gallery.txt
python scripts/results.py --out gallery-build --formats png svg pdf
python -m pip install PyMuPDF
python scripts/preflight.py gallery-build/optics.pdf --out proof --width-mm 180 --min-pt 7 --min-dpi 300
~~~

[The gallery script](scripts/results.py) saves five result figures and the underlying data. [PDF preflight](scripts/preflight.py) creates colour and greyscale proofs and a report. Adjust the example thresholds for your journal. For a manuscript, select pages with `--pages 2 5` and omit `--width-mm`. Check the actual figures and source data as well.

## Permissions and privacy

Check artwork, font and data licences before reuse. Verify the journal’s policy and disclosure requirements before using generative tools. Keep confidential research materials, participant details and credentials out of public repositories and third-party services.
