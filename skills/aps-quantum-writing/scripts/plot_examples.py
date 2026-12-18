"""Generate two original 85 mm vector figures and 300 dpi PNGs.

Run: python plot_examples.py --out figures
Requires NumPy and Matplotlib. The analytical spectrum and simulated
search trials are fully specified below. No files are read.
"""

import argparse
from pathlib import Path

import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator


WIDTH, DPI = 85.0, 300
INK, BLUE, ORANGE = "#182732", "#10609A", "#BC491D"
STYLE = {
    "figure.dpi": DPI, "savefig.dpi": DPI, "savefig.bbox": None,
    "figure.facecolor": "white", "savefig.facecolor": "white",
    "font.family": "DejaVu Sans", "font.size": 9.3,
    "mathtext.fontset": "dejavusans", "pdf.fonttype": 42,
    "axes.labelsize": 9.3, "axes.labelpad": 3.0,
    "axes.linewidth": 0.8, "axes.edgecolor": INK,
    "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": INK, "ytick.color": INK,
    "xtick.major.size": 3.0, "ytick.major.size": 3.0,
    "xtick.major.width": 0.7, "ytick.major.width": 0.7,
    "xtick.major.pad": 2.0, "ytick.major.pad": 2.0,
    "legend.fontsize": 9.1, "legend.frameon": False,
    "lines.linewidth": 1.25, "lines.markersize": 4.5,
    "path.simplify": False,
}


def new_page(height):
    """Set the final printed dimensions, including labels and margins."""
    fig = plt.figure(figsize=(WIDTH / 25.4, height / 25.4))
    def axes(x, y, w, h):
        return fig.add_axes([x / WIDTH, y / height, w / WIDTH, h / height])
    return fig, axes


def export(fig, out, name):
    fig.canvas.draw()
    box = fig.get_tightbbox(fig.canvas.get_renderer())
    w, h = fig.get_size_inches()
    if box.x0 < 0 or box.y0 < 0 or box.x1 > w or box.y1 > h:
        raise ValueError(f"{name} extends beyond its fixed page")
    fig.savefig(out / f"{name}.pdf", metadata={"CreationDate": None})
    fig.savefig(out / f"{name}.png")
    plt.close(fig)


def poles(delta, g):
    """Energies and |1> residues of H = delta*sigma_z/2 + g*sigma_x."""
    radius = np.hypot(delta / 2, g)
    w_plus = (1 + delta / (2 * radius)) / 2
    return ((-radius, 1 - w_plus), (radius, w_plus))


def spectrum(energy, delta, g, gamma):
    """Projected density in inverse meV. gamma is the Lorentzian HWHM."""
    return sum(weight * (gamma / np.pi) / ((energy - center)**2 + gamma**2)
               for center, weight in poles(delta, g))


