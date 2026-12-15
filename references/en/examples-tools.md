# Finding published figures and open-source examples

## Start with the current study

1. Use the title, abstract, data dictionary and primary endpoints to identify the study object, sampling hierarchy, controls, method and reader's task. Search for similar experiments in the field, the same statistical design, and recent original research in the target journal. Start with the manuscript's references, papers that introduced the data and accessible full texts. Then consider visual techniques from other disciplines. If the user requests a local-only review, stay within the supplied material.
2. Combine subject terms with the task a figure should perform. Use only public search terms. Adapt these examples to the study.
   - Clinical research — `multicentre external validation calibration plot patient cohort`
   - Microscopy and tissue imaging — `immunofluorescence matched fields scale bar quantification`
   - Materials — `in situ diffraction operando peak shift residual profile`
   - Machine learning — `domain generalization leave one site out ablation architecture`
   - Engineering simulation — `finite element validation full field strain experiment residual map`
   - Earth sciences — `regional anomaly map uncertainty common colour scale`
   - Social science — `event study coefficient plot reference period confidence intervals`
3. Open the article on [PubMed Central](https://pmc.ncbi.nlm.nih.gov/), [Europe PMC](https://europepmc.org/), [PLOS](https://journals.plos.org/), [arXiv](https://arxiv.org/), [CVF Open Access](https://openaccess.thecvf.com/) or the journal website. Search the captions for figure numbers, enlarge entire panels and check the methods. An abstract alone cannot support a critique of the layout. Record preprints and published versions separately.
4. Select a few complementary examples. One might clarify the experimental design, another the data display and a third the print layout. Prioritize reliable sources, legible artwork and accessible captions over journal prestige. For current publication requirements, check the journal's own author guidelines and record the date and scope of each requirement.
5. For each candidate, record the citation and original link, figure number, question answered, specific visual relationship worth adopting, differences from the current study and a proposed adaptation. If the user requests examples, deliver this comparison with reasons for the recommendations. Distinguish inspected panels, caption-only checks and unopened candidates. Flag any uncertain DOI or figure number.
6. Turn observations into a concrete plan. For example, if a reference links images and measurements by participant ID, adapt the convention to a specimen study. Use specimen IDs in the new figure, match fields and scale bars and aggregate pixel measurements at the patient level when patients are the independent units. Avoid copying images, distinctive illustrations, source data or unsupported categories. Check permissions separately for reuse and adaptation.

## Papers for practising figure analysis

For methods figures, use [17 examples from papers](method-styles.md) to identify the reader's task. Follow up with work in the relevant field and study design. These examples are starting points for practice.

| Paper | Where to look | What to examine |
|---|---|---|
| [Weissgerber et al., PLOS Biology](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128) | Fig. 1 | Different distributions can produce the same bar summary. Consider how to preserve individual observations. |
| [Creating clear and informative image-based figures](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3001161) | Fig. 2 | How labels, arrows and colours interact with the image signal. |
| [Saito and Rehmsmeier, PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432) | Fig. 5 | How class proportions influence the choice of performance plot for a classifier. |
| [Attention Is All You Need](https://arxiv.org/pdf/1706.03762) | Fig. 1 | How to identify shared modules, branches and repetitions. Draw the architecture used in your own study. |
| [RamanSPy](https://pmc.ncbi.nlm.nih.gov/articles/PMC11140669/) | Fig. 1 | Identify the hierarchy of operations and retain only those needed to understand the method. |
| [Blake et al., multicentre oesophageal Raman study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11523930/) | Fig. 1 | Compare group means and variation. Check preprocessing and units before adapting the display. |

## Which libraries the skill uses

The [results example script](../../scripts/results.py) uses NumPy, SciPy, Matplotlib, scikit-learn and scikit-image. The [local PDF preflight](../../scripts/preflight.py) uses PyMuPDF. See [open-source dependencies and credits](../../OPEN_SOURCE.md) for their roles and [the gallery](gallery.md) for examples.

## Optional tools and references

This list includes resources to consult and tools for specific tasks. A listing alone does not indicate a bundled integration. Check maintenance, example quality, licensing, dependencies and local availability. Figures, fonts, data and code in a single public repository may have separate licences. Permission to use a tool does not imply permission to upload a manuscript, incur API charges or publish data.

| Task | Project or resource | How to use it |
|---|---|---|
| Overall figure review | [Ten Simple Rules](https://github.com/rougier/ten-rules) · [Paper](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003833) | Compare alternative ways to display the same information. |
| Details, layout and graphics programming | [Scientific Visualization](https://github.com/rougier/scientific-visualization-book) | Inspect the Matplotlib code for examples of axes, typography and visual hierarchy. |
| Multi-panel figures | [Fundamentals of Data Visualization source](https://github.com/clauswilke/dataviz) · [Multi-panel chapter](https://clauswilke.com/dataviz/multi-panel-figures.html) | Decide when to share axes and legends. |
| Print preparation | [Nature figure guide](https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/) | Work back from print size to type, contrast and file formats. Check each journal's own limits. |
| Methods figure concepts | [PaperBanana repository](https://github.com/dwzhu-pku/PaperBanana) | Explore composition, visual critique and detail studies. Check model availability and costs first. |
| Workflow sketches | [Mermaid](https://github.com/mermaid-js/mermaid) · [Graphviz](https://graphviz.org/) | Check data dependencies and reading direction before refining the layout. |
| Vector artwork and quantitative layers | [Inkscape](https://gitlab.com/inkscape/inkscape) · [FigureFirst](https://github.com/FlyRanch/figurefirst) | Reserve regions in an SVG, populate them from real data and keep text and artwork editable. |
| Scientific illustrations and symbols | [Bioicons](https://github.com/duerrsimon/bioicons) · [Servier Medical Art](https://smart.servier.com/) | Check each asset's licence and attribution. Match viewpoints, stroke weights and proportions. |
| Three-dimensional structures and assemblies | [Blender](https://www.blender.org/) · [FreeCAD](https://github.com/FreeCAD/FreeCAD) | Base viewpoints, sections, assembly axes and disclosed simplifications on the actual structure. |
| Microscopy and region checks | [Fiji](https://fiji.sc/) · [QuPath](https://github.com/qupath/qupath) | Check images, channels, scale bars and region coordinates before adding vector labels. |
| Quantitative plots in Python | [Matplotlib](https://github.com/matplotlib/matplotlib) · [Gallery](https://matplotlib.org/stable/gallery/index.html) · [SciencePlots](https://github.com/garrettj403/SciencePlots) | Set dimensions, fonts and export options explicitly. Check TeX requirements and glyph coverage for styles. |
| Statistics and composition in R | [ggplot2](https://github.com/tidyverse/ggplot2) · [patchwork](https://github.com/thomasp85/patchwork) · [ggrepel](https://github.com/slowkow/ggrepel) | Map layers, combine axes and manage label overlap. Verify that labels have not silently disappeared. |
| Continuous colour scales | [cmcrameri](https://github.com/callumrollo/cmcrameri) | Choose a perceptually uniform map. Verify its direction, zero and clipping. |
| Multidimensional images | [napari](https://github.com/napari/napari) | Inspect layers, spatial scales, masks and matched fields. |
| Chemistry and materials | [RDKit](https://github.com/rdkit/rdkit) · [RamanSPy](https://github.com/barahona-research-group/RamanSPy) | Render molecular structures and spectral distributions with the study's actual analysis settings. |
| Large matrices and omics | [ComplexHeatmap](https://github.com/jokergoo/ComplexHeatmap) · [ggtree](https://github.com/YuLab-SMU/ggtree) | Align row and column annotations, trees and group labels. |
| Physics and engineering | [PyVista](https://github.com/pyvista/pyvista) | Make meshes, sections, vector fields and camera positions reproducible. |
| Maps and spatial analysis | [GeoPandas](https://github.com/geopandas/geopandas) | Verify coordinate reference systems, spatial joins and basemap attribution. |

For publication policies, start with the publisher's resources, such as [Elsevier's generative AI policies](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals). Confirm the rules for the target journal and the type of figure you plan to submit.
