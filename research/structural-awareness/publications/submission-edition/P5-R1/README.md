# Submission preparation — P5-R1

The [current canonical English article](../../readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P5 / R1 — Submission edition (v0.13, LaTeX)

Journal-style typeset edition of *Information Acquisition Frontiers for Safe and Effective Agentic Decisions*.
English master. **Typeset directly from the author's v0.13 text**: the wording of every paragraph is the author's
(checked by script against `../../P5-R1_Information_Acquisition_Frontiers_v0.13.docx`). Theorems, proofs, numbers,
the executable example and the edition record are unchanged.

## Contents
- `P5-R1_Information_Acquisition_Frontiers_Submission_Edition_v0.13.pdf` — compiled manuscript (26 pages).
- `r1.tex`, `part1..3.tex`, `refs.bib`, `r1.py` — LaTeX source (pdflatex + bibtex). Build: `latexmk -pdf r1.tex`.
- `figs/` — three figures redrawn from the formulas of the text with exact rational arithmetic and asserts on every
  quoted number (PDF vector + PNG) and `make_figs.py`.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`)
- Typesetting: theorem/lemma/corollary environments with the author's titles and numbering; equation numbers (1)–(20) as in the source; booktabs table.
- Footnotes [1]–[7] kept verbatim; numbered citations added; source notes [FG8], [EC5], [EC10], [IM5] kept verbatim in Appendix C.
- Citation calls added (no new sentences) to classical neighbours: Lindley, Howard, DeGroot, Herbei–Wegkamp, Dorfman, Saar-Tsechansky et al., Krause–Guestrin, Rockafellar, Altman, Puterman, Sandve et al. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim, followed by a panel key added by Claude.
- Added: MSC codes, Declarations block.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.
- Referee-level limits: results are proved for the stated finite contracts; empirical transfer requires the reduction of Section 10.

Licence: CC BY-SA 4.0, attribution retained.

</details>
