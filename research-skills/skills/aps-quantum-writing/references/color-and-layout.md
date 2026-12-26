# Choosing color and space by the scientific comparison

Use for new figures, redesign and final manuscript proofs. Respect established identities in a revision. The practical targets here are adjustable. For submission requirements check the [journal and article type](aps-format.md) and [APS Style Basics](https://journals.aps.org/authors/style-basics). A journal name alone cannot choose the colors, width or number of panels.

## First make a reading decision

Start from what the reader needs to see. The same data might call for contrast between systems, continuity along a control or a change relative to a reference. Pick the encoding that makes that relationship easy to inspect. Existing artwork, custom designs or [observations from 100 papers](../evidence/palette-studies/records.json) can help. See [how to interpret the sample](color-evidence.md).

Preserve the meaning of a visual cue across related views. If color identifies a species, stroke or local labels might distinguish theory and observation. Distinct phases can use named regions. A continuous order parameter may instead call for a calibrated scale. The phase of a complex amplitude has periodicity of its own.

Check the reverse direction too. If two familiar hues represent two carriers in one panel, do not silently reassign that same pair to two models in its neighbor. Keep the carriers as the color key or change the model encoding to position, direct labels, line pattern or a neutral reference with one accent. A signed field can use an independent calibrated colorbar. Keep shared magnitude scales and meaningful open or filled states intact.

When a detail is hard to distinguish, try a different mapping while holding the data and their transformations fixed. Check that weak features, nulls, failures, missing samples and counterexamples remain visible. Check the finished plot against the values, caption and units. No fixed number of alternatives or written comparison is expected.

## Select a route

The [color library](../assets/figure-themes.json) and [implementation](../scripts/figure_theme.py) offer starting points. Extend them or choose another palette. Sampled color stops preview the full continuous maps. Case IDs illustrate relevant design decisions or pitfalls. They do not identify exact palettes extracted from a paper.

| Name | Route | Use and limit | Cases |
|---|---|---|---|
| `cobalt` | `pair` | Two peer observables or decoders. Keep the two roles stable across cuts. Label separated segments and use dashes through crossings. | A12 Q10 NC16 |
| `lagoon` | `paired-distribution` | Two matched groups. Use the strong colors for contours over pale fills. Show paired differences when they carry the claim. | NP07 M13 NC17 |
| `plum` | `prediction` | Theory, computation and reference. Use line versus marker where hue already denotes a physical species. | NP03 Q10 M14 |
| `ember` | `focus` | One prespecified mechanism against visible controls. Keep the strongest competitor and failures legible. | A16 M05 N12 |
| `fjord` | `algorithms` | Three to four peers at matched cost. Use distinct strokes and direct labels, or facet by dataset if crossings obscure the comparison. | A15 A19 M07 |
| `iris` | `algorithms` | Five persistent identities across tasks. Reserve missing roles. Facet before reusing colors or covering the crossover. | NC03 M11 M13 |
| `depth` | `sizes` | Ordered discrete sizes or budgets. Label actual values. Do not imply equally spaced steps unless warranted. | N02 N03 M09 |
| `graphite` | `print` | Monochrome fallback. Test complete dash patterns, overlaps and symbols on the final proof. | N01 Q01 A17 |
| `terrane` | `phases` | Nominal phases. Keep borders and names dark. Mask unassigned cells and preserve the resolution of the classification. | N06 NC04 NC10 |
| `circuit` | `blocks` | Functional circuit or architecture groups. Put labels and wires in ink, reserve fill for role rather than magnitude. | NP10 N04 M15 |
| `viridis` | `weight` | Ordered response surfaces and lengths. Fix limits before comparing panels. Test overlays on the brightest end. | A11 A13 A14 |
| `magma` | `weight` | Nonnegative spectra on dark backgrounds. A calibrated cut can clarify a faint feature. Separately scaled panels cannot establish amplitude ratios. | N10 A05 Q15 |
| `cividis` | `population` | Lightness-first intensity comparisons. Test faint structure in print. Switch families when sign matters. | NP06 N11 N13 |
| `Blues` | `probability` | White-page density or probability. Mark missing values separately from zero and saturation. | A08 N13 NC06 |
| `RdBu_r` | `signed` | Signed correlations. Label sign, zero and extrema. Do not assume another paper uses the same orientation. | N07 NC05 A10 |
| `PuOr_r` | `residual` | Model minus reference. Write the subtraction order and physical midpoint. Prefer symmetric limits for equal increments. | N14 M06 NP04 |
| `BrBG` | `residual` | Direction of gain or loss. For positive ratios consider log ratio centered at zero. Label what counts as better. | M04 N14 Q04 |
| `twilight` | `angle` | Wrapped angles. Match endpoints, mask the undefined core and add direction cues. Use the period of the observable. | NC07 NC13 N15 A20 |

For the built-in themes, `options(task, count)` checks capacity. A registry over the union of roles keeps identities stable when some are absent. To address a scalar use `options("signed")` or `options("weight")` without a count. The functions `style()` and `data_palette()` can replay the legacy cycle.

For named line palettes, choose the mark according to the support of the data. `registry(name, roles, marks=...)` returns role styles for `ax.plot`. The context manager `style(task=..., roles=..., marks=...)` yields the same mapping.

| Argument | Use | Appearance |
|---|---|---|
| `marks="line"` (default) | Continuous predictions and resolved traces | Distinct strokes without markers |
| `marks="samples"` | Ordered samples where a connection is meaningful | The same strokes with a circle at every supplied sample |
| `marks="points"` | Isolated measurements, eigenvalues or unordered cases | Circles without connecting lines |

For points, label the groups directly or use aligned panels if they merge in grayscale. Keep these choices consistent across panels. For an isolated point keep its physical color and specify both a visible marker and no connecting line.

```python
from scripts.aps_figure_style import style, size
from scripts.figure_theme import options, field, registry, check
import matplotlib.pyplot as plt

roles = list(physical_roles)  # Defined from the scientific comparison.
choices = options(task, len(roles))
with style(preset="paper", task=task, palette=chosen, roles=roles, marks=mark_policy) as key:
    fig, ax = plt.subplots(figsize=size(journal, width_mm, height_mm), layout="constrained")
    for role in roles:
        # Use only when position on these coordinates serves the inference.
        ax.plot(x[role], y[role], label=role, **key[role])

shared = field("RdBu_r", -bound, bound, center=0)
# Use this same dict for every map in the calibrated comparison.
im = other_ax.pcolormesh(x_edges, y_edges, masked_values, shading="flat", **shared)
```

If position already carries a quantity clearly, an additional color scale may be redundant. For paired observations consider a view of the differences. Check the statistical unit and raw observations. See [worked comparisons](worked-plots.md).

### Numerical choices that can change the apparent physics

- A single sequential scale can show values crossing zero if only ordering matters. When sign is the claim, choose an explicit meaningful reference, label it and show both signs. For comparable magnitudes about zero, fix equal limits. An asymmetric `TwoSlopeNorm` assigns different increments per color step on the two sides. Disclose this if used. For a dimensionless ratio use 1 as neutral, or plot a defined log ratio around 0 with reciprocal ticks. Never turn a zero into a guessed small positive number to use log.
- Use a common transform, units, limits, and colorbar for direct magnitude comparisons. Different local ranges can expose shapes. Separate and label the bars conspicuously and give a shared-scale companion or absolute cuts for amplitude claims. Show under/over limits, saturated counts, estimator resolution, mask and out-of-domain cells as applicable. Use `extend` and explicit under/over colors or keys when clipping. Check that failures and missing values cannot be mistaken for physical zero. For angular data wrap before mapping, document the period, mask points where the phase is undefined and add arrows or phase contours. A momentum path returning to its origin does not make the scan parameter periodic.
- A small set of unordered phases uses direct text and clear boundaries. For a raster use integer codes plus `ListedColormap` and `BoundaryNorm` with half-integer edges, fixed order, nearest cells, and a masked unknown class. Mark a tentative boundary as such. Leave unavailable regions unfilled with a key. Never interpolate class IDs.
- Check contrast on rendered data and text against their actual backgrounds. For white-background line art, local guides include 3:1 for important strokes and 4.5:1 for small text. Grayscale or color-vision simulations can expose ambiguous distinctions. Add another cue where needed. These heuristics do not certify accessibility or establish an APS requirement.
- `check(name)` uses linear-sRGB luminance. It flags pairs closer than 10 CIE L* units in grayscale and pairs with all display channels within 0.10 after a simulation. These coarse local review triggers cannot establish perceptual uniformity. Check relative lightness on the actual continuous map, including both diverging arms, and angular seam continuity. `python scripts/render_themes.py --out demo --proofs --vector` generates 18 analytic examples, optional proofs and review data. The analytic traces use direct labels for pairs and compact dash keys for larger groups.

## Fit the page, then the panel

Use the target class's `\columnwidth`, `\textwidth` and usable height with the caption in place. A local REVTeX proof measured 246 and 510 TeX pt, about 86.46 and 179.25 mm. The familiar 85 and 178 mm presets only approximate these. A single map may benefit from the full page width. Several panels can fit a column. APS also describes 1.5-column figures for detailed content. Check that the template supports the placement you choose.

Fit [single-column artwork](paper-composition.md#fit-a-single-column) to the text edges. Budget for the widest ticks, axis titles and any colorbar before assigning the frame width. Preserve meaningful empty regions in the data.

To check two figures at one printed width, pass each stack of main axes separately to the optional [alignment checker](../scripts/alignment.py). Omit insets. Use the actual inserted width if it differs from the canvas.

```python
from scripts.alignment import column_report
review = column_report((a, b), (c, d, e), width_mm=column_mm)
```

Check `frame_spread_mm` within each stack. Under `sides`, a positive `title_to_ticks_mm` means every y-title box on that side clears the tick numbers in both figures. A nonpositive gap identifies the limiting pair as figure.panel, even if the two figures pass separately. `review_mm` (default 1 mm) prompts inspection of excess padding or title drift. Choose it for the proof at hand. Small optical differences are welcome. This check uses Matplotlib text boxes and assumes each canvas fills the column. The existing `alignment` helper also reviews rows and colorbar lengths.

The [technical baseline](figure-style.md) gives adjustable type and stroke suggestions. For APS verify minimum printed heights of 2 mm for capitals and numerals, 1 mm point diameter and 0.18 mm curve width. APS advises avoiding small open symbols, shading and cross-hatching. Consider the meaning of continuous calibrated fields separately from decorative shading. Use a legend, shared key or local labels wherever they are clearest.

Keep the APS manuscript caption beneath the artwork in the same float. Follow the class for type, wrapping and justification. Define the comparison, encodings, conditions, normalization and material limitations where the reader needs them. Follow the separate table convention. Judge spacing from the last visible graphic to the caption. The local 3–6 mm guide can flag a need for inspection, without overriding class spacing.

Inspect the final placement at print scale. The optional [print audit](../scripts/print_audit.py) measures the artwork and a slot above a recognized figure caption. Supply page numbers from 1 and coordinates in mm from the top left. Exclude adjacent text. A measured gap cannot certify content, glyph size or visual balance. Check rotated pages, flattened text or unclear anchors visually.

```text
python scripts/print_audit.py artwork.pdf --art
python scripts/print_audit.py paper.pdf --inventory
python scripts/print_audit.py paper.pdf --page 1 --figure 1 --left 111.84 --right 198.3 --top 51 --dpi 600
```

Those coordinates are for one proof only. For a stack, repeat `--panel TOP BOTTOM` using millimetres down from the page top. Choose a band for each main panel that contains the side labels and excludes the caption and adjacent panels. Measure from the actual text edges supplied as `--left` and `--right`. For example, use `--art --panel 0 63 --panel 65 101` on the standalone 102 mm tall column example. Review `panel_margins_mm` for both sides. These are distances to the outermost ink in each band. Check which mark produced the edge and compare the titles to the numbers visually. A passing caption gap alone says nothing about that alignment.

The optional audit requires NumPy, pdfplumber and pypdfium2. With the [worked plots](worked-plots.md), changing only the lower axes geometry shortened the three ink-to-caption gaps from 7.705-9.821 to 5.715-5.800 mm in local PRB/PRL reprint trials at 600 dpi. Caption label font sizes stayed at approximately 8.97 PDF pt. One raster pixel is about 0.042 mm. These results document a local fix. They do not establish typical journal spacing or validate a complete manuscript.

## Review the whole comparison

Cover the written conclusion. Keep the observations and comparison scales visible. The visible contrast should still identify what changes, how a process works or which observation matters. If the relationship is missing, return to the [physical evidence](mechanism-evidence.md) before varying the palette. Make recurring physical identities recognizable across related views. Compare the full set at its intended size.
