"""Analytic teaching example. No material data. Run with --out DIRECTORY."""
from argparse import ArgumentParser
import json
from pathlib import Path

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.ticker import AutoMinorLocator, NullLocator
from matplotlib.colors import Normalize
from scipy.integrate import trapezoid

if __package__:
    from .aps_figure_style import style, size, export
    from .plot_examples import poles, spectrum
    from .spectral_views import spectral_map
else:
    from aps_figure_style import style, size, export
    from plot_examples import poles, spectrum
    from spectral_views import spectral_map


G, GAMMA = 1.0, .22  # meV, coupling and Lorentzian half width
INK, GREY = "#132430", "#566A77"
LOWER, UPPER = "#AE441D", "#075694"
D = np.linspace(-5, 5, 501)
ENERGY = np.linspace(-3.5, 3.5, 1401)
CUTS = [-3., 0., 3.]


def components(detuning):
    """Projected lower and upper features, with exact residues before display."""
    return [w * GAMMA / np.pi / ((ENERGY-e)**2 + GAMMA**2)
            for e, w in poles(detuning, G)]


def scan(detuning=D, energy=ENERGY):
    """Resolve every control-energy pair, including the bare degeneracy."""
    # The uncoupled projected state has exactly one unit-residue pole.
    bare = (GAMMA/np.pi) / ((energy[None, :] - detuning[:, None]/2)**2 + GAMMA**2)
    mixed = spectrum(energy[None, :], detuning[:, None], G, GAMMA)
    return bare, mixed


def window_integral(d, uncoupled):
    """Exact spectral weight within the plotted window, including Lorentzian tails."""
    terms = [(d/2, 1.)] if uncoupled else poles(d, G)
    return sum(w * (np.arctan((ENERGY[-1]-e)/GAMMA)
                   - np.arctan((ENERGY[0]-e)/GAMMA)) / np.pi for e, w in terms)


def check_scan(fields):
    """Test convergence of finite-window integrals separately from the exact gap."""
    delta2 = np.linspace(D[0], D[-1], 2*len(D)-1)
    energy2 = np.linspace(ENERGY[0], ENERGY[-1], 2*len(ENERGY)-1)
    fine = scan(delta2, energy2)
    summary = dict(grid=[len(D),len(ENERGY)], refined_grid=[len(delta2),len(energy2)],
                   detuning_meV=[float(D[0]),float(D[-1])],
                   energy_meV=[float(ENERGY[0]),float(ENERGY[-1])],
                   coupling_meV=[0.,G], lorentzian_hwhm_meV=GAMMA)
    levels = poles(D,G)
    gap = levels[1][0] - levels[0][0]
    summary['minimum_gap_meV'] = float(gap.min())
    summary['at_detuning_meV'] = float(D[np.argmin(gap)])
    np.testing.assert_allclose(gap.min(), 2*abs(G))
    for n, name in enumerate(['uncoupled','coupled']):
        field = fields[n]
        np.testing.assert_allclose(field, fine[n][::2,::2], atol=2.e-14)
        np.testing.assert_allclose(field, field[::-1,::-1], atol=2.e-14)
        err = np.max(abs(trapezoid(field, ENERGY, axis=1)-window_integral(D,n==0)))
        refined = np.max(abs(trapezoid(fine[n], energy2, axis=1)-window_integral(delta2,n==0)))
        if not (refined < err and err < 1.e-5):
            raise ValueError('Resolve the finite-window integral before exporting.')
        summary[name] = dict(max_window_error=float(err), refined_max_window_error=float(refined))
    return summary


