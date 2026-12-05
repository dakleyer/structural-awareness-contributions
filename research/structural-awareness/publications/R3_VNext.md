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
