"""Optional checks of actual sampling and loss during selection.

Supply the intended physical support and original ordered observations. Labels,
thresholds and tolerances belong to the study. Returned intervals are prompts
for inspection, never a claim of a zero, a phase transition, or completeness.
"""
from collections import Counter
from math import isfinite
from operator import index


def coverage(expected, observed):
    """Check actual condition keys, including joint keys. Each key denotes a case."""
    keys = dict.fromkeys(expected)
    seen = Counter(observed)
    return dict(missing=[k for k in keys if not seen[k]],
                extra=[k for k in seen if k not in keys],
                repeated={k: n for k, n in seen.items() if n > 1})


def compare_cuts(control, response, keep, *, identity=None, threshold=None, tolerance=0.0):
    """Compare proposed retained indices to a full trace, without interpolating.

    Use unique, increasing physical coordinates. Nonfinite responses split the
    record. An identity may represent a branch or the exact active sample set.
    Tolerance is absolute in response units. Set it using the actual uncertainty
    or relevant scale. Equal endpoints with a different interior are examined.
    """
    x = list(map(float, control))
    y = [float(v) if v is not None else float("nan") for v in response]
    ids = None if identity is None else list(identity)
    n = len(x)
    if not n or len(y) != n or (ids is not None and len(ids) != n):
        raise ValueError("Supply equally long, nonempty coordinate and observation records.")
    if any(not isfinite(t) for t in x) or any(a >= b for a, b in zip(x, x[1:])):
        raise ValueError("Use finite increasing control coordinates on a single path.")
    if tolerance < 0 or not isfinite(tolerance) or (threshold is not None and not isfinite(threshold)):
        raise ValueError("Use a nonnegative finite tolerance and a finite threshold.")
    kept = sorted(set(index(j) for j in keep))
    if not kept or kept[0] < 0 or kept[-1] >= n:
        raise ValueError("Provide valid retained indices.")
    absent = [i for i,v in enumerate(y) if not isfinite(v)]
    notes = []
    for left, right in zip(kept, kept[1:]):
        row = {}
        span = range(left, right+1)
        if any(not isfinite(y[i]) for i in span):
            row["interrupted"] = True
        else:
            if right > left+1:
                low, high = min(span, key=y.__getitem__), max(span, key=y.__getitem__)
                if y[low] < min(y[left], y[right]) - tolerance:
                    row["dip"] = (x[low], y[low])
                if y[high] > max(y[left], y[right]) + tolerance:
                    row["peak"] = (x[high], y[high])
            if threshold is not None:
                side = [int(y[i] > threshold+tolerance)-int(y[i] < threshold-tolerance) for i in span]
                changes = [i for i,(a,b) in enumerate(zip(side,side[1:]),left) if a != b]
                if len(changes)>1:
                    row["threshold_intervals"] = [(x[i],x[i+1]) for i in changes]
        if ids is not None:
            changes = [i for i in range(left, right) if ids[i] != ids[i+1]]
            if changes:
                row["identity_intervals"] = [(x[i],x[i+1]) for i in changes]
        if row:
            notes.append(dict(between=(x[left],x[right]),**row))
    outside = [(x[a],x[b]) for a,b in ((0,kept[0]),(kept[-1],n-1)) if a<b]
    return dict(unshown=outside, missing=[x[i] for i in absent], intervals=notes)