def avoided_crossing(out):
    g, gamma = 1.0, 0.22  # meV
    energy = np.linspace(-4, 4, 801)
    delta = np.linspace(-6, 6, 601)
    density = spectrum(energy, delta[:, None], g, gamma)
    cut = spectrum(energy, 0, g, gamma)
    np.testing.assert_allclose(cut, density[len(delta) // 2])
    np.testing.assert_allclose(cut, cut[::-1], atol=1e-14)
    vmax = 1.5
    assert 0 <= density.min() and density.max() < vmax

    fig, axes = new_page(94)
    top = axes(15, 42, 65, 39)
    bottom = axes(15, 10.05, 65, 27.95)
    scale = axes(44, 84, 36, 2.5)

    # Nested filled contours avoid fine white seams in PDF viewers.
    # Both the field and the color key are vector paths.
    cmap = plt.get_cmap("viridis")
    levels = np.linspace(0, vmax, 97)
    top.set_facecolor(cmap(0.0))
    for threshold in levels[1:-1]:
        if threshold >= density.max():
            break
        top.contourf(energy, delta, density, levels=[threshold, vmax],
                     colors=[cmap(threshold / vmax)], antialiased=False)
    for left in levels[:-1]:
        scale.axvspan(left, vmax, color=cmap(left / vmax), linewidth=0)
    scale.set(xlim=(0, vmax), yticks=[], xticks=[0, 0.5, 1, 1.5])
    scale.xaxis.tick_top()
    scale.set_xticklabels(["0", "0.5", "1", "1.5"])
    fig.text(15 / WIDTH, 85.5 / 94, r"$A_1$ (meV$^{-1}$)", va="center")

    top.set(xlim=(-4, 4), ylim=(-6, 6), yticks=[-6, -3, 0, 3, 6],
            xticks=[-4, -2, 0, 2, 4], ylabel=r"Detuning $\delta$ (meV)")
    top.tick_params(axis="x", labelbottom=False)
    top.axhline(0, color="white", lw=0.9, ls=(0, (4, 3)))
    top.text(0.035, 0.94, "(a)", va="top", weight="bold",
             color="white", transform=top.transAxes)

    bottom.set(xlim=(-4, 4), ylim=(0, 1.1), yticks=[0, 0.4, 0.8],
               xticks=[-4, -2, 0, 2, 4], ylabel=r"$A_1$ (meV$^{-1}$)",
               xlabel=r"Energy $E$ (meV)")
    for center, _ in poles(0, g):
        bottom.vlines(center, 0, 0.88, color="#65727E", ls=(0, (3, 2)), lw=0.85)
    bottom.plot(energy, cut, color=BLUE, lw=1.45)
    bottom.text(0.035, 0.93, "(b)", weight="bold", va="top",
                transform=bottom.transAxes)
    bottom.text(0.035, 0.70, r"$\delta=0$", va="top", transform=bottom.transAxes)
    bottom.annotate("", xy=(g, 0.84), xytext=(-g, 0.84),
                    arrowprops=dict(arrowstyle="<->", lw=0.85, color=INK,
                                    shrinkA=0, shrinkB=0))
    bottom.text(0, 0.88, r"$2g$", ha="center", va="bottom")
    export(fig, out, "avoided_crossing")


def paired_trials():
    """One row per target, one column per nested evaluation budget."""
    rng = np.random.Generator(np.random.PCG64(20261215))
    budgets = np.array([2, 4, 8, 16, 32, 64])
    n = 128
    targets = rng.uniform(0, 360, (n, 1))
    probes = rng.uniform(0, 360, (n, budgets[-1]))

    def loss(candidates):
        distance = np.abs((candidates - targets + 180) % 360 - 180)
        return distance.min(axis=1)

    random = np.column_stack([loss(probes[:, :b]) for b in budgets])
    grid = np.column_stack([loss(np.arange(b) * 360 / b) for b in budgets])
    assert np.all(np.diff(random, axis=1) <= 0)
    assert np.all(np.diff(grid, axis=1) <= 0)
    assert np.all(grid <= 180 / budgets)
    return budgets, random, grid


def paired_search(out):
    budgets, random, grid = paired_trials()
    budget = 32
    j = np.flatnonzero(budgets == budget)[0]
    diff = random[:, j] - grid[:, j]
    n = len(diff)
    wins = np.count_nonzero(diff > 0)
    print(f"B={budget}: grid wins {wins}/{n}, ties {np.count_nonzero(diff == 0)}, "
          f"median paired difference {np.median(diff):.4f} degrees")
    print("Random median errors (degrees):", np.median(random, axis=0))
    print("Grid median errors (degrees):", np.median(grid, axis=0))

    fig, axes = new_page(113)
    top = axes(15, 60, 66, 51)
    bottom = axes(15, 10.05, 66, 35.95)
    top.set_xscale("log", base=2)
    top.set_yscale("log", base=2)
    top.set(xlim=(1.55, 84), ylim=(0.95, 120),
            xlabel=r"Evaluations $B$", ylabel="Median error (°)")
    top.set_xticks(budgets, labels=budgets)
    ticks = [1, 2, 4, 8, 16, 32, 64]
    top.set_yticks(ticks, labels=ticks)
    top.xaxis.set_minor_locator(NullLocator())
    top.yaxis.set_minor_locator(NullLocator())
    top.plot(budgets, np.median(random, axis=0), "--s", color=ORANGE,
             markersize=3.0, markerfacecolor="white", markeredgewidth=0.6,
             label="Random")
    top.plot(budgets, np.median(grid, axis=0), "-o", color=BLUE,
             markersize=3.0, markeredgewidth=0.5, label="Grid")
    top.legend(loc="upper right", handlelength=2.3, handletextpad=0.55,
               borderaxespad=0.55, labelspacing=0.5)
    top.text(0.035, 0.95, "(a)", va="top", weight="bold", transform=top.transAxes)

    lo, hi = -7, 25
    assert lo < diff.min() and diff.max() < hi
    # Extend both endpoints so every observed pair contributes one jump.
    x = np.r_[lo, np.sort(diff), hi]
    y = np.r_[0, np.arange(1, n + 1) / n, 1]
    bottom.set(xlim=(lo, hi), ylim=(-0.045, 1.045),
               xlabel="Error difference, random − grid (°)",
               ylabel="Cumulative fraction")
    bottom.set_xticks([-5, 0, 5, 10, 15, 20, 25])
    bottom.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0", "0.25", "0.5", "0.75", "1"])
    bottom.axvline(0, color="#65727E", lw=0.9, ls=(0, (3, 2)))
    bottom.step(x, y, where="post", color=BLUE, lw=1.3)
    bottom.plot(0, np.mean(diff <= 0), "o", color=INK, markersize=4.3)
    bottom.text(0.035, 0.94, "(b)", va="top", weight="bold",
                transform=bottom.transAxes)
    bottom.text(0.95, 0.16, f"$B={budget}$\nGrid wins {wins}/{n}", ha="right",
                va="bottom", linespacing=1.35, transform=bottom.transAxes)
    export(fig, out, "paired_search")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("figures"),
                        help="Output directory (default: figures)")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    mpl.rcdefaults()
    with mpl.rc_context(STYLE):
        avoided_crossing(args.out)
        paired_search(args.out)


if __name__ == "__main__":
    main()
