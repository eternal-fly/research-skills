"""A reproducible teaching calculation for a square lattice with two hybridizing orbitals."""
from pathlib import Path
import argparse
import numpy as np
import matplotlib as mpl
from matplotlib import pyplot as plt
from matplotlib.ticker import AutoMinorLocator

if __package__:
    from .band_views import k_path, isoenergy_contours, plot_fat_bands, plot_bands
else:
    from band_views import k_path, isoenergy_contours, plot_fat_bands, plot_bands

V = .36
ETA = .22
W, H = 179.25, 76.
INK, PALE = "#1F2933", "#838E97"
LOW, HIGH = "#18558E", "#BD4623"


def spectrum(x, y, v=V, eta=ETA):
    """Energies in hopping units with a=1, Cartesian momenta in radians."""
    a = -2*(np.cos(x)+eta*np.cos(y))
    b = -2*(np.cos(y)+eta*np.cos(x))
    mean, d = .5*(a+b), .5*(a-b)
    r = np.hypot(d,v)
    prob = np.divide(d,r,out=np.full_like(r, np.nan),where=r>0.)
    return (np.stack([mean-r,mean+r], -1),
            .5*np.stack([1-prob,1+prob], -1), np.stack([a,b],-1))


def path_data(n=401):
    nodes = np.pi*np.array([[0.,0.],[1.,0.],[0.,1.],[0.,0.]])
    segments = [np.linspace(u,v,n) for u,v in zip(nodes,nodes[1:])]
    g = r"$\Gamma$"
    path = k_path(segments, [(g,"X"),("X","Y"),("Y",g)])
    return path,nodes,spectrum(*np.concatenate(segments).T)


def draw(out):
    out = Path(out)
    out.mkdir(parents=True,exist_ok=True)
    rc = {"font.family":"DejaVu Serif","font.size":8.7,"mathtext.fontset":"dejavuserif",
          "text.color":INK,"axes.labelcolor":INK,"axes.edgecolor":INK,"axes.linewidth":.7,
          "xtick.color":INK,"ytick.color":INK,"axes.labelsize":9.3,"xtick.labelsize":8.5,
          "ytick.labelsize":8.5,"pdf.fonttype":42,"savefig.bbox":None,"path.simplify":False}
    with mpl.rc_context(rc):
        f = plt.figure(figsize=(W/25.4,H/25.4))
        left = f.add_axes([15./W,11.5/H,55.5/W,55.5/H])
        right = f.add_axes([86./W,11.5/H,90.5/W,55.5/H])
        for ax in (left,right):
            ax.tick_params(which="both",direction="in",top=True,right=True,pad=3)
            ax.tick_params(which="major",length=3.1,width=.7)
            ax.tick_params(which="minor",length=1.8,width=.55)
            ax.yaxis.set_minor_locator(AutoMinorLocator(4))
        for x,lab in [(1.6,"(a)"),(74.2,"(b)")]:
            f.text(x/W,1-4.2/H,lab,va="center",fontsize=9.5,weight="bold")
        def key(x,color,label,lw=1.5,ds="-"):
            f.add_artist(mpl.lines.Line2D([x/W,(x+6)/W],[1-4.2/H]*2,
                                          transform=f.transFigure,color=color,lw=lw,ls=ds))
            f.text((x+7.5)/W,1-4.2/H,label,va="center",fontsize=8.7,color=INK)
        key(15,LOW,r"$E_-$")
        key(31,HIGH,r"$E_+$")
        key(47,PALE,r"$V=0$",.85,"--")
        f.text(86/W,1-4.2/H,r"$V/t=0.36$",va="center",fontsize=8.7)
        key(115,INK,r"$P_A=0$",.65)
        key(137,INK,r"$1/2$",2.20)
        key(155,INK,r"$1$",3.75)
        path,nodes,(energies,probabilities,bare)=path_data()
        grid = np.linspace(-1,1,401)
        plane,_,unmixed=spectrum(*np.meshgrid(grid*np.pi,grid*np.pi))
        isoenergy_contours(left,grid,grid,unmixed,level=0.,colors=PALE,lw=.85,ls="--")
        isoenergy_contours(left,grid,grid,plane,level=0.,colors=(LOW,HIGH),lw=1.65)
        left.plot(*(nodes/np.pi).T,color=INK,lw=.95,ls="-",zorder=4)
        left.scatter(*(nodes[:3]/np.pi).T,s=10,color=INK,zorder=5,clip_on=False)
        for x,y,lab in [(-.12,-.12,r"$\Gamma$"),(.88,-.13,"X"),(-.11,.88,"Y")]:
            left.text(x,y,lab,ha="center",va="center",fontsize=9.0)
        left.text(-.92,-.90,r"$E=0$",fontsize=8.7)
        left.set(xticks=[-1,-.5,0,.5,1],yticks=[-1,-.5,0,.5,1],
                 xlabel=r"$k_x a\,/\,\pi$",ylabel=r"$k_y a\,/\,\pi$")
        for axis in (left.xaxis,left.yaxis):
            axis.set_minor_locator(AutoMinorLocator(5))
            axis.set_major_formatter(mpl.ticker.StrMethodFormatter("{x:g}"))
        path.decorate(right)
        right.axhline(0,color="#A5AFB5",lw=.75,ls=":",zorder=0)
        plot_bands(right,path,bare,colors=PALE,ls="--",lw=.85,zorder=1)
        plot_fat_bands(right,path,energies,probabilities,orbital="A",
                       colors=(LOW,HIGH),base_pt=.65,extra_pt=3.10,zorder=2)
        mid=(path.ticks[1]+path.ticks[2])/2
        right.annotate("",xy=(mid,V-.06),xytext=(mid,-V+.06),
                       arrowprops={"arrowstyle":"<->","color":INK,"lw":.85,
                                   "mutation_scale":7.5,"shrinkA":0,"shrinkB":0})
        right.text(mid,.87,r"$2V$",fontsize=9.3,ha="center",va="center")
        right.set(ylim=(-3.25,2.48),yticks=[-3,-2,-1,0,1,2],ylabel=r"$E/t$")
        f.savefig(out/"bands.pdf",metadata={"CreationDate":None,"Title":"Analytic square-lattice model"})
        f.savefig(out/"bands.png",dpi=320)
        plt.close(f)


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out",type=Path,required=True)
    draw(cli.parse_args().out)
