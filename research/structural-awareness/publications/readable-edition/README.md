# Readable edition (recommended reading version)

> **English is the master version.** All Spanish-language editions of these papers are **deprecated (descatalogadas)** — see [`../SPANISH_DEPRECATED.md`](../SPANISH_DEPRECATED.md). Only the English text is maintained and edited.

This folder holds a plain-language rewrite of the latest English version of each paper (P1–P4, R1 = P5, R2 = P6, R3 = P7) and the A4-S1 supplement, typeset in the same editorial layout (with the magazine-quality figures) as [`../editorial-edition/`](../editorial-edition/).

## What changed, and what did not

Every paragraph was revisited one by one so that it reads naturally: shorter sentences, active voice where possible, and less stacked, machine-like phrasing. The **content of each paragraph is the same**.

- **Unchanged:** all numbers, symbols, equations, tables, figures, citations and source identifiers; headings; code listings; the reference list; the edition history in Appendix B; and the formal statements of propositions, theorems and definitions (kept verbatim). Proofs received only light smoothing of the connecting prose.
- **Changed:** the wording of explanatory paragraphs, captions and transitions.
- **Checked automatically:** for each rewritten paragraph, a script compared the numbers, mathematical symbols, citations and qualifier words (not, only, exactly, at most, iff…) against the source and flagged any difference for manual review. A few benign flags (punctuation of em-dashes, comma in `p=0.01, c=1`) remain by design.
- **Not independently re-verified:** the scientific claims themselves are those of the source papers; this edition does not add or remove any claim.

The authoritative wording for citation purposes remains the versioned `.docx`/`.pdf` in the parent folder; use the readable edition for reading.

## Before / after, paragraph by paragraph

[`before-after/`](before-after/) holds one PDF per paper with the original paragraph (left) next to the readable paragraph (right), words removed in red and words added in green. Only paragraphs that actually changed are shown (headings appear as context); the rest are identical. The two texts have the same number of paragraphs, so they align one to one.

| Paper | Paragraphs | Changed | Wording changes beyond punctuation/articles |
|---|---|---|---|
| P1 | 197 | 97 | 94 |
| P2 | 310 | 118 | 100 |
| P3 | 211 | 85 | 68 |
| P4 | 178 | 79 | 64 |
| A4-S1 | 186 | 63 | 53 |
| P5 / R1 | 293 | 92 | 51 |
| P6 / R2 | 298 | 112 | 32 |
| P7 / R3 | 407 | 106 | 28 |

About 36% of all paragraphs changed (752 of 2,080); the others are byte-identical to the original. The heaviest rewrites are in P1 and P4; R3 and R2 received only light smoothing. All changed paragraphs with similarity below 0.85 to the original (about 50) were read side by side against their source; none changes what the paragraph says. If the original wording is preferred anywhere, the original (versioned) text in the parent folder is the reference.

| Paper | Readable PDF | Editable DOCX | Source version |
|---|---|---|---|
| P1 | `P1_…_v1.14_Readable.pdf` | `…_Readable.docx` | v1.14 |
| P2 | `P2_…_v0.17_Readable.pdf` | `…_Readable.docx` | v0.17 |
| P3 | `P3_…_v0.19_Readable.pdf` | `…_Readable.docx` | v0.19 |
| P4 | `P4_…_v0.18_Readable.pdf` | `…_Readable.docx` | v0.18 |
| A4-S1 | `A4-S1_…_v0.12_Readable.pdf` | `…_Readable.docx` | v0.12 |
| P5 / R1 | `P5-R1_…_v0.13_Readable.pdf` | `…_Readable.docx` | v0.13 |
| P6 / R2 | `P6-R2_…_v0.14_Readable.pdf` | `…_Readable.docx` | v0.14 |
| P7 / R3 | `P7-R3_…_v0.16_Readable.pdf` | `…_Readable.docx` | v0.16 |

The DOCX files are the rewritten text only; the new figures are integrated in the PDFs.
