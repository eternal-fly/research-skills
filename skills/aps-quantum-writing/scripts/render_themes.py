"""Analytic teaching graphics at 85 mm. No measurements or underlying paper data.
python render_themes.py --out demo --proofs
"""
from pathlib import Path
import argparse
import json
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image
if __package__:
    from . import figure_theme as t
    from .aps_figure_style import style, layout_report
    from .alignment import alignment
else:
    import figure_theme as t
    from aps_figure_style import style, layout_report
    from alignment import alignment


def chart(name):
    fig = plt.figure(figsize=(85/25.4, 62/25.4), dpi=254)
    def axes(x,y,w,h):
        return fig.add_axes([x/85, y/62, w/85, h/62])
    ink = "#1F3045"
    kind = t.category(name)
    ax = axes(12.8, 11, 69.7 if kind in ("line","fill") else 53.5, 48)
    if kind == "line":
        # Same dimensionless family and coordinate limits for all eight options.
        x = np.linspace(0,6,241)
        labels = list("ABCDE")[:len(t.LINES[name])]
        roles = t.registry(name, labels)
        for j,tag in enumerate(labels):
            y = .06 + .86*np.exp(-x/(.86+.62*j)) + .21*np.exp(-((x-2.8-.43*j)/.62)**2)
            ax.plot(x,y,label=tag,**roles[tag])
            if len(labels) == 2:
                # Keep labels near separated parts of the paths, clear of crossings.
                i,dy = ((69,-10),(129,10))[j]
                ax.annotate(tag,(x[i],y[i]),xytext=(0,dy),textcoords="offset points",
                            ha="center",va="center",color=ink)
        ax.set(xlim=(0,6), ylim=(0,1),xticks=(0,2,4,6), yticks=(0,.5,1.),
               yticklabels=("0","0.5","1"), xlabel=r"Time $t/\tau$",ylabel=r"Signal $S$")
        if len(labels)>2:
            ax.legend(loc="upper right",ncol=2 if len(labels)>3 else 1,columnspacing=.9,
                      handlelength=2.2, handletextpad=.4, borderaxespad=.3)
    elif name == "terrane":
        x = np.linspace(0,4,401)
        lim = .9+1.9*np.exp(-x*.9)
        k = np.searchsorted(x, 2)
        for j,(sl,lower) in enumerate(((slice(None,k+1),True),(slice(k,None),True),
                                      (slice(None,k+1),False),(slice(k,None),False))):
            ax.fill_between(x[sl],lim[sl],0 if lower else 4,color=t.FILLS[name][j],lw=0)
        ax.plot(x,lim,lw=1.0,c=ink)
        ax.axvline(2,color=ink,lw=1.0)
        for j,(xx,yy) in enumerate(((.8,.8),(3,.5),(1,3),(3,2.6))):
            ax.text(xx,yy,("I","II","III","IV")[j],va="center",ha="center",weight="bold",color=ink)
        ax.set(xlim=(0,4),ylim=(0,4),yticks=range(5),xlabel=r"Coupling $g/J$",ylabel=r"Field $h/J$")
    elif name == "circuit":
        ax.set_axis_off()
        ax.set_position([.01,.015,.98,.97])
        ax.set(xlim=(0,10),ylim=(0,6))
        for yy in (1,3,5):
            ax.plot([.5,9.5],[yy,yy],c=ink,lw=.9,zorder=0)
        for x,y,h,i,s in [(1.4,1,1,0,"H"),(1.4,3,1,0,"H"),(1.4,5,1,0,"H"),
                          (3.2,4,3,1,"ZZ"),(5,2,3,1,"ZZ"),
                          (6.8,1,1,2,"X"),(6.8,3,1,2,"X"),(6.8,5,1,2,"X"),
                          (8.6,1,1,3,"M"),(8.6,3,1,3,"M"),(8.6,5,1,3,"M")]:
            ax.add_patch(FancyBboxPatch((x-.64,y-h/2),1.28,h,boxstyle="round,pad=0.06,rounding_size=0.11",
                                        fc=t.FILLS[name][i],ec=ink,lw=.8))
            ax.text(x,y,s,ha="center",va="center",color=ink,weight="bold")
    else:
        cax = axes(68.6,11,2.9,48)
        e,h = np.meshgrid(np.linspace(-4,4,321),np.linspace(-4,4,321))
        if kind=="sequential":
            w = np.sqrt(h*h+1)
            z = .5*(1+h/w)/(1+((e-w)/.21)**2)+.5*(1-h/w)/(1+((e+w)/.21)**2)
            params = t.field(name,0,1)
            title,ticks = r"Weight $A$", [0,.5,1]
            ticktext = ["0","0.5","1"]
        elif kind=="diverging":
            z = np.cos(2*e-.5*h)*np.exp(-(h*h+e*e)/13)
            params = t.field(name,-1,1,center=0)
            title,ticks = r"Response $R$", [-1,0,1]
            ticktext = ["−1","0","1"]
        else:
            z = np.ma.masked_where(e*e+h*h < .09,np.arctan2(h,e))
            params = t.field(name,-np.pi,np.pi,period=2*np.pi)
            title,ticks = r"Angle $\theta$", [-np.pi,0,np.pi]
            ticktext = [r"$-\pi$","0",r"$\pi$"]
        im=ax.pcolormesh(e,h,z,shading="nearest",rasterized=True,**params)
        if kind=="cyclic":
            # Vortex core undefined. Thin contrasting contours restore orientation.
            ax.add_patch(plt.Circle((0,0),.30,facecolor="white",edgecolor=ink,lw=.7))
            for frac in (0,.25,.5,.75):
                a = frac*np.pi*2
                ax.plot([.31*np.cos(a),3.8*np.cos(a)],[.31*np.sin(a),3.8*np.sin(a)],
                        color="white" if frac==0 else ink,ls="--",lw=.65)
        elif kind=="diverging":
            ax.contour(e,h,z,levels=[0],linewidths=.6,linestyles="--",colors=[ink])
            for x,s in [(0,"+"),(-1.57,"−"),(1.57,"−")]:
                ax.text(x,0,s,color="white",ha="center",va="center",fontweight="bold",size=10)
        ax.set(xlim=(-4,4),ylim=(-4,4),xticks=(-4,-2,0,2,4),yticks=(-4,-2,0,2,4),
               xlabel=r"Energy $E/J$" if kind=="sequential" else r"Coordinate $x/a$",
               ylabel=r"Bias $h/J$" if kind=="sequential" else r"Coordinate $y/a$")
        ax.tick_params(axis="x",direction="out", length=2, pad=5)
        ax.tick_params(axis="y",direction="out", length=2, pad=2.3)
        bar=fig.colorbar(im,cax=cax,ticks=ticks)
        bar.ax.set_yticklabels(ticktext)
        bar.ax.tick_params(direction="out", length=1.5,pad=2)
        bar.set_label(title,labelpad=3.5)
        assert not alignment(fig,vertical_keys=[(ax,cax)])["warnings"]
    return fig


def generate(out, proofs=False, vector=False):
    out.mkdir(parents=True,exist_ok=True)
    results={}
    with style():
        for name in [*t.LINES,*t.FILLS,*t.MAPS]:
            fig=chart(name)
            report=layout_report(fig) if name!="circuit" else {"scope":"schematic"}
            results[name]={"appearance":t.check(name),"layout":report,"samples":t.samples(name)}
            if vector:
                fig.savefig(out/f"{name}.pdf",dpi=600,metadata={"CreationDate":None})
            fig.canvas.draw()
            im=np.asarray(fig.canvas.buffer_rgba())[...,:3].copy()
            plt.close(fig)
            Image.fromarray(im).save(out/f"{name}.png")
            if proofs:
                for view in ("gray", *t.TRANSFORM):
                    rgb=np.rint(255*t.proof(im/255.,view)).astype("uint8")
                    Image.fromarray(rgb).save(out/f"{name}-{view}.png")
    (out/"review.json").write_text(json.dumps(results,indent=2)+"\n",encoding="utf8")


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out",type=Path,default=Path("demo"))
    cli.add_argument("--proofs",action="store_true")
    cli.add_argument("--vector",action="store_true")
    args=cli.parse_args()
    generate(args.out,args.proofs,args.vector)
