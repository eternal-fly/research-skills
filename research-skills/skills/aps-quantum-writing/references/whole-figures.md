# Design the paper's figures together

Read the graphics alongside the paper's central argument. A check in the supplement may explain how far the result can be trusted. A diagram of the protocol may explain what a plotted signal means. Leave unrelated material in project notes. A local correction can preserve a working comparison. A complete proof may need no artwork.

## Follow the physics across figures

Consider how a reader moves from one view to the next. A real-space pattern and a momentum-space feature may express the same order. Pointing out their correspondence can give the reader a physical picture that neither view offers alone. Preserve the [scope of the result](conceptual-unity.md).

[Develop the evidence](mechanism-evidence.md#develop-the-evidence-the-argument-needs) for each central physical change. Order comparisons by what the reader needs to understand next. Keep an exception next to the generalization it limits. Put a proposed mechanism close to the observation it explains. A later method or reliability section should not separate these solely because files were produced in that order. Trace each plot to its source arrays, measurements or defining equations. Keep matched conditions, uncertainty and relevant failures visible. Include unfavorable regimes when they bear on the claim.

Look across the set for repeated reductions. Many different final quantities may all have lost the same coordinate or competing process. [Restore it where the reader needs it](resolved-data.md). A central effect may be best served by one detailed comparison in place of several small summaries.

Choose the medium for the reader's task. [Try replacing each panel](branch-figures.md#does-this-panel-need-a-figure) by its concise numerical equivalent. If the same physical relationship remains equally clear, use the shorter form. When a supporting table already contains the values, cite it once. Routine checks generally belong in supporting material, while a dependence of operational error on physical parameters may be the discovery. State the interpretation and its scope in prose.

Let the order follow the science. An anomaly may precede the model. A workflow can appear when the operation first becomes essential. [Published sequences](sequence-studies.md) can suggest alternatives if the arrangement is unclear. Transfer useful relationships without inheriting another paper's panel counts, widths or subject matter.

## Choose a diagram by the misunderstanding it prevents

| What a reader might get wrong | Graphic to consider | Check against the results |
|---|---|---|
| Which bodies interact, which sites or qubits carry the excitation, which components share resources | System, graph, geometry or circuit with oriented coordinates and physical labels | Keep the site order, boundaries, couplings, state labels and measurement basis used by later axes. |
| How a state or data set is transformed, what is shared, trained, reset, sampled, measured or fed back | Workflow, timing sequence or algorithm diagram | Name input, operation and output. Label branch conditions, external resources, classical feedback and measured observables. Separate training from inference. Show the changed step and the baseline it replaces. |
| Which of several histories contributes to the same amplitude | Alternative paths converging on the same destination, with starting conditions | Distinguish alternatives from successive operations. State whether amplitudes, probabilities or independent samples combine. Do not turn a decomposition into a causal order. |
| Both physical adjacency and operational order | Two coordinated views with the same object names, or one view when time order is explicit | Give geometry and time different visual conventions. A wire, interaction, flow of data and causal claim have different meanings. |

A workflow is not compulsory for an algorithm. A memory hierarchy can explain timing, while a loss function may only need an equation. For a measurement protocol, connect preparation, evolution, readout and inference to the actual plotted response. Count postselection, repeated shots and conditioning where relevant. Pseudocode can carry exact loops beside a diagram of dependencies. Verify a schematic against the model or implementation. Use verified structure renderers, circuit tools, scientific projections or original vector artwork as appropriate. Check coordinates, allowed operations and topology against the source. Link a dense inset to its parent by the same physical labels or scales. Do not use decorative image synthesis for data or topology.

## Decide scale and placement across the set

Consider the visual emphasis of the set. Let the main phenomenon occupy the space it needs, even if a compact estimate already establishes the conclusion. A detailed composite, a sequence of snapshots or a single panel can each make the physics clear. Choose the reading order and scale for the [relationship being described](mechanism-evidence.md#what-can-the-reader-decide).

- At the intended size, judge which observations need to be read together and which deserve space near separate discussions. Check labels, geometry, total height including captions, proximity to the text and any disruptive page breaks. A contact sheet or an alternate width can help with an ambiguous layout.
- Align corresponding axes or table rows when it improves the comparison. Choose keys, direct labels or a shared legend to suit the space. For APS, keep each figure caption beneath its artwork. Define conditions, uncertainty, sign conventions and selection limits where needed.
- Repeated arrangements can help readers switch between the same coordinates. Vary them when the scientific task changes. Neither uniformity nor variety earns extra credit.
- For scans, show the supported domain. A cut can clarify where explanations diverge. Make undersampling, masked points and excluded regions distinct from low values. Preserve measured support and a physically meaningful zero. Never join independent categories as a trajectory, turn a few unstructured samples into a smooth field, or use density estimation without enough independent data.

## Keep physical identities recognizable

Choose visual correspondences worth preserving across a page turn. A common identity may persist through labels, position, stroke or color. Quantitative scales have their own meaning. Use the [color guide](color-and-layout.md) as a resource, or build a more suitable palette.

For direct magnitude comparisons, keep units, normalization and limits comparable. Distinguish missing observations, clipping and zero. Local scales may expose shape differences when their meanings are explicit. Label changes that could lead to misreading.

Inspect the finished figures at insertion size, looking for ambiguities at crossings, overlaps, sign changes and weak features. Check monochrome reproduction or color-vision simulations where color is important. A stroke change, direct label or separate panel can preserve the comparison.

## Check the sequence against actual pages

Compare the physical information conveyed by each candidate before comparing page layouts. After pruning, renumber panels, reflow the remaining artwork and verify captions, text references and table references. Keep an accepted composite together when it relates the phenomenon to its control. For changes of width begin with independently readable comparisons. Uniformity alone does not justify dismantling a useful figure.

Check all figure thumbnails in reading order, then the real placements with captions. For a run of three or more wide floats or the same grid serving different tasks, compare the simplest figure at column width, keeping the same printed text and scientific limits. Also check whether the most coupled figure benefits from adjoining panels. Earlier user choices take priority. Retain a repeated layout when it makes a comparison easier. Avoid quotas.

In the optional sequence JSON, `width`, `layout`, `why_width` and `colors` refer to actual figure choices. For a panel-level check supply `panel_colors` as a list of object-to-color mappings in reading order. Use stable role names and exact color strings. Reusing at least two colors for disjoint roles prompts an inspection. A local key or a deliberate reset can be described in `color_reason`. This check cannot see rasterized palettes or undeclared choices. A missing record never substitutes for reading the actual pages.

## Structured review when useful

A [paper record](evidence-display.md#structured-placement) or [per-figure notes](figure-planning-record.md) may help coordinate complex work. The [example](../assets/planning/sequence.example.json) illustrates a JSON interface with inspection pending. In this format, `figures` lists main exhibits and `destinations` holds additional material. The optional `study` can capture the phenomenon, observation, interpretation and significance. Examples of calls from the package root follow.

```sh
python scripts/figure_sequence.py --audit assets/planning/sequence.example.json
python scripts/figure_sequence.py A03 NC08
python scripts/figure_sequence.py --find "offset" --full
```

If useful, `family` and `alignment` describe related comparisons. The legacy fields `repeat_reason`, `uniform_reason` and `mark_reason` can carry context already known to the authors. A `bound_key` identifies the meaning of a bound. Mark a view as reviewed only after actual inspection. A syntactically valid record cannot verify the scientific claim or appearance.
