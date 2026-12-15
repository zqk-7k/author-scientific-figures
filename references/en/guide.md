# Designing and reviewing scientific figures

[中文指南](../../SKILL.md) · [Methods and results gallery](gallery.md) · [Open-source dependencies, optional tools and credits](../../OPEN_SOURCE.md)

Use figures to answer a research question with evidence the reader can check. Keep typography, variable definitions, comparison baselines and standards of evidence consistent across the manuscript. Follow the conventions of each discipline. Use this guide on its own or alongside the author's writing guidelines. Respect the requested layout and scope, including any work the author has approved. Check the target journal's current requirements, explain any conflicts and provide a usable version.

## Start with the research question and the evidence

Read the title, abstract, research question, methods, main findings and data that will appear in the figures. Identify the primary discipline, central contribution, intended readers, independent unit of analysis and most important comparison. With only part of a paper available, make the best use of what you have and state any assumptions that could change the design. Preserve the approved parts of the figure.

- For a new figure, a substantial redesign, a cross-disciplinary project or a choice of style, start with [Choosing methods and results figures by field](field-guide.md). Decide what design readers should be able to describe, what evidence they should be able to read from the results, and which groups and labels the figures will share. If you are drawing just one figure, check how it fits with the existing ones. A local text or colour edit rarely needs a fresh analysis of the whole paper.
- The same instrument, disease or algorithm can serve many questions. Give visual priority to the paper's central claim. In cross-disciplinary work, let the main question determine the overall reading order and use the relevant field's conventions within each panel. Before finalizing, compare figures and captions from papers in the same field with similar study designs. Keep palettes and layouts flexible across fields.
- Decide which relationships to show before choosing tools. For a design proposal, explain the choices for the methods and results figures in two or three sentences. When the user asks for the figure directly, put those decisions into the figure and caption without adding an approval step.

## Define the deliverable

- Inspect the supplied figures, original artwork, corresponding text and data. Establish which version is current and whether the task covers review, sketching, redrawing or insertion into the manuscript. For a review, diagnose specific problems. For a new figure, supply a viewable rendering and an editable source file.
- When revising only b and c, preserve a and the other approved panels. Note which spatial relationships, forms, line treatments and information density to retain from a reference. Keep an approved matrix intact, preserve actual images and leave the rest of the manuscript alone. Save the revision separately.
- If the user wants to review figures before insertion, provide standalone previews and leave the manuscript unchanged. Apply that arrangement to the project in question. Once the user authorizes integration, reconcile figure numbers, in-text citations, captions, supplementary files, source data and all language versions.
- Complete the parts supported by the available evidence. Mark anything unverified, leave gaps or use clearly labelled layout examples. Never invent observations, curves, significance, scale bars or experimental images.

## Default approach for methods figures

- Choose a focal point among the study object, key operation and verifiable output. Identify the relationship most likely to confuse readers. Simple scientific illustrations or photographs can work alongside actual intermediate data and editable vector labels. A matrix or schematic cross-section may already explain the design.
- **Where practical, avoid drawing an entire methods figure in Python alone.** Arrange the composition, objects, leader lines and text in Inkscape, Illustrator or a layered SVG. Use Python or R to produce reproducible curves, statistics and data matrices, or to run checks. This preference leaves results plots unrestricted. Respect explicit requests for code-only output or an existing script that needs maintenance.
- For methods figures, start with [Drawing methods figures](methods.md). When choosing a style, interpreting a reference or offering alternatives, consult [17 examples from papers](method-styles.md). Open the [editable sampling design](../../assets/sampling-design.svg) to see how layers work. It illustrates a hypothetical design and contains no experimental measurements.

## From question to finished figure

1. State what the figure should answer and what the evidence allows. In one verifiable sentence, say what readers can determine. For methods, trace the input to the output. For results, identify the comparison, direction, magnitude and uncertainty. Select the panel that carries the main finding.
2. Keep a short panel inventory with the figure ID, input files and columns, independent unit, sample size, transformations, reference, visual encoding and limits on inference. In a complex project, retain this record separately from the artwork.
3. For style references, an unfamiliar field or a requested literature search, use [Published examples and open-source tools](examples-tools.md). Inspect figures and captions in the field and identify techniques that transfer. Minor revisions rarely need a full search.
4. Choose a composition suited to the task. For data plots, original images and mixed panels, see [Choosing plots from the evidence](evidence.md). For feedback such as “looks AI-generated”, “too much like a slide” or “doesn't match the reference”, use [Visual review and revision](visual-review.md). Fix reading order and evidence display before revisiting colours.
5. Generate the quantitative layers reproducibly. Label observations, model output, inferences, simulations and schematics distinctly. Separate observation from interpretation, association from causation and model attribution from biological or physical mechanisms. Keep negative findings, important counterexamples and appropriate controls.
6. Preview at the final column width. Follow [Export, checks and delivery](delivery.md) to verify values and inspect the layout. For a PDF, you can run the [local preflight script](../../scripts/preflight.py) before visually checking the proofs. It leaves the input file intact.

## Conventions across the manuscript

- Start with a white background, dark text, clear axes, Arial for English and short bold lowercase panel labels. Adapt these preferences to the discipline, journal and user. Check Chinese characters, mathematical notation and other special glyphs. Choose the figure language separately from the manuscript language.
- Keep variable names, colour meanings, units, directions and ordering consistent across figures. Use distinct visual encodings for unrelated roles. Reinforce colour with line styles, outlines or direct labels. Establish readability in grayscale before assigning colour.
- Give the strongest evidence more space. Align baselines across comparisons and axes across vertically stacked views. Preserve spatial proportions. Use captions to explain statistical definitions, reference groups, offsets, sampling and the source of schematic elements. Leave only essential text inside the figure.
- Explore compositions with generative tools only within the applicable permissions. Record the tools and their uses and check current journal rules. Build quantitative layers from traceable data and code. Never present generated imagery as experimental evidence or conceal a use that requires disclosure. Keep unauthorized research materials out of external services.
- Lead with the preview, then supply source files, necessary captions and provenance notes. Flag changes that affect interpretation and checks that remain open. Visual style alone cannot establish whether AI generated a figure.
