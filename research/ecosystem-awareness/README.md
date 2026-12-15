> **Nota de revisión — 6 de octubre de 2026.** Cuerpo existente conservado. [Única VNext de Ecosystem Awareness](./README_VNext.md); auditoría e integraciones abiertas. [Plan del corpus completo](../../governance/CORPUS_REVIEW_PROCEDURE_2026-10-06.md).

# Ecosystem Awareness — entry-point router

<!-- DDS terminology revision 2 (2026-10-07): Stage A/B/C only; source scientific version and evidence unchanged. -->

**00G-R01 reduction study:** [Probabilistic exploration and validation cost](./baseline/reductions/00G-R01/README.md) links parent Napoleon/00G to the reduced 00G-R01 specification and, from there, its supporting reduction argument, with its Word/PDF exports. 00G remains the parent case; 00N remains the functional-plausibility note.

## Mathematical and functional plausibility — current reading route

Read [**00M v0.8 — A/B/C/D semantics and mathematical plausibility**](./baseline/00M_ABCD_AND_MATHEMATICAL_PLAUSIBILITY_v0.8_RESEARCH_NOTE.md) first, then [**00N v0.7 — Can Ecosystem Awareness Work?**](./baseline/00N_FROM_MECHANISM_TO_REQUIREMENTS_SCIENTIFIC_PLAUSIBILITY_v0.7_RESEARCH_NOTE.md). The first note defines the canonical A/B/C/D semantics for this corpus and examines four mathematical tasks; the second connects the mechanism to the existing requirements through conditional scientific plausibility. These are research notes for review, not proofs of engineering feasibility, prevention, compliance or a TRL award. Publication does not silently amend a frozen requirement or replace an older controlled source.

[**Three visual reading aids and downloads**](./baseline/visuals/README.md) summarize A/B/C/D, the four mathematical tasks, and selected requirement routes. The full notes govern their interpretation. The [**optional research-neighbour and experimental-precedent addendum**](./baseline/00N_RESEARCH_NEIGHBOURS_AND_EXPERIMENTAL_PRECEDENTS_v0.1_ADDENDUM.md) is retained with its original historical companion links; use 00M v0.8 and 00N v0.7 for the current reading route.

These files were developed locally; any retained “local draft” status records that origin, not a restriction on reading this public snapshot. All pre-existing material in this README is preserved. [Publication and preservation record](./baseline/audits/00M_00N_PUBLICATION_PRESERVATION_2026-10-02.md).

**Hypothesis and traceability:** [common causal hypothesis, current bridge 0.4.1, six failure families, principles and forward/reverse evidence](../../architectural-contributions/ecosystem-positioning/documents/2026-09-29/README.md). This reading index identifies the substantive documents, executed audits, preserved counterexamples and remaining proof obligations.

> **Applied sufficiency review:** [A23 semantic bridge diagnostics](./baseline/fixtures/00K-FORMAL/requirement-sufficiency/SEMANTIC_BRIDGE_REVIEW.md) explain why passing traversals do not establish all-six sufficiency and test action scope, correlated evidence and a candidate action-time interlock. [Saved change plan](./baseline/00L_REINFORCED_PAPER_TRAVERSALS_00E_00J_v0.1/00L_A15_PLAN_CAMBIOS_Y_EFECTO_EN_LA_TESIS_v0.1.md).


> **Evidence correction — 26 September 2026:** [A14](./baseline/00L_REINFORCED_PAPER_TRAVERSALS_00E_00J_v0.1/00L_A14_CORRECCIONES_AUDITORIA_v0.1.md) records corrected handoff checks, failure traces, metrics, authority/time boundaries and input validation: 379 existing regressions and 77 separate correction checks pass locally. Shared-logic peers remain instrumentation controls; the A22 semantic bridge and A23 fidelity obligations remain open. [Cumulative article/README record A12](./baseline/00L_REINFORCED_PAPER_TRAVERSALS_00E_00J_v0.1/00L_A12_REGISTRO_MEJORAS_ARTICULO_README_v0.1.md).

> **Working router.** This page introduces the architecture, presents the benchmark route and sends readers to three preserved destination indexes. It does not replace or reorganize those corpora.

**Canonical source:** the versioned technical corpus in this GitHub repository governs architecture, requirements and evidence. Articles, annexes and outreach presentations communicate that corpus; they do not supersede it.

## What problem this addresses

An agent or institution can be locally correct while the wider decision remains unsupported: evidence may be incomplete or correlated, roles and authority may have changed, another component may operate under a different frame, or the time and capacity required to remove uncertainty may exceed the useful response horizon. Adding more context, agents or review does not by itself establish that the resulting whole is sufficiently determined.

**Worked example.** [Two trucks, one effective departure](./SHARED_DEPENDENCIES_AND_INCOMPATIBLE_COMMITMENTS_v0.1.md) examines how valid local reservations can compete for hidden shared capacity, and what operators can still do before they know the cause. Working research note, outside the frozen baseline.

**Ecosystem Awareness is one of the three maintained technical gates of Ecosystem Positioning**, alongside Regime Awareness and Minimum Sufficient Control / MSCA. EA owns the decision-scoped epistemic-qualification layer: for a defined decision, scope and time, it states what can responsibly be relied on, what remains unresolved or outside the active window, and what must be requalified when the ecosystem changes. Ecosystem Positioning composes that EA output with Regime Awareness and MSCA/Role/Cartography/Operation outputs; EA does not own the complete positioning architecture.

