"""Review chosen frame groups at insertion scale, with real rendered label extents."""
import numpy as np


def alignment(fig, *, width_mm=None, stacks=(), rows=(), vertical_keys=(), horizontal_keys=(), tolerance=.5):
    """Each group is an iterable of axes, e.g. stacks=[(top, bottom)].
    Pair full-length colorbars with their host, omitting intentionally short keys.
    """
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    scale = (width_mm if width_mm is not None else 25.4*fig.get_figwidth())/fig.bbox.width
    if not np.isfinite([scale,tolerance]).all() or scale <= 0 or tolerance < 0:
        raise ValueError("Check print scale and tolerance")
    report = {"warnings": [], "groups": []}
    def check(tag, axes, direction, key):
        axes = list(axes)
        if len(set(axes)) < 2 or any(a.figure != fig or not a.get_visible() for a in axes):
            raise ValueError("Use at least two distinct, visible axes in this figure")
        dim = "x" if direction=="stack" else "y"
        err = {}
        for edge in (dim+"0", dim+"1"):
            err[edge] = round(float(np.ptp([getattr(a.bbox, edge) for a in axes])*scale), 3)
        if max(err.values()) > tolerance:
            report["warnings"].append(tag+".frame")
        result = {"group": tag, "frame_spread_mm": err}
        if not key:
            labels = [(a.yaxis if dim == "x" else a.xaxis).label for a in axes]
            labs = [l.get_window_extent(r) for l in labels if l.get_visible() and l.get_text()]
            if len(labs) >= 2:
                centers = [(getattr(b,dim+"0")+getattr(b,dim+"1"))/2 for b in labs]
                result["title_spread_mm"] = round(float(np.ptp(centers)*scale), 3)
                if result["title_spread_mm"] > tolerance:
                    report["warnings"].append(tag+".title")
            perp = "y" if dim == "x" else "x"
            bb = sorted((a.get_tightbbox(r) for a in axes),key=lambda b:getattr(b,perp+"0"))
            gaps = [round(float((getattr(b,perp+"0")-getattr(a,perp+"1"))*scale),3)
                    for a,b in zip(bb,bb[1:])]
            result["decorated_gap_mm"] = gaps
            if min(gaps) < 0:
                report["warnings"].append(tag+".possible_overlap")
            if max(gaps) > 7:
                report["warnings"].append(tag+".excess_space")
        report["groups"].append(result)
    for section, groups, direction, key in [
            ("stack",stacks,"stack",False), ("row",rows,"row",False),
            ("vbar",vertical_keys,"row",True), ("hbar",horizontal_keys,"stack",True)]:
        for i, axes in enumerate(groups):
            check(f"{section}{i+1}", axes, direction, key)
    if not report["groups"]:
        raise ValueError("Declare the intended alignment before checking it")
    return report


def column_report(*stacks, width_mm=None, review_mm=1.0):
    """Compare full-column stacks, one sequence of main axes per figure.

    Measure text boxes from the corresponding outer edge at the printed size.
    The canvas is assumed to fill the column. A positive title-to-tick gap
    separates all titles from all numbers, including those in other figures.
    This diagnostic never repositions artists. Inspect actual ink in the PDF.
    """
    if not stacks or not np.isfinite(review_mm) or review_mm < 0:
        raise ValueError("Supply column stacks and a nonnegative review distance")
    sides = ("left", "right")
    report = {"warnings": [], "panels": [], "frame_spread_mm": [], "sides": {}}
    warn = report["warnings"].append
    width = width_mm
    for i, group in enumerate(stacks, 1):
        axes = tuple(group)
        if not axes or len(set(axes)) != len(axes):
            raise ValueError("Supply distinct main axes in each stack")
        fig = axes[0].figure
        if any(a.figure is not fig or not a.get_visible() or not a.axison for a in axes):
            raise ValueError("Each stack needs visible axes from one figure")
        native = 25.4 * fig.get_figwidth()
        if width is None:
            width = native
        if not np.isfinite(width) or width <= 0:
            raise ValueError("Expected a positive, finite print width")
        if width_mm is None and abs(native - width) > .01:
            raise ValueError("Compare like widths or supply the shared inserted width_mm")
        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()
        scale = width / fig.bbox.width

        def interval(box, side):
            if side == "left":
                return ((box.x0 - fig.bbox.x0) * scale, (box.x1 - fig.bbox.x0) * scale)
            return ((fig.bbox.x1 - box.x1) * scale, (fig.bbox.x1 - box.x0) * scale)

        spread = {s: float(np.ptp([interval(a.bbox, s)[0] for a in axes])) for s in sides}
        report["frame_spread_mm"].append(spread)
        if max(spread.values()) > 1e-6:
            warn(f"stack{i}.frame")
        margins = []
        for j, ax in enumerate(axes, 1):
            box = ax.get_tightbbox(renderer)
            edges = {s: float(interval(box, s)[0]) for s in sides}
            margins.append(edges)
            panel = dict(id=f"{i}.{j}", margins_mm=edges, title_mm={}, ticks_mm={})
            report["panels"].append(panel)
            axis = ax.yaxis
            if not axis.get_visible():
                continue
            label = axis.label
            if label.get_visible() and label.get_text().strip():
                side = axis.get_label_position()
                panel["title_mm"][side] = interval(label.get_window_extent(renderer), side)
            lo, hi = sorted(axis.get_view_interval())
            eps = (hi - lo) * 1e-10
            for tick in (*axis.get_major_ticks(), *axis.get_minor_ticks()):
                if not tick.get_visible() or not lo - eps <= tick.get_loc() <= hi + eps:
                    continue
                for side, text in zip(sides, (tick.label1, tick.label2)):
                    if text.get_visible() and text.get_text().strip():
                        span = interval(text.get_window_extent(renderer), side)
                        panel["ticks_mm"].setdefault(side, []).append(span)
        for side in sides:
            margin = min(m[side] for m in margins)
            if margin > review_mm or margin < -.05:
                warn(f"stack{i}.{side}_edge")

    for side in sides:
        titles = [(p["title_mm"][side], p["id"]) for p in report["panels"]
                  if side in p["title_mm"]]
        ticks = [(b, p["id"]) for p in report["panels"] for b in p["ticks_mm"].get(side, ())]
        info = report["sides"][side] = {}
        if titles:
            drift = float(np.ptp([b[0] for b, _ in titles]))
            info["title_spread_mm"] = round(drift, 3)
            if drift > review_mm:
                warn(side + ".title_drift")
        if titles and ticks:
            title, a = max(titles, key=lambda t: t[0][1])
            tick, b = min(ticks, key=lambda t: t[0][0])
            gap = float(tick[0] - title[1])
            info.update(title_to_ticks_mm=round(gap, 3), title_panel=a, tick_panel=b)
            if gap <= 0:
                warn(side + ".title_tick_overlap")
    return report
