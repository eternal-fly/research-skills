# Quantum computing and machine learning across four journals

The page numbers and widths below refer to the linked PDF versions. The first two are author manuscripts. Of the 31 main figures in this selected sample, 22 occupy one column and nine span both. Each figure count covers the main argument up to the discussion or outlook, excluding later Methods and appendices. The observations come from rendered pages and the accompanying text. The suggestions for APS manuscripts are editorial judgments. No simulations were repeated.

## The XZZX surface code

J. P. Bonilla Ataides et al., *Nature Communications* (2021). [DOI 10.1038/s41467-021-22274-1](https://doi.org/10.1038/s41467-021-22274-1) · [Author PDF, arXiv:2009.07851v3](https://arxiv.org/pdf/2009.07851v3)

**Page design.** Figs. 1–3 (pp. 2–4) and 5–7 (pp. 6, 8, 9) span both columns. Fig. 4 (p. 5) occupies one. The abstract singles out numerical evidence for exceeding the hashing benchmark. The introduction opens with reliability at affordable overhead and closes by extending the memory proposal to Clifford operations. After a lattice-surgery construction, the discussion returns to memory thresholds, treats circuit noise as an extension and ends with lower-overhead codes (p. 10).

**Evidence.** Fig. 2 pairs threshold surfaces over the Pauli simplex on a shared blue–yellow–red scale. The low blue corners distinguish the CSS code. The hashing curve appears in Fig. 3(a), in black against blue XZZX and red CSS points. Panel (b) subtracts that benchmark and varies the four-distance fitting window. The bars describe one standard deviation from fitting. At bias 300 the estimated excess remains above 2.9 percentage points but still drifts (p. 5). Methods Fig. 8 (p. 11) shows the sampling grid and decoder convergence. Symmetry expands 111 estimated values into 211 vertices before triangulation.

**APS use.** Keep the drift panel when the claim concerns a limiting excess. Removing it leaves a favorable finite-size comparison with no visible test of its stability. Identify interpolation and symmetry copies in the caption. A fit error bar cannot bound the remaining finite-size bias.

## Quantum Convolutional Neural Networks

I. Cong, S. Choi and M. D. Lukin, *Nature Physics* (2019). [DOI 10.1038/s41567-019-0648-8](https://doi.org/10.1038/s41567-019-0648-8) · [Author PDF, arXiv:1810.03787v2](https://arxiv.org/pdf/1810.03787v2)

**Page design.** Fig. 2 (p. 3) spans both columns. Figs. 1, 3, 4 and 5 (pp. 1, 4, 4 and 5) each occupy one. The abstract pairs a logarithmic parameter count with phase recognition and error correction. The opening links machine learning to many-body complexity. The introduction ends by promising theory, simulations and implementation feasibility. After the coding example, a proposed Rydberg implementation introduces the outlook, which closes by suggesting faster gradient methods (p. 6).

**Evidence.** In Fig. 2(a) a teal-to-yellow field shows circuit output for 45 spins over two couplings. Red and blue diamonds mark independently calculated phase boundaries. Panel (b) gives the circuit, (c) a depth-dependent cut and (d) the copy cost for 135 spins. Blue circuit curves and red string measurements separate sharply. Gray shading flags the finite-size region. Eq. (4) specifies the 95% test. Methods (p. 7) explain boundary extraction and convergence. Fig. 4 tests a trained 15-spin network, with gray training points on one line.

**APS use.** Retain the two-dimensional sweep to test transfer away from the training line. Without panel (d), sharpness alone cannot quantify copy savings. Bound the comparison to the string measurements tested. Check signed ticks before comparing maps. In this version the top tick on the vertical axis reads +1.6 in Fig. 2(a) and −1.6 in Fig. 4.

## Data re-uploading for a universal quantum classifier

A. Pérez-Salinas et al., *Quantum* **4**, 226 (2020). [DOI 10.22331/q-2020-02-06-226](https://doi.org/10.22331/q-2020-02-06-226) · [Published PDF, 6 February 2020](https://quantum-journal.org/papers/q-2020-02-06-226/pdf/) · [Corresponding arXiv:1907.02085v2](https://arxiv.org/abs/1907.02085v2)

**Page design.** Figs. 1–3 (pp. 3–5), 4–5 (p. 8) and 6–7 (pp. 10–11) each use one column. Fig. 8 (p. 13) spreads eight annulus plots over both columns. The abstract proposes repeated classical input as a route to single-qubit classification. The opening asks how few quantum resources suffice. The introduction ends with a section guide connecting the circuit, approximation argument, optimizer and benchmarks. The comparison with simple classical baselines leads into a discussion of encoding and local minima. The final sentence qualifies universality (pp. 13–14).

**Evidence.** Fig. 6 (p. 10) places four scatterplots in a two-by-two grid. Peach and purple points give predicted classes against a fixed black target circle. The one-layer split gives way to a closed region at two layers, then radius refinement. Table 1 spans both columns above it. With 200 training and 4,000 test points, the reported single-qubit weighted-fidelity success rates are 0.50, 0.94, 0.94 and 0.97 at the displayed depths. Appendix B, Fig. 9 (p. 19) pairs class maps with error locations for other tasks.

**APS use.** Keep discrete examples where a change in boundary shape matters. A score table alone hides the failure geometry. Examples alone cannot establish universality or a general speedup. Verify model names against the prose. In this edition Sec. 6.2 describes two unentangled qubits for Fig. 7, while its caption specifies one (p. 11). Leave that attribution unresolved.

## Symmetry Breaking in Geometric Quantum Machine Learning in the Presence of Noise

C. Tüysüz et al., *PRX Quantum* **5**, 030314 (2024). [DOI 10.1103/PRXQuantum.5.030314](https://doi.org/10.1103/PRXQuantum.5.030314) · [Published PDF, 23 July 2024](https://journals.aps.org/prxquantum/pdf/10.1103/PRXQuantum.5.030314)

**Page design.** Only Fig. 6 spans both columns (p. 8). Figs. 1–2 (p. 4), 3–5 (p. 7), 7 (p. 9), 8–9 (p. 10) and 10–11 (p. 11) each use one. The abstract contrasts noise channels and reports tests up to 64 qubits. The introduction opens with practical obstacles for variational algorithms and ends with a roadmap from a toy model to hardware. The pulse comparison leads into mitigation costs and unresolved symmetry questions. The last paragraph returns to a broad outlook (p. 12).

**Evidence.** Fig. 6 separates two simulated channels and an adaptive-threshold intervention. Fig. 7 replots the same simulations against depth and noise strength. In the hardware data of Fig. 10, the upper discrepancy metric can shrink as predictions concentrate, while the lower label-misassignment curves approach 50%. Fig. 11 compares standard (orange) and pulse-efficient (blue) implementations at six discrete widths from 2 to 64 qubits. Both show capped error bars. Appendices E and H give the 4,000-shot protocol and hardware details. The captions leave the bar statistic unspecified.

**APS use.** Keep the lower panel. On its own, a shrinking discrepancy could suggest restored symmetry. Show measured widths and uncertainty explicitly. State which runs, inputs or shots contribute to each interval. A line connecting the six widths gives no independent evidence for an intermediate size. Close on the observed range and remaining overhead.
