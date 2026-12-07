# Submission preparation — P2

The [current canonical English article](../../readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P2 — Submission edition (v0.17, LaTeX)

Journal-style typeset edition of *From Component Validity to Decision Validity: Ecosystem Awareness's distinctive contribution to international standardization and quantum-assisted assessment* (Paper 2, Dossier-D4).
English master. **Typeset directly from the author's v0.17 text**: the wording of every paragraph is the author's
(checked by script against `../../P2_From_Component_Validity_to_Decision_Validity_v0.17.docx`). Propositions, proofs, tables,
numbers, the executable demonstration and the edition record are unchanged.

## Contents
- `P2_From_Component_Validity_to_Decision_Validity_Submission_Edition_v0.17.pdf` — compiled manuscript (24 pages).
- `p2.tex`, `part1..3.tex`, `p2.py` — LaTeX source (pdflatex; the reference list is in `part3.tex`). Build: `latexmk -pdf p2.tex`.
- `figs/` — seven figures, PDF + PNG, and `make_figs.py`. The figures are schematics with the author's labels; before drawing,
  the script re-checks the worked example of §3.3 (pairwise witnesses, empty joint intersection, minimal core, repair) and the
  counts 69,904 / 54,240 in the published exact report of the reconstruction.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`; CSV rows with `edition` = `submission`)
- Typesetting: proposition and proof environments for §3.3 and §6.4; mathematics in LaTeX notation; booktabs tables with added captions.
- Citations keep the author's numbering [1]–[45]; source notes [FG4], [FG5], [FG7], [EC2], [EC10], [IM2] kept verbatim in Appendix B; the "Additional locators" list kept before the references.
- One citation call added (Chinneck and Dravnieks 1991, deletion filter, end of the minimal-conflict proof); DOIs added to entries [14]–[17], [22], [32]–[36]. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim. Figure 1 is placed at the start of §1.
- Added: keywords, MSC codes, Declarations block.
- Flagged, not changed: references [5] and [7] carry "Full text" without a link; subscripts "nuevo"/"anterior" in §6.4.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.

Licence: CC BY-SA 4.0, attribution retained.

</details>
