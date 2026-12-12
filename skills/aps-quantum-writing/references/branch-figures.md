# FIGURES: decide what a figure establishes before deciding how it looks

Use this branch for scientific figure planning and Python plotting. Whole-manuscript figure placement, column widths, and page budgets belong to [PLANNING](branch-planning.md) and its final-format references. For fonts, lines, output formats, and statistical integrity, read the [technical figure style baseline](figure-style.md). Without data, deliver a figure design rather than fabricated research results.

For a rectangular data plot or quantitative inset, draw the four thin axis spines. Place the full series key inside a clear area of the panel. Use an exterior gutter only if the key would cover data, uncertainty, a threshold or a label, or is too large for the panel at publication size. Verify the chosen position on the exported figure. [Frames and legend placement](figure-style.md#data-frames-and-legend-placement)

For new or substantially reorganized figures, use the fixed [figure planning record](figure-planning-record.md). Start from the physical comparison, then assign panel roles and bind them to the existing data provenance chain. For quantum tasks, consult only the relevant [quantum figure recipe](quantum-figure-recipes.md); recipes do not prescribe a figure count or require every role.

For data plots, use [final-size layout checks](figure-style.md#measure-the-inserted-layout) on the rendered output. Check the tick labels at every corner, their distance to the frame and the gap between neighboring panels before changing fonts. Keep the scale, error bars and units fixed when repairing a space problem. If a colorbar shrinks one panel out of alignment, reserve a separate column for it. Inspect the result again after placement in the paper.

## From a claim to discriminating evidence

Identify the supported physical judgment, the observations that enter it, and the comparable conditions. An ordered scan, a set of independent samples, a field on two coordinates and a collection of estimates with uncertainty have different data requirements. Keep the unit of observation, coordinates, masks and uncertainty explicit.

Before drawing scattered points, name the central finding a reader can check from their individual positions. Keep the points when that check depends on them. For a supporting panel or background layer, prefer the simplest equivalent display of the distribution, trend, group magnitude or uncertainty. Apply the same choice when revising an existing figure. [Visual forms and palette collections](data-figures.md#when-to-show-individual-points).

A finite-size trend is not a scaling collapse; spectral collapse is not data collapse; deterministic time evolution is not a stochastic single-shot trajectory; a Wigner quasiprobability is not an ordinary sample histogram. Name the actual data object instead of substituting visually similar evidence.

For mechanisms, apparatus, circuits and inference workflows, map the scientific objects and their dependencies with [schematic design](scheme-design.md). Reserve space for the operation that explains the result. Place parallel inputs beside their shared interface and return paths close to their targets. Use [schematic palettes](schematic-palettes.md) to bind fills and lines to physical roles. Carry those identities into linked panels. Render the final physical width and trace each path from input to observable.

## Column choice: single column first

Unless the user specifies otherwise, begin with the target template's single-column width. Apply the [mechanism, reading, geometry, and economy checks](figure-planning-record.md#single-column-first-with-an-explicit-escape-test) at final insertion size. Keep single column when it works; use double column when a necessary mechanism/comparison or final-size readability cannot be preserved after reasonable layout repair, and record the reason. Panel count alone decides neither width nor figure count. Do not shrink text, break a coupled mechanism, or flatten ordinary scalar plotting areas to force a single-column fit. Retain all scientific aspect-ratio exceptions below.

## A figure set is not a uniform panel grid

Arrange the main result, mechanism/control, range of applicability, and synthesis in reading order. One figure may serve several of these roles; there is no one-role-per-figure requirement. Choose dominant panels and secondary validation panels. Place the most important comparisons next to each other with comparable coordinates, but do not force unlike data to share axes.

- Default to near-square plotting areas for ordinary scalar curves, scatter plots, error bars, and small categorical plots; avoid unjustifiably flat panels. This describes each axes box's physical shape, not the whole canvas or an equal ratio of data units.
- Long time traces, dense spectral scans, broad phase diagrams, or numerous categories/long labels may genuinely need wide or tall panels. Record the reason in the figure plan.
- Two-dimensional correlation/phase-space plots and plots with symmetric coordinates often suit near-square panels; the data's geometry determines the coordinate aspect ratio.
- A dominant heatmap with a few parameter cuts, or an apparatus/pathway plus response and control, can use unequal-width GridSpec layouts to establish a clear hierarchy.
- Single-column vertical stacks suit related results with a clear sequence and readable axis text. Complex mechanism comparisons or long axis labels may work better across both columns.
- A manuscript may mix wide, square, and composite figures, with no quota for any shape. If every figure has exactly the same size/layout, check that the scientific task, rather than a default template, actually justifies it.

Follow [left alignment and panel proportions](figure-style.md#left-alignment-and-panel-proportions-in-data-figures) to reduce uninformative space to the left of y-axis annotations, bringing the complete figure content close to the text column's left edge. Align stacked panel frames and y-axis titles sensibly while retaining safe margins. Center x-axis titles, shared bottom titles, and bottom notes/legends within their respective reference areas. Manuscript captions still follow the journal template. Check the near-square default and its scientific exceptions panel by panel; do not compress an entire figure group into a square.

Keep color identities, fonts, line styles, panel labels, and units consistent while retaining necessary differences in aspect ratio and panel size. Balance means that visual weight matches evidential importance, not that all shapes receive equal space.

## Keep structure, process, and quantitative tests close together

When structure affects performance, place components next to their response, sensitivity, or error diagnostics. When explaining a protocol, encoding, or inference workflow, track the same scientific object through successive stages wherever possible, preserving corresponding positions, symbols, and colors. Reuse comparable axes and normalization for controls, adding actual residuals or differences when needed. This increases information density and reduces the work of finding correspondences across figures.

Specific examples from the three added journals support these practices; see the [additional evidence ledger](evidence-ledger-v12.md) and each journal profile. Caption-only review supports judgments about scientific roles; conclusions about color, spatial organization, and actual readability are limited to samples explicitly recorded as visually inspected. Small diagnostics next to components may use proportions suited to the comparison; still check the near-square default and scientific exceptions for each main data panel.

## A short plan to record before plotting

Use the same fixed fields in the [figure planning record](figure-planning-record.md) for each figure: claim and conditions; physical discrimination; evidence sequence; panel roles and source records; comparator and uncertainty; principal scientific challenge; visual semantics; first main-text discussion; width/height and single-column assessment; open checks and artifacts. Each field can be brief for a simple figure, and existing provenance records may be linked rather than repeated. Mark missing inputs and justified non-applicability explicitly. Do not generate an attractive figure first and invent its mechanism afterward.

The same research data may support different presentations, but do not smooth away structure, selectively truncate ranges, change statistical units, or manufacture uncertainty. Captions must distinguish data, calculations, schematics, and fits. See the [technical baseline](figure-style.md) for detailed requirements.

## The provenance chain from data to panel

Reuse existing records and retain a minimal reproducible chain for every panel: data file/version → columns or arrays and units → filtering, aggregation, normalization, and fitting methods → script/parameters → figure file and caption. Distinguish measured data, simulations actually computed from the specified model, theoretical curves, conceptual schematics, and mock values used only for layout. Simulations with documented methods and computational provenance can be research evidence; arbitrary placeholder numbers cannot.

For a few estimates, use a short table or labeled intervals on a common scale. Preserve uncertainty and any one-sided theoretical bound as distinct quantities, along with the zero or threshold that gives the comparison meaning. For an association or residual that bears directly on the main claim, retain the observed coordinate pairs. A distribution requires samples, and a field requires physical coordinates and a meaningful scale. Identify the basis of each statistical interval and report numerical convergence separately.

If data or essential definitions are missing, provide an executable design and precise gaps, and continue with the parts that can be drawn. When inputs and tools are complete, generate the figures, inspect the finished output, and correct it; figure-type suggestions or prompts do not replace final artwork. Schematics and data figures share symbol/color identities while retaining their own scientific meanings. Schematics also require a content check: inputs, constraints/transformations, and outputs must be traceable; the main artwork must visibly show the paper's specific relationships; fixed/varying objects, measured/inferred quantities, and exact/approximate conditions must remain distinct. Check these relationships in the final-size rendering; accurate language in a plan cannot replace rendering validation. Assess scientific meaning/rendering separately from matching the user's visual reference. The latter requires an actual comparison of structural representation and spatial organization; technical success does not automatically mean stylistic success.

## Runnable examples and adaptation

The [mechanism example script](../scripts/generate_mechanism_examples.py) uses an explicitly synthetic two-mode linear model to generate a double-column response map with spectral cuts, a near-square pole trajectory, and a wide dynamics figure. These are not paper results or a template requiring all three figures. Mechanism-related parameters are computed by the script, not guessed from appearance.

Choose footprint and height_mm explicitly for each figure; do not let a PRL/PRA/PRB label determine the aspect ratio automatically. Older examples remain as basic style regressions, not the default figure set for a new paper. Historical scripts and assets demonstrate technical styling and export interfaces; new layouts follow the current scientific objects and the user's visual references rather than inheriting sparse geometry from minimal demonstrations. Run:

```bash
python scripts/generate_mechanism_examples.py --out assets/mechanism-examples
```

Deliver PDF/PNG figures at their final physical dimensions, a reproducible script, data provenance, and captions. Check scaled glyphs, boundary/legend clipping, grayscale distinguishability, shared color scales, and normalization. Claim that appearance was checked only after actually generating and inspecting the rendered figures.

Pixel-level review of nine additional published PRL PDFs supports assigning layouts by scientific role; see the [public provenance record](../docs/PROVENANCE.md). These are limited observations, not APS requirements, and do not count the entire 400-paper archive as visually reviewed.
