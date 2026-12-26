# How the visual evidence informs a decision

The [figure ledger](../evidence/palette-studies/records.json) is a purposive cross-disciplinary sample of 100 distinct papers from 2017-2026. One primary figure or specified part per paper was visually checked on a publisher image or rendered proceedings/journal page. This is a study of visual decisions. It does not establish scientific correctness, journal preferences, editorial success rates or optimal colors. The [earlier 18 studies](study-index.md) remain focused on whole-paper arguments. Twenty of these 100 papers also occur in the 700-paper historical DOI ledger and have now been inspected for color. Do not add these sets as if they were disjoint.

| Source | Count | Locators |
|---|---:|---|
| Nature | 15 | N01-N15 |
| Nature Communications | 20 | NC01-NC20 |
| Nature Physics, npj Quantum Information, Nature Machine Intelligence, Communications Physics | 8, 2, 2, 3 | NP01-NP15 |
| PRL, PRX, PRB, PRResearch | 5 each | A01-A20 |
| PRA, PRX Quantum, PR Applied | 5 each | Q01-Q15 |
| ICLR, CVPR, ICML, NeurIPS | 2, 3, 4, 6 | M01-M15 |

Primary encoding labels are pragmatic, mutually exclusive reading aids. A figure can use multiple channels. The 37 categorical examples use color chiefly for identity, 23 sequential for order, 12 discrete for finite bins or levels, 10 diverging for a signed or two-sided contrast, 4 cyclic for periodic quantities including an imperfect implementation, and 14 mixed for a combination. Read the actual `meaning` and `layout` before applying a `lesson`. Each record includes a public URL and panel/page. Nine conference entries lack a verified DOI in this ledger. Titles there follow the PDF, including M01 and M09. Article dates can differ online and in issue metadata.

**Color sampling.** The 456 hex entries are selected pixels of important marks or keys, not a unique-color count, area-weighted histogram, original author code, recommended combination, or license to reproduce a figure. Verify by opening the locator and checking the named mark. For each local crop or image, the raster dimensions, file SHA-256 and matching-pixel counts document a consistency check. They do not identify every mark or prove the interpretation. Rasterization, contrast, transparency and compression can shift colors. A new render can have different hashes and values. We retain bibliographic metadata and original study notes, without redistributing the original artwork. Layout observations for standalone publisher PNGs address the graphic only. Do not infer print width, font or gap from such images.

**One descriptive check.** Using HLS on the recorded sRGB triplets with saturation at least 0.25 and lightness from 0.12 to 0.88, count an example once if it contains a hue in [175,260) degrees and one in [345,360) or [0,55). Both occur in 65/100, including 26/37 categorical examples and only 4/23 sequential ones. Moving the boundaries or choosing different pixels changes this. These broad windows include cyan, blue, red and orange. This is not a frequency estimate for the publishing population or a test of contrast. In particular the 9/10 diverging examples with both hue ranges do not license an automatic blue/red assignment. For two peers compare the cobalt and lagoon options. For a field compare its meaning and neutral point first.

## Transfer and counterexample pairs

| Read together | What to check on the source and transfer |
|---|---|
| N01 Fig. 2b and M13 Fig. 2 | A surface-code distance and an ML method can each survive a reorder by retaining their mark. Do not reinterpret variation across corruptions as uncertainty over independent training runs. |
| N07 Fig. 2b, N11 Fig. 3c and NC05 Fig. 6 | A spin correlation and its absolute value answer different questions. A one-way ramp can order signed values but deemphasizes the zero crossing. NC05 puts negative spin at the red end. Document sign explicitly. |
| N10 Fig. 2c, A08 Fig. 4 and NP06 Fig. 2 | The five intensity maxima in N10 read 5.1, 5.1, 2.4, 1.8 and 1.5. A08 has separate blue limits of 0.04 and 0.14. NP06 row b uses upper ticks of 0.5 and 1. Local contrast exposes shape, but the same visual intensity can mean different magnitudes. Preserve calibrated slices or shared limits. |
| Q15 Fig. 2 and A05 | Match the physical cut to its map. Retain predicted alternatives and the units. An independently normalized experiment and model alone cannot establish amplitude agreement. |
| N06, NC07, NC13, A20 and NP15 | Classify phases discretely, close an angular scale, test the branch cut for an artificial edge and use arrows for direction. A closed scan trajectory can encode progress along a path rather than a cyclic variable. |
| M09 Fig. 3, N02 and N03 | Order by available resource or acquisition time with a legible sequence. Keep measured budgets distinct from fitted or extrapolated values. |
| A03, A13 and Q02 | Compare plotted quantities, index order, panel letters and signed quantities directly with caption and prose. When colors label the sign of a coupling they need not encode the sign of the plotted response. Treat a source inconsistency as unresolved until verified. |
| NP09, M13 and M14 | Identify whether a band spans seeds, corruption types or a prediction distribution. It cannot be called a confidence interval without a definition. Preserve an inference-changing uncertainty directly on the relevant comparison. |

## Design and code references checked on 2026-12-16

- [APS Style Basics](https://journals.aps.org/authors/style-basics), [Nature panel and export guide](https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/) and [Nature illustration guide](https://www.nature.com/documents/Nature_scientific_illustration_author_guide.pdf). Learn hierarchy, direct keys and background restraint across venues. Apply dimensions only to the appropriate journal.
- [Crameri, Shephard and Heron, Nature Communications (2020)](https://doi.org/10.1038/s41467-020-19160-7), [Matplotlib map guidance](https://matplotlib.org/stable/users/explain/colors/colormaps.html), [Colorcet](https://github.com/holoviz/colorcet) and [viscm](https://github.com/matplotlib/viscm). Inspect lightness and artificial edges. Select cyclic, sequential, categorical and diverging scales by the intended operation.
- [ggsci](https://github.com/nanxstats/ggsci) illustrates named collections inspired by publications. [SciencePlots](https://github.com/garrettj403/SciencePlots) illustrates separating presentation from the cycle. Do not mistake a package name for a venue rule or use automatic cycling for an unbounded set.
- [Machado, Oliveira and Fernandes (2009)](https://doi.org/10.1109/TVCG.2009.113) and [Colorspacious](https://github.com/njsmith/colorspacious) motivate severity-endpoint stress previews using linearized sRGB. Use [relative luminance](https://www.w3.org/WAI/WCAG22/Understanding/relative-luminance.html) and [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) as diagnostics for white-background marks. No general claim of viewer accessibility follows from these tests.
- [ScienceNet public WeChat article](https://news.sciencenet.cn/htmlnews/2025/6/546481.shtm) informs the distinction between hue and lightness. [WeChat article mirrored on Tencent Cloud](https://cloud.tencent.com/developer/article/1936427) illustrates preserving sample identities across tools. These are practical suggestions. No recommendation is attributed to an inaccessible Zhihu page.

The [active design procedure](color-and-layout.md) incorporates these decisions. The categorical and fill combinations are editorial designs. Continuous maps use the installed Matplotlib implementation. Do not infer a source-paper endorsement.
