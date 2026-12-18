# Schematics: turn the paper's relationships into visible structure

Connect every flowchart or schematic to the paper's central question. Show what happens to the physical system, signal or information as the reader follows it through the study. A drawing can clarify a mechanism without establishing that it occurs. Choose its location, detail and style freely.

## From the paper to the drawing

For example, in an echo protocol the interesting question might be which interactions actually reverse. A time sequence that distinguishes the reversed evolution from a continuing coupling can explain what survives the echo. The same labels can carry into the measured response. Check the depicted operation against the model or implementation and identify any hypothetical step.

## Turn the visual method into a brief and finished artwork

Give space to the relationship that carries the explanation. For a spatial question the best representation may be a projection of the system itself. When timing matters more, a sequence with a shared time coordinate can be clearer. A detail view can connect a local operation with its observable consequence.

### A ready-to-fill visual brief and styling starting points

For a handoff, a short note on the scientific relationship, relevant source, connections and intended size may suffice. If the drawing already makes these clear, skip the brief.

The following are adjustable examples for schematics. Use another approach whenever it better expresses the science. Quantitative layers keep their actual scales and meanings.

| Styling role | Starting fill and outline | Connection/information hierarchy |
|---|---|---|
| Central transformation/key component | White, near-gray or pale blue grouping field, with a fine boundary where needed | Draw the interaction or circuit inside it and give the main path visual priority |
| Input/intermediate representation/output | Small, role-colored nodes, channel marks or gate edges on a quiet field | Carry identity through the object, tensor or output using a label, position or shape as well as hue |
| Repeated internal structure | The same role color or a lighter but still clear solid fill; necessary outlines around 0.7 pt | Start internal connections around 0.7 pt, alpha=1; do not rely entirely on a transparent web of lines to explain structure |
| Supporting update/supervision | Gray #6C757D or the associated object's color; a short label identifies the target | Directed dashed lines around 0.7 pt; visually subordinate to the main path but readable at final size |
| Grouping containers/page | White or pale neutral backgrounds with light boundaries | Enclose the content without letting container color or area overpower scientific objects |

Choose colors, strokes and labels that make physical roles easy to follow. The [schematic palette guide](schematic-palettes.md) offers examples. If line width represents a physical magnitude, define the mapping. Otherwise avoid implying numerical strength through visual weight. Keep labels and faint connections legible at final size and follow applicable APS production guidance.

Use tools suited to the scientific content. Numerical curves and fields need traceable data or a defining calculation. Editable vectors, scientific renderers and circuit tools can preserve precise geometry, labels and topology. Generated visual concepts may assist composition but cannot establish data, connectivity or exact labels.

## Overview and detail

An overview can locate the objects that interact. A close-up may reveal why the interaction matters. Integrate them or give them separate views according to what makes the physical relationship easiest to follow.

Keep interfaces clear and distinguish a crossing from a merge or exchange. In a crowded drawing, consider shortening paths, grouping related elements, moving labels or separating scales. Leave room for meaningful distances and for the reader to follow connections. Preserve physical aspect ratios when they carry information.

## Scientific objects need recognizable structure

Use the structure needed for the claim. A neural-network representation might reveal which features interact or which connections are shared. A quantum implementation could depend on the available couplings, control channels or measurement basis. Generic boxes are useful when internal details are immaterial. When internal structure drives the result, show the relevant part directly.

Keep conceptual illustrations distinct from implemented systems. Use verified dimensions where they matter and symbolic labels where a size is unknown. Explicitly mark schematic repetitions. Do not infer apparatus, layer counts, interactions or experimental validation from an analogy.

## Method flowcharts

A flowchart is one way to clarify a dependency. Follow the physical or informational object through the stages that matter. Keep real branches and feedback where omitting them would change the interpretation. If an input, output or transformation is obvious, a label or equation may suffice.

Where training and deployment differ, distinguish the information available and which objects are fixed or updated. For a physical protocol, show how operations and measurements relate to the signal. Separate hypothetical explanations from steps that actually execute. Use the level of detail a reader needs to recover that distinction.

