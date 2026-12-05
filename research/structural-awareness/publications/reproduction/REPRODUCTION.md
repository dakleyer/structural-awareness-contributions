# Reproducing the finite constructions

These are the manuscript authors' mathematical reconstruction programs and outputs. The programs use the Python standard library. Copy the chosen verifier into a separate scratch directory, then run that copy so its generated report does not overwrite the published reference. Compare the generated JSON to the identified reference below. Plotting is optional and may require the dependencies named in each plot program.

| Paper | Verifier | Published reference | Figures |
|---|---|---|---|
| R1/P5 original finite families | [verify_frontiers.py](R1/verify_frontiers.py) | [verification_results.json](R1/verification_results.json) | [plot_frontiers.py](R1/plot_frontiers.py); two complete figures in the paper |
| R1/P5 v0.2 signal recovery | [verify_signal_frontier.py](R1/verify_signal_frontier.py) | [signal_frontier_report.json](R1/signal_frontier_report.json) | Twelve profiles; forty-eight target comparisons |
| R2/P6 qualified human contribution | [verify_r2.py](R2/verify_r2.py) | [verification_results.json](R2/verification_results.json) | [Capacity](R2/capacity_recovery.svg), [contribution chain](R2/contribution_chain.svg), [plot source](R2/plot_r2.py) |
| R3/P7 prospective warning | [verify_r3.py](R3/verify_r3.py) | [r3_exact_report.json](R3/r3_exact_report.json) | [Warning frontier](R3/warning_frontier.svg), [response timeline](R3/warning_response_timeline.svg) |

R1's original report checks the original finite families; the separate signal report checks the added mandatory-phase signal construction. R3 evaluates a declared synthetic law with exact rational arithmetic; it does not estimate an operational failure rate. The proofs, policy classes, observation contracts and scope are in the complete papers. Existing corpus studies and source evidence remain at their original paths.

P1–P4 and A4-S1 retain their mathematical source references, numerical examples and source links inside their complete reading editions. This package does not rename, move or rerun those corpus campaigns.

## P1–P4 and A4-S1 source release

[Editable figures and verification code](P1-P4/FIGURES.md) are public: 32 SVG sources, the two original figure generators, the finite verifier and its delivered output. The original source package remains preserved; no raw private working records are copied into this release.

## R2 and R3 v0.2 strengthening

| Paper | Added verifier | Exact reference report | Coverage |
|---|---|---|---|
| R2 | [verify_r2_strengthening.py](R2/verify_r2_strengthening.py) | [r2_strengthening_report.json](R2/r2_strengthening_report.json) | Weighted slot repair versus exhaustive assignment, Hall-cut activation, uncertainty cost monotonicity, causal completions, both oracle endpoints and arbitrary slot-loss reserve |
| R3 | [verify_r3_strengthening.py](R3/verify_r3_strengthening.py) | [r3_strengthening_report.json](R3/r3_strengthening_report.json) | Common-posterior prefix and single-budget minimum, selective-query primal/dual vertices, two-context decomposition, mixed certificate, complete investment curve, rare-precursor frontier and receiving batches |

Both added programs use only Python's standard library. Copy each chosen .py file into a separate scratch directory and run that copy with Python 3. Each program writes its JSON report beside its own script. Compare it to the named reference report. Keep the original programs and reports alongside these additions: the older counts describe the older constructions and endpoints. The new files establish finite reconstruction of the stated models; proofs in the papers give the general results.

The applied [R2](../R2_VNext.md) and [R3](../R3_VNext.md) reviews link each stronger statement to its exact edit, source and verification.
