# Reproducing the finite constructions

## Start here: executable examples for each article

Each current article contains a complete, runnable Python example. Copy its block into the named file and run it with Python 3, or use these published sources. The examples expose the paper's main distinction with a positive result and a contrasting control. They use only Python's standard library.

| Paper | Executable | Result to inspect |
|---|---|---|
| P1 | [p1.py](reader-lab/p1.py) | A separating pair for the coarse interface; a decoder for the refined interface. |
| P2 | [p2.py](reader-lab/p2.py) | Pairwise agreement with no common witness; an inclusion-minimal conflict and its repair. |
| P3 | [p3.py](reader-lab/p3.py) | All 128 QUBO assignments: five feasible menus, one optimum of cost 5. |
| P4 | [p4.py](reader-lab/p4.py) | Latest certified renewal start 9.362406 minutes; starting at 9 versus 10. |
| R1/P5 | [r1.py](reader-lab/r1.py) | Exact cost–risk steps while legitimate success remains 95%. |
| R2/P6 | [r2.py](reader-lab/r2.py) | Qualified coverage 6, 6, 7, 8, 5 under the five pool changes. |
| R3/P7 | [r3.py](reader-lab/r3.py) | 50%, 75%, 90%, 100% worst-mode sensitivity at unchanged 1% alert load. |
| A4-S1 | [a4_s1.py](reader-lab/a4_s1.py) | 48 coherent states, 8 admissible; completed requalification changes the decision. |

From the repository root, run all examples and cross-checks:

```sh
python research/structural-awareness/publications/reproduction/reader-lab/run_all.py
```

[The combined report](reader-lab/execution_report.json) records the exact outputs, code hashes and finite cross-check counts. The programme rejects `-O` and `PYTHONOPTIMIZE`, which would disable assertions. Run it with the normal Python interpreter. Inputs are explicit at the top of each example; its assertions state the reference instance's expected result. Change the inputs and expected contract together when exploring a different model.

The review also reran all 13 preserved verification programmes listed below, including the original JavaScript verifier for P1–P4/UC21. Their 13 regenerated reports matched the published references. The examples illustrate the declared models; the papers retain their general mathematical proofs and source attribution.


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

## R3 v0.3 robust context development

[verify_r3_robust.py](R3/verify_r3_robust.py) uses standard-library exact fractions to enumerate primal vertices and nonnegative basis dual certificates. Its [reference report](R3/r3_robust_report.json) covers 27 robust detectors, six robust query programmes, 81 joint-law mixtures and 30 context-switch certificates. It includes unequal prevalences and the single-law reduction to the v0.2 mixed certificate. Copy the script into a scratch directory and run that copy; it writes the report beside its script.

[The editable robust frontier](R3/robust_context_recovery.svg) is generated by [plot_r3_robust.py](R3/plot_r3_robust.py). SVG output uses the standard library; optional PNG output uses Pillow. Its points follow the proved function min(1,1/2+B/0.04) for p=0.01 and c=1. These are mathematical construction values. The earlier programs and reports remain available and unchanged.

## R3 v0.4 strengthening audit

[verify_r3_audit_strengthening.py](R3/verify_r3_audit_strengthening.py) and its [reference report](R3/r3_audit_strengthening_report.json) reconstruct the imperfect-service frontier and dual, inverse target budgets, weighted qualified dispatch and logged-query evidence. The report distinguishes 64 eligibility graphs from their 256 graph/weight cases. The query checks enumerate observable records, including nonquery branches, and exhibit the queried-only population bias.

Copy the verifier into a scratch directory and run Python without -O or PYTHONOPTIMIZE; the program explicitly rejects disabled assertions. It writes the report beside its script. All computation uses the standard library. The earlier finite checkers and their reports remain intact.

[The editable service-quality frontier](R3/imperfect_context_frontier.svg) is generated by [plot_r3_quality.py](R3/plot_r3_quality.py): SVG uses the standard library and PNG output optionally uses Pillow. Its three curves follow the proved function 1/2+γ(1/2−e)min(1,B/0.02), with p=0.01 and c=1. These are exact constructed profiles, not field measurements.


## Corpus to articles — four proved additions

The P1 v1.1, P3 v0.6, P4 v0.5 and P6/R2 v0.3 additions share an independent finite reconstruction of each stated model. Run from this directory:

```sh
python corpus-to-articles/verify_additions.py
```

The standard-library programme writes its JSON result to standard output and returns a failing process if any check fails; it has no external data, service or dependency. Compare it with [the exact recorded output](corpus-to-articles/exact_report.json). It checks stable refinement against pair reachability and witnesses, witness-driven menus against a complete decoder, rational operator-defect bounds against traces, and joint resource assignments against recursive enumeration and dual bounds. The reservation check enumerates six two-transaction interleavings. These are explicit finite constructions; the broader theorems are supported by the proofs in the papers.

[P1 review](../P1_VNext.md), [P3 review](../P3_VNext.md), [P4 review](../P4_VNext.md), [R2 review](../R2_VNext.md). Historical verifiers and their reports remain unchanged. The new operator fixtures test terminal effects; the separate absorbing example establishes first-passage semantics.


## Tegrity articles — three proved additions

Run `python tegrity-articles/verify_additions.py` from this reproduction directory; the program uses only the Python standard library. Compare the output with [the published exact report](tegrity-articles/exact_report.json). The [program](tegrity-articles/verify_additions.py) checks 9,216 clarification models against explicit policy trees, 69,904 common-witness models (54,240 infeasible) against separately enumerated control subsets, and 1,536 sampling profiles against 9,216 fully enumerated samples, with 768 positive-arrangement profiles.

