# Writing examples for research papers

Use a comparison here when a draft has a clear result but its importance is hard to see. The [author's structure](branch-writing.md#introduction) governs a new manuscript. These readings illustrate choices within it. They neither establish a journal norm nor supply references for an unrelated subject.

## Reading across seven journals

Selected for specific writing decisions. The first link in each row identifies the APS article. The second identifies the author manuscript used to compare the abstract, introduction and closing discussion on 26 December 2026. Versions may differ in title, wording and paragraph breaks.

| Example and reading version | What gives the argument force | What to try in another paper |
|---|---|---|
| [PRL, reversible decoherence](https://doi.org/10.1103/t2yx-9bqh) · [v2](https://arxiv.org/html/2510.15730v2) | The opening connects the quantum superposition problem to an environment whose size can be varied. The ending links loss of interference to information retained by that environment. | Follow a broad physical puzzle down to the variable the experiment can control. Return to the puzzle through what that control revealed. |
| [PRA, giant-atom scattering](https://doi.org/10.1103/w8hb-89vv) · [v1, I and VII](https://arxiv.org/html/2603.27506v1) | A pointlike emitter gives way to separated coupling points. A change in how the two propagation directions are treated makes it possible to analyze competing scattering processes. | Explain which assumption of the simpler model fails. Make the new calculation earn its place by identifying the behavior it explains. |
| [PRB, detecting anomalous relaxation](https://doi.org/10.1103/m4wy-kdc9) · [v1, Introduction and Summary](https://arxiv.org/html/2512.02709v1) | Reconstructing the state repeatedly is costly. The authors give a criterion for suitable observables in Markovian dynamics and show examples where local measurements suffice. | State the measurement that becomes unnecessary and the conditions for its replacement. Ask when a symmetry might change the answer. |
| [Physical Review Applied, run time](https://doi.org/10.1103/gpsf-pn1x) · [v3, I and VI](https://arxiv.org/html/2510.06337v3) | A favorable cost for one operation and an advantage in total time to solution are distinct propositions. The chosen costs and classical comparators determine the verdict in the cases examined. | Give a negative result scientific weight by explaining which decision changes under the operational comparison. |
| [PRX Quantum, multimode transitions](https://doi.org/10.1103/rvhv-ms4t) · [v1, I and VI](https://arxiv.org/html/2508.20116v1) | Spectral measurements and switching times locate the same transition. A model that describes moderate drive leaves additional emission at high drive unexplained. | Use the first two closing paragraphs to distinguish agreement between measurements from agreement with theory. Derive the outlook from their different reach. |
| [Physical Review X, transport](https://doi.org/10.1103/b5vq-s853) · [v1, I and VI](https://arxiv.org/html/2512.11198v1) | Some late-time correlations follow from ordinary transport data. Others reveal additional coefficients. Scaling, effective theory and simulations play different roles in showing why. | State both sides of a qualified answer. Let the overview explain which step predicts, which explains and which tests. |
| [Physical Review Research, phase sensing](https://doi.org/10.1103/27hr-smgc) · [v1, I and V](https://arxiv.org/html/2602.16350v1) | At matched technical noise, the spectral peak stays fixed while the background falls. This distinction explains the reported 3 dB gain. | Make an abstract more informative by naming the competing sources of a gain and the observation that separates them. |

For further contrasts see the [earlier passage review](../evidence/paragraph-order-review.md).

## One comparison from abstract to ending

This is an original teaching example using established spin physics. It makes no claim of novelty or of new experimental data. The three historical references below support the introductory development. The model and the proposed comparison are stated explicitly. Learn the changes in emphasis across sections, leaving the wording and scientific content behind.

### Abstract

A spin ensemble can lose its transverse magnetization at the same rate whether the spins precess at different fixed frequencies or undergo irreversible dephasing. We derive the free and refocused signals for independent Lorentzian frequency offsets and memoryless dephasing. An ideal echo cancels the static contribution while preserving the second decay rate. Comparing the two signals at equal times therefore determines how much of the apparent relaxation can be reversed.

### Introduction

Nuclear magnetic resonance detects the collective precession of nuclear spins through the voltage induced in a receiver coil. Bloch related this signal to the transverse magnetization and described how relaxation modifies its evolution [1]. The decay of the signal thus gives access to the dynamics of a spin ensemble.

Spins in a spatially varying field accumulate phase at different rates. Hahn showed that a sequence of radiofrequency pulses can bring the transverse components back into phase and produce an echo [2]. The recovery reveals a part of the decay that is reversible.

The degree of recovery depends on how the field experienced by each spin changes between pulses. Carr and Purcell analyzed the effect of diffusion on the echo and developed a pulse sequence that reduces its influence on measurements of transverse relaxation [3]. Their analysis connects the timing of the pulses to the physical process contributing to the decay.

Even when the spins remain fixed, a single exponential decay can have two distinct origins. A Lorentzian spread of static frequencies and memoryless loss of phase coherence produce the same time dependence in free precession. The fitted decay rate alone therefore leaves the relative contributions of these processes undetermined.

We show that the two rates can be separated by comparing free precession with an ideal echo at the same elapsed time. Reversing the phase accumulated from each fixed offset preserves the attenuation due to independent memoryless dephasing. We first calculate the ensemble signal in the two pulse sequences and then use their ratio to isolate the static width.

### The relation that belongs in the body

Let the static angular frequency offsets have a centered Lorentzian distribution with half width at half maximum $\Delta$, and let independent Markovian pure dephasing act at rate $\gamma$. For a normalized initial transverse signal, free precession averages over the offset phases. An ideal instantaneous refocusing pulse at $t/2$ cancels those phases at $t$. For $t>0$ the two signal magnitudes satisfy

\[
 C_0(t)=e^{-(\Delta+\gamma)t},\qquad C_{\mathrm e}(t)=e^{-\gamma t}.
\]

The echo decay gives $\gamma$ directly. The logarithm of the ratio $C_{\mathrm e}/C_0$ divided by $t$ gives $\Delta$. The Lorentzian integral and any tables of fit parameters can go in the appendix. The equal observation time and independence assumption belong here because the inference uses both.

### Conclusions

The free decay rate determines the sum of two contributions with different physical meanings. Ensembles with identical free signals can consequently retain different amounts of transverse coherence after refocusing. The echo distinguishes them by measuring the decay that survives the reversal.

The separation relies on comparing signals of the same duration. During free precession the static offsets accumulate phase throughout the interval. In the echo their contributions from the two halves cancel for each spin, while the memoryless attenuation is the same in both sequences. Taking the ratio therefore removes that attenuation before estimating the frequency spread.

This distinction changes how one would try to recover a signal. Reducing field inhomogeneity can extend free precession even when it leaves the ideal echo unchanged. In a sample where the offsets drift during a pulse sequence, the useful question becomes how long the static description holds. Measuring the recovery at different pulse spacings for a fixed total duration could identify the timescale on which field stabilization would help.

### Sources for the historical paragraphs

1. F. Bloch, [Nuclear Induction](https://doi.org/10.1103/PhysRev.70.460), Phys. Rev. **70**, 460 (1946).
2. E. L. Hahn, [Spin Echoes](https://doi.org/10.1103/PhysRev.80.580), Phys. Rev. **80**, 580 (1950).
3. H. Y. Carr and E. M. Purcell, [Effects of Diffusion on Free Precession in Nuclear Magnetic Resonance Experiments](https://doi.org/10.1103/PhysRev.94.630), Phys. Rev. **94**, 630 (1954).

The numbers here are local to the illustration. Generate actual manuscript references from verified records. For the four-paragraph development route, another relevant advance must change what the reader understands before the specific problem is introduced. Simply splitting the account of one experiment in two adds nothing.
