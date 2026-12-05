# Editable figures and finite checks for P1–P4 and the UC21 supplement

These are the 32 author-drawn vector figures used in the published editions of the first four articles and A4-S1. SVG files are editable sources. The complete papers retain the attribution of the QAVA certificate and Ximo's proposed evaluation and pilot, alongside the other sources; preserve those attributions when reusing the illustrations.

| Paper | Focus | Editable figures |
|---|---|---|
| P1 | Obstruction and interface sufficiency | [D3_01](D3_01.svg), [D3_02](D3_02.svg), [D3_03](D3_03.svg), [D3_04](D3_04.svg), [D3_05](D3_05.svg), [D3_QAVA](D3_QAVA.svg) |
| P2 | Decision validity and standardization | [D4_01](D4_01.svg), [D4_02](D4_02.svg), [D4_03](D4_03.svg), [D4_04](D4_04.svg), [D4_05](D4_05.svg), [D4_06](D4_06.svg), [D4_PQC](D4_PQC.svg) |
| P3 | Minimum requalification and QUBO/Ising | [A3_01](A3_01.svg), [A3_02](A3_02.svg), [A3_03](A3_03.svg), [A3_04](A3_04.svg), [A3_05](A3_05.svg), [A3_RUTAS](A3_RUTAS.svg) |
| P4 | Adaptive assessment and certificate conservation | [A4_01](A4_01.svg), [A4_02](A4_02.svg), [A4_03](A4_03.svg), [A4_04](A4_04.svg), [A4_05](A4_05.svg), [A4_COTA](A4_COTA.svg), [A4_MODULOS](A4_MODULOS.svg) |
| A4-S1 | Local compatibility and global admissibility | [UC_01](UC_01.svg), [UC_02](UC_02.svg), [UC_03](UC_03.svg), [UC_04](UC_04.svg), [UC_05](UC_05.svg), [UC_06](UC_06.svg) |

## Reconstruct the stated finite examples

[verify_math.cjs](verify_math.cjs) uses Node.js built-in facilities. Copy it to a scratch directory and run `node verify_math.cjs`. Compare its output with the published [math_verification.json](math_verification.json). The check enumerates the 128 Boolean assignments of UC21 (48 coherent, 8 admissible, 12 locally green and 4 locally green but inadmissible), checks the 128 QUBO assignments (5 feasible, unique minimum cost 5), and reconstructs the analytic QAVA bound with its exact integer numerator and denominator. The recurrence residual is a floating-point numerical check with its declared tolerance.

## Regenerate the illustrations

The preserved [original figure generator](original_build_figures.cjs) produces the first 21 figures. The [additional figure generator](build_new_figures.cjs) produces the 11 additions. Both require Node.js and the `sharp` package and write output to their own directory. Run them in a scratch copy; they also generate PNG reading copies and their own build manifests. The SVG files released here are the exact archived figure bytes, so reading or editing them does not require either generator.

## Provenance

Extracted without changing the selected source bytes from the delivered package `QEA_five_editions_visual_sources_2026-12-05.zip`, SHA-256 `b3f52e2a97d43fe7efcc61e2623c6ceb37f6279f465a0d9dd2f42f28c2957440`. [The public figure manifest](figure-sources.json) maps every released vector to its paper, size and digest. The verification program was rerun on its existing finite constructions and reproduces the delivered report. This publication adds no campaign and changes no manuscript or frozen corpus result.

Original research illustrations and verification implementation: Iván Abril Palma, IMSV / Tegrity.AI, under the repository CC BY-SA 4.0 licence, with source attribution retained.
