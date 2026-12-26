"""Conditional mean intervals, linked insets and phase views on declared support.

These are composable Matplotlib tools. See references/response-views.md for
sampling assumptions, normalization and limitations of the worked examples.
"""
from typing import NamedTuple

import numpy as np
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Patch, Rectangle, ConnectionPatch
from scipy.stats import t


def _finite(values, name):
    if np.ma.is_masked(values) or np.iscomplexobj(values):
        raise ValueError(f"{name} must contain real, unmasked values.")
    a = np.asarray(values, dtype=float)
    if a.size == 0 or not np.all(np.isfinite(a)):
        raise ValueError(f"{name} must contain finite values.")
    return a


def _ordered(values, name):
    a = _finite(values, name)
    if a.ndim != 1 or a.size < 2 or not np.all(np.diff(a) > 0):
        raise ValueError(f"{name} must be a strictly increasing vector.")
    return a


class MeanFit(NamedTuple):
    x: np.ndarray
    observations: np.ndarray
    grid: np.ndarray
    mean: np.ndarray
    lower: np.ndarray
    upper: np.ndarray
    coefficients: np.ndarray
    covariance: np.ndarray
    df: int
    level: float
    independent_unit: str


def gaussian_mean_fit(x, observations, grid, *, basis, noise_model,
                      independent_unit, level=.95):
    """Pointwise OLS mean CI for fixed design, independent N(0,sigma^2) errors.

    basis(v) returns a fixed (n,p) design including an intercept if appropriate.
    The caller must justify the model and independent unit from data provenance.
    Each observation must be an independent draw. A deterministic simulation,
    window average, correlated trajectory or grid of parameter values alone
    does not qualify. For disconnected support evaluate separate grid segments.
    """
    if noise_model != "iid_gaussian":
        raise ValueError("Requires explicit noise_model='iid_gaussian' for observed random errors.")
    if not isinstance(independent_unit, str) or not independent_unit.strip():
        raise ValueError("Declare what constitutes an independent draw.")
    if not np.isscalar(level) or not 0 < float(level) < 1:
        raise ValueError("level is a fraction strictly between 0 and 1.")
    level = float(level)
    x = _finite(x, "x")
    y = _finite(observations, "observations")
    grid = _ordered(grid, "grid")
    if x.ndim != 1 or x.shape != y.shape:
        raise ValueError("Provide matched vectors of coordinates and observations.")
    if grid[0] < x.min() or grid[-1] > x.max():
        raise ValueError("The displayed fit must stay within the observed coordinate range.")
    X = _finite(basis(x), "observation basis")
    Z = _finite(basis(grid), "display basis")
    if X.ndim != 2 or X.shape[0] != x.size or Z.shape != (grid.size, X.shape[1]):
        raise ValueError("basis(v) must return len(v) by p for a fixed p.")
    n, p = X.shape
    if n <= p:
        raise ValueError("A positive residual degree of freedom is required.")
    U, s, Vt = np.linalg.svd(X, full_matrices=False)
    if s[-1] <= s[0] * n * np.finfo(float).eps:
        raise ValueError("Rank-deficient model. Use distinct, well-scaled basis columns.")
    transform = Vt.T / s
    beta = transform @ (U.T @ y)
    residual = np.linalg.norm(y - X @ beta)
    if residual <= 64 * np.finfo(float).eps * np.linalg.norm(y):
        raise ValueError("Residual scatter is unresolved. Do not draw a zero-width confidence band.")
    sigma = residual / np.sqrt(n - p)
    mean = Z @ beta
    stderr = sigma * np.linalg.norm(Z @ transform, axis=1)
    radius = t.isf((1. - level) / 2., df=n - p) * stderr
    cov = (sigma * transform) @ (sigma * transform).T
    for a in (beta, cov, mean - radius, mean + radius):
        if not np.all(np.isfinite(a)):
            raise ValueError("Nonfinite estimate. Rescale data and inspect the design.")
    return MeanFit(x, y, grid, mean, mean - radius, mean + radius, beta, cov,
                   n - p, level, independent_unit.strip())


def plot_mean_fit(ax, fit, *, color="#195984", point_color="#952A47",
                  band_color="#BFD9EC", data_label="Observations", fit_label="Fitted mean"):
    """Show individual draws, fitted mean and pointwise intervals, without a legend."""
    fill = ax.fill_between(fit.grid, fit.lower, fit.upper, color=band_color,
                           edgecolor="none", label=f"{100*fit.level:g}% pointwise mean CI")
    line, = ax.plot(fit.grid, fit.mean, color=color, lw=1.1, label=fit_label)
    points = ax.scatter(fit.x, fit.observations, s=14, color=point_color,
                        linewidth=.38, edgecolor="white", zorder=3, label=data_label)
    return points, line, fill


