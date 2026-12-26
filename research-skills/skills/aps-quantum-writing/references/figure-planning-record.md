# Optional figure planning record

This optional technical record is separate from the author's [choice of figures and tables by section](branch-planning.md#choose-figures-and-tables-by-section). A sketch, existing notes or the plotting script may already capture what matters.

## Notes and legacy format

A note such as “Follow the reflected front from the boundary back to the source” can capture the point of a figure. [Check what each panel adds](branch-figures.md#does-this-panel-need-a-figure) even in a mixed figure. The scientific judgment needs no mandatory fields, separate conclusion or written rationale per panel.

For teams using the [JSON template](../assets/planning/figure-plan.template.json), the [validator](../scripts/validate_figure_plan.py) accepts a draft such as `{"panels":[{"claim":"The front returns to the source."}]}`. This illustrates syntax only. For a ready panel identify the source with `data_kind`, `data_status` and `raw_source`. Use the actual calculation, measurement or basis for a schematic. Planned work cannot support a finished result.

Use `--strict` only for the full legacy record. Its fields describe the question, reading order, location, dimensions, visual encoding, sources, transformations, comparisons, uncertainty, limits and files. The template lists the field names. Roles such as orientation, finding, explanation, validation and limits are shorthand for collaborators. A view can do several things at once. See [placement](evidence-display.md#structured-placement) and [tool options](physics-tools.md#optional-review-of-evidence).

## Compare the available widths

Follow the requested format. In a two-column paper begin with one column. For new wide figures, compare with a single-column arrangement at the same printed type when feasible. A real benefit can be a shared coordinate, a required spatial relationship or a resolved weak feature. A narrow figure may become too tall once the caption is wrapped. Record the benefit in a short note or the script. A prescribed width needs no competing trial. Use the actual text measure of a one-column document.

The [plotting module](../scripts/aps_figure_style.py) offers `width_trials` for optional comparisons. In the legacy format, a draft can use `pending` with null dimensions and `not_checked`. If two actual trials support a wider figure, `comparison_prefers_double` distinguishes a comparative gain from a narrow layout that failed. Use `comparison_gain` or `repair_tried` in the placement audit where relevant. Never report an unperformed trial. Verify the exported and inserted figure at the chosen width.

For domain-specific ideas see [quantum examples](quantum-figure-recipes.md). The [review record](../evidence/quantum-figure-review/README.md) distinguishes text and caption reads, direct image inspection and unavailable sources.
