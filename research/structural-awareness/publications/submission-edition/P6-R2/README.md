# Submission preparation — P6-R2

The [current canonical English article](../../readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P6 / R2 — Submission edition (v0.14, LaTeX)

Journal-style typeset edition of *Effective Human Contribution in Agentic Systems: Capacity, evidence and architectural recovery*.
English master. **Typeset directly from the author's v0.14 text**: the wording of every paragraph is the author's
(checked by script against `../../P6-R2_Effective_Human_Contribution_v0.14.docx`). Theorems, propositions, proofs,
numbers, the executable example and the edition record are unchanged.

## Contents
- `P6-R2_Effective_Human_Contribution_Submission_Edition_v0.14.pdf` — compiled manuscript (29 pages).
- `r2.tex`, `part1..4.tex`, `refs.bib`, `r2.py` — LaTeX source (pdflatex + bibtex). Build: `latexmk -pdf r2.tex`.
- `figs/` — three figures: a schematic of the contribution record and two figures recomputed by exact matching with an
  independent Hall-deficiency check (asserts on every value), PDF + PNG, and `make_figs.py`.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`)
- Typesetting: theorem/proposition environments with the author's numbering (Theorems 1–2; Propositions 1J, 3, 3A, 4, 5, 6, 6A, 7); equation numbers (1)–(5) as in the source; booktabs table.
- Footnotes [1]–[14] kept verbatim; numbered citations added; source notes [FG9], [FG11], [EC6]–[EC8], [IM6] kept verbatim in Appendix B.
- Citation calls added (no new sentences): Parasuraman–Riley, Lee–See, Kuhn, Edmonds–Karp, Hudgens–Halloran, Splawa-Neyman, Imbens–Rubin, Horvitz–Thompson, Berman–Plemmons, Krippendorff, Sandve et al. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim; Figures 2–3 followed by a short key added by Claude.
- Added: MSC codes, Declarations block.
- Flagged, not changed: in the proof of Proposition 7 the text reads `w*=d+Kw`; the fixed point is presumably `w*=d+Kw*`.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.

Licence: CC BY-SA 4.0, attribution retained.

</details>
