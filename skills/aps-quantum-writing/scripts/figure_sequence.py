"""Read the complete-paper evidence ledger or review a proposed sequence.

Standard library only. Editorial prompts are separate from structural errors.
No component infers scientific validity, real data coverage or visual quality.
"""
import argparse
import json
import re
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path

if __package__:
    from .evidence_policy import check_use, check_study
    from .mechanism_review import review_links, review_views
else:
    import sys
    if str(Path(__file__).resolve().parent) not in sys.path:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
    from evidence_policy import check_use, check_study
    from mechanism_review import review_links, review_views

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "evidence" / "figure-sequences.json"
DIAGRAMS = {"workflow", "system", "both", "neither"}
SPANS = {"single", "double", "page", "wrap", "adjacent", "intermediate", "unknown"}


def select(ledger, names=(), query="", diagram=None, venue=None):
    """Exact IDs plus optional text, diagram type and venue filters."""
    words = query.casefold().split()
    for x in ledger:
        if names and x["id"] not in names:
            continue
        if diagram and x["diagram"] != diagram:
            continue
        if venue and x["venue"].casefold() != venue.casefold():
            continue
        text = json.dumps(x, ensure_ascii=False).casefold()
        if all(w in text for w in words):
            yield x


def brief(x):
    rows = [f"{x['id']}  {x['title']}  ({x['venue']}, {x['year']})", x["source"],
            x["basis"], x["argument"], x["selection"],
            f"Diagram: {x['diagram']} in {x['diagram_figs']} | Tables: {x['tables']}"]
    for q in x["figures"]:
        pg = q["page"] or "?"
        rows.append(f"  {q['n']}  p{pg}  {q['span']}  {q['role']}  {q['show']}")
    return "\n".join(rows + [x["layout"], x["color"], x["lesson"]])


def _layout_name(layout):
    """Compare spelling variants of grid sizes without guessing an absent layout."""
    name = str(layout or '').strip().casefold()
    return re.sub(r'(?<=\d)\s*[x×]\s*(?=\d)', 'x', name)


def _palette_reset(before, after):
    """Detect reused color sets with new identities, ignoring keys that persist."""
    def roles_by_color(mapping):
        roles = defaultdict(set)
        if isinstance(mapping, dict):
            for name, color in mapping.items():
                if isinstance(color, str) and color.strip() and isinstance(name, str) and name.strip():
                    roles[color.strip().casefold()].add(name.strip().casefold())
        return roles

    old, new = roles_by_color(before), roles_by_color(after)
    return sum(old[c].isdisjoint(new[c]) for c in old.keys() & new.keys()) >= 2


