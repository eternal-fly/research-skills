"""Semantic figure choices. Original line/fill combinations and named Matplotlib maps.
See references/color-and-layout.md. No dependence on the venue or the order of plotting.
"""
from itertools import combinations
import matplotlib as mpl
import numpy as np
from matplotlib import colors as mc

# The tuples are ordered by scientific role. Keep names stable in saved plans.
LINES = {
    "cobalt": ("#215695", "#BD4928"),
    "lagoon": ("#00877C", "#8A2859"),
    "plum": ("#684592", "#A26400", "#334351"),
    "ember": ("#BA3D28", "#52606F", "#777D83"),
    "fjord": ("#203E73", "#007966", "#B34827", "#98579E"),
    "iris": ("#5B468F", "#C23B59", "#007B85", "#926511", "#223341"),
    "depth": ("#568899", "#2E6C84", "#184B69", "#102946"),
    "graphite": ("#171B20", "#52565B", "#858585"),
}
FILLS = {
    "terrane": ("#C3DBED", "#F6D6AC", "#B4DBCC", "#DBC8E6"),
    "circuit": ("#D9E3F4", "#F7D9DE", "#F8E8AD", "#CCEBE8"),
}
MAPS = {
    "viridis": "sequential", "magma": "sequential", "cividis": "sequential",
    "Blues": "sequential", "RdBu_r": "diverging", "PuOr_r": "diverging",
    "BrBG": "diverging", "twilight": "cyclic",
}
TASKS = {
    "pair": ("cobalt", "lagoon", "graphite"),
    "paired-distribution": ("lagoon", "cobalt", "graphite"),
    "prediction": ("plum", "cobalt", "graphite"),
    "focus": ("ember", "plum"),
    "algorithms": ("fjord", "iris", "plum"),
    "sizes": ("depth", "graphite"),
    "print": ("graphite",),
    "phases": ("terrane", "circuit"),
    "blocks": ("circuit", "terrane"),
    "weight": ("magma", "viridis", "cividis", "Blues"),
    "probability": ("Blues", "cividis", "viridis", "magma"),
    "population": ("cividis", "viridis", "Blues", "magma"),
    "signed": ("RdBu_r", "PuOr_r", "BrBG"),
    "residual": ("PuOr_r", "BrBG", "RdBu_r"),
    "angle": ("twilight",),
}
# Retained for scripts that explicitly import the historical symbols.
GLYPHS = ("o", "s", "^", "D", "v")
STROKES = ("-", "--", "-.", ":", (0, (5, 1.6, 1.2, 1.6, 1.2, 1.6)))
MISSING = "#9A9FA5"  # Use a labeled mask as well.


def category(name):
    if name in LINES:
        return "line"
    if name in FILLS:
        return "fill"
    return MAPS[name]


def options(task, count=None):
    """Alternatives in reading order. No silent cycling."""
    if count is not None and (type(count) is not int or count < 1):
        raise ValueError("count must be a positive number of distinct roles")
    names = TASKS[task]
    if count is None:
        return names
    if names[0] in MAPS:
        raise ValueError("Use physical limits for a scalar field, not a series count")
    chosen = tuple(n for n in names if len((LINES | FILLS)[n]) >= count)
    if not chosen:
        raise ValueError("Split the panels, highlight a subset with context, or label directly")
    return chosen


def registry(name, roles, marks="line"):
    """Build once from all study roles and reuse across panels.

    For ax.plot, choose "line" for traces, "samples" for connected samples
    or "points" for isolated observations. Override one role on a copy,
    e.g. dict(key["observed"], marker="o", linestyle="none").
    """
    if marks not in ("line", "samples", "points"):
        raise ValueError("Choose marks='line', 'samples' or 'points'")
    if isinstance(roles, str):
        raise ValueError("Supply a sequence of distinct names")
    roles = tuple(roles)
    if not roles or not all(isinstance(r, str) and r.strip() for r in roles) or len(set(roles)) != len(roles):
        raise ValueError("Use distinct, nonempty study roles")
    sw = (LINES | FILLS)[name]
    if len(roles) > len(sw):
        raise ValueError("More roles than colors. Facet or switch scheme")
    if name in FILLS:
        if marks != "line":
            raise ValueError("Sample markers require a line palette")
        return {role: dict(facecolor=sw[i], edgecolor="#293748") for i, role in enumerate(roles)}
    return {role: dict(color=sw[i], linestyle="none" if marks == "points" else STROKES[i],
                       marker="None" if marks == "line" else "o",
                       linewidth=1.45 if name == "ember" and not i else 1.1)
            for i, role in enumerate(roles)}


