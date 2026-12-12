---
name: aps-quantum-writing
description: Use when writing, restructuring, or formatting quantum-research manuscripts and scientific figures for PRL, PRA, PRB, PRX Quantum, Physical Review Applied, Physical Review X, or Physical Review Research.
metadata:
  version: "1.4"
---

# APS Quantum Research: Planning, Writing, and Figures

See [VERSION](VERSION) for the installed build and the [usage guide](USE_GUIDE.md) for a quick start.

Connect the manuscript and its figures through one central physical question: where existing explanations fall short, what answer the evidence provides, and how that answer changes understanding. Preserve the source manuscript's facts, mathematical meaning, and strength of evidence. Write directly, develop the necessary background, and let scientific purpose determine the figures.

## Scientific judgment and scope

For a new claim or a substantive reframing, assess what the evidence would justify before settling on a story. Compare the strongest plausible alternative, the observation that could distinguish it, and what changes if a central result is removed. If the preferred interpretation fails, narrow it or keep the explanations separate. Do not invent a unifying mechanism. Give an independent verdict when asked to review. An exploratory comparison or a discussion of alternatives can end in chat. Preserve the requested editing scope, and synchronize the full manuscript only for a complete revision or delivery.

## Three conditional branches

This is one skill with three task-dependent branches. Do not load every reference by default.

- **PLANNING**: For a complete manuscript's goals, progression from background to the central question, outline, working title, text–figure layout, continuous execution, and final assessment, read the [planning branch](references/branch-planning.md). Manuscript titles and abstracts, heading microtypography, REVTeX, and single- or double-column floats are on-demand references within this branch.
- **WRITING**: For drafting, developing, or restructuring manuscripts, introductions, proofs, conclusions, appendices, Supplemental Material, citations, and prose, read the [writing branch](references/branch-writing.md). Fully develop the physical problem and literature gap, and explain the reasoning clearly. A local one-sentence edit can be handled directly.
- **FIGURES**: For designing, generating, and checking scientific data plots and mechanism, apparatus, or workflow diagrams, read the [figures branch](references/branch-figures.md). First choose discriminating evidence and physical relationships; then use its fixed figure-plan fields, assign flexible panel roles, and choose the figure type, layout, and style. Quantum-domain recipes are on-demand references. Start single-column unless specified otherwise, widening only when mechanism, geometry, or final-size readability requires it.

