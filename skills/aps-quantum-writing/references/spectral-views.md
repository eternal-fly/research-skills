# Resolving a spectral mechanism

Use this when line locations, intensities or their evolution distinguish physical explanations. Choose the observables before the layout. The model below is an independent tutorial. Neither its panel count nor its geometry carries over by default.

Use the following options only when this relationship belongs to the current claim. [Start with the existing record](mechanism-evidence.md#start-inside-the-study). A recipe describes how to resolve a specific ambiguity. It does not add a new study to a figure request.

For an example of moving from a weak peak to its dispersion, see [angle-resolved spectra in hBN](field-matter.md#phonon-dispersion-and-stacked-spectra). The same paper pairs a different set of spectra with linewidths to explain broadening.

## Select a diagnostic for the observed feature

- Is a branch missing, or does the probe have vanishing overlap with it? Solve for the eigenstates or the operator-resolved response across the relevant interval. Compare unweighted poles with matrix elements in the same sectors and units. Identify a selection rule, a controlled change of probe, or equivalent momenta that separate the explanations. An integrated window alone cannot identify which pole moved or lost weight.
- Can the observed doublet be explained by finite resolution? Retain the pole list or raw spectra. Compare splittings to a calibrated response, and show a local cut through the ambiguous region. With unknown resolution, state what would be resolved for specified widths. A chosen kernel gives no intrinsic lifetime.
- Does the proposed switch survive a level crossing? Refine on both sides, tag symmetry sectors and use projector sums for unresolved degenerate subspaces. Sorting by energy alone can silently exchange identities. Retain negative results when the distinction fails.
- Recover or derive the diagnostic first. Run a missing calculation only if the same inference needs it and the task permits it. Otherwise describe the missing operator, control, range, outputs and discriminating observation. Preserve only the supported claim in the draft. If a diagram or an analytic limit settles the point, a dense map can be redundant.

Choose a map for evolution over a sampled domain, offset traces for local shapes, and line areas for discrete transitions. For measured spectra use the original bins and response model. For integrated counts convert to densities with the actual bin widths before comparing heights. A systematic scan is distinct from a set of statistical replicates.

## Minimal calls

Import `scripts/spectral_views.py` with `scripts` on the Python path. Suppose `poles[i]` and `areas[i]` store one full line list at each ascending control `u[i]`, all in consistent units. `E` is the common increasing evaluation grid, `fwhm` a specified width, and `ax0` through `ax2` existing Matplotlib axes. Supply actual cut indices and fixed comparison limits.

```python
import numpy as np
from matplotlib.colors import Normalize
from spectral_views import broaden, sticks, spectral_map, offset_spectra

rows = [broaden(E, poles[i], areas[i], fwhm=fwhm, kernel="gaussian")
        for i in range(len(u))]
Z = np.stack([row.density for row in rows])
norm = Normalize(vmin=0, vmax=common_max)
mesh, guides = spectral_map(ax0, E, u, Z, norm=norm, cmap="inferno", cut_indices=cuts)
ax0.figure.colorbar(mesh, ax=ax0, label=density_label)
levels, lines = offset_spectra(ax1, E, u, Z, offset=step, cut_indices=cuts,
                               label_fmt="{:.3g}")
i = cuts[0]
sticks(ax2, poles[i], areas[i], color="0.2", linewidth=0.8)
```

- Pass integrated line weights. For FWHM \(d\), the unit-area Lorentzian is \(\gamma/[\pi(x^2+\gamma^2)]\) with \(\gamma=d/2\). The Gaussian is \(\exp[-x^2/(2\sigma^2)]/(\sigma\sqrt{2\pi})\) with \(\sigma=d/\sqrt{8\ln2}\). Here \(x\) measures displacement from each pole. A vector of widths must align with the poles. Keep outside poles whose tails reach the window. Neither kernel enforces positivity of the energy coordinate or detailed balance.
- Compare `total_weight` with `window_weight` for truncation and `window_weight` with `grid_weight` for numerical quadrature. The former two are whole-line and analytic finite-window integrals. The last is the trapezoidal estimate. The helper never rescales truncated tails. For genuinely signed terms use `signed=True` and inspect `fraction_in_window` per line because positive and negative tails can cancel. Combine coherent amplitudes before squaring when the probe requires interference.
- `spectral_map` takes an array of shape `(len(u), len(E))`. It draws a cell at each sample, with midpoint edges clipped to the evaluated range by default. Pass actual `control_edges` and `energy_edges` for bins. Mask missing samples explicitly or split unsampled gaps. Split forward and reverse branches. Use common limits and state nonlinear color transforms. A sparse set of endpoints warrants discrete comparisons until the intervening response has been evaluated.
- Use the same `cuts` and `Z` on both views. Offset traces retain their amplitudes. Vertical positions encode row order with an additive shift. Give control units, the shift and an intensity reference. Replace `label_fmt` if nearby controls round to identical strings. For a purely discrete source the vertical unit of `sticks` is weight, while the profile uses weight per energy.

## Worked calculation — brightness across repeated zones

Run `python scripts/demo_spectra.py --out figures` from the package root. It writes `spectra.pdf` and `spectra.png` at 179.25 × 98 mm. In the PDF the dense field is rasterized at 480 dpi. Curves, fills, guides and text retain vector geometry. The PNG preview is 300 dpi.

**Question.** If two wavevectors have identical mode energies, why can a different branch dominate the observed response? Energies alone leave the probe overlap undetermined.

**Calculation.** An ideal infinite one-dimensional harmonic chain has sites at \(na\) and \(na+a/2\), masses \(m_A\) and \(r m_A\), and identical nearest-neighbor springs \(K\). For the mass-normalized displacement \(u_{ns}=e_s \exp[iQ(na+\tau_s)]/\sqrt{m_s}\), the two neighbors contribute phases \(\exp(\pm iQa/2)\). In units of \(K/m_A\) the dynamical matrix is

\[
D(Q)=\begin{pmatrix}
2 & -2\cos(Qa/2)/\sqrt r\\
-2\cos(Qa/2)/\sqrt r & 2/r
\end{pmatrix},\qquad
E_\nu=10\,{\rm meV}\sqrt{\lambda_\nu(D)} .
\]

Here \(r=1.5\) and \(\hbar\sqrt{K/m_A}=10\,{\rm meV}\) are illustrative parameters. Compute the eigenvectors at 501 points in \(0\le Qa/\pi\le2\). For the Fourier component of the linearized mass current, \(\sum_{ns} m_s\dot u_{ns}\exp[-iQ(na+\tau_s)]\), the projection onto a unit mass-weighted velocity mode uses \(f=(1,\sqrt r)^T/\sqrt{1+r}\). The normalized geometric weight \(W_\nu=|f^\dagger e_\nu|^2\) sums to one by completeness. This projected mode density includes the zero-frequency translation. It omits occupation and experimental scattering factors. In a different Bloch basis, transform the probe and eigenvectors together.

**Discriminator.** Adding \(2\pi/a\) changes the sign of the off-diagonal entry. The eigenvalues repeat, but the relative basis phase reverses. At \(Q=0\) the optical vector is orthogonal to \(f\). At \(2\pi/a\), its weight is \(4r/(1+r)^2=0.96\). A dark optical line can therefore coexist with an optical eigenmode. For \(r=1\) the zone-edge degeneracy makes the individual branch weights basis dependent, so this example excludes that case.

**Caption for this example.** Transfer of mass-current projection between the acoustic and optical branches of a harmonic chain. (a) \(A(Q,E)=\sum_\nu W_\nu L(E-E_\nu)\) with a visualization Lorentzian of 0.8 meV FWHM and a common power-law color scale (exponent 0.55). Dashed guides locate the cuts in (c). (b) Exact acoustic (solid blue) and optical (dashed orange) weights before broadening. (c) Black curves show the total response at the indicated momenta, offset by \(1\,{\rm meV}^{-1}\) per trace. Blue and orange fills identify the component profiles. The vertical bar gives the intensity scale.

The window from −1 to 21 meV with 0.02 meV spacing retains about 87.3–97.7% of the broadened area across momentum. The negative-energy tails arise from display broadening. Panel (b) uses the eigenvectors directly, avoiding a spurious momentum dependence from truncating integrals. For small splittings or linewidth claims, show the unbroadened or independently resolved data needed to support that inference.
