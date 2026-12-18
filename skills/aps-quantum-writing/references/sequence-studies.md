# Complete main-figure sequences, 18 December 2026

[Full records](../evidence/figure-sequences.json) · [Earlier panel-level color samples](../evidence/palette-studies/records.json) · [Planning decisions](whole-figures.md)

This extends the same 100 papers in the color study, without counting the papers twice. The set was selected for visual tasks and access. It is not a random sample, a measure of acceptance or a journal rule. Each record links its primary artifact. The observations are readings of the visible argument. They cannot establish the authors' intentions, editors' preferences or how many unpublished trials existed.

## Read an entire paper as a sequence

From the package root use `python scripts/figure_sequence.py M10 M09` to see question, selection, numbered figures and tables, page, span, diagram, palette, limits and sources. Use `--venue PRB`, `--diagram neither` or `--find "phase transition"` with `--full`. IDs map directly to the separate color samples. Exact sampled colors belong to their named panel and its rendering only. The sequence ledger records how a palette is used or reset across the paper. No publisher images are bundled.

- One unit is a numbered main-text figure, including all panels under its caption. Exclude separately designated Extended Data, appendices and supplements. Resolve floats near a boundary by their first substantive callout. For example, Q15 Fig. 5 and A20 Fig. 4 serve appendices. A table numbered as a figure remains a figure. The 89 independently numbered tables in the 90 records with known table lists are context, not a survey of all tabular content. `null` means not verified, `[]` means no separately numbered main table identified.
- `page` is the 1-based PDF page, when available. `single` and `double` refer to float placement in two-column documents. A narrow image with a side caption can occupy a wide float. `page` as a span means the text width in a one-column document, `wrap` is a partial-width text wrap, and `adjacent` marks separate captions on one row. `unknown` is never silently converted to a span.
- `role` is a single editorial reading of the main work of a figure (setup, mechanism, result, test, limit or synthesis). `diagram` counts system/architecture/geometry views and operational sequences, including timing diagrams, circuits and workflows. A figure may carry both. A workflow is broader than a conventional flowchart. `diagram_figs` lists relevant figures, without assigning every panel a separate category. These are reasoned annotations without a formal inter-rater reliability study.
- 80 two-column PDFs, eight one-column PDFs and 12 web sets were used. Of 521 main figures, 212 are single and 210 span both columns. The 38 figures in one-column layouts divide into 31 text-width, five wraps and two neighbors. The 61 unresolved spans comprise N04, N07, N10 and ten NP records, including five figures of NP12 with pages but no confirmed widths. In the 79 two-column papers with complete placement, 54 mix widths, 11 use only single and 14 only double. Across all 100, 49 have both kinds of diagram, 31 system only, 10 workflow only and 10 neither. These counts describe this sample and these definitions.

| Group | Papers | Main figures | Single | Double | Other or unresolved |
|---|---:|---:|---:|---:|---:|
| A, PRL / PRX / PRB / PRResearch | 20 | 116 | 71 | 45 | 0 |
| Q, PRA / PRX Quantum / PR Applied | 15 | 88 | 63 | 25 | 0 |
| N, Nature | 15 | 66 | 18 | 35 | 13 |
| NC, Nature Communications | 20 | 89 | 18 | 71 | 0 |
| NP, Nature Physics and related titles | 15 | 76 | 11 | 17 | 48 |
| M, ICML / NeurIPS / ICLR / CVPR | 15 | 86 | 31 | 17 | 38 |

All 35 APS records have known placement. There are 23 mixed, 10 all single and two all double. The difference between APS and Nature Communications in this sample is a reason to study the scientific comparison and typesetting, never a target ratio.

## Matched readings and counterexamples

