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
