"""Optional manuscript-level evidence audit. No third-party dependencies.

python scripts/check_evidence.py assets/planning/evidence.example.json
Use --root MANUSCRIPT_DIRECTORY to require named local supporting files and
rendered figures before delivery. --strict additionally checks the detailed planning format.
"""
import argparse
import json
import math
from pathlib import Path

if __package__:
    from .evidence_policy import check_use, check_study
    from .mechanism_review import COMPARISONS, review_links, review_views
else:
    import sys
    if str(Path(__file__).resolve().parent) not in sys.path:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
    from evidence_policy import check_use, check_study
    from mechanism_review import COMPARISONS, review_links, review_views

# These names select specialized checks. Accept a new encoding via "other".
EXTRA = {
    "band": (("path","grid","analytic","ordered"), "path_basis energy_reference"),
    "fat_band": (("path","grid","analytic","ordered"), "path_basis energy_reference projection"),
    "isoenergy": (("grid","analytic","mesh"), "grid_and_mask energy_reference"),
    "waterfall": (("ordered","grid","analytic","series"), "ordering offset normalization"),
    "broadened_spectrum": (("discrete","levels","analytic","grid","ordered"), "kernel width normalization"),
    "structure": (("geometry","analytic","schematic"), "geometry_basis projection"),
    "phase_diagram": (("grid","mesh","analytic"), "phase_criterion grid_and_mask"),
    "phase_schematic": (("schematic",), "phase_criterion encoding"),
    "fit_band": (("samples","ordered","grid","analytic","discrete"), "model method"),
    "inset": (None, "parent encoding"),
}
ALIASES = {"fermi_surface":"isoenergy", "fermi_contour":"isoenergy",
           "stacked_spectra":"waterfall", "dispersion":"band",
           "broadened":"broadened_spectrum", "projected_band":"fat_band"}
FORMS = {"map", "trace", "sticks", "points", "bars", "intervals", "violin",
         "ecdf", "diagram", "other"} | set(EXTRA) | set(ALIASES)
FORMS |= {key.replace("_","-") for key in FORMS}
SOURCES = {"grid", "analytic", "ordered", "discrete", "samples", "summary",
           "sparse", "schematic", "other", "geometry", "path", "levels", "series", "mesh"}
LOCATIONS = {"main_figure", "main_text", "main_table", "appendix", "end_matter",
             "supplement", "archive"}
PURPOSES = COMPARISONS | {"physics", "mechanism", "uncertainty", "diagnostic",
                          "theory", "other", "phenomenon", "explanation", "process", "orientation", "workflow"}


