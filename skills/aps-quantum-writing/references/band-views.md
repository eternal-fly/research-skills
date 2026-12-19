# What changes where the branches meet?

Use this route when branch location, wave-function character or momentum-space connectivity could distinguish explanations. Choose the view that resolves the ambiguity. A dispersion alone can locate an avoided crossing. A statement about orbital exchange also needs wave functions or equivalent projectors. A claim about what survives away from a symmetry line needs independent momentum coverage.

[Plan the physical evidence and compute what is missing](mechanism-evidence.md#develop-the-evidence-the-argument-needs) within the study. Compute the momentum range and state information needed to test the claim. A high-symmetry path cannot establish a global minimum if off-path extrema are possible. The examples below are optional.

## Decide what to compute

| Reader's question | Calculation that could resolve it | Physical comparison |
|---|---|---|
| Is the apparent splitting resolved? | Locate the candidate crossing, evaluate both branches on a finer local path and follow any displacement off that path. | Compare the local minimum separation with a symmetry-allowed control in the same cell. Distinguish direct splitting from an indirect gap. |
| Which states mix? | Recover eigenvectors and a defined projection metric. At crossings examine overlaps or degenerate subspaces. | Follow the same projector on both sides of the feature and compare to the unmixed limit. |
| Does a level still cross the bands elsewhere? | Compute band energies on a reciprocal plane at a documented energy reference. Refine cells near narrow pockets or saddle points. | Pair the relevant path with a level set on the same energy scale. For a 3D gap claim survey the full zone or give a bound. |
| How does tuning change the connectivity? | Sample the tuning variable on both sides of the suspected change, testing whether the chemical potential must move at fixed filling. | Compare matched sections and show a critical cut only where it clarifies the change. |

Use the actual crystal, symmetry convention and Hamiltonian. Validate any interpolation model in the relevant window. A boundary-twist grid is a distinct parameter space unless a momentum mapping has been established. If the appropriate degree of freedom is a many-body excitation, ask for its dispersion or momentum-resolved response. Do not manufacture Bloch bands from a list of cluster levels. Document missing inputs and limit the conclusion if the calculation cannot be performed.

## Plot from your own arrays

[band_views.py](../scripts/band_views.py) uses NumPy and Matplotlib. With `scripts` on the import path, the following calls accept precomputed data. Select ordinary or weighted lines according to the claim.

```python
from band_views import k_path, plot_bands, plot_fat_bands, isoenergy_contours

path = k_path(segments, label_pairs, reciprocal=B)
path.decorate(ax)
plot_bands(ax, path, E_reference, colors="#818D95", lw=.8, ls="--")
plot_fat_bands(ax, path, E, P, orbital=projector_name,
               colors=branch_colors, base_pt=.65, extra_pt=3.10)
sets = isoenergy_contours(plane_ax, qx, qy, E_plane, level=E_cut,
                          colors=branch_colors)
```

- Each path segment is an ordered `(n, dimension)` array. Use endpoint label pairs from the same convention. For reduced coordinates provide reciprocal vectors as rows of `B`, including the chosen factor of $2\pi$. For Cartesian momenta omit `reciprocal`. Unwrap the intended path before measuring distance. Each segment carries both endpoints, including a repeated node at a join. A jump has zero intervening length, a split tick and no connecting line. Energy arrays must follow that stacking order, with shape `(sum(n), bands)`. The helper never sorts bands. State how band identity was tracked.
- Give `P` the same shape as `E`. Use the probability in a named orthogonal subspace, evaluated with the appropriate overlap metric. Record the basis and projection convention. A subset need not exhaust the wave function. Preserve missing weight and the absolute scale across runs. At exact degeneracies individual state character can depend on the basis choice. Sum over the degenerate space or break the unresolved individual curves. A missing projection breaks the weighted line. Show a thin unweighted trace separately if its energy is known.
- Choose one color string or a color list per band. Width in points is `base_pt + extra_pt * P` using the mean of adjacent endpoint probabilities. A nonzero baseline keeps zero weight distinct from missing data. Add a calibrated width key and the orbital name to the figure. If nearby features merge at print size, reduce the extra width or use a shared color scale.
- Supply a separate `(ny, nx[, bands])` grid on strictly increasing orthogonal Cartesian axes in matching units. State the plane, energy origin and cut. Use the same cell and reference as the path. Transform oblique fractional coordinates into the intended Cartesian section before sampling. Missing nodes suppress touching cells. A returned `None` means no resolved contour on that grid. At tangencies, extrema and small pockets, inspect the energies directly. Contour segments interpolate between adjacent samples. A fixed-energy cut is a Fermi contour only when the chosen level is the physical chemical potential. A single section cannot establish a 3D surface.

## Worked calculation and figure

Run `python scripts/demo_bands.py --out figures` from the package root. [demo_bands.py](../scripts/demo_bands.py) writes a 179.25 × 76 mm vector `bands.pdf` and a PNG. This original analytic exercise uses no material inputs. Its question is whether a local avoided crossing removes all zero-energy states.

On a square lattice consider two spinless, orthonormal orbitals with allowed real hybridization $V$. Write $x=k_x a$, $y=k_y a$, $v=V/t=0.36$, $\eta=0.22$ and $t>0$. The two dispersions favor perpendicular hopping directions.

\[
H/t=\begin{pmatrix}u&v\\v&w\end{pmatrix},\qquad
u=-2(\cos x+\eta\cos y),\quad w=-2(\eta\cos x+\cos y).
\]

With $m=(u+w)/2$, $d=(u-w)/2$ and $r=\sqrt{d^2+v^2}$, diagonalization gives $E_\pm/t=m\pm r$ and $P_A^\pm=(1\pm d/r)/2$ for $r>0$. On the diagonal joining $X=(\pi,0)$ and $Y=(0,\pi)$, $m=0$ and $d$ changes sign. The minimum splitting is $2V$ at $(\pi/2,\pi/2)$, where both branches have $P_A=1/2$. This motivates the cut. Elsewhere the determinant vanishes on $uw=v^2$. The uncoupled zero-energy lines reconnect and survive away from the diagonal. The path alone would miss how that happens. The program evaluates 401 points per segment and a separate $401\times401$ grid spanning $[-\pi,\pi]^2$.

**Example caption.** Hybridization exchanges orbital character across a direct gap while zero-energy contours remain. (a) Level sets of $E_-$ (blue) and $E_+$ (vermilion) at $E=0$ for $V/t=0.36$ and transverse hopping $0.22t$. The black triangle marks the path in (b). Gray dashes in both panels show the uncoupled orbitals. (b) Band energies along $\Gamma$–$X$–$Y$–$\Gamma$. Linewidth encodes the probability on orbital $A$ as $0.65+3.10P_A$ in points. The arrow marks the local splitting $2V=0.72t$.

For a masked plane, `contour_segments(one_band)` returns the individual pieces from `isoenergy_contours`. Keep the pieces separate when exporting coordinates so the contour cannot jump across a missing region.
