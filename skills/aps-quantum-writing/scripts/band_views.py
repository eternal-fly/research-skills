"""Band and reciprocal-plane views for supplied dispersions and projections.

The path stores reciprocal Cartesian arc lengths. Segments stay independent
even when they share a tick. No symmetry labels or branch tracking are inferred.
"""
from typing import NamedTuple
import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.path import Path as MplPath


class KPath(NamedTuple):
    distance: np.ndarray
    sections: tuple
    ticks: np.ndarray
    labels: tuple

    def decorate(self, ax, guides=True):
        """Set a physical-distance axis with labeled symmetry points."""
        ax.set_xticks(self.ticks, self.labels)
        ax.set_xlim(self.ticks[0], self.ticks[-1])
        if guides:
            for x in self.ticks[1:-1]:
                ax.axvline(x, color="#BAC2C7", lw=.6, zorder=0)


def _array(obj):
    if np.iscomplexobj(obj):
        raise ValueError("Supply real energies or probabilities, not complex amplitudes.")
    return np.ma.masked_invalid(np.ma.asarray(obj, dtype=float))


def _coordinates(values):
    q = _array(values)
    if q.count() != q.size:
        raise ValueError("Coordinates must be finite. Mask values rather than coordinates.")
    return q.data


def k_path(segments, labels, *, reciprocal=None):
    """Construct the sampled axis of a segmented reciprocal-space path.

    Each segment has shape (n>=2, dimension). Supply (start, end) label
    pairs, one per segment. Stack all data in the same order including each
    endpoint twice at a join. For reduced coordinates, supply a full-row-rank
    reciprocal matrix whose rows are reciprocal vectors, with any 2pi factor
    already included. Omit the matrix for Cartesian reciprocal coordinates.
    """
    segments, labels = list(segments), list(labels)
    if not segments or len(segments) != len(labels):
        raise ValueError("Supply one label pair for every nonempty segment.")
    basis = None if reciprocal is None else _coordinates(reciprocal)
    if basis is not None and (basis.ndim != 2 or not basis.size
                              or np.linalg.matrix_rank(basis) < basis.shape[0]):
        raise ValueError("Rows of reciprocal must be independent vectors.")
    offset, start, dim = 0., 0, None
    ticks, names, parts, sections = [0.], [], [], []
    previous = None
    for coords, pair in zip(segments, labels):
        k = _coordinates(coords)
        if k.ndim != 2 or len(k) < 2 or not k.shape[1] or dim not in (None, k.shape[1]):
            raise ValueError("Each path segment must be a consistent (n>=2, dimension) array.")
        dim = k.shape[1]
        if basis is not None:
            if basis.shape[0] != dim:
                raise ValueError("Reciprocal basis shape does not match fractional coordinates.")
            k = k @ basis
        if isinstance(pair, str) or len(pair) != 2 or not all(isinstance(t, str) and t.strip() for t in pair):
            raise ValueError("Supply two nonempty symmetry labels per segment.")
        first, last = pair
        if not names:
            names.append(first)
        elif first != names[-1] or not np.array_equal(previous, k[0]):
            names[-1] += " | " + first
        names.append(last)
        steps = np.linalg.norm(np.diff(k, axis=0), axis=1)
        if np.any(steps <= 0) or not np.all(np.isfinite(steps)):
            raise ValueError("Remove duplicate points within a segment.")
        part = offset + np.r_[0., np.cumsum(steps)]
        parts.append(part)
        offset = float(part[-1])
        ticks.append(offset)
        sections.append(slice(start, start+len(k)))
        start += len(k)
        previous = k[-1]
    return KPath(np.concatenate(parts), tuple(sections), np.array(ticks), tuple(names))


def _bands(path, values):
    a = _array(values)
    if a.ndim == 1:
        a = a[:, None]
    if a.ndim != 2 or a.shape[0] != len(path.distance) or not a.shape[1]:
        raise ValueError("Band arrays must be (total path samples, bands), preserving both ends.")
    return a


def _colors(colors, count):
    if isinstance(colors, str):
        return [colors] * count
    if len(colors) != count:
        raise ValueError("Give one color or a color per band.")
    return colors


def plot_bands(ax, path, energies, *, colors="#37434B", lw=1., ls="-", **kwargs):
    """Plot real energies in the supplied order, without lines across jumps or missing nodes."""
    E = _bands(path, energies)
    lines = []
    for j, col in enumerate(_colors(colors, E.shape[1])):
        for s in path.sections:
            lines.extend(ax.plot(path.distance[s], E[s, j], color=col, lw=lw, ls=ls, **kwargs))
    return lines


