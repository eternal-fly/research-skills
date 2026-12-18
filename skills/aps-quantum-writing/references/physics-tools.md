# Implementation after the scientific decision

Use any helpful operation or develop your own from [the physics](mechanism-evidence.md). Tools are independent and extensible. There is no recommended set. A program here cannot decide whether an observation is important or whether it establishes a mechanism.

## Optional review of evidence

Keep research notes separate from the manuscript. Ordinary scientific notes are enough. No new files are required to reason about the study. Use only the checks that help. The three planning commands accept short records by default. The optional `--strict` switch checks the detailed record and editorial conventions for teams that need them. In Python the corresponding keyword is `strict=True`. For a panel plan, create `notes = []` and call `validate(plan, notes=notes)` to collect suggestions alongside returned errors. The separate print tool reports the 3–6 mm spacing target as an advisory flag by default. Unclear measurement still needs inspection.

A review note is an invitation to look, with no need to fill in extra fields or seek permission. A structural or evidence error calls for checking the actual source or input. Unrecognized visual forms can be described in the author's own words. Specialized functions only validate the data representations they implement.

When using the existing JSON tools, the following optional declarations make some mistakes detectable.

- The [placement](../scripts/check_evidence.py) and [sequence](../scripts/figure_sequence.py) tools accept unclassified views. If used, `visual_use: relation` and `visible_relation` describe what readers can follow. A comparison of final-time measurements may show a physical relationship. Reserve `visual_use: endpoint` for a bare summary. An explicitly all-endpoint set prompts a review.
- A figure can explain the paper when `changes_answer` is false. The tools cannot judge that contribution. The optional strict format retains fields such as `removal_effect` and `why_axes` or `why_visual` to describe the reader's experience.
- Use an optional top-level `mechanism_review` list in either audit or the [figure plan](../scripts/validate_figure_plan.py) to track a genuine open issue. Each entry contains the physical `gap`, justified `action` and `status`. Use `planned` while pending or `blocked` with `missing` for an unavailable dependency. Record neither as a result. In a `ready` document or a placement check with `--root`, explicitly document the `claim_revision` that excludes the unsupported inference if either remains.
- Use `examined` only after checking the source or derivation, with `basis`, `result` and `outcome`. `clarifies` can explain a result already known. `distinguishes` requires the `alternative` and observable `contrast`. `contradicts` and `unresolved` require `claim_revision`. The optional Boolean `supports_claim` refers to the original inference, so it cannot be true for pending, contradicted or unresolved work. Retain negative evidence for the revised account.
- A draft panel can use `data_status: planned` with `action` and `expected_information`. Delivery requires actual available data or an applicable schematic. Keep the research plan out of published figures. These checks enforce consistency of declarations only. Compare every claim with its real source and rendered evidence independently.

## Technical options

A manuscript can keep its own plotting setup. `style(preset="native")` preserves the current Matplotlib style and `rc=` accepts local overrides, including an arbitrary `axes.prop_cycle`. Ordinary plot arguments can implement any role or palette. In `data_legend`, pass `loc` or `bbox_to_anchor` for explicit placement, or use Matplotlib legends and direct labels independently. The automated search remains available for convenience.

Run the optional teaching programs from the package root with Python, NumPy, SciPy and Matplotlib. Each takes `--out DIRECTORY`. Each uses its own specified model or simulated observations. Do not reuse an example as evidence for a paper. Select the scientific representation first, then borrow only relevant operations. The [classic style](figure-style.md#choose-the-physical-view-then-the-type-and-frame) can be selected independently with `style(preset="classic")`. The original preset stays available. Test fonts, line weights, edges, insets and their parent view at the actual final size.

| Technical reference | Functions | Independent program |
|---|---|---|
| [Scientific projections](structure-views.md) | `draw_structure`, `read_structure`, periodic images and camera projection. Direct arrays work without ASE. Optional local ASE support requires the separate `ase` package. | [demo_structure.py](../scripts/demo_structure.py) |
| [Resolved responses](spectral-views.md) | `broaden`, `spectral_map`, `offset_spectra` and `sticks`. Declare the convolution, provenance, displayed window and units. | [demo_spectra.py](../scripts/demo_spectra.py) |
| [Momentum and projections](band-views.md) | `k_path`, `plot_bands`, `plot_fat_bands` and `isoenergy_contours`. The contour helper operates on two-dimensional slices. | [demo_bands.py](../scripts/demo_bands.py) |
| [Quantitative and conceptual views](response-views.md) | `linked_zoom`, `phase_grid`, `analytic_boundary`, `schematic_phase` and `gaussian_mean_fit`. Use the pointwise mean interval only when its statistical assumptions hold. | [demo_response.py](../scripts/demo_response.py) |

## Optional encoding names in the placement audit

These names select targeted checks. Hyphens and underscores are interchangeable in form names. For other scientifically valid encodings give `form: other` and describe `encoding` and the underlying evidence. The audit accepts an explicitly described source outside the common types via `source: other` with that form. No automatic fallback to points, bars or traces is implied.

| Form | Source category | Additional fields |
|---|---|---|
| `band` or `dispersion` | path, grid, analytic, ordered | `path_basis`, `energy_reference` |
| `fat_band` or `projected_band` | as above | also `projection` |
| `isoenergy`, `fermi_contour` or `fermi_surface` | grid, analytic, mesh | `grid_and_mask`, `energy_reference`. Identify the dimensionality and any slicing. |
| `waterfall` or `stacked_spectra` | ordered, grid, analytic, series | `ordering`, `offset`, `normalization`. When `broadened` is true, give `kernel` and `width`. |
| `broadened_spectrum` or `broadened` | discrete, levels, analytic, grid, ordered | `kernel`, `width`, `normalization` |
| `structure` | geometry, analytic, schematic | `geometry_basis`, `projection`. Label idealized geometry. |
| `phase_diagram` | grid, mesh, analytic | `phase_criterion`, `grid_and_mask` |
| `phase_schematic` | schematic | `phase_criterion`, `encoding` |
| `fit_band` | samples, ordered, grid, analytic, discrete | `model`, `method`, `interval_kind` and [corresponding interval metadata](evidence-display.md#structured-placement) |
| `inset` | underlying source | `parent`, `encoding`. Retain the underlying data requirements and describe a new scale or contrast. |

Check data integrity, assumptions and the interpretation outside the validator. For a composite view the underlying operations must all be defensible. A supported operation on one layer does not license another.
