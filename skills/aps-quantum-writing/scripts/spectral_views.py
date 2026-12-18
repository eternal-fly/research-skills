"""Spectrum and scan views. Energy axes use the same units as the supplied poles.

The line kernel has unit area on the real axis. Its width is always the full
width at half maximum, in energy units. No smoothing or rescaling takes place
inside a plotting function. See references/spectral-views.md for examples.
"""

from dataclasses import dataclass

import numpy as np
from scipy.integrate import trapezoid
from scipy.special import ndtr


def _vector(x, name, *, ordered=False):
    if np.iscomplexobj(x) or np.ma.is_masked(x):
        raise ValueError(f"{name} must contain real, unmasked values.")
    v = np.asarray(x, dtype=float)
    if v.ndim != 1 or not v.size or not np.isfinite(v).all():
        raise ValueError(f"{name} must be a nonempty finite vector.")
    if ordered and (v.size < 2 or np.any(np.diff(v) <= 0)):
        raise ValueError(f"{name} needs at least two strictly increasing coordinates.")
    return v


def _poles(centers, weights, signed):
    c = _vector(centers, "centers")
    w = _vector(weights, "weights")
    if c.shape != w.shape:
        raise ValueError("One weight per center is required.")
    if not signed and np.any(w < 0):
        raise ValueError("Use signed=True for a signed quantity.")
    return c, w


@dataclass(frozen=True)
class Spectrum:
    """Separate exact truncation by the energy interval from grid quadrature."""
    density: np.ndarray
    fraction_in_window: np.ndarray  # Fractions of each broadened line.
    total_weight: float            # Integral over the whole real axis.
    window_weight: float           # Exact integral over [energy[0], energy[-1]].
    grid_weight: float             # Trapezoidal approximation on the supplied grid.


