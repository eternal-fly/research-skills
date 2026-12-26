# Representation learning and JEPA

What information is exposed to the learner and what can later be recovered? A diagram of the training target and an observation about learned features answer different questions.

## From a masked region to a prediction target

![From a masked region to a prediction target](../assets/fields/representation/from-a-masked-region-to-a-prediction-target.png)

The mask colors travel from the region-by-time array to the prediction branches, making the visible and withheld blocks identifiable throughout training.

Zijian Dong et al., [Brain-JEPA: Brain Dynamics Foundation Model with Gradient Positioning and Spatiotemporal Masking](https://arxiv.org/abs/2409.19407), arXiv:2409.19407v1 (2024), Fig. 1 · PDF p. 3, cropped · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

## Functional coordinates and anatomy

![Functional coordinates and anatomy](../assets/fields/representation/functional-coordinates-and-anatomy.png)

A shared color key maps points in gradient space back to their locations on the cortical surface.

Zijian Dong et al., [Brain-JEPA: Brain Dynamics Foundation Model with Gradient Positioning and Spatiotemporal Masking](https://arxiv.org/abs/2409.19407), arXiv:2409.19407v1 (2024), Fig. 2 · PDF p. 4, cropped · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

## When one mask overtakes another

![When one mask overtakes another](../assets/fields/representation/when-one-mask-overtakes-another.png)

The same training-time axis across tasks shows where one masking strategy overtakes the dashed reference and where the margin remains small.

Zijian Dong et al., [Brain-JEPA: Brain Dynamics Foundation Model with Gradient Positioning and Spatiotemporal Masking](https://arxiv.org/abs/2409.19407), arXiv:2409.19407v1 (2024), Fig. 6 · PDF p. 9, cropped · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

## Interactions between two views

![Interactions between two views](../assets/fields/representation/interactions-between-two-views.png)

The two axes identify transformations applied in each view. A hot off-diagonal cell highlights a combination that would disappear in either marginal average.

Ting Chen, Simon Kornblith, Mohammad Norouzi and Geoffrey Hinton, [A Simple Framework for Contrastive Learning of Visual Representations](https://proceedings.mlr.press/v119/chen20j.html), ICML 2020, PMLR 119, 1597–1607, Fig. 5 · PDF p. 4, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## A shortcut in pixel statistics

![A shortcut in pixel statistics](../assets/fields/representation/a-shortcut-in-pixel-statistics.png)

Matched pixel histograms expose a cue that two crops of one image can share, and the adjacent group shows what color distortion changes.

Ting Chen, Simon Kornblith, Mohammad Norouzi and Geoffrey Hinton, [A Simple Framework for Contrastive Learning of Visual Representations](https://proceedings.mlr.press/v119/chen20j.html), ICML 2020, PMLR 119, 1597–1607, Fig. 6 · PDF p. 5, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Sampling cost and generated image metrics

![Sampling cost and generated image metrics](../assets/fields/representation/sampling-cost-and-generated-image-metrics.png)

Each bubble places the two generation metrics at a single sampling cost, with times written next to the points for a direct comparison.

Dengsheng Chen et al., [Denoising with a Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2410.03755), arXiv:2410.03755v2 (2025), Fig. 2 · PDF p. 8, cropped · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

## Coarse and fine sampling searches

![Coarse and fine sampling searches](../assets/fields/representation/coarse-and-fine-sampling-searches.png)

Coarse and fine searches sit side by side for each model size, revealing how much of the optimum is visible at the coarser spacing.

Dengsheng Chen et al., [Denoising with a Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2410.03755), arXiv:2410.03755v2 (2025), Fig. 4 · PDF p. 21, cropped · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
