# Methods figures, mechanisms and experimental setups

Start with the [evidence that matters in this field](field-guide.md). Identify where the contribution lies in sampling, instrumentation, the algorithm, the comparison strategy or evidence for a mechanism. Enlarge the step most likely to confuse readers. Keep just enough of the other steps for context.

## When does a methods figure help?

Use a figure when readers might confuse sample sources, inputs and supervision, repeat measurements and independent validation, or experimental and computational steps. A new comparison strategy may also deserve a diagram. If a sentence suffices for a routine procedure, give the space to the evidence. Check the journal's graphical abstract policy separately.

## What to borrow from an example

Identify the visual task. A graphical abstract uses a scene to convey the question and main finding. A methods figure lets readers reconstruct key operations and controls. A results figure shows data and uncertainty. One paper may contain all three. Check the figure's location and number when citing it.

Choose one main layout from the [methods figure examples](method-styles.md). Start with the user's preferred example if they supply one. Note where the eye enters, what it follows, which action gets a close-up, the balance of images and text, what colours encode and what cannot transfer to this study. If only the caption was available, say so.

| Reader's first question | Suitable layout | What deserves the most space? |
|---|---|---|
| The object and procedure are unfamiliar. Can I see the whole process? | Illustrated workflow with an optional detail view | The key operation in progress and its product |
| Where do data change shape or dimensionality? | Data transformation or a sequence of small comparisons | The same observation before and after the transformation |
| What stays fixed and what changes? | Side-by-side matrices, partition strips or a timeline | The specific difference between conditions |
| How were regions selected and where were readings taken? | Overview and detail, cross section or aligned multimodal panels | Traceable regions, spatial coordinates and measurements |

When offering alternatives, keep facts, labels and data fixed. One version might follow a sample through the procedure, another might open with the difference between two controls. Compare both at the same final size. Which helps readers explain the method in their own words? For a palette change or local revision, preserve the rest of the design.

## Extract the structure from the Methods section

1. Describe the contribution with verbs. List the inputs, critical steps, intermediate products, matching of controls and evaluation of outputs. Leave incidental software versions, iteration counts, parameters, exhaustive metrics and long equations in the text. Expand the step where the innovation occurs.
2. List the actual connections before sketching. For each, record the source, what passes between stages, the destination and when the transfer occurs. Use arrowheads for direction and shared identifiers, alignment or a matrix for common sources and pairings. Define distinct symbols for inhibition, feedback, proposed mechanisms, measurement and data flow.
3. Place a measured observation or a verifiable schematic beside the input and a legible example beside the output. Keep units, direction and key references on quantitative insets. Never fill space with arbitrary curves. Reserve predictive performance for the results unless the reader needs to understand how that performance is evaluated.
4. Work backward from evaluation. Was each input available at the stage where it appears? Keep test labels out of training and independent validation cohorts out of tuning. Show mutually exclusive conditions in parallel. If a material or software component supplies a constraint, point its arrow to the operation that applies the constraint.
5. Establish a primary reading direction. Lay out the main path first, then the controls and branches. Use frames for meaningful boundaries and separate headers when useful. In narrow layouts, prefer short noun labels and move details to the caption.

## Choose a layout that matches the relationships

| Relationship | Suggested layout | Common mistake |
|---|---|---|
| Processing produces a measurable output | Align actual inputs, before-and-after views of the main transformation and measured outputs in sequence. | Equal space for every step obscures the key operation. |
| Two information sources play different roles | Label separate branches as inputs, training constraints or evaluation resources. Join them where they actually interact. | Showing an external reference as a patient sample or an appended feature vector. |
| Repeated measurements, multiple institutions or cross-fitting | Align sample IDs and measurements. Define rows, columns and cells. Emphasize a diagonal only when categories correspond across axes and the diagonal has a scientific meaning. | Forcing a correspondence between devices and time points, or conflating training with testing. |
| Randomized trial or observational cohort | Give counts at enrollment, exclusion, allocation, follow-up and analysis. Pair each exclusion reason with its count. | Adding incompatible units or assuming exclusion reasons are mutually exclusive. |
| Machine learning or computation | Show the modules that change, essential dimensions, training and inference paths, and inputs to the loss. | Decorative neural networks or training-only information appearing at inference. |
| Instruments, optical paths, circuits or reaction apparatus | Show components in section, outline or vector symbols. Label the signal, material or energy carried along each path. | Invented wiring or geometry, or no reference direction. |
| Proposed mechanism or mechanistic evidence | Distinguish direct support from inference with solid and dashed lines. Match key arrows to the corresponding experiments. | Treating correlation, enrichment or model importance as proof of a mechanism. |
| Spatial sampling or multiscale observations | Link the overview, selected region, detail and measurement. Verify each scale bar independently. | Stretching a detail or inventing microscopic features that look like observations. |

## Build an illustrated methods figure

1. **Choose the main scene.** Find a recognizable object in the actual procedure. Show how the important parts are positioned and interact. Use a photograph, scientific illustration or simple geometry. Keep routine equipment small. If the contribution lies in the comparison strategy, give that comparison the most space.
2. **Show an intermediate product.** Use a traceable image, feature, trajectory or verified schematic. Make it clear how the input corresponds to the output. If the calculation uses an entire library, identify a single example as an illustration of the process. With no source image, use outlines, symbols or a diagram of the relationships.
3. **Distinguish process from magnification.** Follow the object through the operation to the reading. For a detail view, box the actual region and connect corresponding boundaries to the enlarged view with thin leader lines. Reserve process arrows for transfers of material, signals or computational objects. This keeps a close-up from looking like another analysis.
4. **Make the illustration fit the page.** Use compatible viewpoints, lighting and strokes across illustrations. Preserve the original perspective of photographs. Size type for the printed page. Place short nouns beside objects and essential verbs beside arrows. Explain the procedure and sources in the caption.
5. **Keep the few layers you need to edit.** In Inkscape, Illustrator or hand-authored SVG, separate schematic objects, empirical data, connectors, labels and legends. Keep labels independent of the background. Preserve vector text and the sources of data layers. Without a graphical editor, write SVG with meaningful groups, render a preview and inspect it. Avoid building an entire methods figure from Python boxes and arrows.

