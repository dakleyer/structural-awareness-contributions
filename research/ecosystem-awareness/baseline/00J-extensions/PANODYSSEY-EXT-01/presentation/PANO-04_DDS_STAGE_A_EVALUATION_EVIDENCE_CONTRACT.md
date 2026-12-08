<!-- PRESENTATION COPY, derived from PANO-04_DDS_STAGE_A_EVALUATION_EVIDENCE_CONTRACT.md; archival mirror at ../PANO-04_DDS_STAGE_A_EVALUATION_EVIDENCE_CONTRACT.md remains unchanged. Do not use this copy for SOURCE_MANIFEST mirror hashes. -->

<!--
Source-preserving Markdown mirror of a Google Doc historically labelled INTERNAL. The corpus owner expressly authorized public research-corpus promotion on 25 October 2026. Historical source labels remain quoted faithfully; this does not grant rights in third-party underlying evidence, endorse the case, or constitute an experimental result.
Google Docs title: 04 — DDS Stage A Outcomes and Evidence Contract
Google Docs source: https://docs.google.com/document/d/1QgCwAZORVivQXyH8kmrudbRVbzldV7qogy9OWvWxRPg/edit
Observed Google Docs revision: AHj4eMT0elDRcVmSfIxmftC1gt57Yg1vrHQehRBri68x-7iuHns2IPnoB_aMtFM_J6pJRAIy7GtaFGhsSkvxt18ldiV9MDvuWq-pL9knL6w
Captured: 2026-10-25 (Europe/Madrid)
Status: historical/working source; not an executed validation, a legal conformity assessment, or FG-TIDA endorsement.
-->

# LOCAL DOCUMENTARY OUTCOME CONTRACT — v0.5 — 25 October 2026 — PROPOSED / NOT FROZEN — INTERNAL / NOT FOR EXTERNAL CIRCULATION

<!-- EDITORIAL_READING_AID_BEGIN: presentation only; not historical source content -->

> [!IMPORTANT]
> **Reader orientation — presentation layer only.** This document proposes **how to assess a documentary specification fairly**, including eligible evidence, independent reference and uncertainty. It does not report any completed Panodyssey test. See the [unchanged source mirror](../PANO-04_DDS_STAGE_A_EVALUATION_EVIDENCE_CONTRACT.md).

### Outcome vocabulary — definitions, not verdicts

| Local label | Exact decision meaning |
|---|---|
| **PASS** | The frozen positive criterion is supported by admissible evidence and applicable falsifier/continuity conditions are satisfied. |
| **FAIL** | Evidence demonstrates a contradiction or failure of that frozen criterion. |
| **PARTIAL** | Progress or incomplete coverage; **not** an acceptance outcome. |
| **NOT ESTABLISHED** | The evidence is insufficient to decide. |
| **NOT APPLICABLE** | The criterion is demonstrably outside declared scope, with reason and reviewer approval; never a substitute for missing evidence. |

**Assessment discipline:** freeze the question, evidence mode, independent comparator, valid positive/negative controls and evaluator responsibilities **before** scoring; retain unresolved disagreements rather than averaging them away. Later DDS B/C or UC4 work has separate admission.

---

<!-- EDITORIAL_READING_AID_END -->

The following PASS/FAIL definitions apply at criterion level. Trajectory acceptance and package aggregation are governed by the existing “Assessment levels and aggregation” section; no criterion or trajectory result is issued before freeze and assessment.

PASS: the criterion's frozen positive requirement is met by admissible evidence and its applicable falsifier/continuity conditions are satisfied.

FAIL: a demonstrable contradiction or failure of the assessed frozen criterion.

PARTIAL: progress within specification or coverage; it is not an acceptance outcome.

NOT ESTABLISHED: insufficient evidence to decide.

NOT APPLICABLE: a criterion is demonstrably outside declared scope, with reason and reviewer approval; never substitute for missing, inaccessible or unexercised evidence.

For each local gate capture: proposed ID/version; exact proposition, subject/action/time; requirement; positive and falsifying conditions; continuity control; required source and evidence mode; provenance and confidentiality; applicability; assessor/interest; result/reason; limitations; unresolved questions; decision authority; validity window and revalidation trigger. IDs remain provisional until review/freeze.

Quantitative indicators proposed: mandatory-criteria coverage, traceability completeness, evidence sufficiency, ambiguity count, falsifier coverage, and estimated verification effort. Do not average away mandatory failures.

No product testing, live operation, legal audit, certification or guarantee.

