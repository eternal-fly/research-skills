# Complete manuscript layout fixtures

These eleven short manuscripts contain synthetic physics examples. Each includes front matter, a complete abstract, a visible Introduction, scientific middle headings and visible Conclusions. The journal and article type determine how those headings appear. Keeping them visible in a complete draft is an editorial choice of this skill. [Heading table](../../references/microtypography.md#headings-for-a-complete-manuscript)

| Journal | Letter | Regular or Research Article |
|---|---|---|
| Physical Review Letters | [PRL Letter](prl-letter.tex) | |
| Physical Review A | [PRA Letter](pra-letter.tex) | [PRA Regular Article](pra-regular.tex) |
| Physical Review B | [PRB Letter](prb-letter.tex) | [PRB Regular Article](prb-regular.tex) |
| Physical Review Applied | [Applied Letter](prapplied-letter.tex) | [Applied Regular Article](prapplied-regular.tex) |
| Physical Review Research | [Research Letter](prresearch-letter.tex) | [Research Regular Article](prresearch-regular.tex) |
| Physical Review X | | [PRX Research Article](prx-research.tex) |
| PRX Quantum | | [PRX Quantum Research Article](prxquantum-research.tex) |

Use pdfLaTeX with REVTeX 4.2f. From the skill root, run the following commands in a POSIX shell. TeX's normal search path must resolve the class and the APS journal files.

```sh
mkdir -p build/heading-routes
export TEXINPUTS="./assets/heading-examples:${TEXINPUTS:-}:"
for source in tests/heading-routes/*.tex; do
  for pass in 1 2; do
    pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode -recorder \
      -output-directory=build/heading-routes "$source" || exit 1
  done
done
```

Compare the entire abstract in each source with its PDF. In the PRL Letter the italic heading ends with an em dash and the upright text continues on the same baseline. The other four Letters use an italic period. In the six Regular or Research Articles, the opening and closing headings stand on separate lines with Roman section numbers. The [five typography examples](../../assets/heading-examples/README.md) also demonstrate the Regular Article third level and older PRL layout variants.
