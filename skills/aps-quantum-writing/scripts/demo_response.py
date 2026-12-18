"""Two independent teaching plates. No research data or material parameters."""
import argparse
from pathlib import Path
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.ticker import AutoMinorLocator

if __package__:
    from .response_views import gaussian_mean_fit, plot_mean_fit, linked_zoom, phase_grid, analytic_boundary
else:
    from response_views import gaussian_mean_fit, plot_mean_fit, linked_zoom, phase_grid, analytic_boundary


WIDTH_MM = 86.46
HEIGHT_MM = 81.
STYLE = {
    "font.family":"STIXGeneral", "font.size":9.2, "mathtext.fontset":"stix",
    "axes.labelsize":10, "axes.linewidth":.65, "axes.labelpad":2.4,
    "axes.edgecolor":"#252934", "xtick.labelsize":8.4, "ytick.labelsize":8.4,
    "xtick.direction":"in", "ytick.direction":"in", "xtick.top":True, "ytick.right":True,
    "xtick.major.size":3.3, "ytick.major.size":3.3, "xtick.minor.size":1.7,
    "ytick.minor.size":1.7, "xtick.major.width":.65, "ytick.major.width":.65,
    "xtick.minor.width":.52, "ytick.minor.width":.52,
    "xtick.major.pad":3., "ytick.major.pad":3.,
    "axes.grid":False, "legend.frameon":False,
    "pdf.fonttype":42, "ps.fonttype":42, "figure.facecolor":"white",
    "savefig.facecolor":"white", "savefig.bbox":None
}


def axis(rect):
    fig = plt.figure(figsize=(WIDTH_MM/25.4, HEIGHT_MM/25.4))
    ax = fig.add_axes(rect)
    ax.xaxis.set_minor_locator(AutoMinorLocator(2))
    ax.yaxis.set_minor_locator(AutoMinorLocator(2))
    return fig, ax


def field_fit():
    """One independent acquisition per imposed field in a simulated experiment."""
    B = np.linspace(0., 6., 25)
    rng = np.random.default_rng(124)
    y = 1.2 + .072 * B**2 + rng.normal(0., .075, size=B.size)
    return gaussian_mean_fit(B, y, np.linspace(0.,6.,301),
                             basis=lambda x: np.column_stack([np.ones_like(x),x**2]),
                             noise_model="iid_gaussian",
                             independent_unit="one simulated acquisition")


def response():
    fig, ax = axis([.155,.14,.817,.815])
    model = field_fit()

    def draw(a):
        return plot_mean_fit(a, model, data_label="Simulated data",
                             fit_label=r"$\Delta_0+\kappa B^2$")
    marks = draw(ax)
    ax.set(xlim=(-.16,6.16), ylim=(.78,4.18),
           xlabel=r"Magnetic field $B$ (T)", ylabel=r"Excitation gap $\Delta$ (meV)",
           xticks=np.arange(0,7), yticks=np.arange(1.,4.1,.5))
    ax.legend(handles=marks, loc="lower right", bbox_to_anchor=(.983,.0), fontsize=8.3,
              handlelength=1.45, handletextpad=.42, labelspacing=.35, borderpad=.25)
    inset = linked_zoom(ax, draw, bounds=(.168,.563,.413,.39), xlim=(-.06,1.875),
                         ylim=(.98,1.61), connect="above")
    inset.set(xticks=[.5,1.,1.5], yticks=[1.1,1.3,1.5])
    inset.tick_params(which="major", labelsize=8., length=2.75, pad=2.2)
    inset.xaxis.set_minor_locator(AutoMinorLocator(2))
    inset.yaxis.set_minor_locator(AutoMinorLocator(2))
    return fig


def transition(u):
    """Coexistence for u < 0, continuous onset otherwise."""
    u = np.asarray(u, dtype=float)
    return 3.*np.minimum(u,0.)**2/16.


def stable_m(u,r):
    """Nonnegative order parameter, selecting zero at exactly degenerate minima."""
    u, r = np.broadcast_arrays(np.asarray(u,dtype=float), np.asarray(r,dtype=float))
    out = np.zeros_like(u)
    ordered = r < transition(u)
    d = np.sqrt(u[ordered]**2 - 4.*r[ordered])
    # For u >= 0 the equivalent rational form avoids cancellation near r = 0.
    up = u[ordered]
    v = .5*(d-up)
    pos = up >= 0.
    v[pos] = (-2.*r[ordered][pos])/(d[pos]+up[pos])
    out[ordered] = np.sqrt(v)
    return out


def phase():
    """Dimensionless zero-field Landau free energy with unit sextic coefficient."""
    fig, ax = axis([.152,.14,.657,.815])
    x = np.linspace(-2., 2., 401)
    y = np.linspace(-1., 1.25, 451)
    u = .5*(x[1:]+x[:-1])
    r = .5*(y[1:]+y[:-1])
    v = stable_m(u[None,:], r[:,None])
    cm = LinearSegmentedColormap.from_list(
        "magnitude", ["#FAFBF7","#D8EFDB","#81C9BC","#25848C","#154266"])
    mesh, _ = phase_grid(ax, x, y, v, norm=Normalize(0.,1.6), cmap=cm, rasterized=True)
    red = "#A43149"
    blue = "#173B5B"
    analytic_boundary(ax, np.linspace(-2.,0.,251), transition, lw=1.45, color=red)
    analytic_boundary(ax, np.linspace(0.,2.,251), transition, lw=1.25, color=blue, ls="--")
    ax.plot(0.,0.,marker="o",ms=4.7,mec="white",mew=.55,color="#171A29",zorder=4)
    ax.set(xlim=(-2.,2.), ylim=(-1.,1.25),
           xlabel=r"Quartic coupling $u$", ylabel=r"Quadratic coupling $r$",
           xticks=np.arange(-2,3), yticks=np.arange(-1.,1.1,.5))
    ax.tick_params(which="both",zorder=5)
    ax.text(.5,.941,"Landau model", transform=ax.transAxes, ha="center", color="#364450")
    ax.text(.36,.77,r"$m=0$",fontsize=11,ha="center",color=blue)
    ax.text(-1.09,-.54,r"$|m|>0$",fontsize=11,ha="center",color="white")
    ax.text(-1.34,.48,"First order",color=red,ha="center",rotation=-44)
    ax.text(1.,.075,"Continuous",color=blue,ha="center")
    ax.annotate("Tricritical", xy=(0.,0.), xytext=(.31,.405), color="#212633",ha="left",
                arrowprops=dict(arrowstyle="-", lw=.68, color="#384857", shrinkB=3.7))
    cax = fig.add_axes([.838,.14,.034,.743])
    cbar = fig.colorbar(mesh, cax=cax, ticks=[0.,.4,.8,1.2,1.6])
    cbar.ax.tick_params(length=2.7, pad=2.4)
    cbar.ax.set_title(r"$|m|$",pad=5,fontsize=10)
    return fig


def generate(out):
    out = Path(out)
    out.mkdir(parents=True,exist_ok=True)
    with plt.rc_context(STYLE):
        for name, factory in [("response",response), ("phase",phase)]:
            fig = factory()
            fig.savefig(out/f"{name}.pdf", dpi=600, metadata={"CreationDate":None})
            fig.savefig(out/f"{name}.png", dpi=320)
            plt.close(fig)


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, required=True)
    generate(cli.parse_args().out)
