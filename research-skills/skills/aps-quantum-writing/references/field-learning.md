# Machine learning and optimization

What did the aggregate score hide about behavior, cost or the examples that changed? The contrast may matter even when the ranking stays fixed.

## Accuracy and calibration

![Accuracy and calibration](../assets/fields/learning/accuracy-and-calibration.png)

ResNet makes fewer errors than LeNet on CIFAR-100, yet its confidence histogram piles up near one and its reliability diagram shows wide gaps between confidence and accuracy.

Chuan Guo, Geoff Pleiss, Yu Sun and Kilian Q. Weinberger, [On Calibration of Modern Neural Networks](https://proceedings.mlr.press/v70/guo17a.html), ICML 2017, PMLR 70, 1321–1330, Fig. 1 · PDF p. 1, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Depth, width and confidence

![Depth, width and confidence](../assets/fields/learning/depth-width-and-confidence.png)

The width sweep shows classification error falling as expected calibration error rises and then levels off, a divergence also visible when batch normalization is added.

Chuan Guo, Geoff Pleiss, Yu Sun and Kilian Q. Weinberger, [On Calibration of Modern Neural Networks](https://proceedings.mlr.press/v70/guo17a.html), ICML 2017, PMLR 70, 1321–1330, Fig. 2 · PDF p. 3, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Scaling different parts of a model

![Scaling different parts of a model](../assets/fields/learning/scaling-different-parts-of-a-model.png)

Repeated colors identify corresponding stages across five networks, so the final column reveals which changes in width, depth and input resolution occur together.

Mingxing Tan and Quoc V. Le, [EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks](https://proceedings.mlr.press/v97/tan19a.html), ICML 2019, PMLR 97, 6105–6114, Fig. 2 · PDF p. 2, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Unequal benefits across tasks

![Unequal benefits across tasks](../assets/fields/learning/unequal-benefits-across-tasks.png)

Across eight datasets, the red curve climbs sharply on Birdsnap and barely moves on CIFAR-10, where even the smallest EfficientNet exceeds 98% accuracy.

Mingxing Tan and Quoc V. Le, [EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks](https://proceedings.mlr.press/v97/tan19a.html), ICML 2019, PMLR 97, 6105–6114, Fig. 6 · PDF p. 7, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Feature geometry and class overlap

![Feature geometry and class overlap](../assets/fields/learning/feature-geometry-and-class-overlap.png)

The contrastive model spreads features around the circle more evenly than the supervised model, yet its class distributions overlap more and its linear probe scores lower.

Tongzhou Wang and Phillip Isola, [Understanding Contrastive Representation Learning through Alignment and Uniformity on the Hypersphere](https://proceedings.mlr.press/v119/wang20k.html), ICML 2020, PMLR 119, 9929–9939, Fig. 3 · PDF p. 4, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Alignment, uniformity and downstream behavior

![Alignment, uniformity and downstream behavior](../assets/fields/learning/alignment-uniformity-and-downstream-behavior.png)

Blue marks cluster near the lower left across all three panels, where low alignment and uniformity losses coincide with higher classification accuracy or lower depth error.

Tongzhou Wang and Phillip Isola, [Understanding Contrastive Representation Learning through Alignment and Uniformity on the Hypersphere](https://proceedings.mlr.press/v119/wang20k.html), ICML 2020, PMLR 119, 9929–9939, Fig. 6 · PDF p. 8, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
