# Response laws, physical insets and phase boundaries

Begin with the distinction the reader needs to resolve. A comparison of specified operating conditions can suffice for a claim about those conditions. If their evolution matters, cover the full relevant range and refine where the predictions diverge. Use the appropriate criterion to interpret an apparent change of regime. See [what the reader can decide](mechanism-evidence.md#what-can-the-reader-decide).

[Plan the physical evidence and compute what is missing](mechanism-evidence.md#develop-the-evidence-the-argument-needs) within the study. Set the range from the physical scales and the comparison. Resolve changes inside the interval and check both sides of a proposed boundary before selecting representative points. The examples below are optional.

Run `python scripts/demo_response.py --out examples` to reproduce two independent teaching figures at 86.46 × 81 mm as PDF and PNG. Both use `scripts/response_views.py`. Their observables, layout and model assumptions belong to these examples alone.

## Field response and a calibrated inset

`response.pdf` uses a simulated gap with mean $\Delta(B)=\Delta_0+\kappa B^2$, $\Delta_0=1.2$ meV and $\kappa=0.072$ meV/T$^2$. One independent Gaussian acquisition at each of 25 imposed fields from 0 to 6 T has a common noise standard deviation of 0.075 meV. The fit estimates the variance from residuals. The inset resolves the weak low-field shift. The even law is assumed here. A symmetry test would require signed fields and a model allowing odd terms.

- `gaussian_mean_fit(x, observations, grid, basis=..., noise_model="iid_gaussian", independent_unit=...)` accepts a prespecified full-rank linear design. `basis(v)` returns one row per coordinate with fixed columns, here $1,B^2$. Supply an intercept when appropriate. The display grid stays inside observed support. Evaluate disconnected regimes separately.
- With fixed design $X$, independent homoscedastic Gaussian errors and a correct mean law, the pointwise interval at row $z$ is $z\hat\beta \pm t_{1-\alpha/2,n-p}\,s\sqrt{z(X^\mathsf{T}X)^{-1}z^\mathsf{T}}$, where $s^2=\mathrm{RSS}/(n-p)$. The default `level=.95` covers the conditional mean at a chosen field. Prediction of a new observation and simultaneous coverage require different intervals.
- Verify independence and model assumptions from provenance. A declared noise model cannot establish either. Deterministic sweeps, boundary twists and numerical tolerances supply no random draws. Show their physical dependence directly. Correlated trajectories, heteroscedastic errors, uncertain fields and model selection require a different inference procedure.
- `plot_mean_fit` returns handles for observations, mean and interval. Use the interval only when the inference matters. For a local feature, set parent limits and call `linked_zoom(ax, draw, bounds=..., xlim=..., ylim=...)`. Reuse a drawing callback with identical arrays, units, normalization and colors. Bounds use parent axes fractions, limits use physical coordinates. Inspect connectors and tick labels at print size. Collect finer data when a zoom would only enlarge a gap.

## Three distinct phase views

1. `phase_grid` draws rectangular cells with explicit physical edges. Row $j$ indexes $y$, column $i$ indexes $x$. Supply either a measured or computed scalar field, or phase codes with `categories={code: (name, color)}` from a justified classifier. Mask missing and ambiguous cells. Use the returned legend handles to identify unresolved regions. A finite-system response map alone does not establish thermodynamic phases.
2. `analytic_boundary` evaluates a supplied relation over one connected validity interval per call. Mark the physical criterion and limits. For an unknown boundary, target competing states, bracket crossings and inspect size dependence before assigning a line.
3. `schematic_phase` draws a clearly labeled qualitative sketch on separate axes without numerical ticks. Paths and label positions are fractions of the drawing area. Keep hypothetical topology distinct from computed thresholds.

### Normalization in `phase.pdf`

Minimize a dimensionless zero-field Landau free energy $F=r m^2/2+u m^4/4+m^6/6$ over a real scalar $m$. The sextic coefficient is fixed to one in this convention. Color shows the absolute global minimizer $|m|$ on a fixed scale from 0 to 1.6. Each of 400 × 450 cells samples its center on $u\in[-2,2]$, $r\in[-1,1.25]$. The PDF rasterizes only dense field shading and retains vector boundaries and labels.

For $q=m^2>0$, stationarity gives $r+uq+q^2=0$. For $u<0$, equality with $F(0)$ gives $q=-3u/4$ and $r_c=3u^2/16$. The solid line marks this coexistence condition. For $u\ge0$ the onset is continuous at $r_c=0$, with the tricritical point at the origin. Below $r_c$, $|m|=\sqrt{(\sqrt{u^2-4r}-u)/2}$. Elsewhere the code chooses zero, including exact coexistence where the ordered minima are also stable. These results describe the stated polynomial at mean-field level.