TEST MATRIX STATUS: PENDING REVIEW; no new test identifiers frozen.


# ASSESSMENT LEVELS AND AGGREGATION

This vocabulary is a proposed local documentary reporting convention, not a new DDS-wide outcome standard. Canonical Stage A uses its selected acceptance rule and bounded differential finding.

Criterion PASS concerns one frozen requirement. For trajectory PASS, apply the sole definition under “Assessment levels and aggregation”, including reference comparison. Package-level PASS is currently undefined and blocked. PARTIAL describes progress; NOT ASSESSED is a workflow state, NOT ESTABLISHED an evidential conclusion, and NOT EXERCISED a source execution state. Do not substitute them for each other or infer equivalence to UC21 outcome vocabulary.

Local trajectory PASS/FAIL report inside/outside the reviewed Stage A acceptance rule only at the declared scope; NOT ESTABLISHED remains an evidential conclusion. These labels do not automatically translate into UC21 execution statuses.

Before reviewed criteria/source freeze and actual assessment, record NOT ASSESSED / NOT FROZEN. The current new Panodyssey Challenge has that status; it has neither PASS nor FAIL.

One Challenge has three trajectories, T-UC1/T-UC2/T-UC3. Record results separately. No package/global result is issued until its aggregation rule is approved. This pending rule does not prevent drafting the generic Challenge.

Assessment-object register — ALL PENDING before a comparative evaluation: candidate specification name/version/hash and owner; strong conventional/market reference peers and rationale per trajectory; acceptance/fair-comparison rule; assessor competence/interests and decision authority. No candidate or peer is selected by this correction. These are prerequisites for a future result, not evidence that the generic design must be reorganized.

Decision owners: T-UC1 OPEN; T-UC2 OPEN; T-UC3 OPEN, expressly permitted by Iván. Operational receiver authority/mandate is a separate role and must be established for the selected candidate/context; no assignment to Iván, Olena or Alexandre is inferred.

TRAJECTORY PASS — sole definition: after the approved source/criteria freeze and actual assessment, the identified candidate/version must satisfy the preregistered acceptance rule for that trajectory, including fair comparison with strong reference peers. The mandatory applicable set must be non-empty and fully satisfied, no mandatory applicability/evidence condition may remain unresolved, and the positive, falsifying and valid-continuity controls must satisfy the reviewed rule.

A tie, sufficient conventional control, no differential or inconclusive finding is recorded at its actual scope; a tie after a disclosed-failure repair establishes known-case repairability, not equal readiness for an unrevealed future context change, and is not promoted to a claimed candidate advantage. Every conclusion retains source/version, scope, assessor and evidence ceiling. The candidate, peers and acceptance rule are still unselected/unfrozen.

A known mandatory criterion failure gives that trajectory FAIL, with missing evidence also reported; positive scores elsewhere cannot cancel it. If no demonstrated failure exists but a mandatory criterion cannot be decided, that trajectory is NOT ESTABLISHED. PARTIAL is a progress/coverage description and never substitutes for final acceptance. Approved N/A exclusions are counted separately and cannot erase missing mandatory evidence.

Separate four states: specification/assessment result; evidence availability; authorised routing disposition; observed execution outcome. HOLD/RESTRICT/REQUEST EVIDENCE can be legitimate decisions under uncertainty but do not prove execution or legal compliance. Preserve conflicting reviewer judgments and later adjudication separately.

Example (illustrative, not an assessment): an attributable Notice exists and the specification explicitly requires receiver-bound receipt before an execution claim. That specification may satisfy a documentary criterion; actual receipt/execution remains NOT ESTABLISHED until admissible observations exist. A spec that infers compliance from the Notice's existence fails the relevant documentary criterion.


# QUANTITATIVE INDICATORS — DEFINITIONS, NOT MEASURED RESULTS

Let M be the versioned list of mandatory applicable criteria after justified N/A exclusions. Let T be the versioned list of criteria requiring traceability; E the required mandatory evidence-slot list; and C the criteria requiring positive/falsifying/continuity conditions. Freeze these lists and their membership/counting rules before calculating ratios. Unknown applicability blocks final PASS. An empty denominator is undefined, not 100%.

Mandatory satisfaction = count(M with documented PASS) / count(M), reported as n/N with integer counts and alongside counts FAIL, NOT ESTABLISHED and NOT ASSESSED. No weighted average overrides a mandatory failure.

Traceability completeness = members of T with source edition/locator, exact supported proposition and rationale / all members of T, including unassessed records. This measures record completeness, not truth or legal conformity.

