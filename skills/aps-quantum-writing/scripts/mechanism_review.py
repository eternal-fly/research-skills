"""Optional, dependency-free consistency checks for declared research decisions.

The scientist decides what needs explaining. Neither the chart type nor the
density of samples decides whether the figure reveals a physical relation.
"""


# A few names shared by the two optional interfaces. The general "finding"
# role stays available for relationships that have no dedicated label.
COMPARISONS = frozenset({"comparison", "performance", "system_comparison", "phase_transition"})


def specific(x):
    return isinstance(x, str) and bool(x.strip()) and not x.strip().casefold().startswith(
        ("todo", "replace with", "missing:", "tbd"))


def review_links(plan, *, ready=False):
    """Check optional notes for gaps. The outcome refers to the proposed inference."""
    problems = []
    if "mechanism_review" not in plan:
        return problems
    rows = plan["mechanism_review"]
    if not isinstance(rows, list):
        return ["mechanism_review must be a list of the physical gaps under review."]
    for index, item in enumerate(rows):
        tag = f"mechanism_review[{index}]"
        if not isinstance(item, dict):
            problems.append(f"{tag} requires an object.")
            continue

        def require(*fields):
            for field in fields:
                if not specific(item.get(field)):
                    problems.append(f"{tag}.{field} needs specific text.")

        require("gap", "action")
        status = item.get("status")
        outcome = item.get("outcome")
        if status in ("planned", "blocked"):
            if outcome is not None or "result" in item or item.get("supports_claim", False) is not False:
                problems.append(f"{tag} unperformed work cannot be reported as a result.")
            if status == "blocked":
                require("missing")
            if ready:
                require("claim_revision")
        elif status == "examined":
            require("basis", "result")
            if outcome not in ("clarifies", "distinguishes", "contradicts", "unresolved"):
                problems.append(f"{tag} identify what the evidence actually resolves.")
            if outcome in ("contradicts", "unresolved"):
                require("claim_revision")
                if item.get("supports_claim", False) is not False:
                    problems.append(f"{tag} cannot support the proposed inference.")
            if outcome == "distinguishes":
                require("alternative", "contrast")
        else:
            problems.append(f"{tag}.status must be planned, blocked or examined.")
        if "supports_claim" in item and type(item["supports_claim"]) is not bool:
            problems.append(f"{tag}.supports_claim must be boolean.")
    return problems


def review_views(rows, *, strict=False):
    """Review the main set as a whole. Preserve legacy plans and proof-only work."""
    errors, prompts = [], []
    advice = errors if strict else prompts
    rows = [row for row in rows if isinstance(row, dict)]
    if not rows:
        return errors, prompts
    for i, row in enumerate(rows):
        if "visual_use" not in row:
            continue
        use = row["visual_use"]
        if use not in ("relation", "endpoint"):
            if not isinstance(use, str) or not use.strip():
                errors.append(f"Main view {i+1} has an invalid visual_use.")
            elif strict:
                errors.append(f"Main view {i+1} needs visual_use relation or endpoint.")
        if use == "relation" and not specific(row.get("visible_relation")):
            advice.append(f"Main view {i+1}. What comparison or process is visible (visible_relation)?")
    if all(row.get("visual_use") == "endpoint" for row in rows):
        advice.append("Only endpoint summaries are declared. Is the comparison itself the finding? "
                      "If a mechanism is claimed, could different processes give the same result? "
                      "Look for a distinction in the present record before requesting new data.")
    return errors, prompts
