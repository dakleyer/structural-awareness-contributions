# P7 / R3 — Submission edition (v0.16, LaTeX)

Journal-style typeset edition of *Prospective Warning of Systemic Failures from Partial Evidence*.
English master. Scientific content, theorems, proofs, numbers and constructed examples are those of
`P7-R3_Prospective_Warning_Frontiers_v0.16`; nothing was removed or diluted.

## Contents
- `P7-R3_Prospective_Warning_Submission_Edition_v0.16.pdf` — compiled manuscript (34 pages).
- `r3.tex`, `part1..4.tex`, `refs.bib`, `r3.py` — LaTeX source (pdflatex + bibtex, `natbib`, `unsrtnat`, `cleveref`).
  Build: `latexmk -pdf r3.tex`.
- `figs/` — five figures redrawn from the closed-form expressions of the text (exact `Fraction` arithmetic with asserts),
  PDF (vector) + PNG, and `make_figs.py`. File numbers differ from the in-text order:
  `R3_fig5` is Figure 4 (failure-count precision) and `R3_fig4` is Figure 5 (chronology).

## Editorial changes (declared)
1. Typesetting: numbered theorem environments, equation numbering, booktabs table, running heads, cross-references by label.
2. Figures: redrawn in a uniform journal style (serif Computer-Modern text, colour-blind-safe palette, panel letters, no in-image titles).
3. Bibliography: 52 entries (was 24 inline mentions). 28 added references are classical or methodological neighbours
   (Neyman–Pearson, Dantzig–Wald, Blackwell, Howard, Hoeffding, Clopper–Pearson, Horvitz–Thompson, Heckman, TRIPOD, …).
   All DOIs were resolved against Crossref. **The added references were checked at record level only (title, authors, year, DOI); they were not read in full.**
4. Text additions (small, flagged): a *Notation* paragraph in §1; one positioning sentence in §4.2 relating Thm 1 to the
   generalized Neyman–Pearson lemma (Dantzig–Wald); a Declarations block; abstract, keywords and MSC line.
5. Cross-reference fix: the Section 7 pointer in the original to the prospective experiment now points to §§7 and 10.
6. Stale line corrected: "Spanish editions retained" → Spanish editions are deprecated (English is master).

## To be completed by the author before submission
- Competing-interests and funding statements (placeholders in *Declarations*).
- Choice of venue and its template; venue suggestions were deliberately not made in the manuscript.
- Referee-style limits to be aware of: all results are for constructed finite laws, with no empirical validation yet;
  novelty relative to the generalized Neyman–Pearson lemma lies in acquisition, robustness and receiving-capacity certificates.

Licence: CC BY-SA 4.0, attribution retained.