def plot_fat_bands(ax, path, energies, weights, *, orbital, colors="#23588E",
                   base_pt=.65, extra_pt=3., **kwargs):
    """Use line width = base_pt + extra_pt * probability of a named projection.

    The weight per finite interval is the mean of its two endpoint weights.
    No sample, band or path renormalization is applied. The caller supplies
    a projection on a defined subspace, computed with the correct metric.
    """
    E, P = _bands(path, energies), _bands(path, weights)
    if E.shape != P.shape or not isinstance(orbital, str) or not orbital.strip():
        raise ValueError("Supply equal shapes and the actual orbital or subspace name.")
    if not (np.isfinite([base_pt, extra_pt]).all() and base_pt > 0 and extra_pt > 0):
        raise ValueError("Width baseline and increment must both be finite and positive.")
    pp = P.compressed()
    if np.any((pp < -1e-12) | (pp > 1+1e-12)):
        raise ValueError("Provide physical projection probabilities in [0, 1].")
    prob = P.clip(0., 1.).data
    known = ~(np.ma.getmaskarray(E) | np.ma.getmaskarray(P))
    data = []
    for j, col in enumerate(_colors(colors, E.shape[1])):
        for s in path.sections:
            valid = known[s, j]
            ok = valid[:-1] & valid[1:]
            if not ok.any():
                continue
            xy = np.column_stack((path.distance[s], E.data[s, j]))
            segments = np.stack([xy[:-1], xy[1:]], axis=1)[ok]
            w = prob[s, j]
            width = base_pt + extra_pt * (w[:-1][ok]+w[1:][ok]) / 2
            artist = LineCollection(segments, colors=col, linewidths=width,
                                    capstyle="round", **kwargs)
            artist.set_gid(f"{orbital}-band-{j}-start-{s.start}")
            data.append(ax.add_collection(artist))
    if not data:
        raise ValueError("No adjacent samples have both energy and projection.")
    ax.autoscale_view()
    return data


def contour_segments(contour):
    """Return disjoint vertex arrays for a single isoenergy level."""
    if contour is None:
        return []
    if len(contour.levels) != 1:
        raise ValueError("Use a single contour energy.")
    if not hasattr(contour, "get_paths"):
        return [v for v in contour.allsegs[0] if len(v) > 1]
    # Recent Matplotlib versions store multiple components in one compound
    # path. A list of vertices alone can silently bridge a masked region.
    parts = []
    for path in contour.get_paths():
        starts = ([] if path.codes is None else
                  np.flatnonzero(path.codes == MplPath.MOVETO))
        for v in np.split(path.vertices, starts[1:]):
            if len(v) > 1:
                parts.append(v)
    return parts


def isoenergy_contours(ax, kx, ky, energies, *, level, colors="#23588E",
                       lw=1.25, ls="solid", **kwargs):
    """Plot one isoenergy level on a sampled Cartesian reciprocal plane.

    Energies are (ny, nx[, bands]). kx and ky are strictly increasing Cartesian
    axes in the same units. Masked and nonfinite cells break the contours.
    Return one contour set per band, or None when no level is bracketed.
    """
    x, y, E = _coordinates(kx), _coordinates(ky), _array(energies)
    if any(v.ndim != 1 or v.size < 2 or np.any(np.diff(v) <= 0) for v in (x,y)):
        raise ValueError("Use strictly increasing one-dimensional Cartesian axes.")
    if E.ndim == 2:
        E = E[:, :, None]
    if E.ndim != 3 or E.shape[:2] != (len(y), len(x)) or not E.shape[2]:
        raise ValueError("Need a sampled field of shape (ny, nx[, bands]).")
    if not np.isscalar(level) or np.iscomplexobj(level) or not np.isfinite(level):
        raise ValueError("Choose a single finite real contour energy.")
    result = []
    for j, col in enumerate(_colors(colors, E.shape[2])):
        z = E[..., j]
        if not z.count() or not z.min() < level < z.max():
            result.append(None)
            continue
        cs = ax.contour(x, y, z, levels=[level], colors=[col], linestyles=ls,
                        linewidths=lw, corner_mask=False, **kwargs)
        result.append(cs if contour_segments(cs) else None)
    ax.set_xlim(x[0], x[-1])
    ax.set_ylim(y[0], y[-1])
    ax.set_aspect("equal", adjustable="box")
    return result
