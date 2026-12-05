# Reproducing the finite constructions

These are the manuscript authors' mathematical reconstruction programs and outputs. The programs use the Python standard library. Run each verifier in a separate scratch directory so that its newly generated report does not overwrite the published reference report. Compare the generated JSON to the identified reference below. Plotting is optional and may require the dependencies named in each plot program.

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