def broaden(energy, centers, weights, *, fwhm, kernel="lorentzian", signed=False):
    """Broaden line areas with a Lorentzian or Gaussian; return a Spectrum.

    fwhm may be one positive value or a vector parallel to centers. Poles outside
    the plotted window contribute tails. Do not truncate the pole list first.
    For signed terms inspect the individual fractions before cancellation.
    """
    x = _vector(energy, "energy", ordered=True)
    c, w = _poles(centers, weights, signed)
    if np.iscomplexobj(fwhm) or np.ma.is_masked(fwhm):
        raise ValueError("Specify real finite widths.")
    widths = np.asarray(fwhm, float)
    if widths.ndim == 0:
        widths = np.full(c.size, widths)
    if widths.shape != c.shape or not np.isfinite(widths).all() or np.any(widths <= 0):
        raise ValueError("Specify one positive FWHM or a positive FWHM per line.")
    if kernel == "lorentzian":
        s = widths / 2
        # The difference of angles lies between zero and pi.
        a, b = (x[0] - c) / s, (x[-1] - c) / s
        fraction = np.arctan2(b - a, 1.0 + a * b) / np.pi
    elif kernel == "gaussian":
        s = widths / np.sqrt(8 * np.log(2.0))
        # Work in the smaller tail when both limits lie above a pole.
        a, b = (x[0] - c) / s, (x[-1] - c) / s
        fraction = np.where(a > 0, ndtr(-a) - ndtr(-b), ndtr(b) - ndtr(a))
    else:
        raise ValueError("Choose 'lorentzian' or 'gaussian'.")
    y = np.zeros_like(x)
    # Bound temporary matrix size even for long line lists.
    chunk = max(1, 500_000 // x.size)
    for first in range(0, c.size, chunk):
        q = slice(first, first + chunk)
        z = (x[None, :] - c[q, None]) / s[q, None]
        if kernel == "lorentzian":
            shape = 1.0 / (np.pi * (1.0 + z*z))
        else:
            shape = np.exp(-0.5*z*z) / np.sqrt(2*np.pi)
        y += (w[q] / s[q]) @ shape
    return Spectrum(y, fraction, float(w.sum()), float(w @ fraction),
                    float(trapezoid(y, x)))


def _rows(controls, cut_indices):
    q = _vector(controls, "controls")
    if np.any(np.diff(q) <= 0):
        raise ValueError("Supply a strictly increasing scan. Split reversed or hysteretic branches.")
    idx = np.arange(len(q)) if cut_indices is None else np.asarray(cut_indices)
    if (idx.ndim != 1 or not idx.size or idx.dtype.kind not in "iu"
            or idx[0] < 0 or idx[-1] >= len(q)
            or np.any(idx[1:] <= idx[:-1])):
        raise ValueError("Use strictly increasing indices of sampled control values.")
    return q, idx


def _field(energy, controls, values):
    x = _vector(energy, "energy", ordered=True)
    if np.iscomplexobj(values):
        raise ValueError("Select a real spectral quantity.")
    z = np.ma.masked_invalid(np.ma.asarray(values, dtype=float))
    if z.shape != (len(controls), len(x)) or not z.count():
        raise ValueError("Expected a nonempty field with shape (n_controls, n_energies).")
    return x, z


def _edges(centers, edges, name):
    if len(centers) < 2:
        raise ValueError(f"A {name} map needs at least two coordinates.")
    if edges is not None:
        e = _vector(edges, name + " edges", ordered=True)
        if len(e) != len(centers) + 1 or np.any(centers < e[:-1]) or np.any(centers > e[1:]):
            raise ValueError(f"Check {name} cell boundaries and sample alignment.")
        return e
    # Adjacent sample midpoints, clipped to the evaluated domain.
    return np.r_[centers[0], (centers[:-1] + centers[1:]) / 2, centers[-1]]


def spectral_map(ax, energy, controls, values, *, norm, cmap, cut_indices=(),
                 energy_edges=None, control_edges=None, cut_style=None,
                 rasterized=True):
    """Plot controls horizontally and energy vertically, with exact cut locations.

    Supply a shared Matplotlib Normalize with fixed limits. Set cmap bad/under/over
    colors, draw a key where needed, and represent unsampled rows explicitly.
    An empty index list omits guides. None selects every sampled row.
    Return the QuadMesh and a list of cut guides, suitable for a shared colorbar.
    """
    no_guides = cut_indices is not None and np.shape(cut_indices) == (0,)
    q, idx = _rows(controls, None if no_guides else cut_indices)
    x, field = _field(energy, q, values)
    if (norm is None or norm.vmin is None or norm.vmax is None
            or not np.isfinite([norm.vmin, norm.vmax]).all() or norm.vmin >= norm.vmax):
        raise ValueError("Supply a common norm with fixed finite increasing limits.")
    if not no_guides and np.any(field[idx].count(axis=1) == 0):
        raise ValueError("Selected rows have no sampled values.")
    xe = _edges(x, energy_edges, "energy")
    qe = _edges(q, control_edges, "control")
    mesh = ax.pcolormesh(qe, xe, field.T, norm=norm, cmap=cmap,
                         shading="flat", rasterized=rasterized, antialiased=False)
    style = dict(lw=0.6, color="white", ls=(0, (2, 3)), alpha=0.62)
    style.update(cut_style or {})
    guides = [] if no_guides else [ax.axvline(q[i], **style) for i in idx]
    return mesh, guides


def sticks(ax, centers, weights, *, signed=False, baseline=0.0, **style):
    """Draw discrete line areas. No markers, artificial density or connecting fit."""
    c, w = _poles(centers, weights, signed)
    if not np.isfinite(baseline):
        raise ValueError("Specify a finite baseline.")
    return ax.vlines(c, baseline, baseline + w, **style)


def offset_spectra(ax, energy, controls, values, *, offset, cut_indices=None,
                   side="right", label_fmt="{:g}", line_style=None,
                   baseline_style=None):
    """Stack true samples, with the first selected row at the bottom.

    offset is additive in original intensity units. Labels name the real control
    values even for unequal spacing. Give the control unit, offset and a scale
    bar in the artwork or caption. Return baseline levels and Line2D objects.
    """
    q, idx = _rows(controls, cut_indices)
    x, field = _field(energy, q, values)
    if np.ndim(offset) or not np.isfinite(offset) or offset <= 0:
        raise ValueError("offset must be one positive intensity increment.")
    if side not in ("left", "right"):
        raise ValueError("Tick labels belong on the left or right.")
    if np.any(field[idx].count(axis=1) == 0):
        raise ValueError("Selected rows have no sampled values.")
    labels = [label_fmt.format(q[i]) for i in idx]
    if len(set(labels)) != len(labels):
        raise ValueError("Use label_fmt with enough precision to distinguish controls.")
    levels = np.arange(len(idx)) * float(offset)
    traces = []
    for y, i in zip(levels, idx):
        ax.axhline(y, **{"color": "#a2a9b0", "lw": 0.55, "zorder": 1,
                         **(baseline_style or {})})
        trace, = ax.plot(x, field[i] + y, **{"color": "#182433", "lw": 0.9,
                                            **(line_style or {})})
        traces.append(trace)
    ax.set_yticks(levels, labels)
    ax.yaxis.set_label_position(side)
    ax.tick_params(axis="y", labelleft=side == "left", labelright=side == "right")
    return levels, traces
