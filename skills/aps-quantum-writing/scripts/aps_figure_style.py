"""APS-oriented appearance defaults, not journal-mandated themes.
Use at FINAL physical width; do not shrink a completed figure to fit.
Requires Matplotlib. Data selection, fitting and uncertainty remain caller-owned.
"""
from contextlib import contextmanager
from pathlib import Path
import json
import matplotlib as mpl
from matplotlib.backends.backend_agg import RendererAgg
from matplotlib.layout_engine import ConstrainedLayoutEngine
from cycler import cycler
import numpy as np

# Same accessible categorical identity across all journal profiles.
COLORS = ('#0072B2', '#D55E00', '#009E73', '#CC79A7', '#222222')
MARKERS = ('o', 's', '^', 'D', 'v')
LINESTYLES = ('-', '--', '-.', ':', '-')


def schematic_palette(name='floquet'):
    """Read the named schematic's role colors independently of Matplotlib's data cycle."""
    path = Path(__file__).resolve().parents[1] / 'assets' / 'schematic-palettes.json'
    with path.open(encoding='utf-8') as source:
        catalog = json.load(source)
    if name == 'floquet':
        return catalog['floquet']
    for study in catalog['studies']:
        if study['key'] == name:
            return study['colors']
    raise KeyError(f'Unknown schematic palette: {name}')


def data_palette(name='aps-cycle'):
    """Return the named data palette, including scale type and ordered stops when applicable."""
    path = Path(__file__).resolve().parents[1] / 'assets' / 'data-palettes.json'
    with path.open(encoding='utf-8') as source:
        return json.load(source)['palettes'][name]


def data_colormap(name):
    """Return a local scalar colormap. Preserve native Matplotlib defaults for original scales."""
    spec = data_palette(name)
    if 'matplotlib_cmap' in spec:
        cmap = mpl.colormaps[spec['matplotlib_cmap']].copy()
    elif 'stops' in spec:
        cmap = mpl.colors.LinearSegmentedColormap.from_list(name, spec['stops'], N=257)
    else:
        raise ValueError(f'{name} supplies named mark colors; select them with data_palette().')
    missing = spec['colors'].get('missing', spec['colors'].get('undefined'))
    if missing:
        cmap.set_bad(missing)
    return cmap


PROFILES = {
    'prl': {'width_mm': 85, 'height_mm': 105},
    'pra': {'width_mm': 85, 'height_mm': 68},
    'prb': {'width_mm': 178, 'height_mm': 76},
    'prx-quantum': {'width_mm': 178, 'height_mm': 125},
}
# Width 85 mm follows APS single-column guidance. 178 mm is a configurable
# working double-column canvas, NOT a universal APS requirement.
RC = {
    'font.family': 'DejaVu Sans', 'font.size': 9,
    'mathtext.fontset': 'dejavusans', 'text.usetex': False,
    'axes.labelsize': 9, 'axes.titlesize': 9, 'axes.linewidth': .7,
    'axes.spines.left': True, 'axes.spines.right': True,
    'axes.spines.bottom': True, 'axes.spines.top': True,
    'axes.prop_cycle': cycler(color=COLORS),
    'axes.grid': False, 'axes.formatter.use_mathtext': True,
    'xtick.labelsize': 9, 'ytick.labelsize': 9,
    'xtick.direction': 'in', 'ytick.direction': 'in',
    'xtick.major.size': 3, 'ytick.major.size': 3,
    'xtick.major.width': .7, 'ytick.major.width': .7,
    'xtick.minor.size': 1.6, 'ytick.minor.size': 1.6,
    'xtick.minor.width': .6, 'ytick.minor.width': .6,
    'lines.linewidth': 1.1, 'lines.markersize': 4,
    'lines.markeredgewidth': .7, 'errorbar.capsize': 2,
    'legend.fontsize': 9, 'legend.frameon': False,
    'legend.handlelength': 1.7, 'legend.borderpad': .2,
    'figure.facecolor': 'white', 'axes.facecolor': 'white',
    'savefig.facecolor': 'white', 'savefig.transparent': False,
    'pdf.fonttype': 42, 'ps.fonttype': 42, 'svg.fonttype': 'none',
    'figure.dpi': 150, 'savefig.dpi': 600,
}

@contextmanager
def style():
    """Temporary rcParams; importing this module does not change global style."""
    with mpl.rc_context(RC):
        yield


def size(journal, width_mm=None, height_mm=None):
    p = PROFILES[journal]
    return ((width_mm if width_mm is not None else p['width_mm']) / 25.4,
            (height_mm if height_mm is not None else p['height_mm']) / 25.4)


def panel(ax, letter):
    """Place panel label inside reserved upper-left whitespace; check overlap."""
    return ax.text(.025, .97, f'({letter})', transform=ax.transAxes,
                   va='top', ha='left', fontsize=9, fontweight='bold')


