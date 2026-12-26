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


def review_views(rows, *, strict=False, label="Main view"):
    """Review declared main views individually. Never infer intent from a mark type."""
    errors, prompts = [], []
    advice = errors if strict else prompts

    def review(row, tag):
        if specific(row.get("id")):
            tag += f" ({row['id']})"
        if "visual_use" not in row:
            if row.get("source") == "summary" and not specific(row.get("visible_relation")):
                prompts.append(f"{tag}. What would a sentence or small table hide? "
                               "If only values matter, use that shorter form.")
            return
        use = row["visual_use"]
        if use == "endpoint":
            advice.append(f"{tag} is an endpoint summary. Use text or a table for values alone, "
                          "and the appendix or supplement for supporting detail. "
                          "Keep the inference and its limits with the claim. "
                          "If the mechanism needs a visual comparison, compute the missing evidence.")
        elif use == "relation":
            if not specific(row.get("visible_relation")):
                advice.append(f"{tag}. What physical comparison or process would be hard "
                              "to see in a small table (visible_relation)?")
        elif not isinstance(use, str) or not use.strip():
            errors.append(f"{tag} has an invalid visual_use.")
        elif strict:
            errors.append(f"{tag} needs visual_use relation or endpoint.")

    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict) or row.get("place", "main_figure") != "main_figure":
            continue
        tag = f"{label} {i}"
        review(row, tag)
        # A useful figure can include a dispensable summary. A sequence can
        # optionally describe its individual panels without a second record.
        children = row.get("panels")
        if isinstance(children, list):
            for j, child in enumerate(children, 1):
                if isinstance(child, dict) and child.get("place", "main_figure") == "main_figure":
                    review(child, f"{tag}, panel {j}")
    return errors, prompts
