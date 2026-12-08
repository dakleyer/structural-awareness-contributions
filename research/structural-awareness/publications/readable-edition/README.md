# Current English editions

<a id="readable-edition-recommended-reading-version"></a>

**Current canonical English editions — adopted 7 December 2026.** Seven main articles and the A4-S1 supplement to P4. These are Claude's reading editions, with the three author-approved precision restorations in P1. Use the PDF for reading and citation, and the DOCX for editable text.

[The single publications index](../PUBLICATIONS.md) introduces the seven articles and P4 supplement.

| Article | Complete paper | Editable source | Focus |
|---|---|---|---|
| P1: The Obstruction Theorem and Interface Sufficiency under Context Change (v1.14; en) | [PDF](P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.pdf) | [DOCX](P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.docx) | Foundations: local validity, receiving operation and interface sufficiency. |
| P2: From Component Validity to Decision Validity (v0.17; en) | [PDF](P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.pdf) | [DOCX](P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.docx) | Positioning: how component evidence supports a concrete decision. |
| P3: From Obstruction to Minimum Requalification — QUBO/Ising (v0.19; en) | [PDF](P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.pdf) | [DOCX](P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.docx) | Optimization: an exact finite minimum-requalification construction and QUBO/Ising encoding. |
| P4: Adaptive Requalification of Quantum Assessment under Context Change (v0.18; en) | [PDF](P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.pdf) | [DOCX](P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.docx) | Certification: preserving or reconstructing assessment evidence after context change. |
| A4-S1: Local Compatibility, Global Admissibility and Requalification — UC21 Supplement (v0.12; en) | [PDF](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.pdf) | [DOCX](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.docx) | Companion to P4: local/global compatibility and a direct finite UC21 obstruction certificate. |
| P5-R1: Information Acquisition Frontiers for Safe and Effective Agentic Decisions (v0.13; en) | [PDF](P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.pdf) | [DOCX](P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.docx) | Decision frontiers: information acquisition, cost, risk, delivery and architectural recovery. |
| P6-R2: Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery (v0.14; en) | [PDF](P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf) | [DOCX](P6-R2_Effective_Human_Contribution_v0.14_Readable.docx) | Human contribution: least-cost qualified recovery, slot-loss reserve, sharp evidence bounds and executable contribution design. |
| P7-R3: Prospective Warning of Systemic Failures from Partial Evidence (v0.16; en) | [PDF](P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.pdf) | [DOCX](P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.docx) | Prospective warning: an exact detector, selective acquisition and complementary signals, with qualified response. |

Internal production history has been removed from the seven main reading editions, with source credits and AI-assistance disclosures retained. Six standalone reference links now identify their source explicitly. The [editorial review record](../REVISION_HISTORY.md#reader-edition-editorial-cleanup--8-december-2026) preserves the scope, predecessor and link-check limits.

<details>
<summary>Editorial discussion, audits and previous editions</summary>

The record below preserves the earlier publication stages and their links. Edition roles and reading recommendations in that dated record are superseded by the current table above.

> **English is the master version.** All Spanish-language editions of these papers are **deprecated (descatalogadas)** — see [`../SPANISH_DEPRECATED.md`](../SPANISH_DEPRECATED.md). Only the English text is maintained and edited.

This folder holds a plain-language rewrite of the latest English version of each paper (P1–P4, R1 = P5, R2 = P6, R3 = P7) and the A4-S1 supplement, typeset in the same editorial layout (with the magazine-quality figures) as [`../editorial-edition/`](../editorial-edition/).

## What changed, and what did not

Every paragraph was revisited one by one so that it reads naturally: shorter sentences, active voice where possible, and less stacked, machine-like phrasing. The **content of each paragraph is the same**.

- **Unchanged:** all numbers, symbols, equations, tables, figures, citations and source identifiers; headings; code listings; the reference list; the edition history in Appendix B; and the formal statements of propositions, theorems and definitions (kept verbatim). Proofs received only light smoothing of the connecting prose.
- **Changed:** the wording of explanatory paragraphs, captions and transitions.
- **Checked automatically:** for each rewritten paragraph, a script compared the numbers, mathematical symbols, citations and qualifier words (not, only, exactly, at most, iff…) against the source and flagged any difference for manual review. A few benign flags (punctuation of em-dashes, comma in `p=0.01, c=1`) remain by design.
- **Not independently re-verified:** the scientific claims themselves are those of the source papers; this edition does not add or remove any claim.

The authoritative wording for citation purposes remains the versioned `.docx`/`.pdf` in the parent folder; use the readable edition for reading.

## Edit log and restorations (7 December 2026)

**[`EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`](EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf)** records every edit made by Claude (Anthropic) to these papers: for each edited paragraph, the original next to the edited text, with its status (KEPT or RESTORED) and the reason for each restoration. The `.csv` with the same name lists every row (paper, paragraph number, section, status, reason, original, edited, current text) for scripted review or restoration. It also lists the edits made in the R3 submission edition.

After a full re-reading against the originals, **147 of the 752 edited paragraphs were restored** (95 on the first pass, then 5 in P5/R1, 2 in P6/R2, 14 in P1, 8 in P2, 5 in P3, 4 in P4 and 13 in A4-S1 on a second pass, and P1 #28 under the author-authorised audit point CL-P1-01) to the author's wording:
- every edit in the **reading guide, abstract and conclusion** of each paper (the hook) was reverted as a rule;
- in the body, any edit that changed modality, strength of a claim, a defined term, or imposed an interpretation on an ambiguous sentence was reverted (29 paragraphs).

605 edits remain (rhythm and function words only). The readable DOCX/PDF files above contain the restored text.

## Before / after, paragraph by paragraph

[`before-after/`](before-after/) holds one PDF per paper with the original paragraph (left) next to the current readable paragraph (right), words removed in red and words added in green. Only paragraphs that still differ are shown. The texts have the same number of paragraphs, so they align one to one.

| Paper | Paragraphs | Edited | Restored | Still differing |
|---|---|---|---|---|
| P1 | 197 | 97 | 28 | 69 |
| P2 | 310 | 118 | 22 | 96 |
| P3 | 211 | 85 | 18 | 67 |
| P4 | 178 | 79 | 18 | 61 |
| A4-S1 | 186 | 63 | 29 | 34 |
| P5 / R1 | 293 | 92 | 15 | 77 |
| P6 / R2 | 298 | 112 | 12 | 100 |
| P7 / R3 | 407 | 106 | 5 | 101 |
| **Total** | **2,080** | **752** | **147** | **605** |

The versioned files in the parent folder were never modified and remain the authoritative text.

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

</details>
