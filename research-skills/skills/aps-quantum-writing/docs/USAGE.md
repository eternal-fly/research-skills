# Usage guide

The prompts below illustrate possible requests. Adapt the prompts and visual settings freely. Before recommending, drawing or revising a figure, [inspect a relevant sample image](../references/branch-figures.md#inspect-a-sample-figure). Use the [planning tools](../references/physics-tools.md#optional-review-of-evidence) when helpful.

## Supply the scientific material

For a full manuscript, provide the intended audience, target journal and article type, core model or experiment, definitions, derivations, numerical/experimental data, trustworthy references, and any existing draft. State the working language and relevant constraints. Begin by [identifying the physical link a reader needs](../references/mechanism-evidence.md). In substantive development, recover, derive or compute missing information within the authorized scope and let the results determine the claim. Preserve the limits of fixed-data editing. Beyond the author's figure choices, ask only about critical gaps that cannot be resolved independently.

Before drafting a paper, [let the author select figures and tables by section](../references/branch-planning.md#choose-figures-and-tables-by-section). Explain any proposed supplementary calculations or scans. Continue from the choices already made or delegated. A local edit can proceed directly.

## Full-manuscript prompt

```text
Use aps-quantum-writing for this manuscript, targeting Physical Review X.
Use the supplied derivations and data as the factual source of truth.
First state the single scientific question and the evidence needed to answer it.
Show me all recommended figures and tables with their proposed locations.
Ask which ones I want in each section and wait for my choices before drafting.
Keep mathematically distinct results only when their role in the answer is clear.
Finish with a conceptual-unity assessment and a concrete revision priority.
```

A good result is a readable argument with traceable evidence, not a list of every theorem available. Complementary measurements or independent theoretical bounds may belong together even without a direct theorem-to-theorem dependency.

## Theory and proof exposition

```text
Rewrite this proof so a physicist can follow why each step is needed.
Introduce the question, obstacle, and useful construction before technical lemmas.
Define each symbol at first use. Give a small example where it improves understanding.
Preserve the assumptions and proof strength; separately verify the dependency graph.
```

The reader's order of understanding need not equal the order in which lemmas were first proved. Avoid circular reliance even when the exposition presents a main idea before its technical justification.

## Natural academic prose

```text
Improve this section's clarity and rhythm while preserving its scientific meaning.
Use standard terms, concrete subjects, and direct statements of the conditions
under which the result applies. Remove unnecessary commentary about work not done.
Keep genuine uncertainty, relevant counterexamples, and negative findings accurate.
```

This is not an authorship-detector evasion tool. Natural prose comes from precise meaning, logical transitions, selective emphasis, and revision. Do not invent a personal voice, evidence, limitations, or claims of novelty.

## Data-figure prompt

```text
Use the paper's data to help readers see the phenomenon and understand the
central result. Choose the views and layout freely. Keep the source, units,
conditions and relevant uncertainty clear. Inspect the final placement
with the caption. Provide editable source and final exports.
```

Several views can explain the same result. If the records support only a summary, keep its limits clear. Do not invent observations to fill a gap.

## Scientific-schematic prompt

```text
Draw the process that helps readers understand the paper's central question.
Show how the physical objects or information change through the relevant
operations. Check connections against the model and labels at the final size.
```

See the [figure guide](../references/branch-figures.md) for examples.

## Heading and layout prompt

```text
Audit this PRA Letter for heading microtypography.
Keep the Introduction and Conclusions headings visible. Check the headings for the scientific sections between them.
Route by journal, article type, and heading role. Check the rendered PDF for
run-in versus display structure, font, numbering, punctuation, and natural wrapping.
Check acknowledgments, data availability, and appendix roles separately.
```

Use [microtypography](../references/microtypography.md) and the [five-page preview](../assets/heading-examples/APS-heading-layout-examples.pdf). Current PRL main labels use an em dash; other Letters' selected labels use a period. A long run-in label may wrap naturally. An explicitly forced paragraph break after the label is a different issue.

## Final scientific assessment

Ask for the central question in one sentence, the assumptions → result → significance of major contributions, and the technical or complementary role of each. Apply deletion and split tests, distinguish novelty from importance, assess whether an oracle/toy model represents the claimed problem, and compare the title/abstract with the actual evidence.

The final assessment should assign A–D conceptual unity, give the reader's one-sentence takeaway, decide whether the manuscript principally solves an important problem or displays provable results, and prioritize the next revision. Journal positioning requires current comparisons and concrete evidence; theorem count, proof difficulty, or crowded keywords are not proxies.

## Deliverables and boundaries

Keep the manuscript's organization appropriate to its journal; do not impose one file per section. Retain editable figure sources, data provenance, build instructions, and a concise record of what was actually compiled or visually checked. A source edit, a successful export, and a visually accepted page are different milestones.

Use this project within [its license](../LICENSE). Private local changes are permitted for authorized use. Public modifications, repackaging, and commercial uses require the specified permission. Research manuscripts and figures are covered by the separate output clause, not automatically relicensed as this skill.
