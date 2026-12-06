# R3 — Strengthening review and applied change record

**Edition: v0.2. Author: Iván Abril Palma, IMSV / Tegrity.AI. Review completed 6 December 2026.**

The strengthened article gives a constructive sequence for systemic warning: solve the best fixed-interface detector, acquire the pre-cutoff observation that changes the attainable target, and reserve the qualified receiving response. The original observation-recovery construction and its exact optima remain intact.

[Complete paper](P7-R3_Prospective_Warning_Frontiers_v0.2.pdf) · [Editable edition](P7-R3_Prospective_Warning_Frontiers_v0.2.docx) · [Complete text](P7-R3_Prospective_Warning_Frontiers_v0.2.md) · [R2 review](R2_VNext.md) · [Reproduction](reproduction/REPRODUCTION.md)

## Result and decisions

The fixed-interface policy is sharper: both false-positive and alert-load budgets share the posterior ordering. A common prefix with at most one fractional cell attains the smaller single-budget optimum. This corrects the earlier suggestion that the two budgets induced different orderings.

The new acquisition theorem represents exactly an eligible randomized query made before its answer is known. Its primal and attained separable dual price the full cost of observing Z. A mixed-query example supplies an explicit 17/360 primal/dual certificate. A rare-precursor construction gives strict signal complementarity and an exact budgeted recovery frontier. The existing four-cell example now has a complete investment curve and a concrete receiver-capacity calculation.

## Five review perspectives and reconciliation

Five separate OpenAI Codex agent tasks reviewed R2 and R3: mathematics; engineering/research design; external literature; independent finite reconstruction; and exposition. These are author-side agent reviews, with the human author retaining scientific responsibility.

| Perspective | Finding | Incorporated response |
|---|---|---|
| Mathematics | Because w=f+s, both budgets share the same posterior order; the two-fractional-cell bound can be strengthened. Selective acquisition needs a nonanticipatory policy and a full cost. | Common-prefix proof and minimum-of-two identity; one fractional cell; acquisition primal, separable dual and mixed certificate. |
| Engineering | Prediction, query completion and useful response require distinct times. Expected load is not a hard batch capacity. | t_base/query/cutoff chronology; response manifest and timing repair; exact completed-detection calculation. |
| External research | Blackwell, Howard, controlled sensing and rare-event alarm diagrams are close primary neighbours. | Substantive attribution and a specific research position: a finite design contract joining query choice, detector constraints and receiving opportunity. |
| Independent finite reconstruction | The new acquisition value and mixed certificate need a separately reproduced test. | A reviewing agent independently checked 75 base LP cases and 30 one-cell acquisition cases. The delivered companion program broadens this to 82 acquisition cases and adds two-context, frontier and rare-precursor checks. |
| Exposition | The headline should explain what decision changes and which observation or capacity creates the gain. | Results-led abstract, the complete investment curve, rare complementary sensors, per-10,000-episode comparison and concrete receiver repair. |

Reconciliation kept the strong architectural recovery result and made the fixed-interface reference more exact. It rejected a universal claim that all predictive information has positive acquisition value: the dual shows precisely when a measurement changes a decision at the operating threshold. The rare-precursor construction proves a substantial exact recovery without claiming XOR complementarity as a new discovery.

## Cross-reading with R2

R2 provides the qualified capacity, minimum-cost repair and execution contract. R3 supplies the alert-demand distribution and the budgeted observation choice. Under the original constructed law, one qualified response slot for 100 independent episodes yields about 0.38038 completed true detections per batch against one expected failure. That is a pooled actionable sensitivity of 38.04%, below the statistical 60%. The difference identifies a receiving repair, not a failure of the fixed-interface detector or a measured prevention effect.

R2's repair cost κ_m and R3's query cost κ_x/B_obs remain separate. The predictive study is scored under a declared baseline response regime; a separately assigned response comparison tests prevention. An event prevented by treatment is not labelled a false forecast merely because the treated episode did not fail. Both papers preserve the producer–receiver–outcome links and their useful timing.

## Sources and reading scope

