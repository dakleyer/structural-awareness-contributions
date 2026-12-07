# Submission preparation — A4-S1

The [current canonical English supplement](../../readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# A4-S1 — Submission edition (v0.12, LaTeX)

Journal-style typeset edition of *Local Compatibility, Global Admissibility and Requalification — UC21 Supplement to Paper 4: finite model, interface sufficiency, and direct obstruction certificate*.
English master. **Typeset directly from the author's v0.12 text**: the wording of every paragraph is the author's
(checked by script against `../../A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12.docx`). Definitions 2.1–2.7 and 6.1–6.2,
Propositions 1, 2 and L with their proofs, Corollary 5.2, the UC21-R instance, the controls, the executable demonstration and the edition record are unchanged.

## Contents
- `A4-S1_Local_Compatibility_Global_Admissibility_UC21_Submission_Edition_v0.12.pdf` — compiled manuscript (14 pages).
- `a4s1.tex`, `part1..3.tex`, `a4_s1.py` — LaTeX source (pdflatex; the reference list is in `part3.tex`). Build: `latexmk -pdf a4s1.tex`.
  `a4_s1.py` is the executable demonstration, identical line by line to the code in the .docx and to `reproduction/reader-lab/a4_s1.py`.
- `figs/` — six figures, PDF + PNG, and `make_figs.py`. Figure 3 is computed: each column's YES/NO is the value of the predicate A.
  The script also re-checks by assertion Proposition 1 (the three sections glue to the unique g with A = false), the UC21-R′ variant (A = true),
  Proposition 2 (π₃ = PASS on both sections) and the Appendix A.2 counts (48 coherent, 12 authorized, 8 admissible, 4 obstructed).
  Figures 1, 2 and 4–6 are schematics with the author's labels.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`; CSV rows with `edition` = `submission`)
- Title block: the same words, with "UC21 Supplement to Paper 4" moved from the title to the subtitle.
- Typesetting: definition, statement, corollary and proof environments; mathematics in LaTeX notation with two numbered displays; the contexts, A/B/C/D semantics, examples and protocol items as bulleted lists; booktabs variables table with an added caption.
- References: same author-year list and order; DOIs added to Abramsky & Brandenburger 2011, Busemeyer & Bruza 2012 and Rovelli 1996. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim; Figure 3 followed by a short key added by Claude. Figure 1 is placed at the start of §1.
- Added: keywords, MSC codes, Declarations block.
- Flagged, not changed: "(P)" in §§1 and 9 where the question is labelled (Q); the edition-history lines still describe v0.4 (and "this v0.2" in the X.800 reference); a full stop that appears to be missing after the link "annex change log".

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.

Licence: CC BY-SA 4.0, attribution retained.

</details>