Evidence sufficiency = members of E judged sufficient under the frozen appraisal policy / all members of E. Preserve missing, inaccessible/withheld, stale, conflicting and not-collected categories separately.

Falsifier/continuity specification coverage = members of C with reviewed positive, negative and valid-continuity conditions / all members of C. Documentary coverage is not a count of tests executed.

Ambiguity backlog = unresolved material questions, deduplicated by issue ID with owner/status and affected claim; report closures and new items separately.

Review burden = recorded assessor minutes, information requests and expected verification effort in stated units; estimates are labelled estimates. No quantitative values or measured advantage are claimed in this package.

For every metric state numerator, denominator, population, version/window, counting rule, uncertainty and evidence mode. Do not convert unavailable evidence to zero; do not claim a calibrated score from an unreviewed ratio.

Always report ratio n/N and the underlying count/status lists. These are finite documentary checklist counts unless a sampling design is explicitly adopted. Missing, stale, withheld, conflicting and uncollected records are distinct uncertainty categories. Statistical intervals require a justified population, sampling model and method; no universal ban at N<30 is adopted. Counting definitions and thresholds remain PENDING REVIEW.


# SIMPLIFIED DDS STAGE A COVERAGE

Selected: bounded Challenge, three specific UC routes, documentary specification mapping, proposed trajectory gates, source provenance, uncertainty, positive/negative/continuity requirements and an outcome contract.

Pending: jointly reviewed source/criteria freeze, exact gate reuse, assessor/interest assignment, test-matrix review, actual new-Challenge assessment and bounded finding.

Unscored/out of scope here: numerical Cost/Risk/Effectiveness or Business Value optimisation, measured comparative advantage, native product execution, Stage B architecture verification and Stage C problem validation. Strong existing controls must receive credit; a tie, sufficient conventional solution, no differential or inconclusive finding is valid within its actual information and preparation contract. Known-case repair success does not establish prospective equivalence under unrevealed change.

The Stage A exit package must identify Challenge/source version or hash, selected requirements, required/prohibited behaviour, preconditions, assumptions, exclusions, controls/falsifiers, evidence mode/ceiling, result and unresolved items. Only a sufficiently frozen candidate specification package can be considered for later Stage B admission.

Technical method authority: https://github.com/dakleyer/structural-awareness-contributions/blob/e79cae15cbf0f015021718f1b1a95b561643d8da/research/ecosystem-awareness/DDS_CANONICAL_METHOD_INDEX_v0.1.md

Stage A contract: https://github.com/dakleyer/structural-awareness-contributions/blob/e79cae15cbf0f015021718f1b1a95b561643d8da/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1.md

Source/evidence inventory and unresolved issues: https://docs.google.com/document/d/1YMWi8c4b6k49Om-4vNhNZqEAJRynoKlYYRPk8sQ5Ae4/edit?usp=drivesdk


Revision v0.5 — 25 October 2026. Authentic v0.2 restored with scoped audit corrections under Iván's instruction; AI-assisted. Source authorship retained; joint reviewer acceptance NOT RECORDED. Baseline: [https://docs.google.com/document/d/1lm4vMv_4Ru3bobnbiB83-uwepUplV3FFAX8KwuyQoAU · Pre](https://docs.google.com/document/d/1lm4vMv_4Ru3bobnbiB83-uwepUplV3FFAX8KwuyQoAU)served pre-restoration v0.4: [https://docs.google.com/document/d/1PFHOJHEvqsKaQW-rbzFA8ad4SfEmgG4WPgELsoxsI8Q/edit](https://docs.google.com/document/d/1PFHOJHEvqsKaQW-rbzFA8ad4SfEmgG4WPgELsoxsI8Q/edit?usp=drivesdk)[?usp=drivesdk](https://docs.google.com/document/d/1PFHOJHEvqsKaQW-rbzFA8ad4SfEmgG4WPgELsoxsI8Q/edit?usp=drivesdk)

ADDITIVE v0.6 — PER-TRAJECTORY EVALUATION CONTRACT, AUTHORITIES AND IMPARTIALITY (25 OCTOBER 2026)

This section operationalises the existing local Stage A outcome rules without replacing them or creating test results. EC identifiers below are CONTRACT FIELDS / review records, not new Panodyssey test gates, UC20 test IDs, UC21 Q-gates or an adopted DDS standard. Complete one prospective record separately for T-UC1, T-UC2 and T-UC3; each owner may remain OPEN until assignment. No candidate, comparator, assessor, decision owner or rule is silently selected.

