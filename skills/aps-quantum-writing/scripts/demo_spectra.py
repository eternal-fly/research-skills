"""Compute a mass-current mode projection for an ideal diatomic chain.

python scripts/demo_spectra.py --out figures
See references/spectral-views.md for the physical model and caption.
"""

import argparse
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.ticker import MultipleLocator
import numpy as np

if __package__:
    from .spectral_views import broaden, spectral_map, offset_spectra
else:
    from spectral_views import broaden, spectral_map, offset_spectra


def chain(q, mass_ratio=1.5, scale=10.0):
    """Mode energies and weights for q=Qa/pi, m_B/m_A, scale=hbar*sqrt(K/m_A)."""
    q = np.asarray(q, float)
    r = float(mass_ratio)
    if q.ndim != 1 or not q.size or not np.isfinite(q).all():
        raise ValueError("Give a finite one-dimensional Q series.")
    if not np.isfinite((r, scale)).all() or r <= 0 or r == 1 or scale <= 0:
        raise ValueError("Choose unequal positive masses and a positive energy scale.")
    dynamical = np.empty((len(q), 2, 2))
    dynamical[:, 0, 0] = 2
    dynamical[:, 1, 1] = 2 / r
    coupling = -2 * np.cos(np.pi * q / 2) / np.sqrt(r)
    dynamical[:, 0, 1] = dynamical[:, 1, 0] = coupling
    val, vec = np.linalg.eigh(dynamical)
    if np.min(val) < -1e-12:
        raise ValueError("Unstable mode in the dynamical matrix.")
    energy = scale * np.sqrt(np.maximum(val, 0))
    probe = np.array([1.0, np.sqrt(r)]) / np.sqrt(1 + r)
    area = np.abs(probe @ vec)**2
    return energy, area


def evaluate():
    q = np.linspace(0, 2, 501)
    x = np.linspace(-1, 21, 1101)
    pole, w = chain(q)
    # Keep the two components for identification on cuts. Integrate whole
    # profiles analytically so that tails outside the window remain accounted for.
    spectra = np.empty((len(q), 2, len(x)))
    area = np.empty((len(q), 2))
    for i in range(len(q)):
        for j in range(2):
            line = broaden(x, [pole[i, j]], [w[i, j]], fwhm=0.8)
            spectra[i, j] = line.density
            area[i, j] = line.window_weight
    np.testing.assert_allclose(w.sum(axis=1), 1.0, atol=1e-12)
    np.testing.assert_allclose(pole[0], pole[-1], atol=1e-10)
    np.testing.assert_allclose(w[[0, -1]], [[1, 0], [.04, .96]], atol=1e-12)
    print("Analytic line area inside [-1,21] meV across Q:",
          area.sum(axis=1).min(), "to", area.sum(axis=1).max())
    return q, x, pole, w, spectra


INK = "#18202a"
AC = "#145c96"
OP = "#b84925"
STYLE = {
    "font.family":"DejaVu Serif", "mathtext.fontset":"dejavuserif",
    "font.size":8.6, "axes.labelsize":9.2, "axes.labelpad":2.2,
    "axes.linewidth":0.7, "axes.edgecolor":INK, "text.color":INK,
    "axes.labelcolor":INK, "xtick.color":INK, "ytick.color":INK,
    "xtick.top":True, "ytick.right":True,
    "xtick.direction":"in", "ytick.direction":"in",
    "xtick.major.size":3.1, "ytick.major.size":3.1,
    "xtick.minor.size":1.75, "ytick.minor.size":1.75,
    "xtick.major.width":0.7, "ytick.major.width":0.7,
    "xtick.minor.width":0.55, "ytick.minor.width":0.55,
    "xtick.major.pad":2.8, "ytick.major.pad":2.8,
    "xtick.labelsize":8.15, "ytick.labelsize":8.15,
    "pdf.fonttype":42, "savefig.bbox":None, "path.simplify":False,
}


