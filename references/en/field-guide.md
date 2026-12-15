# Choosing methods and results figures for your field

Start with what readers should see first, what they need to compare and which scale lets them check the claim. Use the suggestions below as starting points. Respect the study design, any visual choices the user has approved and the target journal's requirements.

## Read the manuscript before choosing a style

1. **Identify the main question.** Extract the claim from the title and abstract, then check it against the methods and results. Identify the comparison, sample, reference and uncertainty on which the conclusion depends. Which claim would lose its support if you removed a panel? Give that panel a prominent place in the main figure.
2. **Distinguish the subject of the study from its contribution.** A study of medical specimens may be testing an algorithm. A deep learning study may be measuring material defects. Organize the figures around the problem the manuscript solves. Where two disciplines contribute equally, preserve the scales, scale bars, denominators and reading order appropriate to each type of evidence.
3. **Check comparable papers.** For new figures or substantial revisions, [look for original research](examples-tools.md) with a similar field, design and readership. When external examples are needed and available, inspect both methods and results figures. Look beyond the field if another discipline uses the same design. Record the figure number, original link, focal point, comparison axis, reference and limitations. Check the journal's actual requirements before adopting a convention from one paper. If you cannot inspect published figures, work from the materials provided and identify any provisional choices.
4. **Design the figures together.** The methods figure shows how the study produced the evidence. The results figure lets readers assess the effect, its direction, magnitude and robustness. Keep group identifiers, symbols and colour meanings consistent across figures. Give each figure the layout its task requires.

## Match the pair to the scientific claim

| Research question or field | What to emphasize in the methods figure | What to emphasize in the results figure | Conventions and pitfalls |
|---|---|---|---|
| Clinical trials, epidemiology and real-world studies | Eligibility, exclusions, time zero, allocation, follow-up and endpoints | Effect estimates with intervals, absolute risks, time-to-event curves with numbers at risk | Keep groups and time axes consistent. Report actual denominators. Reserve crossing arrows for crossover designs. |
| Diagnosis, prediction and medical AI | Links between specimens and patients, development and external validation sets, information available at deployment | Discrimination, calibration or threshold performance on the same test set, results by centre and uncertainty | Count patients, lesions and images separately. Show only evaluated endpoints. Accuracy alone cannot establish clinical benefit. |
| Pathology, microscopy, remote sensing and quantitative imaging | The full field, actual selected regions, enlarged views and analysis steps | Original image, annotation, prediction and error map of the same field, plus summaries across independent subjects | Verify scale bars, orientation, registration and display ranges. Retain dark backgrounds where they suit the signal. |
| Cell biology, biological mechanisms and pharmacology | Target of treatment, timing, controls and proposed pathways | Raw measurements, independent replicates, dose or time responses and key counterexamples | Support pathway direction with evidence. Use different line styles for hypotheses and observations. Explain how representative examples were selected. |
| Omics and systems biology | Sample provenance, strata, measurement modalities and how they were integrated | Distributions, differential effects, annotated heatmaps and independent validation | Count cells and donors separately. Label transformations on colour scales. Clustering alone cannot establish a mechanism. |
| Materials, chemistry and devices | Structure, preparation or treatment, characterization sites and measurement procedure | Morphology and composition, structure–property relationships and between-batch variability | Keep samples linked to their batches. Distinguish schematics from photographs. Make scale bars, crystal directions and units legible. |
| Spectroscopy, chromatography and analytical chemistry | Optical path or transformation from measured signal to features, with emphasis on the new operation | Raw and processed traces, enlarged peak regions, calibration or residuals and reproducibility across batches | Align common physical axes. Mark offsets and gaps in coverage. Give hardware prominence only when the instrument itself is a contribution. |
| Machine learning and statistical methods | Data flow, separate training and evaluation stages, fixed and varying factors, where constraints enter | Matched controls, paired effects with intervals, sensitivity analyses and failure cases | Compare the same test subjects, units, metric directions and resource budgets. Use matrices or small multiples. Omit decorative neurons. |
| Metrology and agreement across instruments or centres | How instruments, time points and subjects correspond, with repeat measurements distinguished from refitting | Paired differences, absolute errors, sensitivity to scale, stratified distributions and limits of agreement | Share axes only for compatible scales. High correlation need not imply agreement. Repeated acquisitions do not increase the independent sample size. |
| Optics, sensors and instrumentation | Cutaways, exploded views, optical paths, signal transmission and reference apparatus | Response curves, dynamic range, noise, repeatability or calibration bias | Trace actual connections. Use common references and units. Identify normalization and linear or logarithmic axes. |
| Mechanics, computational physics and numerical simulation | Computational domain, boundary conditions, coordinates, mesh and validation procedure | Field maps on common scales, line profiles, convergence and departures from measured values | Distinguish simulations from observations. State deformation magnification, reference frame and colour scale limits. |
| Environmental, marine, Earth and space sciences | Stations, survey tracks or transects, temporal coverage and sampling design | Spatial fields, profiles, time series, anomalies or validation across regions | Identify the base map and projection. Distinguish missing values from zero and site repeats from independent regions. |
| Behavioural science, psychology and human–computer interaction | Task storyboard, stimulus timing and randomization of conditions | Within-subject changes, response distributions and time courses | Use a common time base. Distinguish illustrated stimuli from measured responses. Remove personal details from sample screens. |
| Social science, economics and policy evaluation | Population, intervention timing, identification assumptions and construction of the comparison group | Estimates with intervals, event time, heterogeneity and robustness | Show the reference period, null value, weights and denominators. Qualitative studies can use evidence matrices. Counts require a documented coding scheme. |

Choose only the elements supported by the available data. Leave out uncomputed outcomes even if space remains.

## How the same data can support different figures

| Manuscript focus | Feature in the methods figure | First question for the main results figure |
|---|---|---|
| How material structure affects measurement | Structural schematic, sampling location and measured signal | Which reading varies with structure? Do independent preparations agree? |
| Whether preprocessing improves quantitative accuracy | Alternative transformations of the same input and the source of reference values | How do errors relative to the reference change for the same test samples? |
| Model transfer across centres | Patient or sample splits and the pairing of fitted models with measurements | How large is the discrepancy when the model changes? How large is it when the input changes? |
| Patient-level classification | Recruitment or archive source, labels and independent validation | What are the errors, threshold performance or calibration among held-out patients? How wide are the intervals? |

## Check the plan and the final figures

For a new design, briefly state the reasoning. For example, “This paper examines bias between instruments. The methods figure aligns devices and time points by specimen ID. The results figure puts absolute and relative differences for each specimen side by side. The caption gives the number of acquisitions. The specimen remains the independent unit.” Share this rationale with the user as needed. Keep internal design decisions out of the manuscript.

Work backward from the results to the methods. Every line, colour and denominator should trace back to the study design. Reduce the visual weight of any step that plays little part in the conclusion. If the layout obscures a crucial reference, failure case or uncertainty, restore that evidence before adjusting the palette and decoration.

Continue with [designing methods figures](methods.md), [statistical displays and checks](evidence.md) and [visual review](visual-review.md).