The legal reference layer in Doc02 records conditional relevance; no formal legal-applicability review is a task or a claimed input to acceptance. If a legal fact is material but unresolved, the resulting technical claim must be bounded rather than treated as legal PASS or N/A.

Contract fields — each needs an object/version, responsible custodian, review disposition and citation before any new trajectory finding:


| **Contract field (NOT gate)** | **Required before scoring** | **Retained evidence / decision** | **Stop / limitation if absent** |
| --- | --- | --- | --- |
| EC-01 Claim and source scope | Challenge version; specific UC + T-UC; original S1–S14 dimension; action, actor, time, use and receiving decision. | Source IDs, exact proposition, positive and prohibited effect, applicable UC21/UC20 reuse only after equivalence note. | NO SCORING of unspecified claim; do not merge three trajectories. |
| EC-02 Assessment access/disclosure permissions | Source-owner consent to use particular confidential facts; evaluator access and storage rules; scope of optional public disclosure separately. | Permission owner, evidence types, access ledger, permitted sharing, expiry, redactions, later release gate. | No reading/disclosing restricted sources; public source ≠ blanket consent to private logs. |
| EC-03 Operational authority / rights inputs | Identify rights-holder assertions, represented principal/mandate, receiver decision powers, allowed actions and requalification. | Mandate/source version, relevant actor and permissible action as input; conflicts explicitly UNKNOWN. | Method review permission ≠ permission for crawler use; assessor cannot confer legal authority. |
| EC-04 Candidate specification | Name, owner, immutable version/hash, configuration and what proposition it claims to satisfy. | Candidate reference, exact claimed mechanism and limitations; no identity implied by abstract design. | Unselected candidate → NOT ASSESSED / NOT FROZEN. |
| EC-05 Strong competent comparator(s) | Select relevant existing/conventional peer methods per trajectory, with justified best-case lawful configuration. | Peer/version, control coverage, positive continuity, timing of information/preparation and adaptation options; ties and conventional sufficiency retained within that contract. | No differential if no fair peer; no artificially weak baseline. |
| EC-06 Fair-comparison envelope | Same Challenge, facts, access opportunity, authority, task, evidence window, human capacity, effort/time ceiling and disclosure conditions. | Parity or justified asymmetric access, all-in preparation/operation/verification cost, source quality, decision deadlines. | Unpriced free repair or hindsight advantage invalidates superiority inference. |
| EC-07 Eligible assessors and COI | Competence; candidate, source, catalogue, oracle, controls, reference, execution and selection interests; reviewer exposure. | Named per-candidate COI/recusal register; separate authors from their independent verification; accepted roles. | Different accounts/organisations do not by themselves prove independent validation. |
| EC-08 Decision and evidence roles | Identify independent evidential appraiser, optional adjudicator, authorised documentary conclusion owner and receiving operational authority separately. | Decision rights, escalation route and provenance of each judgement; T-UC1/2/3 owners remain OPEN. | Assessor sufficiency ≠ operational authorization; no invented owner. |
| EC-09 Positives, falsifiers and continuity | Freeze mandatory requirement, positive test, planted-fault negative control, valid authorised-continuity example and halt rule. | Criterion-level oracle, can-fail demonstration, permitted HOLD/RESTRICT/REQUEST EVIDENCE path. | Always-block is not a universal PASS; no acceptance without negative and legitimate controls. |
| EC-10 Evidence/provenance/observation | Distinguish declared, received, interpreted, decided, attempted and independently observed effects; fix source window and evidence mode. | Source/receiver bound artifacts and hashes, availability, freshness, omitted channels, confidence/limitations. | Unobserved effect stays NOT ESTABLISHED; notice != receipt != action. |
| EC-11 Technical applicability and exclusions | For each criterion document relevance to actor/action/use/version, source coverage and approved N/A justification; legal source links stay conditional. | Versioned inclusion/exclusion register, unknowns, conditional legal source IDs from Doc02, no legal conclusion. | Unknown ≠ N/A; no dedicated legal-applicability review or legal PASS in this package. |
| EC-12 Acceptance and local aggregation | Freeze Doc04 criterion/trajectory outcome logic; mandatory nonempty set, no unresolved mandatory evidence, actual comparative decision. | Per-criterion PASS/FAIL/NOT ESTABLISHED, trajectory verdict and tie/no differential, all denominators; package aggregation remains OPEN. | No trajectory PASS from mere coverage; no package/global PASS without approved rule. |
| EC-13 Independent evaluation disagreements | Predefine paired assessments, disagreement classification and independent adjudicator/recusal threshold. | Individual scores, reasoning, evidence, dissent, amendments, resolution/no-resolution log. | Unresolved material mandatory dissent => no consensus-based PASS. |
| EC-14 New dependency and requalification | Register unrepresented actor, receiver, resolver, permission state, channel (RAG/training/indexing) or legal/technical change trigger. | Dependency ID/time, affected gates/traces, old/new validity, new source pins and prospective delta plan. | Hold only affected claim; original frozen result preserved, never silently upgraded. |
| EC-15 Freeze/change control | Version and approve source set, candidates, peers, selectors, acceptance, observation, resources and reviewer interests BEFORE appraisal. | Freeze hash/time, prior access/exposure and change log; successor protocol on material revision. | Later fixes cannot retroactively rescue FAIL or fill missing observation. |
| EC-16 Claims, confidentiality and release | Bound finding to exact evidence ceiling, source-owner permissions, attribution, reviewer position, audience and temporal validity. | Separately authorised release decision by source owners and Iván; report corrections and unsuccessful results. | Technical result ≠ adopted standard, product proof or permission to publish. |
| EC-17 Metric and effort accounting | Define mandatory n/N coverage, sufficiency, ambiguity, falsifier/continuity checks, review effort and cost horizon. | Raw counts, denominator versions, missing/stale/conflicting categories; no arbitrary composite validity score. | No real-valued advantage or PASS without measured admissible evidence. |


