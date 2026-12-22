# APS figure generation: technical style baseline

Start new data figures with the [local paper profile](paper-composition.md). Keep existing reproduction calls stable. Respect explicit user choices, scientific accuracy and [applicable publication requirements](paper-studies/official-b.md). The [color guide](color-and-layout.md) and [100-paper study](color-evidence.md) offer examples.

Applies to PRL, PRA, PRB, PRX Quantum, Physical Review Applied, Physical Review X, and Physical Review Research. Styling for the original four journals was checked on 2026-10-07; official requirements for the three added journals were rechecked on 2026-10-09. Load this reference only when generating or modifying figures/tables. Deliverables should prioritize appearance at final size: artwork, reproducible Python scripts, and necessary captions. Preserve real data and the paper's own visual semantics instead of imposing example layouts on every article.

## Distinguish three kinds of authority first

1. **Published APS requirements/guidance:** the original four journals share Style Basics and the Style Guide. Specific guidance includes a single-column width of approximately 85 mm; minimum capital-letter/numeral height of 2 mm at final size; data-point diameter of at least 1 mm; curve width of at least 0.18 mm, approximately 0.5 pt; and upright panel labels (a), (b). Keep quantities and units distinct, with units in parentheses. These are instructions on official pages, not evidence that each journal has its own visual template. [Style Basics](https://journals.aps.org/authors/style-basics)
2. **Observations from published figures:** the review sampled five version-of-record (VOR) PDFs per journal, 20 in total. Figure organization, typography, and colors vary even within a journal. This is not an image census of all 400 papers; the 400-paper writing evidence remains unchanged. See the [public provenance record](../docs/PROVENANCE.md).
3. **Package defaults:** the fonts, colors, line-width margins, tick directions, and canvas heights below are adjustable practical choices, not mandatory APS standards. Do not claim that PRL requires blue/red or PRB requires a particular font.

## Planning and column preference

The [visual forms and palette collections](data-figures.md) place the original five-color cycle, cividis and RdBu_r beside ten additional palette options. Shapes, line styles and panel arrangements can be chosen independently. The [catalog](../assets/data-palettes.json) records the exact colors and scale definitions.

Choose the width in the context of the [whole paper](whole-figures.md). A wide figure can preserve correspondence across views, while several aligned panels may fit one column. When placement is uncertain, trying alternative widths at print size can help. A [planning record](figure-planning-record.md) is optional.

## Choose the physical view, then the type and frame

Read a supplied reference at two scales. Across the whole figure, identify which comparison carries the claim, which axis or color scale is shared, and what would be lost by separating the panels. Within a panel, identify what the reader follows, such as a branch, a transfer of weight, a sign reversal or a spatial pattern. Name the missing observable and how to obtain it before adapting the visual treatment. An energy cut through a measured or calculated field and a magnified crossing answer different questions even if both fit in the same inset.

For new spectra, fields and measurements use `style(preset="paper")`. It pairs STIXGeneral with STIX math. Historical `style()` retains DejaVu Sans and `classic` uses DejaVu Serif. Actual glyphs, units, masks, captions and final print size still need inspection.

- Use minor ticks for a meaningful subdivision. Turn them off on an individual categorical, broken or nonuniform path axis with `ax.xaxis.set_minor_locator(NullLocator())` from `matplotlib.ticker` when automatic spacing would suggest an unmeasured coordinate. Preserve physical path distances and mark discontinuities explicitly.
- A stacked sequence can reveal how an excitation evolves. Align the energy axes, give each trace its true control value, report offsets and normalization and retain a common amplitude scale for weight comparisons. Use a shared key or label traces directly. A long strip or tall stack is appropriate when it makes this reading easier.
- Use an inset for a local scale, a physically connected geometry, an independent observable or a mechanism test. For a zoom, indicate the source range and repeat the actual samples there. Check that the inset covers no evidence, including weak branches. If readers need both views at equal prominence, consider adjacent or stacked panels.
- Dense comparisons can span columns. Choose the width that lets readers trace the same quantity across panels without losing small splittings, units or projected weights. Reduce duplicated legends and labels before shrinking text. Keep common reference lines and consistent roles. A repeatable feature in another slice can justify a whole panel.

## Shared baseline: inspect the generated appearance

| Item | Package default or check |
|---|---|
| Final canvas | Single-column: 85 mm. The 178 mm double-column example is only a working preset; use the target REVTeX/template's actual textwidth. Set the width before plotting. |
| Fonts | Paper profile uses 9.95 pt axis titles and 9.25 pt ticks and keys. Use matching STIX math. Preserve comparable type across widths. |
| Glyph height | Check actual glyph height: 2 mm cannot simply be converted to a 5.67 pt font size. Recheck after changing fonts, subscripts, or scale. In the examples, a 9 pt capital H is approximately 2.31 mm high; an 8.25 pt H is about 2.12 mm and a 70%-size subscript H under an 11.25 pt setting is about 2.03 mm. |
| Curves/frames | Use the paper preset's 1.12 pt curves and thin 0.66 pt frames. Preserve the original stroke weight when reflowing a figure. If needed, set error bars and caps separately, for example at 0.8 and 0.7 pt. Do not conceal discrete structure by thickening lines. |
| Markers and line styles | A clean line often suits dense traces. Choose markers for meaningful distinctions. A 4 pt circle is about 1.41 mm across. For Matplotlib scatter, try `s=16` pt² and verify the printed diameter. |
| Categorical colors | Aim for recognizable roles across related views. A pair might use cobalt or lagoon, while ordered sizes may suit depth. Existing, custom and monochrome designs are equally available. |
| Heatmaps | cividis can suit a one-directional nonnegative quantity. RdBu_r centered at zero can suit signed differences with a meaningful zero. Add sign labels and dashed/solid contours to distinguish positive and negative contours in grayscale. Colormaps are choices; data semantics come first. |
| Axes | White background, fine four-sided frames and inward ticks on quantitative axes and insets. Suppress redundant labels on aligned peers. |
| Legends | For multiple series, try a small frameless line-and-symbol key inside the frame. Use one shared key for matching roles when clear. Keep a distinct local key if the meaning changes. |
| Panels | Upright bold (a), (b) in 9.45 pt with `paper`. Reserve clear space and check visibility on the actual background. |
| Mathematics/units | Italic single-letter variables; upright units, text, and multi-letter functions. Time Jt and Energy E/J indicate dimensionless normalization; actual units take forms such as Time (μs). Avoid ambiguous stacks of units. |
| Colorbars | State the physical quantity, units/normalization, ticks, and range. Comparisons use a shared norm; do not independently autoscale panels and imply relative strength. Explain out-of-range and missing values separately. |
| Whitespace | Reserve enough space for labels, colorbars, legends, and captions. Do not make a figure compact by clipping its edges. Panel spacing must first prevent axis-label collisions. |

Default canvas heights are illustrative choices. A double-column figure does not require proportionally larger text. If a figure is reduced after insertion into the manuscript, font sizes, line widths, and marker diameters all shrink and must be checked again.

## Data frames and legend placement

Keep all four thin sides for rectangular data plots, including quantitative insets. A shared axis can keep its frame and lose repeated numbers. Let a diagram or lattice keep its actual geometry.

For comparable traces, [try a frameless internal key](paper-composition.md#put-the-key-where-the-reader-compares-the-data) with matching line and marker samples. Place it in open space near the comparison. Direct labels and shared keys can be clearer when there is no suitable interior space. Preserve readable type, scientific limits and all important marks. For an APS paper, the numbered caption belongs below the artwork in the manuscript template.

The optional Matplotlib [helper](../scripts/aps_figure_style.py) `data_legend(ax)` searches for clear interior space and then available exterior space. The paper preset automatically tries additional column counts before using exterior space. An explicit count takes precedence. Use `data_legend(ax, ncols="auto")` for this behavior in other presets. Set `inside_only=True` to keep the original axes fixed and report when no interior placement fits. These options require automatic placement. The default helper can reserve a row for a single subplot. Native `ax.inset_axes(...)` keys search only inside the inset. Underlying marks can count as occupied to protect transparent overlays. Call it after placing artists, or use another method such as `fig.legend(...)`. Check the finished layout at insertion size.

## Left alignment and panel proportions in data figures

For [single-column plots](paper-composition.md#fit-a-single-column), compare the visible outer edges to the surrounding text on both sides. Check same-width figures together. A slight difference in y-title positions is fine as long as titles stay together and outside the other plots' tick numbers. Align both sides of the main plot frames in a stack exactly. Preserve the thin frame weight. Check offsets, endpoint ticks and colorbars before reducing outer padding.

Let the scientific relationship determine proportions. A long trace, compact scalar comparison and spatial projection may need different shapes. Matplotlib's `ax.set_box_aspect(1)` makes a square plotting area. `ax.set_aspect('equal')` assigns equal physical length to equal data increments. Use the latter only when meaningful. Respect geometric aspect and avoid stretching the exported image.

Inspect the final placement for clipping, label collisions, excess padding and any change to the apparent physical relationship. Recheck after resizing.

## Measure the inserted layout

Design at the width the manuscript will use. The effective point size equals the source point size times the inserted width divided by the exported width, assuming uniform scaling. Larger canvases do not need larger legends. Match equivalent labels across panels. Keep annotations subordinate to the data. Prefer a shorter label with the definition in the caption, a separate key, or a rearranged panel over oversized text or an unreadably small script.

The [Matplotlib helper](../scripts/aps_figure_style.py) exposes `layout_report(fig, target_width_mm=...)`. Its `export` reviews data plots by default. Supply the actual inserted width if different. That argument predicts the final scale and never changes the file. Explicitly choose the canvas, margins, data limits and font sizes. Figure exports ignore any inherited tight crop. For a full-page teaching gallery or a mixed schematic, check the intended geometry directly.

- Inspect the effective text range, four decorated outer margins, gaps after axis labels and the fraction of the page used by data frames. The helper suggests review for ordinary text below 8 pt or above 10.5 pt, with an allowance to 11.5 pt for a short indexed symbol. Gaps above 7 mm, intersecting panel bounds, clipping and outer margins above the larger of 5 mm and 6.5% of the corresponding side also prompt review. The general outer-space flag can miss an inset title in one panel. Use the [column checks](color-and-layout.md#fit-the-page-then-the-panel) for that comparison. These are local diagnostics. They are neither journal limits nor acceptance tests.
- Check each corner, including both zeros at a shared origin. The helper compares visible tick boxes across axes, insets and colorbars. It reports the closest pair below 1 pt of clearance (`tick_overlap`) and labels within 3 pt of their axis line (`tick_frame`). See `tick_issues` for the worst case of each kind. These are local review thresholds at insertion size. Allow space for signs and exponents. Increase tick padding first, then recheck the axis title and neighboring panels. Compact exact coordinate labels when unambiguous. Keep meaningful precision, both endpoints and the original data range.
- Inspect any `inset_line_overlap` flag. The helper compares native inset frames and their visible tick labels with parent line paths, including gaps between dashes. Move the inset or give the detail a separate panel if a branch is obscured. Inspect scatter points, images, filled regions and annotations manually. The check leaves data and layout unchanged.
- First adjust subplot geometry. Share labels only on identical scales. Align data frames across rows and columns, leaving a distinct gutter for a colorbar when possible. Recheck the adjacent endpoint ticks after closing a gap. Large separation inside the axes can encode a real absence, physical scale, reference or uncertainty. Do not truncate ranges, omit failed runs, rescale one heatmap or change a geometric aspect ratio to fill space.
- Render the actual PDF at its final width. Inspect annotations against data, units, subscripts, tick endpoints, insets and legends. Break contour lines around signed labels and check that dashes cannot be read as minus signs. Check representative glyphs and line widths if the font or insertion scale changed. The helper estimates geometry from the canvas. It cannot certify glyph height, arbitrary annotation clearance, unusual transforms or visual balance. Overlapping axes or insets can distort an area fraction. Never maximize that fraction as a target.

## Schematics at final size

Use [schematic design](scheme-design.md) when readers need to follow a physical structure or operation. Compact views can place a decisive local interaction beside its observable. A spacious composition can make distant couplings or feedback paths easier to trace. Keep scientific objects recognizable, distinguish intersections from merges and check real connections against the source. Judge readability at the intended physical width.

## Scope of the legacy four-journal examples: regressions, not a figure-selection entry point

All seven journal presets now start at 85 mm. Historical demonstration sizes are set explicitly in their own scripts. For new figures, [FIGURES](branch-figures.md) starts from the physics the reader should see, and the format references in [PLANNING](branch-planning.md) guide each figure's column width and height. The following describes only what the retained examples originally demonstrated:

- **PRL:** first make one key judgment readable within limited space. A compact main result with necessary controls may form a single-column stack, or span both columns to explain an experiment/mechanism. The prl_compact example is a two-panel vertical comparison; PRL does not require exactly two panels or single-column figures only.
- **PRA:** organize by method/protocol, parameter scan, or theory–numerical/experimental comparison. Clearly distinguish discrete data, reference curves, and errors. The pra_errorbars example demonstrates points, error bars, and a dashed reference; complex protocols can also span columns.
- **PRB:** spectra, momentum/energy maps, phase diagrams, and scaling relationships require comparable coordinates and color scales. Very simple single-column line plots also occur. The prb_heatmaps example uses matched ranges/colorbars; it does not establish a PRB preference for heatmaps.
- **PRX Quantum:** combine objects/protocols and performance evidence in layers for readers across quantum information and physics. When useful, put apparatus, circuit, or mechanism schematics beside quantitative figures. The prx_quantum_multipanel example is a four-panel performance comparison; neither four panels nor a wide figure is mandatory.

These are optional suggestions based on examples and article purposes, not frequency statistics. PRL's length constraint is a real editorial distinction; PRX Quantum Research Articles have no uniform length cap. Neither is a reason to reduce font sizes. [PRL](https://journals.aps.org/prl/authors) · [PRA](https://journals.aps.org/pra/authors) · [PRB](https://journals.aps.org/prb/authors) · [PRX Quantum](https://journals.aps.org/prxquantum/authors)

## Preserve scientific meaning

- Keep discrete observations at their original positions. Distinguish guides, fits, calculated responses and observations. When a physical question needs another slice, scan, projection or comparison, obtain it from the appropriate model or source within the project scope. If it remains unavailable, record the calculation needed and narrow the corresponding claim. A defined convolution can model finite resolution. Give its kernel, width convention and units, check normalization, and distinguish the display width from intrinsic broadening.
- Error bars/shaded bands must come from supplied data or an explicit method. State SD, SEM, CI, confidence level, n, and the independent/paired/repeated-measurement unit. Without error data, omit uncertainty marks; do not infer them from the appearance of a curve. Distinguish illustrative whiskers in the legacy gallery from empirical quantiles of the explicitly simulated search data.
- Shared axes/colorbars in multipanel figures require comparable meanings. Clearly mark local enlargements and broken axes. Explain logarithmic scales, normalization, truncation, and aggregation in captions.
- For a cell map, use actual bin edges or half-step edges for evenly spaced sample centers. Validate the displayed coordinates against the data array and any contours. The new analytic spectral example instead uses filled contours of a stated dense function. Insufficient resolution does not authorize interpolation. Display or explain saturation when scalar values exceed vmin/vmax.

## Python use and delivery

Requires Python, NumPy, and Matplotlib. The version 1.5 examples were tested with NumPy 2.4.6 and Matplotlib 3.11.2. Respect the user's environment and authorized scope. Entry point: [aps_figure_style.py](../scripts/aps_figure_style.py). Runnable examples: [generate_figure_examples.py](../scripts/generate_figure_examples.py).

```bash
python scripts/plot_examples.py --out new-plots
python scripts/paired_violin.py --out new-plots
# Optional historical gallery
python scripts/generate_figure_examples.py --out new-gallery
```

```python
import matplotlib.pyplot as plt
from scripts.aps_figure_style import data_legend, style, size, export
with style(preset="paper"):
    # Use the physical identity already established for this observable.
    fig, ax = plt.subplots(
        figsize=size('pra', width_mm=85, height_mm=86), layout='constrained')
    # Choose the axes proportions for the observable and the intended placement.
    ax.plot(x, y, label=series_name, color=series_color)  # Continuous trace.
    ax.set(xlabel='Time (μs)', ylabel='Signal (arb. units)')
    data_legend(ax)  # Use a series key when the reader needs one.
    export(fig, 'result')  # PDF + 600 dpi PNG, retaining the full physical canvas
```

Only the temporary style() context changes rcParams; importing does not change global settings. These dimensions and automatic layout are starting points. Adjust margins for actual long labels, legends, colorbars, and rendered bounding boxes, and check both visible margins after manuscript insertion. Profiles allow width/height overrides; they do not select data or statistics for the research task.

For another matching pair use `style(preset="classic", font_family="STIXGeneral", mathtext_fontset="stix")`. For a configured LaTeX environment, `style(preset="classic", usetex=True)` delegates text and math to TeX and requests a serif family. MathText settings then have no effect on TeX output. Use TeX-compatible strings for symbols and units. Keep drawing and export inside the context. Check the actual font embedding and glyph heights again whenever the rendering path changes.

- PDF is a practical format for manuscript assembly and vector archiving. The standard MathText presets request TrueType embedding via `pdf.fonttype=42`. Keep curves and text as vectors. Rasterize pixel content such as heatmaps selectively by artist. Check the exported PDF for unintended rasterization.
- The default PNG resolution is 600 dpi, explicitly a package quality choice. APS recommends plotting-software resolution of at least 600 dpi where possible. Do not invent a universal four-journal rule dividing outputs into 300/600/1200 dpi categories.
- export can explicitly use formats=('pdf','png','eps'). The package's EPS examples have no transparent layers. EPS does not support ordinary alpha transparency; figures with shaded regions need an appropriate color/transparency strategy and another check.
- **Separate submission from production:** new/revised submissions may use a combined PDF; source files are required after acceptance. APS Style Basics lists PS/EPS/JPG/PNG as preferred figure formats, and specifically mentions PS/EPS for the online-color/print-grayscale path. Do not describe the package's PDF output as the sole format accepted in every production workflow. [Submission guidance](https://journals.aps.org/authors/web-submission-guidelines-physical-review)
- The export function does not use bbox_inches='tight', avoiding silent changes to the complete 85/178 mm canvas. If cropping separately, remeasure final dimensions and fonts.

## Compact data tables

The graphical table example demonstrates appearance only. Deliver publication tables as editable LaTeX/REVTeX text, with captions above and Roman-numeral numbering. Define symbols/units and error meanings clearly. Use no vertical rules; use one horizontal rule below the header, with double rules at top and bottom as specified in the full APS guide. Align decimal places/precision and do not substitute table screenshots for source tables. An [editable table](../assets/figure-examples/compact_table.tex) is included.

## Examples and pre-delivery checks

The [overview PNG](../assets/figure-examples/style_overview.png) is for comparison only, not a manuscript figure. The five groups of original-size PNG/PDF and EPS files and their caption notes use explicitly labeled synthetic data. In actual research figures, replace the Synthetic example note with real provenance information or remove it as appropriate; never use example numbers as paper results.

For schematics, check [content and relationships](scheme-design.md#final-artwork-checks-visible-and-explainable-relationships). Across figures, inspect the intended print size for readable glyphs, units, strokes, markers, contrast, keys and unhindered comparisons. Verify provenance, interpretation of uncertainty and reproducibility. Check font embedding and raster layers where relevant. A zoomed image can help with detail but cannot establish print readability.

The [public provenance record](../docs/PROVENANCE.md) describes the official-requirement checks, visual sampling, and technical validation behind this reference. For axis-label conventions, see [APS Axis Labels and Scales](https://journals.aps.org/authors/axis-labels-and-scales-on-graphs-h18); for full table and typesetting guidance, see the [APS Journals Style Guide](https://res.cloudinary.com/apsphysics/image/upload/APS_Journals_Style_Guide_Authors022326_guzwhx.pdf).
