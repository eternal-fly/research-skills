# Local profile for new scientific plots

These are the paper profile defaults for version 2.0. An author's supplied figure choices, an explicit width or a reproduction request take priority. Apply them to data graphics, including quantitative insets. A diagram can use its natural boundaries.

## Choose the comparison before the grid

Apply the [panel decision](branch-figures.md#does-this-panel-need-a-figure) before assigning space. Reflow after removing a numerical summary. Preserve the [physical evidence](branch-figures.md#preserve-the-physical-evidence) first. Match the conditions that make comparisons meaningful. Use a common scale when it exposes a difference, and separate labeled scales when a smaller change would otherwise disappear. Keep the observation and the check that explains it close together.

- A map and a cut should share the physical coordinate when possible. Mark the selected location on the map and carry it to the trace. An aligned profile lets the eye move straight across. Use separate labels for discrete sums and broadened spectra.
- Align panels when a shared coordinate connects the observations. Allocate more space to the decisive view. Preserve this hierarchy, original sampling and physical scales when reflowing for a different width.
- Carry the identity of a species or state through related figures. Within one comparison assign line style, position or a local key to another dimension. Preserve signs about a meaningful zero. Limit a strong accent to what needs attention. Test a grayscale copy.
- Use clean lines for continuous functions and small filled circles for ordinary samples. Show all observations that matter. Preserve empty versus filled, an endpoint, a fit, a bound, or a special state when it has explicit meaning. Avoid cycling through shapes or hatching by series index. Retain useful non-color identification and inspect dense overlaps.

In a controlled comparison, a shared coordinate or color scale can make a weak feature traceable across conditions. Compare absolute responses on like scales when brightness matters. Give units and any normalization. Use logarithmic color only on positive support and show the floor, zeros and unknown regions honestly. Preserve the sign of a signed response. Check whether a band survives grayscale and whether the visual conclusion changes with a plausible display scale.

## Put the key where the reader compares the data

For several traces, prefer a small frameless legend **inside the data frame**, set into a naturally clear area. It might fit between successive spectra, beside a group of curves or above a short trace. Check the actual empty space after plotting. Choose the position for this comparison. Avoid a repeated corner rule.

- Pair each short scientific label with its actual mark. For a line with samples show a short stroke in the true style with its marker centered, including the correct hollow or filled face. Keep a line without samples as a line, and isolated observations as markers. If a line and points represent different quantities, give them separate entries. Avoid artificial connecting lines and markers.
- Prefer the artists used for the data. When several artists encode a single series, a matching representative handle is appropriate. Preserve the dash pattern, stroke weight and marker shape. Show enough of the stroke on each side of the marker to identify dashes in print. A short symbol often suffices when the caption defines it.
- A common key in one of several aligned panels works when the same encodings have the same meanings throughout. Change the key where the mapping changes. Continuous fields need a scale. Omit keys that merely repeat a single, unambiguous label.
- Inspect all traces, including faint tails, uncertainty regions, annotations, insets and reference lines. Try another arrangement or a shorter label before moving a key outside. If the key competes with data, try an uncluttered companion panel, direct identification or shared space. Keep the scientific range and printed type. Avoid opaque patches covering evidence.

After adding the data, text and insets, use the [legend helper](figure-style.md#data-frames-and-legend-placement) to test the printed-size footprint. The paper preset tries additional columns automatically. An explicit column count takes priority. With labeled artists already in an ordinary Matplotlib axes:

~~~python
from scripts.aps_figure_style import data_legend
key = data_legend(ax, ncols="auto")
~~~

Use the optional `inside_only=True` when testing a particular panel without changing its geometry. If there is no room, the call raises a placement error and restores the previous legend. Try a panel with the same mapping or another readable arrangement. Verify the final export in color and grayscale. The numbered figure caption remains below the artwork.

## Trial at inserted size

For two-column text, take the actual column and text measures. Try the narrow geometry before committing to a wide one. Retain the wider rendering when it makes a named comparison easier or preserves necessary geometry, fine structure or legible annotations. Compare the height including the caption. A fixed user width needs only that proof. If only a PDF is available, label a layout mockup as such and identify the source of every trace. Use source arrays for final quantitative work.

Use the local paper preset for new plots. It sets STIXGeneral text and STIX math, 9.25 pt ticks and keys, 9.95 pt axis labels, 9.45 pt upright bold panel letters via `panel`, 0.66 pt frames and inward ticks. Retain all four frame edges. Turn off meaningless minor divisions for categories or irregular paths. Restore the established role colors in a revision. Choose the palette explicitly when using a named theme. Leave `style()` and historical galleries for reproduction.

```python
from scripts.aps_figure_style import style, size, export
import matplotlib.pyplot as plt

with style(preset="paper"):
    fig, ax = plt.subplots(figsize=size("prb", column_mm, height_mm), layout="constrained")
    ax.plot(control, response, color=role_color)
    ax.set(xlabel=control_label, ylabel=response_label)
    export(fig, output_stem)
```

Run `python scripts/demo_print_choices.py --out proofs` to see two separate arrangements of the same synthetic spectrum and cut. [Single column](../assets/print-choices/column.png) · [Across columns](../assets/print-choices/wide.png). One shows a cut below the map. The other aligns energy vertically across the map and the profile. Both use the same response, sampling, line width and font sizes. The larger version earns space only when following a peak into the profile matters.

## Proof with the whole paper

Inside `style(preset="paper")`, run `layout_report(fig)` and inspect any `label_on_data` prompts. For an already created figure use `layout_report(fig, check_labels=True)`. This screens axes text against lines and ordinary points. Inspect leaders, legend boxes, insets, areas, sparse markers and the actual exported result separately.

Inspect the chosen reference and exported artwork side by side. Hide the caption briefly. Can you locate the decisive contrast and follow it to the supporting view? Then check the caption, actual page, repeated widths, competing labels and color meanings. For a full set, use the [sequence review](whole-figures.md#check-the-sequence-against-actual-pages) even if no JSON plan was needed. Matching questions may warrant matching layouts. No quota is implied.

For alternatives, hold the scientific question, controls, data and approved print details fixed. Change grouping or alignment. Give the original a fair comparison. For a selected layout requested at a new width, preserve its visual priority and physical mapping. Reflow rather than shrink the exported image. Record any mathematically necessary change. Honor the author's selection point.