P2 §3.3 proves the shared acceptable-path criterion and the inclusion-minimal conflict certificate. R1 §9.6 proves the exact finite clarification recursion, including authorized state transitions and time. R3 §8.5 proves the finite-frame sampling law and conditional-error bound; the 100-record example needs 25 perfect examinations or 28 under a 0.1 conditional miss bound for a 95% guarantee. The theoretical statements follow their proofs; finite checks reconstruct these declared instances. No organizational experiment or new empirical validation is reported.


## Second source pass — interfaces, source loss, expiry and generated work

Run `python second-pass/verify_second_pass.py` from this reproduction directory. [The standard-library programme](second-pass/verify_second_pass.py) produces [the exact report](second-pass/second_pass_report.json). It compares 9,375 numerical interface models with a finite decoder search and 37,500 refinements; 98,304 single-group and 110,592 overlapping-group loss profiles with direct surviving-world decoding; 720 timing profiles and 504 absorbing-certificate cases; and 20,736 workload/capacity profiles with independent rational-polytope vertex enumeration, plus 5,346 workload-reduction comparisons.

P1 §3.2 proves the scalar minimax radius. P3 §6.2 proves robust query coverage under shared-source loss. P4 §4.2 derives certificate expiry and the latest renewal start including completion latency. R2 §9.5 derives nonnegative feedback workload and its capacity threshold. Each paper gives a worked example. All reconstructed checks pass; mathematical proofs establish the stated models, and no operational or human-subject experiment is activated by this programme.


## FG-TIDA source checks

The seven source-based additions are documented in [the common revision history](../REVISION_HISTORY.md#fortalecimiento-con-fuentes-fg-tida--qea-t077), with literal applied pairs in the same seven owner VNext files. The publication manifest records the independent label-count calculation and the six-run digest/deviation reconstruction.

For CTGT matched-v2, use the pinned 39,041,600-byte source whose SHA256 is 654c5fb688bb0d0335f8751cedbd992c4be85bc7b979ccba24612411d001eea9. Retain VALID responses, keep item/judge associations and recompute the graded-label set intersection and union; 1,638 valid responses, 818 sensitive items, counts 161/162, intersection 125, union 198 and 73 exclusive items. Source methods: https://github.com/Himalogic/FG-TIDA-analysis/tree/dfd13f1716cc4a995e95e59963d36e1d46ef1586/judge-agreement . Do not treat kappa or overlap as a correctness estimate.

For the six published planted-judge runs, verify verdicts/sealed/flags against each report's three SHA256 digests, then count each judge's deviations from a majority of at least three of the other five judges. Flag strictly above 108470919/51200000 times the round count. All 18 digests and 36 judge/run counts matched. The scripts were read; no external code or model was executed in this review. The original source reports retain the AC-7 wording defect under specification 1.0; correction 1.1 does not rewrite those results. MIT code and analysis remain at their original source, and CTGT data/third-party rights remain as declared by its release.


## Claims and external-neighbour constructions — QEA-T078

The new additions check four bounded mathematical examples without executing external code or activating a campaign:

1. Two zero-reward self-loop states have the same optimal value but authority answers 0 and 1: a value-preserving summary need not preserve the receiving predicate.
2. Three states have receiving answers [0,0,1]. Unit-cost queries [0,0,1] and [0,1,0] require one query to resolve that predicate and both to identify every state. All four menus were enumerated.
3. An execution costing 100 with probability 0.1 has expected cost 10 and maximum cost 100; it is not feasible under a hard per-execution ceiling of 10.
4. The constant binary prediction set {0,1} has coverage one while conveying no distinction between episodes. Marginal coverage alone does not determine detector sensitivity, alert load or qualified response.

[The source and argument audit](../REVISION_HISTORY.md#auditoría-y-contraste-adversarial-de-claims--qea-t078) gives the full claim–objection–resolution ledger, source-read scope and applied passages. These constructions supplement the preserved verification programmes and their results; they do not represent a new operational replication.


## IMSV evidence and audit reconciliation — QEA-T079

The [three-part review](../REVISION_HISTORY.md#tres-revisiones-integradas--qea-t079) rechecks14 prior findings and14 adversarial acceptance conditions against the current manuscripts and relevant IMSV source contributions. Seven engineering/source additions preserve all mathematical results and prior programmes. This batch adds no new experiment or claimed independent operational replication. The same owner VNext files contain exact applied passages; the source records identify observed states, authorized state changes, certificate availability and actual receiving effects.


## ResearchGate — contexto y mantenimiento

[Programa](researchgate/verify_context_and_maintenance.py) · [Informe exacto](researchgate/researchgate_reuse_report.json).

Ejecutar con Python 3 y biblioteca estándar:

```text
python researchgate/verify_context_and_maintenance.py
```

El programa escribe researchgate_reuse_report.json junto a su propio archivo. Compara dos construcciones diferentes: agrupación exhaustiva de observaciones para encontrar la ventana mínima y búsqueda binaria mediante un separador que devuelve pares. Guarda el testigo inferior de minimalidad. Enumera187.240 perfiles de tres estados, cinco particiones, respuestas e historias binarias de hasta cuatro retardos; verifica 7.998 casos sin ventana suficiente y 537.726 comparaciones de coste no decreciente. Comprueba también un calendario de dos renovaciones con un recurso cualificado compartido. Los ejemplos algebraicos finales explicitan qué inferencias históricas no se transportan.

Alcance: reconstrucción matemática finita, no experimento de campo ni importación de código externo. No mide eficacia de un detector real, no prueba ventana universal y no ejecuta una campaña DDS. La prueba general y los pares candidatos están en las VNext de P3/P4; el resto de los siete artículos y los programas anteriores permanecen intactos. T080 no marca esos candidatos como incorporados.