def map_figure(fields):
    """Use the same color limits and units for the two control settings."""
    width, height = 179.25, 77.0
    fig = plt.figure(figsize=size('prb',width,height),dpi=180)
    norm = Normalize(0, 1.5)
    for n, x in enumerate((12.1, 88.85)):
        left=x/width
        a = fig.add_axes([left,12.8/height,71.7/width,55.6/height])
        indices = [np.flatnonzero(D==value).item() for value in CUTS] if n else []
        mesh, guides = spectral_map(a, ENERGY, D, fields[n], norm=norm, cmap='magma',
                                    cut_indices=indices, cut_style={'alpha':.56,'lw':.63})
        a.set(xticks=[-4,-2,0,2,4],yticks=range(-3,4),xlabel=r'Detuning $\delta$ (meV)')
        a.tick_params(which='both', color='white')
        a.xaxis.set_minor_locator(AutoMinorLocator(2))
        a.yaxis.set_minor_locator(AutoMinorLocator(2))
        fig.text(left,1-4.3/height,'(b)' if n else '(a)', family='DejaVu Sans',
                 weight='bold',fontsize=9.45,va='center')
        fig.text((x+7.2)/width,1-4.3/height,
                 r'Coupled, $g=1$ meV' if n else r'Uncoupled, $g=0$', fontsize=9.95,va='center')
        if not n:
            a.set_ylabel(r'Energy $E$ (meV)')
        else:
            a.tick_params(labelleft=False)
            a.annotate('',(0,G),(0,-G),arrowprops=dict(arrowstyle='<->',lw=1.0,
                       color='white',shrinkA=0,shrinkB=0,mutation_scale=9.4))
            a.text(.39,0,r'$2g$',color='white',va='center')
    cbax=fig.add_axes([163.3/width,12.8/height,3.1/width,55.6/height])
    bar=fig.colorbar(mesh,cax=cbax,ticks=[0,.5,1,1.5],format='{x:g}')
    cbax.yaxis.set_minor_locator(NullLocator())
    cbax.tick_params(pad=3.3,length=2.0)
    fig.text(163.5/width,1-4.3/height,r'$A_1$ (meV$^{-1}$)',va='center',ha='center',fontsize=9.5)
    return fig


