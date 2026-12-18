# Scientific examples and manuscript audit

Run `python scripts/plot_examples.py --out figures` with NumPy and Matplotlib. The script writes two fully vector PDFs and matching 300 dpi PNGs. The PDFs measure 85 × 94 mm and 85 × 113 mm. Place them at natural size. The data are analytical or simulated. No measurements enter either figure.

## Avoided crossing

**Caption.** (a) Spectral density projected onto the positive eigenstate of σ_z for H = (δ/2)σ_z + gσ_x, with g = 1 meV. Each pole carries a unit-area Lorentzian weighted by its projection probability. The imposed half width at half maximum is Γ = 0.22 meV. (b) The white dashed cut at δ = 0 on the same energy axis. Vertical guides mark the exact poles at ±1 meV. The arrow measures their separation.

**Construction.** For R = √[(δ/2)² + g²], the poles ±R have weights (1 ± δ/(2R))/2. Evaluate the weighted sum of Γ/[π((E ∓ R)² + Γ²)] on 801 energies and 601 detunings. A common linear color scale with 96 intervals preserves changes in spectral weight. The cut uses the analytic density before color quantization. Broadening can merge peaks even at finite splitting. Extract the gap from the poles and check sensitivity to Γ before interpreting maxima. The displayed energy window omits Lorentzian tails.

## Matched search budgets

**Caption.** (a) Median best circular error over 128 independent simulated target angles at each evaluation budget B. Both axes are logarithmic. (b) Empirical cumulative distribution of paired errors at B = 32. Positive differences favor the grid. The dot gives F(0) = 44/128. The grid wins 84 pairs, with no ties. The median paired difference is +1.28°, whereas the difference of medians is +1.46°.

**Sampling and limits.** NumPy PCG64 with seed 20261215 draws 128 targets uniformly on [0°, 360°), then an independent 128 × 64 array of uniform probes in row order. On the same target, compare the first B random probes with the B angles 360°k/B for k = 0, …, B − 1. Each method returns its smallest wrapped absolute error. Budgets double from 2 to 64. Both candidate sets are nested, so observations across budgets are dependent. The empirical steps preserve losses as well as wins. They describe sample variation, with no confidence claim. Equal probe counts do not imply equal runtime. This noiseless circular task favors regular coverage and cannot establish an advantage for general optimization.

## Alternative view of the same search data

Run `python scripts/paired_violin.py --out figures`. Compare scaled distributions if tail behavior across budgets matters. For B = 8, 16, 32, 64 divide the paired random-minus-grid error by the grid's worst possible error of 180°/B. The scaled difference is bounded by −1 and B. The dashed zero line separates methods. White dots are medians and the thick segments show the interquartile range. Each column uses the same 128 targets and has equal peak width. A Gaussian kernel with bandwidth 0.24 in normalized units reflects at both physical boundaries. These are descriptive densities. The empirical CDF is preferable for counting losses. Re-render at bandwidths 0.16 and 0.36 and check actual ranks before describing shape. Do not infer populations from small bumps, independence across budgets or a confidence statement from these shapes. Do not include both summaries by habit.

## Decide before drawing

If an allocation record would help, adapt the [example](../assets/planning/evidence.example.json). The following commands are optional.

~~~sh
python scripts/check_evidence.py assets/planning/evidence.example.json
python scripts/check_evidence.py my-allocation.json --root manuscript
python scripts/validate_figure_plan.py my-figure.json
~~~

The detailed `--strict` format names the question, supported answer, closest comparison, coverage and article route. Each item describes its result, the effect of removal, destination, location, uncertainty, purpose and whether omitting it changes the answer. A main figure also needs a comparison, why visual axes matter, a figure ID, a physical one-column trial and form-specific evidence. Each independently chosen display within a shared figure may have its own item using the same figure ID and width. Read the enumerated choices in [the checker](../scripts/check_evidence.py). User-specified wide placement can waive the repair trial. Record it verbatim in the single-trial field and set user_wide to true. The interface models one and two columns only. Other explicitly requested layouts need a manual geometry check.

The delivery option checks for local artifacts inside the supplied root. Reference a delivered local index for an external archive. Read each destination and cross-reference to verify its contents. A file existence test cannot establish what the file says. These are internal checks. Do not append the records to a manuscript. The examples are teaching cases, not publishable results.
