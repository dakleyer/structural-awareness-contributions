# Submission preparation — P7-R3

The [current canonical English article](../../readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P7 / R3 — Submission edition (v0.16, LaTeX)

Journal-style typeset edition of *Prospective Warning of Systemic Failures from Partial Evidence*.
English master. Scientific content, theorems, proofs, numbers and constructed examples are those of
`P7-R3_Prospective_Warning_Frontiers_v0.16`; nothing was removed or diluted.

> **Correction (7 December 2026).** The first version of this edition (commit 3f38c80) was typeset from the
> readable edition instead of the author's v0.16 text. Every paragraph has now been returned to the author's
> wording and checked by script against the v0.16 .docx; all corrections are listed line by line in
> `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`.

## Contents
- `P7-R3_Prospective_Warning_Submission_Edition_v0.16.pdf` — compiled manuscript (34 pages).
- `r3.tex`, `part1..4.tex`, `refs.bib`, `r3.py` — LaTeX source (pdflatex + bibtex, `natbib`, `unsrtnat`, `cleveref`).
  Build: `latexmk -pdf r3.tex`.
- `figs/` — five figures redrawn from the closed-form expressions of the text (exact `Fraction` arithmetic with asserts),
  PDF (vector) + PNG, and `make_figs.py`. Figure numbering and placement follow the source (Figure 4 chronology, Figure 5 failure-count precision).

## Editorial changes (declared)
1. Typesetting: numbered theorem environments, equation numbering, booktabs table, running heads, cross-references by label.
2. Figures: redrawn in a uniform journal style (serif Computer-Modern text, colour-blind-safe palette, panel letters, no in-image titles). Captions are the author's captions verbatim followed by a panel key.
3. Bibliography: 52 entries (was 24 inline mentions). 28 added references are classical or methodological neighbours
   (Neyman–Pearson, Dantzig–Wald, Blackwell, Howard, Hoeffding, Clopper–Pearson, Horvitz–Thompson, Heckman, TRIPOD, …).
   All DOIs were resolved against Crossref. **The added references were checked at record level only (title, authors, year, DOI); they were not read in full.**
4. Text additions (small, flagged in the edit log): a *Notation* paragraph in §1; one sentence in §4.2 relating Eq. (3) to the
   generalized Neyman–Pearson lemma (Dantzig–Wald); one clause in §4.3 citing active feature-value acquisition; the subsection heading "External illustrations"; a Declarations block; MSC line.
5. (Withdrawn 7 Dec.) The earlier change of a Section 7 cross-reference was reverted to the author's text.
6. Stale line corrected: "Spanish editions retained" → Spanish editions are deprecated (English is master).

## To be completed by the author before submission
- Competing-interests and funding statements (placeholders in *Declarations*).
- Choice of venue and its template; venue suggestions were deliberately not made in the manuscript.
- Referee-style limits to be aware of: all results are for constructed finite laws, with no empirical validation yet;
  novelty relative to the generalized Neyman–Pearson lemma lies in acquisition, robustness and receiving-capacity certificates.

Licence: CC BY-SA 4.0, attribution retained.

</details>