def audit(data, root=None, *, strict=False):
    """Return errors and editorial notes. Only --strict requires the full planning record."""
    errors, notes = [], []
    advice = errors if strict else notes
    optional = None if strict else notes
    def ok(t):
        return (isinstance(t, str) and bool(t.strip())
                and not t.strip().lower().startswith(("todo", "replace with", "missing:", "tbd")))
    def need(d, prefix, *keys):
        for key in keys:
            if not ok(d.get(key)):
                errors.append(f"{prefix}.{key} needs specific text")
    def suggest(d, prefix, *keys):
        missing = [key for key in keys if not ok(d.get(key))]
        if missing:
            advice.append(f"{prefix}: consider clarifying " + ", ".join(missing))
    if not isinstance(data, dict):
        return ["expected a JSON object"], []
    ready = root is not None or data.get("status") == "ready"
    document = need if strict or ready else suggest
    errors.extend(review_links(data, ready=ready))
    if "study" in data:
        errors.extend(check_study(data["study"], notes=optional))
    if strict:
        need(data, "paper", "question", "answer", "closest_comparison", "coverage")
    if strict and data.get("route") not in ("PRL Letter", "other"):
        errors.append("route must be PRL Letter or other")
    items = data.get("items")
    if not isinstance(items, list) or not items:
        return errors + ["list the actual evidence items, even for a proof-only paper"], []
    ids, widths = set(), {}
    for n, e in enumerate(items):
        k = f"items[{n}]"
        if not isinstance(e, dict):
            errors.append(k + " must be an object")
            continue
        if strict:
            need(e, k, "id", "result", "removal_effect", "location", "uncertainty")
        elif not e:
            errors.append(k + " empty evidence item")
            continue
        if ok(e.get("id")):
            if e["id"] in ids:
                errors.append(k + " duplicate id")
            ids.add(e["id"])
        place, form, source = (e.get(i) for i in ("place","form","source"))
        purpose = e.get("purpose")
        critical = e.get("changes_answer")
        if (strict or "changes_answer" in e) and type(critical) is not bool:
            errors.append(k + " changes_answer requires a boolean")
        if "purpose" in e and not ok(purpose):
            errors.append(k + " purpose must be nonempty text")
        elif strict and (not isinstance(purpose, str) or purpose not in PURPOSES):
            errors.append(k + " unknown purpose. Use other for an unlisted scientific purpose")
        if not ok(place) or place not in LOCATIONS:
            if strict or ("place" in e and not ok(place)):
                errors.append(k + " unknown place")
            elif not place:
                notes.append(k + " placement undecided. Review with the surrounding argument.")
        main = ok(place) and place.startswith("main_")
        errors.extend(check_use(e, place, k, diagnostic=(purpose == "diagnostic"), notes=optional))
        if place == "end_matter" and data.get("route") != "PRL Letter":
            errors.append(k + " PRL End Matter is not an ordinary appendix")
        if "source" in e and not ok(source):
            errors.append(k + " source must be nonempty text")
            continue
        if form is not None and not ok(form):
            errors.append(k + " form must be nonempty text")
            continue
        if isinstance(form, str):
            form = form.replace("-", "_")
            form = ALIASES.get(form, form)
            if form in EXTRA:
                allowed, fields = EXTRA[form]
                document(e, k, *fields.split())
                if allowed is not None and source not in allowed and (source or strict or ready):
                    errors.append(f"{k} {form} needs source from {allowed} or describe a different encoding")
                if form == "fit_band" and e.get("interval_kind") not in (
                        "confidence", "credible", "bound", "spread", "sensitivity"):
                    errors.append(k + " specify the interval_kind of the fit band")
                if form == "waterfall" and e.get("broadened") is True:
                    need(e, k, "kernel", "width")
        if place == "main_figure":
            # A picture can explain the paper even when the numerical result is known.
            if strict:
                if not ok(e.get("why_visual")):
                    need(e, k, "why_axes")
                need(e, k, "comparison", "figure", "single_trial")
            col = e.get("column")
            if col is not None and not ok(col):
                errors.append(k + " column must be text")
            if strict and col not in ("single","double"):
                errors.append(k + " choose single or double for this planning interface")
            if strict and col == "double":
                need(e,k,"wide_reason")
                if e.get("user_wide") is not True and not ok(e.get("comparison_gain")):
                    need(e,k,"repair_tried")
            if ok(e.get("figure")) and ok(col):
                key = e["figure"]
                if key in widths and widths[key] != col:
                    advice.append(k + " conflicting widths within one figure")
                widths[key] = col
        if form and not source and ready:
            errors.append(k + " identify the source for the finished graphic")
        if place == "main_figure" or form is not None:
            if strict and place == "main_figure" and (form not in FORMS or source not in SOURCES):
                errors.append(k + " identify the form and source, or use other and describe the encoding")
            if form not in FORMS and not strict and not ok(e.get("encoding")):
                notes.append(k + " custom or undecided form. Check its encoding against the source.")
            if form and not source and form not in EXTRA:
                advice.append(k + " trace the visual encoding to a source or defining relation")
            if form == "map":
                document(e,k,"grid_and_mask","color_scale")
                if (source or strict or ready) and source not in {"grid","analytic","mesh"}:
                    errors.append(k + " map needs a joint grid, sampled mesh or a defined evaluated field")
            if form == "trace":
                document(e,k,"ordering")
                if (source or strict or ready) and source not in {"ordered","analytic","grid","samples"}:
                    errors.append(k + " highlight discrete states individually, or supply a meaningful order")
            if form in {"violin","ecdf"}:
                need(e,k,"unit")
                if source != "samples" or type(e.get("n")) is not int or e["n"] < 1:
                    errors.append(k + " empirical distributions require raw samples and an independent count")
                if form == "violin":
                    suggest(e,k,"density_check")
                    if e.get("n") == 1:
                        errors.append(k + " a single observation has no empirical shape")
            if form in {"bars","intervals","points","sticks"}:
                suggest(e,k,"mark_meaning")
            if form == "intervals" or purpose == "uncertainty":
                suggest(e,k,"decision_at_risk")
            if form == "other":
                suggest(e,k,"encoding")
        if place == "main_table":
            if form is not None:
                advice.append(k + " check how the graphic fits this placement")
            if not critical and purpose in ("uncertainty", "diagnostic"):
                advice.append(k + " no consequence for the answer. Consider a supporting table.")
            if purpose == "uncertainty":
                suggest(e, k, "decision_at_risk")
        elif form is not None and main and place != "main_figure":
            advice.append(k + " check how the graphic fits this placement")
        if root is not None and (not main or place == "main_figure" or (place == "main_table" and "file" in e)):
            if not ok(e.get("file")):
                errors.append(k + " name a delivered file")
            else:
                try:
                    base = Path(root).resolve(strict=True)
                    path = (base / e["file"]).resolve(strict=True)
                    if not path.is_file() or base not in path.parents or path.stat().st_size == 0:
                        errors.append(k + " file outside root or empty")
                except (OSError, RuntimeError, ValueError):
                    errors.append(k + " unavailable file")
    view_errors, prompts = review_views([x for x in items if isinstance(x, dict)
                                         and x.get("place") == "main_figure"], strict=strict)
    errors.extend(view_errors)
    notes.extend(prompts)
    if len(widths) > 1 and all(c == "double" for c in widths.values()):
        notes.append("All figures wide. Keep that choice if it serves the comparisons.")
    if len(widths) >= 3 and all(c == "single" for c in widths.values()):
        notes.append("All figures narrow. Would the densest comparison benefit from more room?")
    return errors, notes


def letter_cost(width_mm, height_mm, columns):
    """APS short-paper figure equivalent. Add caption words separately."""
    if columns not in ("single","double") or any(type(x) not in (int,float) or
          x <= 0 or not math.isfinite(x) for x in (width_mm,height_mm)):
        raise ValueError("positive dimensions and a single/double footprint required")
    a, b = (150,20) if columns == "single" else (600,40)
    return a * height_mm / width_mm + b


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--root", type=Path)
    parser.add_argument("--strict", action="store_true", help="also check the detailed editorial record")
    args = parser.parse_args()
    try:
        errors, notes = audit(json.loads(args.plan.read_text(encoding="utf-8-sig")),args.root,strict=args.strict)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    for note in notes:
        print("Review:", note)
    for err in errors:
        print("Fix:", err)
    if not errors:
        print("No blocking issue detected in supplied fields. Verify the science and final artwork independently.")
    raise SystemExit(bool(errors))