def plot(fields=None):
    if fields is None:
        fields = scan()
    width, height = 179.25, 98.
    fig = plt.figure(figsize=size('prb', width, height), dpi=180)

    def axes(x, y, w, h, letter, title):
        a = fig.add_axes((x/width, 1-(y+h)/height, w/width, h/height))
        a.text(0, 1+3.75/h, f'({letter})', transform=a.transAxes,
               fontweight='bold', family='DejaVu Sans', fontsize=9.45, va='center')
        a.text(7.2/w, 1+3.75/h, title, transform=a.transAxes, fontsize=9.95, va='center')
        for axis in (a.xaxis, a.yaxis):
            axis.set_major_formatter('{x:g}')
            axis.set_minor_locator(AutoMinorLocator(2))
        return a

    bands = axes(14.8, 8, 75.55, 44, 'a', r'Level repulsion at $g=1$ meV')
    weights = axes(14.8, 59.3, 75.55, 26, 'b', 'Weight on state 1')
    lines = axes(101.05, 8, 75.45, 77.3, 'c', 'Projected spectra')
    (em, wm), (ep, wp) = poles(D, G)
    bands.set(xlim=(-5, 5), ylim=(-3.15, 3.15), yticks=[-2,-1,0,1,2],
              ylabel=r'Energy $E$ (meV)')
    weights.set(xlim=(-5,5), ylim=(-.06,1.06), yticks=[0,.5,1],
                ylabel=r'$|\langle 1 | \pm \rangle|^2$', xlabel=r'Detuning $\delta$ (meV)')
    for a in [bands, weights]:
        a.set_xticks([-4,-2,0,2,4])
        a.yaxis.set_label_coords(-.123, .5)
        for v in CUTS:
            a.axvline(v, color='#A5B4BA', ls=(0,(1.6,2.45)), lw=.6, zorder=.3)
    bands.tick_params(labelbottom=False)
    for bare in [-D/2, D/2]:
        bands.plot(D, bare, ls=(0,(3.6,2.4)), color='#6A7B80', lw=.84)
    for e, w, col, shape in [(em,wm,LOWER,'-'),(ep,wp,UPPER,(0,(5.4,1.5)))]:
        bands.plot(D, e, color=col, ls=shape, lw=1.3)
        weights.plot(D, w, color=col, ls=shape, lw=1.3)
        for v in CUTS:
            k = np.flatnonzero(D==v).item()
            for a, val in [(bands, e[k]), (weights, w[k])]:
                a.plot(v, val, marker='o', color=col, ms=3.9, mew=.5, mec="white", zorder=4)

    bands.annotate('', (0,G), (0,-G), arrowprops=dict(arrowstyle='<->', lw=.9,
                   color=INK, shrinkA=1.2, shrinkB=1.2, mutation_scale=9.5))
    bands.text(.82,.00,r'$2g$', va='center', fontsize=9.9)
    bands.annotate('$g=0$',(-3.9,-1.95),(-4.61,-.15),ha='left',va='center',
                   arrowprops=dict(arrowstyle='-',lw=.65,color=GREY), color=GREY)
    weights.text(-4.6,.55,'Lower',color=LOWER,ha='left',va='center')
    weights.text(4.6,.55,'Upper',color=UPPER,ha='right',va='center')
    weights.plot(0, .5, 'o', ms=3.4, mec='white', mew=.5, mfc=INK, zorder=7)
    # Identical ordinate scale in all cuts. Each offset is purely vertical.
    step = 1.66
    lines.set(xlim=(-3.5,3.5), ylim=(-.12, 2*step+1.63),
              xticks=[-3,-2,-1,0,1,2,3], yticks=[],
              xlabel=r'Energy $E$ (meV)', ylabel=r'Offset $A_1(E)$ (meV$^{-1}$)')
    for i, v in enumerate(CUTS):
        h0 = step*(2-i)
        lo,hi = components(v)
        z = fields[1][np.flatnonzero(D == v).item()]
        np.testing.assert_allclose(lo+hi,z,rtol=2.e-15,atol=1.e-15)
        lines.axhline(h0, lw=.5, color='#9DABB1', zorder=.1)
        lines.fill_between(ENERGY,h0,h0+lo,color='#E8AA8F',lw=0,zorder=.3)
        lines.fill_between(ENERGY,h0+lo,h0+z,color='#A8CBE4',lw=0,zorder=.3)
        lines.plot(ENERGY,h0+z,color=INK,lw=1.03)
        for (e, _), co in zip(poles(v,G),[LOWER, UPPER]):
            lines.plot(e, h0+spectrum(e,v,G,GAMMA),'o',ms=4.1,mec=co,mfc=co,mew=.4)
        anchor = -3.24 if v>0 else 3.24
        signed = ['-3','0','+3'][i]
        lines.text(anchor,h0+1.26,rf'$\delta={signed}$ meV',ha='left' if v>0 else 'right',
                   va='center',fontsize=9.5)
    bare = fields[0][np.flatnonzero(D==0).item()]
    lines.plot(ENERGY, step+bare,color=GREY,lw=.97,ls=(0,(3,2.35)),zorder=2)
    lines.annotate(r'$g=0$',(-.15,step+.987),(-1.49,step+1.32),va='center',ha='center',
                   color=GREY, arrowprops=dict(arrowstyle='-',color=GREY,lw=.64))
    lines.plot([2.16,2.16],[3.54,4.04],lw=.9,color=INK)
    for level in [3.54,4.04]:
        lines.plot([2.07,2.25],[level,level],lw=.9,color=INK)
    lines.text(2.37,3.79,'0.5',va='center',ha='left')
    return fig


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--save-data', action='store_true', help='save the sampled arrays in NPZ format')
    opts = parser.parse_args()
    fields = scan()
    stats = check_scan(fields)
    opts.out.mkdir(exist_ok=True, parents=True)
    (opts.out/'scan-checks.json').write_text(json.dumps(stats,indent=2)+'\n')
    if opts.save_data:
        np.savez_compressed(opts.out/'spectra.npz', detuning=D, energy=ENERGY,
                            bare=fields[0], coupled=fields[1],
                            coupling=G, hwhm=GAMMA, poles_and_weights=poles(D,G))
    with style(preset="paper",rc={"path.simplify":False}):
        maps = map_figure(fields)
        export(maps,opts.out/'gap-scan',dpi=360)
        plt.close(maps)
        fig = plot(fields)
        export(fig,opts.out/'gap-control',dpi=300)
        plt.close(fig)


if __name__=='__main__':
    main()
