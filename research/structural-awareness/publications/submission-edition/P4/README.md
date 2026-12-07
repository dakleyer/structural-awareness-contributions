# Submission preparation — P4

The [current canonical English article](../../readable-edition/P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P4 — Submission edition (v0.18, LaTeX)

Journal-style typeset edition of *Adaptive Requalification of Quantum Assessment under Context Change: operating contract, certificate retention and prospective protocol* (Paper 4).
English master. **Typeset directly from the author's v0.18 text**: the wording of every paragraph is the author's
(checked by script against `../../P4_Adaptive_Quantum_Assessment_Requalification_v0.18.docx`). Propositions A4-R1–A4-R4, their proofs,
the absorbing examples, the numbers, the executable demo and the edition record are unchanged.

## Contents
- `P4_Adaptive_Quantum_Assessment_Requalification_Submission_Edition_v0.18.pdf` — compiled manuscript (16 pages).
- `p4.tex`, `part1..3.tex`, `p4.py` — LaTeX source (pdflatex; the reference list is in `part3.tex`). Build: `latexmk -pdf p4.tex`.
  `p4.py` is the executable demo of §9, identical line by line to the code in the .docx and to `reproduction/reader-lab/p4.py`.
- `figs/` — seven figures, PDF + PNG, and `make_figs.py`. Figure 1 (joint-risk range [0, 0.1], independence 0.01, qualified bound 0.03,
  threshold 0.05) and Figure 3 (QAVA reference 1 − 0.995^T, T = 0…10) are computed with exact fractions; the script also re-checks the
  A4-R3 defects and corrected bound (0.0586678434410738; exact new risk 0.0584056497897878), the A4-R4 window
  (L = 0.0009777974 per minute, H = 11.36241, last start 9.36241), the two-renewal schedule of §4.3 and the unitary invariance of Tr(Wρ).
  Figures 2 and 4–7 are schematics with the author's labels.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`; CSV rows with `edition` = `submission`)
- Typesetting: proposition and proof environments; mathematics in LaTeX notation with five numbered displays; booktabs tables with added captions.
- Typographic only: A4-R2 "W′t=VWtV†" set as W′_t = V W_t V† (the Word subscript covered "tV"); Figure 1 caption "[0; 0.1]" set as [0, 0.1].
- Citations keep the author's numbering [1]–[18]; source notes [FG3], [FG10], [EC4], [IM4] kept verbatim after the Appendix and listed as entries [19]–[22].
- DOIs added to [9]–[11] and the published version of [17] (Tabuada, IEEE TAC 2007). **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim; Figures 1 and 3 followed by a short key added by Claude. Figure 1 is placed at the start of §1.
- Added: keywords, MSC codes, Declarations block.
- Flagged, not changed: subscripts C_nuevo / C_anterior in A4-R1 (the author's Figure 4 uses "C previous" / "C new"); a full stop that appears to be missing after the link text in §4.3 ("… author's manuscript The operational bridge …").

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.

Licence: CC BY-SA 4.0, attribution retained.

</details>