For quantitative artwork, reserve sparse scatter plots and jittered point overlays for a central finding that depends on individual positions, pairings or exceptions. For supporting comparisons, choose a distribution, an ordered trace, a bar or a compact numerical summary that preserves the evidence. [Choosing when to show individual points](references/data-figures.md#when-to-show-individual-points). Preserve an established color identity across related panels.

Draw all four thin sides of each rectangular data panel, including quantitative insets. Put a frameless legend in clear space inside its panel first. Move it outside only when the complete key cannot fit inside at final print size without covering evidence or labels. Keep the manuscript figure caption below the artwork. [Frames and legend placement](references/figure-style.md#data-frames-and-legend-placement)

When revising an introduction or conclusion, use the Writing branch to [close the introduction](references/branch-writing.md#closing-the-introduction) and [open the conclusion](references/branch-writing.md#opening-the-conclusion). Consult the selected journal profile for examples of how the order changes with the contribution.

PLANNING coordinates WRITING and FIGURES for a complete manuscript. These are the only three top-level branches. The user's existing choices of journal, language, data, structure, and layout take precedence.

Keep the estimate, decisive comparison, independent sample size, uncertainty and material limitations near the inference. For run lists, random seeds, uncertainty, failed trials or long sweeps, apply [results and reproducibility](references/branch-writing.md#results-and-reproducibility). Preserve the details in an actual, referenced destination. For data artwork, [measure the final layout](references/figure-style.md#measure-the-inserted-layout) and inspect the exported pixels. Keep the scope of local edits and faithful translations intact.

## Abstract tasks: use the dedicated writing reference

The abstract must communicate the core contribution, core method, and core reasoning in a coherent, rigorous narrative that follows natural reading and writing habits. Preserve the decisive scientific idea rather than replacing it with a generic method label or omitting it for a smoother “physical story.” Distinguish necessary reasoning from full proof or implementation detail. Apply this through the manuscript's own scientific relationships, not a template copied from a particular example. Treat this as this skill's editorial standard, not a universal APS sentence template.

For a new abstract, a revision or a request to shorten one, use the [abstract guidance](references/abstract-narrative.md#check-the-delivered-abstract-against-the-paper) and the target journal profile. Read the actual results before revising an existing paragraph. Return a complete, self-contained technical abstract. After the final cut, compare what the paragraph actually says with each finding needed to answer the paper's central question, including how it was established and where it holds. Keep a Popular Summary and a suitability statement separate.

## Headings for a complete manuscript

In a complete original-research draft or a full formatting pass, open the main text with a visible **Introduction** heading, name its substantive divisions, and close with a visible **Conclusions** heading. Carry these headings from the outline into the delivered text and rendered manuscript. This is the author's standing format choice. Use the [journal and article-type table](references/microtypography.md#headings-for-a-complete-manuscript) for their appearance. PRL uses italic run-in `Introduction—`, other supported Letters use italic run-in `Introduction.`, and Regular or Research Articles use the displayed, numbered `I. INTRODUCTION`. Apply the same principal-heading style to Conclusions. Acknowledgments, data availability and appendices have separate rules.

## Continue to completion rather than requesting approval at every stage

For a complete manuscript, load PLANNING and resume from the existing state: background → journal/article type → central question and claim → unity and outline → working title → figure set → complete draft → title/abstract revision → compilation and visual checks → brief substantive assessment. Continue when the materials are sufficient. Ask only about specific gaps that affect scientific conclusions or required authorization. For a local task, enter the relevant branch directly without repeating the full workflow.

## Shared requirements

- In narrative main text and supporting-material prose, use connected sentences without colons or parenthetical/explanatory dashes. Preserve a dash that joins a correctly formatted run-in heading to its body. Introduce cited work through its scientific contribution, using existing research or verified authors' recent work rather than publication-status labels or preprint identifiers. For short conference or journal manuscripts using fuller reference material, retain the original scientific wording without adding extended/expanded-version labels. Apply this even to local edits; follow [prose punctuation and literature wording](references/prose-conventions.md) for scope, heading choices, and preservation of mathematical and bibliographic syntax. These are editorial preferences, not APS requirements.
- Develop the central physical question through the key idea, proof or evidence, and its physical answer. Give the actual evidence type and conditions beside each result. In a final read of the abstract, text, captions, conclusion and supporting material, keep clear, supported prose as written. Remove a disclaimer or an implied promise about an unstudied extension, even on first mention. Preserve measured nulls, uncertainty and counterexamples. Use the [direct-prose guide](references/prl-direct-prose.md) when a sentence mixes a result with a caveat.
- The configurable default for a complete manuscript is usually about 30–40 references, adjusted naturally to its content rather than made identical across manuscripts. This is a writing default that users may override, not an APS requirement. Include only real, verified references that serve the argument. If coverage is thin, review the literature needs and search before considering the count; never pad the bibliography.
- Do not invent results, uncertainties, citations, or priority claims, or present synthetic examples as research data. When evidence is insufficient, deliver the usable portion and identify the specific gap blocking the conclusion.
- Deliver a usable manuscript or reproducible figure sources. Perform routine checks without automatically appending a long audit table. State which figures and source files were actually generated, rendered, or compiled.

Read the [historical 400-paper evidence ledger](references/evidence-ledger.md) and the [additional 300-paper, three-journal ledger](references/evidence-ledger-v12.md) only when tracing sources. The underlying corpus contains 100 records for each of seven journals, totaling 700 unique DOIs. As documented in [provenance](docs/PROVENANCE.md), the recovered historical archive contains 390 short observation notes and 10 holdout placeholders; 128 of those notes carry truncation markers. The additional 300 papers have individual main-text and principal-caption review records; actual image inspection is counted separately. Do not claim that all 700 papers were reread closely or have 700 complete commentaries. These observations support conditional editorial choices; they neither replace current APS rules nor provide causal statistics on writing effectiveness.