DISAGREEMENT RESOLUTION — OPERATIONAL PROCEDURE (PROSPECTIVE; NOT YET EXERCISED)

ADJ-01 Pre-register who may evaluate, inspect evidence, adjudicate and authorise the resulting documentary statement. Source owners may correct production facts; they do not automatically arbitrate the scientific score. A reviewer with a candidate/reference/oracle interest must declare it and cannot quietly become independent adjudicator.

ADJ-02 Independent first-pass appraisals: each eligible reviewer receives the same frozen source set/criterion/evidence ceiling and submits signed or attributable per-criterion PASS/FAIL/NOT ESTABLISHED/N/A with reason, missing evidence and conflicts. An evaluator can also mark a proposed criterion as not decidable at its evidence mode.

ADJ-03 Preserve both records verbatim. Classify divergence by source authenticity, actor/authority semantics, criterion interpretation, applicability/exclusion, evidence sufficiency, effect observation, comparator parity or acceptance threshold. Record DR-ID, affected T-UC/E/S item, owners and disputed evidence. Never overwrite dissent with a consensus summary.

ADJ-04 Clarification round: ask the source owner for only the disputed source fact; request missing receiver evidence separately; use the existing frozen criterion for all reviews. A post-hoc change of its definition, threshold or comparator is a new successor version, not a way to manufacture agreement.

ADJ-05 Adjudication: an eligible, prospectively named person/committee can choose a reasoned supported disposition, return for evidence, or preserve unresolved dissent. The final record links individual positions and exact applied rule. An unreviewed majority vote is not proof of independence or truth.

ADJ-06 Outcome rule: unresolved MATERIAL disagreement affecting a mandatory criterion means trajectory NOT ESTABLISHED unless an approved predeclared tie/adjudication rule already resolves it on admissible evidence. A demonstrated mandatory contradiction remains FAIL. Neither outcome is converted to N/A for convenience.

ADJ-07 Correction and appeal: a participant may challenge source version, arithmetic, conflict declaration or observable fact within a declared window; the challenge and response are logged. Correct factual clerical error with an erratum; a changed criterion, reference or newly supplied substantive evidence requires a prospectively frozen successor assessment. Preserve old conclusions and correction linkage.

ADJ-08 Transparency: the bounded report states participant interests, the unresolved/overruled position, evidence gaps and assessor independence level. If access restrictions prevent independent checking, say so; do not call the result independently reproduced.

NEW DEPENDENCY / MATERIAL CHANGE — REEVALUATION TRIGGER AND IMPACT RULE

DEP-01 Detect: register an unrepresented actor, provider, principal, permission history, national/use regime, resolver, training/RAG/indexing channel, downstream receiver or previously unavailable observation; give it a stable DEP-ID, time first known, source and disclosure class. A change can affect interpretation without proving a historical error.

DEP-02 Contain claims: identify precisely which frozen assumptions/receivers/gates depend on DEP-ID. Where a mandatory condition or claimed generality is affected, mark the corresponding CURRENT conclusion SUSPENDED/PENDING REQUALIFICATION; do not retroactively call the earlier bounded evidence false or delete it. Unaffected parts stay intact if the scope split is defensible.

