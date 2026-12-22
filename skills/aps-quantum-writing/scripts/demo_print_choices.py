"""Two print layouts of one analytical example. No research data."""
from argparse import ArgumentParser
from pathlib import Path

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import NullLocator

if __package__:
    from .aps_figure_style import export, panel, style, width_trials
else:
    from aps_figure_style import export, panel, style, width_trials


def synthetic_spectrum():
    """Two broadened branches in arbitrary units, sampled on a common grid."""
    q = np.linspace(0., 1., 301)
    energy = np.linspace(0., 6., 601)
    gap = np.hypot(4 * (q - .50), .56)
    e = energy[:, None]
    response = (np.exp(-.5*((e - 3 + gap) / .135)**2)
                + .45 * np.exp(-.5*((e - 3 - gap) / .135)**2))
    return q, energy, response, 120


def draw(data, wide=False):
    """Call inside style(preset="paper"). The same cut is used in both views."""
    q, energy, weight, index = data
    sizes = width_trials("prb", column_mm=86.46, text_mm=179.25,
                         stack_height_mm=102, wide_height_mm=73)
    fig = plt.figure(figsize=sizes["double" if wide else "single"])
    w, h = fig.get_size_inches()*25.4

    def frame(x, y, dx, dy):
        return fig.add_axes([x/w, y/h, dx/w, dy/h])

    if wide:
        main = frame(12.6, 12.5, 99, 57)
        cut = frame(118, 12.5, 58, 57)
    else:
        # Measure at the preview resolution, with one pair of frame edges.
        fig.set_dpi(300)
        left, right = 11.65, w - .4
        main = frame(left, 49, right - left, 49.5)
        cut = frame(left, 10, right - left, 24)
    field = main.pcolormesh(q, energy, weight, vmin=0, vmax=1, cmap='viridis',
                            shading='nearest', rasterized=True)
    main.set(xlim=(0, 1), ylim=(0, 6), xlabel=r'Momentum $q$ (r.l.u.)',
             ylabel=r'Energy $E$ (meV)', xticks=np.linspace(0, 1, 6), yticks=[0, 2, 4, 6])
    main.xaxis.set_major_formatter('{x:g}')
    main.axvline(q[index], color="white", lw=.95, ls=(0, (3, 2)))
    main.text(.43, .91, f'$q={q[index]:.2f}$', va="center", color="white",
              transform=main.transAxes)
    panel(main, 'a', color="white")
    cax = main.inset_axes([.50, .136, .275, .042])
    bar = fig.colorbar(field, cax=cax, orientation='horizontal', ticks=[0, 1])
    bar.outline.set_edgecolor("white")
    cax.tick_params(axis="x", colors="white", top=False, pad=3.05, length=0)
    cax.xaxis.set_minor_locator(NullLocator())
    main.text(.6375, .204, r'$I$ (arb. units)', color='white',
              transform=main.transAxes, ha="center")
    response = weight[:, index]
    if wide:
        cut.set(ylim=(0, 6), xlim=(0, 1.12), xlabel=r'$I$ (arb. units)',
                yticks=[0, 2, 4, 6], xticks=[0, .5, 1])
        cut.tick_params(labelleft=False)
        cut.fill_betweenx(energy, response, color="#CEE6E3")
        cut.plot(response, energy, color="#075C61")
    else:
        cut.set(xlim=(0, 6), ylim=(0, 1.22), xlabel=r'Energy $E$ (meV)',
                ylabel=r'$I$ (arb. units)', xticks=[0, 2, 4, 6], yticks=[0, .5, 1])
        cut.fill_between(energy, response, color="#CEE6E3")
        cut.plot(energy, response, color="#075C61")
    cut.yaxis.set_major_formatter('{x:g}')
    cut.xaxis.set_major_formatter('{x:g}')
    panel(cut, 'b', y=.96)
    cut.text(.95, .875 if wide else .77, f'$q={q[index]:.2f}$',
             ha='right', va='center', transform=cut.transAxes)
    if not wide:
        # These dimensions suit this example's type and tick strings.
        # Leave the final tick at its true position and take its label inward.
        fig.canvas.draw()
        # Math text extents vary across renderers. Keep the lower label
        # inside the page without moving the shared left and right edges.
        bottom = cut.xaxis.label.get_window_extent().y0 / fig.bbox.height
        extra = .25 / h - bottom
        if extra > 0:
            pos = cut.get_position()
            cut.set_position([pos.x0, pos.y0 + extra, pos.width, pos.height - extra])
        title_width = max(ax.yaxis.label.get_window_extent().width for ax in (main, cut))
        title_x = title_width / fig.bbox.width + .65 / w
        for ax in (main, cut):
            pos = ax.get_position()
            ax.yaxis.set_label_coords(title_x, (pos.y0 + pos.y1) / 2, transform=fig.transFigure)
            ax.get_xticklabels()[-1].set_ha("right")
    return fig


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    data = synthetic_spectrum()
    with style(preset="paper"):
        for key in ("column", "wide"):
            fig = draw(data, wide=(key == "wide"))
            export(fig, args.out/key, dpi=300)
            plt.close(fig)


if __name__ == "__main__":
    main()
