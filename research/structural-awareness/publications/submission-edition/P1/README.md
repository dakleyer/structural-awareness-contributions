# Submission preparation — P1

The [current canonical English article](../../readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P1 — Submission edition (v1.14, LaTeX)

Journal-style typeset edition of *The Obstruction Theorem and Interface Sufficiency under Context Change: Local consistency, preservation of distinctions, and requalification of the receiving decision* (Paper 1, Dossier-D3).
English master. **Typeset directly from the author's v1.14 text**: the wording of every paragraph is the author's
(checked by script against `../../P1_Obstruction_and_Interface_Sufficiency_v1.14.docx`). Propositions, theorems, proofs,
numbers, the executable demonstration and the edition record are unchanged.

## Contents
- `P1_Obstruction_and_Interface_Sufficiency_Submission_Edition_v1.14.pdf` — compiled manuscript (17 pages).
- `p1.tex`, `part1..4.tex`, `p1.py` — LaTeX source (pdflatex; the reference list is in `part4.tex`). Build: `latexmk -pdf p1.tex`.
- `figs/` — six figures, PDF + PNG, and `make_figs.py`. Figure 2 is drawn from the paper's own executable demonstration,
  Figure 4 from a small instance of the D3-R1 coverage condition, Figure 5 from the Fréchet interval of the QAVA example;
  assertions in the script check every value shown and the worked numbers of §3.1, §3.2 and §4.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`)
- Typesetting: statement environments with the author's identifiers (D3-S1, D3-D1, D3-D2, D3-N1, D3-O1, D3-C1, D3-C2, D3-R1); proofs in proof environments; two numbered displays; booktabs tables with added captions.
- Citations keep the author's numbering [1]–[21]; source notes [FG1], [EC1], [IM1] kept verbatim in Appendix B.
- Citation calls added (no new sentences): Givan–Dean–Greig, Paige–Tarjan, Shannon, Nelsen, Fleiss; published version of Abramsky–Brandenburger added to [8]. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim; Figures 2, 4 and 5 followed by a short key added by Claude. Figure 5 caption: "[0; 0,1]" written "[0, 0.1]".
- Added: keywords, MSC codes, Declarations block.
- Flagged, not changed: proof of D3-N1 ("Either of the two errors…", presumably "at least one"); a missing full stop after the link text in §3.3.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.

Licence: CC BY-SA 4.0, attribution retained.

</details>