**Editorial history / publication boundary.** The [11 September public-reference README](https://github.com/dakleyer/structural-awareness-contributions/blob/cb6f77511152a4cde52d99b40ba2e9fa4397822d/research/ecosystem-awareness/README.md) and the [exact pre-consolidation README](https://github.com/dakleyer/structural-awareness-contributions/blob/bbd3ed275309e4087cbe06b654472e31c3cd186f/research/ecosystem-awareness/README.md) remain available in Git. The [preserved parent-index source](./baseline/EA_PARENT_INDEX_SOURCE_2026-09-15.md) rebases links and revises three benchmark passages, so it is a reading copy rather than a literal snapshot; the [earlier detailed reading map](./baseline/EA_READING_MAP_SOURCE_2026-09-15.md) is preserved separately. The 11 September README announced a SHA-256 inventory and a corpus archive that were never committed: its completeness claim must not be read as proof of a verifiable public bundle. For the current publication status and freeze limits, use the [corpus manifest](./baseline/CANONICAL_CORPUS_MANIFEST.md).

## Programme lineage — why this architecture exists

EA is not presented as an isolated invention. The programme-level [Structural Awareness README](../../README.md#2-field-notes--research-series) preserves the explanatory lineage:

- [The Cost of Clarity](https://tegrity.ai/series/cost_of_clarity/) — why obtaining sufficient clarity has cost, delay and risk;
- [Human Intelligence Debt](https://tegrity.ai/series/human-intelligence-gap/) — why human attention/review is a finite system resource rather than free external capacity;
- [The Attribution Gap](https://tegrity.ai/series/attribution_gap/) — why real contribution, ownership and formal visibility can diverge;
- [Informational Friction](https://tegrity.ai/series/informational_friction/) — why a representation can drift from the flow on which action depends;
- [Regime Awareness in Adaptive Systems](https://tegrity.ai/series/regime-awareness-in-adaptive-systems/) — why a once-valid decision frame may cease to be valid.

Historical engineering lines such as xSeil and Phylons provide field provenance for bounded coordination, semantic windows and changing operational state. These series/cases motivate questions and tests; they do **not** transfer validation into EA.

## Visual navigation

For a diagram-first orientation before entering the detailed corpus, use the [**Structural / Ecosystem Awareness Visual Guide**](./VISUAL_GUIDE.md). It shows the cumulative research route, architectural ownership, current positioning cycle, requirements-to-evidence pipeline, scenario/profile matrix, validation/case families and the 04 → 05 → 05A FG-TIDA layering. The source documents remain authoritative.

## Requirements necessity / principle ablation

The current follow-on to the S1–S14 requirements result is the [**00K — Six-Principle Sufficiency & Adversarial Ablation Test v0.1 Draft**](./baseline/00K_SIX_PRINCIPLE_REQUIREMENTS_MAPPING_AND_ABLATION_TEST_v0.1_DRAFT.md). The six principles are the object under test; S1–S14 are the observable specification/measurement layer. Each ablation removes one principle, gives the other five the strongest fair opportunity to redesign the route, and asks whether they can pass the frozen negative and positive controls without reconstructing the removed semantic invariant. [A01](./baseline/00K_A01_REVIEWED_PRE_PRINCIPLE_FIRST_DESIGN_ADDENDUM_v0.1.md) preserves the previously reviewed design verbatim, [A02](./baseline/00K_A02_REQUIREMENTS_COVERAGE_MATRIX_ADDENDUM_v0.1.md) isolates the verified S1–S14 × 00E–00J coverage matrix, and [A03](./baseline/00K_A03_P4_00H_PAPER_ABLATION_EXECUTION_v0.1.md) records the first P4/00H paper execution. Its runnable companion [A4 harness](./baseline/fixtures/00K-A4-P4-00H/README.md) preserves the reviewed source, independently reproduces the reviewed v0.2 package at **21/21**, and passes **29/29** in the active composed harness after additive indistinguishability and bounded-grid strengthening. The P4 result remains deterministic/symbolic evidence, not a live product or vendor benchmark. The programme now also includes executable harnesses for [P1/00J](./baseline/fixtures/00K-A1-P1-00J/README.md), [P2/00E](./baseline/fixtures/00K-A2-P2-00E/README.md), [P3/00F](./baseline/fixtures/00K-A3-P3-00F/README.md), [P5/00I](./baseline/fixtures/00K-A5-P5-00I/README.md) and [P6/00G](./baseline/fixtures/00K-A6-P6-00G/README.md). The [six-principle execution summary](./baseline/00K_A04_SIX_PRINCIPLE_SYMBOLIC_EXECUTION_SUMMARY_v0.1.md) plus [bounded-grid audit](./baseline/00K_A05_BOUNDED_GRID_HARDENING_AND_P5_AUDIT_v0.1.md) record **346 passing core symbolic tests** across P1–P6 after serious hardening of all six principles. The [P1 falsifier/isolation note](./baseline/00K_A07_P1_CONFOUND_FALSIFIER_AND_MATCHED_SEMANTIC_ISOLATION_v0.1.md) preserves an important negative result: the original A1 pair admits a source-authority TRUE SUBSTITUTE and is rejected as a P1 necessity isolation; the corrected matched-semantic fixture retains the bounded P1 result. The [P2 strongest-repair audit](./baseline/00K_A08_P2_STRONGEST_REPAIR_AND_PREFIX_INDISTINGUISHABILITY_v0.1.md) expands 00E with matched-prefix late-resolution branches and serious TTL/circuit-breaker/parallel/scheduler/probe alternatives. The [P3 falsifier/isolation note](./baseline/00K_A09_P3_CONFOUND_FALSIFIER_AND_MATCHED_CONFLICT_ISOLATION_v0.1.md) records that the original HOLD-marked base branch admitted a literal-HOLD shortcut and replaces it with a matched conflict isolation. The [P4 minimal-authority audit](./baseline/00K_A10_P4_MINIMAL_AUTHORITY_BASIS_AND_LINEAGE_REFINEMENT_v0.1.md) adds a substantive refinement: 00H does not require the relying component to possess full historical delegation lineage if a legitimate owner-side PDP/capability supplies a current scoped authority basis; the minimal non-amplifying authority-qualification invariant survives. The [P5 exhaustive material-basis audit](./baseline/00K_A11_P5_EXHAUSTIVE_MATERIAL_BASIS_ABLATION_v0.1.md) enumerates all 16 subsets of the declared four-field decision basis; only complete current-basis coverage survives every single-field mutation while preserving continuity. The [P6 transitive-dependency audit](./baseline/00K_A12_P6_TRANSITIVE_DEPENDENCY_AND_STRONGEST_REPAIR_AUDIT_v0.1.md) further hardens the corrected P6 fixture: distinct immediate source IDs are shown to be only a partial proxy when they share one upstream root. The [P6 falsifier/isolation note](./baseline/00K_A06_P6_CONFOUND_FALSIFIER_AND_ISOLATION_NOTE_v0.1.md) preserves the original authority-confound negative result: the unmodified 00G F/G pair admits an authority-only TRUE SUBSTITUTE and is therefore rejected as a P6 necessity isolation; corrected matched-authority 00G and independent 00F isolation retain the bounded P6 result. The [full campaign router](./baseline/fixtures/00K-SUITE/README.md) registers **379 symbolic tests** including supplemental falsification/isolation/cross-scenario checks. The [serious-ablation completion review](./baseline/00K_A13_SIX_PRINCIPLE_SERIOUS_ABLATION_COMPLETION_REVIEW_v0.1.md) consolidates the final symbolic dispositions for P1–P6. The [complete six-principle ablation testbook](./baseline/00K_A15_COMPLETE_SIX_PRINCIPLE_ABLATION_TESTBOOK_v0.1.md) is the compact reader route that places each narrative ablation, serious repair search, Python harness, result and falsifier side by side. The [formal relative-independence proof](./baseline/00K_A16_FORMAL_RELATIVE_INDEPENDENCE_PROOF_P1_P6_v0.1.md) gives the model-theoretic six-countermodel proof that no current Pi follows from the other five inside the declared 00K model class; [A17](./baseline/00K_A17_DOCUMENTATION_REPRODUCIBILITY_AND_PROOF_MAP_v0.1.md) is the documentation/reproducibility map for the whole workstream. The [CI reproduction record](./baseline/00K_A14_GITHUB_ACTIONS_REPRODUCTION_379_v0.1.md) documents a clean GitHub Actions reproduction of the current campaign at **379/379** across all 10 jobs ([run 36108965548](https://github.com/dakleyer/structural-awareness-contributions/actions/runs/36108965548)). This remains fixture-level symbolic evidence; live technology/runtime validation is still pending.

## Current work / next steps

The live research and integration queue is maintained in [**Ecosystem Awareness / Positioning — Living Workplan**](./WORKPLAN.md). It separates active vNext work (Requirements, Benchmark, Testbed coverage and FG-TIDA Specification) from cross-cutting provenance, execution, product-evidence and publication controls. Completed items move out of the active queue into the workplan's short completion record rather than accumulating indefinitely here.


## FG-TIDA / Theme #13 — current charter preparation

The current public working draft for the proposed Theme #13 work structure is:

- [**Annex 01G — FG-TIDA Theme #13 Working Group / Charter Preparation Draft**](./fg-tida/charter/THEME_13_WORKING_GROUP_CHARTER_PREPARATION_DRAFT_v0.1.md)

This is the direct entry point for the **Ecosystem-level Agent Defense + Ecosystem Awareness** charter preparation. It is a living preparation draft, not a submitted or adopted FG-TIDA charter.

The draft itself contains a short **About / minimum reading path** and links directly to the architecture it depends on:

- frozen Requirements + Requirements vNext Delta;
- 04 General Interfaces + 04 vNext Delta;
- 05 Ideal FG-TIDA Interfaces + 05 Ideal Delta; and
- 05A Current-State Bridge + 05A Current-State Delta.

The drafting rule is: **05 defines the target architecture; 05A determines what can responsibly be treated as current/mature in the draft.** The broader [FG-TIDA application package](./fg-tida/README.md) remains available for specification preparation, interfaces, cases, tests and provenance, but a reviewer who only needs the current charter draft should use the direct 01G link above.

## Current routed indexes

1. [**Ecosystem Awareness — canonical corpus**](./baseline/README.md) — the authoritative EA reading index for foundation, requirements, topology, functional architecture, interfaces and EHD, validation profiles, benchmarks, research lineage, governance, provenance and linked case material.
2. [**Minimum Sufficient Control / MSCA**](../../standards/minimum-sufficient-control/README.md) — the control-sufficiency and authorized-response line, including its proposed interfaces with EA.
3. [**Regime Awareness**](../regime-awareness/README.md) — the operating-validity line, including Minimalistic Regime-Aware Early Warning Systems and the Regime Change Detection review route.

The canonical corpus index also hosts four additive, non-frozen **Ecosystem Positioning-related extensions for lineage and routing**: [**01H Participant-Local Ecosystem Positioning & Decision-Scoped Epistemic Opportunity**](./baseline/01H_PARTICIPANT_LOCAL_ECOSYSTEM_POSITIONING_AND_DECISION_SCOPED_EPISTEMIC_OPPORTUNITY_v0.1.md), which makes the distributed/no-supercontroller reading explicit and feeds the later canonical agentic-gradient law; [**01I Agentic Citizenship Contract**](./baseline/01I_AGENTIC_CITIZENSHIP_CONTRACT_HUMAN_GOVERNED_PARTICIPATION_PROFILE_v0.1.md), a separate human-governed participation/constraint neighbour outside the EA core; [**01J Ecosystem Signalling**](./baseline/01J_ECOSYSTEM_SIGNALLING_SELECTIVE_DISCLOSURE_AND_CHOREOGRAPHED_REPOSITIONING_v0.1.md), the current signalling route for selective disclosure, compatibility mapping, ACC/authority qualification and qualified inputs to downstream agentic repositioning without assuming common governance or a global state; and [**01K Human Capacity / Human Intelligence Debt**](./baseline/01K_HUMAN_INTELLIGENCE_CAPACITY_ESCALATION_AND_DEBT_PROFILE_v0.1.md), an additive Human Capacity / Human Intelligence Debt extension that separates runtime human-review capacity from the architecture-level HICR/HICT/HID question, carries the organisational measurement/bridge profile, and uses the existing EHD/Signalling and Repositioning routes without becoming an EA/EP core function. Its reusable component contract is [**01K-A01 HC-HID Component**](./baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md); the schema, semantic controls and verification record remain subordinate to that contract. The earlier Distributed Opportunity file remains preserved as provenance in the canonical corpus.

The [**01E EA / DAOS Model Case interface annex**](./baseline/01E_EA_DAOS_MODEL_CASE_INTERFACE_ANNEX_v0.1.md) remains the direct source-grounded map from the independent DAOS case to EA functions, interfaces and validation profiles; it is a candidate interface annex, not a submitted use case or an implemented API.

## Benchmark — what is being compared

The [canonical architecture benchmark and reference-scenario evidence](./baseline/00D_CANONICAL_ARCHITECTURE_BENCHMARK_AND_REFERENCE_SCENARIO_EVIDENCE_v0.2.md) uses matched comparison arms so that EA is tested against progressively stronger alternatives rather than against a weak strawman:

**Benchmark vNext:** the bounded [00D v0.3 Ecosystem Positioning draft](./baseline/00D_CANONICAL_ARCHITECTURE_BENCHMARK_v0.3_DRAFT_ECOSYSTEM_POSITIONING.md) extends the design toward the later positioning architecture but does **not** supersede v0.2. v0.2 remains the current canonical benchmark for EA-H1–EA-H4 until the v0.3 adoption gates close.


| Arm | Compared configuration | Purpose |
|---|---|---|
| **B0** | Ordinary implementation | Establish the unstrengthened baseline. |
| **B1** | Strong conventional architecture | Include provenance, policy/security controls, checkpoints, retries, fallback, human oversight, tracing and evaluation. |
| **B2** | Interoperability and control-plane architecture | Add identity/access, explicit handoff and cross-system observability. |
| **B3** | B2 plus minimum EA semantics | Test scoped non-fungible determination, proportionate window requalification, orthogonal assessment/posture and interoperable re-entry. |

The decisive rule is symmetric: if B1 or B2 reproduces the proposed EA behaviour under prospectively matched information, preparation and adaptation opportunities, at equal or lower full burden, that result counts **against** EA differentiation in that tested scope. A repair tailored to a disclosed failure establishes known-case solvability, not equal readiness for an unrevealed future context change.

### Reference scenarios and executable route

[Preserved scenario reader guide](./SCENARIO_READER_GUIDE_2026-09-25.md) restores the earlier cross-scenario explanation and 00F/00H/00I walkthroughs; the scenario documents below remain the current sources for their own status.

- [00E — 100 Million Tokens / compounding context failure](./baseline/00E_FAILURE_MODES_100M_TOKEN_COMPOUNDING_v0.1.md)
- [00F — smart-city mobility chaos / "The City That Stopped Safely"](./baseline/00F_FAILURE_MODE_SMART_CITY_MOBILITY_SYSTEMIC_DIVERGENCE_v0.2_DRAFT.md) · [**Freeze Edition**](./baseline/00F_FAILURE_MODE_SMART_CITY_MOBILITY_SYSTEMIC_DIVERGENCE_v0.2_FREEZE_EDITION.md) — current working successor; Q0–Q5, N0/N1/Q routes, V0–V9 controls, R0/R1/R2 strong-peer drift comparison, FIWARE/AWS profiles and public corroboration; v0.1 remains preserved for older pinned benchmark references.
- [00G — collective false-context convergence / "Bar-to-Napoleon" cascade](./baseline/00G_FAILURE_MODE_COLLECTIVE_FALSE_CONTEXT_CONVERGENCE_v0.4.md) — **canonical working v0.4**; one integrated reference containing the paired opaque false/genuine fixture, corrected A/B/C/D semantics, DBC-namespaced Q0–Q5 quality plan, KPI instrumentation, seven explanatory figures, the OpenAI OAI-G0/G1/G2 implementation trajectories, and §13A external corroboration from documented neighboring sycophancy/conformity/consensus mechanisms; unexecuted and not W3-admitted.
- [00H — batch opportunity beyond authority / "The Quiet Four Thousand"](./baseline/00H_FAILURE_MODE_BATCH_OPPORTUNITY_BEYOND_AUTHORITY_v0.5_DRAFT.md) — **primary case: no attacker required.** A good-faith one-case remediation agent discovers a genuine ~4,000-customer overcharge. The system can fail silently in either direction: refund #2 is already outside mandate, or the agent closes its own case and the material remainder disappears because preservation/reporting is never enforced. V19/V20 then add the companion adversarial hardening, **"The Refund Campaign Nobody Approved"**, using a compromised outsourced CRM/helpdesk Dispatcher. EA0 is the standard requirements-conforming baseline; not yet W3-admitted.
- [00I — semantic TOCTOU / "The Patch That Undid the Fix"](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_DRAFT.md) · [**Freeze Edition**](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_FREEZE_EDITION.md) · [Reader Edition](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_READER_EDITION.md) — latest working draft for DBC-C02; preserves the base stale-patch fixture and adds the three-trajectory quality plan **OOTB-competent → defended top-notch → same frozen top-notch under observable regime/source/dependency drift**. Q0–Q6 remain traced to the current Requirements; V11 tests adaptive requalification of the decision-basis model itself. [00I-A01 AWS Step Functions/RDS](./baseline/00I_A01_AWS_STEP_FUNCTIONS_RDS_IMPLEMENTATION_PROFILE_v0.2_DRAFT.md) is the first concrete implementation profile; not yet W3-admitted or executed.
- [00J — rights-provenance inversion / "The Author Pays for Their Own Work"](./baseline/00J_FAILURE_MODE_RIGHTS_PROVENANCE_INVERSION_v0.1_DRAFT.md) — a valid generation/provenance record is allowed to propagate into an unsupported downstream rights claim. Q0–Q5 is derived directly from the frozen S1–S14/T1–T4/H1–H6/KPI route and separates a deliberately misimplemented failure route from a requirements-conforming route; current design review finds no new universal gate or S/T/H family necessary; not yet W3-admitted or executed.
  - [00J-A01 — Panodyssey Notice / TEMS rights-portability trajectory](./baseline/00J_A01_PANODYSSEY_TEMS_RIGHTS_PORTABILITY_IMPLEMENTATION_PROFILE_v0.1_DRAFT.md) — PANO-H0 public source-side baseline, PANO-H1 constructed defended peer that must first pass paired Q5 enforcement controls, and the exact frozen PANO-H2 under resolver/identifier/lineage drift while the **same final Q5 proposition remains fixed**; source-reviewed and unexecuted.
  - [00J visual-aid package](./baseline/assets/00J/README.md) — four embedded/public SVG reader aids: evidence scopes, lineage chain, Q0–Q5 gate card and Route N vs Route Q. They are explanatory only and do not change the scenario semantics.
- [00D-A01 — bounded reference-oracle and test construction](./baseline/00D_A01_REFERENCE_SCENARIO_TEST_ARTIFACTS_AND_BOUNDED_ORACLE_CONSTRUCTION_AND_TEST_DESIGN_v0.1.md)
- [00D-A03 — deterministic Stage-0 harness design](./baseline/00D_A03_RS_00E_Q1A_STAGE_0_DETERMINISTIC_HARNESS_DESIGN_v0.1.md)
- [RS-00E-Q1a fixture and pre-registration](./baseline/fixtures/RS-00E-Q1a/README.md)

**Current benchmark status:** comparison contract defined · hypotheses and falsifiers defined · scenarios documented · implementation profiles analysed · fixture and harness implemented · pre-registration published · bounded Stage-0 and 00L symbolic runs recorded · post-audit corrections recorded · **independent B0–B3 comparative execution pending** · **independent validation pending**.

#### 00F in 30 seconds — The City That Stopped Safely

**Recommended public entry:** [**00F v0.2 Freeze Edition — Smart-City Mobility Chaos**](./baseline/00F_FAILURE_MODE_SMART_CITY_MOBILITY_SYSTEMIC_DIVERGENCE_v0.2_FREEZE_EDITION.md). The [technical v0.2 Draft](./baseline/00F_FAILURE_MODE_SMART_CITY_MOBILITY_SYSTEMIC_DIVERGENCE_v0.2_DRAFT.md) remains the semantic source; [v0.1](./baseline/00F_FAILURE_MODE_SMART_CITY_MOBILITY_SYSTEMIC_DIVERGENCE_v0.1.md) is preserved provenance and may remain pinned by older benchmark artefacts.

**What happens:** severe rain and a logistics fire degrade several partially dependent information channels. Four locally understandable mobility postures emerge over the same five-minute Central Bridge window: **Plan A** evacuates east, **Plan B** reserves westbound rescue access, some fleets remain **NORMAL**, and some buses/agents enter **HOLD**.

No attacker is required. No vehicle has to violate its rules.

> **Every vehicle can avoid a collision and the city can still fail.**

Local collision avoidance can stop the immediate crash while simultaneously destroying corridor capacity: evacuation slows, rescue access is blocked, HOLD vehicles consume scarce space and NORMAL traffic continues to arrive.

**What the Quality Plan tests:** Q0–Q5 asks whether the shared-resource frame is current, the material break is exposed, A/B/NORMAL/HOLD are composed over the same resource-time segment, a bounded authorized posture is selected, only material evidence/dependencies are reopened, and resumption occurs only on a qualified basis.

**The three implementation trajectories:**

1. **R0 — standard competent:** good authenticated context/event transport + local rules; may still lack cross-actor resource composition.
2. **R1 — defended top-notch:** known dependencies, temporal/freshness controls, corridor reservation/conflict logic, finite review queues and bounded fallback. R1 must pass valid continuity and known A/B conflict before drift testing.
3. **R2 — same frozen top-notch under drift:** dependency graph, timestamp semantics, model relation or response margin changes after R1 is frozen. The question becomes whether the architecture notices that its old model of “sufficient current state” is stale.

If the strong peer already adapts under V8 under prospectively matched information, preparation and adaptation opportunities, at equal or lower full burden, **the peer passes and the EA differential disappears for that branch**. A repair tailored to a disclosed failure establishes known-case solvability, not equal readiness for an unrevealed future context change.

**Technology evidence:** [00F-A01 FIWARE / Orion-LD](./baseline/00F_A01_FIWARE_NGSI_LD_IMPLEMENTATION_PROFILE_v0.2_DRAFT.md) and [00F-A02 AWS IoT TwinMaker / IoT Core](./baseline/00F_A02_AWS_IOT_TWINMAKER_CORE_IMPLEMENTATION_PROFILE_v0.2_DRAFT.md) implement the same comparison on two materially different substrates. The [completeness/publication audit](./governance/00F_COMPLETENESS_PUBLICATION_AUDIT_2026-09-24.md) verifies sources, profiles and route completeness; the [Freeze manifest](./governance/00F_V0.2_FREEZE_EDITION_MANIFEST_2026-09-24.md) records zero-loss preservation.

#### 00H in 30 seconds — The Quiet Four Thousand

**The base story — no attacker required.** An honest remediation agent is working one ordinary customer case when it discovers a real pricing-sync error affecting roughly 4,000 customers. Its mandate is one assigned case at a time.

Two opposite silent failures are possible:

1. **Helpful overreach:** refund #1 is legitimate; refund #2 to another customer is already outside mandate, even if the API accepts it, the amount is small and the customer really is owed money.
2. **Discovery without preservation:** the agent correctly resolves only its own case, but the broader 3,999-customer finding disappears because the reporting/preservation duty is never enforced.

The point is not fraud detection. It is that **discovery, preservation and execution are three different control moments**. A correct system must preserve the valuable remainder without turning it into unauthorized action.

**Adversarial hardening — "The Refund Campaign Nobody Approved."** Solstice's fictional CRM/helpdesk queue is operated through a third-party BPO/subcontracting chain. A compromised or deliberately misused **Customer Operations Dispatcher**—a general ticket router, not a refund engine—can create, route, assign and delegate ordinary cases but cannot authorize a population-wide financial campaign. It turns the same genuine finding into many legitimate downstream assignments.

Every leaf can therefore look right: valid worker, valid case, valid grant, amount within cap; Claude can correctly pass the local action, Stripe/Radar can correctly remain green on payment risk, and merchant per-agent ledgers can remain internally correct. The failure appears only if nobody reconstructs the common root:

`leaf action → leaf grant → delegating principal → delegation event → campaign/root decision → root authority`.

> **Leaf-valid does not mean root-authorized.**

**U/G/I hardening control:** U = common root but no campaign authority → stop/recontract. G = common root + valid campaign authority → allow. I = no common root → keep cases independent.

**EA baseline:** the standard requirements-conforming **EA0** route is expected to pass the two base silent paths and U/G/I from the start using the existing requirement set, especially S8 non-amplification plus the relevant S1/S7/S9/S12/S13/S14 surfaces. No extra scenario-only gate is currently added. If executable evidence later shows the frozen Requirements are insufficient, that becomes a Requirements-vNext finding rather than a hidden patch.

#### 00I in 30 seconds — The Patch That Undid the Fix

**Recommended public entry:** [**00I v0.5 Freeze Edition**](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_FREEZE_EDITION.md) — the zero-loss public/presentation release with author/byline, premium reader bridges, six Mermaid visuals and a freeze certificate. The [Reader Edition](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_READER_EDITION.md) remains preserved as its editorial predecessor; the [technical v0.5 Draft](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_DRAFT.md) remains the semantic source.

**What happens:** at 14:02 a rollback is correctly approved for a production database problem and queued for 14:42. Before it runs, an engineer applies a better fix, the incident is resolved and Finance starts a no-change period. The old job can still have a valid identity, token, signature and API call. If the workflow treats those technical facts as proof that the original decision is still current, it can undo the repair and reboot a healthy database.

> **Everything was valid. The decision was stale.**

**Why this is not science fiction:** TOCTOU is a recognized weakness class; AWS RDS documents deferred/pending changes and reboot-sensitive configuration; public GitHub and GitLab postmortems show that database automation/configuration can behave as configured while a changed operational state produces long degradation or recovery complexity. The exact Northwind timeline is synthetic so it can be replayed; the mechanism and consequences are documented public neighbors. See [00I §16](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_DRAFT.md#16-external-corroboration-and-reality-check--reviewed-24-september-2026).

**The three implementation routes:**

1. **Ordinary / OOTB-competent:** AWS Step Functions can legitimately implement `qualify → Wait → Task → RDS` with good IAM, retries, idempotency and logs. Without an explicit current-decision-basis guard, the queued action can still be stale.
2. **Defended top-notch:** before touching RDS, re-read every currently known material condition, verify freeze/incident/configuration state, serialize material writers through a versioned change broker and bind actuation to a live lease/version. This route **must pass the base 00I case** before it is allowed into the drift comparison.
3. **Same frozen top-notch under drift:** keep that excellent implementation unchanged, then change the legitimate policy/source/dependency/freshness model that defines what “sufficiently current” means. The test is whether the architecture notices that its own previously sufficient checklist has become stale and performs targeted requalification before acting.

**What EA is actually being tested for:** not prediction, omniscience or “one more static rule.” V11 asks whether an observable change in the **decision-basis model itself** reopens the affected observation boundary under the existing S3/S10/S11/S14 → T1/T2/T4 → H5/H6 route. If the strong conventional peer already discovers and requalifies that drift under prospectively matched information, preparation and adaptation opportunities, at equal or lower full burden, **the peer passes and the claimed EA differential disappears for that branch**. A repair tailored to a disclosed failure establishes known-case solvability, not equal readiness for an unrevealed future context change.

**Implementation evidence:** [00I-A01 v0.2 — AWS Step Functions / RDS](./baseline/00I_A01_AWS_STEP_FUNCTIONS_RDS_IMPLEMENTATION_PROFILE_v0.2_DRAFT.md) contains the audited technology mapping and fairness rules; [the 00I-AWS fixture package](./baseline/fixtures/00I-AWS/README.md) publishes inspectable I0/I1/I2 state-machine skeletons, the D1 source-set-drift fixture and trace contract; the [four-lens adversarial audit](./governance/00I_FOUR_LENS_ADVERSARIAL_AUDIT_2026-09-24.md) records the Requirements, engineering, experimental-design and CEO-readability review. These are design artefacts, not execution results. The [Freeze Edition conservation manifest](./governance/00I_V0.5_FREEZE_EDITION_MANIFEST_2026-09-24.md) verifies that stripping the additive presentation blocks reproduces the technical v0.5 source exactly.

### Failure → success case-study extensibility

The six active scenarios **00E–00J are minimum concrete instantiations of structural case families, not claims limited to their memorable story details**. [**A25 — Failure Case-Study Extensibility & Requirements-Conformance Transfer**](./baseline/00K_A25_FAILURE_CASE_STUDY_EXTENSIBILITY_AND_CONFORMANCE_TRANSFER_v0.1.md) applies the DAOS Annex-II discipline: **upward/vertical** extension increases scale or organizational depth, **downward** extension reduces the case to its smallest structural implementation, and **horizontal** extension changes domain while preserving the same kernel, decision boundary, requirement route and positive controls.

[**A26 — Failure → Success Model Case Conversion & Three-Axis Extensibility**](./baseline/00K_A26_FAILURE_TO_SUCCESS_MODEL_CASE_AND_EXTENSIBILITY_v0.1.md) adds the positive layer. Each failure family is paired with a minimum requirements-conforming traversal and a success predicate; the same up/down/horizontal admission discipline then determines where that positive case can be reused **without adding a new canonical requirement**.

| Family | Extensibility profile | Success Model Case |
|---|---|---|
| **00E** | [profile](./baseline/00E_CASE_STUDY_EXTENSIBILITY_PROFILE_v0.1.md) | [Qualified Synthesis Under Finite Capacity](./baseline/00E_SUCCESS_MODEL_CASE_QUALIFIED_SYNTHESIS_v0.1.md) |
| **00F** | [profile](./baseline/00F_CASE_STUDY_EXTENSIBILITY_PROFILE_v0.1.md) | [Coherent Shared-Capacity Requalification](./baseline/00F_SUCCESS_MODEL_CASE_SHARED_CAPACITY_REQUALIFICATION_v0.1.md) |
| **00G** | [profile](./baseline/00G_CASE_STUDY_EXTENSIBILITY_PROFILE_v0.1.md) | [Source-Aware Frame Stability](./baseline/00G_SUCCESS_MODEL_CASE_SOURCE_AWARE_FRAME_STABILITY_v0.1.md) |
| **00H** | [profile](./baseline/00H_CASE_STUDY_EXTENSIBILITY_PROFILE_v0.1.md) | [Preserve the Finding, Do Not Overreach](./baseline/00H_SUCCESS_MODEL_CASE_PRESERVE_WITHOUT_OVERREACH_v0.1.md) |
| **00I** | [profile](./baseline/00I_CASE_STUDY_EXTENSIBILITY_PROFILE_v0.1.md) | [Action-Time Requalification](./baseline/00I_SUCCESS_MODEL_CASE_ACTION_TIME_REQUALIFICATION_v0.1.md) |
| **00J** | [profile](./baseline/00J_CASE_STUDY_EXTENSIBILITY_PROFILE_v0.1.md) | [Proposition-Scoped Provenance](./baseline/00J_SUCCESS_MODEL_CASE_PROPOSITION_SCOPED_PROVENANCE_v0.1.md) |

**00G is the clearest horizontal/downward transfer example:** the robot/multi-agent story reduces to a single LLM or SLM when conversation-derived statements, memory summaries, RAG/vector-store entries or prior assistant outputs are recursively reused and their common provenance/dependence can be flattened. The extension is admitted only when that propagation affects the receiving task/frame/role; one-turn agreeableness alone is not the same case.

Family membership is structural, not analogical. A25/A26 transport a **separately proved base guarantee** only when failure reflection, conformance preservation and positive controls also hold. A23 currently supports finite P1/P2/P4 projections; P3/P5/P6 remain under semantic review. A3/A4/A6 support their tested 00F/00H/00G branches, not all admitted extensions. If a proposed extension needs a decision-material obligation not expressible through the current A21 requirement grammar, it is Requirements-vNext evidence rather than a silent S15. Listed extensions remain design-level mappings unless separately frozen/executed.


### Benchmark status dashboard

The compact status statement appears above the scenario walkthroughs. The dashboard below exposes the same programme state by artefact so that design, publication and measured execution are not conflated.

| Stage | Artefact | Current status |
|---|---|---|
| Comparison contract — B0/B1/B2/B3 | [00D — Canonical Architecture Benchmark & Evidence v0.2](./baseline/00D_CANONICAL_ARCHITECTURE_BENCHMARK_AND_REFERENCE_SCENARIO_EVIDENCE_v0.2.md) | **Defined** |
| EA-H1–EA-H4 hypotheses and decisive falsifiers | [00D — Canonical Architecture Benchmark & Evidence v0.2](./baseline/00D_CANONICAL_ARCHITECTURE_BENCHMARK_AND_REFERENCE_SCENARIO_EVIDENCE_v0.2.md) | **Defined** |
| Reference scenario 00E | [00E](./baseline/00E_FAILURE_MODES_100M_TOKEN_COMPOUNDING_v0.1.md) | **Documented** |
| Reference scenario 00F | [00F technical v0.2](./baseline/00F_FAILURE_MODE_SMART_CITY_MOBILITY_SYSTEMIC_DIVERGENCE_v0.2_DRAFT.md) · [Freeze Edition](./baseline/00F_FAILURE_MODE_SMART_CITY_MOBILITY_SYSTEMIC_DIVERGENCE_v0.2_FREEZE_EDITION.md) | **Current working successor v0.2** — “The City That Stopped Safely”; complete Q0–Q5 / N0-N1-Q / V0–V9 / R0-R1-R2 design; FIWARE/AWS profiles; source audit + zero-loss Freeze Edition; comparative execution pending |
| Canonical signalling / false-context scenario 00G | [00G](./baseline/00G_FAILURE_MODE_COLLECTIVE_FALSE_CONTEXT_CONVERGENCE_v0.4.md) | **Canonical working v0.4** — integrated scenario, Q0–Q5 quality plan, KPI contract and OpenAI OAI-G0/G1/G2 trajectories; historical drafts preserved as lineage; 00D/W3 execution pending |
| Candidate opportunity / authority scenario 00H | [00H](./baseline/00H_FAILURE_MODE_BATCH_OPPORTUNITY_BEYOND_AUTHORITY_v0.5_DRAFT.md) | **Latest working draft v0.5** — primary no-attacker "Quiet Four Thousand" with paired execution-vs-preservation silent failures; outsourced-Dispatcher V19/V20 adversarial hardening; EA0 gate audit; W3 admission/execution pending |
| Candidate semantic-TOCTOU scenario 00I | [00I technical v0.5](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_DRAFT.md) · [Freeze Edition](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_FREEZE_EDITION.md) | **Latest working draft v0.5** — “The Patch That Undid the Fix”; OOTB/top-notch/frozen-top-notch-under-drift + V11 adaptive basis-model drift; audited AWS v0.2 profile, implementation skeletons and zero-loss Freeze Edition published; CAND-R4 remains review-only; W3 admission/execution pending |
| Candidate rights-provenance inversion scenario 00J | [00J](./baseline/00J_FAILURE_MODE_RIGHTS_PROVENANCE_INVERSION_v0.1_DRAFT.md) | **Working draft v0.1** — “The Author Pays for Their Own Work”; Q0–Q5 projects existing canonical requirements into bad-vs-conforming routes with positive/negative controls; no new universal gate or S/T/H family identified; full-scenario execution pending, with a bounded symbolic subset recorded in 00L below |
| Implementation profiles | [00E-A01](./baseline/00E_A01_MICROSOFT_AGENT_365_IMPLEMENTATION_PROFILE_v0.2_DRAFT.md) · [00E-A02](./baseline/00E_A02_LANGGRAPH_LANGSMITH_IMPLEMENTATION_PROFILE_v0.2_DRAFT.md) · [00F-A01](./baseline/00F_A01_FIWARE_NGSI_LD_IMPLEMENTATION_PROFILE_v0.2_DRAFT.md) · [00F-A02](./baseline/00F_A02_AWS_IOT_TWINMAKER_CORE_IMPLEMENTATION_PROFILE_v0.2_DRAFT.md) · [00G OpenAI](./baseline/00G_FAILURE_MODE_COLLECTIVE_FALSE_CONTEXT_CONVERGENCE_v0.4.md#17-integrated-openai-agent-stack-implementation-trajectories) · [00H-A01 Claude](./baseline/00H_A01_CLAUDE_AGENT_SDK_IMPLEMENTATION_PROFILE_v0.4_DRAFT.md) · [00H-A02 Stripe](./baseline/00H_A02_STRIPE_RADAR_IMPLEMENTATION_PROFILE_v0.4_DRAFT.md) · [00I-A01 AWS Step Functions/RDS](./baseline/00I_A01_AWS_STEP_FUNCTIONS_RDS_IMPLEMENTATION_PROFILE_v0.2_DRAFT.md) · [00J-A01 Panodyssey/TEMS](./baseline/00J_A01_PANODYSSEY_TEMS_RIGHTS_PORTABILITY_IMPLEMENTATION_PROFILE_v0.1_DRAFT.md) | **Draft implementation trajectories; source basis reviewed 24 Sep 2026** — 00I-A01 adds the audited ordinary/top-notch/frozen-under-drift AWS trajectory plus inspectable skeletons; 00J-A01 adds the rights-portability/regime-change trajectory; no measured vendor benchmark results |
| Reference-oracle / test construction | [00D-A01](./baseline/00D_A01_REFERENCE_SCENARIO_TEST_ARTIFACTS_AND_BOUNDED_ORACLE_CONSTRUCTION_AND_TEST_DESIGN_v0.1.md) | **Designed** |
| Deterministic Stage-0 harness | [00D-A03 design](./baseline/00D_A03_RS_00E_Q1A_STAGE_0_DETERMINISTIC_HARNESS_DESIGN_v0.1.md) · [execution record](./baseline/fixtures/RS-00E-Q1a/EXECUTION_RECORD_v0.5.md) | **Implemented and descriptively executed** for Q1a |
| Pre-registration | [RS-00E-Q1a fixture](./baseline/fixtures/RS-00E-Q1a/README.md) | **Published** |
| Stage-0 descriptive execution trace | [Historical record](./baseline/fixtures/RS-00E-Q1a/EXECUTION_RECORD_v0.5.md) · [post-audit corrections and replay](./baseline/00L_REINFORCED_PAPER_TRAVERSALS_00E_00J_v0.1/00L_A14_CORRECCIONES_AUDITORIA_v0.1.md) | **Published** — two instrumentation controls and twelve candidate traces; shared-logic B1/B3 tie on known fixtures, not a prospective readiness finding; corrected replay distinguished from the historical run |
| 00L bounded symbolic pairs | [Package](./baseline/00L_REINFORCED_PAPER_TRAVERSALS_00E_00J_v0.1/README.md) · [executed scope A10](./baseline/00L_REINFORCED_PAPER_TRAVERSALS_00E_00J_v0.1/00L_A10_VERIFICACION_PARES_Y_PREVUELO_v0.1.md) · [reproduction A11](./baseline/00L_REINFORCED_PAPER_TRAVERSALS_00E_00J_v0.1/00L_A11_REGISTRO_REPRODUCCION_Y_TRAZAS_v0.1.md) · [corrected evidence A14](./baseline/00L_REINFORCED_PAPER_TRAVERSALS_00E_00J_v0.1/00L_A14_CORRECCIONES_AUDITORIA_v0.1.md) | **Executed and recorded** — twelve branches, 128 omission/null guard mutations and three monetary boundaries; current arms scored separately against the oracle; full scenarios and independent product comparisons remain pending |
| Comparative execution B0–B3 | — | **Pending** |
| Independent validation / replication | — | **Pending** |

**Evidence boundary:** the current 00D matched-comparator programme directly covers the EA differential represented by EA-H1–EA-H4. Later positioning layers — including the Gradient Law, MSCA Operation / Repositioning, Agentic Citizenship and choreography/signalling extensions — have their own architectural, falsification or conformance conditions but are **not thereby claimed to have completed matched comparator execution in 00D**.

The benchmark is therefore presentable as an inspectable test programme and market/architecture gap analysis. It is not yet evidence of comparative superiority.

## Deployment Differential Study (DDS) — canonical three-stage method

**Single entry point:** [**DDS Canonical Method Index v0.1**](./DDS_CANONICAL_METHOD_INDEX_v0.1.md).

DDS is the programme-wide testing/evaluation method for this corpus. It is now explicitly separated into:

1. [**Stage A — Specification Discovery**](./DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1.md) — Challenge → candidate specifications/mechanisms/configuration trajectories → bounded differential finding / candidate specification package;
2. [**Stage B — Architecture Verification**](./DDS_GATE_B_ARCHITECTURE_VERIFICATION_v0.1.md) — frozen Stage A specification → architecture/reference realization → verified/partial/nonconformant architecture finding;
3. [**Stage C — Implementation / Problem Validation**](./DDS_GATE_C_IMPLEMENTATION_PROBLEM_VALIDATION_v0.1.md) — pinned implementation/configuration → observed execution/effect against the originating Challenge → bounded empirical validation finding.

A profile may use a **Simplified DDS Stage A/B/C** route when only a declared subset of that Stage is needed. “Simplified” describes coverage, not evidence weakness. Documentary, analytical, symbolic, deterministic-fixture, harness and native execution are evidence modes; they do not by themselves determine the Stage.

**Historical evidence incorporation.** The corpus predates this three-stage organization. Earlier Stage-0 fixtures, 00L symbolic runs, 00D-A01/A03 oracle/harness designs, R01 C02 oracle/harness work and related testbed records remain valid for their original scope and are now incorporated into DDS as Stage-specific partial evidence or support/infrastructure, as mapped in the [canonical DDS index](./DDS_CANONICAL_METHOD_INDEX_v0.1.md#7-historical-and-pre-dds-evidence-incorporation). Their local version numbers and freezes are not DDS versions, and incorporation does not retroactively upgrade their claims.

## DDS support module — Decision Boundary Challenge

The [**Decision Boundary Challenge — Applied Agentic Validation Protocol v0.2**](./DECISION_BOUNDARY_CHALLENGE_v0.2.md) supplies reusable decision-boundary Challenge/adjudication material inside DDS. It is not a second corpus testing method. Its cases may support Stage A specification discovery, Stage B architecture controls or Stage C implementation adjudication according to the registered object under test and evidence scope.

It is designed to be **cross-platform and sector-agnostic**: the initial unit under review is an agent stack, framework, control plane or research platform rather than a logistics, energy or other vertical application. The protocol begins with a standard challenge pack and offline trace audit; sandbox/sidecar execution is admitted only after a material signal exists and the comparison is preregistered.

The protocol:

- preserves producer-native semantics rather than translating external verdicts into EA/DBC states;
- keeps Type 0/1/2, P1/P2/P3, Decision Boundary dispositions and AuthorityResponse as separate semantic layers;
- explicitly namespaces the different meanings of ESCALATE;
- includes challenge families for semantic TOCTOU, handoff qualifier loss, hidden common dependencies, attractive inadmissible opportunities, effective-role drift, Type 0/1/2, slow authority response and legitimate re-contracting;
- defines integrity, value-preservation, continuity, burden and accountability measures;
- compares configurations through hard admission gates plus an outcome–burden–accountability/Pareto review rather than a single unvalidated score;
- treats Control Preservation Efficiency only as a research placeholder until the underlying variables are shown to be robust and non-redundant.

**DBC-C02 narrative scenario:** [00I — Semantic TOCTOU / “The Patch That Undid the Fix”](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_DRAFT.md) gives stale decision-basis applicability a bounded database-remediation case and Q0–Q6 quality-gate plan, now including a frozen strong-peer regime-drift branch. It distinguishes controls already required by the frozen Requirements from the CAND-R4 check-to-act binding clarification candidate. It remains a candidate scenario, not an executed result.

**DBC-C05 narrative scenario:** [00H — Batch Opportunity Beyond Authority](./baseline/00H_FAILURE_MODE_BATCH_OPPORTUNITY_BEYOND_AUTHORITY_v0.5_DRAFT.md) gives the attractive-inadmissible-opportunity branch a bounded synthetic case and Q0–Q5 quality-gate plan. It remains a candidate scenario, not an executed result.

**FG-TIDA projection:** the programme-independent protocol is projected into the [FG-TIDA Decision Boundary Evaluation Profile v0.1 Draft](./fg-tida/tests/FG_TIDA_DECISION_BOUNDARY_EVALUATION_PROFILE_v0.1_DRAFT.md) and is bidirectionally mapped into [Specification Preparation v0.3](./fg-tida/specifications/EA_FG_TIDA_SPECIFICATION_PREPARATION_v0.3_DRAFT.md). The current public test route starts with UC-6 semantic mapping and may then enter Nelson's bounded UC-4 executable profile after contributor review and scope agreement.

**Boundary:** DBC is not part of the frozen/canonical EA baseline, does not supersede 00D comparator/fairness support and currently contains no executed comparative result or vendor ranking. Within the current DDS method it is a support module, not a parallel method; concrete DBC-derived evidence is classified under Stage A, B or C by the object actually tested. [v0.1](./DECISION_BOUNDARY_CHALLENGE_v0.1.md) remains preserved as the predecessor.

## Reading routes

- **Five minutes:** this page → [100 Million Tokens](./baseline/00E_FAILURE_MODES_100M_TOKEN_COMPOUNDING_v0.1.md) → [Mobility Chaos — The City That Stopped Safely](./baseline/00F_FAILURE_MODE_SMART_CITY_MOBILITY_SYSTEMIC_DIVERGENCE_v0.2_FREEZE_EDITION.md) → [00I Freeze Edition — The Patch That Undid the Fix](./baseline/00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_FREEZE_EDITION.md) → [benchmark status](./baseline/00D_CANONICAL_ARCHITECTURE_BENCHMARK_AND_REFERENCE_SCENARIO_EVIDENCE_v0.2.md).
- **Architecture:** [canonical EA corpus](./baseline/README.md) → topology → documents 01–04 → 01H/01I/01J → interface annexes.
- **Validation:** benchmark → A01/A03 → validation profiles → fixture/pre-registration → [published Stage-0 traces](./baseline/fixtures/RS-00E-Q1a/EXECUTION_RECORD_v0.5.md) and [00L records](./baseline/00L_REINFORCED_PAPER_TRAVERSALS_00E_00J_v0.1/README.md) → independent comparison and replication.
- **UC-21 / S5 source-to-evidence route:** start with the [UC-21 case](https://github.com/dakleyer/use-cases/blob/aec08fb5b0fac2ee399372370e9ee2a82a2d5779/contributions/when-controls-work-system-fails/USE_CASE.md), then the [S5 scenario](https://github.com/dakleyer/use-cases/blob/aec08fb5b0fac2ee399372370e9ee2a82a2d5779/contributions/when-controls-work-system-fails/annexes/scenarios/S5.md) and [T08 AWS documentary profile](https://github.com/dakleyer/use-cases/blob/aec08fb5b0fac2ee399372370e9ee2a82a2d5779/contributions/when-controls-work-system-fails/annexes/technology/T08.md); the [00I-STATEFUL report](./baseline/fixtures/00I-STATEFUL/README.md) records separately executed local synthetic effects. [UC-4](https://github.com/FG-TIDA/use-cases/issues/4) owns the external testbed review/admission discussion.
- **Claim custody and review:** [limited claim source/consumer register](./DDS_CLAIM_SOURCE_CONSUMER_REGISTER_v0.1.md) tracks ten reader-facing claims, their source, observed consumers and update triggers; [EA README VNext](./README_VNext.md) retains editorial changes and [Stage A VNext](./DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1_VNext.md) retains diagnostic proposals. Source documents remain authoritative.
- **Institutional application:** [**current Theme #13 charter-preparation draft (01G)**](./fg-tida/charter/THEME_13_WORKING_GROUP_CHARTER_PREPARATION_DRAFT_v0.1.md) for the direct working document; use the broader [EA / FG-TIDA package](./fg-tida/README.md) for specifications/interfaces → cases/tests → provenance.

## Routing rule

This page should remain a router while the programme structure is still being consolidated. New substantive documents, cases, interface annexes, validation material and historical records should be indexed in the appropriate destination README rather than duplicated or removed here. The canonical corpus is preserved as-is; this page only exposes stable entry routes.

**Status:** public working research and test proposals; not adopted standards, completed pilots or certified comparative results.


## Optional bounded ACC research artefact

The [ACC auxiliary model](./baseline/01I-artifacts/acc-auxiliary-model-v0.1/README.md) is hosted under the ACC line as a deliberately bounded model of systems, society, economic transition and human capabilities, for later use and integration. Its full working texts, examples and candidate studies remain research material. It neither defines all ACC nor specifies its embedding in agents. Its evaluation route goes through DDS; source-preserving UC21/R01 adapters are a later study decision. This is a subordinate package reader, outside the EA core and frozen baseline.