def field(name, low, high, *, center=None, period=None, log=False):
    """Build once per comparison. Pass **field(...) to imshow/pcolormesh.
    Supply a masked array for undefined cells. Mark masks explicitly.
    """
    kind = MAPS[name]
    if not np.isfinite([low, high]).all() or low >= high:
        raise ValueError("Give finite increasing limits in the original units")
    if kind == "diverging":
        if center is None or not low < center < high or log or period is not None:
            raise ValueError("A signed field requires an interior physical reference")
        norm = mc.TwoSlopeNorm(vmin=low, vcenter=center, vmax=high)
    elif kind == "cyclic":
        if (period is None or not np.isclose(high-low, period, rtol=1e-10, atol=0)
                or log or center is not None):
            raise ValueError("Use one full period, after wrapping the data")
        norm = mc.Normalize(low, high)
    else:
        if center is not None or period is not None or (log and low <= 0):
            raise ValueError("Check the scale semantics, log requires positive limits")
        norm = (mc.LogNorm if log else mc.Normalize)(low, high)
    cmap = mpl.colormaps[name].resampled(257)
    if kind == "cyclic":
        rgba = cmap(np.linspace(0, 1, 257))
        rgba[-1] = rgba[0]
        cmap = mc.ListedColormap(rgba, name=name)
    return {"cmap": cmap.with_extremes(bad=MISSING), "norm": norm}


def _sample_rgb(name, steps):
    if name in MAPS:
        cm = field(name, 0., 1., **{"diverging": {"center": .5}, "cyclic": {"period": 1.},
                                     "sequential": {}}[MAPS[name]])["cmap"]
        return cm(np.linspace(0, 1, steps))[:, :3]
    raise KeyError(name)


def samples(name, steps=7):
    if name in MAPS:
        return tuple(mc.to_hex(c).upper() for c in _sample_rgb(name, steps))
    return (LINES | FILLS)[name]


# Machado, Oliveira and Fernandes (2009), DOI 10.1109/TVCG.2009.113.
# End-point matrices at severity 1, operating in linear sRGB.
TRANSFORM = {
    "protan": [[.152286,1.052583,-.204868],[.114503,.786281,.099216],[-.003882,-.048116,1.051998]],
    "deutan": [[.367322,.860646,-.227968],[.280085,.672501,.047413],[-.011820,.042940,.968881]],
    "tritan": [[1.255528,-.076749,-.178779],[-.078411,.930809,.147602],[.004733,.691367,.303900]],
}
Y = np.array([.2126, .7152, .0722])


def linear(rgb):
    a = np.asarray(rgb, dtype=float)
    return np.where(a <= .04045, a / 12.92, ((a+.055)/1.055)**2.4)


def proof(rgb, view):
    """RGB floats in [0,1]. White-composite transparency first. Stress test only."""
    if view == "normal":
        return np.asarray(rgb)
    a = linear(rgb)
    b = np.repeat((a @ Y)[..., None], 3, axis=-1) if view == "gray" else a @ np.array(TRANSFORM[view]).T
    b = np.clip(b, 0, 1)
    return np.where(b <= .0031308, 12.92*b, 1.055*b**(1/2.4)-.055)


def lightness(rgb):
    y = linear(rgb) @ Y
    return np.where(y > (6/29)**3, 116*np.cbrt(y)-16, y*(29/3)**3)


def check(name):
    """Review triggers for white paper. No pass/fail claims about color perception."""
    rgb = np.array([mc.to_rgb(c) for c in samples(name)])
    result = {"kind": category(name)}
    if name in LINES or name in FILLS:
        y = linear(rgb) @ Y
        result["white_contrast"] = (1.05/(.05+y)).round(2).tolist()
        result["text"] = ["#000000" if (v+.05)**2 >= .0525 else "#FFFFFF" for v in y]
        L = lightness(rgb)
        result["close_gray_pairs"] = [(i+1, j+1) for i,j in combinations(range(len(L)),2)
                                      if abs(L[i]-L[j]) < 10]
        # Coarse collision detector only. Do not use RGB distance to rank schemes.
        result["review"] = {k: [(i+1, j+1) for i,j in combinations(range(len(a)),2)
                               if np.max(np.abs(a[i]-a[j])) < .10]
                            for k in TRANSFORM for a in [proof(rgb, k)]}
    else:
        dense = _sample_rgb(name, 257)
        L = lightness(dense)
        result["L_samples"] = lightness(rgb).round(1).tolist()
        result["max_step_back_L"] = round(float(max(0., -min(np.diff(L)*np.sign(L[-1]-L[0])))), 2)
        if MAPS[name] == "cyclic":
            result["seam_equal"] = bool(np.allclose(dense[0], dense[-1]))
            del result["max_step_back_L"]
        if MAPS[name] == "diverging":
            result["max_step_back_L"] = round(float(max(0., -min(np.diff(L[:129])), max(np.diff(L[128:])))), 2)
    return result