def draw():
    q, x, _, area, curves = evaluate()
    cuts = np.arange(50, 500, 50)
    width, height = 179.25, 98.0
    fig = plt.figure(figsize=(width/25.4, height/25.4), dpi=170)

    def axes(x0, y0, w, h):
        return fig.add_axes([x0/width, y0/height, w/width, h/height])

    field = axes(13.3, 39.6, 75.2, 56.5)
    weight = axes(13.3, 11.8, 75.2, 25.4)
    stack = axes(97, 11.8, 69, 84.3)
    total = curves.sum(axis=1)

    # One shared normalization. No rowwise normalization of the response.
    norm = mpl.colors.PowerNorm(gamma=0.55, vmin=0, vmax=0.8)
    mesh, guides = spectral_map(field, x, q, total, norm=norm, cmap="inferno",
                                cut_indices=cuts, cut_style={"alpha":.39})
    for guide in guides:
        if 0.5 < guide.get_xdata()[0] < 1.5:
            guide.set_ydata([.367, 1.0])
    field.set_ylabel(r"Energy $E$ (meV)")
    field.set_yticks([0, 5, 10, 15, 20])
    field.tick_params(which="both", colors="white", labelcolor=INK, labelbottom=False)
    field.yaxis.set_minor_locator(MultipleLocator(1))
    field.text(.025, .938, "(a)", color="white", transform=field.transAxes,
               fontweight="bold", va="center")
    # Use a calibrated strip below both peak ridges.
    bar = field.inset_axes([.275, .201, .45, .054])
    cb = fig.colorbar(mesh, cax=bar, orientation="horizontal", ticks=[0,.2,.4,.8])
    cb.outline.set_edgecolor("white")
    cb.outline.set_linewidth(.55)
    bar.tick_params(colors="white", top=False, direction="out", length=1.8,
                    pad=1.3, labelsize=8)
    field.text(.5, .316, r"$A(Q,E)$  (meV$^{-1}$)", transform=field.transAxes,
               ha="center", va="center", color="white", size=8.5)

    weight.plot(q, area[:, 0], c=AC, lw=1.35)
    weight.plot(q, area[:, 1], c=OP, lw=1.35, ls=(0, (4, 1.8)))
    weight.set(xlim=(0, 2), ylim=(-.07, 1.08), yticks=[0, .5, 1],
               ylabel=r"Weight $W_\nu$", xlabel=r"Momentum $Qa/\pi$")
    weight.text(.055, .54, "(b)", va="center", fontweight="bold")
    weight.text(.47, .66, "Acoustic", color=AC, ha="center")
    weight.text(1.54, .62, "Optical", color=OP, ha="center")
    weight.yaxis.set_minor_locator(MultipleLocator(.1))
    for ax in (field, weight):
        ax.set_xticks([0,.5,1,1.5,2])
        ax.xaxis.set_minor_locator(MultipleLocator(.1))

    y, _ = offset_spectra(stack, x, q, total, cut_indices=cuts, offset=1.0,
                          label_fmt="{:.1f}", line_style={"lw":.85, "color":INK})
    for level, i in zip(y, cuts):
        for j, color in enumerate((AC, OP)):
            component = curves[i, j]
            stack.fill_between(x, level, level + component, color=color, alpha=.39,
                               linewidth=0, zorder=1.2)
    stack.set(xlim=(x[0], x[-1]), ylim=(-.19, 9.01), xticks=[0,5,10,15,20],
              xlabel=r"Energy $E$ (meV)", ylabel=r"Momentum $Qa/\pi$")
    stack.xaxis.set_minor_locator(MultipleLocator(1))
    stack.yaxis.labelpad = 5.5
    stack.text(.036, .961, "(c)", transform=stack.transAxes, va="center",
               fontweight="bold")
    stack.errorbar(6.7, 8.39, yerr=.25, fmt="none", color=INK, capsize=2.0,
                   elinewidth=.9, capthick=.9)
    stack.text(7.3, 8.39, r"0.5 meV$^{-1}$", size=8.3, va="center")
    return fig


def render(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    with mpl.rc_context(STYLE):
        fig = draw()
        fig.canvas.draw()
        box = fig.get_tightbbox(fig.canvas.get_renderer())
        w, h = fig.get_size_inches()
        margins = np.array([box.x0, box.y0, w-box.x1, h-box.y1])*25.4
        print("Art margins in mm:", margins.round(2))
        if np.any(margins < 0):
            raise ValueError("A label extends beyond the canvas.")
        fig.savefig(out/"spectra.pdf", dpi=480, metadata={"CreationDate":None})
        fig.savefig(out/"spectra.png", dpi=300)
        plt.close(fig)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, default=Path("figures"))
    render(cli.parse_args().out)
