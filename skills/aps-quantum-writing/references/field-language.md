# Language models and context use

When does access to evidence translate into an answer? A behavior, a proposed internal explanation and an intervention have different evidential force.

## Moving the evidence through a prompt

![Moving the evidence through a prompt](../assets/fields/language/moving-the-evidence-through-a-prompt.png)

In the 10- and 20-document panels, the standard and extended GPT-3.5 curves nearly coincide as accuracy falls from the first position toward the middle.

Nelson F. Liu et al., [Lost in the Middle: How Language Models Use Long Contexts](https://doi.org/10.1162/tacl_a_00638), TACL 12, 157–173 (2024), Fig. 5 · DOI 10.1162/tacl_a_00638 · PDF p. 5, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## A task where position can matter less

![A task where position can matter less](../assets/fields/language/a-task-where-position-can-matter-less.png)

At 300 key-value pairs one curve remains near the ceiling while another drops sharply in the interior, limiting the scope of a universal position effect.

Nelson F. Liu et al., [Lost in the Middle: How Language Models Use Long Contexts](https://doi.org/10.1162/tacl_a_00638), TACL 12, 157–173 (2024), Fig. 7 · DOI 10.1162/tacl_a_00638 · PDF p. 7, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Retrieval and answering diverge

![Retrieval and answering diverge](../assets/fields/language/retrieval-and-answering-diverge.png)

The retriever recall curve keeps rising after the six answer accuracy curves have nearly flattened.

Nelson F. Liu et al., [Lost in the Middle: How Language Models Use Long Contexts](https://doi.org/10.1162/tacl_a_00638), TACL 12, 157–173 (2024), Fig. 11 · DOI 10.1162/tacl_a_00638 · PDF p. 10, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## A proposed account of position bias

![A proposed account of position bias](../assets/fields/language/a-proposed-account-of-position-bias.png)

The schematic proposes how correcting a position bias could expose a relevant middle document. The later shuffling comparison tests a prediction of this account.

Cheng-Yu Hsieh et al., [Found in the middle: Calibrating Positional Attention Bias Improves Long Context Utilization](https://doi.org/10.18653/v1/2024.findings-acl.890), Findings of ACL, 14982–14995 (2024), Fig. 1 · DOI 10.18653/v1/2024.findings-acl.890 · PDF p. 1, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## What shuffling removes

![What shuffling removes](../assets/fields/language/what-shuffling-removes.png)

Shuffling removes the blue spike at position 10 while the two attention profiles retain nearly identical peaks at the first and last positions.

Cheng-Yu Hsieh et al., [Found in the middle: Calibrating Positional Attention Bias Improves Long Context Utilization](https://doi.org/10.18653/v1/2024.findings-acl.890), Findings of ACL, 14982–14995 (2024), Fig. 4 · DOI 10.18653/v1/2024.findings-acl.890 · PDF p. 3, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Benefits and losses after calibration

![Benefits and losses after calibration](../assets/fields/language/benefits-and-losses-after-calibration.png)

Orange squares sit above blue circles at the middle position in all eight panels, yet both leftmost panels show a small loss for Vicuna when the gold document comes first.

Cheng-Yu Hsieh et al., [Found in the middle: Calibrating Positional Attention Bias Improves Long Context Utilization](https://doi.org/10.18653/v1/2024.findings-acl.890), Findings of ACL, 14982–14995 (2024), Fig. 5 · DOI 10.18653/v1/2024.findings-acl.890 · PDF p. 8, cropped · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
