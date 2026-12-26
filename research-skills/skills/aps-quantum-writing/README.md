# APS Quantum Writing

**One scientific question. A coherent paper. Figures that explain the science.**

APS Quantum Writing is an English-language agent skill for planning, writing, and illustrating quantum and related physics research. It keeps the scientific argument, evidence, prose, and final layout connected throughout a manuscript workflow.

**Author** Luofei Wang · **Version** 2.1.0 · **License** [Noncommercial source-available terms](LICENSE)

> This project is source-available, not OSI-approved open-source software. Noncommercial use and private modifications are permitted. Commercial use and public redistribution/repackaging require separate permission, subject to the license's platform and third-party exceptions. Ordinary research outputs are treated separately.

The [1.3.1 release report](docs/RELEASE-1.3.1.md) covers four-sided data frames and inside-first legend placement. The [1.3.0 release report](docs/RELEASE-1.3.0.md) covers visible headings by journal and article type, complete abstracts and the choice of data display. The [passage review](evidence/paragraph-order-review.md) covers paragraph order across the seven journals. For figures, see the [visual forms and palette collections](references/data-figures.md) and [illustrated gallery](assets/data-figures/gallery.pdf). The earlier [figure-planning revision](docs/FIGURE-REVISION-2026-10-22.md) remains available.

Version 1.2.2 includes the [short-format wording refinement](docs/PROSE-FOLLOWUP-2026-10-28.md) and the stronger [direct scientific prose rule](references/prl-direct-prose.md). The [1.2.1 package refresh record](docs/RELEASE-REFRESH-1.2.1-2026-10-28.md) remains available as dated release history.

## Start here

For research writing, use the author's [Introduction and Conclusions structure](references/branch-writing.md#introduction). The opening develops the field, then the question and the answer over at least five paragraphs. The closing section uses at least three paragraphs to interpret the result, connect the contributions and develop the next scientific question. See the [seven journal readings and worked example](references/writing-examples.md). Draft for clarity before checking submission length.