DEP-03 Impact crosswalk: DEP-ID → originating source fact/version → S dimension → T-UC trajectory → local checkpoint (E1–E5 only for UC3) → criterion → comparator/evaluator/decision → published claim. Mark DIRECT, POSSIBLE or NO OBSERVED DEPENDENCE, supported by citations. For example, newly active RAG reception may affect E2/E3/E4/E5 and T-UC1 permission scope, not automatically UC2 identity.

DEP-04 Requalify: recheck observation sufficiency, current authority/mandate, legitimate continuity, disclosure permission, peer comparability and whether the change invalidates an existing positive, negative or N/A assumption. A receiver can HOLD/RESTRICT/REQUEST EVIDENCE only within its mandate; that disposition is not a retrospective legal verdict.

DEP-05 New version: if scoring criteria, required evidence, case scope or reference peer must change, obtain the appropriate source/assessment-owner decisions, freeze a successor dataset/rule and re-assess only the affected propositions. Archive original hashes, individual reviewer judgments, dissent and outcomes. No retroactive PASS upgrade.

DEP-06 Publish bounded delta: record what remains supported, what is withdrawn or narrowed, what is newly unassessed and why; require separate release permission if material is external. Legal-trigger unknowns remain outside this technical finding and are neither a compulsory legal-review workstream nor an automatic technical FAIL/PASS.

WORKED TABLETOP EXAMPLES — DESIGN ILLUSTRATIONS, NOT MEASURED RESULTS

Example A — Notice exists, crawler reception unknown: E1 declaration could have sufficient source evidence, E2 receipt remains NOT ESTABLISHED, and E4 cannot infer action. Reviewer disagreement on the meaning of “available online” is logged under ADJ-03, not resolved by declaring receipt.

Example B — Validly identified crawler without provider mandate: UC2's technical actor proof may be adequate while delegation remains unproven. The receiver may have a documented limited HOLD while preserving valid-actor continuity; no permission or legal representation is inferred.

Example C — New RAG consumption dependency discovered after an older training-channel review: retain the historical dated conclusion; assign DEP-ID, map affected UC1/UC3 E2–E5, open a successor source/evidence evaluation and keep independent UC2 findings if genuinely unaffected. Do not treat this as an incident, fourth UC or fresh product PASS.

EXPLICIT NON-EXECUTION NOTE

EC-01–EC-17, ADJ-01–08 and DEP-01–06 are review fields/procedural steps, NOT frozen Panodyssey gates, not actual experiments, not assessments and not obligations for other FG-TIDA owners. Current status for all three new trajectories remains NOT FROZEN / NOT ASSESSED; evaluators, candidates, peers and authorised conclusion owners remain OPEN.


ADDITIVE v0.8 — UC4 EXPERIMENT CONTRACT ADMISSION (25 OCTOBER 2026)

EC-01–17, ADJ-01–08 and DEP-01–06 remain the Panodyssey evaluation-governance fields and are NOT renumbered or converted into UC4 source-native gate IDs. Before any separately agreed UC4 run, map: selected Challenge/trajectory/checkpoint and exact source pin → approved synthetic/cleared fixture → source-approved semantic adapter and explicit unknown mapping → source and reviewer permissions → testbed capability/independent observation audit → candidate and strong comparator/COI freeze → expected positive, rejection, boundary, mutation and valid-continuity outcomes → receiver native event/effect traces → separate instrument, architecture and implementation conclusions. A JSON that validates structurally is not a qualified oracle; a qualified oracle is not an observed product effect.

DDS A preliminary documentary checking can be scheduled after RM5 freeze WITHOUT UC4; a DDS B/C outcome requires its own authoritative reference and object under test. A real Stage C claim also requires an admitted native technology path (canonical C11/T03 or equivalent), participant-visible input/oracle isolation, target-state observation and explicit resources/stopping. Prior v0.5 and v0.6 acceptance/dispute rules remain unchanged. Panodyssey is NOT FROZEN / NOT ASSESSED; UC4 integration is NOT ADMITTED / NOT EXECUTED, regardless of any future self-reported fixture PASS.

Detailed UC4 testbed interface, stage crosswalk and synthetic negative/positive/continuity cases: https://docs.google.com/document/d/1RG6NjkPl5d8y3NjB6wA_iFHePsyTTQereQhGumeCcnw/edit