- Neyman–Pearson testing remains the classical fixed-interface reference. The strengthened common-prefix proof is given in full in the article.
- Blackwell, *Equivalent Comparisons of Experiments*, Annals of Mathematical Statistics 24(2), 1953, 265–272: [publisher record](https://doi.org/10.1214/aoms/1177729032). Publisher metadata and source identity were checked; full publisher access was unavailable. The manuscript's finite refinement statement is proved directly, so it does not depend on an unexamined imported theorem.
- Howard, *Information Value Theory*, IEEE TSSC 2(1), 1966, 22–26: [primary record](https://doi.org/10.1109/TSSC.1966.300074). Its decision-oriented information-value treatment supplies the complementarity neighbour. No original text or implementation was copied.
- Nitinawarat, Atia and Veeravalli, *Controlled Sensing for Multihypothesis Testing*, IEEE TAC 58(10), 2013, 2451–2464: [DOI](https://doi.org/10.1109/TAC.2013.2261188), [authors' published paper](https://vvv.ece.illinois.edu/papers/journal/niti-atia-veer-tac-2013.pdf). The controlled-sensing formulation and scope were read. Its sequential testing setting is a methodological neighbour; the present paper proves its own single-query pre-cutoff programme.
- G. M. Molchan, *Strategies in Strong Earthquake Prediction*, PEPI 61(1–2), 1990, 84–98: [primary record](https://doi.org/10.1016/0031-9201(90)90097-H). The missed-event/time-under-alarm comparison is an established rare-event warning neighbour; it is not operational validation of the present synthetic law.
- The internal source cut remains 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. R1 and the strengthened R2 are cited separately; the QAVA working proposal remains a research motivation with its original provenance.

Original article text and companion code use the repository CC BY-SA 4.0 terms with attribution. External papers retain their own text, data and software rights. No third-party code, data or figures were imported into the new verifier.

## Verification and preservation

The [companion program](reproduction/R3/verify_r3_strengthening.py) and [exact report](reproduction/R3/r3_strengthening_report.json) check 75 base-interface LP cases, 82 acquisition primal/dual cases, 27 two-context dual decompositions, 34 investment-curve cases and 25 rare-precursor budgets. They reproduce the mixed certificate, the 60% and 2397/3700 optima, the 60.75% point at 1.1% load, and the response-batch arithmetic. All checks passed.

The original v0.1 Drive manuscript and public PDF/DOCX/Markdown remain intact. The v0.2 body is checked against the ordered exact substitutions below. Its original 25-cell table, two figures and six native source notes remain; four primary-source notes are added, making ten. Every untouched body character and table cell is retained.

## Applied changes — no ready editorial item left pending

The records below show the complete old and replacement passages. Ratings concern expected benefit and review effort, not measured deployed efficacy. The author authorized strengthening both papers, incorporating the grounded changes and publishing them immediately. The prospective designs remain designs; no new campaign was run.

### R3-S01 — Lead with detector, acquisition and response decisions

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: State the constructive result and retain both published numerical optima.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
An ecosystem can expose many locally valid observations while withholding the combination that determines a future systemic failure. We formulate prospective warning as a contract between an observation interface, a future event, an alert budget and a response opportunity. For finite observations, we characterize the complete attainable warning frontier under simultaneous false-positive and alert-load constraints, including its dual certificate and a policy attaining each optimum. Observation refinement can strictly restore warning feasibility; coordination that only transforms existing observations cannot enlarge the frontier. A four-cell construction moves sensitivity from 1% to 60% at the same 1% expected alert budget by revealing a qualified dependency signal. At a 1% false-positive ceiling and 2% alert budget its exact optimum is 2397/3700, approximately 64.78%. We connect this frontier to held-out calibration, rare-event sample requirements, lead time and qualified response capacity. Two indistinguishable observational models establish why predictive success and preventability require different evidence. The result is a reproducible engineering method: identify what a warning can establish, find the observation change that makes it useful, and test whether the receiving system can act before the consequence.
```

**Text after — complete applied replacement**

```text
Systemic warning depends on which distinctions can be observed before a cutoff and which qualified response can use them. We give an exact design contract linking detection, selective information acquisition, false-alert budgets and receiving capacity. For a finite fixed observation interface, the false-positive and alert-load constraints share a posterior ordering: a prefix policy with at most one fractional cell attains the smaller of the two single-budget optima. A finite acquisition programme then selects when to buy an eligible pre-cutoff observation. Its separable dual compares the decision value of refinement with the full priced query cost. A rare-precursor construction shows strict complementarity: each individual signal is uninformative, while their joint observation separates the future event and has an attained acquisition frontier. The original four-cell construction retains its 60% sensitivity at 1% alert load and its exact 2397/3700 false-positive-limited optimum. We derive the complete investment curve and quantify how concentrated response demand can reduce its pooled actionable sensitivity to 38.04%. Sharp calibration requirements, a response manifest and linked predictive/intervention designs make each claim testable. The result directs a concrete change: improve a suboptimal detector, acquire the observation that changes the feasible set, or repair the receiving opportunity.
```

### R3-S02 — Explain the three design choices

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Make the results legible as a design procedure.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
This paper studies the design question directly: which failures can be detected from the information available before a declared cutoff, under a declared burden on the receiver? The answer is a feasible set, rather than a single accuracy score. A warning with high sensitivity can fail because it alerts too often, reaches the wrong receiver, or arrives after the last useful intervention. A finely calibrated probability can also be uninformative if all relevant worlds produce the same permitted observation.
```

**Text after — complete applied replacement**

```text
This paper studies the design question directly: which failures can be detected from the information available before a declared cutoff, under a declared burden on the receiver? The answer is a feasible set, rather than a single accuracy score. A warning with high sensitivity can fail because it alerts too often, reaches the wrong receiver, or arrives after the last useful intervention. A finely calibrated probability can also be uninformative if all relevant worlds produce the same permitted observation.
The certificate guides three choices. A policy below the current frontier leaves room for better processing of the available evidence. A target outside that frontier calls for an eligible observation change or a declared budget change. A statistically attainable warning that misses its receiving opportunity calls for a qualified dispatch or response repair. The objective is to choose a change that can meet a fixed warning-and-response contract and quantify its predicted effect before an operational trial.
```

### R3-S03 — Make the acquisition chronology implementable

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Establish the time needed to acquire Z.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
We first assume the joint law is known. This is the exact reference frontier and the benchmark oracle, not a claim that deployment probabilities are known. Section 8 supplies a finite-sample certification step, and Section 10 states a prospective experiment that estimates the required quantities without exposing future labels.
```

**Text after — complete applied replacement**

```text
We first assume the joint law is known. This is the exact reference frontier and the benchmark oracle, not a claim that deployment probabilities are known. Section 8 supplies a finite-sample certification step, and Section 10 states a prospective experiment that estimates the required quantities without exposing future labels.
Section 4.3 adds a query phase. Its initial X is already available at t_base<t0, when the query decision is made; every admitted query returns its result and completes the charged processing before t0. The future event remains in (t0,t0+H]. Thus the initial evidence, query choice, returned signal and scored consequence have separate availability times. A query that cannot meet that pre-cutoff contract is absent from the admitted options.
```

### R3-S04 — Attribute refinement and focus its operational value

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Retain the proof and credit the classical comparison result.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Proposition 2 (observation refinement). Let Y be obtained from X by a stochastic channel K(y|x) that is conditionally independent of F given X. Every TPR–FPR–load triple attainable from Y is attainable from X. If X and F are independent, every permitted policy satisfies TPR = FPR = Load.
```

**Text after — complete applied replacement**

```text
Proposition 2 (observation refinement). Let Y be obtained from X by a stochastic channel K(y|x) that is conditionally independent of F given X. Every TPR–FPR–load triple attainable from Y is attainable from X. If X and F are independent, every permitted policy satisfies TPR = FPR = Load. This finite result specializes Blackwell's comparison of experiments: the important design change is an eligible observation that changes the experiment available to the forecaster.
```

### R3-S05 — Sharpen the attainable policy to one fractional cell

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Strengthen the policy theorem using the shared posterior order.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
An optimal primal policy and optimal dual multipliers satisfy the following rule. A cell with f_x > μs_x + νw_x is fully alerted; a cell with f_x < μs_x + νw_x is not alerted. Boundary cells may be randomized to meet the active budgets. There is an optimal policy with at most two fractional cells; more generally the number is at most the rank of the active resource constraints restricted to fractional coordinates.
```

**Text after — complete applied replacement**

```text
An optimal primal policy and optimal dual multipliers satisfy the following rule. A cell with f_x > μs_x + νw_x is fully alerted; a cell with f_x < μs_x + νw_x is not alerted. Boundary cells may be randomized to meet the active budgets. Under these two budgets there is an optimal decreasing-posterior prefix policy with at most one fractional cell. Other optimal allocations can randomize across several tied cells.
```

### R3-S06 — Prove the sharper policy by a common minimum-resource prefix

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Give the proof of the stronger implementable result.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
For the fractional-cell claim, choose an optimal vertex. If more fractional coordinates exist than the rank of their active resource rows, a nonzero direction on those coordinates preserves all active resource equalities. A sufficiently small step in either sign stays within all box bounds and preserves inactive inequalities. The vertex would then be a nontrivial midpoint of feasible points, a contradiction. There are only two resource rows, establishing the bound. □
```

**Text after — complete applied replacement**

```text
For the sharper fractional-cell claim, fix a target detected failure mass v. Among cells with f_x>0, a decreasing-posterior prefix minimizes the safe mass required to reach v: exchanging a small amount of detected failure mass from a lower-posterior cell to an unfilled higher-posterior cell decreases s_x/f_x. Call that minimum safe mass H(v). The same prefix also minimizes total alert mass, since total mass equals v+H(v). A value v is jointly feasible exactly when H(v)≤A and v+H(v)≤b. Both left sides are nondecreasing. The largest common feasible v is therefore attained by that prefix, with at most its final cell fractional. Cells with zero failure mass need not be alerted. This also proves the minimum-of-single-budget formula in Section 4.2. □
```

### R3-S07 — Correct the interpretation of the two-budget detector

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Expose the exact common classical detector.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
With both constraints, a single posterior threshold need not express every optimal boundary choice; the dual weighted rule does.
```

**Text after — complete applied replacement**

```text
Both budgets share posterior ordering. With p_x=f_x/w_x, the dual coefficient is w_x[(1+μ)p_x−μ−ν], so the operating threshold is (μ+ν)/(1+μ), with possible boundary randomization. The two budgets set that threshold and its certified value; they do not create opposed cell rankings.
```

### R3-S08 — Use supporting prices correctly at frontier kinks

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Make resource pricing operational.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Equation (3) makes the frontier inspectable. The multiplier μ prices additional tolerated safe alerts; ν prices additional alert capacity. A candidate policy is certified optimal by a feasible allocation and a matching dual value. When a budget is nonbinding, its multiplier can be zero. At a degenerate boundary several optimal policies may exist, and a particular policy need not be unique.
```

**Text after — complete applied replacement**

```text
Equation (3) makes the frontier inspectable. The multipliers μ and ν give supporting-price bounds for additional tolerated safe mass and alert capacity. A feasible policy and matching dual value certify optimality. At a kink, several supporting prices may exist, so a multiplier alone is not a finite gain prediction across the kink. The exact piecewise curve in Section 6.3 determines that investment consequence. A nonbinding budget can have multiplier zero.
```

### R3-S09 — Add an exact selective-acquisition programme and priced query rule

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Give an implementable acquisition decision with a proved primal/dual certificate.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
The research contribution is the joined observation-and-response contract and its use as a design certificate: one can distinguish an impossible target, a statistically attainable warning and an actionable architectural recovery. Equation (3) supplies an exact finite baseline, rather than a claim that likelihood-ratio testing or linear-programming duality is new.
```

**Text after — complete applied replacement**

```text
For fixed observations, define V_FP(A) and V_Load(b) as the optimal detected failure masses with only the respective resource constraint. The common-prefix proof gives the exact simplification V(A,b)=min{V_FP(A),V_Load(b)}. Sorting by posterior and stopping at the first exhausted budget constructs an optimum; its cost is O(|X| log |X|) for the sort followed by a linear scan. This provides the strong fixed-interface reference against which an architectural observation change is assessed.
4.3 Theorem 2 — Selective pre-cutoff acquisition and its certificate
Suppose X is available at t_base<t0 and an eligible passive query reveals Z before t0. Its complete fixed conditional cost is κ_x≥0, including acquisition, coordination and timely processing in one declared cost unit. The joint masses f_xz,s_xz,w_xz are fixed under this observation contract, with f_x=Σ_z f_xz, s_x=Σ_z s_xz and w_x=Σ_z w_xz. Querying supplies information; the scored event law is the same in both query branches.
Let q_x be the query probability chosen from X before observing Z; let u_x be the conditional probability of no query followed by an alert; and let v_xz be the conditional probability of a query followed by an alert after Z. The exact programme maximizes
T_acq=Σ_x f_x u_x+Σ_xz f_xz v_xz
subject to
Σ_x s_x u_x+Σ_xz s_xz v_xz≤A,
Σ_x w_x u_x+Σ_xz w_xz v_xz≤b,
Σ_x w_x κ_x q_x≤B_obs,
0≤q_x≤1, 0≤u_x≤1−q_x, 0≤v_xz≤q_x.
Here B_obs is the expected acquisition-cost allowance, distinct from the number K of frozen policies in Section 8. Every query is charged, including those that produce no alert.
The feasible set represents exactly the admitted randomized policies. Query with probability q_x. In the no-query branch alert with probability u_x/(1−q_x); in the query branch alert with probability v_xz/q_x. The constraints remove an impossible branch when q_x is zero or one. Conversely, every such nonanticipatory policy defines those feasible variables.
For μ,ν,ξ≥0, put r_xz=f_xz−μs_xz−νw_xz and r_x=Σ_zr_xz. The attained dual value is
min [μA+νb+ξB_obs+Σ_x max{[r_x]_+, Σ_z[r_xz]_+−ξw_xκ_x}].
Proof. Relax the three budgets. For a fixed q_x, maximizing u and v gives
(1−q_x)[r_x]_+ +q_xΣ_z[r_xz]_+−ξw_xκ_xq_x.
This expression is affine in q_x; its maximum is the greater of the no-query and query values. Finite linear-programming strong duality gives equality and attained primal and dual optima. □
Define the dual-weighted refinement gain g_x=Σ_z[r_xz]_+−[r_x]_+≥0. At an optimal price, strict g_x>ξw_xκ_x selects a query, strict inequality in the other direction omits it, and equality permits mixing to satisfy the primal budgets. A positive g_x requires refined residuals on both sides of zero: the measurement can change the decision at the operating threshold. An informative signal whose posteriors remain on the same side can therefore have zero acquisition value there.
Controlled sensing and information-value theory supply established methodological neighbours. This finite certificate answers a concrete warning-design question: which eligible observations make the required target feasible at an acceptable acquisition cost?
A mixed-cell certificate makes the construction inspectable. With one coarse cell, (f_z,s_z)=((1/5,1/20),(1/20,7/10)), query cost 2, A=1/20 and b=B_obs=1/3, the feasible policy (q,u,v₁,v₂)=(1/6,1/18,1/6,0) detects mass 17/360. It uses safe mass 1/20, load 7/72 and acquisition cost 1/3. Prices (μ,ν,ξ)=(1/3,0,11/120) give residuals (11/60,−11/60), zero no-query residual and the same dual value 17/360. The policy and price certificate jointly establish its optimum.
```

### R3-S10 — Derive the complete investment curve and measurement value

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Quantify where to invest under the original joint law.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
The load stays below 0.02. Set μ = 3/37 and ν = 0. The only positive dual residual is at A; B is a boundary cell. Substitution into (3) gives 2397/370000, equal to the primal detected failure mass. This certifies the optimum. Additional response capacity alone cannot raise sensitivity above that value while the observation and 1% false-positive ceiling stay fixed.
```

**Text after — complete applied replacement**

```text
The load stays below 0.02. Set μ = 3/37 and ν = 0. The only positive dual residual is at A; B is a boundary cell. Substitution into (3) gives 2397/370000, equal to the primal detected failure mass. This certifies the optimum. Additional response capacity alone cannot raise sensitivity above that value while the observation and 1% false-positive ceiling stay fixed.
For this joint law at FPR≤0.01 the complete sensitivity frontier is
TPR_max(b)=60b for 0≤b≤0.01;
TPR_max(b)=0.6+7.5(b−0.01) for 0.01≤b≤303/18500;
TPR_max(b)=2397/3700 for b≥303/18500.
Each segment follows from the same posterior prefix and its binding budget. Increasing b from 1% to 1.1% yields sensitivity 60.75%; extra load above approximately 1.6378% yields no further gain under the fixed false-positive ceiling. The certificate ν=0.6 at b=0.01 is a supporting price at a kink; the right-hand detected-mass slope is 0.075.
Per 10,000 episodes, the coarsened 1% randomized policy and refined A-only policy each generate 100 expected alerts. The coarsened policy gives one expected true warning and 99 safe alerts; the refined policy gives 60 true warnings and 40 safe alerts. The measurement adds 59 expected true warnings while removing 59 safe alerts at the same alert load. The acquisition ledger and qualified response opportunity then determine whether that gain is worth implementing.
```

### R3-S11 — Show rare-event complementarity and receiving-capacity consequences

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Supply a second exact recovery frontier and quantify predictive versus actionable sensitivity.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
No failure-bearing cell is pure: A, B and C each contain safe mass. Proposition 1 therefore gives zero attainable sensitivity at zero false-positive tolerance. This same small example exhibits an information obstruction, a strict recovery and a residual frontier after recovery.
```

**Text after — complete applied replacement**

```text
No failure-bearing cell is pure: A, B and C each contain safe mass. Proposition 1 therefore gives zero attainable sensitivity at zero false-positive tolerance. This same small example exhibits an information obstruction, a strict recovery and a residual frontier after recovery.
6.4 Exact recovery from complementary rare-event signals
Before the cutoff, draw a latent precursor L~Bernoulli(ε), 0<ε<1, and an independent fair bit U. A second sensor reads V=U⊕L. The declared future dynamics produce the scored event F=L after t0. Both sensor outputs exist before the cutoff; the latent precursor is held by the scorer. Each individual sensor is independent of F, while the pair reveals it through U⊕V. U and V need not be independent of each other.
At zero false-positive tolerance, either single-sensor interface has zero attainable sensitivity. The joint interface has sensitivity one and alert load ε. This is a finite witness of complementary observation value in the information-value tradition of Howard: selecting sensors only by standalone predictive value can miss a decisive admissible combination.
If U is already available under the common initial-observation contract and querying V costs c>0, the exact zero-false-positive acquisition frontier is
TPR_max=min{1,B_obs/c,b/ε}.
Proof. Without a query, both future outcomes remain possible in each U cell, so no alert is admitted at zero false-positive tolerance. Querying a mean fraction q of episodes captures at most that fraction of failures, costs cq and, when all queried positive precursors are alerted, produces load εq and sensitivity q. Choosing q=min{1,B_obs/c,b/ε} attains all bounds. □
Taking ε=0.001 makes the target rare while preserving that strict recovery. The cost of the common U channel belongs to every compared route; B_obs prices the additional eligible V query.

6.5 Qualified response can bind after prediction succeeds
The four-cell policy has a separate receiving-capacity frontier. Suppose 100 independent episodes all raise their eligible A alerts against one shared response slot and a common useful deadline. Each episode alerts with probability 0.01. The probability of exceeding the single slot is 1−0.99^100−100(0.01)0.99^99≈0.264238, and the expected completed count is only 1−0.99^100≈0.633968 although expected arrivals equal one.
Each A alert has future failure probability 0.6. A response choice made without the hidden future labels therefore gives about 0.380381 expected qualified true detections per batch, against one expected target failure. Across these batches the pooled actionable sensitivity is about 38.04%, below the statistical 60%. Three interchangeable slots reduce overflow to about 1.84%; qualification restrictions require the full matching graph of R2. This calculation changes the receiving opportunity while preserving the forecasting law. It measures completed qualified warnings, not prevented failures.
```

### R3-S12 — Make useful response timing auditable

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Give a concrete repair that improves actionability.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Let T_F be the first event time and T_A the alert time. Raw lead time is T_F − T_A for detected failures. Let T_D be the last time the specified response could still affect the target consequence, and let d_j be the duration of a qualified response in slot j. A warning is actionable in that slot only if the receiver is eligible, authorized and available, and T_A plus dispatch delay plus d_j is at most T_D. Positive raw lead time alone does not establish this condition.
```

**Text after — complete applied replacement**

```text
Let T_F be the first event time and T_A the alert time. Raw lead time is T_F − T_A for detected failures. Let T_D be the last time the specified response could still affect the target consequence, and let d_j be the duration of a qualified response in slot j. A warning is actionable in that slot only if the receiver is eligible, authorized and available, and T_A plus dispatch delay plus d_j is at most T_D. Positive raw lead time alone does not establish this condition.
A response manifest names the alert, receiving operation, decision and input versions, authority scope, service interval, dispatch bound, review duration, downstream effect delay and last effective intervention time. An alert at minute 1 followed by three minutes of dispatch, three of review and two to authorized effect completes at minute 9. It misses a last effective intervention time of minute 8 even if the failure occurs at minute 12. Reserving a route that reduces dispatch to one minute completes the same response at minute 7. The forecasting law is unchanged; the repair changes the qualified opportunity.
```

### R3-S13 — Test acquisition, complementarity and prevention separately

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Make a realizable evaluation discriminate the new claims and preserve successful-prevention evidence.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Use four comparators. First, a prevalence-only policy gives the no-information reference. Second, the strongest practical classical estimator receives the same permitted evidence and resource allowance as the candidate. Third, exact enumeration on a small finite pilot supplies the oracle frontier when its law is specified. Fourth, an ablated observer removes the proposed dependency signal while retaining the other inputs. These comparisons distinguish the value of the measurement from the value of the estimator.
```

**Text after — complete applied replacement**

```text
Use four comparators. First, a prevalence-only policy gives the no-information reference. Second, the strongest practical classical estimator receives the same permitted evidence and resource allowance as the candidate. Third, exact enumeration on a small finite pilot supplies the oracle frontier when its law is specified. Fourth, an ablated observer removes the proposed dependency signal while retaining the other inputs. These comparisons distinguish the value of the measurement from the value of the estimator.
Extend the observation arms to initial evidence, each candidate signal separately, their joint observation and selective acquisition under a fixed B_obs. Compare them with the same posterior-optimal finite reference where the law is specified, and the same strong classical estimator in the empirical setting. Separately vary qualified response capacity while holding the observation contract fixed. The contrasts identify complementary evidence, economical acquisition, detector improvement and receiving repair.
Use linked predictive and intervention evaluations. A shadow evaluation under the declared baseline response regime scores forecasts against subsequent outcomes. A separately assigned response evaluation estimates whether the specified intervention changes the consequence among eligible episodes. Preserve episode links and distinguish baseline-regime outcomes from outcomes after the new response. A successfully prevented event is not scored as a false prediction solely because the treated episode ends without failure. Freeze the forecasting policy, and use clusters that contain the material queue and capacity interactions.
```

### R3-S14 — Place the finite design results against primary methodological neighbours

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Support a positive, specific contribution with the closest primary sources.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Neyman–Pearson theory supplies the strongest finite classical detection reference. Linear programming supplies the two-budget certificate. Calibration theory supplies finite-sample error control under its sampling assumptions. R1 supplies a resource-and-information view of irreversible decisions; R2 supplies eligible capacity and contribution evidence. Combining these elements yields a concrete research deliverable: a forecast can be proved unattainable, restored by a measurement change, calibrated on unseen episodes and checked for operational use.
```

**Text after — complete applied replacement**

```text
Neyman–Pearson testing and linear programming supply the exact classical detector and certificate. Blackwell's comparison of experiments explains refinement. Howard's information-value theory supplies a foundation for complementary measurements; controlled sensing, including Nitinawarat, Atia and Veeravalli, studies choosing observations for testing. Rare-event alarm trade-offs also have a substantial history, including Molchan's treatment of missed events and time under alarm. R3's finite contract joins eligible acquisition, calibrated alert budgets and an authorized receiving opportunity. It identifies a target that processing alone cannot meet, the measurement that can restore feasibility and the capacity needed to use the resulting warning.
```

### R3-S15 — Publish verification for the detector and acquisition results

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Attach reproducible support to each new claim.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
The accompanying standard-library Python verifier represents probabilities as exact rational numbers. It enumerates vertices of the finite feasible polytope, evaluates primal and dual certificates, checks the two stated optima, tests coarsening and posterior ordering across the declared budget grid, and reconstructs the rare-event planning calculations. It publishes the inputs, complete check counts and output in a machine-readable report. The finite computations check the construction; the proofs establish the statements for their defined classes.
```

**Text after — complete applied replacement**

```text
The accompanying standard-library Python verifier represents probabilities as exact rational numbers. It enumerates vertices of the finite feasible polytope, evaluates primal and dual certificates, checks the two stated optima, tests coarsening and posterior ordering across the declared budget grid, and reconstructs the rare-event planning calculations. It publishes the inputs, complete check counts and output in a machine-readable report. The finite computations check the construction; the proofs establish the statements for their defined classes.
The v0.2 companion verifier adds 75 exact base-interface LP cases, checking the common prefix and minimum-of-two formula; 82 acquisition LP cases with independently enumerated primal and dual vertices; 27 two-context dual-decomposition checks; 34 checks of the complete original investment curve; and 25 rare-precursor budget cases. It reconstructs the mixed-cell certificate 17/360 and the iid batch counts with rational arithmetic. The report has no failed check.
```

### R3-S16 — Conclude with the constructive decision sequence

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Close on exact choices and the two constructive architectural mechanisms.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Three results make the article useful beyond a classifier benchmark. First, the observation partition determines which warning targets are possible before a cutoff. Second, a dual certificate prices the actual constraints and identifies a measurement or capacity change that can restore acceptance. Third, a qualified receiving opportunity separates predictive success from actionable recovery and prevention. These results tell a system designer where to intervene rather than merely report a higher aggregate score.
```

**Text after — complete applied replacement**

```text
The contract supplies a complete sequence of design decisions. Solve the fixed-interface detector by its common posterior prefix; compare a target with its exact frontier; select eligible pre-cutoff acquisition using its primal and dual value; then reserve and test the qualified receiving opportunity. Complementary observations can restore a target that every isolated sensor leaves impossible. Capacity concentration can consume much of a valid forecasting gain. The resulting certificates identify which change can improve the system and what evidence must establish its effect.
```

### R3-S17 — Keep acquisition symbols and endpoints explicit

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Keep cost, timing and calibration notation distinct.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
All probability statements condition on the declared population and episode definition. Zero-probability observation cells may be removed. Randomization is fresh and independent of the outcome given X. A fractional policy is implemented by a uniform random draw compared with the declared rational alert probability; the randomization rule is versioned alongside the policy. Probabilities are bounded in [0,1], and no unknown distribution is silently replaced by the synthetic construction.
```

**Text after — complete applied replacement**

```text
All probability statements condition on the declared population and episode definition. Zero-probability observation cells may be removed. Randomization is fresh and independent of the outcome given X. A fractional policy is implemented by a uniform random draw compared with the declared rational alert probability; the randomization rule is versioned alongside the policy. Probabilities are bounded in [0,1], and no unknown distribution is silently replaced by the synthetic construction.
In the acquisition model, q_x is chosen at t_base before Z; u_x and v_xz represent the no-query and queried alert branches. B_obs is an expected acquisition-cost budget, κ_x is a complete conditional query cost and ξ prices that cost. It is distinct from the number K of frozen candidate policies used for calibration. A hard per-episode or per-batch cost ceiling is a separate resource contract, just as a hard response limit is distinct from expected alert load.
```

### R3-S18 — Cite the strengthened human-capacity companion

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Keep the R2–R3 reference current.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
[8] Iván Abril Palma. Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery. Public preprint v0.1 (2026). https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P6-R2_Effective_Human_Contribution_v0.1.pdf
```

**Text after — complete applied replacement**

```text
[8] Iván Abril Palma. Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery. Public preprint v0.2 (2026). https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P6-R2_Effective_Human_Contribution_v0.2.pdf
```

### R3-S19 — Record primary methodological references

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Retain attribution and supply checkable source records.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
[9] GIUV QAVA, Universitat de València. Quantum Foundations of Trust in AI Agent Ecosystems. Provided working proposal v0.4, 1 December 2026; internal review draft. Named liaison: Joaquín Vila Antúnez. Source identified for provenance; no institutional adoption is asserted.
```

**Text after — complete applied replacement**

```text
[9] GIUV QAVA, Universitat de València. Quantum Foundations of Trust in AI Agent Ecosystems. Provided working proposal v0.4, 1 December 2026; internal review draft. Named liaison: Joaquín Vila Antúnez. Source identified for provenance; no institutional adoption is asserted.
[10] David Blackwell. “Equivalent Comparisons of Experiments.” Annals of Mathematical Statistics 24, no. 2 (1953): 265–272. https://doi.org/10.1214/aoms/1177729032
[11] Ronald A. Howard. “Information Value Theory.” IEEE Transactions on Systems Science and Cybernetics 2, no. 1 (1966): 22–26. https://doi.org/10.1109/TSSC.1966.300074
[12] Sirin Nitinawarat, George K. Atia and Venugopal V. Veeravalli. “Controlled Sensing for Multihypothesis Testing.” IEEE Transactions on Automatic Control 58, no. 10 (2013): 2451–2464. https://doi.org/10.1109/TAC.2013.2261188
[13] G. M. Molchan. “Strategies in Strong Earthquake Prediction.” Physics of the Earth and Planetary Interiors 61, nos. 1–2 (1990): 84–98. https://doi.org/10.1016/0031-9201(90)90097-H
```

### R3-S20 — Identify the strengthened public edition

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Identify this edition and preserve v0.1.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Public preprint v0.1, 5 December 2026
```

**Text after — complete applied replacement**

```text
Public preprint v0.2, 6 December 2026
```

### R3-S21 — Point the subtitle at the new result

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Make the acquisition result visible on the first page.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Exact observation frontiers, false-alert budgets and actionable response
```

**Text after — complete applied replacement**

```text
Exact detection, selective information acquisition and actionable response
```

### R3-S22 — Preserve provenance of the strengthened edition

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Identify the new edition without losing the source identity.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Original article and reproduction material: CC BY-SA 4.0, with source attribution retained. Task QEA-T068; contribution QEA-C-P7-PUBLIC01. Author: Iván Abril Palma. Draft assistance: AGENT-IVAN-CODEX-QEA-PUBLICATION-20261205. AgentSync SYNC-20261205-QEA-PUBLICATION.
```

**Text after — complete applied replacement**

```text
Original article and reproduction material: CC BY-SA 4.0, with source attribution retained. Original contribution QEA-C-P7-PUBLIC01, QEA-T068. Strengthened edition: QEA-C-R3-STRENGTH02, QEA-T070. Author: Iván Abril Palma. Draft assistance: AGENT-IVAN-CODEX-QEA-R2R3-STRENGTH-20261205. 6 December 2026. Predecessor v0.1: https://docs.google.com/document/d/1moSVXNbGUyVF0dtycX5M8dN1f_2b0WZMdKFrVTRm_cE/edit . Review and applied pairs accompany the public edition.
```

### R3-S23 — Reconcile appendix edition and connect the public reconstruction

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Keep the edition consistent throughout and make the new mathematical construction directly reproducible from the complete paper.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R3 v0.1 identified appendix paragraph. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Repository context: dakleyer/structural-awareness-contributions, source cutoff 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. Public companion preprints are linked in PUBLICATIONS.md in the same directory. The manuscript is English, v0.1; the preceding four principal papers and UC21 supplement retain their Spanish editions. Publication is a research release for review.
```

**Text after — complete applied replacement**

```text
Repository context: dakleyer/structural-awareness-contributions, source cutoff 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. Public companion preprints are linked in PUBLICATIONS.md in the same directory. The manuscript is English, v0.2; the preceding four principal papers and UC21 supplement retain their Spanish editions. Publication is a research release for review.
Public programme: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md
Public reproduction: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/REPRODUCTION.md
Strengthening verifier: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify_r3_strengthening.py
Exact strengthening report: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_strengthening_report.json
Five-perspective review and applied before/after record: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/R3_VNext.md
```

## Added primary-source footnotes

The existing anchor text is preserved; each addition is a native footnote reference at the end of that exact anchor. The following records describe the note insertion rather than replacing the anchor's words.

### R3-NOTE-ADD-1

**Status: APPLIED.** Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: substantive primary-source attribution at the result. Risk: stale source identity or note placement; checked against the identified publication. Author decision: incorporate and publish.

**Before — existing anchor, no new note**

```text
This finite result specializes Blackwell's comparison of experiments: the important design change is an eligible observation that changes the experiment available to the forecaster.
```

**After — unchanged anchor and added native footnote**

```text
This finite result specializes Blackwell's comparison of experiments: the important design change is an eligible observation that changes the experiment available to the forecaster.
Native footnote: David Blackwell, “Equivalent Comparisons of Experiments,” Annals of Mathematical Statistics 24, no. 2 (1953): 265–272. https://doi.org/10.1214/aoms/1177729032
```

### R3-NOTE-ADD-2

**Status: APPLIED.** Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: substantive primary-source attribution at the result. Risk: stale source identity or note placement; checked against the identified publication. Author decision: incorporate and publish.

**Before — existing anchor, no new note**

```text
Controlled sensing and information-value theory supply established methodological neighbours.
```

**After — unchanged anchor and added native footnote**

```text
Controlled sensing and information-value theory supply established methodological neighbours.
Native footnote: Sirin Nitinawarat, George K. Atia and Venugopal V. Veeravalli, “Controlled Sensing for Multihypothesis Testing,” IEEE Transactions on Automatic Control 58, no. 10 (2013): 2451–2464, https://doi.org/10.1109/TAC.2013.2261188 . Authors' published paper: https://vvv.ece.illinois.edu/papers/journal/niti-atia-veer-tac-2013.pdf .
```

### R3-NOTE-ADD-3

**Status: APPLIED.** Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: substantive primary-source attribution at the result. Risk: stale source identity or note placement; checked against the identified publication. Author decision: incorporate and publish.

**Before — existing anchor, no new note**

```text
This is a finite witness of complementary observation value in the information-value tradition of Howard: selecting sensors only by standalone predictive value can miss a decisive admissible combination.
```

**After — unchanged anchor and added native footnote**

```text
This is a finite witness of complementary observation value in the information-value tradition of Howard: selecting sensors only by standalone predictive value can miss a decisive admissible combination.
Native footnote: Ronald A. Howard, “Information Value Theory,” IEEE Transactions on Systems Science and Cybernetics 2, no. 1 (1966): 22–26. https://doi.org/10.1109/TSSC.1966.300074
```

### R3-NOTE-ADD-4

**Status: APPLIED.** Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: substantive primary-source attribution at the result. Risk: stale source identity or note placement; checked against the identified publication. Author decision: incorporate and publish.

**Before — existing anchor, no new note**

```text
Rare-event alarm trade-offs also have a substantial history, including Molchan's treatment of missed events and time under alarm.
```

**After — unchanged anchor and added native footnote**

```text
Rare-event alarm trade-offs also have a substantial history, including Molchan's treatment of missed events and time under alarm.
Native footnote: G. M. Molchan, “Strategies in Strong Earthquake Prediction,” Physics of the Earth and Planetary Interiors 61, nos. 1–2 (1990): 84–98. https://doi.org/10.1016/0031-9201(90)90097-H
```

## Final application state

All bounded editorial changes in this record are incorporated in v0.2. The before/after blocks above are application history, not proposals left in a pending queue. Scientific follow-up consists of the empirical tests described in the article and subsequent external review. The previous edition remains readable and separately identified.

# R3 v0.3 — Deep development of the third article

Author instruction: develop the third article thoroughly, retaining the established publication and review method. The third additional article is the existing R3/P7; this development remains in that same article and cumulative VNext. Source: v0.2, public commit 8441de42bb5abdadc5db8145b13b0935dfd41fb2. Previous review history above is retained in full.

## What the development adds

Two exact robust design theorems now connect one implementable detector/query policy to every admitted event law, retaining each law's prevalence. The constructive context-switch example proves nominal sensitivity 1→0, robust no-query sensitivity 1/2, and full recovery at expected query budget 2pc with unchanged alert load p. Its attained dual and inverse target cost make the repair independently inspectable. A simultaneous-confidence transfer and finite-polytope reduction connect the models to estimated source evidence. A prospective protocol separates source-context information, future-label leakage and the receiving intervention.

## Review, sources and limitations of the evidence

This development was checked through mathematical proof, exact primal/dual reconstruction, receiving-contract consistency and complete-document editing/readability review by the drafting agent. It does not claim another independent five-agent review; the previous five-perspective record remains its own completed review.

The robust LPs use classical minimax and robust-optimization tools. Huber and Strassen (1973), DOI 10.1214/aos/1176342363, are identified as the primary robust-testing neighbour; publisher access in this review exposed its bibliographic endpoint rather than full text, so no imported theorem depends on that read. Ben-Tal and Nemirovski (2002), DOI 10.1007/s101070100286, §§1–2.1 were read from the authors' full PDF; its robust-counterpart formulation supplies methodological context. The new finite proofs and example are derived in the manuscript. No third-party code, figures or data are imported. Original article/code retain CC BY-SA 4.0 with attribution; external source rights remain their own.

The checker uses exact rational Gaussian elimination and enumerates primal vertices and nonnegative basis dual certificates: 27 robust-detector cases, six robust-query cases, 81 convex-mixture checks and 30 explicit context-switch certificates. It includes unequal prevalences and the single-law reduction to 17/90 sensitivity. All checks passed. These are constructed mathematical results; a marker's actual accuracy and availability remain inputs to establish in an operational comparison.

## Priority and dependencies

The new mathematical statements have expected High impact and Medium risk/effort: they change what the paper proves, so normalization, passive-query timing, source mode validity, whole-policy feasibility, figures, references and reproduction must be reviewed together. Source/navigation updates have Medium impact and Low risk/effort. All belong to the first development batch. The author authorized article development and immediate publication of grounded improvements. No empirical campaign or external journal submission is implied.

## Exact bounded change plan

### R3-D01 — Lead with the complete fixed-law, robust-acquisition and receiving results.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: High; risk: Medium; effort: Medium; priority: First. Benefit: Lead with the complete fixed-law, robust-acquisition and receiving results. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
Systemic warning depends on which distinctions can be observed before a cutoff and which qualified response can use them. We give an exact design contract linking detection, selective information acquisition, false-alert budgets and receiving capacity. For a finite fixed observation interface, the false-positive and alert-load constraints share a posterior ordering: a prefix policy with at most one fractional cell attains the smaller of the two single-budget optima. A finite acquisition programme then selects when to buy an eligible pre-cutoff observation. Its separable dual compares the decision value of refinement with the full priced query cost. A rare-precursor construction shows strict complementarity: each individual signal is uninformative, while their joint observation separates the future event and has an attained acquisition frontier. The original four-cell construction retains its 60% sensitivity at 1% alert load and its exact 2397/3700 false-positive-limited optimum. We derive the complete investment curve and quantify how concentrated response demand can reduce its pooled actionable sensitivity to 38.04%. Sharp calibration requirements, a response manifest and linked predictive/intervention designs make each claim testable. The result directs a concrete change: improve a suboptimal detector, acquire the observation that changes the feasible set, or repair the receiving opportunity.
```

Text after — complete applied replacement:

```text
Systemic warning is a design problem over observations, event laws and qualified response. We give exact finite certificates for deciding whether to improve a detector, acquire information or repair the receiving opportunity. For a fixed observation interface, false-positive and alert-load budgets share a posterior ordering and admit an optimal prefix with at most one fractional cell. Selective acquisition is represented by a pre-cutoff query programme and its separable dual. We then derive a robust programme that guarantees one policy across possible event laws, including unequal prevalences, and an attained dual for robust selective acquisition. A context-switch construction shows the engineering consequence: a nominally perfect policy can fall to zero sensitivity, while the robust no-query optimum is 50%; an eligible context marker restores 100% by querying only 2% of episodes at unchanged 1% alert load. Its complete acquisition frontier and inverse target cost are proved. The original four-cell construction retains 60% sensitivity at 1% load and the exact 2397/3700 false-positive-limited optimum. Complementary signals, confidence-set transfer and a qualified receiving-batch calculation connect the certificates to measurable design choices. Exact reconstruction programs, source-version controls and a prospective comparison make the proposed improvement inspectable from observation production to the later outcome.
```

### R3-D02 — Prove the robust detector and selective-acquisition programmes with attained duals.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: High; risk: Medium; effort: Medium; priority: First. Benefit: Prove the robust detector and selective-acquisition programmes with attained duals. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
Figure 1. Exact sensitivity frontier for the constructed joint law at FPR ≤ 1%. The refined interface sharply exceeds the uninformative coarsening. The second plateau is set by the false-positive ceiling. These are analytic construction values, not measurements from a deployed ecosystem.
```

Text after — complete applied replacement:

```text
Figure 1. Exact sensitivity frontier for the constructed joint law at FPR ≤ 1%. The refined interface sharply exceeds the uninformative coarsening. The second plateau is set by the false-positive ceiling. These are analytic construction values, not measurements from a deployed ecosystem.
4.4 Theorem 3 — One policy for a set of possible event laws
Let ℒ={1,…,m} index admitted joint laws on the same initial observation X and future event F. Law ℓ has masses f_x^ℓ,s_x^ℓ,w_x^ℓ and prevalence π_ℓ=Σ_x f_x^ℓ with 0<π_ℓ<1. The episode definition, observation availability, authority and useful horizon are common across the laws. A policy cannot choose a different a_x merely because the unobserved law is different.
For declared α and b, set A_ℓ=α(1−π_ℓ). The robust attainable sensitivity R_ℒ is the value of the linear programme
maximize r, subject, for every ℓ, to
Σ_x f_x^ℓ a_x≥π_ℓ r,
Σ_x s_x^ℓ a_x≤A_ℓ,
Σ_x w_x^ℓ a_x≤b,     0≤a_x≤1.
The variable r can be free in this LP: the zero policy attains r=0, while the detection inequalities imply r≤1. Thus the optimum is the largest sensitivity guaranteed by a single implementable policy under every admitted law. Different prevalences retain their own denominators.
For λ_ℓ,μ_ℓ,ν_ℓ≥0 satisfying Σ_ℓλ_ℓπ_ℓ=1, put
h_x=Σ_ℓ(λ_ℓf_x^ℓ−μ_ℓs_x^ℓ−ν_ℓw_x^ℓ).
The attained dual is
R_ℒ=min [Σ_ℓ(μ_ℓA_ℓ+ν_ℓb)+Σ_x[h_x]_+].
Proof. Relax each detection inequality with λ_ℓ and each upper resource bound with μ_ℓ,ν_ℓ. The coefficient of free r is 1−Σ_ℓλ_ℓπ_ℓ, so a finite upper bound requires the stated normalization. Maximizing over the alert box gives Σ_x[h_x]_+. The primal is a feasible, bounded finite LP, so strong duality supplies equality and attained primal and dual solutions. □
The normalized failure weights λ_ℓπ_ℓ sum to one; they certify the binding detection alternatives. The resource prices certify the budgets they consume. The residual h_x supplies the corresponding cell rule. It generally has no single-law posterior interpretation because the laws can disagree on which observation carries the risk. The common-prefix result of Section 4.1 remains exact for one fixed law; it is not silently carried across conflicting laws.
A target r_req is robustly feasible exactly when r_req≤R_ℒ. Adding possible laws can only decrease this frontier; admitting a qualified informative observation can increase it. This separates two useful engineering operations: enlarge the uncertainty description when new evidence demands it, and recover the lost decision capacity through an observation or response change.

4.5 Theorem 4 — Robust selective acquisition with an attained certificate
For each law ℓ, let f_xz^ℓ,s_xz^ℓ,w_xz^ℓ describe the same eligible passive query and let κ_x^ℓ≥0 be its complete conditional cost in one common unit. The query finishes before t0 under every admitted operational condition. One shared policy (q_x,u_x,v_xz) is chosen with exactly the chronology and branch constraints of Section 4.3.
Define
T_ℓ=Σ_x f_x^ℓu_x+Σ_xz f_xz^ℓv_xz,
S_ℓ=Σ_x s_x^ℓu_x+Σ_xz s_xz^ℓv_xz,
L_ℓ=Σ_x w_x^ℓu_x+Σ_xz w_xz^ℓv_xz,
C_ℓ=Σ_x w_x^ℓκ_x^ℓq_x.
Maximize r subject to T_ℓ≥π_ℓr, S_ℓ≤A_ℓ, L_ℓ≤b and C_ℓ≤B_obs for every ℓ, with 0≤q_x≤1, 0≤u_x≤1−q_x and 0≤v_xz≤q_x. This is an exact finite LP, including when the prevalences differ. Acquisition is paid in every queried episode.
For nonnegative λ,μ,ν,ξ with Σ_ℓλ_ℓπ_ℓ=1, put
h_xz=Σ_ℓ(λ_ℓf_xz^ℓ−μ_ℓs_xz^ℓ−ν_ℓw_xz^ℓ),
h_x=Σ_zh_xz,     d_x=Σ_ℓξ_ℓw_x^ℓκ_x^ℓ.
Its attained dual is
min [Σ_ℓ(μ_ℓA_ℓ+ν_ℓb+ξ_ℓB_obs)+Σ_x max{[h_x]_+, Σ_z[h_xz]_+−d_x}].
Proof. The detection normalization eliminates free r exactly as in Theorem 3. After relaxing all model-specific budgets, the remaining maximum for each x and fixed q_x is
(1−q_x)[h_x]_+ +q_xΣ_z[h_xz]_+−d_xq_x.
Maximizing this affine expression over q_x∈[0,1] gives the displayed block. Finite LP strong duality establishes equality and attainment. The same branch implementation as Section 4.3 constructs a physical randomized policy. □
The robust refinement gain g_x=Σ_z[h_xz]_+−[h_x]_+ prices a measurement against every binding alternative at once. Strict g_x>d_x selects the query; strict g_x<d_x omits it; equality permits the mixing required by the primal budgets. Thus uncertainty about the event law changes the value assigned to information without giving the policy advance access to the actual law.
For fixed law set and costs, the frontier is nondecreasing and concave in the common expected acquisition allowance B_obs: mixing two admissible policies mixes their detection and resource bounds under every law. The least acquisition budget for a required robust sensitivity follows from the same LP by fixing r=r_req and minimizing B_obs. This produces an investment decision with a feasibility certificate, not an informal recommendation to collect more data.
```

### R3-D03 — Derive the exact context-switch recovery and inverse investment decision.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: High; risk: Medium; effort: Medium; priority: First. Benefit: Derive the exact context-switch recovery and inverse investment decision. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
Each A alert has future failure probability 0.6. A response choice made without the hidden future labels therefore gives about 0.380381 expected qualified true detections per batch, against one expected target failure. Across these batches the pooled actionable sensitivity is about 38.04%, below the statistical 60%. Three interchangeable slots reduce overflow to about 1.84%; qualification restrictions require the full matching graph of R2. This calculation changes the receiving opportunity while preserving the forecasting law. It measures completed qualified warnings, not prevented failures.
```

Text after — complete applied replacement:

```text
Each A alert has future failure probability 0.6. A response choice made without the hidden future labels therefore gives about 0.380381 expected qualified true detections per batch, against one expected target failure. Across these batches the pooled actionable sensitivity is about 38.04%, below the statistical 60%. Three interchangeable slots reduce overflow to about 1.84%; qualification restrictions require the full matching graph of R2. This calculation changes the receiving opportunity while preserving the forecasting law. It measures completed qualified warnings, not prevented failures.
6.6 A nominally perfect detector can fail completely after a context switch
Consider three initial cells A,B,C with probabilities p,p,1−2p, where 0<p<1/2. Two possible episode-local source modes have the same initial observation distribution. In mode 1, the future event is F=1 exactly for cell A; in mode 2, exactly for B. Therefore each mode has prevalence p. The cells and current source mode exist before the cutoff; the target consequence is realized after it.
Take an expected alert budget b=p and a false-positive ceiling α≥p/[2(1−p)]. A detector designed for mode 1 alerts on every A episode. Its sensitivity is 1 in mode 1 and 0 in mode 2. Passing the original detector test therefore does not establish a useful warning after the dependency interpretation changes.
One frozen policy that covers both modes has sensitivity at most 1/2: if its alert probabilities on A and B are a_A,a_B, then r≤min(a_A,a_B), while the load constraint gives a_A+a_B≤1. The choice a_A=a_B=1/2 attains the bound. Its false-positive mass in either mode is p/2 and its alert load is p.
At p=0.01 and α=0.01, the strongest robust no-query detector therefore has 50% sensitivity with 1% alert load. This is the exact reference to improve. Merely choosing the nominal detector for the other mode exchanges which mode receives zero warning.

6.7 Qualified context information restores full sensitivity at a calculable cost
Now admit an episode-specific query that reveals the current source mode before t0 at complete cost c>0. The mode is a pre-cutoff configuration fact, not a future outcome label. Its source, version, authority, validity and timely return are part of the query contract. The mode may change between episodes; a free valid cached answer, if available, would instead belong in the common initial X and define a different instance.
Querying C cannot improve the warning because it is safe under both modes. An optimal symmetric policy queries each A or B episode with probability q. If queried, it alerts exactly when the returned mode makes that cell a future failure. If not queried, it alerts with probability 1/2. In the joint-probability notation, q_A=q_B=q, u_A=u_B=(1−q)/2 and the matching queried branches have v=q.
The resulting worst-mode sensitivity, load, false-positive mass and expected acquisition cost are
r=(1+q)/2,     L=p,     S=p(1−q)/2,     C=2pcq.
Consequently the exact robust recovery frontier for b=p and α≥p/[2(1−p)] is
R_acq(B_obs)=min{1, 1/2+B_obs/(4pc)}.
For a required target r_req∈[1/2,1], the least expected query budget is
B_min(r_req)=4pc(r_req−1/2).
Proof of the upper bound. Remove alerts in always-safe C and in queried branches known to be safe; this preserves detections and only reduces resource use. Write U=u_A+u_B and V=v_A+v_B for the remaining policy, without imposing symmetry. The two mode-specific load inequalities imply U+v_A≤1 and U+v_B≤1, hence 2U+V≤2. The two sensitivity inequalities give 2r≤U+V. Thus r≤1/2+V/4. The branch and acquisition constraints give V≤q_A+q_B≤B_obs/(pc). Together with r≤1 this proves the bound. The symmetric policy above attains it for q=min{1,B_obs/(2pc)}. □
An equal-valued Theorem 4 dual makes the certificate independently inspectable. In the unsaturated range choose λ₁=λ₂=1/(2p), μ₁=μ₂=0, ν₁=ν₂=1/(4p), ξ₁=1/(4pc), ξ₂=0. Each A/B block has refined residuals +1/4 and −1/4, zero coarse residual and priced query cost 1/4. Its block contribution is zero. The dual value is therefore 1/2+B_obs/(4pc), exactly the policy value. In the saturated range, keeping λ₁=λ₂=1/(2p) and setting the resource prices to zero gives dual value 1.
For p=0.01 and c=1, spending 0.01 query-cost units per episode raises the guaranteed sensitivity from 50% to 75%; 0.016 reaches 90%; 0.02 restores 100%. Full recovery queries only the 2% A/B episodes and retains the original 1% alert load. A source contract that narrows the possible context modes therefore has a direct, quantified warning value.
This is a constructed recoverability result. In an implementation, an imperfect or uncertain context marker belongs in the joint-law set with its actual error and availability conditions; Theorem 4 then computes its value. Its claimed reliability is an input to establish, not an outcome inferred from the ideal example.

Figure 2. Exact robust acquisition frontier for the context-switch construction, p=0.01 and c=1. The same 1% alert-load budget supports 50% guaranteed sensitivity without the marker, 75% at expected query cost 0.01 and 100% at 0.02. The full-recovery policy queries only the two potentially failure-bearing cells. The line and points are analytic construction values.
```

### R3-D04 — Keep illustration numbering in reading order after adding the robust frontier.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Keep illustration numbering in reading order after adding the robust frontier. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
Figure 2. A warning is qualified against the receiving opportunity: evidence arrives before the cutoff; the alert, qualified dispatch and completed response must precede the last effective intervention time. Outcome labels are available only to the later scorer.
```

Text after — complete applied replacement:

```text
Figure 3. A warning is qualified against the receiving opportunity: evidence arrives before the cutoff; the alert, qualified dispatch and completed response must precede the last effective intervention time. Outcome labels are available only to the later scorer.
```

### R3-D05 — Connect selected policies to simultaneous law-confidence sets and finite vertices.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: High; risk: Medium; effort: Medium; priority: First. Benefit: Connect selected policies to simultaneous law-confidence sets and finite vertices. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
These calculations make rare-event feasibility a research design parameter. A short demonstration can test timestamp integrity, interface behavior and reproducibility. It may have too few failures to resolve an operational sensitivity target. The experiment should state that distinction before sampling rather than turn a low event count into a broad performance claim.
```

Text after — complete applied replacement:

```text
These calculations make rare-event feasibility a research design parameter. A short demonstration can test timestamp integrity, interface behavior and reproducibility. It may have too few failures to resolve an operational sensitivity target. The experiment should state that distinction before sampling rather than turn a low event count into a broad performance claim.
8.3 From a confidence set to a selected robust policy
The law-set guarantee can be connected to estimated evidence without treating an estimated law as exact. Let D be a training/calibration record and let ℙ(D) be a simultaneous confidence set for the joint law, with P{P_true∈ℙ(D)}≥1−δ under the declared sampling assumptions. Suppose the selected warning/acquisition policy satisfies its sensitivity and resource constraints for every law in ℙ(D). Then, with the same confidence 1−δ, those population constraints hold for P_true. Policy selection using D does not require an additional policy-count adjustment here: the simultaneous event covers all laws used by the robust optimization.
This statement concerns the population operating characteristics under the law inside that set; the episode-level response queue and future individual outcomes still have their own contracts. It does not certify an unmodelled later shift.
For a finite observation alphabet, a concrete construction bounds each of d joint outcome cells using n independent scored episodes. With ε=sqrt(log(2d/δ)/(2n)), Hoeffding and a union bound simultaneously give |p_j−p̂_j|≤ε for all d cells with confidence at least 1−δ. Intersect these intervals with nonnegativity and Σ_jp_j=1. Any further prevalence bounds or structural restrictions must have their own simultaneous evidence coverage, or the confidence statement must include their failure allowance.
For fixed query costs, every detection, false-positive and load inequality of Theorems 3 and 4 is affine in the joint-law entries when the candidate policy and r are fixed. Thus, for a bounded polytope of joint laws with prevalences bounded away from zero and one, checking all its vertices is necessary and sufficient for every law in the polytope. Proof: an affine inequality valid at every vertex is valid at every convex combination; necessity follows because each vertex is a law in the set. This preserves the π_ℓr denominator term exactly.
A full-data confidence set can therefore be coupled to the finite law-set programme. Vertex enumeration can be large; the result gives an exact formulation, not a promise of inexpensive enumeration. Query costs that are jointly uncertain with the law need a corresponding valid finite representation of their resource coefficients.
The data contract matters. If Z is measured only after an adaptively selected query, the complete (X,Z,F) table is not automatically an iid full-data sample. Use a qualified fully observed calibration sample, a randomized exploration design with an appropriate estimation argument, or a separately justified confidence procedure. The robust optimization consumes that evidence; it does not repair selection bias in its production.
```

### R3-D06 — Specify a decisive nominal, robust and qualified-query comparison.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: High; risk: Low; effort: Low; priority: First. Benefit: Specify a decisive nominal, robust and qualified-query comparison. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
A declared minimum gain Δ supports an informative decision. A selection-valid lower confidence bound above Δ establishes that gain for the tested contract; an upper bound below Δ rules out a gain of that size under those conditions. An interval crossing Δ leaves the target unresolved and identifies the additional event count needed. This makes an inconclusive trial useful without treating it as success.
```

Text after — complete applied replacement:

```text
A declared minimum gain Δ supports an informative decision. A selection-valid lower confidence bound above Δ establishes that gain for the tested contract; an upper bound below Δ rules out a gain of that size under those conditions. An interval crossing Δ leaves the target unresolved and identifies the additional event count needed. This makes an inconclusive trial useful without treating it as success.
10.1 A decisive context-and-acquisition comparison
Add the context-switch construction as a reproducible engineering fixture and, where real data support it, a prospective source-version contrast. Freeze the admitted modes, the initial evidence, query eligibility, error model, cutoff, complete query cost, false-positive ceiling and receiving budget before scoring. Publish the nominal policy, the strongest robust no-query policy, the selective-query policy and the fully informed reference.
The model predicts different signatures. A nominal fixed-mode policy can score perfectly in one mode and miss the other. The robust no-query comparator covers both at its calculated lower level. A qualified current-mode query should move the acquisition frontier toward the fully informed reference at the predicted cost. Delaying that same query until after t0 must remove its prospective value; changing an irrelevant source field should not produce the recovery.
Preserve the randomized query draw, the pre-query information set, source/return timestamps, charged cost, alert decision, qualified response and later scorer label for every episode. An audit can then distinguish genuine pre-cutoff context recovery from future-label leakage, nominal-mode overfitting or an uncharged cached-information advantage. Report mode-specific sensitivity and budgets as well as the pooled score: averaging can conceal the very failure the experiment is designed to reveal.
A real application may use a dependency version, an authority state or a current capacity configuration as the queried fact. Those are candidate mechanisms to qualify in the receiving operation; the paper does not substitute their names for a measured signal. The preventive intervention comparison remains separate from this predictive and acquisition test.
```

### R3-D07 — Situate the strengthened result against primary robust-testing and optimization sources.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: High; risk: Low; effort: Low; priority: First. Benefit: Situate the strengthened result against primary robust-testing and optimization sources. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
Neyman–Pearson testing and linear programming supply the exact classical detector and certificate. Blackwell's comparison of experiments explains refinement. Howard's information-value theory supplies a foundation for complementary measurements; controlled sensing, including Nitinawarat, Atia and Veeravalli, studies choosing observations for testing. Rare-event alarm trade-offs also have a substantial history, including Molchan's treatment of missed events and time under alarm. R3's finite contract joins eligible acquisition, calibrated alert budgets and an authorized receiving opportunity. It identifies a target that processing alone cannot meet, the measurement that can restore feasibility and the capacity needed to use the resulting warning.
```

Text after — complete applied replacement:

```text
Neyman–Pearson testing and linear programming supply the exact classical detector and certificate. Blackwell's comparison of experiments explains refinement. Howard's information-value theory supplies a foundation for complementary measurements; controlled sensing, including Nitinawarat, Atia and Veeravalli, studies choosing observations for testing. Rare-event alarm trade-offs also have a substantial history, including Molchan's treatment of missed events and time under alarm. R3's finite contract joins eligible acquisition, calibrated alert budgets and an authorized receiving opportunity. It identifies a target that processing alone cannot meet, the measurement that can restore feasibility and the capacity needed to use the resulting warning.
Robust hypothesis testing and robust optimization provide established methods for protecting a decision against an admitted set of possible laws. Huber and Strassen's minimax-testing work and Ben-Tal and Nemirovski's robust-optimization methodology are the relevant neighbours. Theorems 3 and 4 give direct finite proofs for this paper's joint detection, selective-acquisition and response contract. The context-switch example identifies the specific architectural repair and its exact cost; it does not depend on attributing classical minimax or duality tools to this article.
```

### R3-D08 — Publish a reconstruction for every added model and certificate.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: High; risk: Low; effort: Low; priority: First. Benefit: Publish a reconstruction for every added model and certificate. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
The v0.2 companion verifier adds 75 exact base-interface LP cases, checking the common prefix and minimum-of-two formula; 82 acquisition LP cases with independently enumerated primal and dual vertices; 27 two-context dual-decomposition checks; 34 checks of the complete original investment curve; and 25 rare-precursor budget cases. It reconstructs the mixed-cell certificate 17/360 and the iid batch counts with rational arithmetic. The report has no failed check.
```

Text after — complete applied replacement:

```text
The v0.2 companion verifier adds 75 exact base-interface LP cases, checking the common prefix and minimum-of-two formula; 82 acquisition LP cases with independently enumerated primal and dual vertices; 27 two-context dual-decomposition checks; 34 checks of the complete original investment curve; and 25 rare-precursor budget cases. It reconstructs the mixed-cell certificate 17/360 and the iid batch counts with rational arithmetic. The report has no failed check.
The v0.3 robust verifier independently enumerates primal vertices and nonnegative basis dual certificates for 27 robust-detector and six robust-query cases, including unequal prevalences and the single-law reduction to 17/90 sensitivity. It checks 81 convex-mixture law constraints and 30 explicit context-switch primal/dual certificates across three prevalences, two query costs and five query mixtures. The report reconstructs the complete five-point recovery curve and its inverse target costs. All checks pass. The general theorems are supported by the proofs above, separately from these finite checks.
```

### R3-D09 — Close on the complete constructive design sequence.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: High; risk: Low; effort: Low; priority: First. Benefit: Close on the complete constructive design sequence. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
The contract supplies a complete sequence of design decisions. Solve the fixed-interface detector by its common posterior prefix; compare a target with its exact frontier; select eligible pre-cutoff acquisition using its primal and dual value; then reserve and test the qualified receiving opportunity. Complementary observations can restore a target that every isolated sensor leaves impossible. Capacity concentration can consume much of a valid forecasting gain. The resulting certificates identify which change can improve the system and what evidence must establish its effect.
```

Text after — complete applied replacement:

```text
The contract supplies a complete sequence of design decisions. Solve the fixed-interface detector; preserve materially possible event laws and compare the required sensitivity with the robust attainable set; price eligible pre-cutoff acquisition with a matching primal and dual certificate; then reserve and test the qualified receiving opportunity. Theorems 3 and 4 keep one actual policy across uncertain laws rather than granting it the unobserved context. The constructed context repair raises a 50% robust warning to 100% at a precise acquisition cost while preserving the original alert budget. Complementary measurements and receiving repair address separate constraints. Together the results explain which change can improve the system, what it costs and what evidence can establish its effect.
```

### R3-D10 — Make the proved scope consistent with the new robust theorems.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: High; risk: Low; effort: Low; priority: First. Benefit: Make the proved scope consistent with the new robust theorems. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
A joint-law uncertainty set can extend the exact reference problem by requiring the budgets for every law in that set, or by reporting a set of attainable frontiers. With a finite law set, worst-case resource constraints remain linear for a fixed policy; max–min sensitivity requires care because prevalence can differ. This manuscript proves and checks the fixed-law frontier. Estimation and shift assumptions remain explicit in the calibration and prospective designs.
```

Text after — complete applied replacement:

```text
Sections 4.1–4.3 prove the fixed-law detector and query frontiers. Sections 4.4–4.5 prove the finite law-set robust sensitivity and selective-query programmes, retaining each law's prevalence in its detection constraint. Section 8.3 proves the finite-vertex reduction for joint-law polytopes with fixed query costs and gives a simultaneous-confidence transfer. All compared policies use the same available evidence and passive query contract. A law outside the admitted set, an unqualified marker or a query that changes the future event belongs to a different contract and triggers reassessment of the relevant result.
```

### R3-D11 — Reconcile the edition in the source appendix.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Reconcile the edition in the source appendix. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
Repository context: dakleyer/structural-awareness-contributions, source cutoff 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. Public companion preprints are linked in PUBLICATIONS.md in the same directory. The manuscript is English, v0.2; the preceding four principal papers and UC21 supplement retain their Spanish editions. Publication is a research release for review.
```

Text after — complete applied replacement:

```text
Repository context: dakleyer/structural-awareness-contributions, source cutoff 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. Public companion preprints are linked in PUBLICATIONS.md in the same directory. The manuscript is English, v0.3; the preceding four principal papers and UC21 supplement retain their Spanish editions. Publication is a research release for review.
```

### R3-D12 — Identify the two primary methodological neighbours.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Identify the two primary methodological neighbours. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
[13] G. M. Molchan. “Strategies in Strong Earthquake Prediction.” Physics of the Earth and Planetary Interiors 61, nos. 1–2 (1990): 84–98. https://doi.org/10.1016/0031-9201(90)90097-H
```

Text after — complete applied replacement:

```text
[13] G. M. Molchan. “Strategies in Strong Earthquake Prediction.” Physics of the Earth and Planetary Interiors 61, nos. 1–2 (1990): 84–98. https://doi.org/10.1016/0031-9201(90)90097-H
[14] Peter J. Huber and Volker Strassen. “Minimax Tests and the Neyman-Pearson Lemma for Capacities.” The Annals of Statistics 1, no. 2 (1973): 251–263. https://doi.org/10.1214/aos/1176342363
[15] Aharon Ben-Tal and Arkadi Nemirovski. “Robust optimization – methodology and applications.” Mathematical Programming, Series B 92 (2002): 453–480. https://doi.org/10.1007/s101070100286
```

### R3-D13 — Identify the current complete edition.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Identify the current complete edition. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
Public preprint v0.2, 6 December 2026
```

Text after — complete applied replacement:

```text
Public preprint v0.3, 6 December 2026
```

### R3-D14 — Preserve the full provenance and identify the new development.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Preserve the full provenance and identify the new development. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
Original article and reproduction material: CC BY-SA 4.0, with source attribution retained. Original contribution QEA-C-P7-PUBLIC01, QEA-T068. Strengthened edition: QEA-C-R3-STRENGTH02, QEA-T070. Author: Iván Abril Palma. Draft assistance: AGENT-IVAN-CODEX-QEA-R2R3-STRENGTH-20261205. 6 December 2026. Predecessor v0.1: https://docs.google.com/document/d/1moSVXNbGUyVF0dtycX5M8dN1f_2b0WZMdKFrVTRm_cE/edit . Review and applied pairs accompany the public edition.
```

Text after — complete applied replacement:

```text
Original article and reproduction material: CC BY-SA 4.0, with source attribution retained. Original contribution QEA-C-P7-PUBLIC01, QEA-T068. Strengthened edition: QEA-C-R3-STRENGTH02, QEA-T070. Author: Iván Abril Palma. Draft assistance: AGENT-IVAN-CODEX-QEA-R2R3-STRENGTH-20261205. 6 December 2026. Predecessor v0.1: https://docs.google.com/document/d/1moSVXNbGUyVF0dtycX5M8dN1f_2b0WZMdKFrVTRm_cE/edit . Review and applied pairs accompany the public edition.
Deep development v0.3: QEA-C-R3-DEEP03, QEA-T071; AGENT-IVAN-CODEX-QEA-R3-DEEP-20261206; Iván Abril Palma; 6 December 2026. Predecessor v0.2 preserved at https://docs.google.com/document/d/1lC7D__HoJIzc6m0kuEhdLlSOLTbMxGLBpo0arnNxHkk/edit . The cumulative R3 VNext records complete old/applied passages for this development; no separate article or review space is introduced.
```

### R3-D15 — Connect the new results directly to their public code and report.

Status: APPLIED in v0.3; exact source match and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Connect the new results directly to their public code and report. Dependencies: proofs, scope, explanation, source references and companion reconstruction are updated in the same edition. Decision: incorporate under the author's instruction to develop and publish the third article.

Text before — complete affected old passage:

```text
Exact strengthening report: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_strengthening_report.json
```

Text after — complete applied replacement:

```text
Exact strengthening report: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_strengthening_report.json
Robust development verifier: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify_r3_robust.py
Exact robust report: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_robust_report.json
```

## Added illustration and source note

Figure insertion: retain the existing 25-cell table and both original image objects. Insert the robust-frontier illustration as Figure 2 at the new empty paragraph before its complete caption in §6.7. Renumber the former response timeline caption from Figure 2 to Figure 3 through pair R3-D04; the underlying original illustration is unchanged. Figure data follow the proved function min(1,1/2+B_obs/0.04) for p=0.01,c=1. The source generator and editable SVG accompany the article.

Source-note insertion: the exact new anchor is “Huber and Strassen's minimax-testing work and Ben-Tal and Nemirovski's robust-optimization methodology are the relevant neighbours.” It retains those words and adds a native footnote identifying both publications and their DOI URLs in full. All ten prior notes remain present.

## v0.3 application receipt

All fifteen exact pairs above are APPLIED in the complete v0.3 edition. The full body matches the v0.2 source plus those substitutions; the neighbor paragraph was extended by a location-based insertion to preserve its existing native citation. All ten prior footnotes and both prior image bytes are unchanged. The new edition has 24 rendered/reviewed pages, the original 25-cell table, three figures and eleven native footnotes. Its one added source note is:

```text
Peter J. Huber and Volker Strassen, “Minimax Tests and the Neyman-Pearson Lemma for Capacities,” The Annals of Statistics 1, no. 2 (1973): 251–263, https://doi.org/10.1214/aos/1176342363 . Aharon Ben-Tal and Arkadi Nemirovski, “Robust optimization – methodology and applications,” Mathematical Programming, Series B 92 (2002): 453–480, https://doi.org/10.1007/s101070100286 .
```

The new source code and exact report are published alongside the article. The predecessor v0.2 remains readable in its original Drive identity and public versioned files. The active cumulative review remains this R3 VNext; no second R3 review stream is opened. No ready editorial change from this development remains pending. Authenticated DOI deposit and external scientific review retain their separate status.

# R3 v0.4 — Strengthening audit of the third article

Author instruction: audit R3 v0.3 to strengthen the article's substance, evidence and explanatory power. Source edition: the complete 24-page v0.3, publication commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. This is the next dated review in the same cumulative R3 VNext; all preceding reviews and applied pairs remain above.

## What holds and what the audit strengthens

The pure-cell obstruction, observation refinement, common-posterior detector and both query LP duals remain supported by their stated finite contracts. The robust models keep one policy across admitted laws, preserve the individual prevalences and use a correct dual normalization. The original two numerical optima, 50%→100% ideal-context recovery, receiving-batch calculation and separation of prediction from prevention remain intact.

The practical gap was between an ideal qualified information service and an implementable evidence/receiving chain. The audit adds three constructive results rather than diluting the existing claims: an exact frontier for timely availability and conditional source error; a posterior-weighted qualified assignment and its value dual; and an unbiased joint-law reconstruction from logged randomized queries, with a simultaneous confidence radius. It also makes the branch-probability semantics explicit.

## Five documented review perspectives

These are five distinct review readings by the drafting agent, not five independent auditors.

1. **Substance and mathematical logic.** Read all four existing theorem statements and proofs, the three propositions, calibration argument and constructed examples. Checked normalizations, shared policy variables, cutoff chronology, posterior ordering, target denominators and dual attainment. The new source-quality frontier is proved by symmetry, an upper bound and an attained dual; receiving weights are conditioned on dispatch-time information and a fixed predictive scoring regime.

2. **Evidence, computation and relationships.** Re-ran the published v0.2 and v0.3 reconstruction programs without failed checks. The new verifier independently compares primal vertices and basis dual certificates for 63 imperfect-service cases, checks twelve target budgets, compares exhaustive assignments with residual-network flow on 256 graph/weight cases over 64 distinct graphs, and enumerates observable query records for 48 joint-cell expectations. It exhibits the queried-only 1/3 versus true 1/2 stratum discrepancy and the zero-propensity identification failure. A negative execution test confirms that optimization disabling assertions is rejected. Counts are finite reconstruction coverage, not operational validation.

3. **Structure, editing and completeness.** The new receiving theorem belongs after the hard-capacity discussion; the imperfect-service theorem follows the ideal construction; logged-query calibration follows its confidence-set counterpart. The ideal figure and both prior figures are retained; the response-timeline caption is renumbered only to keep reading order. Abstract, conclusion, notation, references, protocol, version and reproduction routes are reconciled with the stronger claims. Final native/export checks verify these changes as one bounded edition.

4. **Human comprehension and engineering decisions.** The reader can now decide what source quality a target needs, when additional query spending reaches a plateau, which alert should receive a scarce qualified slot and how a selected query log recovers the intended population. A 90%-timely, 5%-error marker supports 90.5% sensitivity and requires 8/405 query-cost units per episode for a 90% target. With 10% error the same timely rate plateaus at 86%. One slot allocated to 0.9 rather than 0.1 conditional risk produces nine times as many expected completed true warnings under the modeled service contract; it is not presented as a measured prevention effect.

5. **Primary methodological neighbours.** Read Kuhn's original 1955 assignment paper, especially the simple/general assignment and dual-value argument, from the university-hosted full paper; checked its Wiley record and DOI 10.1002/nav.3800020109. Read the arbitrary-inclusion-probability setup and unbiased-estimation development of Horvitz and Thompson's 1952 paper from the California Air Resources Board-hosted original, and checked its publisher metadata, DOI 10.1080/01621459.1952.10483446. Weighted assignment and inverse-inclusion-probability estimation are established tools. The paper's contribution is their precise integration with qualified response and a prospective query contract; the new finite proofs are given directly. No external code, data or figures are imported.

## Cross-reading and R2 reception

R2's unit-slot coverage theorem and cost-repair construction remain unchanged. R3 now distinguishes a complete eligible assignment from the value-directed choice when several alerts compete for incomplete capacity. It adds weights for a declared fixed predictive scoring regime and verifies the selected service through the same receiving contract. This relation is recorded in R2's existing VNext as well. R2's article body, figures, results and version are unchanged.

Query availability γ and error e remain separate probabilities. A log records attempted queries, on-time usable answers, unavailable/late returns and errors conditional on timely answers. The joint-law model represents asymmetry or different mechanisms; pooled averages do not establish the common-channel family. Randomized calibration uses frozen recorded propensities. Receiving selection uses batch information that excludes future scorer labels. These conditions define a testable comparison rather than an unearned field claim.

## Priority, risk and decision

The source-quality, weighted-receiving and logged-calibration additions have expected High impact and Medium risk/effort: their proofs, timing/conditioning assumptions, examples, notation and empirical records must remain consistent. Exposition and navigation changes have Low risk with concrete source/target checks. All are in the first strengthening batch. Iván authorized strengthening, incorporating and publishing grounded article improvements. External empirical tests, journal submission and DOI deposit remain their own tasks.

## Exact bounded change plan

### R3-F01 — Make the strengthened source-quality, calibration and receiving results visible in the abstract.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: High; risk: Medium; effort: Medium; priority: First. Benefit: Make the strengthened source-quality, calibration and receiving results visible in the abstract. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
Systemic warning is a design problem over observations, event laws and qualified response. We give exact finite certificates for deciding whether to improve a detector, acquire information or repair the receiving opportunity. For a fixed observation interface, false-positive and alert-load budgets share a posterior ordering and admit an optimal prefix with at most one fractional cell. Selective acquisition is represented by a pre-cutoff query programme and its separable dual. We then derive a robust programme that guarantees one policy across possible event laws, including unequal prevalences, and an attained dual for robust selective acquisition. A context-switch construction shows the engineering consequence: a nominally perfect policy can fall to zero sensitivity, while the robust no-query optimum is 50%; an eligible context marker restores 100% by querying only 2% of episodes at unchanged 1% alert load. Its complete acquisition frontier and inverse target cost are proved. The original four-cell construction retains 60% sensitivity at 1% load and the exact 2397/3700 false-positive-limited optimum. Complementary signals, confidence-set transfer and a qualified receiving-batch calculation connect the certificates to measurable design choices. Exact reconstruction programs, source-version controls and a prospective comparison make the proposed improvement inspectable from observation production to the later outcome.
```

Text after — complete applied replacement:

```text
Prospective systemic warning depends on the information available before a cutoff and the qualified response that can use it. We give exact finite certificates linking detection, selective acquisition, uncertainty about the event law and receiving capacity. A fixed interface admits a posterior-prefix optimum; finite law sets admit robust detector and query programmes with attained duals. A context-switch construction takes a nominally perfect policy to zero sensitivity, while a robust no-query policy guarantees 50%. Eligible context information restores 100% by querying 2% of episodes at unchanged 1% alert load. We strengthen that recovery to a source that can be wrong or unavailable: its exact frontier depends on timely availability and conditional error, yielding a minimum query budget for each attainable target. A qualified weighted-assignment certificate directs scarce response to expected true warnings without assuming independent future events. Logged randomized-query propensities reconstruct the joint calibration law with an explicit simultaneous bound. The original 60% and 2397/3700 fixed-law examples remain intact. Complete proofs, source-attributed methodological neighbours, exact reconstruction programs and a prospective comparison connect each result to a measurable engineering decision: improve the detector, qualify the information service, select the receiving assignment and verify the delivered effect.
```

### R3-F02 — Make the branch probabilities explicit so the implementation and LP use the same quantities.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: High; risk: Low; effort: Low; priority: First. Benefit: Make the branch probabilities explicit so the implementation and LP use the same quantities. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
Let q_x be the query probability chosen from X before observing Z; let u_x be the conditional probability of no query followed by an alert; and let v_xz be the conditional probability of a query followed by an alert after Z. The exact programme maximizes
```

Text after — complete applied replacement:

```text
Let q_x=Pr(query|X=x), chosen before observing Z. Let u_x=Pr(no query and alert|X=x), and let v_xz=Pr(query and alert|X=x,Z=z). Thus u and v are joint branch-and-alert probabilities; they are not alert probabilities conditional on having entered that branch. The passive randomized-query contract makes the query draw independent of (Z,F) conditional on X. The exact programme maximizes
```

### R3-F03 — Connect the observation frontier to value-aware qualified dispatch with a primal/dual certificate.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: High; risk: Medium; effort: Medium; priority: First. Benefit: Connect the observation frontier to value-aware qualified dispatch with a primal/dual certificate. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
A useful engineering acceptance criterion therefore reports statistical detection, alert concentration and qualified completion before the consequence. If the receiver changes, the eligibility graph and response deadline must be requalified. A warning interface preserved byte-for-byte can still lose operational value after that change.
```

Text after — complete applied replacement:

```text
A useful engineering acceptance criterion therefore reports statistical detection, alert concentration and qualified completion before the consequence. If the receiver changes, the eligibility graph and response deadline must be requalified. A warning interface preserved byte-for-byte can still lose operational value after that change.
5.1 Theorem 5 — Allocate qualified response to the warning value
Work under the fixed predictive scoring regime: F_i denotes its future event. Condition on all recorded batch information D_batch available to the dispatcher before the useful response deadline. For alert i, let p_i=P(F_i=1|D_batch). Build the batch's eligible unit-slot graph E from that same information, excluding future scoring labels: an edge (i,s) certifies that slot s can complete the required response for alert i under the same version, authority and useful-time contract. Each alert can use one slot and each slot can serve one alert. In this unit-service model, using a reserved qualified slot completes the specified service; execution assurance is checked against that contract.
For a matching M, the conditional expected number of completed true warnings is
E[Σ_{i served by M}F_i | D_batch]=Σ_{i served by M}p_i.
The optimal qualified dispatch therefore solves the integral assignment programme
maximize Σ_{(i,s)∈E}p_i y_is,
subject to Σ_s y_is≤1 for every i, Σ_i y_is≤1 for every s, y_is≥0.
An equal-valued dual is
minimize Σ_i u_i+Σ_s v_s,
subject to u_i+v_s≥p_i on every eligible edge, u_i,v_s≥0.
Proof. Conditional linearity of expectation gives the objective; independence of the future events is unnecessary. The bipartite matching polytope has integral vertices, so an optimum is a physical assignment. Linear-programming duality supplies the displayed value certificate. Randomized dispatch is a mixture of feasible assignments and cannot exceed their maximum. □
This uses classical weighted-assignment theory, including Kuhn's Hungarian method. The engineering addition is the score and its conditioning: useful completion under a qualified receiving contract, with posterior information available to that dispatcher. A marginal score from an earlier context cannot automatically replace p_i.
One shared slot and two alerts with conditional failure probabilities 0.9 and 0.1 make the distinction concrete. Both choices complete one alert. Selecting the first yields 0.9 expected completed true warnings; selecting the second yields 0.1. Maximum served count alone does not choose between them. The 100-episode calculation in Section 6.5 remains unchanged because all its eligible A alerts have the same conditional score 0.6.
The scored objective here is true warnings completed under that fixed scoring and unit-service model. A prevention-benefit objective instead needs the separately established intervention effects of Section 7. A batch that changes after assignment is assessed with its updated information, eligibility and remaining useful time.
```

### R3-F04 — Prove the exact query frontier when the information service can err or miss its useful return.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: High; risk: Medium; effort: Medium; priority: First. Benefit: Prove the exact query frontier when the information service can err or miss its useful return. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
Figure 2. Exact robust acquisition frontier for the context-switch construction, p=0.01 and c=1. The same 1% alert-load budget supports 50% guaranteed sensitivity without the marker, 75% at expected query cost 0.01 and 100% at 0.02. The full-recovery policy queries only the two potentially failure-bearing cells. The line and points are analytic construction values.
```

Text after — complete applied replacement:

```text
Figure 2. Exact robust acquisition frontier for the context-switch construction, p=0.01 and c=1. The same 1% alert-load budget supports 50% guaranteed sensitivity without the marker, 75% at expected query cost 0.01 and 100% at 0.02. The full-recovery policy queries only the two potentially failure-bearing cells. The line and points are analytic construction values.
6.8 Theorem 6 — Recovery from an imperfect or late context service
Retain the two-mode construction and b=p. An admitted query resolves by t0 either to a usable mode indication or to an explicit unavailable symbol ⊥. Let γ∈[0,1] be the usable-before-cutoff probability. Conditional on a usable answer, let e∈[0,1/2] be its symmetric mode-error probability. The same channel applies to both modes and A/B cells. A late answer is recorded as ⊥ and is not used in the forecast. Every attempted query incurs the complete charge c, including an unavailable return.
For α≥p/[2(1−p)], the exact robust sensitivity is
R_quality(B_obs)=1/2+γ(1/2−e) min{1,B_obs/(2pc)}.
Thus the useful information quantity for this family is γ(1−2e). It combines timely availability and conditional accuracy while retaining their separate measurements.
An attaining policy sets q=min{1,B_obs/(2pc)} and queries each A/B episode with probability q. It alerts when a usable mode indication identifies that cell as failure-bearing; it alerts with probability 1/2 when it does not query or receives ⊥. The policy has
r=1/2+γ(1/2−e)q,     L=p,
S=p[1/2−γ(1/2−e)q],     C=2pcq.
The false-positive ceiling is satisfied because S≤p/2. Ideal availability and accuracy, γ=1,e=0, recover Section 6.7 exactly; γ=0 or e=1/2 gives no gain over the robust no-query reference in this family.
Proof of optimality. Swapping the A/B cells, the two modes and the two resolved marker labels preserves the problem. Mixing any feasible policy with its swapped version preserves its guaranteed sensitivity and budgets and yields a symmetric policy. Alerts and queries in always-safe C can be removed. In the remaining policy, write q for the common query probability, u for the no-query-and-alert probability, v_+,v_- for queried alert probabilities after matching/opposite resolved labels, and v_⊥ for the unavailable branch. Put U=u+(1−γ)v_⊥. Then
r=U+γ[(1−e)v_+ +e v_-],
L/p=2U+γ(v_+ +v_-)≤1,
0≤v_+,v_-≤q,     2pcq≤B_obs,     q≤1.
Consequently
r=L/(2p)+γ(1/2−e)(v_+−v_-)≤1/2+γ(1/2−e)q.
The stated policy attains that upper bound at the largest permitted q. □
Theorem 4 also supplies an attained dual. Keep λ₁=λ₂=1/(2p), μ₁=μ₂=0 and ν₁=ν₂=1/(4p). Each A/B block has resolved residuals ±γ(1−2e)/4 and unavailable residual zero. For B_obs≤2pc, use ξ₁=γ(1−2e)/(4pc), ξ₂=0; each block's refinement gain equals its priced query cost, giving the first linear segment. For B_obs≥2pc, take ξ₁=ξ₂=0; the two positive block values give the plateau 1/2+γ(1/2−e).
For a target r_req>1/2, write G=γ(1/2−e). The target is attainable exactly when G>0 and r_req≤1/2+G; its least expected query budget is
B_min=2pc(r_req−1/2)/G.
At p=0.01,c=1, a service with γ=0.9 and e=0.05 supports a maximum sensitivity of 90.5%; reaching 90% costs 8/405≈0.019753 query units per episode. With the same 90% timely availability but e=0.1, the exact plateau is 86%. This identifies the source-quality improvement needed for a 90% target, rather than spending on queries beyond their attainable plateau.
The formula also gives a tight robust service guarantee when the admitted family is the full rectangle γ∈[γ_min,1], e∈[0,e_max] with e_max≤1/2 and fixed c. The same policy attains the worst endpoint γ_min,e_max; that endpoint supplies the matching upper bound. Availability and error must use this declared channel and conditioning; a different failure mechanism is represented through the general joint-law programme.

Figure 3. Exact acquisition frontiers with imperfect context service. All curves use p=0.01,c=1 and retain the same 1% alert-load budget. Ideal service reaches 100%; γ=0.9,e=0.1 plateaus at 86%; γ=0.6,e=0.2 plateaus at 68%. The 90% target intersects only the ideal curve among these profiles. Values are analytic constructions.
```

### R3-F05 — Preserve illustration order while retaining every original image.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Preserve illustration order while retaining every original image. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
Figure 3. A warning is qualified against the receiving opportunity: evidence arrives before the cutoff; the alert, qualified dispatch and completed response must precede the last effective intervention time. Outcome labels are available only to the later scorer.
```

Text after — complete applied replacement:

```text
Figure 4. A warning is qualified against the receiving opportunity: evidence arrives before the cutoff; the alert, qualified dispatch and completed response must precede the last effective intervention time. Outcome labels are available only to the later scorer.
```

### R3-F06 — Supply the logged-query reconstruction and confidence argument that the prospective calibration needs.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: High; risk: Medium; effort: Medium; priority: First. Benefit: Supply the logged-query reconstruction and confidence argument that the prospective calibration needs. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
The data contract matters. If Z is measured only after an adaptively selected query, the complete (X,Z,F) table is not automatically an iid full-data sample. Use a qualified fully observed calibration sample, a randomized exploration design with an appropriate estimation argument, or a separately justified confidence procedure. The robust optimization consumes that evidence; it does not repair selection bias in its production.
```

Text after — complete applied replacement:

```text
The data contract matters. If Z is measured only after an adaptively selected query, the complete (X,Z,F) table is not automatically an iid full-data sample. Use a qualified fully observed calibration sample, a randomized exploration design with an appropriate estimation argument, or a separately justified confidence procedure. The robust optimization consumes that evidence; it does not repair selection bias in its production.
8.4 Proposition 4 — Reconstruct the calibration law from logged queries
A frozen exploration policy supplies a concrete route from selective acquisition to the confidence set of Section 8.3. On n independent calibration episodes, observe X_i, draw a query with recorded propensity q(X_i) before its answer, and later score F_i. Require q(X_i)≥q_min>0 on the support being reconstructed and a query draw independent of (Z_i,F_i) conditional on X_i. All propensities are fixed before this calibration sample, possibly conditional on separate training data.
Let Q_i be the query indicator. For joint cell j=(x,z,f), define the unnormalized inverse-probability estimate
p̃_j=(1/n)Σ_i Q_i 1{X_i=x,Z_i=z,F_i=f}/q(X_i).
A nonqueried episode contributes zero, so it requires no imputed Z. Queried outcomes include the recorded unavailable symbol when it belongs to the source contract. Then
E[p̃_j]=p_j.
Proof. Conditional on X_i,Z_i,F_i, the expected query indicator is q(X_i). It cancels the known denominator, leaving the joint-cell indicator. Averaging proves the identity. □
This is inverse-inclusion-probability weighting in the Horvitz–Thompson tradition, specialized here to the paper's passive randomized-query contract. For d reconstructed cells, every summand lies in [0,1/q_min]. Hoeffding and a union bound therefore give, with probability at least 1−δ, simultaneously for all j,
|p̃_j−p_j|≤sqrt(log(2d/δ)/(2n q_min²)).
Use these raw weighted estimates to form the interval constraints and intersect them with the probability simplex. The simultaneous inclusion event then supports the selected robust policy through Section 8.3. Renormalizing the estimates first and reusing this radius would require a separate argument.
The effect is visible even in a two-stratum example. If P(X=0)=P(X=1)=1/2 and query propensities are 1/4 and 1/2, the queried-only population has P(X=0|query)=1/3. Treating that selected table as the full operating law changes the calibration target. Known logged propensities recover the intended law by the identity above.
Positive query support has a precise role. If a stratum is never queried, Z=F and Z=1−F with a fair F give the same observed F marginal but different (Z,F) tables. Those joint distinctions cannot be recovered from that log alone. A fully observed calibration sample or positive-propensity exploration supplies the missing evidence. The confidence radius describes joint-cell masses; sensitivity and false-positive ratios are then bounded through the law set with their own prevalences.
```

### R3-F07 — Turn the new results into an executable prospective comparison.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: High; risk: Low; effort: Low; priority: First. Benefit: Turn the new results into an executable prospective comparison. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
A real application may use a dependency version, an authority state or a current capacity configuration as the queried fact. Those are candidate mechanisms to qualify in the receiving operation; the paper does not substitute their names for a measured signal. The preventive intervention comparison remains separate from this predictive and acquisition test.
```

Text after — complete applied replacement:

```text
A real application may use a dependency version, an authority state or a current capacity configuration as the queried fact. Those are candidate mechanisms to qualify in the receiving operation; the paper does not substitute their names for a measured signal. The preventive intervention comparison remains separate from this predictive and acquisition test.
Measure query attempts, usable returns before cutoff and conditional mode errors separately, by source version, mode and A/B cell. These records establish the channel used by the quality frontier; a pooled average is not substituted for its common-channel conditions. Compare empirical target/cost points to the exact frontier, including its plateau and inverse target budget. A timeout produces the declared unavailable branch and its charged cost.
In a separate receiving contrast, hold the alert set, evidence and eligibility graph fixed and compare the posterior-weighted assignment with the existing dispatch rule. Record the chosen matching, score and dual witness, actual completion and subsequent scoring outcome. Freeze and log exploration propensities before the calibration sample; reconstruct its joint law with the stated weights. These contrasts separate information quality, evidence reconstruction and receiving allocation from the preventive treatment effect.
```

### R3-F08 — Tie each added statement to a check that distinguishes it from the previous models.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: High; risk: Low; effort: Low; priority: First. Benefit: Tie each added statement to a check that distinguishes it from the previous models. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
The v0.3 robust verifier independently enumerates primal vertices and nonnegative basis dual certificates for 27 robust-detector and six robust-query cases, including unequal prevalences and the single-law reduction to 17/90 sensitivity. It checks 81 convex-mixture law constraints and 30 explicit context-switch primal/dual certificates across three prevalences, two query costs and five query mixtures. The report reconstructs the complete five-point recovery curve and its inverse target costs. All checks pass. The general theorems are supported by the proofs above, separately from these finite checks.
```

Text after — complete applied replacement:

```text
The v0.3 robust verifier independently enumerates primal vertices and nonnegative basis dual certificates for 27 robust-detector and six robust-query cases, including unequal prevalences and the single-law reduction to 17/90 sensitivity. It checks 81 convex-mixture law constraints and 30 explicit context-switch primal/dual certificates across three prevalences, two query costs and five query mixtures. The report reconstructs the complete five-point recovery curve and its inverse target costs. All checks pass. The general theorems are supported by the proofs above, separately from these finite checks.
The strengthening verifier adds 63 exact imperfect-service LP and dual cases, twelve inverse-target cases, 256 graph/weight dispatch cases on 64 distinct eligibility graphs, 48 joint-cell expectation checks from complete observable-record enumeration, and a zero-query identification counterexample. Weighted dispatch is reconstructed independently by exhaustive assignment and residual-network minimum-cost flow. A queried-only example gives an apparent stratum frequency of 1/3 where the true frequency is 1/2; the logged weights recover the intended law. All checks pass. The program rejects optimized execution that would disable its assertions.
```

### R3-F09 — Close on the practical scientific contribution.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: High; risk: Low; effort: Low; priority: First. Benefit: Close on the practical scientific contribution. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
The contract supplies a complete sequence of design decisions. Solve the fixed-interface detector; preserve materially possible event laws and compare the required sensitivity with the robust attainable set; price eligible pre-cutoff acquisition with a matching primal and dual certificate; then reserve and test the qualified receiving opportunity. Theorems 3 and 4 keep one actual policy across uncertain laws rather than granting it the unobserved context. The constructed context repair raises a 50% robust warning to 100% at a precise acquisition cost while preserving the original alert budget. Complementary measurements and receiving repair address separate constraints. Together the results explain which change can improve the system, what it costs and what evidence can establish its effect.
```

Text after — complete applied replacement:

```text
The contract supplies a complete design sequence. Reconstruct the operating law from qualified observations or logged randomized acquisition; solve the strongest permitted detector or robust query policy; qualify the information service's timely availability and conditional error; allocate receiving slots by an explicit value and matching certificate; and verify actual completion and the separately evaluated intervention effect. The imperfect-service frontier gives a source-quality requirement and an exact budget for an attainable target. The weighted receiving problem identifies which useful warnings a scarce qualified slot should serve. These results preserve the original information obstruction and strict recovery while extending the method to an inspectable end-to-end engineering decision.
```

### R3-F10 — Keep the added source, receiving and calibration quantities unambiguous.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Keep the added source, receiving and calibration quantities unambiguous. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
In the acquisition model, q_x is chosen at t_base before Z; u_x and v_xz represent the no-query and queried alert branches. B_obs is an expected acquisition-cost budget, κ_x is a complete conditional query cost and ξ prices that cost. It is distinct from the number K of frozen candidate policies used for calibration. A hard per-episode or per-batch cost ceiling is a separate resource contract, just as a hard response limit is distinct from expected alert load.
```

Text after — complete applied replacement:

```text
In the acquisition model, q_x is chosen at t_base before Z; u_x and v_xz represent the no-query and queried alert branches. B_obs is an expected acquisition-cost budget, κ_x is a complete conditional query cost and ξ prices that cost. It is distinct from the number K of frozen candidate policies used for calibration. A hard per-episode or per-batch cost ceiling is a separate resource contract, just as a hard response limit is distinct from expected alert load.
For the imperfect-service family, γ is usable-before-cutoff probability and e is conditional symmetric mode error. These are probabilities; c is a complete charge per attempted query and B_obs is expected charge per episode. In the receiving model, D_batch is available dispatch information, p_i is a conditional failure probability and y_is is an assignment indicator. In calibration, Q_i is the query indicator, q(X_i) its frozen logged propensity, q_min its positive support bound and p̃_j an unnormalized joint-cell estimate. These objects retain distinct roles and units.
```

### R3-F11 — State the exact contracts for the strengthened results.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: State the exact contracts for the strengthened results. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
Sections 4.1–4.3 prove the fixed-law detector and query frontiers. Sections 4.4–4.5 prove the finite law-set robust sensitivity and selective-query programmes, retaining each law's prevalence in its detection constraint. Section 8.3 proves the finite-vertex reduction for joint-law polytopes with fixed query costs and gives a simultaneous-confidence transfer. All compared policies use the same available evidence and passive query contract. A law outside the admitted set, an unqualified marker or a query that changes the future event belongs to a different contract and triggers reassessment of the relevant result.
```

Text after — complete applied replacement:

```text
Sections 4.1–4.3 prove the fixed-law detector and query frontiers. Sections 4.4–4.5 prove the finite law-set robust sensitivity and selective-query programmes, retaining each law's prevalence in its detection constraint. Section 8.3 proves the finite-vertex reduction for joint-law polytopes with fixed query costs and gives a simultaneous-confidence transfer. All compared policies use the same available evidence and passive query contract. A law outside the admitted set, an unqualified marker or a query that changes the future event belongs to a different contract and triggers reassessment of the relevant result.
Theorem 5 scores qualified unit-slot dispatch under a fixed predictive scoring regime. Theorem 6 proves the symmetric imperfect-service family and its rectangular uncertainty extension. Proposition 4 gives a reconstruction route for independent calibration episodes with frozen positive query propensities and passive queries. Costs in an exact programme are the declared complete conditional charges of its query service; an outcome-dependent processing option is represented as an explicit action/cost model. These conditions identify what the certificates measure and how an implementation supplies their inputs.
```

### R3-F12 — Identify the strengthened edition.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Identify the strengthened edition. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
Public preprint v0.3, 6 December 2026
```

Text after — complete applied replacement:

```text
Public preprint v0.4, 6 December 2026
```

### R3-F13 — Reconcile the edition in the source appendix.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Reconcile the edition in the source appendix. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
Repository context: dakleyer/structural-awareness-contributions, source cutoff 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. Public companion preprints are linked in PUBLICATIONS.md in the same directory. The manuscript is English, v0.3; the preceding four principal papers and UC21 supplement retain their Spanish editions. Publication is a research release for review.
```

Text after — complete applied replacement:

```text
Repository context: dakleyer/structural-awareness-contributions, source cutoff 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. Public companion preprints are linked in PUBLICATIONS.md in the same directory. The manuscript is English, v0.4; the preceding four principal papers and UC21 supplement retain their Spanish editions. Publication is a research release for review.
```

### R3-F14 — Identify the primary assignment and inverse-inclusion-probability neighbours.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Identify the primary assignment and inverse-inclusion-probability neighbours. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
[15] Aharon Ben-Tal and Arkadi Nemirovski. “Robust optimization – methodology and applications.” Mathematical Programming, Series B 92 (2002): 453–480. https://doi.org/10.1007/s101070100286
```

Text after — complete applied replacement:

```text
[15] Aharon Ben-Tal and Arkadi Nemirovski. “Robust optimization – methodology and applications.” Mathematical Programming, Series B 92 (2002): 453–480. https://doi.org/10.1007/s101070100286
[16] H. W. Kuhn. “The Hungarian method for the assignment problem.” Naval Research Logistics Quarterly 2, nos. 1–2 (1955): 83–97. https://doi.org/10.1002/nav.3800020109
[17] D. G. Horvitz and D. J. Thompson. “A Generalization of Sampling Without Replacement from a Finite Universe.” Journal of the American Statistical Association 47, no. 260 (1952): 663–685. https://doi.org/10.1080/01621459.1952.10483446
```

### R3-F15 — Give the complete paper direct access to its new reconstruction.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Give the complete paper direct access to its new reconstruction. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
Exact robust report: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_robust_report.json
```

Text after — complete applied replacement:

```text
Exact robust report: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_robust_report.json
Audit strengthening verifier: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify_r3_audit_strengthening.py
Exact audit strengthening report: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_audit_strengthening_report.json
```

### R3-F16 — Preserve the complete edition and audit provenance.

Status: APPLIED in v0.4; exact source and full-body readback verified. Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: Preserve the complete edition and audit provenance. Dependencies: the supporting proof, source contract, examples, protocol and reproduction are reviewed together. Source: R3 v0.3, native full passage, source commit 1733e236ec2aa78757425d31dc04cd21033cfaf2. Decision: incorporate under Iván's strengthening/publication instruction.

Text before — complete affected old passage:

```text
Deep development v0.3: QEA-C-R3-DEEP03, QEA-T071; AGENT-IVAN-CODEX-QEA-R3-DEEP-20261206; Iván Abril Palma; 6 December 2026. Predecessor v0.2 preserved at https://docs.google.com/document/d/1lC7D__HoJIzc6m0kuEhdLlSOLTbMxGLBpo0arnNxHkk/edit . The cumulative R3 VNext records complete old/applied passages for this development; no separate article or review space is introduced.
```

Text after — complete applied replacement:

```text
Deep development v0.3: QEA-C-R3-DEEP03, QEA-T071; AGENT-IVAN-CODEX-QEA-R3-DEEP-20261206; Iván Abril Palma; 6 December 2026. Predecessor v0.2 preserved at https://docs.google.com/document/d/1lC7D__HoJIzc6m0kuEhdLlSOLTbMxGLBpo0arnNxHkk/edit . The cumulative R3 VNext records complete old/applied passages for this development; no separate article or review space is introduced.
Strengthening audit v0.4: QEA-C-R3-AUDIT04, QEA-T072; AGENT-IVAN-CODEX-QEA-R3-AUDIT-20261206; Iván Abril Palma; 6 December 2026. Predecessor v0.3: https://docs.google.com/document/d/1gckcxql4dNjsR5GBUKrMJ962qv4LcV7iwGQEgJ1KLok/edit . Full findings, exact applied pairs and the relationship to R2 are recorded in the existing cumulative R3 VNext.
```

## Illustration and native source-note operations

Insert the imperfect-service frontier as Figure 3 in the empty paragraph before its full new caption in §6.8; retain all three original image objects and bytes. Pair R3-F05 renumbers the response-timeline caption to Figure 4. The new vector/PNG share the exact formula 1/2+γ(1/2−e)min(1,B_obs/0.02) for p=0.01,c=1; they are analytic construction values.

Add a native citation at the exact new anchor “This uses classical weighted-assignment theory, including Kuhn's Hungarian method.” and another at “This is inverse-inclusion-probability weighting in the Horvitz–Thompson tradition, specialized here to the paper's passive randomized-query contract.” Each anchor's words remain unchanged, and the added note gives the cited source's full identification and DOI. All eleven prior notes are retained.

## v0.4 strengthening application receipt

All sixteen exact source pairs are APPLIED in the complete v0.4 edition. The full native body equals the v0.3 source plus those replacements; all unaffected body text, 25 table cells, eleven prior native notes and all three original figure bytes are retained. The complete export has 29 rendered and visually reviewed pages, four figures and thirteen footnotes. The old v0.3 public PDF/DOCX/Markdown and its native Drive identity remain intact.

The new verifier passes 63 imperfect-marker primal/dual cases, twelve inverse-target cases, 256 graph/weight cases on 64 distinct graphs and 48 joint-cell expectation reconstructions; its identification counterexample is checked. The former v0.2/v0.3 verifiers also pass. Running the new program with assertions disabled is rejected before a verification report is generated. The mathematical proofs establish the stated models; the finite checks reproduce their declared instances.

The added native source notes are:

```text
D. G. Horvitz and D. J. Thompson, “A Generalization of Sampling Without Replacement from a Finite Universe,” Journal of the American Statistical Association 47, no. 260 (1952): 663–685, https://doi.org/10.1080/01621459.1952.10483446 . Original paper: https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf .
```

```text
H. W. Kuhn, “The Hungarian method for the assignment problem,” Naval Research Logistics Quarterly 2, nos. 1–2 (1955): 83–97, https://doi.org/10.1002/nav.3800020109 . Original paper: https://www.math.u-szeged.hu/~hajnal/courses/BSc_Opkut/Kuhn.pdf .
```

The receiving relation is recorded in R2's same cumulative VNext. R2's article and all other article bodies remain unchanged. The source-quality figure is delivered with its editable SVG and generator. No ready editorial change from this strengthening batch remains pending. Authenticated DOI deposit and external scientific/empirical evaluation remain their own tasks.


## Fortalecimiento desde Tegrity.AI — adquisición diagnóstica

La sección 8.5 prueba la garantía de detección de una muestra sin reemplazo, tanto con examen perfecto como con una cota condicional de omisión. Precia una observación anterior al corte: no transforma una discrepancia en un fallo futuro. En el ejemplo de cien registros y al menos diez positivos, 25 exámenes perfectos bastan para 95%; con omisión condicional 0,1 hacen falta 28. La recepción cualificada y la calibración frente al evento futuro conservan sus contratos.

Relación receptora: [R2](R2_VNext.md) exige reservar de forma conjunta las cargas de auditoría y respuesta cuando usan los mismos recursos.

### P7-R3-T01 — Identifica la edición actual.

Estado: **aplicado y comprobado**. Fuente anterior: P7-R3 v0.4. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera.

Texto antes — viejo literal completo:

```text
Iván Abril PalmaIMSV / Tegrity.AIPublic preprint v0.4, 6 December 2026P7 / R3
```

Texto después — aplicado completo:

```text
Iván Abril PalmaIMSV / Tegrity.AIPublic preprint v0.5, 6 December 2026P7 / R3
```

Justificación: Identifica la edición actual.

### P7-R3-T02 — Incorpora el resultado de adquisición diagnóstica al resumen.

Estado: **aplicado y comprobado**. Fuente anterior: P7-R3 v0.4. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera.

Texto antes — viejo literal completo:

```text
Prospective systemic warning depends on the information available before a cutoff and the qualified response that can use it. We give exact finite certificates linking detection, selective acquisition, uncertainty about the event law and receiving capacity. A fixed interface admits a posterior-prefix optimum; finite law sets admit robust detector and query programmes with attained duals. A context-switch construction takes a nominally perfect policy to zero sensitivity, while a robust no-query policy guarantees 50%. Eligible context information restores 100% by querying 2% of episodes at unchanged 1% alert load. We strengthen that recovery to a source that can be wrong or unavailable: its exact frontier depends on timely availability and conditional error, yielding a minimum query budget for each attainable target. A qualified weighted-assignment certificate directs scarce response to expected true warnings without assuming independent future events. Logged randomized-query propensities reconstruct the joint calibration law with an explicit simultaneous bound. The original 60% and 2397/3700 fixed-law examples remain intact. Complete proofs, source-attributed methodological neighbours, exact reconstruction programs and a prospective comparison connect each result to a measurable engineering decision: improve the detector, qualify the information service, select the receiving assignment and verify the delivered effect.
```

Texto después — aplicado completo:

```text
Prospective systemic warning depends on the information available before a cutoff and the qualified response that can use it. We give exact finite certificates linking detection, selective acquisition, uncertainty about the event law and receiving capacity. A fixed interface admits a posterior-prefix optimum; finite law sets admit robust detector and query programmes with attained duals. A context-switch construction takes a nominally perfect policy to zero sensitivity, while a robust no-query policy guarantees 50%. Eligible context information restores 100% by querying 2% of episodes at unchanged 1% alert load. We strengthen that recovery to a source that can be wrong or unavailable: its exact frontier depends on timely availability and conditional error, yielding a minimum query budget for each attainable target. A qualified weighted-assignment certificate directs scarce response to expected true warnings without assuming independent future events. Logged randomized-query propensities reconstruct the joint calibration law with an explicit simultaneous bound. The original 60% and 2397/3700 fixed-law examples remain intact. Complete proofs, source-attributed methodological neighbours, exact reconstruction programs and a prospective comparison connect each result to a measurable engineering decision: improve the detector, qualify the information service, select the receiving assignment and verify the delivered effect. A finite-frame diagnostic acquisition bound additionally determines the exact examination budget for detecting a specified pre-cutoff discrepancy, including fallible examination.
```

Justificación: Incorpora el resultado de adquisición diagnóstica al resumen.

### P7-R3-T03 — Añade un instrumento de observación con tamaño de muestra, error y coste explícitos.

Estado: **aplicado y comprobado**. Fuente anterior: P7-R3 v0.4. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera.

Texto antes — viejo literal completo:

```text
9. Lead time, versions and qualified architectural recovery
```

Texto después — aplicado completo:

```text
8.5 Proposition 5 — A priced diagnostic observation from a finite frame
Informational Friction proposes inspecting the divergence between the declared process and the work that sustains its output. The Cost of Clarity's measurement paper separately distinguishes sampling a found set from estimating what has never entered the frame. Together they motivate a concrete acquisition instrument: a fixed-frame audit whose probability of finding a specified pre-cutoff discrepancy can be priced before the audit starts.
Freeze a frame of N eligible pre-cutoff records and an independently adjudicated binary diagnostic criterion. A positive label can mean that the observed path bypasses a specified recorded control; whether that discrepancy preserves or harms the upstream outcome is a separate judgment in the criterion. Let K be the number of positive records. Draw n records uniformly without replacement, with selection independent of their unknown labels. All selected examinations must be authorized, feasible and complete by the observation cutoff.
If examination identifies positives without error, the probability of missing every positive is exactly
M(N,K,n,0)=binom(N−K,n)/binom(N,n).
More generally, suppose that, conditional on the selected sample and every preceding result, each examined positive has probability at most e of being missed. With binom(a,b)=0 outside 0≤b≤a, an upper bound is
M(N,K,n,e)=Σ_{j=0}^n [binom(K,j)binom(N−K,n−j)/binom(N,n)] e^j.
Here e⁰=1, including e=0. Equality holds for conditionally independent misses of probability e. The bound itself needs the stated conditional error control, not independence.
Proof. The sample contains j positives with the hypergeometric probability in brackets. Conditional on such a sample, iterating the error bound makes the probability of missing all j positives at most e^j. Averaging proves the bound; a perfect examination misses precisely when j=0. Under a common random ordering, increasing K or n cannot increase the miss bound for 0≤e≤1. Thus a predeclared design alternative K≥K₀ has worst-case miss bound M(N,K₀,n,e). ∎
For a constructed frame of 100 records with at least ten positives, 25 perfect examinations detect at least one with probability at least 0.952113. Twenty-four do not reach 95%. If the conditional miss bound is e=0.1, the minimum rises to 28 examinations; 25 then give only 0.930771 detection. These are exact finite-frame calculations, not observed organizational rates.
For a common per-examination charge c, the acquisition costs nc. Record the corresponding qualified examination slots and completion window as well. If the audit and the eventual response use the same reviewers, the joint resource contract must reserve both workloads; the audit's success does not create response capacity. This makes the instrument usable as a priced observation in Sections 4.3–4.5.
The probability above concerns finding the declared discrepancy in this frame. Its joint law with the future event F supplies the separate input needed to turn that observation into a prospective warning frontier. A discrepancy is neither a failure nor proof of preventability by definition. Records outside the frame require a distinct discovery design. This distinction keeps diagnostic discovery, forecasting and causal prevention as three observable research objects.
The companion programme checks 1,536 sampling profiles by explicit sample enumeration and 768 positive-arrangement profiles, including null and complete frames. It preserves the exact miss bounds and the examination counts used above.

9. Lead time, versions and qualified architectural recovery
```

Justificación: Añade un instrumento de observación con tamaño de muestra, error y coste explícitos.

### P7-R3-T04 — Integra la adquisición diagnóstica en el diseño completo.

Estado: **aplicado y comprobado**. Fuente anterior: P7-R3 v0.4. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera.

Texto antes — viejo literal completo:

```text
The contract supplies a complete design sequence. Reconstruct the operating law from qualified observations or logged randomized acquisition; solve the strongest permitted detector or robust query policy; qualify the information service's timely availability and conditional error; allocate receiving slots by an explicit value and matching certificate; and verify actual completion and the separately evaluated intervention effect. The imperfect-service frontier gives a source-quality requirement and an exact budget for an attainable target. The weighted receiving problem identifies which useful warnings a scarce qualified slot should serve. These results preserve the original information obstruction and strict recovery while extending the method to an inspectable end-to-end engineering decision.
```

Texto después — aplicado completo:

```text
The contract supplies a complete design sequence. Reconstruct the operating law from qualified observations or logged randomized acquisition; solve the strongest permitted detector or robust query policy; qualify the information service's timely availability and conditional error; allocate receiving slots by an explicit value and matching certificate; and verify actual completion and the separately evaluated intervention effect. The imperfect-service frontier gives a source-quality requirement and an exact budget for an attainable target. The weighted receiving problem identifies which useful warnings a scarce qualified slot should serve. These results preserve the original information obstruction and strict recovery while extending the method to an inspectable end-to-end engineering decision. The diagnostic sample design supplies one concrete pre-cutoff acquisition route: its frame, qualified examination budget and miss bound can be specified before collection, then calibrated against the future event law.
```

Justificación: Integra la adquisición diagnóstica en el diseño completo.

### P7-R3-T05 — Conserva la procedencia y registra la incorporación actual.

Estado: **aplicado y comprobado**. Fuente anterior: P7-R3 v0.4. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera.

Texto antes — viejo literal completo:

```text
The constructed strict recovery demonstrates the method with a substantial, exact change in attainable sensitivity. The next empirical question is whether a real pre-cutoff dependency signal creates a comparable refinement under realistic acquisition costs and response constraints. That question has a concrete prospective test in Section 10 and a classical reference optimum against which any proposed acceleration can be judged.
```

Texto después — aplicado completo:

```text
The constructed strict recovery demonstrates the method with a substantial, exact change in attainable sensitivity. The next empirical question is whether a real pre-cutoff dependency signal creates a comparable refinement under realistic acquisition costs and response constraints. That question has a concrete prospective test in Section 10 and a classical reference optimum against which any proposed acceleration can be judged.
Current v0.5: QEA-C-TEGRITY-R3-05; QEA-T075; AGENT-IVAN-CODEX-QEA-TEGRITY-20261206; human author/sponsor Iván Abril Palma. Predecessor v0.4: https://docs.google.com/document/d/1-hEnzuac-mfuTkHj3fsukkn7KRjDVXSE1nKa5ViOcPA/edit . The original four figures, table and thirteen source notes are preserved; the cumulative R3_VNext records the applied pairs and exact checks.
```

Justificación: Conserva la procedencia y registra la incorporación actual.

### P7-R3-T06 — Precisa que el cálculo certifica una garantía de peor caso bajo la cota de omisión, no una tasa empírica ni la eficacia exacta de todo examinador.

Estado: **aplicado y comprobado**. Precisión sobre el nuevo pasaje, anterior a esta publicación; se conserva el par anterior. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera.

Texto antes — viejo literal completo:

```text
For a constructed frame of 100 records with at least ten positives, 25 perfect examinations detect at least one with probability at least 0.952113. Twenty-four do not reach 95%. If the conditional miss bound is e=0.1, the minimum rises to 28 examinations; 25 then give only 0.930771 detection. These are exact finite-frame calculations, not observed organizational rates.
```

Texto después — aplicado completo:

```text
For a constructed frame of 100 records with at least ten positives, 25 perfect examinations detect at least one with probability at least 0.952113. Twenty-four do not certify that guarantee at K=10. If the conditional miss bound is e=0.1, the minimum rises to 28 examinations; 25 certify a worst-case detection probability of at least 0.930771. These are exact finite-frame calculations, not observed organizational rates.
```

Justificación: Precisa que el cálculo certifica una garantía de peor caso bajo la cota de omisión, no una tasa empírica ni la eficacia exacta de todo examinador.
### R3-N1 — nota nativa de fuente
Estado: aplicado y comprobado. Adición al final del primer párrafo de la nueva sección; las notas anteriores no se sustituyen.
Texto antes — contexto completo en el origen:
```text
9. Lead time, versions and qualified architectural recovery
```
Texto después — nota completa que acompaña al nuevo pasaje:
```text
Iván Abril Palma, “Why Selection Cannot See It,” Informational Friction, §§2–4, retained author HTML; and “How to Measure the Cost of Not Knowing,” The Cost of Clarity, Paper 5, retained author Markdown, 19 June 2026. The first motivates a map–flow diagnostic; the second separates the sampled found set from the undiscovered set. Proposition 5 gives the explicit finite-frame sampling proof and constructed budget calculation. No empirical finding is transferred between the two programmes. Sources: https://tegrity.ai/why-selection-cannot-see-it/ ; https://tegrity.ai/how-to-measure-the-cost-of-not-knowing/ . Exact reconstruction: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/tegrity-articles/verify_additions.py
```
Anclaje en el nuevo cuerpo: Informational Friction proposes inspecting the divergence between the declared process and the work that sustains its output. The Cost of Clarity's measurement paper separately distinguishes sampling a found set from estimating what has never entered the frame. Together they motivate a concrete acquisition instrument: a fixed-frame audit whose probability of finding a specified pre-cutoff discrepancy can be priced before the audit starts.
Impacto Medio; riesgo Bajo; esfuerzo Bajo. Atribución y ruta de reproducción sin cambiar fuentes originales.

## Comprobación de incorporación

Los 18 pares de cuerpo de esta tanda están aplicados: seis en P2, seis en R1 y seis en R3, incluida la precisión final del ejemplo de muestreo. Dos notas nativas de fuente se añadieron; las seis notas anteriores de R1 y las trece de R3 se conservan. Los tres cuerpos nativos coinciden literalmente con sus predecesores más los pares registrados. Se preservaron los bytes de las trece figuras y el contenido de las siete tablas. Las 74 páginas exportadas fueron revisadas visualmente. El verificador y su salida exacta se publican en [reproducción](reproduction/REPRODUCTION.md#tegrity-articles--three-proved-additions). Las ediciones anteriores conservan sus rutas y sus identidades de Drive. Ningún cambio editorial listo de esta tanda queda pendiente.

Firma: AGENT-IVAN-CODEX-QEA-TEGRITY-20261206 · QEA-T075 · Iván Abril Palma.


## Recepción de la segunda pasada Tegrity/corpus

P4 v0.6 §4.2 calcula el último inicio de renovación a partir de edad, margen y tiempo de completar el trabajo. Para R3, acabar la cualificación después del corte útil no produce una observación utilizable a tiempo, aunque el cálculo finalmente sea correcto. La fecha H es el límite de una envolvente de certificado, no una predicción de fallo futuro. El cuerpo de R3 v0.5 permanece idéntico; la relación está también en [P4](P4_VNext.md).


Estado de esta tanda: incorporada. Los 23 pares literales y la nota adicional se aplicaron en sus ediciones; las propuestas y auditorías anteriores permanecen visibles como historia. Las fuentes y pruebas del informe común fijan las dependencias; ninguna incorporación se traslada automáticamente a un contrato distinto. Firma QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS.


## Fuentes FG-TIDA incorporadas — v0.6

#### R3 — v0.6

Estado: incorporado en el sucesor nativo y en su edición de lectura. Prioridad: Primera. Tanda FG-TIDA. Impacto: Alto — Añade una demostración externa con resultados verificables que distingue anomalía, corrección e información ausente. Riesgo: Bajo — adición explicativa y bibliográfica; no se modifica teorema, modelo, dato, resultado ni contrato de otro documento. Coste/esfuerzo: Medio — lectura de fuentes, contraste de atribución, recálculo cuando procede, exportación y comprobación. Instrucción de Iván: fortalecer e incorporar/publicar los cambios sustentados, con viejo/nuevo y conservación del resto. Dependencia: perfil y alcance de cada fuente, identificados en el propio pasaje. La fuente original del corpus permanece sin editar.

Fuente antes: https://docs.google.com/document/d/1SEzQvoSEmr-zd_KA0fl4Xpc_x1t5plLvoKvVwLguO2I/edit . Sucesor: https://docs.google.com/document/d/1LhmRioLVApXYXhJ7sr4aZdeeM15tzWMTlTUGhKUvGLI/edit . Inserción inmediatamente antes del encabezado existente que se conserva.

**Texto antes — viejo literal completo del contexto afectado**

```text
11. External neighbours and optional computational acceleration
```

**Texto después — contexto conservado y adición completa**

```text
An external FG-TIDA example with published run evidence. Flores' planted-judge demonstration separates generation, detection from verdicts alone and unblinding against a pinned fixture. Across six scripted runs with 1, 5 and 25 rounds in each of two variants, the gross planted judge is flagged in all three runs; the subtle judge is flagged at 5 and 25 rounds. In the subtle 5-round run, the justified dissenter is also flagged: 12 deviations and 14 for the planted judge exceed the threshold 10.592863. At 25 rounds the dissenter's 41 deviations are below 52.964316 while the planted judge's 67 exceed it. Every one of the 62 rounds retains the shared wrong majority verdict on UC17-02 without detecting it. [FG2]
This example makes R3's distinction operational. More rounds can resolve a noisy deviation test while leaving a shared missing reference unresolved. An independently qualified reference check supplies a different observation; repeating the same majority comparison does not. The six runs are a scripted mechanism demonstration, and their specification 1.0 retains the reported AC-7 wording defect instead of retroactively passing it under correction 1.1. R3 adds the prospective question: was the distinguishing observation available before the cutoff, at what cost and sensitivity, and could a qualified receiver use it? Those are the acquisition and response contracts evaluated in §§6–10, not properties established by the audit demonstration itself. [FG2]
[FG2] Justin Philip Flores / Himalogic Software, Planted-judge demonstration, specification 1.0, results §15 and correction 1.1 §16; scripted runs of 29 October 2026, MIT, commit dfd13f1716cc4a995e95e59963d36e1d46ef1586: https://github.com/Himalogic/FG-TIDA-analysis/blob/dfd13f1716cc4a995e95e59963d36e1d46ef1586/planted-judge/README.md .

11. External neighbours and optional computational acceleration
```

**Identificación de edición — antes**

```text
Iván Abril PalmaIMSV / Tegrity.AIPublic preprint v0.5, 6 December 2026P7 / R3
```

**Identificación de edición — después**

```text
Iván Abril PalmaIMSV / Tegrity.AIPublic preprint v0.6, 6 December 2026P7 / R3
```


**Comprobado y aplicado.** La edición anterior se conserva íntegra; el cuerpo esperado coincide literalmente, y las figuras, tablas y notas anteriores se conservaron. Revisión conjunta: [fuentes, contraste y límites](REVISION_HISTORY.md#fortalecimiento-con-fuentes-fg-tida--qea-t077). Esta adición sale de la cola pendiente: ya está en la edición de lectura. Firma: AGENT-IVAN-CODEX-QEA-FGTIDA-20261206; Iván Abril Palma; QEA-T077.


## Auditoría de argumentos y fuentes — QEA-T078

**Aplicado en v0.7.** [Contraste conjunto y fuentes](REVISION_HISTORY.md#auditoría-y-contraste-adversarial-de-claims--qea-t078).

#### R3 — argumentos y contraargumentos

| Afirmación examinada | Objeción fuerte | Resolución que sostiene el resultado | Evidencia |
|---|---|---|---|
| Límite de celdas puras y refinamiento | Un detector más potente recupera cualquier distinción ausente. | No si sólo recibe el mismo experimento; el refinamiento aporta la observación autorizada que cambia la región alcanzable. | Prop1/2 |
| LP fijo y orden posterior | Dos presupuestos obligan a ordenar celdas de formas opuestas. | Ambos rankings son monótonos en el posterior; el prefijo común y la mezcla en frontera certifican el óptimo mínimo de los dos controles. | Theorem1 |
| Consulta selectiva | La política conoce Z al decidir si consulta. | q sólo usa X y el sorteo es condicionalmente independiente; u,vson probabilidades conjuntas con límites de rama, no alertas condicionales. | Theorem2 |
| Leyes posibles | El robusto puede elegir una política distinta por ley oculta. | La política se comparte y cada ley conserva prevalencia y presupuestos; la normalización dual es explícita. | Theorem3 |
| Adquisición robusta | El dual inventa observaciones gratis en ramas sin alerta. | Cada consulta paga su coste esperado, incluso sin alerta; el máximo por bloque sale de una función afín enq. | Theorem4 |
| Recepción ponderada | Asignar por posterior prueba que se evitó el fallo. | Optimiza el valor objetivo de respuesta admisible; la prevención causal requiere la comparación separada de §7. | Theorem5; §7 |
| Cambio de contexto y fuente imperfecta | 50%a100%se interpreta como rendimiento desplegado. | Es una instancia construida con canal,disponibilidadyrecursos declarados; el resultado imperfecto tiene su frontera propia y un protocolo prospectivo. | §6.6–6.8 |
| Calibración desde consultas | Los datos seleccionados se tratan como muestra aleatoria simple. | Propensión conocida positiva y registro previo permiten la reconstrucción ponderada; falta de positividad conserva una laguna de identificabilidad. | Prop4; EC9 |
| Muestra diagnóstica finita | Detectar una discrepancia valida una alerta futura. | El muestreo certifica la oportunidad diagnóstica sobre su marco; la relación con evento futuro y efecto preventivo permanece separada. | §8.5 |
| Relación con conformal prediction | Cobertura marginal implica sensibilidad y capacidad de intervención. | Son garantías distintas con una interfaz constructiva: observación calibrada,leyes admitidas,frontera con recursos y respuesta cualificada. | EC9; §§4–8 |

**Fortalecimiento incorporado — v0.7.** Define una interfaz de uso entre calibración estadística y la frontera de alerta, con una distinción exacta de sus garantías. Impacto: Alto. Riesgo: Bajo: adición interpretativa, comparativa y bibliográfica, sin sustituir el modelo ni los resultados. Esfuerzo: Medio: investigación, contraste de fuentes, ejemplos, revisión y validación de preservación. Prioridad: Primera. Tanda de claims y fuentes. Instrucción de Iván: fortalecer con rigor, usar citas que trabajen para el argumento, incorporar/publicar los cambios sustentados y conservar el resto. Estado: aplicado al sucesor; no queda candidato editorial de esta tanda pendiente.

Fuente antes: https://docs.google.com/document/d/1LhmRioLVApXYXhJ7sr4aZdeeM15tzWMTlTUGhKUvGLI/edit . Sucesor: https://docs.google.com/document/d/1YVBzEsQJjhi3kvGoneOlJOk2zO-edpovcbIl60MZDWg/edit . Ubicación: inserción inmediatamente antes del encabezado conservado.

**Texto antes — viejo literal completo del contexto afectado**

```text
11. External neighbours and optional computational acceleration
```

**Texto después — adición y contexto conservado completos**

```text
A constructive interface to distribution-shift calibration. Tibshirani, Barber, Candès and Ramdas develop weighted conformal prediction when training and test covariate laws differ while the conditional response law is retained, using the corresponding density ratio. This supplies a precise methodological neighbour for qualifying evidence across populations. R3's logged-query reconstruction in §8.4 addresses a different selection mechanism: a known, positive query propensity determines which refined observations enter the calibration sample. In both cases the sampling relationship is an explicit part of the inference. [EC9]
The two guarantees have different operational jobs. A calibrated prediction set can be an observation available before the cutoff; marginal coverage alone does not determine the sensitivity, false-positive burden or receiving capacity of the alert policy. For a binary event, the constant set {0,1} has coverage one while revealing no distinction between episodes; a resource-constrained warning still needs the separating observation. R3 uses the admitted joint laws to certify those quantities together and to price an additional observation when the target is otherwise unreachable. This gives external forecasting or calibration methods a concrete integration route: qualify the pre-cutoff observation and population, compute the resource-feasible warning frontier, and allocate a response that can still act in time. A stronger predictor therefore becomes a usable part of a certified warning-and-response architecture.
[EC9] Ryan J. Tibshirani, Rina Foygel Barber, Emmanuel J. Candès and Aaditya Ramdas. Conformal Prediction Under Covariate Shift. NeurIPS2019,arXiv1904.06019. https://proceedings.neurips.cc/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html .

11. External neighbours and optional computational acceleration
```

**Identificación de edición — antes**

```text
Iván Abril PalmaIMSV / Tegrity.AIPublic preprint v0.6, 6 December 2026P7 / R3
```

**Identificación de edición — después**

```text
Iván Abril PalmaIMSV / Tegrity.AIPublic preprint v0.7, 6 December 2026P7 / R3
```

Se conserva la conversación y todas las propuestas previas en la misma VNext. La nueva adición hace explícito el diferencial, sin presentar una técnica clásica como descubrimiento propio ni convertir una hipótesis externa en un resultado adoptado.



## Tres revisiones completadas — QEA-T079 — v0.8

**Estado: APLICADO.** Continúa la única VNext de este artículo. Se preserva todo el expediente anterior. Las tres instrucciones de Iván se resuelven por separado: fuentes IMSV, auditoría de dictámenes previos y una nueva lectura adversarial. [Revisión conjunta](REVISION_HISTORY.md#tres-revisiones-integradas--qea-t079).

### Evidencias IMSV y utilidad en este artículo

Conecta la frontera estadística con el aviso recibido y la capacidad de respuesta. La referencia y el desarrollo completos están incluidos en el texto aplicado, con origen, estado y pasajes de uso. La fuerza científica viene del argumento y su evidencia; el foro identifica una aplicación y su procedencia.

### Auditoría de las auditorías anteriores

| Dictamen de origen | Contraexamen | Resolución | Pasaje cotejado |
|---|---|---|---|
| T070/T072: prefijo, adquisición y robustez | ¿La política ve el dato antes de pagar o elige una política por ley oculta? | Se conservan q(X), ramas no anticipatorias, coste de todas las consultas y una política compartida entre leyes. El dual finito atestigua el resultado; la aplicación nueva exige observación antes del corte y respuesta todavía útil. | Theorems1–4, §§4–6 |
| T072/T075: recepción, calibración y diagnóstico | ¿Cobertura, envío al gateway o discrepancia diagnóstica se reportan como prevención? | Se mantienen las garantías separadas y conectadas. El nuevo caso de agua exige destinatario, efecto y recurso disponible; §7 conserva la comparación causal. La muestra finita y la propensión positiva siguen sustentando sus propias inferencias. | Theorem5, §7, §8.5; nueva aplicación antes de §11 |

### Nueva pasada de argumentos y contrargumentos

| Objeción más fuerte | Prueba decisiva | Resultado defendido |
|---|---|---|
| Detector correcto, aviso inútil | Exigir emisión, recepción y efecto dentro de la ventana con recurso disponible. | La frontera se consume mediante una respuesta cualificada, no mediante la sola salida del detector. |
| Elegir el caso cambiado tras diseñar una defensa especializada | Fijar políticas y medición, introducir el cambio admitido y mantener un control de continuidad. | El ensayo evalúa la continuidad prospectiva y el valor de la observación o reparación que la restaura. |

### Incorporación quirúrgica

**Impacto esperado:** Alto. **Riesgo:** Bajo. **Esfuerzo:** Medio. **Prioridad:** Primera. **Tanda:** QEA-T079. **Estado:** aplicado en v0.8. Beneficio: Conecta la frontera estadística con el aviso recibido y la capacidad de respuesta. Riesgo material: atribuir a un foro una validación que corresponde al argumento, o confundir versiones/medidas; se conserva el estado de cada fuente y se revalida el texto junto con sus receptores. El coste incluye releer fuentes, comprobar el retorno de enlaces, preservar y revisar las siete ediciones. Decisión: Iván autorizó fortalecer, incorporar y publicar; no se activan experimentos ni se envían contribuciones institucionales.

**Ubicación:** inmediatamente antes del encabezado literal siguiente en la edición de origen v0.7.

**Texto antes — completo del contexto afectado**

```text
11. External neighbours and optional computational acceleration
```

**Texto después — completo, aplicado**

```text
A receiving-service test for a useful warning

The TG4.1-I-004 water-service case and the TG4.2 R1 handover tests make the receiving opportunity concrete. A detector can pass its local test and transmit to a gateway while the school-notice obligation remains unresolved. Define the warning event, population and cutoff separately from the required downstream response; qualify the observation before that cutoff, then bind each response to a recipient, authority, useful window and available execution resource. Sections 4–6 compute which detection target and response value that interface can attain, and which observation or receiving repair restores the target. An evaluation can require both an admitted timely route and a changed-context case that defeats an obsolete route while preserving an independently qualified alternative. The outcome record states the delivered effect; the prospective comparison in Section 7 tests prevention. This turns the warning frontier into an end-to-end service design and an inspectable acceptance test.
[IM7] Abril Palma, I. TG4.1-I-004, §§13/15, water-notice case (29 October 2026); Candidate TG4.2 R1, Annex C, WH0–WH3 (12 November 2026). Public receiving contract: https://github.com/dakleyer/structural-awareness-contributions/blob/31032a706b7f7ec908114e6423f4177bf617806e/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md .

11. External neighbours and optional computational acceleration
```

**Identificación de edición — antes**

```text
Iván Abril PalmaIMSV / Tegrity.AIPublic preprint v0.7, 6 December 2026P7 / R3
```

**Identificación de edición — después**

```text
Iván Abril PalmaIMSV / Tegrity.AIPublic preprint v0.8, 6 December 2026P7 / R3
```

Recepción cruzada: P1 conserva la pregunta; P2 el testigo de ruta; P3 la consulta y certificado; P4 la vigencia; R1 el coste y la transición; R2 la contribución cualificada; R3 el aviso y la respuesta. Las siete VNext registran sus dos lados; ningún receptor hereda una garantía distinta por enlazar el resultado.

Firma: AGENT-IVAN-CODEX-QEA-THREE-REVIEWS-20261206; Iván Abril Palma; QEA-T079; SYNC-20261206-QEA-THREE-REVIEWS. Dos lecturas seriales del mismo agente; no se cuentan como nuevos revisores independientes.


## Investigación de ResearchGate — QEA-T080

**Estado vigente: incorporado y publicado en v0.9, QEA-T081.** Los 1 pares de esta lectura están cerrados. Su texto antes/aplicado completo queda en el [registro de incorporación](REVISION_HISTORY.md#incorporación-de-las-propuestas-de-researchgate--qea-t081); se retira de esta cola activa. La lectura y las decisiones por fuente se conservan debajo.


Los pares de esta lectura se incorporaron en v0.9; véase el cierre y el historial de aplicación.

**Lectura y relación:** P3 deriva una frontera finita de contexto para una r declarada; eso puede proporcionar información del régimen, pero no identifica automáticamente F ni su distribución. La cualificación de acciones de RA puede filtrar el contrato antes del matching de Theorem 5. R2 mantiene la comprobación de recursos y efecto aplicado. La nueva sección conserva el objetivo matemático: alertas verdaderas completadas.

**Fuentes contrastadas y juicio específico**

- [The Given Universe — The formalization event](https://www.researchgate.net/publication/407045450_Every_formal_system_begins_after_an_event_it_cannot_perform_on_itself_the_world_becoming_its_own_elements_This_paper_isolates_that_formalization_event_and_defines_the_given_universe_as_forgetting_it_A): Usar el núcleo de factorización. §8 retira expresamente varias pretensiones universales anteriores: ese control de versión evita devolver errores a los artículos al reutilizar fuentes históricas.
- [Minimalistic Regime-Aware Early Warning Systems](https://www.researchgate.net/publication/407042902_Minimalistic_Regime-Aware_Early_Warning_Systems_Existence_Constructive_Realizability_Operational_Maximality_Safety_Governance_and_the_Contextual_Boundary_Problem_of_a_Suciently_Good_Detector): La búsqueda finita propuesta se demuestra y reconstruye aquí. Se distingue régimen, evento futuro y utilidad de respuesta. Una media que sustituye datos no es una refinación de información retenida.

[Inventario y revisión de las 22 entradas y 27 enlaces PDF](REVISION_HISTORY.md#investigación-de-researchgate--reutilización-concreta-para-los-siete-artículos). Los números cuentan registros y versiones, no auditorías independientes. Las fuentes y sus límites se explican con nombre, pasaje y receptor.

### Comprobación y atribución de esta revisión

Antes literal y localización comprobados contra la fuente nativa vigente de T079, que coincide íntegra con el cuerpo verificado de la publicación d60c012f534b93bb11cdd89c157d56dc8ca03bfb. La incorporación conserva el pasaje anterior completo y todas las fuentes, ecuaciones, resultados, figuras, notas y programas existentes; sólo añade los bloques aprobados y los identificadores de edición. Se conserva el predecesor exacto de esta VNext en el commit anterior; la nueva sección se añade al final.

Revisión serial de AGENT-IVAN-CODEX-QEA-RESEARCHGATE-20261206, QEA-T080; no nueva auditoría de otro agente. Autor y responsable: Iván Abril Palma. SYNC-20261206-QEA-RESEARCHGATE.


Edición incorporada: [v0.9](https://docs.google.com/document/d/1SucLvsA7D7o3coikOArE-Szmpbx42pY6lx2sU9VKXyo/edit). Predecesor íntegro: [v0.8](https://docs.google.com/document/d/1aOLuDZ_gzzZkXzPGJ6_h1uMV1lgMrqtigdocsmn83XY/edit). Autorización de Iván: «publica todo lo pendiente». Aplicación y cotejo: AGENT-IVAN-CODEX-QEA-RG-PUBLISH-20261206, QEA-T081, SYNC-20261206-QEA-RG-PUBLISH. No queda ningún par T080 pendiente en esta VNext.


## Mensaje central y diferencial al comienzo — QEA-T082

**Revisión del propósito:** Se contrastaron Theorems 1–6, §§8–10 y el contrato receptor. El foco es la alerta prospectiva alcanzable y su uso en plazo bajo una ley de eventos declarada, sin convertir la coincidencia predictiva en una prueba automática de prevención.

El bloque de apertura entrega tres elementos al lector: tesis, aportación específica e idea que debe retener. Conserva el idioma del artículo y se sitúa después de título/autoría, antes del resumen o de las notas editoriales iniciales. La adición no modifica pruebas, resultados ni el resumen existente.


**Incorporación:** el bloque inicial se aplica en [v0.10](https://docs.google.com/document/d/13re0OJu-_sL2eAmc5MfmLlxfxWOZX6Rm1uNl71n7ufE/edit). Su texto antes/aplicado completo queda en el [historial de incorporación](REVISION_HISTORY.md#aperturas-y-mapa-de-lectura-incorporados--qea-t082). El par MSG-R3-01 sale de esta cola activa; se conserva la revisión del propósito y el predecesor íntegro [v0.9](https://docs.google.com/document/d/1SucLvsA7D7o3coikOArE-Szmpbx42pY6lx2sU9VKXyo/edit).

AGENT-IVAN-CODEX-QEA-ARTICLE-MESSAGE-20261206. QEA-T082. Iván Abril Palma. SYNC-20261206-QEA-ARTICLE-MESSAGE.

Estado vigente: aplicado, cotejado y publicado. La intervención consta únicamente del bloque de apertura y del identificador de edición; no cambia el resumen ni las secciones previas. No queda un par de esta tanda pendiente.


## Edición de fluidez y comprensión incorporada — QEA-T083

The observation, query, forecast and response chronology becomes explicit. Rates are explained by their denominators; acquisition value, source quality, calibration and useful response time are connected to the decisions they support.

Edición vigente: [v0.11](https://docs.google.com/document/d/1MDAEYcsnelG4epoYhshPJD2F3dqgSR8oHUUycTJKvXY/edit). Predecesor íntegro: [v0.10](https://docs.google.com/document/d/13re0OJu-_sL2eAmc5MfmLlxfxWOZX6Rm1uNl71n7ufE/edit). Los 28 pasajes de lectura, el identificador de edición y los ajustes de formato quedan aplicados. Los textos antes/después completos y el formato antes/después se conservan en el [historial de incorporación](REVISION_HISTORY.md#edición-de-fluidez-y-comprensión-incorporada--qea-t083).

Prioridad Primera; impacto Alto en comprensión; riesgo Bajo, revisado contra las condiciones, cifras y atribuciones; esfuerzo Alto por lectura y verificación de las ediciones completas. Se mantienen los resultados y la fuerza del argumento. No queda un par de esta tanda en la cola pendiente.

AGENT-IVAN-CODEX-QEA-READABILITY-20261206. QEA-T083. Iván Abril Palma. SYNC-20261206-QEA-READABILITY. Planes preparados en 07b84358bd9b7ae2997d482f7992ab29da5c348c y 26f3c105ad243fb60a8410d1452320035c5f714e; incorporados tras cotejo literal y visual.


## Pasada narrativa incorporada — QEA-T084

Valid credentials,correct local executions and current versions lead into the changed dependency. The narrative connects seeing the failure coming with the information and qualified response that make the warning usable.

Edición vigente: [v0.12](https://docs.google.com/document/d/1xJtl0W8uxvF-B7RkM6VW5f20ZtMnGiqI63AI6X22BZs/edit). Predecesor auténtico íntegro: [v0.11](https://docs.google.com/document/d/1MDAEYcsnelG4epoYhshPJD2F3dqgSR8oHUUycTJKvXY/edit). Los ocho pasajes y el identificador de edición quedan aplicados. El historial y la preparación pasan completos al anexo de procedencia ya existente; no se pierde su texto,atribución o enlace.

**Contraste de fidelidad:** The observation cutoff,alert burden,timely availability,conditional error and qualified response remain explicit. Constructed recovery and the next prospective empirical test retain their distinct status.

Los textos antes/aplicado completos y la reubicación exacta se conservan en el [historial de incorporación](REVISION_HISTORY.md#pasada-narrativa-incorporada--qea-t084). La cola activa no contiene pares pendientes de esta tanda. Prioridad Primera; impacto esperado Alto en interés y continuidad de lectura; riesgo Bajo de contenido,con cotejo completo y verificación de fuentes y objetos; esfuerzo Medio de redacción y Alto de validación/exportación. No se altera el resultado científico.

AGENT-IVAN-CODEX-QEA-NARRATIVE-20261206. QEA-T084. Iván Abril Palma. SYNC-20261206-QEA-NARRATIVE.


## Fidelidad y acabado editorial incorporados — QEA-T085

La alerta mantiene evidencia anterior al corte, adquisición, calidad de fuente, calibración y respuesta cualificada a tiempo; predecir y prevenir siguen siendo objetos distintos. El mensaje de apertura conserva tesis, aportación específica e idea que debe retener el lector.

Edición vigente: [v0.13](https://docs.google.com/document/d/1mhID9OPbQqDDC4zkmMsnvoCYRbkdOveDGaj3u7KLqrg/edit). Predecesor íntegro: [v0.12](https://docs.google.com/document/d/1xJtl0W8uxvF-B7RkM6VW5f20ZtMnGiqI63AI6X22BZs/edit), conservado en old. Se han aplicado los 2 pares de texto de este documento, su jerarquía editorial y el pie de identificación. Los pares completos y el formato antes/después están en el [historial acumulativo](REVISION_HISTORY.md#fidelidad-y-acabado-editorial-incorporados--qea-t085). No quedan pares T085 pendientes en esta VNext.

El cuerpo coincide con las sustituciones previstas; figuras, tablas, notas, subíndices y destinos de enlace se conservan. La edición forma parte del cotejo de 176 páginas, con lectura visual de todas las páginas y apertura ampliada. Prioridad Primera; impacto Alto en claridad y presentación; riesgo Bajo de contenido y Medio de paginación, verificado; esfuerzo Alto de validación. Los preparados anteriores siguen visibles en los commits e0566cc4a208633b732bdfb174a17cad56638ddf, 5640aacb1960211bf24f13f1ec750c5a7c26485c y b8331ed89358dd82c184a8eb0ccc2db69f68049e.

AGENT-IVAN-CODEX-QEA-EDITORIAL-PREMIUM-20261206. QEA-T085. Iván Abril Palma. SYNC-20261206-QEA-PREMIUM. Revisión serial de fidelidad y edición.


## Composición premium aplicada — QEA-T087

6 de diciembre de 2026. Edición v0.14: [PDF completo](P7-R3_Prospective_Warning_Frontiers_v0.14.pdf), [DOCX editable](P7-R3_Prospective_Warning_Frontiers_v0.14.docx), [fuente nativa actual](https://docs.google.com/document/d/1Svm1qOY07EM5rIhUQJgTvUykGrJY9uDeT_rU89GuXP8/edit). Se conserva el [predecessor auténtico v0.13](https://docs.google.com/document/d/1mhID9OPbQqDDC4zkmMsnvoCYRbkdOveDGaj3u7KLqrg/edit) con su identidad original.

La tesis y la aportación existentes quedan reunidas en un recuadro de apertura. Los resultados seleccionados se distinguen con una regla lateral discreta; las tablas usan cabecera oscura, filas alternas y cabecera repetida; las figuras mantienen su relación con las leyendas. Se revisó el PDF completo y se comprobó la igualdad del cuerpo científico, tablas, figuras, notas, subíndices y destinos de enlaces. Los únicos reemplazos de texto identifican la nueva edición en la apertura y el pie.

Los pares literales y los estilos anteriores/posteriores aplicados pasan al [historial acumulativo](REVISION_HISTORY.md#premium-composition--qea-t087). Esta tanda está aplicada y verificada; no queda en la cola pendiente. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Autor/revisor de esta pasada: AGENT-IVAN-CODEX-QEA-PREMIUM-LAYOUT-20261206 (misma revisión serial, no auditor independiente). Iván Abril Palma. QEA-T087. SYNC-20261206-QEA-PREMIUM-LAYOUT.


## Ayudas visuales científicas aplicadas — QEA-T088

6 de diciembre de 2026. Edición v0.15: [PDF completo](P7-R3_Prospective_Warning_Frontiers_v0.15.pdf), [DOCX editable](P7-R3_Prospective_Warning_Frontiers_v0.15.docx), [fuente nativa actual](https://docs.google.com/document/d/1kNOylHXRWuWS69BWTZlC5iwfb3Iunt8-b87XuTYZjlE/edit). El [predecessor auténtico v0.14](https://docs.google.com/document/d/1Svm1qOY07EM5rIhUQJgTvUykGrJY9uDeT_rU89GuXP8/edit) conserva su identidad y contenido.

Cuatro figuras reconstruidas y un nuevo panel que relaciona 738 episodios de fallo con el tráfico esperado a distintas prevalencias. 5 figuras en 36 páginas. Los rótulos científicos originales se conservan. Se publican [maestros SVG y PNG](reproduction/visual-edition/figure-manifest.json), especificaciones y generación reproducible.

Cuerpo científico exacto respecto al predecessor salvo el identificador de edición y el nuevo pie de figura documentado; tablas, notas, expresiones y destinos de enlaces conservados. Se revisó visualmente el PDF completo. Google exporta las imágenes a 2048 píxeles de ancho: se comprobó su contenido tras ese remuestreo; los maestros PNG conservan 2400 píxeles y los SVG son vectoriales.

El plan literal antes/después, el inventario y su comprobación pasan al [historial acumulativo](REVISION_HISTORY.md#scientific-visual-edition--qea-t088). Tanda aplicada y verificada; no queda como propuesta pendiente. Las demás auditorías y propuestas permanecen. Autor/revisor: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206, revisión serial del mismo agente. Iván Abril Palma. QEA-T088. SYNC-20261206-QEA-SCIENTIFIC-VISUALS.


## Calidad de lectura y ejemplos ejecutables aplicados — QEA-T090

6 de diciembre de 2026. **Aplicado y verificado en v0.16.** [PDF completo](P7-R3_Prospective_Warning_Frontiers_v0.16.pdf) · [DOCX editable](P7-R3_Prospective_Warning_Frontiers_v0.16.docx) · [fuente nativa actual](https://docs.google.com/document/d/1Jcpf0uj3FRTLz8wCSYsYGCrl8qS3RqYiZ99TFLfYJIs/edit?usp=drivesdk). Se conserva el [predecessor auténtico v0.15](https://docs.google.com/document/d/1kNOylHXRWuWS69BWTZlC5iwfb3Iunt8-b87XuTYZjlE/edit) íntegro y con su identidad original.

Explains posterior priority and robust policy/certificate; reconstructs four acquisition–sensitivity points at the same 1% alert load.

Revisión completa de 37 páginas y 5 figuras. El código incluido en el artículo se extrajo del DOCX y se ejecutó de nuevo; coincide literalmente con su [programa publicado](reproduction/reader-lab/r3.py) y reproduce el resultado esperado. El bloque completo queda en una sola página. Tablas, notas, fórmulas, subíndices y destinos de enlaces previos conservados; el cuerpo coincide exactamente con los reemplazos y adiciones documentados. Se revisó visualmente la paginación final y se corrigieron los detalles de tamaño o flujo indicados en el plan.

Los pares completos de texto, código y formato aplicados están en el [historial acumulativo](REVISION_HISTORY.md#reader-quality-and-executable-examples--qea-t090); los resultados comunes y las comprobaciones están en el [informe reproducible](reproduction/reader-lab/execution_report.json). Las propuestas de esta tanda han salido de la cola pendiente: no queda una aplicación T090 por realizar. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Prioridad Primera; impacto Alto en comprensión y reproducibilidad; riesgo Bajo de contenido y Medio de paginación, comprobado; esfuerzo Alto de validación.

Iván Abril Palma. AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206. Revisión serial del mismo agente. QEA-T090. SYNC-20261206-QEA-FIGURE-READABILITY.


## Acabado de producción editorial — QEA-T091 — preparado

6 de diciembre de 2026. Edición v0.16; fuente actual [documento nativo](https://docs.google.com/document/d/1Jcpf0uj3FRTLz8wCSYsYGCrl8qS3RqYiZ99TFLfYJIs/edit), revisión AHj4eMTdPHDJwi6bzehG22eqCqlGVfhy1_hMECV6w6KrkFdas0S0dRDVRfnaIK5rS8V5qbnprCxQb3nV1ONCJOK8ynnxmGH4DepOvWUswn0. Instrucción de Iván: acabado hiper premium, legible y profesional. Cambios sólo de presentación; la edición y todos los cuerpos científicos conservan su texto. Prioridad Primera; impacto Alto en orientación y lectura; riesgo Bajo de contenido y Medio de composición, con comprobación PDF/DOCX; esfuerzo Medio de validación. Publicación e incorporación autorizadas. El commit 32a5052f1c0929db519ae3e7520f40624cbfd130 preserva exactamente los PDF/DOCX y esta VNext anteriores. Se trabaja en las mismas identidades y nombres, sin nuevas versiones ni copias de artículos.

### Cabecera breve

**Antes:** no hay cabecera predeterminada. El cuerpo y el pie existentes no se sustituyen.

**Después — texto completo añadido a la cabecera:**

```text
R3: Prospective warning frontiers
```

Formato: 8,5 pt, color gris azulado, una regla inferior fina. Margen de cabecera 24 pt; márgenes de cuerpo intactos. Es orientación de lectura, sin marca de revista o credencial añadida.

### Código: mismo texto, nueva presentación

**Texto antes — completo**

```python
"""Selective context queries: exact joint-law accounting in both modes."""
from fractions import Fraction as Q
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

p, cost = Q(1, 100), Q(1)
mass = [p, p, 1-2*p]
rows = []
for budget in [Q(0), Q(1, 100), Q(2, 125), Q(1, 50)]:
    query = min(Q(1), budget/(2*p*cost))
    sensitivities = []
    for mode in (0, 1):
        # The query returns the source mode before the forecast cutoff.
        alert = [(1-query)/2 + query*(cell == mode)
                 if cell < 2 else Q(0) for cell in range(3)]
        detected = mass[mode]*alert[mode]
        load = sum(weight*alarm for weight, alarm in zip(mass, alert))
        false_mass = load - detected
        assert load == p and false_mass/(1-p) <= Q(1, 100)
        sensitivities.append(detected/p)
    value = min(sensitivities)
    assert value == min(Q(1), Q(1, 2) + budget/(4*p*cost))
    rows.append({"expected_query_cost": str(2*p*cost*query),
                 "worst_mode_sensitivity": str(value),
                 "alert_load": str(p)})
assert rows[-1]["worst_mode_sensitivity"] == "1"
print(json.dumps(rows))
```

**Texto después — completo, idéntico**

```python
"""Selective context queries: exact joint-law accounting in both modes."""
from fractions import Fraction as Q
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

p, cost = Q(1, 100), Q(1)
mass = [p, p, 1-2*p]
rows = []
for budget in [Q(0), Q(1, 100), Q(2, 125), Q(1, 50)]:
    query = min(Q(1), budget/(2*p*cost))
    sensitivities = []
    for mode in (0, 1):
        # The query returns the source mode before the forecast cutoff.
        alert = [(1-query)/2 + query*(cell == mode)
                 if cell < 2 else Q(0) for cell in range(3)]
        detected = mass[mode]*alert[mode]
        load = sum(weight*alarm for weight, alarm in zip(mass, alert))
        false_mass = load - detected
        assert load == p and false_mass/(1-p) <= Q(1, 100)
        sensitivities.append(detected/p)
    value = min(sensitivities)
    assert value == min(Q(1), Q(1, 2) + budget/(4*p*cost))
    rows.append({"expected_query_cost": str(2*p*cost*query),
                 "worst_mode_sensitivity": str(value),
                 "alert_load": str(p)})
assert rows[-1]["worst_mode_sensitivity"] == "1"
print(json.dumps(rows))
```

Formato posterior: fondo claro, regla lateral de 1,5 pt y colores discretos para palabras reservadas, cadenas, comentarios y números; Consolas 9 pt, espacios e interlineado actuales intactos. Los rangos se calculan con el tokenizador de Python y posiciones UTF-16.

### Referencias y notas: sangría de continuidad

Se alinean las continuaciones de 17 párrafos bibliográficos manuales y 14 párrafos de notas; las listas nativas ya sangradas mantienen su formato. Autores, títulos, años, DOI, vínculos y números permanecen literalmente iguales.

**Antes y después completos de cada pasaje y formato (el campo text es idéntico en ambos):**

```json
{
  "header": {
    "before": null,
    "after": "R3: Prospective warning frontiers",
    "margin_before": {
      "magnitude": 36,
      "unit": "PT"
    },
    "margin_after": {
      "magnitude": 24,
      "unit": "PT"
    }
  },
  "references": [
    {
      "start": 90088,
      "end": 90308,
      "text": "[1] Jerzy Neyman and Egon S. Pearson. “On the Problem of the Most Efficient Tests of Statistical Hypotheses.” Philosophical Transactions of the Royal Society A 231 (1933): 289–337. https://doi.org/10.1098/rsta.1933.0009\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 90308,
      "end": 90470,
      "text": "[2] Philip Hall. “On Representatives of Subsets.” Journal of the London Mathematical Society s1-10, no. 1 (1935): 26–30. https://doi.org/10.1112/jlms/s1-10.37.26\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 90470,
      "end": 90680,
      "text": "[3] Wassily Hoeffding. “Probability Inequalities for Sums of Bounded Random Variables.” Journal of the American Statistical Association 58, no. 301 (1963): 13–30. https://doi.org/10.1080/01621459.1963.10500830\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 90680,
      "end": 90916,
      "text": "[4] Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei and Tal Schuster. “Conformal Risk Control.” ICLR (2024). https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 90916,
      "end": 91055,
      "text": "[5] Marten Scheffer et al. “Early-Warning Signals for Critical Transitions.” Nature 461 (2009): 53–59. https://doi.org/10.1038/nature08227\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 91055,
      "end": 91289,
      "text": "[6] Yohichi Suzuki, Shumpei Uno, Rudy Raymond, Tomoki Tanaka, Tamiya Onodera and Naoki Yamamoto. “Amplitude Estimation without Phase Estimation.” Quantum Information Processing 19 (2020): 75. https://doi.org/10.1007/s11128-019-2565-2\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 91289,
      "end": 91581,
      "text": "[7] Iván Abril Palma. Information Acquisition Frontiers for Safe and Effective Agentic Decisions. Public preprint v0.2 (2026). https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P5-R1_Information_Acquisition_Frontiers_v0.2.pdf\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 91581,
      "end": 91888,
      "text": "[8] Iván Abril Palma. Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery. Public preprint v0.2 (2026). https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P6-R2_Effective_Human_Contribution_v0.2.pdf\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 91888,
      "end": 92163,
      "text": "[9] GIUV QAVA, Universitat de València. Quantum Foundations of Trust in AI Agent Ecosystems. Provided working proposal v0.4, 1 December 2026; internal review draft. Named liaison: Joaquín Vila Antúnez. Source identified for provenance; no institutional adoption is asserted.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 92163,
      "end": 92327,
      "text": "[10] David Blackwell. “Equivalent Comparisons of Experiments.” Annals of Mathematical Statistics 24, no. 2 (1953): 265–272. https://doi.org/10.1214/aoms/1177729032\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 92327,
      "end": 92496,
      "text": "[11] Ronald A. Howard. “Information Value Theory.” IEEE Transactions on Systems Science and Cybernetics 2, no. 1 (1966): 22–26. https://doi.org/10.1109/TSSC.1966.300074\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 92496,
      "end": 92724,
      "text": "[12] Sirin Nitinawarat, George K. Atia and Venugopal V. Veeravalli. “Controlled Sensing for Multihypothesis Testing.” IEEE Transactions on Automatic Control 58, no. 10 (2013): 2451–2464. https://doi.org/10.1109/TAC.2013.2261188\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 92724,
      "end": 92908,
      "text": "[13] G. M. Molchan. “Strategies in Strong Earthquake Prediction.” Physics of the Earth and Planetary Interiors 61, nos. 1–2 (1990): 84–98. https://doi.org/10.1016/0031-9201(90)90097-H\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 92908,
      "end": 93100,
      "text": "[14] Peter J. Huber and Volker Strassen. “Minimax Tests and the Neyman-Pearson Lemma for Capacities.” The Annals of Statistics 1, no. 2 (1973): 251–263. https://doi.org/10.1214/aos/1176342363\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 93100,
      "end": 93290,
      "text": "[15] Aharon Ben-Tal and Arkadi Nemirovski. “Robust optimization – methodology and applications.” Mathematical Programming, Series B 92 (2002): 453–480. https://doi.org/10.1007/s101070100286\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 93290,
      "end": 93459,
      "text": "[16] H. W. Kuhn. “The Hungarian method for the assignment problem.” Naval Research Logistics Quarterly 2, nos. 1–2 (1955): 83–97. https://doi.org/10.1002/nav.3800020109\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 93459,
      "end": 93697,
      "text": "[17] D. G. Horvitz and D. J. Thompson. “A Generalization of Sampling Without Replacement from a Finite Universe.” Journal of the American Statistical Association 47, no. 260 (1952): 663–685. https://doi.org/10.1080/01621459.1952.10483446\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    }
  ],
  "footnotes": [
    {
      "segmentId": "kix.fn1",
      "end": 217,
      "text": " Jerzy Neyman and Egon S. Pearson. “On the Problem of the Most Efficient Tests of Statistical Hypotheses.” Philosophical Transactions of the Royal Society A 231 (1933): 289–337. https://doi.org/10.1098/rsta.1933.0009\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "alignment": "START",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spacingMode": "NEVER_COLLAPSE",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "borderBetween": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderTop": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderBottom": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderLeft": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderRight": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "indentFirstLine": {
          "unit": "PT"
        },
        "indentStart": {
          "unit": "PT"
        },
        "indentEnd": {
          "unit": "PT"
        },
        "keepLinesTogether": false,
        "keepWithNext": false,
        "avoidWidowAndOrphan": true,
        "shading": {
          "backgroundColor": {}
        },
        "pageBreakBefore": false
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.fn2",
      "end": 159,
      "text": " Philip Hall. “On Representatives of Subsets.” Journal of the London Mathematical Society s1-10, no. 1 (1935): 26–30. https://doi.org/10.1112/jlms/s1-10.37.26\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "alignment": "START",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spacingMode": "NEVER_COLLAPSE",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "borderBetween": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderTop": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderBottom": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderLeft": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderRight": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "indentFirstLine": {
          "unit": "PT"
        },
        "indentStart": {
          "unit": "PT"
        },
        "indentEnd": {
          "unit": "PT"
        },
        "keepLinesTogether": false,
        "keepWithNext": false,
        "avoidWidowAndOrphan": true,
        "shading": {
          "backgroundColor": {}
        },
        "pageBreakBefore": false
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.fn3",
      "end": 207,
      "text": " Wassily Hoeffding. “Probability Inequalities for Sums of Bounded Random Variables.” Journal of the American Statistical Association 58, no. 301 (1963): 13–30. https://doi.org/10.1080/01621459.1963.10500830\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "alignment": "START",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spacingMode": "NEVER_COLLAPSE",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "borderBetween": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderTop": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderBottom": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderLeft": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderRight": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "indentFirstLine": {
          "unit": "PT"
        },
        "indentStart": {
          "unit": "PT"
        },
        "indentEnd": {
          "unit": "PT"
        },
        "keepLinesTogether": false,
        "keepWithNext": false,
        "avoidWidowAndOrphan": true,
        "shading": {
          "backgroundColor": {}
        },
        "pageBreakBefore": false
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.fn4",
      "end": 233,
      "text": " Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei and Tal Schuster. “Conformal Risk Control.” ICLR (2024). https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "alignment": "START",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spacingMode": "NEVER_COLLAPSE",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "borderBetween": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderTop": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderBottom": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderLeft": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderRight": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "indentFirstLine": {
          "unit": "PT"
        },
        "indentStart": {
          "unit": "PT"
        },
        "indentEnd": {
          "unit": "PT"
        },
        "keepLinesTogether": false,
        "keepWithNext": false,
        "avoidWidowAndOrphan": true,
        "shading": {
          "backgroundColor": {}
        },
        "pageBreakBefore": false
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.fn5",
      "end": 136,
      "text": " Marten Scheffer et al. “Early-Warning Signals for Critical Transitions.” Nature 461 (2009): 53–59. https://doi.org/10.1038/nature08227\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "alignment": "START",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spacingMode": "NEVER_COLLAPSE",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "borderBetween": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderTop": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderBottom": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderLeft": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderRight": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "indentFirstLine": {
          "unit": "PT"
        },
        "indentStart": {
          "unit": "PT"
        },
        "indentEnd": {
          "unit": "PT"
        },
        "keepLinesTogether": false,
        "keepWithNext": false,
        "avoidWidowAndOrphan": true,
        "shading": {
          "backgroundColor": {}
        },
        "pageBreakBefore": false
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.fn6",
      "end": 231,
      "text": " Yohichi Suzuki, Shumpei Uno, Rudy Raymond, Tomoki Tanaka, Tamiya Onodera and Naoki Yamamoto. “Amplitude Estimation without Phase Estimation.” Quantum Information Processing 19 (2020): 75. https://doi.org/10.1007/s11128-019-2565-2\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "alignment": "START",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spacingMode": "NEVER_COLLAPSE",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "borderBetween": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderTop": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderBottom": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderLeft": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "borderRight": {
          "color": {},
          "width": {
            "unit": "PT"
          },
          "padding": {
            "unit": "PT"
          },
          "dashStyle": "SOLID"
        },
        "indentFirstLine": {
          "unit": "PT"
        },
        "indentStart": {
          "unit": "PT"
        },
        "indentEnd": {
          "unit": "PT"
        },
        "keepLinesTogether": false,
        "keepWithNext": false,
        "avoidWidowAndOrphan": true,
        "shading": {
          "backgroundColor": {}
        },
        "pageBreakBefore": false
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.p3tszpd9ftqm",
      "end": 180,
      "text": " G. M. Molchan, “Strategies in Strong Earthquake Prediction,” Physics of the Earth and Planetary Interiors 61, nos. 1–2 (1990): 84–98. https://doi.org/10.1016/0031-9201(90)90097-H\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spaceBelow": {
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.871ril6wu8kk",
      "end": 165,
      "text": " Ronald A. Howard, “Information Value Theory,” IEEE Transactions on Systems Science and Cybernetics 2, no. 1 (1966): 22–26. https://doi.org/10.1109/TSSC.1966.300074\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spaceBelow": {
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.o47qn6goh1z2",
      "end": 326,
      "text": " Sirin Nitinawarat, George K. Atia and Venugopal V. Veeravalli, “Controlled Sensing for Multihypothesis Testing,” IEEE Transactions on Automatic Control 58, no. 10 (2013): 2451–2464, https://doi.org/10.1109/TAC.2013.2261188 . Authors' published paper: https://vvv.ece.illinois.edu/papers/journal/niti-atia-veer-tac-2013.pdf .\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spaceBelow": {
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.5okxsgfugm1q",
      "end": 160,
      "text": " David Blackwell, “Equivalent Comparisons of Experiments,” Annals of Mathematical Statistics 24, no. 2 (1953): 265–272. https://doi.org/10.1214/aoms/1177729032\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spaceBelow": {
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.1p5bl0r5jg4z",
      "end": 377,
      "text": " Peter J. Huber and Volker Strassen, “Minimax Tests and the Neyman-Pearson Lemma for Capacities,” The Annals of Statistics 1, no. 2 (1973): 251–263, https://doi.org/10.1214/aos/1176342363 . Aharon Ben-Tal and Arkadi Nemirovski, “Robust optimization – methodology and applications,” Mathematical Programming, Series B 92 (2002): 453–480, https://doi.org/10.1007/s101070100286 .\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spaceBelow": {
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.w5yx4ocwodkr",
      "end": 352,
      "text": " D. G. Horvitz and D. J. Thompson, “A Generalization of Sampling Without Replacement from a Finite Universe,” Journal of the American Statistical Association 47, no. 260 (1952): 663–685, https://doi.org/10.1080/01621459.1952.10483446 . Original paper: https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf .\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spaceBelow": {
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.c1x16nj2ez1q",
      "end": 249,
      "text": " H. W. Kuhn, “The Hungarian method for the assignment problem,” Naval Research Logistics Quarterly 2, nos. 1–2 (1955): 83–97, https://doi.org/10.1002/nav.3800020109 . Original paper: https://www.math.u-szeged.hu/~hajnal/courses/BSc_Opkut/Kuhn.pdf .\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spaceBelow": {
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.tldezvpzl5bv",
      "end": 801,
      "text": " Iván Abril Palma, “Why Selection Cannot See It,” Informational Friction, §§2–4, retained author HTML; and “How to Measure the Cost of Not Knowing,” The Cost of Clarity, Paper 5, retained author Markdown, 19 June 2026. The first motivates a map–flow diagnostic; the second separates the sampled found set from the undiscovered set. Proposition 5 gives the explicit finite-frame sampling proof and constructed budget calculation. No empirical finding is transferred between the two programmes. Sources: https://tegrity.ai/why-selection-cannot-see-it/ ; https://tegrity.ai/how-to-measure-the-cost-of-not-knowing/ . Exact reconstruction: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/tegrity-articles/verify_additions.py\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT",
        "spaceBelow": {
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    }
  ],
  "code_format_before": [
    {
      "start": 82124,
      "end": 82199,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82199,
      "end": 82235,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82235,
      "end": 82247,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82247,
      "end": 82248,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82248,
      "end": 82266,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82266,
      "end": 82333,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82333,
      "end": 82334,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82334,
      "end": 82360,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82360,
      "end": 82381,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82381,
      "end": 82391,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82391,
      "end": 82445,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82445,
      "end": 82486,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82486,
      "end": 82509,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82509,
      "end": 82533,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82533,
      "end": 82605,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82605,
      "end": 82657,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82657,
      "end": 82718,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82718,
      "end": 82760,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82760,
      "end": 82831,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82831,
      "end": 82868,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82868,
      "end": 82927,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82927,
      "end": 82968,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82968,
      "end": 82999,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 82999,
      "end": 83058,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 83058,
      "end": 83119,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 83119,
      "end": 83174,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 83174,
      "end": 83214,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 83214,
      "end": 83263,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 83263,
      "end": 83287,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    }
  ],
  "code_text_styles_before": [
    {
      "start": 82124,
      "end": 82199,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82199,
      "end": 82235,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82235,
      "end": 82247,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82247,
      "end": 82248,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82248,
      "end": 82266,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82266,
      "end": 82333,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82333,
      "end": 82334,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82334,
      "end": 82360,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82360,
      "end": 82381,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82381,
      "end": 82391,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82391,
      "end": 82445,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82445,
      "end": 82486,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82486,
      "end": 82509,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82509,
      "end": 82533,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82533,
      "end": 82605,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82605,
      "end": 82657,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82657,
      "end": 82718,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82718,
      "end": 82760,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82760,
      "end": 82831,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82831,
      "end": 82868,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82868,
      "end": 82927,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82927,
      "end": 82968,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82968,
      "end": 82999,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 82999,
      "end": 83058,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 83058,
      "end": 83119,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 83119,
      "end": 83174,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 83174,
      "end": 83214,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 83214,
      "end": 83263,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 83263,
      "end": 83287,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    }
  ],
  "code_format_after": {
    "shading": {
      "backgroundColor": {
        "color": {
          "rgbColor": {
            "red": 0.9607843137254902,
            "green": 0.9686274509803922,
            "blue": 0.9764705882352941
          }
        }
      }
    },
    "borderLeft": {
      "color": {
        "color": {
          "rgbColor": {
            "red": 0,
            "green": 0.41568627450980394,
            "blue": 0.4588235294117647
          }
        }
      },
      "width": {
        "magnitude": 1.5,
        "unit": "PT"
      },
      "padding": {
        "magnitude": 4,
        "unit": "PT"
      },
      "dashStyle": "SOLID"
    }
  },
  "syntax_tokens": [
    {
      "start": 0,
      "end": 74,
      "kind": "string"
    },
    {
      "start": 75,
      "end": 79,
      "kind": "keyword"
    },
    {
      "start": 90,
      "end": 96,
      "kind": "keyword"
    },
    {
      "start": 106,
      "end": 108,
      "kind": "keyword"
    },
    {
      "start": 111,
      "end": 117,
      "kind": "keyword"
    },
    {
      "start": 124,
      "end": 126,
      "kind": "keyword"
    },
    {
      "start": 127,
      "end": 130,
      "kind": "keyword"
    },
    {
      "start": 146,
      "end": 151,
      "kind": "keyword"
    },
    {
      "start": 165,
      "end": 207,
      "kind": "string"
    },
    {
      "start": 222,
      "end": 223,
      "kind": "number"
    },
    {
      "start": 225,
      "end": 228,
      "kind": "number"
    },
    {
      "start": 233,
      "end": 234,
      "kind": "number"
    },
    {
      "start": 250,
      "end": 251,
      "kind": "number"
    },
    {
      "start": 252,
      "end": 253,
      "kind": "number"
    },
    {
      "start": 267,
      "end": 270,
      "kind": "keyword"
    },
    {
      "start": 278,
      "end": 280,
      "kind": "keyword"
    },
    {
      "start": 284,
      "end": 285,
      "kind": "number"
    },
    {
      "start": 290,
      "end": 291,
      "kind": "number"
    },
    {
      "start": 293,
      "end": 296,
      "kind": "number"
    },
    {
      "start": 301,
      "end": 302,
      "kind": "number"
    },
    {
      "start": 304,
      "end": 307,
      "kind": "number"
    },
    {
      "start": 312,
      "end": 313,
      "kind": "number"
    },
    {
      "start": 315,
      "end": 317,
      "kind": "number"
    },
    {
      "start": 339,
      "end": 340,
      "kind": "number"
    },
    {
      "start": 351,
      "end": 352,
      "kind": "number"
    },
    {
      "start": 389,
      "end": 392,
      "kind": "keyword"
    },
    {
      "start": 398,
      "end": 400,
      "kind": "keyword"
    },
    {
      "start": 402,
      "end": 403,
      "kind": "number"
    },
    {
      "start": 405,
      "end": 406,
      "kind": "number"
    },
    {
      "start": 417,
      "end": 480,
      "kind": "comment"
    },
    {
      "start": 499,
      "end": 500,
      "kind": "number"
    },
    {
      "start": 508,
      "end": 509,
      "kind": "number"
    },
    {
      "start": 550,
      "end": 552,
      "kind": "keyword"
    },
    {
      "start": 560,
      "end": 561,
      "kind": "number"
    },
    {
      "start": 562,
      "end": 566,
      "kind": "keyword"
    },
    {
      "start": 569,
      "end": 570,
      "kind": "number"
    },
    {
      "start": 572,
      "end": 575,
      "kind": "keyword"
    },
    {
      "start": 581,
      "end": 583,
      "kind": "keyword"
    },
    {
      "start": 590,
      "end": 591,
      "kind": "number"
    },
    {
      "start": 668,
      "end": 671,
      "kind": "keyword"
    },
    {
      "start": 686,
      "end": 688,
      "kind": "keyword"
    },
    {
      "start": 752,
      "end": 758,
      "kind": "keyword"
    },
    {
      "start": 769,
      "end": 772,
      "kind": "keyword"
    },
    {
      "start": 785,
      "end": 786,
      "kind": "number"
    },
    {
      "start": 795,
      "end": 796,
      "kind": "number"
    },
    {
      "start": 798,
      "end": 801,
      "kind": "number"
    },
    {
      "start": 879,
      "end": 885,
      "kind": "keyword"
    },
    {
      "start": 901,
      "end": 902,
      "kind": "number"
    },
    {
      "start": 907,
      "end": 908,
      "kind": "number"
    },
    {
      "start": 910,
      "end": 911,
      "kind": "number"
    },
    {
      "start": 923,
      "end": 924,
      "kind": "number"
    },
    {
      "start": 951,
      "end": 972,
      "kind": "string"
    },
    {
      "start": 978,
      "end": 979,
      "kind": "number"
    },
    {
      "start": 1012,
      "end": 1036,
      "kind": "string"
    },
    {
      "start": 1067,
      "end": 1079,
      "kind": "string"
    },
    {
      "start": 1090,
      "end": 1096,
      "kind": "keyword"
    },
    {
      "start": 1103,
      "end": 1104,
      "kind": "number"
    },
    {
      "start": 1106,
      "end": 1130,
      "kind": "string"
    },
    {
      "start": 1135,
      "end": 1138,
      "kind": "string"
    }
  ],
  "syntax_palette": {
    "keyword": {
      "red": 0,
      "green": 0.41568627450980394,
      "blue": 0.4588235294117647
    },
    "string": {
      "red": 0.28627450980392155,
      "green": 0.3843137254901961,
      "blue": 0.25882352941176473
    },
    "comment": {
      "red": 0.34901960784313724,
      "green": 0.396078431372549,
      "blue": 0.4588235294117647
    },
    "number": {
      "red": 0.396078431372549,
      "green": 0.3058823529411765,
      "blue": 0.5137254901960784
    }
  }
}
```

Se verificará cuerpo literal, tablas, figuras, notas, subíndices, enlaces y ejecución del código extraído. Revisión serial del mismo agente. Iván Abril Palma; AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; QEA-T091; SYNC-20261206-QEA-PRODUCTION-FINISH.
