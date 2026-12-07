# Submission preparation — P3

The [current canonical English article](../../readable-edition/P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P3 — Submission edition (v0.19, LaTeX)

Journal-style typeset edition of *From Obstruction to Minimum Requalification: QUBO/Ising verifiable formulation and quantum variational route for decision sufficiency* (Paper 3).
English master. **Typeset directly from the author's v0.19 text**: the wording of every paragraph is the author's
(checked by script against `../../P3_Minimal_Requalification_QUBO_Ising_v0.19.docx`). Theorems V1–V3, Propositions V4–V5, proofs,
the instance, the numbers, the runnable demonstration and the edition record are unchanged.

## Contents
- `P3_Minimal_Requalification_QUBO_Ising_Submission_Edition_v0.19.pdf` — compiled manuscript (18 pages).
- `p3.tex`, `part1..3.tex`, `p3.py` — LaTeX source (pdflatex; the reference list is in `part3.tex`). Build: `latexmk -pdf p3.tex`.
- `figs/` — six figures, PDF + PNG, and `make_figs.py`. Figures 1, 2 and 4 are computed from the article's own instances
  (coverage matrix; the five feasible menus from the enumeration of all 128 assignments; the four assignments of E0 and E1);
  the script also re-checks the worked examples of Procedure V3, Propositions V4 and V5, the sensor-selection example,
  H_PC = −ν on all 64 assignments and the quadratization penalty. Figures 3, 5 and 6 are schematics with the author's labels.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`; CSV rows with `edition` = `submission`)
- Typesetting: theorem/proposition and proof environments; mathematics in LaTeX notation with five numbered displays; booktabs tables with added captions.
- Citations keep the author's numbering [1]–[19]; source notes [FG7], [FG11], [EC3], [IM3] kept verbatim in Appendix B.
- Citation calls added (no new sentences): Lucas 2014, Hadfield et al. 2019, Egger et al. 2021; DOIs added to [15] and [17]. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim; Figures 1, 2 and 4 followed by a short key added by Claude. Figure 1 is placed at the start of §1.
- Added: keywords, MSC codes, Declarations block.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.

Licence: CC BY-SA 4.0, attribution retained.

</details>
