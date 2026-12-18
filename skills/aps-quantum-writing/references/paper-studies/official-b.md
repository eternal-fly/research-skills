# APS author requirements for PRX, PRX Quantum and Physical Review Research

Checked 2026-12-16 against public APS pages and the [November 2026 APS Journals Style Guide][style]. **Required** denotes an explicit obligation at the stated stage. **Conditional** applies only to the named case. **Recommended** includes editorial preferences and numerical targets. **Unconfirmed** means the reviewed sources do not establish a rule.

## Journal and article type

| Official author page | Original research | Popular Summary for publication | Reference titles |
|---|---|---|---|
| [Physical Review X][x] | Research Article, no word limit. No Letter listed. | **Required**, maximum 150 words. | Required in publication, strongly encouraged on submission. |
| [PRX Quantum][q] | Research Article, no word limit. No Letter listed. | **Required**, about 150 words recommended. | Encouraged. |
| [Physical Review Research][r] | Regular Article, no word limit. Letter, **4,500** APS-equivalent words. | No additional summary required. | Required in publication, strongly encouraged on submission. |

- **Editorial fit.** [PRX](https://journals.aps.org/prx/about) seeks a major advance in physics or its connections to other fields. [PRX Quantum](https://journals.aps.org/prxquantum/about) asks for exceptional progress, connections, capabilities or insight across quantum science and technology. [PRResearch](https://journals.aps.org/prresearch/about) asks for a substantial contribution relevant to physics. Its [Letters][r] should demonstrate current interest and significance in the field.
- **Summary timing.** The [web submission guide][web] allows submission during review and gives a general 250-word ceiling. Apply the narrower [PRX][x] limit and the distinct [PRX Quantum][q] target. Supply a separate, accessible account of the problem, finding and significance without equations. The promotional Author Summary is optional and serves APS internally.
- **Other types.** [PRX][x] lists invited Perspectives at 7,500 words, omitted from the [central table][length]. [PRX Quantum][q] lists Perspectives at 7,500 and Tutorials at 37,500. The [length guide][length] explicitly treats those two as guidelines. Roadmaps have no limit. These three formats generally follow invitations, and proposals are welcome. [PRResearch][r] invites Perspectives without a word limit and considers one-page proposals. All three journals list 3,500 words for Comments and Replies. A Comment should identify the paper and include an abstract.

### PRResearch Letter calculation

The [APS short-paper procedure][length] counts body text, captions and substantive notes. Exclude the title, byline, affiliations, author footnotes, abstract, publication metadata, references and acknowledgments. Add the following equivalents, using the finished figure's width divided by its height for `r` and the number of table lines for `n`.

| Element | Single column | Double column |
|---|---:|---:|
| Displayed equation, per row | 16 | 32 |
| Figure | `150/r + 20` | `600/r + 40` |
| Table | `13 + 6.5n` | `26 + 13n` |

The five-page REVTeX estimate is approximate. For budgeting, include ordinary appendices. The [guide][length] gives no PRResearch appendix exemption or separate 1.5-column formula. Report any estimate for intermediate widths explicitly. The separate PRX counting table assigns 170 or 340 words per figure and imposes no cap on a Research Article.

## Manuscript structure and presentation

- **Abstract.** Use one independent paragraph, roughly 5% of the article and **under 500 words** for these journals. Exclude displayed equations, tables and numbered citations. If essential, give the source inline. Report quantities, systems and conditions for experiments. [Style Guide II.E][abstract] · [Style Basics][basics]
- **Headings.** Regular and Research Articles use centered bold uppercase principal headings numbered I, II, etc. PRResearch Letter headings are optional. When used, indent an unnumbered italic sentence-case heading, end it with a period, then continue in upright text after a space. The choice to label both Introduction and Conclusions is a drafting preference. [Style Guide II.G.1][heads]
- **Appendices.** In these journals place them after declarations and before references. Use principal headings, letter multiple appendices and subtitle all if any have subtitles. Start equations at (A1) even for a single appendix. Continue figure and table numbering from the body. Include explanatory text. Letter examples with run-in back matter document typesetting practice. Keep the formal heading role distinct from its visual rendering. [Style Guide II.N–Q][back]
- **Citations.** Use a single list in first-citation order with bracketed numbers, including caption sources and endnotes. Verify the rendered titles. [PRResearch][r] discourages a closing Note added for new literature. Incorporate relevant developments in the argument. [Style Basics][basics] · [REVTeX release notes][revtex]

## Figures and tables at publication size

| Check | APS guidance |
|---|---|
| Width and legibility | Plan for about **8.5 cm** in one column, with 1.5 or 2 columns for detail. Aim for **≥2 mm** height for the smallest capitals and digits, **≥1 mm** marker diameter and **≥0.18 mm** (about 0.5 pt) line width after scaling. Check actual glyph height. [Style Basics][basics] · [Style Guide II.U][fig] |
| Interpretation | Number figures in Arabic order of first citation. Provide one self-contained caption explaining each panel (a), (b), etc. Identify curves and symbols in the legend or caption. Put units in parentheses after axis quantities. Describe image adjustments in the caption. Combine panels into one file when possible. [Style Basics][basics] |
| Accessibility | Use clear backgrounds, high contrast, accessible palettes, descriptive links and redundant labels, symbols or line styles. Check that grayscale preserves meaning where applicable. A universal RGB or CMYK profile and a mandatory separate alt-text file are **unconfirmed**. [PRX accessibility][x] · [Style Guide II.U][fig] |
| Figure files | APS prefers PS, EPS, JPG or PNG, with high-resolution JPG or PNG for photographs. Avoid scans. APS prefers ≥600 dpi for scans and drawing output where resolution applies. **Conditional** on online color paired with grayscale print, use PS or EPS for production and check both versions. No general ban on vector PDF was confirmed. [Style Basics, Figures][basics] · [Style Guide II.U][fig] |
| Tables | Cite numbered tables in Roman order. Use a self-contained caption, headings with units, a single rule under headings, no vertical rules and lowercase lettered notes below. Very short inline tabulations may remain unnumbered. Repeat headings on continued pages. [Style Guide II.T][tables] · [Style Basics][basics] |
| Placement | [PRResearch][r] strongly encourages figures near the relevant text. The published layout places single-column floats in page corners and wider floats at top or bottom. These are production conventions. Avoid forcing exact coordinates in author files. [Style Guide II.T.1][tables] · [Submission guide, Acceptance][web] |

## Disclosures and supporting materials

1. **Required at submission.** Enter a complete [Data Availability Statement][das] in the form even when included in the paper. Address original computations, scripts and notebooks as well as measurements. A no-data declaration requires a factual basis. Cite public research data and software in both the bibliography and statement, giving creators, title, year, applicable version, repository and persistent identifier. Public deposit is encouraged. Explain embargoes and access restrictions. APS expects reasonable private access where permitted. Protect sensitive data and verify commitments with authors.
2. **Required declarations.** Obtain authors' actual conflicts and disclose potential conflicts at submission. The publication sequence is acknowledgments and applicable contribution paragraphs, Data Availability, Conflicts of Interest, then any AI Use Disclosure. APS inserts the data statement from the submission record. Check the proof for consistency and duplication. [Editorial policies][policies] · [Style Guide II.J–P][declarations]
3. **Conditional on AI use.** Keep a record of all use. Disclose substantive assistance in the submitted paper, including scientific drafting, reasoning, synthesis, figure generation or consequential code and analysis. Identify the tool and version, task and human verification. Also document research use in methods and explain generated figures in their captions. Light editing alone is exempt from disclosure. The [AI policy][ai] and [Style Guide II.J, II.P][declarations] take precedence over the older acknowledgment suggestion still present in [Style Basics][basics].
4. **Conditional on Supplemental Material (SM).** Keep essential evidence in the paper. Cite one numbered SM entry describing the deposit with the publisher URL placeholder. Include SM-only sources in the main bibliography. Submit publication-ready files separately, with **README.TXT** and a useful Description for each deposit. Prefer PDF for text. APS does not copyedit SM or issue proofs for it. [SM instructions][sm] · [File types](https://journals.aps.org/authors/common-file-types-extensions)

## Submission package by stage

- **Review.** A single main PDF including text, tables and figures suffices for the manuscript at initial submission or revision. Upload textual SM separately. Verify author consent, contact details, research affiliations, one corresponding author with authenticated ORCID, title, abstract, declarations and PhySH terms including a primary choice. PRX and PRResearch also use up to three subject areas. [Web submission guide][web] · [Authorship][policies]
- **Editorial materials.** Explain fit, context, findings, relevant prior submissions and applicable referee requests in the cover letter. Disclose related manuscripts. For joint submissions name each companion in the relevant letters. A universal stand-alone 100-word suitability statement for these three journals is **unconfirmed**. For revision or transfer, supply clean and marked versions, a change list, an updated letter and a point-by-point reply if reviewed. [PRX][x] · [PRX Quantum][q] · [PRResearch][r] · [Editorial Info][web]
- **Acceptance.** Provide current sources. APS prefers REVTeX, accepts LaTeX or Word, and specifies one main text file including tables and captions. The [Acceptance instructions][web] specify ASCII TeX without control codes and lines of at most 80 characters. Keep those constraints on a production copy. Use native structure, include the final BibTeX-generated `.bbl` directly in the main TeX and provide separate figures. APS recommends flat directories and simple ASCII filenames. Rebuild the package and inspect the submission preview. [REVTeX FAQ][faq] · [Tips, Source File Submission][tips]

[x]: https://journals.aps.org/prx/authors
[q]: https://journals.aps.org/prxquantum/authors
[r]: https://journals.aps.org/prresearch/authors
[length]: https://journals.aps.org/authors/length-guide
[basics]: https://journals.aps.org/authors/style-basics
[web]: https://journals.aps.org/authors/web-submission-guidelines-physical-review
[policies]: https://journals.aps.org/authors/editorial-policies
[das]: https://journals.aps.org/authors/data-availability-statements
[ai]: https://journals.aps.org/authors/appropriate-use-ai-tools
[sm]: https://journals.aps.org/authors/supplemental-material-instructions
[revtex]: https://journals.aps.org/revtex
[faq]: https://journals.aps.org/revtex/revtex-faq
[tips]: https://journals.aps.org/authors/tips-authors-physical-review-physical-review-letters
[style]: https://res.cloudinary.com/apsphysics/image/upload/APS_Journals_Style_Guide_Authors022326_guzwhx.pdf
[abstract]: https://res.cloudinary.com/apsphysics/image/upload/APS_Journals_Style_Guide_Authors022326_guzwhx.pdf#page=11
[heads]: https://res.cloudinary.com/apsphysics/image/upload/APS_Journals_Style_Guide_Authors022326_guzwhx.pdf#page=12
[declarations]: https://res.cloudinary.com/apsphysics/image/upload/APS_Journals_Style_Guide_Authors022326_guzwhx.pdf#page=20
[back]: https://res.cloudinary.com/apsphysics/image/upload/APS_Journals_Style_Guide_Authors022326_guzwhx.pdf#page=23
[tables]: https://res.cloudinary.com/apsphysics/image/upload/APS_Journals_Style_Guide_Authors022326_guzwhx.pdf#page=37
[fig]: https://res.cloudinary.com/apsphysics/image/upload/APS_Journals_Style_Guide_Authors022326_guzwhx.pdf#page=44
