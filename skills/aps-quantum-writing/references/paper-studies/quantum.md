# Quantum measurement, variational algorithms and error correction

Page numbers refer to the linked APS journal PDFs, counting the title page as page 1. The figure lists cover every numbered main-text figure. A continued figure counts once. Use these layout choices as examples.

## System characterization of dispersive readout in superconducting qubits

D. Sank et al., *Phys. Rev. Applied* **23**, 024055 (2025). [DOI 10.1103/PhysRevApplied.23.024055](https://doi.org/10.1103/PhysRevApplied.23.024055) · [Published PDF](https://journals.aps.org/prapplied/pdf/10.1103/PhysRevApplied.23.024055)

**Figure locations.** One column holds Figs. 1–2 (pp. 2–3), 3 (p. 5), 5 (p. 6) and 6–7 (p. 7). Figs. 4 and 8 span both columns (pp. 6 and 8).

The abstract opens with readout requirements for error correction and ends with a prediction tested on 54 qubits. The introduction first asks whether component measurements predict system performance. Its closing roadmap names the test and connects the calibrations to processor tuning. Three linewidth estimates expose a twofold spread across resonators. The authors then compare predicted and measured single-qubit readout and close with two open tasks, controlling linewidth variation and validating fast multiplexed operation.

Fig. 2 stacks pulse timing, two purple-to-yellow probability maps with white points and orange fits, then a blue and red overlay. Check panel letters against the final artwork. The overlay is marked (d), although the caption calls it (c). In Fig. 4, three scatterplots with dashed diagonals share the same range. Removing (c) loses the direct comparison between the two Stark-based methods that agree most closely.

Fig. 8 pairs two calibration points. Blue, orange and green cumulative curves distinguish pulse durations, and dashed verticals mark medians. Most relative errors fall within ±10%. The 200 ns data shift toward higher measured signal-to-noise ratios than predicted, especially in (b). For a tolerance claim, show the distribution and retain the troublesome setting. A spread across operating conditions answers a different question from a confidence interval on one fitted parameter.

## Efficient sampling for Pauli-measurement-based shadow tomography in direct fidelity estimation

H. Cha and J. Lee, *Phys. Rev. A* **112**, 032427 (2025). [DOI 10.1103/4pzk-lznf](https://doi.org/10.1103/4pzk-lznf) · [Published PDF](https://journals.aps.org/pra/pdf/10.1103/4pzk-lznf)

**Figure locations.** Both figures span two columns. Fig. 1 occupies the top of p. 3. Fig. 2 starts on p. 8 and continues on p. 9.

The abstract starts from the sample efficiency of Clifford measurements, motivates local Pauli measurements and ends by specifying the preprocessing cost. The introduction illustrates verification with a client checking a prepared state. Its last paragraph names the nonadaptive baseline and connects target-dependent sampling to a modified inversion. After deriving bounds for GHZ, W and Dicke targets, the authors explain why the baseline may beat its own bound. This motivates equal-sample simulations. The discussion traces savings to the estimator and eliminated terms, then leaves calibration under measurement noise open.

Fig. 1 repeats a left-to-right workflow in two rows. Gray boxes in (a) turn pale lavender in (b). Repeating the target symbol above both boxes pinpoints changes to sampling and inversion. Fig. 2 gives GHZ and W one page each, with two precision settings per page and five pairs of bars per setting (3–7 qubits). The blue baseline and orange proposed estimator have overlapping 95% confidence intervals for mean-squared error at three qubits in (a). Removing (d) leaves only GHZ tested at the tighter setting.

The accuracy gain at equal sample counts is more modest than the change in sample bounds suggests. Report both comparisons. Keep the simulated targets explicit. Dicke receives a derivation here, while Fig. 2 tests GHZ and W. Repeat the color key on a continuation page if readers will compare panels out of order.

## Connecting Ansatz Expressibility to Gradient Magnitudes and Barren Plateaus

Z. Holmes et al., *PRX Quantum* **3**, 010313 (2022). [DOI 10.1103/PRXQuantum.3.010313](https://doi.org/10.1103/PRXQuantum.3.010313) · [Published PDF](https://journals.aps.org/prxquantum/pdf/10.1103/PRXQuantum.3.010313)

**Figure locations.** Figs. 1 (p. 2), 2 (p. 7) and 4–5 (p. 9) fit one column. Figs. 3 and 6 span both columns on pp. 8 and 10.

The abstract introduces parametrized circuits through two competing needs, reaching a solution and finding a useful gradient. It ends with numerical scaling and design implications. The introduction opens with hardware constraints. Its last paragraph turns the direction of the inequality into a research question. An upper bound on gradient variance leaves open whether restricting the circuit helps. A commuting circuit provides a counterexample before the theorems. The discussion revisits loose bounds and weaker correlations for global costs, then proposes further tests of parameter sharing and initialization near a solution.

Fig. 3 uses two rows for global and local costs and three columns for depth, parameter sharing and rotation axes. Compare trends vertically and check the log scales before comparing heights. In Fig. 4, colors run from blue to red as the angular range widens. Removing (a), where curves overlap after random initialization, would make the separation in (c) look like a benefit of restriction alone. The ordinate is variance across 1,000 unitaries. Uncertainty in that estimate is a separate quantity.

For a one-sided theorem, give the missing converse its own control. When tightness matters, follow Fig. 5 and plot the bound and numerical estimate on common axes against a dashed exact-design reference. A high rank correlation alone cannot establish tightness.

## Constructions and Performance of Hyperbolic and Semi-Hyperbolic Floquet Codes

O. Higgott and N. P. Breuckmann, *PRX Quantum* **5**, 040327 (2024). [DOI 10.1103/PRXQuantum.5.040327](https://doi.org/10.1103/PRXQuantum.5.040327) · [Published PDF](https://journals.aps.org/prxquantum/pdf/10.1103/PRXQuantum.5.040327)

**Figure locations.** All 16 figures fit one column. Figs. 1–2 appear on pp. 2 and 4, Figs. 3–5 on pp. 5–7, Figs. 6–7 on p. 8, Fig. 8 on p. 9, Fig. 9 on p. 11, Figs. 10–11 on p. 13, Fig. 12 on p. 14, Figs. 13–14 on p. 15 and Figs. 15–16 on pp. 16–17.

The abstract opens with a code construction and ends with four logical qubits in 16 physical qubits. The introduction asks when asymptotic gains survive at realistic sizes. Its final paragraph leads from tilings through decoding and noise models to simulation. Larger stabilizers could erase geometric savings, which motivates testing logical failure. The conclusion asks how to turn a memory into a computational resource, ending with transversal logical gates as a research direction.

Fig. 8 arranges six snapshots clockwise in two rows. Red, green and blue bars mark measurement steps while the gray path stays fixed and Pauli labels change. In Fig. 14 a red curve represents the proposed code, blue curves represent honeycomb codes and green curves in (b) represent surface codes. Both panels protect 674 logical qubits for 192 time steps. Dropping (b) hides the cost of ancillas and removes the direct surface-code comparison.

For resource claims, specify the failure event, time horizon and counted qubits beside the curves. The vertical error bars describe individual simulation points. Section IV B 2 projects performance at 0.1% EM3 noise from the four leftmost red points in Fig. 14(a). Label that extrapolation explicitly and show fit sensitivity if a design decision depends on it.