### Separate observations from illustrations

| Content | How to make it | Check before export |
|---|---|---|
| Measured signals, images, predictions and statistics | Load source files. Export traces, images or vector data layers with documented parameters. | Recalculate readings for a panel. Check units, filters, scaling and sample identity. |
| Conceptual views of objects and operations | Draw original vectors, use authorized assets or create permitted local illustrations. | Identify schematics and check rights, structure and viewing direction. |
| Numbers, formulas, symbols, scale bars and matrices | Use specialist typesetting, structural files or editable vector annotations. | Check each item against the Methods section, design table and measurements. |
| Assembled figure | Keep a vector master with any necessary embedded bitmaps and reproducible data layers. | Reopen in a clean directory. Check links, glyphs, transparency, cropping and physical size. |

### Editable example across disciplines

Open the [spatial and temporal sampling design](../../assets/sampling-design.svg). Locate the sites, then follow the visits and corresponding matrix cells. When replacing content, check site IDs, time points, matrix dimensions and legend together. In another field, sites might become batches and visits might become experimental conditions if the study actually has that structure. The example matrix describes a hypothetical design and contains no study observations.

## Choose tools by task

| Tool | Best use | Check at handoff |
|---|---|---|
| Paper sketches, SVG, Mermaid or Graphviz | Test flow, dependencies and layout. | Verify direction and endpoints. Remove uninformative default node styling. |
| PaperBanana | Explore a few alternatives for composition, stages and visual hierarchy. | Check the plan, drawing and text individually. Verify the science independently of automated critique. |
| An available built-in image generator | Where permitted, explore illustrative details, viewpoints, forms and space for annotations. | Verify numbers, bonds, anatomy and characters separately. Rebuild labels and essential structures from reliable sources. |
| Bioicons, BioRender or original vector drawings | Select or create domain-appropriate illustrations. | Check each asset's licence, publication rights and attribution terms. |
| Blender or FreeCAD | Show three-dimensional structures, cutaways and assembly relationships. | Ground geometry and orientation in source material. Keep essential parts visible. |
| Matplotlib, ggplot2 or specialist tools | Generate curves, model outputs, statistical plots and structures from traceable data. Avoid using Python alone to draw the whole methods figure. | Verify the axes, groups, units and sample sizes and reproduce the values. |
| Inkscape, Illustrator, layered SVG or FigureFirst | Assemble the figure, set type, arrange layers, crop and align details. | Retain original assets. Inspect clipping, embedded images, fonts, transparency and stacking order. |

## Boundaries for generative illustration

- Check the target journal's rules for illustrations, original images, graphical abstracts, data visualization and AI assistance separately. If the journal is undecided or its rules are unclear, prefer traceable measurements and manually drawn vectors for the final artwork. Redrawing generated content does not remove disclosure obligations.
- Supply only the minimum nonsensitive content needed. Keep unpublished manuscripts, patient records, identifiable data, unauthorized source images and credentials out of external prompts. Follow limits on endpoints, cost, usage and purpose. Check local options first. Draw simple elements by hand or edit SVG. Work offline where feasible to avoid unnecessary paid calls.
- Describe the specific illustration needed. Specify viewpoint, essential parts, physical interactions, lighting, areas for labels and evidence that must remain absent. Inspect each element afterward. Save the source illustration separately from the vector layout. Omit or simplify unsupported details.
- An example layout prompt is “Sketch a landscape methods figure spanning two journal columns. Place outlines of three groups of adjacent samples on the left. Leave the centre blank for recorded observations and reserve the right for a matrix of crossed conditions. Align rows and separate areas with fine rules. Omit data points, text, structural formulas and simulated evidence.” Adapt the number of groups and the layout to the study.
- Build empirical panels, precise text, mathematics, chemical structures and mechanistic directions from records, code or specialist tools. Even when using only a concept sketch, document the tool, known version, scope of inputs, purpose, what was retained, manual changes and verification. Describe AI use accurately.
- Before reusing published artwork, verify the creators, licence, third-party rights, adaptation terms and attribution requirements. Borrow the comparison logic and layout principles. Respect distinctive original illustrations.
- Keep hypotheses, illustrations and results distinct. If a reference has red and blue lines but the study has just one documented record, draw one line. If adding a real comparator, explain its source, whether it contributed to fitting, its independence from the other series and any display offset.

## Test the figure before delivery

- Cover the caption. Can readers identify the subject, key operation, comparison unit, output and main contribution? If only the instrument or software name stands out, change the visual emphasis.
- Read each connection as a sentence. Check that each object keeps its identifier, repeated observations remain distinct from independent subjects, and all groups and pairs exist in the design. For mechanisms, use a legend to distinguish supported relationships from hypotheses.
- Use the [delivery checklist](delivery.md) to review colour, greyscale and exported previews. Keep editable layers and document their sources. In the caption, distinguish selected examples, simplifications, simulations and measurements. When review is required before insertion, deliver standalone files only.
