"""A computed ideal honeycomb bilayer example. No material parameters are inferred."""
import argparse
from itertools import product
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

if __package__:
    from .structure_views import Bond, Structure, draw_structure
else:
    from structure_views import Bond, Structure, draw_structure


def honeycomb(registry):
    """A and B in layer 1, then A and B in layer 2. Length unit = bond length."""
    if registry not in ("AA", "AB"):
        raise ValueError("Use AA or AB.")
    u = np.sqrt(3)/2
    cell = np.array([[u,1.5,0],[-u,1.5,0],[0,0,8.]])
    base = np.array([[0.,0.,0.],[0.,1.,0.]])
    shift = np.array([0., float(registry == "AB"), 2.1])
    model = Structure(np.vstack((base, base+shift)), cell,
                      ("lower","lower","upper","upper"), (True,True,False))
    bonds = [Bond(i,i+1,s,label) for i,label in ((0,"lower"),(2,"upper"))
             for s in ((0,0,0),(-1,0,0),(0,-1,0))]
    pairs = [(0,2),(1,3)] if registry == "AA" else [(1,2)]
    return model, bonds + [Bond(i,j,role="vertical") for i,j in pairs]


def spectrum(model, bonds, q, gamma=.25):
    """Dimensionless energies at k = (4 pi / (3 sqrt(3)) + q, 0, 0)."""
    q = np.asarray(q, float)
    kx = 4*np.pi/(3*np.sqrt(3)) + q
    h = np.zeros(q.shape + (4,4), complex)
    for e in bonds:
        strength = gamma if e.role == "vertical" else 1.
        v = -strength*np.exp(1j*kx*model.displacement(e)[0])
        h[...,e.i,e.j] += v
        h[...,e.j,e.i] += np.conjugate(v)
    return np.linalg.eigvalsh(h)


INK = "#162741"
LOW = "#DD8427"
HIGH = "#257DA7"
V = "#953358"
STYLES = {"lower":dict(color="#AE621D",lw=1.55),
          "upper":dict(color="#195B7B",lw=1.55),
          "vertical":dict(color=V,lw=1.28,ls=(0,(3,1.8)))}


def view(ax, model, bonds, plan):
    if plan:
        opts = dict(elevation=90,azimuth=0)
        select = lambda p,i,c: abs(p[0])<2.68 and -.56<p[1]<3.57
        radii = {"lower":.248,"upper":.145}
    else:
        opts = dict(elevation=18,azimuth=-8)
        select = lambda p,i,c: abs(p[0])<4.37 and -1.08<p[1]<3.56
        radii = .19
    draw_structure(ax, model,bonds, keep=select,
                   cells=product(range(-5,6), range(-5,6), (0,)),
                   colors={"lower":LOW,"upper":HIGH}, radii=radii,
                   shade=not plan,bond_styles=STYLES,show_cell=(0,1) if plan else (),**opts)
    if plan:
        ax.set(xlim=(-3.1,3.1),ylim=(-.86,3.86))
    else:
        ax.set(xlim=(-5.30,4.90),ylim=(-.91,3.90))


def make():
    fig = plt.figure(figsize=(179.25/25.4, 87/25.4))
    def panel(x,y,w,h):
        return fig.add_axes([x/179.25,1-(y+h)/87,w/179.25,h/87])
    for row,reg in enumerate(("AA","AB")):
        model,bonds = honeycomb(reg)
        shift = 36.8*row
        ax = panel(.45,8.7+shift,77,34)
        view(ax,model,bonds,False)
        ax.text(.01,.988,"("+("a","b")[row]+")  "+reg,transform=ax.transAxes,
                weight="bold",va="top",color=INK,fontsize=9.3)
        top=panel(78.5,8.7+shift,39.2,34)
        view(top,model,bonds,True)
        band=panel(132.6,9.9+shift,44.6,30.95)
        q=np.linspace(-.285,.285,601)
        for col in spectrum(model,bonds,q,gamma=0.)[:,[0,3]].T:
            band.plot(q,col,color="#88929B",lw=.87,ls=(0,(3,2)))
        for col in spectrum(model,bonds,q).T:
            band.plot(q,col,color=V,lw=1.08)
        band.axhline(0,color="#B1BDC3",lw=.61,zorder=0)
        band.set(xlim=(-.285,.285),ylim=(-.77,.77),xticks=[-.2,0,.2],
                 yticks=[-.5,0,.5],ylabel=r"$E/t$")
        band.tick_params(which="both",direction="in",top=True,right=True,
                         labelbottom=bool(row),pad=2.2)
        band.minorticks_on()
        if row:band.set_xlabel(r"$(k_x-K_x)\,a$",labelpad=1)
    def legend(x, line, text):
        line.set_transform(fig.transFigure)
        fig.add_artist(line)
        fig.text(x/179.25,1-4.4/87,text,va="center",fontsize=8.5,color=INK)
    def stroke(x,c,ls):
        return Line2D([(x-8)/179.25,(x-1.6)/179.25],[1-4.4/87]*2,
                      color=c,lw=1.23,ls=ls)
    for x,c,name in ((8,LOW,"Layer 1"),(28,HIGH,"Layer 2")):
        legend(x,Line2D([(x-3)/179.25],[1-4.4/87],color=c,marker="o",markersize=6.4,
                        markeredgewidth=.5,markeredgecolor=INK),name)
    for x,c in ((42,STYLES["lower"]["color"]),(45.2,STYLES["upper"]["color"])):
        line=Line2D([x/179.25,(x+3.2)/179.25],[1-4.4/87]*2,
                    color=c,lw=1.55,solid_capstyle="butt",transform=fig.transFigure)
        fig.add_artist(line)
    fig.text(50/179.25,1-4.4/87,r"$t$",va="center",fontsize=8.5,color=INK)
    legend(66,stroke(66,V,(0,(3,1.8))),r"$t_{\perp}$")
    fig.text(98/179.25,1-4.4/87,r"Projection along $z$",va="center",
             ha="center",fontsize=8.5,color=INK)
    legend(138.5,stroke(138.5,"#88929B",(0,(3,2))),r"$t_\perp=0$")
    legend(161,stroke(161,V,"-"),r"$t_\perp=t/4$")
    return fig


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out",type=Path,required=True)
    args=ap.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    with mpl.rc_context({"font.family":"STIXGeneral","mathtext.fontset":"stix",
                         "axes.edgecolor":INK,"axes.labelcolor":INK,"axes.linewidth":.67,
                         "axes.labelsize":9.8,"axes.labelpad":1.9,
                         "xtick.labelsize":8.5,"ytick.labelsize":8.5,
                         "xtick.color":INK,"ytick.color":INK,
                         "pdf.fonttype":42,"path.simplify":False}):
        fig=make()
        fig.savefig(args.out/"structure.pdf",metadata={"CreationDate":None})
        fig.savefig(args.out/"structure.png",dpi=300)
        plt.close(fig)


if __name__=="__main__":
    main()
