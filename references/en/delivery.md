# From source files to submission

## Set the dimensions before drawing

- Consult the target journal's current author guidelines and link directly to them. Check column width, maximum dimensions, vector formats, requirements for continuous-tone images, line art and mixed figures, fonts and colour modes. If no journal has been selected, try 85–90 mm for one column or 175–180 mm for two, 7–9 pt for labels, 9–11 pt for panel letters and 0.5–0.8 pt for thin axis lines. These estimates are starting points for a proof.
- Divide the target width by the original width to get the scale factor. Multiply the source font size by that factor to get the size in print. For a raster image, effective dpi equals pixel width × 25.4 divided by print width in millimetres. Changing metadata or upsampling a low-resolution file cannot restore detail. Pure vector paths need no dpi setting.
- To fit a wide figure into a narrower column, first rearrange panels, merge legends, shorten labels or split the figure. Then adjust type size. Draw at the intended physical dimensions and check whether automatic cropping changes the page size on export. Scale proportionally throughout assembly.

## Reproducible sources and drawing conventions

For a methods figure, keep a vector master with editable text and objects. The Matplotlib example below suits a standalone results plot or the quantitative layer of a methods figure. Import the plot as an SVG or PDF and finish the layout in the vector editor. Preserve coordinate limits, aspect ratio and units. Check that the exported file embeds its resources or uses relative paths that resolve.

For figures that will undergo revisions, keep a record for each panel. Adapt the following fields to the task.

| Panel | Source and selection | Unit of analysis | Comparison and transformation | Visual encoding | Checks |
|---|---|---|---|---|---|
| Example a | Image ID, field of view and channel | One prespecified section per individual | Control and intervention with a common display range | Matched crop dimensions and scale bars | Pixel spacing and field boundaries |
| Example b | Saved statistical results and grouping keys | Individual | Intervention minus control | Solid lines for pairs, interval level labelled | Number of pairs, sign and denominator |

Share the analysis data and plotting code when permitted. Set seeds for random sampling and jitter. Use relative paths for data and layers. Set fonts, physical width and export format explicitly, and document font substitutions. Keep an editable SVG and a PDF with embedded fonts. Save any outlined text as a separate copy. In mixed figures, retain original raster layers and keep labels and axes as vectors.

The following snippet can be used in existing Matplotlib projects. Adjust it for the journal.

```python
from contextlib import contextmanager
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.font_manager import findfont

@contextmanager
def make_canvas(width_mm, height_mm, font="Arial"):
    findfont(font, fallback_to_default=False)
    with mpl.rc_context({"font.family": font, "font.size": 8,
                         "axes.linewidth": 0.65, "pdf.fonttype": 42,
                         "svg.fonttype": "none", "figure.facecolor": "white"}):
        fig = plt.figure(figsize=(width_mm / 25.4, height_mm / 25.4))
        try:
            yield fig
        finally:
            plt.close(fig)

# Inside 'with make_canvas(180, 110) as fig', add axes, plot data and call fig.savefig.
```

## PDF preflight

The [preflight script](../../scripts/preflight.py) needs Python and PyMuPDF. It reads the PDF locally and writes to a new directory. Run the commands from the skill root. Use an existing plotting environment where available. You can also inspect the file manually in a PDF viewer at the intended print size.

```text
python scripts/preflight.py Fig1.pdf --out proof-wide --width-mm 180 --min-pt 7 --min-dpi 300
python scripts/preflight.py article.pdf --out proof-pages --pages 3 5 --dpi 160
```

- The first command simulates a standalone PDF page placed at a width of 180 mm. Adjust the warning thresholds to the journal. The second checks pages 3 and 5 at the manuscript's actual page width. For a full manuscript, the column width and page width are different.
- The script writes colour and grayscale previews and `report.json`. Check fonts, smallest effective type size, text close to page edges, possible missing glyphs and the lower effective dpi of the two dimensions of each embedded raster. Preview dpi only controls rendering of the proof. The script leaves the source untouched and refuses to overwrite an existing directory.
- Inspect the area around each flagged coordinate. Superscripts and subscripts may trigger size warnings. Outlined or rasterized text may go undetected. Masks, layers, rotation and cropping can complicate interpretation. Always inspect the rendering. To verify embedding, use PDF properties or `pdffonts`. For colour vision accessibility, run a separate simulation alongside the grayscale check.
- The proof directory contains full pages. Keep pages containing patient or confidential information in a controlled local directory and out of public packages.

## Four final checks

1. **Numbers.** Cross-check sample counts, reasons for exclusion, denominators, signs, interval limits, peak positions and heights, example selection, rounding and table values against an independent calculation or record. Verify conversion from source units to displayed units. Flag unsupported fits or inferences.
2. **Logic.** Name what each arrow carries. Check training and testing, before and after processing, observed and simulated data, within-group and between-group comparisons, legends and control order. The figure and caption should identify the sources, reference conditions and limitations.
3. **Layout.** Inspect colour and grayscale proofs at final size and magnified, with colour vision simulations as needed. Check minus signs, superscripts, subscripts, Greek letters, italics, scale bars, frames, line endings, legends and clipping. Confirm that each enlargement matches its parent image. Re-render and check after changes.
4. **Manuscript.** Once insertion has been authorized, inspect the actual Word file, LaTeX output or journal-generated PDF. Check figure numbers, captions, citation order, compression, fonts and page breaks. Inserting a figure changes later references, and removing a panel affects the caption. Until insertion is authorized, supply the proposed caption and a list of references to update.

## What to deliver

Match the requested scope. Include a standalone preview, editable source, plotting scripts, captions and the required journal exports. Reuse existing analysis code without duplicating an entire project. Preserve the original and the last approved version. Supply the command to regenerate each figure, key inputs and required dependencies. For restricted data, share only permitted summaries or a description of the fields. Remove patient identifiers, sensitive paths, hidden layers, credentials and unauthorized source images from material intended for sharing.

Start each caption with the subject and purpose. Then describe each panel's objects, sampling units, statistics, intervals, line styles, abbreviations and display offsets. Identify schematic, simulated or adapted elements and cite their sources. Reserve scientific interpretation for the main text. Keep run logs and version notes out of the artwork.
