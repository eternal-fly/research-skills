# Machine learning, computational budgets and performance distributions

Page numbers refer to the linked conference PDFs. The visual review covers 31 numbered main-text figures across 40 pages, plus four appendix pages. The inspected pages are Snell 1–11 and 16, Assran 1–8, Agarwal 1–11, and Olko 1–10, 22 and 24–25. ICLR and NeurIPS use a single text column here. CVPR uses two. A figure can fit one conference column and still need redesign at APS column width.

## Scaling LLM Test-Time Compute Optimally Can Be More Effective Than Scaling Parameters for Reasoning

C. Snell et al., [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1b623663fd9b874366f3ce019fdfdd44-Abstract-Conference.html) · [Conference PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/1b623663fd9b874366f3ce019fdfdd44-Paper-Conference.pdf)

**Paper.** The abstract asks how much extra inference can buy and conditions its answer on problem difficulty. The introduction opens with the prospect of improving an answer after training. Its last paragraph compares a smaller model with one roughly 14 times larger, acknowledges the hardest questions and speculates about shifting computation toward inference. Section 7 ends with a conditional tradeoff and sends readers to Appendix A (p. 16), which closes by asking how larger training sets and fine-tuning costs would change it. The final main-text paragraph (p. 11) discusses later reasoning models outside the experiments.

**Inspected figures.** Figure 1 (p. 2) previews the result in four panels. Figures 2–7 (pp. 5–9) separate verifier search from answer revision. Figure 8 (p. 10) puts their accuracy curves side by side. Purple, red, green, orange and blue trace five difficulty bins. Stars repeat the larger model's accuracy at three dashed vertical guides for different inference loads. At a given guide, a star above its matching curve favors the larger model. The calculation excludes the cost of estimating difficulty (§3.2) and fine-tuning (p. 10).

**Editorial judgment.** At APS column width, stack the comparisons and label each difficulty curve directly. Annotate one crossover with both the resource unit and excluded costs. Mark observed budgets and distinguish a policy chosen on validation data from a proven optimum. The fourfold saving for revisions in Fig. 6 would overstate the weaker search result in Fig. 4.

## Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture

M. Assran et al., [CVPR 2023](https://doi.org/10.1109/CVPR52729.2023.01499) · [Conference PDF, pp. 15619–15629](https://openaccess.thecvf.com/content/CVPR2023/papers/Assran_Self-Supervised_Learning_From_Images_With_a_Joint-Embedding_Predictive_Architecture_CVPR_2023_paper.pdf#page=1)

**Paper.** The abstract describes predicting hidden image regions in representation space, specifies the mask design and reports a training budget. The introduction opens by separating invariance and generation, then closes with three testable claims about classification, local features and efficiency. Sections 5–7 follow that sequence. A decoder visualization and two ablations precede the single concluding paragraph (p. 8). It links faster convergence to the prediction target and proposes learning more general representations without hand-designed view transformations.

**Inspected figures.** The first single-column plot (Fig. 1, p. 1) places five labeled model configurations on a logarithmic pretraining GPU-hour axis against top-1 accuracy. A dashed line links two teal I-JEPA markers. Three black comparison markers stand alone. Figure 5 (p. 7) repeats the geometry for the 1% label setting and adds triangles and squares, with dashed connectors within method families. Figure 2 (p. 2) aligns three architectures, while Figs. 3–4 (pp. 3–4) explain the predictor and masks. Green frames isolate the decoded regions in Fig. 6 (p. 8). Table 7 compares targets after unequal training durations.

**Editorial judgment.** Treat the dashed segments as visual guides. Changes in model, resolution and training schedule leave intermediate budgets untested. A continuous resource frontier would require additional evidence. At APS width, retain the two closest competitors' direct labels and key longer settings to a table. State whether hardware and evaluation protocols match. Use the decoder grid as qualitative support and reserve causal claims about the target for matched controls.

## Deep Reinforcement Learning at the Edge of the Statistical Precipice

R. Agarwal et al., [NeurIPS 2021](https://papers.neurips.cc/paper_files/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html) · [Conference PDF](https://papers.neurips.cc/paper_files/paper/2021/file/f514cec81cb148559cf475e7426eed5e-Paper.pdf)

**Paper.** The abstract moves from unstable rankings to an Atari case study and statistical remedies. The introduction opens with benchmarks as a guide to research and closes with specific choices for uncertainty, aggregation and distributions. A probabilistic comparison on Procgen leads into a discussion of whether new runs would support the same conclusions. The final discussion paragraph (p. 10) doubts that more computation alone will suffice. A separate impacts statement ends on possible computational savings (p. 11).

**Inspected figures.** Figures 1–6 (pp. 2, 4–6) establish how run count and protocol change estimates. Figure 7 (p. 7) pairs descending profiles against the same score threshold. Blue, orange and teal traces carry translucent pointwise 95% stratified bootstrap bands. A dashed horizontal line marks the 50% level. The left axis gives the fraction of runs above threshold. The right gives the fraction of tasks whose mean exceeds it. The axes and caption agree, although §4.2 on p. 6 points to the wrong side. Figure 8 shades two aggregate metrics. Figures 9–10 (pp. 8–9) pair four aligned interval displays across 55 games with crossing profiles and a learning curve. Figures 11–12 extend the comparison.

**Editorial judgment.** In one APS column, align a short interval plot above the distribution and preserve the same method key. Label the denominator and resampling unit. Use a direct interval for the difference when rankings matter. The bands describe pointwise uncertainty, so a local crossing alone cannot establish a reversal.

## Trust Your ∇: Gradient-based Intervention Targeting for Causal Discovery

M. Olko et al., [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/9eda77f505efbb89462970d739143f73-Abstract-Conference.html) · [Conference PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/9eda77f505efbb89462970d739143f73-Paper-Conference.pdf)

**Paper.** The abstract makes costly experiments the reason to select interventions and locates the advantage at low sample counts. The introduction starts with predicting responses to perturbations and ends with a list covering the method, empirical savings and theory. A controlled test localizes target choices near uncertain edges. Section 6 then identifies a possible bias toward high-degree nodes and limits the convergence claim for pure GIT to ENCO. The concluding paragraph (p. 10) returns to the low-data comparison and evidence for informative choices.

**Inspected figures.** Figure 1 (p. 2) diagrams the acquisition loop. Figures 2–3 (pp. 7–8) show split violins across six synthetic and six benchmark graphs. Orange, cyan, green, purple and red identify five strategies. Each violin pairs 25-seed distributions at 1,056 samples on the saturated left and 3,200 on the pale right. Equation (10) subtracts the expected time-averaged structural error of random selection from each score. Negative values favor the method. Figure 3 changes vertical scale between panels. The low-budget advantage is pronounced for alarm and weak for earthquake. Figures 4–5 (p. 9) examine the choices. Appendix F checks another framework (Fig. 6, p. 22) and supplies absolute error trajectories (Figs. 7–9, pp. 24–25).

**Editorial judgment.** A larger relative advantage at small budgets can coexist with lower absolute error at larger budgets. Keep an absolute trajectory beside the relative result if that distinction drives the claim. At APS width, split by budget, keep a visible zero rule and show seed points or quantiles. With 25 seeds, document smoothing before interpreting secondary peaks.