| Compare | What changes the decision |
|---|---|
| [A03](https://journals.aps.org/prl/pdf/10.1103/zhdk-kgzx) and [NC08](https://www.nature.com/articles/s41467-023-42105-9) | Both have two figures. A03 begins with local moves in one column, then couples a phase map to four cuts across both columns. NC08 opens wide to relate a network, local rule and phase triangle. Its spatial map, cut and spectral strip fit together in a single column. The location of the hardest comparison flips the width order. |
| [Q02](https://journals.aps.org/pra/pdf/10.1103/PhysRevA.109.032613) and M09 | Q02 repeats paired fields and radial cuts in Figs. 4–6 to compare potential families. M09 repeats three aligned panels in Figs. 2–3 for independent estimates and changes to a surface in Fig. 4. In Q02, sign hues acquire another meaning in sweeps. Preserve both local keys when adapting. |
| [N09](https://www.nature.com/articles/s41586-025-09016-9) and N10 | N09 displays the evolving distribution and unobscured cuts before abstracting two peak metrics, then widens again for time-resolved profiles. N10 uses a bond cut to reveal a sign change in a scan. Compare the cut selection and the zero, without claiming a print width for N10. |
| A07, Q11 and Q13 | Eighteen narrow A07 figures serve distinct readings. Q11 needs aligned spectra and architecture sweeps but can tabulate small parameters. Q13 pairs fidelity curves with state-specific evidence. Repeated layouts aid comparison only when limits or scale changes are explicit. |
| A16, Q12 and [NC17](https://www.nature.com/articles/s41467-024-52378-3) | A16 motivates an expensive operation with a result before showing the circuit and network. Q12 draws a conversion chain when efficiencies enter the prediction. NC17 separates overall workflow and later implementation. The first figure need not be a pipeline. |
| [M10, FlashAttention](https://proceedings.neurips.cc/paper_files/paper/2022/file/67d57c32e20fd0a7a302cb81d36e40d5-Paper-Conference.pdf) and [M03, SimCLR](https://proceedings.mlr.press/v119/chen20j/chen20j.pdf) | M10 locates the data movement, checks the mechanism, then plots memory and time over length. Six tables hold benchmark comparisons. M03 gives the pipeline little space, shows transformations together, then preserves an ordered interaction matrix. The sought dependency determines which scores become graphics. |
| NP07, NP11 and [NC15](https://www.nature.com/articles/s41467-024-46623-y) | Error versus capacity and near-zero scaling can be central claims. NC15 reports failures alongside conditional errors and separates measured from projected performance. Never remove a negative result or a precision study that actually decides the claim. |
| [NC11](https://www.nature.com/articles/s41467-024-45949-x), NP13 and M06 | Locate individual trajectories on a phase scan. Use the same cut in linked diagnostics. For category comparisons with real losses, a signed ordered view can be more informative than a smoothed distribution. |

## What was learned from publicly available plotting projects

The review considered repository visibility together with explicit workflow documentation, rendered examples and public issue reports. Stars and forks reflect project attention. They cannot establish user satisfaction, manuscript acceptance or independent validation. Repository totals for multi-skill collections do not belong to an individual module. File identifiers below are short Git blob prefixes at review. Links are live and can change. The choices here are original adaptations, with no imported code, prompts, fonts or design assets.

| Source inspected | Transfer and limit |
|---|---|
| [K-Dense scientific visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md), 44ea38c2 | Make the comparison and normalization explicit. A redundant channel may be a direct label, position or a line style. Avoid an automatic sequence of different symbols. [Issue 406](https://github.com/K-Dense-AI/scientific-agent-skills/issues/406) motivates a glyph check on the exported artifact. |
| [SciPilot](https://github.com/Haojae/scipilot-figure-skill), 212a6088 and [visual review](https://github.com/Haojae/scipilot-figure-skill/blob/main/references/visual_review.md), 62a2d1b8 | Combine programmatic checks with reopening the actual rendering, inspecting and redrawing. [Issue 2](https://github.com/Haojae/scipilot-figure-skill/issues/2) reports layout and font checks disagreeing with visual judgment. A single issue is a reported experience, not an independently reproduced error rate. |
| [Academic Figure Skills](https://github.com/Azhi-ss/academic-figure-skills), analysis file ab938cfe | Compare the paper's claimed operation against the implementation or equations first. Map inputs, named transformations and dependencies. Never add unverified edges to fill a diagram. |
| [Nature Figure Skill](https://github.com/jing1312/nature-figure-skill), da2843aa | Bring hierarchy and consistent semantics to the whole family. Recalculate all widths, fonts, keys and caption locations for the destination journal. |
| [Academic Figure Skill](https://github.com/TingxiYu/academic-figure-skill), 510c4b9c | Equal grids suit matched tasks. A mechanism and a small diagnostic warrant unequal space. The request for [additional chart types](https://github.com/TingxiYu/academic-figure-skill/issues/2) is a reminder to choose by data structure. |

Practice by hiding a paper's last figure. Predict the doubt it should resolve, the necessary data and the smallest readable layout. Then read the actual figure and caption. Explain any difference by the missing comparison, evidence limit or placement constraint. Transfer only the decision that fits the new paper.