def _legend_space(ax, legend, renderer, width, height):
    """Find lower-left pixel positions whose entire padded rectangle is empty."""
    fig = ax.figure.canvas.figure
    # Paint the final artwork onto transparency. Even white data marks, shaded
    # intervals and the interiors of raster images then register as occupied.
    backgrounds = [fig.patch, ax.patch, legend]
    for other in fig.axes:
        if other is not ax and other.bbox.bounds == ax.bbox.bounds:
            backgrounds.append(other.patch)
    hidden = [(artist, artist.get_visible()) for artist in backgrounds]
    try:
        for artist, _ in hidden:
            artist.set_visible(False)
        fig.draw(renderer)
    finally:
        for artist, visible in hidden:
            artist.set_visible(visible)
    ink = np.asarray(renderer.buffer_rgba())[::-1, :, 3] != 0
    # Reserve adjacent panels and insets even when their face is transparent.
    for other in [*fig.axes, *ax.child_axes]:
        if not other.axison or not other.get_visible() or other.bbox.bounds == ax.bbox.bounds:
            continue
        x0, y0 = np.maximum(0, np.floor(other.bbox.p0).astype(int))
        x1, y1 = np.maximum(0, np.ceil(other.bbox.p1).astype(int))
        ink[y0:y1, x0:x1] = True
    if width > ink.shape[1] or height > ink.shape[0]:
        return np.array([], dtype=int), np.array([], dtype=int)
    # A summed-area table examines every possible position, including gaps
    # away from the standard legend corners, without redrawing for each one.
    sums = np.pad(ink, ((1, 0), (1, 0))).cumsum(0, dtype=np.int32).cumsum(1, dtype=np.int32)
    covered = sums[height:, width:] - sums[:-height, width:] - sums[height:, :-width] + sums[:-height, :-width]
    rows, columns = np.nonzero(covered == 0)
    return columns, rows


def _place_legend(ax, legend, preferred):
    fig = ax.figure.canvas.figure
    fig.draw_without_rendering()
    renderer = RendererAgg(fig.bbox.width, fig.bbox.height, fig.dpi)
    extent = legend.get_window_extent(renderer)
    pad = int(np.ceil(renderer.points_to_pixels(2)))
    width, height = np.ceil(extent.size).astype(int) + 2 * pad
    x, y = _legend_space(ax, legend, renderer, width, height)
    box = ax.bbox
    inside = (x >= box.x0) & (y >= box.y0) & (x + width <= box.x1) & (y + height <= box.y1)
    if inside.any():
        x, y = x[inside], y[inside]
        target = box.p0 + np.asarray(preferred) * (box.size - [width, height])
        transform = ax.transAxes
    else:
        tight = ax.get_tightbbox(renderer, bbox_extra_artists=[])
        outside = (x + width <= tight.x0) | (x >= tight.x1) | (y + height <= tight.y0) | (y >= tight.y1)
        if not outside.any():
            return False
        x, y = x[outside], y[outside]
        target = box.p0 + (box.size - [width, height]) / 2
        transform = fig.transFigure
    nearest = np.argmin((x - target[0])**2 + (y - target[1])**2)
    anchor = transform.inverted().transform([x[nearest] + pad, y[nearest] + pad])
    legend.set_bbox_to_anchor(anchor, transform=transform)
    return True


def _reserve_legend_row(ax, legend):
    """Make a row on an ordinary single-subplot canvas and return its undo action."""
    fig = ax.figure.canvas.figure
    if len(fig.axes) != 1 or ax.get_subplotspec() is None or ax.get_adjustable() == 'datalim':
        return None
    renderer = RendererAgg(fig.bbox.width, fig.bbox.height, fig.dpi)
    row = (legend.get_window_extent(renderer).height + renderer.points_to_pixels(8)) / fig.bbox.height
    if row >= ax.get_position().height:
        return None
    engine = fig.get_layout_engine()
    if isinstance(engine, ConstrainedLayoutEngine):
        rect = engine.get()['rect']
        x, y, width, height = rect
        engine.set(rect=(x, y, width, height - row))
        return lambda: engine.set(rect=rect)
    if engine is None:
        top = fig.subplotpars.top
        fig.subplots_adjust(top=top - row)
        return lambda: fig.subplots_adjust(top=top)
    return None


def data_legend(ax, *, preferred=(1, 1), **kwargs):
    """Place a frameless key inside first, after all artists and layout.

    preferred is a point in axes fractions, e.g. (1, 0) for lower right.
    If all interior positions are occupied, use clear space on the same canvas.
    A single subplot can reserve a row. For a fixed or multipanel layout with
    no room left, allocate a gutter and retry. Ordinary legend options such as
    handles, labels, ncols and fontsize pass through.
    """
    previous = ax.get_legend()
    legend = ax.legend(loc='lower left', bbox_to_anchor=(0, 0), borderaxespad=0,
                       frameon=False, **kwargs)
    legend.set_in_layout(False)
    undo = None
    try:
        if _place_legend(ax, legend, preferred):
            return legend
        undo = _reserve_legend_row(ax, legend)
        if undo is not None and _place_legend(ax, legend, preferred):
            return legend
        raise ValueError('Reserve an exterior legend row or gutter at final size and call data_legend again.')
    except Exception:
        if undo is not None:
            undo()
        legend.remove()
        ax.legend_ = previous
        raise


def export(fig, stem, formats=('pdf', 'png'), dpi=600):
    """Preserve physical canvas. No bbox_inches='tight' (would change width).
    PDF: embedded TrueType text + vector paths; artist rasterization is explicit.
    PNG: entire figure raster. EPS optionally supported for opaque artwork;
    transparency must be resolved deliberately before EPS export.
    """
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    for ext in formats:
        fig.savefig(stem.with_suffix('.' + ext), dpi=dpi, bbox_inches=None)