def linked_zoom(ax, draw, *, bounds, xlim, ylim, connect="above", color="#546577"):
    """Redraw the same artists on a calibrated inset. Set parent limits first.

    Bounds are left, bottom, width and height in parent axes fractions.
    Use a callback that draws from the original arrays without resampling.
    Linear or log axes increase right/up. A parent rectangle marks the actual
    window. Connectors run from the named side to the inset's opposite side.
    """
    if ax.get_xscale() not in ("linear", "log") or ax.get_yscale() not in ("linear", "log"):
        raise ValueError("For custom scales build an inset with the same physical transform.")
    b = _finite(bounds, "inset bounds")
    if b.shape != (4,) or min(b[:2]) < 0 or min(b[2:]) <= 0 or np.any(b[:2]+b[2:] > 1):
        raise ValueError("Place the inset inside the parent axes.")
    if connect not in ("above", "below", "left", "right", None):
        raise ValueError("connect must be above, below, left, right or None.")
    for v, lim in ((xlim, ax.get_xlim()), (ylim, ax.get_ylim())):
        if _ordered(v, "window").size != 2 or v[0] < lim[0] or v[1] > lim[1]:
            raise ValueError("Zoom limits must be inside the parent domain.")
    inset = ax.inset_axes(b)
    draw(inset)
    inset.set_xscale(ax.get_xscale())
    inset.set_yscale(ax.get_yscale())
    inset.set_xlim(*xlim)
    inset.set_ylim(*ylim)
    inset.tick_params(which="both", direction="in", top=True, right=True)
    for spine in inset.spines.values():
        spine.set_visible(True)
        spine.set_color(color)
    x0, x1 = xlim
    y0, y1 = ylim
    ax.add_patch(Rectangle((x0,y0), x1-x0, y1-y0, fc="none", ec=color, lw=.65))
    pairs = {
        "above": [((x0,y1),(0,0)), ((x1,y1),(1,0))],
        "below": [((x0,y0),(0,1)), ((x1,y0),(1,1))],
        "left": [((x0,y0),(1,0)), ((x0,y1),(1,1))],
        "right": [((x1,y0),(0,0)), ((x1,y1),(0,1))],
        None: [],
    }
    for start, stop in pairs[connect]:
        ax.add_artist(ConnectionPatch(start, stop, ax.transData, inset.transAxes,
                                      lw=.65, color=color, zorder=1.6))
    return inset


def phase_grid(ax, x_edges, y_edges, values, *, categories=None,
               cmap="viridis", norm=None, missing_color="#D1D5D8", rasterized=False):
    """Plot a supplied joint grid with explicit physical cell edges, no smoothing.

    values[j,i] corresponds to the jth y cell and ith x cell. Mask holes or
    supply NaN. categories maps numeric codes to (name, color). Without it,
    values are a quantitative field, e.g. the equilibrium order parameter.
    Return (mesh, legend_handles). Use fig.colorbar only for a quantitative field.
    """
    if any(txt.get_gid() == "phase-schematic" for txt in ax.texts):
        raise ValueError("Keep quantitative fields separate from a qualitative sketch.")
    x = _ordered(x_edges, "x_edges")
    y = _ordered(y_edges, "y_edges")
    if np.iscomplexobj(values):
        raise ValueError("Choose a physical real component of the field.")
    a = np.ma.masked_invalid(np.ma.asarray(values, dtype=float))
    if a.shape != (y.size-1, x.size-1) or not a.count():
        raise ValueError("Supply a supported (ny,nx) field with one more edge per axis.")
    handles = []
    if categories is not None:
        if not categories or norm is not None:
            raise ValueError("Use a nonempty categorical codebook with no scalar norm.")
        idx = np.ma.masked_all(a.shape, dtype=int)
        colors = []
        for i, (code, (name, color)) in enumerate(categories.items()):
            idx[np.ma.filled(a == code, False)] = i
            colors.append(color)
            handles.append(Patch(fc=color, label=name))
        if idx.count() != a.count():
            raise ValueError("The field contains an unassigned category.")
        a = idx
        cmap = ListedColormap(colors)
        norm = BoundaryNorm(np.arange(len(colors)+1)-.5, len(colors))
    if np.ma.is_masked(a):
        handles.append(Patch(fc=missing_color, label="Unresolved"))
    from matplotlib import colormaps
    cm = colormaps.get_cmap(cmap).with_extremes(bad=missing_color)
    mesh = ax.pcolormesh(x, y, a, cmap=cm, norm=norm, shading="flat",
                         antialiased=False, rasterized=rasterized)
    return mesh, handles


def analytic_boundary(ax, x, function, **style):
    """Draw a single known relation. Pass disjoint validity intervals separately."""
    if any(txt.get_gid() == "phase-schematic" for txt in ax.texts):
        raise ValueError("Keep quantitative boundaries separate from a qualitative sketch.")
    x = _ordered(x, "boundary coordinates")
    y = _finite(function(x), "boundary values")
    if y.shape != x.shape:
        raise ValueError("Return one boundary value per physical coordinate.")
    return ax.plot(x, y, **style)[0]


def schematic_phase(ax, *, curves, regions, xlabel, ylabel):
    """Separate qualitative phase sketch in normalized positions, without ticks.

    curves contains arrays of (x,y) vertices. regions contains (label,x,y).
    No numeric boundaries, phase classification or inference is made.
    """
    if ax.has_data():
        raise ValueError("Use an empty, separate axes for a qualitative sketch.")
    paths = [_finite(v, "schematic vertices") for v in curves]
    regions = list(regions)
    for path in paths:
        if path.ndim != 2 or path.shape[0] < 2 or path.shape[1] != 2 or np.any((path < 0) | (path > 1)):
            raise ValueError("Use qualitative path vertices within the unit square.")
    for _, x, y in regions:
        if not (0 <= x <= 1 and 0 <= y <= 1):
            raise ValueError("Place phase names inside the qualitative sketch.")
    ax.set(xlim=(0,1), ylim=(0,1), xlabel=xlabel, ylabel=ylabel, xticks=[], yticks=[])
    ax.minorticks_off()
    for path in paths:
        ax.plot(*path.T, color="#244D65", lw=1.05)
    for name, x, y in regions:
        ax.text(x, y, name, ha="center", va="center")
    ax.text(.03, .96, "Schematic", gid="phase-schematic", transform=ax.transAxes, va="top",
            bbox={"facecolor":"white", "edgecolor":"none", "pad":1.0})
    return ax
