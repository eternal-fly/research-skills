"""APS-oriented appearance defaults, not journal-mandated themes.
Use at FINAL physical width; do not shrink a completed figure to fit.
Requires Matplotlib. Data selection, fitting and uncertainty remain caller-owned.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from pathlib import Path
import json
import matplotlib as mpl
from matplotlib.backends.backend_agg import RendererAgg
from matplotlib.layout_engine import ConstrainedLayoutEngine
from cycler import cycler
import numpy as np

# Compatibility colors for historical figures. For a new study pass task and roles.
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
        cmap = cmap.with_extremes(bad=missing)
    return cmap


PROFILES = {
    name: {'width_mm': 85, 'height_mm': 68}
    for name in ('prl','pra','prb','prx-quantum','prxquantum','prresearch','prx','prapplied')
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
    'xtick.labelsize': 8.25, 'ytick.labelsize': 8.25,
    # Inward ticks do not contribute any space outside the frame.
    'xtick.major.pad': 7, 'ytick.major.pad': 4, 'axes.labelpad': 3,
    'xtick.minor.pad': 7, 'ytick.minor.pad': 4,
    'xtick.direction': 'in', 'ytick.direction': 'in',
    'xtick.major.size': 3, 'ytick.major.size': 3,
    'xtick.major.width': .7, 'ytick.major.width': .7,
    'xtick.minor.size': 1.6, 'ytick.minor.size': 1.6,
    'xtick.minor.width': .6, 'ytick.minor.width': .6,
    'lines.linewidth': 1.1, 'lines.markersize': 4,
    'lines.markeredgewidth': .7, 'errorbar.capsize': 2,
    'legend.fontsize': 8.25, 'legend.frameon': False,
    'legend.labelspacing': .32, 'legend.handletextpad': .55,
    'legend.handlelength': 1.5, 'legend.borderpad': .2,
    'figure.facecolor': 'white', 'axes.facecolor': 'white',
    'savefig.facecolor': 'white', 'savefig.transparent': False,
    'pdf.fonttype': 42, 'ps.fonttype': 42, 'svg.fonttype': 'none',
    'figure.dpi': 150, 'savefig.dpi': 600,
}

# Typography and frame only. The audience, quantity and sampling still determine
# panel geometry, palette, marks and whether a particular axis needs minor ticks.
CLASSIC_RC = {
    'font.family': 'DejaVu Serif', 'mathtext.fontset': 'dejavuserif',
    'axes.linewidth': .6, 'lines.marker': 'None',
    'xtick.labelbottom': True, 'xtick.labeltop': False,
    'ytick.labelleft': True, 'ytick.labelright': False,
    'xtick.minor.visible': True, 'ytick.minor.visible': True,
    'xtick.major.width': .6, 'ytick.major.width': .6,
    'xtick.minor.width': .55, 'ytick.minor.width': .55,
    **{f'{axis}tick.{level}{side}': True
       for axis, sides in [('x', ('bottom', 'top')), ('y', ('left', 'right'))]
       for side in sides for level in ('', 'major.', 'minor.')},
}


_paper_active = ContextVar("aps_paper_active", default=False)

# Private defaults for new manuscript plots. Legacy callers retain their style.
PAPER_RC = {
    **CLASSIC_RC,
    'font.family': 'STIXGeneral', 'mathtext.fontset': 'stix',
    'font.size': 9.6, 'axes.labelsize': 9.95, 'axes.titlesize': 9.95,
    'xtick.labelsize': 9.25, 'ytick.labelsize': 9.25, 'legend.fontsize': 9.25,
    'legend.handlelength': 1.95, 'legend.handletextpad': .45,
    'legend.columnspacing': 1.05, 'legend.numpoints': 1, 'legend.markerscale': 1.,
    'legend.frameon': False, 'legend.labelspacing': .32,
    'xtick.major.pad': 7.0, 'ytick.major.pad': 3.8, 'axes.labelpad': 2.3,
    'xtick.minor.pad': 7.0, 'ytick.minor.pad': 3.8,
    'axes.linewidth': .66, 'lines.linewidth': 1.12, 'lines.markersize': 3.85,
    'lines.markerfacecolor': 'auto', 'markers.fillstyle': 'full',
    'scatter.marker': 'o', 'lines.solid_capstyle': 'round',
    'axes.edgecolor': '#101720', 'text.color': '#101720',
    'xtick.color': '#101720', 'ytick.color': '#101720', 'axes.labelcolor': '#101720',
    'axes.prop_cycle': cycler(color=['#172937', '#146D70', '#9D452C', '#69538F']),
}


@contextmanager
def style(*, task=None, palette=None, roles=None, marks="line", preset="legacy",
          font_family=None, mathtext_fontset=None, usetex=False, rc=None):
    """Pass the yielded role styles to ax.plot across panels.

    Use preset="paper" for new work at final size (STIX and fine full frames).
    For semantic pairs choose the palette according to the physical identities.
    Named line palettes support marks="line", "samples" or "points".
    Empty arguments replay v1.5. preset="classic" selects matching serif
    text and math with inward major and minor ticks on all four sides.
    font_family and mathtext_fontset take Matplotlib rc values. usetex=True
    uses the caller's local TeX setup instead of MathText. Keep the context
    active through drawing and export. preset="native" preserves the current
    Matplotlib style. The optional rc mapping overrides any preset locally,
    including axes.prop_cycle for an arbitrary palette. Use ordinary plot
    arguments without named roles for unrestricted styling.
    """
    config, keys = ({} if preset == "native" else dict(RC)), None
    if preset == "paper":
        config.update(PAPER_RC)
    elif preset == "classic":
        config.update(CLASSIC_RC)
    elif preset not in ("legacy", "native"):
        raise ValueError("Choose preset='paper', 'legacy', 'classic' or 'native'")
    if not isinstance(usetex, bool):
        raise ValueError("usetex must be True or False")
    if usetex:
        config["text.usetex"] = True
        config["font.family"] = "serif" if preset in ("classic", "paper") else "sans-serif"
    if font_family is not None:
        config["font.family"] = font_family
    if mathtext_fontset is not None:
        config["mathtext.fontset"] = mathtext_fontset
    if task is not None or palette is not None or roles is not None or marks != "line":
        if __package__:
            from . import figure_theme as ft
        else:
            import figure_theme as ft
        if task is None or not roles or isinstance(roles, str):
            raise ValueError("Specify a mark task and the complete study role list")
        names = ft.options(task, len(roles))
        if palette is None:
            palette = names[0]
        if palette not in names:
            raise ValueError(f"Choose one of {names} for {task}")
        keys = ft.registry(palette, roles, marks=marks)
        if palette in ft.LINES:
            config["axes.prop_cycle"] = cycler(color=[s["color"] for s in keys.values()],
                                               linestyle=[s["linestyle"] for s in keys.values()])
            config["lines.marker"] = next(iter(keys.values()))["marker"]
    if rc is not None:
        config.update(rc)
    with mpl.rc_context(config):
        token = _paper_active.set(preset == "paper")
        try:
            yield keys
        finally:
            _paper_active.reset(token)


def size(journal, width_mm=None, height_mm=None):
    """Return inches. With no dimensions this replays the legacy narrow canvas."""
    p = PROFILES[journal]
    if any(v is not None and (not isinstance(v, (int, float)) or isinstance(v, bool)
                              or not np.isfinite(v) or v <= 0) for v in (width_mm, height_mm)):
        raise ValueError("Provide finite positive physical dimensions in mm")
    return ((width_mm if width_mm is not None else p['width_mm']) / 25.4,
            (height_mm if height_mm is not None else p['height_mm']) / 25.4)


def width_trials(journal, *, column_mm, text_mm, stack_height_mm, wide_height_mm):
    """Two independent trial canvases in inches, without grading either width.

    Call the drawing routine for each arrangement rather than resizing a bitmap.
    Use measured template widths and panel-specific height estimates.
    """
    narrow = size(journal, column_mm, stack_height_mm)
    wide = size(journal, text_mm, wide_height_mm)
    if any(v is None for v in (column_mm,text_mm,stack_height_mm,wide_height_mm)) or text_mm <= column_mm:
        raise ValueError("Give explicit dimensions with text width larger than column width.")
    return {"single": narrow, "double": wide}


def panel(ax, letter, *, x=.025, y=.97, **kwargs):
    """Place panel label inside reserved upper-left whitespace; check overlap."""
    options = dict(va='top', ha='left', fontsize=8.5, fontweight='bold')
    if _paper_active.get():
        options.update(fontsize=9.45, fontfamily='DejaVu Sans')
    options.update(kwargs)
    return ax.text(x, y, f'({letter})', transform=ax.transAxes, **options)


def _legend_space(ax, legend, renderer, width, height):
    """Find lower-left pixel positions whose entire padded rectangle is empty."""
    fig = ax.figure.canvas.figure
    # Paint the final artwork onto transparency. Even white data marks, shaded
    # intervals and the interiors of raster images then register as occupied.
    # A native inset belongs to its parent's draw tree. A parent background
    # would otherwise mark the entire inset as occupied. Keep actual strokes
    # behind it in the mask, including those under a transparent inset.
    ancestors = [other for root in fig.axes for other in _data_frames(root)
                 if other is not ax and ax in _data_frames(other)]
    backgrounds = [fig.patch, ax.patch, legend, *(a.patch for a in ancestors)]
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
    for other in (a for root in fig.axes for a in _data_frames(root)):
        if other in ancestors or other.bbox.bounds == ax.bbox.bounds:
            continue
        x0, y0 = np.maximum(0, np.floor(other.bbox.p0).astype(int))
        x1, y1 = np.maximum(0, np.ceil(other.bbox.p1).astype(int))
        ink[y0:y1, x0:x1] = True
    if ancestors:
        # Only the inset interior is free to host its own key. Do not appropriate
        # the neighbouring parts of the parent for an exterior inset legend.
        x0, y0 = np.maximum(0, np.ceil(ax.bbox.p0).astype(int))
        x1, y1 = np.maximum(0, np.floor(ax.bbox.p1).astype(int))
        ink[:y0, :] = ink[y1:, :] = True
        ink[:, :x0] = ink[:, x1:] = True
    if width > ink.shape[1] or height > ink.shape[0]:
        return np.array([], dtype=int), np.array([], dtype=int)
    # A summed-area table examines every possible position, including gaps
    # away from the standard legend corners, without redrawing for each one.
    sums = np.pad(ink, ((1, 0), (1, 0))).cumsum(0, dtype=np.int32).cumsum(1, dtype=np.int32)
    covered = sums[height:, width:] - sums[:-height, width:] - sums[height:, :-width] + sums[:-height, :-width]
    rows, columns = np.nonzero(covered == 0)
    return columns, rows


def _place_legend(ax, legend, preferred, *, inside_only=False):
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
    elif inside_only:
        return False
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


def data_legend(ax, *, preferred=(1, 1), inside_only=False, **kwargs):
    """Place a frameless key inside first, after all artists and layout.

    preferred is a point in axes fractions, e.g. (1, 0) for lower right.
    If all interior positions are occupied, use clear space on the same canvas.
    Native inset axes search their own interior only. If crowded, use a shared key.
    A single subplot can reserve a row. For a fixed or multipanel layout with
    no room left, allocate a gutter and retry. Ordinary legend options such as
    handles, labels, ncols and fontsize pass through. Explicit loc or
    bbox_to_anchor uses Matplotlib placement without an automatic search.

    With the paper preset or ncols='auto', try a stack and then wider keys
    before using exterior space. An explicit column count takes priority.
    inside_only=True never reallocates axes
    or puts a key outside. It raises ValueError when no internal key fits.
    The two options apply only to automatic placement.
    """
    auto = kwargs.get('ncols') == 'auto'
    if any(k in kwargs for k in ('loc', 'bbox_to_anchor', 'bbox_transform')):
        if auto or inside_only:
            raise ValueError("Use automatic placement or supply an explicit anchor, not both.")
        return ax.legend(**kwargs)
    if _paper_active.get() and 'ncol' not in kwargs and 'ncols' not in kwargs:
        auto = True
    if auto:
        if 'ncol' in kwargs:
            raise ValueError("Use either ncols='auto' or an explicit ncol.")
        # A supplied iterator must give the same artists on every attempt.
        for k in ('handles', 'labels'):
            if kwargs.get(k) is not None:
                kwargs[k] = list(kwargs[k])
        kwargs['ncols'] = 1
    previous = ax.get_legend()
    kwargs.setdefault('frameon', False)
    kwargs.setdefault('borderaxespad', 0)

    def make_key(options):
        key = ax.legend(loc='lower left', bbox_to_anchor=(0, 0), **options)
        key.set_in_layout(False)
        return key

    legend = make_key(kwargs)
    undo = None
    try:
        if _place_legend(ax, legend, preferred, inside_only=auto or inside_only):
            return legend
        if auto:
            # Test different layouts using unchanged handles and printed type.
            count = len(legend.get_texts())
            for n in range(2, count + 1):
                legend = make_key(dict(kwargs, ncols=n))
                if _place_legend(ax, legend, preferred, inside_only=True):
                    return legend
        if inside_only:
            raise ValueError('No clear space inside the frame. Use a shared key or reflow the panel.')
        if auto:
            legend = make_key(kwargs)
            if _place_legend(ax, legend, preferred):
                return legend
        if ax not in ax.figure.axes:
            raise ValueError('Enlarge the inset or use a shared legend outside it.')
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


def _data_frames(ax):
    """Group visible child axes with their parent, including nested insets."""
    if ax.get_visible():
        if ax.axison:
            yield ax
        for child in ax.child_axes:
            yield from _data_frames(child)


def _tick_review(axes, renderer, pt_per_pixel, record_label=None):
    """Check rendered tick boxes at print scale, including shared corners."""
    labels, issues = [], {}

    def check(flag, gap, where):
        if flag not in issues or gap < issues[flag]['gap_pt']:
            issues[flag] = dict(gap_pt=round(float(gap), 2), where=where)

    for i, ax in enumerate(axes):
        if ax.name != 'rectilinear' or not ax.get_visible() or not ax.axison:
            continue
        for axis, sides in ((ax.xaxis, ('bottom', 'top')), (ax.yaxis, ('left', 'right'))):
            if not axis.get_visible():
                continue
            lo, hi = sorted(axis.get_view_interval())
            tol = (hi - lo) * 1e-10
            for side, attr in zip(sides, ('label1', 'label2')):
                spine = ax.spines.get(side)
                # Spines may be offset from the axes rectangle.
                frame = None
                if spine is not None and spine.get_visible() and ax.get_frame_on():
                    frame = spine.get_path().get_extents(spine.get_transform())
                elif getattr(ax, '_colorbar', None) is not None:
                    frame = ax.bbox
                for tick in [*axis.get_major_ticks(), *axis.get_minor_ticks()]:
                    label = getattr(tick, attr)
                    if not (tick.get_visible() and label.get_visible() and label.get_text().strip()
                            and lo - tol <= tick.get_loc() <= hi + tol):
                        continue
                    box = label.get_window_extent(renderer)
                    if not np.isfinite(box.extents).all():
                        continue
                    if record_label is not None:
                        record_label(ax, label, box)
                    tag = f'axes[{i}] {side} {label.get_text()}'
                    labels.append((box, tag))
                    if frame is not None:
                        gap = {'bottom': frame.y0 - box.y1, 'top': box.y0 - frame.y1,
                               'left': frame.x0 - box.x1, 'right': box.x0 - frame.x1}[side]
                        if gap * pt_per_pixel < 3 - 1e-6:
                            check('tick_frame', gap * pt_per_pixel, tag)

    # Compare nearby boxes across directions, distinct panels and colorbars.
    active = []
    for box, tag in sorted(labels, key=lambda entry: entry[0].x0):
        active = [(b, t) for b, t in active if (box.x0 - b.x1) * pt_per_pixel < 1]
        for b, other in active:
            gap = max(box.x0 - b.x1, b.x0 - box.x1, box.y0 - b.y1, b.y0 - box.y1)
            if gap * pt_per_pixel < 1:
                check('tick_overlap', gap * pt_per_pixel, (other, tag))
        active.append((box, tag))
    return issues


def _inset_line_overlap(axes, boxes):
    """Screen native inset frames and tick labels against parent line strokes."""
    from matplotlib.transforms import Bbox

    for ax in axes:
        regions = [Bbox.intersection(ax.bbox, box) for inset in ax.child_axes
                   for box in boxes.get(inset, ())]
        regions = [r for r in regions if r is not None]
        if not regions:
            continue
        for line in ax.lines:
            if (not line.get_visible() or line.get_linewidth() <= 0
                    or line.get_linestyle() == 'None' or line.get_alpha() == 0):
                continue
            path = line.get_transform().transform_path(line.get_path())
            half_width = ax.figure.dpi * line.get_linewidth() / 144
            if any(path.intersects_bbox(r.padded(half_width), filled=False) for r in regions):
                return True
    return False


def _label_conflicts(axes, renderer, pt_per_pixel):
    """Flag text over visible traces or point symbols after drawing.

    The area of an annotation's text excludes its arrow. Check custom marks,
    filled regions, legend content and dash gaps visually. Explicit marker
    subsampling falls back to the stroke check rather than guessing its indices.
    """
    from matplotlib.collections import PathCollection
    from matplotlib.text import Text
    from matplotlib.transforms import Bbox

    def hits(points, box, pad):
        if not len(points):
            return False
        x, y = np.ma.filled(points, np.nan).T
        return bool(np.any((x >= box.x0-pad) & (x <= box.x1+pad) &
                           (y >= box.y0-pad) & (y <= box.y1+pad)))

    def visible(artist):
        return artist.get_visible() and artist.get_alpha() != 0

    out = []
    for i, ax in enumerate(axes):
        for t in ax.texts:
            if not visible(t) or not t.get_text().strip():
                continue
            text_box = Text.get_window_extent(t, renderer)
            box = Bbox.intersection(ax.bbox, text_box.padded(.45 / pt_per_pixel))
            if box is None or not np.isfinite(box.extents).all():
                continue
            for line in ax.lines:
                if not visible(line):
                    continue
                path = line.get_transform().transform_path(line.get_path())
                stroke = (line.get_linestyle() != "None" and line.get_linewidth() > 0
                          and path.intersects_bbox(box.padded(.5*line.get_linewidth()/pt_per_pixel),
                                                   filled=False))
                marks = (line.get_marker() not in (None, 'None', '', ' ')
                         and line.get_markevery() is None and line.get_markersize() > 0
                         and hits(path.vertices, box, .5*line.get_markersize()/pt_per_pixel))
                if stroke or marks:
                    out.append(dict(axes=i, text=t.get_text(), kind='line' if stroke else 'marker'))
                    break
            else:
                for artist in ax.collections:
                    if not isinstance(artist, PathCollection) or not visible(artist):
                        continue
                    sizes = artist.get_sizes()
                    xy = artist.get_offset_transform().transform(artist.get_offsets())
                    if len(sizes) and len(sizes) in (1, len(xy)) and hits(
                            xy, box, .5*np.sqrt(np.maximum(0, sizes))/pt_per_pixel):
                        out.append(dict(axes=i, text=t.get_text(), kind='scatter'))
                        break
    return out


def layout_report(fig, *, target_width_mm=None, check_labels=None):
    """Measure the final data layout without cropping or rescaling the artwork.

    Flags are review prompts for ordinary data plots. The printed point-size
    range is not a measurement of glyph outlines. Check math and insets visually.
    Inside the paper preset, check text against plotted paths and sampled marks.
    Pass check_labels=True to request this check with an existing external style.
    """
    from matplotlib.transforms import Bbox

    fig.canvas.draw()
    width, height = fig.get_size_inches() * 25.4
    scale = 1. if target_width_mm is None else float(target_width_mm) / width
    if not np.isfinite(scale) or scale <= 0:
        raise ValueError("Expected a finite, positive insertion width")
    mm = scale * 25.4 / fig.dpi
    renderer = fig.canvas.get_renderer() if hasattr(fig.canvas, 'get_renderer') else RendererAgg(
        fig.bbox.width, fig.bbox.height, fig.dpi)
    flags, sizes, boxes, panels = set(), [], [], []

    import re

    def visible_text(t):
        if t.get_visible() and t.get_text().strip():
            size = t.get_fontsize() * scale
            sizes.append(size)
            # A standalone indexed symbol may need a larger base to keep
            # numeric scripts legible. Long titles never inherit that allowance.
            indexed = re.fullmatch(r'\$[A-Za-z]_(?:\d|\{\d+\})\$', t.get_text().strip())
            if size > (11.5 if indexed else 10.5):
                flags.add('large_text')

    def include(artist, group):
        if artist is not None and artist.get_visible():
            rect = artist.get_window_extent(renderer)
            if rect.width > 0 and rect.height > 0 and np.isfinite(rect.extents).all():
                group.append(rect)

    def measure_frame(ax, parts):
        tick_axes.append(ax)
        parts.append(ax.bbox)
        box = ax.get_tightbbox(renderer)
        if box is not None:
            parts.append(box)
        leg = ax.get_legend()
        include(leg, parts)  # data_legend deliberately opts out of constrained layout
        if leg is not None and leg.get_visible():
            for t in [leg.get_title(), *leg.get_texts()]:
                visible_text(t)
        for axis in (ax.xaxis, ax.yaxis):
            if axis.get_visible():
                visible_text(axis.label)
                visible_text(axis.offsetText)
                # Rectilinear labels are measured below, after excluding
                # ticks outside the actual view (common on zoomed spectra).
                if ax.name != 'rectilinear':
                    for t in axis.get_ticklabels(which='both'):
                        visible_text(t)
        for t in [ax.title, *ax.texts]:
            visible_text(t)

    panel_area = 0.
    tick_axes = []
    for ax in fig.axes:
        parts = []
        for frame in _data_frames(ax):
            measure_frame(frame, parts)
        if not parts:
            continue
        tight = Bbox.union(parts)
        boxes.append(tight)
        if not ax.axison:
            continue  # A schematic can contain a quantitative inset.
        # A scale occupies real gutter space but is not another data frame.
        is_scale = ax.get_label() == '<colorbar>' or getattr(ax, '_colorbar', None) is not None
        panels.append((ax.bbox, tight, is_scale))
        if not is_scale:
            panel_area += np.prod(ax.bbox.size)
    for artist in [*fig.texts, *fig.legends]:
        include(artist, boxes)
        if artist.get_visible():
            if artist in fig.texts:
                visible_text(artist)
            else:
                for t in [artist.get_title(), *artist.get_texts()]:
                    visible_text(t)

    # Use the full decorated bounds, not a count of white pixels inside the data.
    rect = Bbox.union(boxes) if boxes else fig.bbox
    margins = np.array([rect.x0, fig.bbox.x1 - rect.x1, rect.y0, fig.bbox.y1 - rect.y1]) * mm
    limit = np.maximum(5., np.array([width, width, height, height]) * scale * .065)
    if min(margins) < -.05:
        flags.add('clipped')
    if (margins > limit).any():
        flags.add('outer_space')
    inset_boxes = {child: [child.bbox] for ax in tick_axes for child in ax.child_axes
                   if child.get_visible() and child.axison and min(child.bbox.size) > 1}

    def record_label(ax, label, box):
        visible_text(label)
        if ax in inset_boxes:
            inset_boxes[ax].append(box)

    tick_issues = _tick_review(tick_axes, renderer, 72 * scale / fig.dpi, record_label)
    flags.update(tick_issues)
    extra = {}
    if check_labels is None:
        check_labels = _paper_active.get()
    if check_labels:
        conflicts = _label_conflicts(tick_axes, renderer, 72 * scale / fig.dpi)
        extra["label_conflicts"] = conflicts
        if conflicts:
            flags.add("label_on_data")
    if inset_boxes and _inset_line_overlap(tick_axes, inset_boxes):
        flags.add('inset_line_overlap')
    if sizes and min(sizes) < 8:
        flags.add('small_text')

    # In each row / column, measure the nearest neighbour with substantial overlap
    # on the other axis. Count the clearance left after ticks and titles.
    gaps, panel_gaps = [], []
    for frame, decorated, is_scale in panels:
        for dim in (0, 1):
            other = 1 - dim
            near = []
            for candidate, bounds, other_scale in panels:
                span = min(frame.p1[other], candidate.p1[other]) - max(frame.p0[other], candidate.p0[other])
                if span < .5 * min(frame.size[other], candidate.size[other]):
                    continue
                if candidate.p0[dim] >= frame.p1[dim] - .01:
                    near.append((candidate.p0[dim], bounds.p0[dim] - decorated.p1[dim],
                                 is_scale and other_scale))
            if near:
                _, distance, between_scales = min(near)
                # Two short scales can sit far apart above adjacent plots.
                # Their clearance still matters for collisions and tick labels.
                gaps.append(distance * mm)
                if not between_scales:
                    panel_gaps.append(distance * mm)
    if panel_gaps and max(panel_gaps) > 7:
        flags.add('panel_gap')
    if gaps and min(gaps) < -.1:
        flags.add('panel_overlap')
    return dict(width_mm=float(width * scale), height_mm=float(height * scale),
                tick_issues=tick_issues, **extra,
                margins_mm={k: round(float(v), 2) for k, v in zip(('left','right','bottom','top'), margins)},
                text_range_pt=[round(float(v), 2) for v in (min(sizes), max(sizes))] if sizes else [],
                axes_area_fraction=round(float(panel_area / np.prod(fig.bbox.size)), 4),
                gaps_mm=[round(float(x), 2) for x in gaps], flags=sorted(flags))


def export(fig, stem, formats=('pdf', 'png'), dpi=600, *, review=True, target_width_mm=None):
    """Preserve physical canvas. No bbox_inches='tight' (would change width).
    PDF: native font embedding + vector paths; artist rasterization is explicit.
    Check fonts separately when using external TeX.
    PNG: entire figure raster. EPS optionally supported for opaque artwork;
    transparency must be resolved deliberately before EPS export.
    The optional review measures ordinary data axes at target_width_mm.
    For composite drawings inspect the entire drawing and use review=False.
    """
    if review and any(frame.has_data() for ax in fig.axes for frame in _data_frames(ax)):
        report = layout_report(fig, target_width_mm=target_width_mm)
        if report['flags']:
            import warnings
            warnings.warn(f"Review {Path(stem).name} at insertion size: {report}", stacklevel=2)
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    # bbox_inches=None alone inherits the caller's savefig.bbox setting.
    with mpl.rc_context({'savefig.bbox': None}):
        for ext in formats:
            fig.savefig(stem.with_suffix('.' + ext), dpi=dpi, bbox_inches=None)
