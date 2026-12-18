"""A distribution alternative to paired_search. Reuses the very same simulated rows."""
import argparse
from pathlib import Path
import numpy as np
from plot_examples import paired_trials, new_page, export, STYLE, INK, plt, mpl


def reflected(z, d, bandwidth, hi):
    """Gaussian KDE on [-1, B] with reflected mass at both physical boundaries."""
    if not (bandwidth > 0 and np.isfinite(bandwidth)):
        raise ValueError("Bandwidth must be positive and finite")
    if not np.isfinite(d).all() or d.min() < -1 or d.max() > hi or np.ptp(d) == 0:
        raise ValueError("Check sample support, or use a table for tied observations")
    centers = np.concatenate((d, -2-d, 2*hi-d))
    u = (z[:, None] - centers[None, :]) / bandwidth
    return np.exp(-0.5*u*u).sum(axis=1) / (len(d)*bandwidth*np.sqrt(2*np.pi))


def paired_violin(out, bandwidth=0.24):
    budgets, random, grid = paired_trials()
    selected = budgets >= 8
    budgets = budgets[selected]
    values = (random-grid)[:, selected] * budgets / 180
    hi = np.ceil(values.max()+4*bandwidth)
    with mpl.rc_context(STYLE):
        fig, axes = new_page(81)
        ax = axes(13, 9.05, 69.5, 69.45)
        ax.axhline(0, color="#9A4022", lw=.94, ls=(0, (3, 2)), zorder=0)
        for x, (b, d) in enumerate(zip(budgets, values.T)):
            z = np.linspace(-1, min(b, d.max()+4*bandwidth), 850)
            f = reflected(z, d, bandwidth, b)
            width = .395*f/f.max()
            ax.fill_betweenx(z, x-width, x+width, facecolor="#AFDDDB", edgecolor="#175F62",
                             lw=.76, zorder=1)
            q = np.quantile(d, [.25, .5, .75])
            ax.plot([x, x], q[::2], color=INK, lw=2.6, solid_capstyle="round")
            ax.scatter([x], [q[1]], color="white", s=17, edgecolor=INK, linewidth=.8, zorder=3)
            print(b, "pairs", len(d), "quartiles", q, "grid wins", (d > 0).sum())
        ax.set(xlim=(-.60, 3.60), ylim=(-1.16, hi+.18),
               xticks=range(4), xticklabels=budgets, xlabel="Evaluation budget",
               ylabel="Normalized error difference")
        ax.set_yticks(np.r_[-1, np.arange(0,hi+.01,2)])
        ax.tick_params(direction="in")
        export(fig,out,"paired_violin")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("figures"))
    parser.add_argument("--bandwidth", type=float, default=.24)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    paired_violin(args.out, args.bandwidth)