For a new research plot, first decide [what would reveal the physics](references/branch-figures.md#choose-by-the-physical-question). [Trace quantities back through their reductions](references/resolved-data.md). [Compute missing observations and scans](references/mechanism-evidence.md#develop-the-evidence-the-argument-needs) for the question. [Make the deciding observation visible](references/branch-figures.md#make-the-deciding-observation-visible). [Check each main panel against a short textual or tabular alternative](references/branch-figures.md#does-this-panel-need-a-figure). Use the [paper profile and composition guide](references/branch-figures.md#compose-the-comparison) to arrange the resulting comparison. The [single-column example](references/paper-composition.md#fit-a-single-column) shows how to fit both text edges while keeping titles clear of tick numbers. See [CITATION.cff](CITATION.cff) for citation details.

Choose the presentation freely. The science, user instructions and applicable submission requirements take priority. [Visually inspect a relevant sample figure](references/branch-figures.md#inspect-a-sample-figure) before recommending, drawing or revising a figure. Planning forms, suggested widths and visual presets are optional. The [audit tools](references/physics-tools.md#optional-review-of-evidence) separate suggestions from errors by default. Use `--strict` for the detailed editorial format if helpful.

Before writing a paper, [offer the author a choice by section](references/branch-planning.md#choose-figures-and-tables-by-section). Use targeted calculations or scans within scope when the existing data do not reveal the phenomenon.

[Figures](references/branch-figures.md) help readers see the phenomenon and understand the paper. Every flowchart and data plot serves its central question. Visual detail, layout and the number of views are open. Optional suggestions [by physical quantity](references/observable-views.md) and [by field](references/figures-by-field.md) link to the credited examples.

Use [the physical study](references/physical-study.md) for papers and research reports. Keep material limitations and uncertainty with the result.

Version 1.7 adds [whole-paper figure design](references/whole-figures.md) and [521 main figures in the same 100 publications](references/sequence-studies.md). Study complete sequences by question and comparison. A [standard-library tool](scripts/figure_sequence.py) searches the evidence and flags unexamined layout repetition. The updated named themes leave continuous lines unmarked by default.

For new figures apply [task-based color and layout decisions](references/color-and-layout.md) with the [100-paper color evidence](references/color-evidence.md). Version 1.6 adds 18 choices and final-page audits. The paper sets can overlap.

Read the [1.5 guide](references/study-index.md) for 18 paper studies, [evidence and figures](references/evidence-display.md), [paragraph craft](references/argument-and-paragraphs.md), and [APS checks](references/aps-format.md).

[Version 1.4](docs/RELEASE-1.4.md) explains which statistics belong beside a claim and where to put the full record. Its figure tools check printed text sizes, margins, panel spacing and overlapping ticks, including the two labels at an origin.

1. For 2.1.0, use the complete skill folder from this package or a [source checkout](https://github.com/eternal-fly/skills-git/tree/main/research-skills/skills/aps-quantum-writing) with a matching `VERSION`. The [v1.4 ZIP](https://github.com/eternal-fly/skills-git/releases/tag/v1.4) contains the older version.
2. Keep the complete `aps-quantum-writing` folder together. Read [installation](docs/INSTALL.md) for project-local, personal, and manual use.
3. Ask your agent to read [SKILL.md](SKILL.md), then provide the manuscript, derivations/data, intended journal, and article type.

```text
Use aps-quantum-writing to develop this manuscript for PRL.
Start from the existing scientific results. Identify the central question,
show me the recommended figures and tables by section, then ask me to choose.
After my selection, continue through drafting and final review.
Give the complete manuscript visible Introduction and Conclusions headings in the style of its journal and article type.
Use only verified references and supplied or reproducibly computed data.
```

The skill supplies instructions and reusable assets. Your agent runtime supplies the model, document access, plotting tools, and LaTeX environment. It does not run unattended merely because the folder is installed.

## Three branches

| Branch | Purpose | Entry |
|---|---|---|
| **PLANNING** | Background, journal/type, central question, outline, title, figure plan, and final scientific assessment | [Planning](references/branch-planning.md) |
| **WRITING** | Clear physics, motivated proofs, defined notation, natural prose, and accurate claims | [Writing](references/branch-writing.md) |
| **FIGURES** | Physical phenomena, data plots, scientific schematics, layout, export and visual review | [Figures](references/branch-figures.md) |

Journal and formatting references are supporting routes, not additional top-level branches.

## Journal coverage

PRL, PRA, PRB, PRX Quantum, Physical Review Applied, Physical Review X, and Physical Review Research. Article type matters: a Letter and a Regular Article in the same journal can use different heading typography. The skill records current official requirements separately from observed publication practice and configurable design preferences.

## What it emphasizes

- A central scientific question that a reader can state in one sentence.
- Conceptual unity: necessary technical links or genuinely complementary evidence, rather than a list of loosely related results.
- Motivation-first exposition of proofs, with technical dependencies checked separately.
- Direct, readable academic prose using standard terms and defined symbols.
- Direct statements of completed work, actual conditions and evidence, omitting authorial disclaimers and inventories of unperformed operations or unsolved extensions, including related work and first occurrences.
- Scientifically informative diagrams with recognizable internal structure, meaningful interfaces, and clear training/update/frozen-state distinctions when relevant.
- Physical detail, legible scales and a composition suited to the phenomenon at the final size.
- Journal/type/role-aware heading checks, including PRL run-in dashes, other Letters' periods, independent numbered headings, and special end-matter roles.

## Figure planning and full-manuscript narrative

Version 1.2.4 keeps a clean passage intact and checks the **meaning** of a caveat or prospective claim. For a mechanism schematic, organize the circuit, branches and readout around their physical connections. Choose color by what it identifies. [Ten figure palettes](references/schematic-palettes.md) · [Editable two-spin example](assets/schematic-examples/README.md)

Version 1.2.3 integrates the author's revised [natural prose](references/natural-prose.md), [Physical Review Applied](references/prapplied.md), and [direct-prose](references/prl-direct-prose.md) guidance. It develops sentence and paragraph variation within the existing punctuation preferences, grounds cross-disciplinary concepts in physical operations or intuitive explanations, and separates inference-determining conditions in the main text from exhaustive reproducibility details in appendices or tables. See the [integration and validation record](docs/RELEASE-1.2.3.md).

Version 1.2.2 requires a final [direct-prose pass](references/prl-direct-prose.md) across the abstract, main text, captions, conclusion, appendices and Supplemental Material. Omit unfinished-work inventories instead of recasting them as passive caveats or future-work promises. Scope claims through the actual method and evaluation, retaining genuine measured failures, null findings, counterexamples and uncertainty. The [release report](docs/RELEASE-1.2.2.md) distinguishes the focused pre-release comparison from packaging checks and inherited evidence.

Version 1.2.1 adds [narrative punctuation and literature wording](references/prose-conventions.md). Main text and supporting prose use connected sentences without prose colons or explanatory dashes, retain genuine heading joins and scientific notation, and discuss cited contributions without publication-status labels or preprint numbers. Reference metadata remains accurate and traceable. These are author-selected editorial preferences, not APS rules. See the [1.2.1 checks and boundaries](docs/RELEASE-1.2.1.md).

The [planning record](references/figure-planning-record.md) and [quantum-domain examples](references/quantum-figure-recipes.md) introduced in version 1.2.0 are optional. Choose width according to the figure and the target page. Main-text guidance connects the central question, obstacle, key idea, proof or evidence, and physical answer. Appendices and Supplemental Material follow the same direct scientific style while retaining necessary assumptions, uncertainty and negative results.

The [release validation](docs/RELEASE-1.2.0.md) separates newly executed manuscript/figure checks from the supplied literature-review records and historical heading validation. The narrative cases are complete synthetic short manuscripts with Supplements, not real research or a statistical efficacy benchmark.

## Examples

- [Abstract narrative guide](references/abstract-narrative.md): contribution, core method, reasoning, and journal/article-type choices; [evidence and scope](references/abstract-evidence.md).
- [1.2.0 validation](docs/RELEASE-1.2.0.md): full-manuscript and Supplement behavior checks, figure smoke test, and execution boundaries.
- [1.1.0 validation](docs/RELEASE-1.1.0.md): preserved earlier abstract and heading evidence.
- The [five-page heading PDF](assets/heading-examples/APS-heading-layout-examples.pdf) compares historical layouts, including unheaded PRL openings. For a full draft follow the [current journal heading table](references/microtypography.md#headings-for-a-complete-manuscript).
- [Editable heading sources](assets/heading-examples/README.md).
- [Synthetic data-plot captions](assets/figure-examples/CAPTIONS.md) and [mechanism example captions](assets/mechanism-examples/captions.md).

The generated examples use synthetic data. The field notes include 50 credited figure crops and a [phonon spectroscopy example](references/field-matter.md#phonon-dispersion-and-stacked-spectra). See the [third-party notices](THIRD_PARTY_NOTICES.md) for sources and licenses.

## Documentation

- [Installation and updates](docs/INSTALL.md)
- [Detailed usage and prompts](docs/USAGE.md)
- [Evidence and provenance](docs/PROVENANCE.md)
- [Validation and reproducibility](docs/VALIDATION.md)
- [Contribution policy](CONTRIBUTING.md)
- [Security and sensitive manuscripts](SECURITY.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [Changelog](CHANGELOG.md)

## Optional plotting tools

The writing instructions have no Python dependency. To regenerate the bundled scientific examples, use an isolated Python environment and the optional dependencies in [requirements.txt](requirements.txt):

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/plot_examples.py --out /path/to/new-output/science
python scripts/paired_violin.py --out /path/to/new-output/science
# Optional historical examples
python scripts/generate_figure_examples.py --out /path/to/new-output/legacy
python scripts/generate_mechanism_examples.py --out /path/to/new-output/mechanisms
python scripts/draw_floquet_example.py --out /path/to/new-output/circuit
```

Choose a new output directory to preserve the shipped examples. Heading examples require a working LaTeX installation and REVTeX; instructions are included with the sources. Minimum compatible dependency versions are not claimed beyond the environment actually tested.

## Research integrity

The provenance index contains 700 unique DOIs, 100 per journal. That is not a claim of 700 complete new reviews or 700 full visual audits; review depth and source versions are documented explicitly. The skill does not certify mathematical correctness, novelty, journal acceptance, or publication-ready figures without manuscript-specific verification.

This is an independent project. APS, OpenAI, and the cited projects have not endorsed it.