def audit(plan, *, strict=False):
    """Review a sequence. Detailed editorial records are opt-in."""
    errors, prompts = [], []
    advice = errors if strict else prompts
    optional = None if strict else prompts
    output = {"errors": errors, "review": prompts}
    if not isinstance(plan, dict):
        errors.append("Expected an object.")
        return output

    def present(obj, key):
        return isinstance(obj.get(key), str) and bool(obj[key].strip())

    def require(obj, keys, prefix):
        if not strict and keys != "decision_at_risk":
            return
        for k in keys.split():
            if not present(obj, k):
                advice.append(f"{prefix}.{k} needs a nonempty explanation.")

    require(plan, "question diagram diagram_reason palette retained_limit", "paper")
    if strict and str(plan.get("diagram")) not in DIAGRAMS:
        errors.append("Choose system, workflow, both or neither.")
    if "study" in plan:
        errors.extend(check_study(plan["study"], notes=optional))
    choices = plan.get("destinations", None if strict else [])
    if not isinstance(choices, list):
        errors.append("destinations must be a list of evidence placed outside figures.")
    else:
        for j, d in enumerate(choices):
            if not isinstance(d, dict):
                errors.append(f"Invalid destination {j+1}.")
            else:
                require(d, "evidence where why", f"destination {j+1}")
                if any(k in d for k in ("purpose","evidence_use","place","interval_kind","support_display")):
                    loc = d.get("place")
                    if loc == "main_figure":
                        errors.append(f"destination {j+1}: main figures belong in figures.")
                    if loc == "main_table" and d.get("purpose") == "uncertainty":
                        require(d, "decision_at_risk", f"destination {j+1}")
                    errors.extend(check_use(d, loc, f"destination {j+1}", diagnostic=d.get("purpose") == "diagnostic", notes=optional))
    figs = plan.get("figures")
    if not isinstance(figs, list) or not all(isinstance(x, dict) for x in figs):
        errors.append("figures must be a list of objects.")
        return output
    errors.extend(review_links(plan, ready=plan.get("status") == "ready"))
    view_errors, view_prompts = review_views(figs, strict=strict)
    errors.extend(view_errors)
    prompts.extend(view_prompts)
    registry, ids, diagrams = {}, set(), set()
    spans = Counter()
    shared = defaultdict(list)
    for i, x in enumerate(figs, 1):
        tag = f"figure {i}"
        require(x, "id question show source comparison layout width why_width encoding", tag)
        errors.extend(check_use(x, "main_figure", tag, diagnostic=x.get("purpose") == "diagnostic", notes=optional))
        if x.get("place", "main_figure") != "main_figure":
            errors.append(f"{tag}: put supporting checks in destinations.")
        if not x:
            errors.append(f"{tag}: empty figure record.")
        name = str(x.get("id", tag))
        if "id" in x:
            if name in ids:
                errors.append(f"Duplicate figure {name}.")
            ids.add(name)
        span = str(x.get("width"))
        if strict and span not in SPANS - {"unknown"}:
            errors.append(f"{tag}: choose a trial width in the target format.")
        if "width" in x:
            spans[span] += 1
        scheme = str(x.get("diagram", "neither"))
        if strict and scheme not in DIAGRAMS:
            errors.append(f"{tag}: unknown diagram type.")
        diagrams.update({"system", "workflow"} if scheme == "both" else {scheme} - {"neither"})
        for channel in ("colors", "scales"):
            mapping = x.get(channel, {})
            if not isinstance(mapping, dict):
                errors.append(f"{tag}.{channel} must be an object.")
                continue
            for key, val in mapping.items():
                if not isinstance(key, str) or not key.strip() or not isinstance(val, str) or not val.strip():
                    errors.append(f"{tag}: missing {channel} identity or mapping.")
                    continue
                k = (channel, key)
                if k in registry and registry[k] != val.casefold().strip():
                    prompts.append(f"{name}: {key} changed {channel}. Restore it or explain the changed domain beside the plot.")
                registry[k] = val.casefold().strip()
        colors = x.get("colors", {})
        panels = x.get("panel_colors", [])
        if not isinstance(panels, list) or any(
            not isinstance(m, dict) or not all(isinstance(v, str) and v.strip()
                                               and isinstance(k, str) and k.strip()
                                               for k, v in m.items()) for m in panels
        ):
            errors.append(f"{tag}.panel_colors must be a list of role-to-color maps.")
        elif not present(x, "color_reason"):
            if i > 1 and _palette_reset(figs[i-2].get("colors"), colors):
                prompts.append(f"{name}: adjacent figures reuse colors for different roles. "
                               "Check local keys, direct labels or a separate encoding.")
            for j, (a, b) in enumerate(zip(panels, panels[1:]), 1):
                if _palette_reset(a, b):
                    prompts.append(f"{name}: panels {j} and {j+1} reuse colors for different roles. "
                                   "Keep shared identities, label the new roles or change the encoding.")
        if present(x, "family"):
            shared[x["family"]].append(x)
        marks = x.get("marks", [])
        if not isinstance(marks, list) or not all(isinstance(m, str) for m in marks):
            errors.append(f"{tag}.marks must be a list of names.")
        elif (len(set(marks)) > 1 or set(marks) - {"line", "circle", "none", "dot"}) and not present(x, "mark_reason"):
            prompts.append(f"{name}: which scientific distinction needs the marker or texture? Try direct labels or separate traces.")
        if x.get("bound") and not present(x, "bound_key"):
            errors.append(f"{name}: identify bound direction and distinguish the estimate.")
        if x.get("repeated_keys"):
            prompts.append(f"{name}: compare direct labels or a shared key in a measured gutter.")
        if x.get("reviewed") is not True:
            prompts.append(f"{name}: inspect data, counterexample and caption at the inserted size.")
    actual = "both" if len(diagrams) > 1 else next(iter(diagrams), "neither")
    if "diagram" in plan and plan.get("diagram") != actual:
        advice.append(f"Diagram decision differs from the included panels ({actual}).")
    for layout, it in groupby(figs, key=lambda x: _layout_name(x.get("layout"))):
        run = list(it)
        if layout and len(run) >= 3 and not (all(present(x, "family") for x in run)
                                  and len({x["family"] for x in run}) == 1
                                  and all(present(x, "repeat_reason") for x in run)):
            prompts.append(f"Repeated layout {layout} in {len(run)} successive figures. Identify the common reading task or try different allocations.")
    for family, members in shared.items():
        if len(members) > 1 and not all(present(x, "alignment") for x in members):
            prompts.append(f"{family}: check matched axes, scale, normalization and sampling before comparing panels.")
    if len(figs) >= 3 and sum(spans.values()) == len(figs) and len(spans) == 1 and not present(plan, "uniform_reason"):
        prompts.append("Uniform width. Compare the densest and simplest figures at final size. Keep the common width if it helps.")
    if not present(plan, "uniform_reason"):
        for span, items in groupby(figs, key=lambda item: item.get("width")):
            run = list(items)
            if span == "double" and len(run) >= 3 and len(run) < len(figs):
                if any(not present(item, "why_width") for item in run):
                    prompts.append(f"{len(run)} successive wide figures in a mixed sequence. "
                                   "Try the simplest at column width before accepting the run.")
    if figs and not present(plan, "proof"):
        prompts.append("Inspect the full sequence in order, in monochrome and on the composed pages.")
    output["widths"] = dict(spans)
    return output


def main():
    c = argparse.ArgumentParser(description=__doc__)
    c.add_argument("ids", nargs="*")
    c.add_argument("--find", default="")
    c.add_argument("--venue")
    c.add_argument("--diagram", choices=sorted(DIAGRAMS))
    c.add_argument("--audit", type=Path)
    c.add_argument("--full", action="store_true")
    c.add_argument("--strict", action="store_true", help="also check the detailed editorial record")
    args = c.parse_args()
    if args.audit:
        result = audit(json.loads(args.audit.read_bytes()), strict=args.strict)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return int(bool(result["errors"]))
    ledger = json.loads(LEDGER.read_bytes())
    cases = list(select(ledger, args.ids, args.find, args.diagram, args.venue))
    missing = set(args.ids).difference(x["id"] for x in cases)
    if missing:
        c.error("No match under these filters: " + ", ".join(sorted(missing)))
    for item in cases:
        print(brief(item) + "\n" if args.full or args.ids else
              f"{item['id']}  {item['venue']}  {item['diagram']}  {item['title']}")
    print(f"{len(cases)} papers, {sum(len(x['figures']) for x in cases)} main figures")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