## Choose representations by content, not icons by terminology

| Content to explain | Visible representation | Scientific distinctions to preserve |
|---|---|---|
| Modes, energy levels, interactions, or transport | Modes/levels/actual ports and defined interaction lines | Coherent coupling, driving, dissipation, allowed transitions, and readout differ |
| Conditional responses and differences | Paired responses sharing inputs, with common/difference terms and combination relationships explicit | Two independent fits differ from predictions constrained by the same family |
| Inference or calibration | Observed inputs, estimated variables, fixed constraints, predicted outputs, and decision quantities | Trained parameters, online coordinates, physical parameters, and controls differ |
| Geometry/scale relationships | Actual topology, nested regions, or anchored local enlargements | Schematic and quantitative scales differ, as do physical connectivity and layout adjacency |
| Time protocols or feedback | Operation timelines, states, measurement outcomes, and conditional branches | Temporal order, information dependency, and physical action differ |

For example, a two-mode diagram may show only two defined modes, drives, exchange g, and individual losses κa and κb. That is enough if the task is merely connectivity. If the task is hybridization, link that relationship to the available spectral/response comparisons. Do not add detectors without a port mapping or realistic-looking chip wiring without hardware evidence. Complexity is not a quality target.

## Meaning of the connections

Make the meaning of connections clear in the drawing or caption. The following distinctions often matter.

- External drive: source → driven object, labeled with actual frequency/amplitude or other relevant quantities.
- Coherent coupling: exchange between degrees of freedom, labeled with its coupling parameter; bidirectionality, phase, or nonreciprocity must match the equations.
- Dissipation/leakage: system → corresponding environment/loss channel; draw bath feedback only if the model contains it.
- Readout: measured object → detector/record variable, labeled with the actual observable. Circuit measurements use a recognizable meter/detector symbol or an explicit “measurement” operation, identify the measurement basis, and output a classical record. A Z alone inside a box denotes a Pauli-Z gate and cannot impersonate a Z-basis measurement.
- Inference/data flow: observation → estimated variable → prediction; lines express computational dependency, not physical transport.
- Decision/feedback: score → selected control, or measurement → actual conditional operation; reconnect to the system only for a real closed loop.

Color, width, and solid/dashed styles encode only defined distinctions; without a quantitative mapping, they do not imply interaction strength. Distinguish model-prescribed relationships, operations, and inferences still to be tested. A connection is not causal evidence.

Check relevant invariants: connectivity and direction; coordinate/handedness conventions; energy-level order/allowed transitions; inputs, outputs, and variable dimensions; dimensional consistency of symbols; and symmetry/conservation/boundary conditions. Preserve the conditions for derivatives, tangents, linearization, and approximations rather than drawing them as universal identities. Trajectories, spectra, heatmaps, or surfaces with numerical meaning require traceable calculations/data. Explicitly identify purely schematic content; add “not to scale” where scale could be misread.

## Final artwork checks: visible and explainable relationships

Inspect the finished drawing at its actual insertion size. Trace the critical path or physical relationship and check it against the source. Verify labels, dimensions, operators, state identities and the distinction between observed and inferred quantities. Check any linked numerical panels against their data. Preserve important limitations.

Check [legibility](figure-style.md), including subscripts, endpoints, line crossings, contrast and clipping. When the user supplies a visual target, compare the actual drawing with it, looking at structure, hierarchy and spacing. Similar appearance alone cannot establish scientific accuracy.

Deliver the requested artwork and relevant editable sources or captions. State accurately what was generated and inspected.

The [public provenance record](../docs/PROVENANCE.md) records the original source attribution and the successive integrations: source/change attribution in V6, complete-process guidance in V7, compact mechanism hierarchy and verification limits in V8, structural representation and independent visual assessment in V9, and visual briefs, role colors, and object-fill implementation in V10. This is an original integration for APS tasks; it does not claim that the upstream repository validated these capabilities. Design sources and package-specific implementation choices are distinguished, and targeted application results are not generalized into universal validation.
