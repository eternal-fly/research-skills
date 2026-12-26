# User guide

Use the material selectively. Start from the current work and skip irrelevant steps. For full research writing, use the author's [Introduction](references/branch-writing.md#introduction) and [Conclusions](references/branch-writing.md#conclusion) structure. Examples and editorial suggestions leave room for the science. The optional [review commands](references/physics-tools.md#optional-review-of-evidence) accept short records. Use `--strict` only for a detailed record check.

Before drafting a paper, [list all recommended figures and tables by section](references/branch-planning.md#choose-figures-and-tables-by-section) and ask the author to choose. Honor prior choices and delegation. This conversation is separate from the optional technical records.

Write a [clear abstract](references/abstract-narrative.md) before checking submission length. See [a worked example and seven journal readings](references/writing-examples.md). Keep the physics and [core equations](references/branch-writing.md#core-equations-and-numerical-detail) together. Check [supporting citations](references/prose-conventions.md#citations-in-supporting-material) in the rendered files.

For [figures](references/branch-figures.md), look for the [physical observation or operation](references/mechanism-evidence.md) that helps the reader understand the paper's central question. Follow it through a flowchart, data plot or several complementary views as appropriate. Before recommending or drawing a figure, [open a related sample and inspect the image](references/branch-figures.md#inspect-a-sample-figure). Optional tables offer ideas [by physical quantity](references/observable-views.md) or [by field](references/figures-by-field.md), with links to examples.

When choosing a physical figure, [decide which process the reader needs to observe](references/branch-figures.md#choose-by-the-physical-question), then [compute missing data or scans](references/mechanism-evidence.md#develop-the-evidence-the-argument-needs) within scope. Inspect the complete source before redesigning it. [Recover the observations behind summaries](references/resolved-data.md) and compare the proposed figure with the full result. Respect the designated execution environment for both scans and numerical checks. Before reserving space, [check what the reader would lose if each panel were replaced by prose or a table](references/branch-figures.md#does-this-panel-need-a-figure). Numerical detail alone can stay in a table or the supplement.

For new plots use [the local paper profile](references/branch-figures.md#compose-the-comparison). When multiple series need identification, try a [frameless legend in an open region of the data frame](references/paper-composition.md#put-the-key-where-the-reader-compares-the-data). The [same-data width demonstration](references/paper-composition.md) renders a narrow and a wide solution without resizing labels. For [single-column figures](references/paper-composition.md#fit-a-single-column), compare both visible margins and the separation of y-axis titles and numbers across all figures printed at the same width. The earlier galleries are useful for reproducing historical assets.

For a physical study, consult [the narrative and supporting record](references/physical-study.md). For structured review see the [placement fields](references/evidence-display.md#structured-placement).

For a complete sequence start with [selection, diagrams and page design](references/whole-figures.md). From the package root run `python scripts/figure_sequence.py A03 NC08` for two short papers with opposite width choices or `python scripts/figure_sequence.py M10 M09` for two algorithmic papers with different diagram decisions. See [methods and limits](references/sequence-studies.md). The new comparison option in the per-figure validator is `single_column_check="comparison_prefers_double"`. Give the observed advantage in `reason` when both designs fit.

The [color and layout options](references/color-and-layout.md), [100-paper color study](references/color-evidence.md) and [data guide](references/evidence-display.md) can help with specific decisions. The [study index](references/study-index.md) distinguishes publication PDFs from author layouts. Check the [APS article type and declarations](references/aps-format.md) before submission.

For [version 1.4](docs/RELEASE-1.4.md), see [results and reproducibility](references/branch-writing.md#results-and-reproducibility) when presenting numerical evidence and [inserted layout checks](references/figure-style.md#measure-the-inserted-layout) when plotting. The checksum manifest covers the installed files. Earlier validation reports describe their respective versions.

Start with [installation](docs/INSTALL.md), then read [detailed usage](docs/USAGE.md).
The skill entry is [SKILL.md](SKILL.md). Load only the planning, writing, or figure branch needed for your task.

For complete manuscripts, use the [journal heading table](references/microtypography.md#headings-for-a-complete-manuscript). For abstract drafts and revisions, [check the final paragraph against the paper](references/abstract-narrative.md#check-the-delivered-abstract-against-the-paper).
For evidence coverage, see [provenance](docs/PROVENANCE.md).
Browse the [visual forms and palette collections](references/data-figures.md) or open the [English figure gallery](assets/data-figures/gallery.pdf).
