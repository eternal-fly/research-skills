"""Shared placement rules for explicitly classified evidence. No inference from keywords."""

import math

SUPPORT = ("supplement", "appendix", "archive", "end_matter")
MAIN = ("main_figure", "main_table", "main_text")
USES = ("primary", "qualification", "routine")


def present(item, key):
    v = item.get(key)
    return (isinstance(v, str) and bool(v.strip())
            and not v.strip().casefold().startswith(("todo", "replace with", "missing:", "tbd")))


def check_use(item, place, prefix, *, diagnostic=False, notes=None):
    """Check placement, never the truth of a claim, validity of a CI or prose quality."""
    issues = []
    # A supplied list receives editorial suggestions. None retains strict record checks.
    advice = issues if notes is None else notes

    def require(*fields, editorial=False):
        for key in fields:
            if not present(item, key):
                (advice if editorial else issues).append(f"{prefix}.{key} needs a specific explanation.")

    if place not in MAIN + SUPPORT:
        if place is not None and not isinstance(place, str):
            issues.append(f"{prefix}: placement should be text.")
        else:
            advice.append(f"{prefix}: check the intended placement.")
    critical = item.get("changes_answer")
    # A diagnostic can itself be the phenomenon. Only the legacy strict
    # record infers a figure's placement role from the diagnostic label.
    if place == "main_figure" and notes is not None and "evidence_use" not in item:
        diagnostic = False
    default = "routine" if diagnostic else "primary"
    if diagnostic and critical is True and place == "main_text":
        default = "qualification"
    use = item.get("evidence_use", default)
    if use not in USES:
        if not isinstance(use, str) or not use.strip():
            issues.append(f"{prefix}: invalid evidence_use.")
        else:
            advice.append(f"{prefix}: custom evidence role. Check its placement in context.")
    elif use == "routine":
        if place == "main_figure" and notes is not None:
            advice.append(f"{prefix}: does this routine check help readers follow the paper's central question?")
        elif place not in SUPPORT:
            advice.append(f"{prefix}: routine checks usually fit better in support unless the comparison carries the argument.")
        if critical is True:
            advice.append(f"{prefix}: separate a consequential inference from the routine check.")
        if notes is None and (item.get("support_display") == "plot" or item.get("form") is not None):
            require("why_axes", editorial=True)
    elif use == "qualification":
        if place != "main_text":
            advice.append(f"{prefix}: keep the qualification visible with the claim.")
        require("decision_at_risk", editorial=True)
    elif diagnostic and place in MAIN:
        require("decision_at_risk", "decisive_comparison", editorial=True)
    if critical is True and place in SUPPORT:
        advice.append(f"{prefix}: check that the main paper or report also states the decisive inference.")
    if item.get("support_display") is not None:
        if place not in SUPPORT or item["support_display"] not in ("table","plot","text","record"):
            advice.append(f"{prefix}: check the support_display and intended destination.")
    if "interval_kind" in item:
        kind = item["interval_kind"]
        if kind == "confidence":
            require("estimand", "units", "unit", "method", "sampling_basis")
            level = item.get("level")
            n = item.get("n")
            if type(level) not in (int, float) or not (0 < level < 1 and math.isfinite(level)):
                issues.append(f"{prefix}: confidence level must be a fraction strictly between 0 and 1.")
            if type(n) is not int or n <= 0:
                issues.append(f"{prefix}: give a positive independent unit count n.")
            if item.get("source") in ("analytic", "grid", "deterministic") or item.get("deterministic") is True:
                issues.append(f"{prefix}: deterministic variation alone cannot supply a confidence interval.")
        elif kind in ("sensitivity", "bound", "spread", "credible"):
            require("method")
        else:
            issues.append(f"{prefix}: identify confidence, sensitivity, bound, spread or credible.")
    return issues


def check_study(study, *, notes=None):
    """Optional working outline for papers and reports. Never impose a section count."""
    if not isinstance(study, dict):
        return ["study must be an object."]
    issues = []
    advice = issues if notes is None else notes
    for key in ("phenomenon", "observation", "interpretation", "significance"):
        if (notes is None or key in study) and not present(study, key):
            advice.append(f"study.{key} needs a supported statement or an explicit unresolved issue.")
    passages = study.get("passages", [])
    if not isinstance(passages, list):
        return issues + ["study.passages must be a list."]
    for i, part in enumerate(passages):
        label = f"study.passages[{i}]"
        if not isinstance(part, dict):
            issues.append(f"{label}: expected an object.")
            continue
        for k in ("where", "point", "place", "evidence_use"):
            if (notes is None or k in part) and not present(part, k):
                advice.append(f"{label}.{k} needs a value.")
        if part.get("place") not in ("main_text",) + SUPPORT:
            advice.append(f"{label}: check the text or supporting destination.")
        issues.extend(check_use(part, part.get("place"), label,
                                diagnostic=part.get("purpose") == "diagnostic", notes=notes))
    return issues
