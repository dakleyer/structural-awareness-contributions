# R2 — Strengthening review and applied change record

**Edition: v0.2. Author: Iván Abril Palma, IMSV / Tegrity.AI. Review completed 6 December 2026.**

The strengthened article turns a qualified-capacity diagnosis into a constructive repair decision: choose the least-cost complete repair, certify its assignment and reserve, and test the delivered contribution at the receiving decision. The review preserves the original exact results and adds stronger mathematical statements and inspectable engineering examples.

[Complete paper](P6-R2_Effective_Human_Contribution_v0.2.pdf) · [Editable edition](P6-R2_Effective_Human_Contribution_v0.2.docx) · [Complete text](P6-R2_Effective_Human_Contribution_v0.2.md) · [R3 review](R3_VNext.md) · [Reproduction](reproduction/REPRODUCTION.md)

## Result and decisions

The main additions are exact minimum-cost qualified recovery with an equal-valued flow dual; sharp reserve against arbitrary slot losses; repair-cost bounds under unresolved eligibility; sharp whole-schedule execution assurance; sharp finite and population causal identified sets from all-treated outcomes; and the two distinct oracle discovery endpoints. The examples show why cheap generic expansion can leave the binding cut unresolved, why evidence timing matters and why the repair's own overhead must be charged.

The fixed-scope matching theorem remains an application of classical Hall and flow theory. The contribution is the qualified intervention contract and the recovery/evidence design built around it. The causal and oracle results now state sharper, quantitative conclusions instead of leaving those issues at counterexamples.

## Five review perspectives and reconciliation

Five separate OpenAI Codex agent tasks reviewed the manuscripts: mathematical foundations; engineering and research design; external literature and attribution; independent finite reconstruction; and exposition and scientific positioning. These are author-side agent reviews, with the human author retaining scientific responsibility.

| Perspective | Finding | Incorporated response |
|---|---|---|
| Mathematics | Cost must target all deficient cuts; a schedule-level guarantee differs from marginal route guarantees. The oracle endpoint changes if an untested final answer is allowed. | Exact minimum-cost-flow result and dual; Hall-cut criterion; sharp loss reserve; conditional union bound; both oracle frontiers. |
| Engineering | A nominal edge or released hour must become an actual timely qualified opportunity and be used at the receiver. | Executable assessment/reservation/requalification cycle; evidence-expiry example; full-cost repair and uptake experiment. |
| External research | Matching, causal bounds and capacity-constrained expert allocation have strong primary neighbours. | Ford–Fulkerson and Manski at substantive use; DeCCaF corrected to its TMLR publication; OpenL2D benchmark status preserved. |
| Finite reconstruction | New mathematical statements need checks distinct from the original verifier. | Independent exhaustive assignment versus min-cost flow, subset checks, counterfactual completions and prior-weighted oracle tests in the published companion program. |
| Exposition | The reader needs a design procedure and a concrete benefit, rather than a list of cautions. | Results-led abstract, least-cost two-group example, explicit repair sequence, stronger discussion and conclusion. |

Reconciliation retained the exact claims and constructive examples. It did not add a generic headline about human superiority or a quantum advantage. A suggested clinical trial citation was not added because it would not directly establish the present scheduling contract; the paper instead states its own testable research design.

## Cross-reading with R3

R2 supplies qualified slots and repair certificates; R3 supplies alert demand and a pre-cutoff observation decision. R3 §6.5 quantifies the receiving bottleneck using a 100-episode batch: 60% statistical sensitivity becomes about 38.04% pooled completed qualified detections with one shared slot. This does not change R2's slot theorem or imply an intervention effect. Both papers now separate a feasible assignment, actual execution, receiving uptake and causal outcome.

The repair cost κ_m in R2 is charged slot-activation cost for a target cardinality. The conditional query cost κ_x and expected budget B_obs in R3 belong to information acquisition. They are separate resource contracts. Both papers charge processing and useful timing rather than treating an information query or released hour as free.

## Sources and reading scope

- Hall's matching theorem and Ford–Fulkerson flow theory retain their original attribution. The added cost result is supported by Ford and Fulkerson, *A Primal–Dual Algorithm for the Capacitated Hitchcock Problem*, NRLQ 4(1), 1957, 47–54, [DOI](https://doi.org/10.1002/nav.3800040109), and the [RAND RM-1798 source record](https://www.rand.org/pubs/research_memoranda/RM1798.html). No external implementation was imported.
- Manski, *Nonparametric Bounds on Treatment Effects*, AER 80(2), May 1990, 319–323: [paper](https://ipcid.org/evaluation/outros_temas/Manski%20-%20Nonparametric%20Bounds.pdf). The article proves its finite binary identified set and distinguishes it from the population interval.
- Alves and colleagues, *Cost-Sensitive Learning to Defer to Multiple Experts with Workload Constraints*, TMLR, July 2024: [publication](https://openreview.net/forum?id=TAvGZm2Rqb), [authors' published PDF](https://research.feedzai.com/oshuzuxa/2024/08/Alves_Cost_Sensitive_Learning_TMLR_2024.pdf). The review read the published mathematical formulation and capacity/cost allocation sections. Its allocation methodology is a reusable neighbour; no code or data was copied.
- Alves and colleagues, OpenL2D, Scientific Data 12:506, 23 April 2025: [publisher](https://doi.org/10.1038/s41597-025-04664-y). The source's expert predictions are synthetic; the citation supplies a benchmark route, not a human trial for R2.
- Internal source cut remains commit 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. The four Theme 16 comments, 01K profile and reusable component retain their identified text, definitions and source links.

Original article text and the new companion code are released under the repository CC BY-SA 4.0 terms with attribution. External publications retain their own text, code and data rights; this edition cites and derives its own finite proofs without importing their software, data or figures.

## Verification and preservation

The companion [verifier](reproduction/R2/verify_r2_strengthening.py) and [report](reproduction/R2/r2_strengthening_report.json) check 1,536 weighted eligibility graphs; 2,048 activation/cut cases; 27,648 cost-monotonicity comparisons; 5,460 binary causal completions; 70 prior/budget oracle cases; and 221 feasible robustness graphs with 3,536 slot-loss subsets. All checks passed. The two-group cost curve is (0,0,0,1,4). The general statements have proofs in the paper.

The original v0.1 manuscript remains at its original Drive identity and its public PDF/DOCX remain unchanged. The v0.2 body is checked against the exact ordered substitutions below; every untouched body character and table cell is retained. The two original figures and ten source notes are retained, one bibliographic note is corrected and two primary-source notes are added. The complete v0.2 exports contain one 36-cell table, two figures and twelve native footnotes.

## Applied changes — no ready editorial item left pending

Each record contains the complete affected old passage and the complete replacement. Ratings describe the expected benefit and the review/maintenance burden of the change, not measured operational efficacy. All changes below were authorized by the author's instruction to strengthen both papers and publish the grounded improvements. No field experiment, external submission or source-corpus rewrite is included.

### R2-S01 — Lead with exact repair and sharp evidence results

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Make the new constructive results and decision sequence explicit in the abstract.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Human oversight becomes effective when qualified judgment can reach a decision in time, when the record shows what the review contributed, and when the architecture preserves the capacity needed for that contribution. We develop an engineering account that connects these three conditions. A qualified intervention graph represents competence, applicable authority, sufficient information, non-overlapping human service and useful deadlines. In a declared unit-review model, a Hall-deficiency certificate gives the exact maximum number of interventions that can be served and identifies bottlenecks hidden by aggregate headcount. A two-graph construction preserves unresolved eligibility and separates established feasibility from proven infeasibility. A contribution record then distinguishes the review performed, its uptake by the receiving decision and a causal comparison with a frozen alternative. We prove that approval logs alone do not identify causal contribution, and give a randomized estimand and a bounded discovery–verification example. Finally, task-level accounting connects avoidable compensatory work to the specific qualified capacity that an architectural intervention can release. Exact constructed examples show why freeing generic time can leave a critical bottleneck unchanged while targeted recovery restores the complete intervention set. Exhaustive finite computations corroborate the graph, uncertainty and attribution results. The resulting method turns human oversight into an auditable design question: which interventions are feasible, what was delivered, and what change actually improves the decision process.
```

**Text after — complete applied replacement**

```text
Effective human contribution can be designed, allocated and tested through a concrete intervention contract. We give an exact route from required judgment to qualified service, least-cost architectural repair and evidence of what the review changed. A Hall-deficiency certificate determines attainable intervention coverage, and a minimum-cost flow identifies the cheapest independently costed repair that restores the complete obligation set. Known and possible eligibility graphs provide matching lower and upper repair-cost bounds. The minimum Hall slack quantifies tolerance to arbitrary slot losses; conditional failure bounds qualify whole-schedule execution. For contribution evidence, all-treated records yield a sharp finite set of compatible causal effects, while randomized comparison supplies an identified estimand. Two attained oracle frontiers distinguish locating a candidate from obtaining its validation. Constructed examples show why cheap generic expansion can leave the binding qualified cut unresolved and how targeted recovery changes that result. Exhaustive finite reconstruction checks allocation, cost, uncertainty and attribution. The method gives a usable sequence: certify the intervention path, select a complete repair, reserve its resources and measure the delivered review, receiving uptake and useful outcomes.
```

### R2-S02 — State the executable repair procedure

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Replace a list of concepts with a procedure tied to proofs and observable endpoints.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
This article contributes a decision contract that makes intervention feasibility, contribution evidence and architectural recovery separately inspectable and jointly usable. Its formal core applies classical matching and causal-inference tools to that contract. The exact qualified-capacity certificate identifies which group of obligations cannot be covered; the uncertainty construction states what missing evidence prevents a conclusion; and the recovery analysis directs effort to the bottleneck whose repair changes feasible delivery. The paper also supplies a concrete record and study design for testing whether human review changed a decision, rather than treating an unusual answer or a signature as that test.
```

**Text after — complete applied replacement**

```text
This article contributes a decision contract that makes intervention feasibility, contribution evidence and architectural recovery separately inspectable and jointly usable. Its formal core applies classical matching and causal-inference tools to that contract. The paper turns those questions into a repair procedure: retain a complete assignment or a deficient-set certificate; identify which unresolved qualification facts can change the verdict; choose a qualified repair at the lowest charged cost under the unchanged outcome contract; and follow the recovered slots through performed review, receiving uptake and scored outcomes. An assignment and an equal-valued cost certificate make the resource decision checkable before implementation. The paper also supplies a concrete record and study design for testing whether human review changed a decision, rather than treating an unusual answer or a signature as that test.
```

### R2-S03 — Close assessment, reservation and requalification

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Turn the capacity certificate into an implementable assessment cycle with preserved authority and physical identity.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
A feasible assignment is an injective map from the served obligations into their eligible slots. It provides a schedule witness, not a prediction that every reviewer will reason correctly. Each edge carries the supporting source snapshot, timing proof class, authority scope and validity conditions. The receiver checks that those conditions support its own decision and endpoint.
```

**Text after — complete applied replacement**

```text
A feasible assignment is an injective map from the served obligations into their eligible slots. It provides a schedule witness, not a prediction that every reviewer will reason correctly. Each edge carries the supporting source snapshot, timing proof class, authority scope and validity conditions. The receiver checks that those conditions support its own decision and endpoint.
An executable assessment cycle materializes each obligation and its input version, competence, authority validity, release time, useful effect deadline, complete service duration and downstream effect bound. Construct both eligibility graphs from the same pool snapshot, preserving physical-person identity across role pools. For a selected matching, reserve the named intervals and attach the source snapshot, timing proof class and invalidation conditions. The receiver checks current applicability before admission. Record acknowledgement, completed examination, authorized application and useful effect separately. A changed input, authority, commitment or deadline reopens the remaining window.
```

### R2-S04 — Acquire evidence at the binding cut before its slots expire

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Quantify targeted information value and expiry using the existing eight-obligation model.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Evidence acquisition itself consumes time and work. A qualification obtained after the slot's start may no longer establish that slot. Recompute the graph against the remaining window and record the acquisition cost. This is the connection to R01: information can be the scarce resource that determines which apparently available human capacity can actually be used.
```

**Text after — complete applied replacement**

```text
Evidence acquisition itself consumes time and work. A qualification obtained after the slot's start may no longer establish that slot. Recompute the graph against the remaining window and record the acquisition cost. This is the connection to R01: information can be the scarce resource that determines which apparently available human capacity can actually be used.
The useful acquisition target is the unresolved fact that changes a binding neighbourhood. In the eight-obligation construction, four specialist slots are established and two further fixed slots, [5,10] and [10,15], depend on one unresolved authority record; both are five-minute opportunities and the inquiry has its own reserved resource. Evidence completed at minute 1 can establish both and raise known coverage from six to eight. Evidence completed at minute 6 cannot establish the already-started first slot, leaving coverage at seven. Resolving an unrelated general-pool fact leaves coverage at six. The acquisition plan compares the updated matching bounds after paying its own time and resource costs and removing opportunities that expire during the inquiry.
```

### R2-S05 — Certify whole-schedule timing at its actual assurance level

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Add a sharp result for the full selected schedule, rather than silently promoting per-edge assurance.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
No independence is required. A useful edge may be certified at the receiving assurance level when its start plus the summed bound fits the effect deadline and the declared total failure allowance is acceptable. Two marginal 95% timing bounds alone supply only a 90% guaranteed joint coverage by this argument. Deterministic slot reservations or a dependence-aware joint model can give a stronger witness. A review-completion estimate still needs the downstream effect allowance where the operation requires an effect.
```

**Text after — complete applied replacement**

```text
No independence is required. A useful edge may be certified at the receiving assurance level when its start plus the summed bound fits the effect deadline and the declared total failure allowance is acceptable. Two marginal 95% timing bounds alone supply only a 90% guaranteed joint coverage by this argument. Deterministic slot reservations or a dependence-aware joint model can give a stronger witness. A review-completion estimate still needs the downstream effect allowance where the operation requires an effect.
5.4 Sharp whole-schedule assurance
Let M be a complete matching selected using frozen pre-outcome information D. Suppose each chosen route has a conditional execution-failure bound P(failure on e | D) ≤ ε_e valid for that selection. Then
P(all selected interventions complete usefully | D) ≥ max{0,1−Σ_{e∈M} ε_e}.
Proof. A failure of complete useful execution lies in the union of the selected route failures. The conditional union bound proves the result. Its lower bound is sharp with only these marginal restrictions: disjoint failure events attain 1−Σ ε_e when the sum is at most one; failure events covering the whole probability space attain zero when the sum is at least one. □
Two individual 95% guarantees permit only 90% guaranteed joint completion, and eight permit only 60%. A complete matching certifies allocation; the conditional execution bounds certify the reliability claimed for that allocation. Deterministic reservations and stronger joint evidence can improve the latter certificate.
```

### R2-S06 — Quantify causal ambiguity with a sharp identified set

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Upgrade a counterexample to sharp finite and population bounds and identify what comparator evidence narrows them.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
A richer trace can establish what review was performed and what evidence entered the decision. Its causal interpretation still depends on the comparison assumptions. A supplied final answer's rarity or coherence cannot repair a missing counterfactual merely by being multiplied into a score. The constructive response is to specify the intervention and preserve an appropriate alternative process, rather than equating a signature with a contribution or equating agreement with an absence of thought.
```

**Text after — complete applied replacement**

```text
A richer trace can establish what review was performed and what evidence entered the decision. Its causal interpretation still depends on the comparison assumptions. A supplied final answer's rarity or coherence cannot repair a missing counterfactual merely by being multiplied into a score. The constructive response is to specify the intervention and preserve an appropriate alternative process, rather than equating a signature with a contribution or equating agreement with an absence of thought.
6.3 Proposition 3A — Sharp limits from all-treated outcomes
Suppose all N units receive the review process and their actual binary outcomes Y_i(1) are scored, with S₁=Σ_iY_i(1). Under the potential-outcome contract of Section 7, the exact compatible finite-population effects are
{(S₁−k)/N : k=0,…,N}.
Proof. The untreated binary outcomes have a sum k between zero and N. Every such k is attainable by assigning exactly k untreated outcomes equal to one, while leaving every observed treated outcome unchanged. □
Writing q=S₁/N, the interval [q−1,q] is the convex hull of that finite set, and both endpoints are attained. For N=4 and three treated successes the exact effects are −1/4, 0, 1/4, 1/2 and 3/4. Even complete treated success permits zero causal benefit. In a population-law formulation with observed treated mean q, the sharp identified interval is [q−1,q]. If independent comparator evidence bounds the untreated mean in [ℓ,u], it sharpens to [q−u,q−ℓ]. These are bounded-outcome identification results in the tradition of Manski. Scored useful outcomes establish q; an approval event alone does not. This makes the missing comparison quantitatively explicit.
```

### R2-S07 — Prove both discovery endpoints and their prior-weighted versions

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Resolve an endpoint ambiguity with two stronger sharp frontiers, including nonuniform priors.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
For any adaptive procedure allowed at most b distinct tests, with 0≤b≤M, discovery success is at most b/M; testing b distinct locations attains equality. Proof. Conditional on the world-independent random seed, consider the sequence of locations tested along the all-failure history. Only targets in that list can be found within b calls, and at most b of the M uniformly weighted worlds are in it. Averaging the seed gives the same bound. A supplied valid target requires one validation call. ∎
```

**Text after — complete applied replacement**

```text
For oracle-confirmed discovery, success requires a positive validity response. Any adaptive procedure allowed at most b distinct tests, with 0≤b≤M, succeeds with probability at most b/M; testing b distinct locations attains equality. If the endpoint instead allows one final untested candidate identification, the sharp success bound is min{1,(b+1)/M}.
Proof. Fix the world-independent random seed and follow the all-failure history. At most b locations are tested. Only targets in that list can produce a positive response. A final untested output can add at most one further successful world. Testing b distinct locations and returning another location after all failures attains the identification bound. With b=M−1, the last remaining location is identified with certainty; a positive oracle confirmation has a different endpoint. Averaging over the seed proves both bounds. For a known nonuniform prior, the corresponding optima are the sums of the b and min(M,b+1) largest target probabilities. A supplied valid target requires one validation call. □
The route comparison preserves the same endpoint and charges witness production or retrieval as well as validation. The two exact frontiers isolate what a supplied candidate changes without attributing a general complexity law to human thought.
```

### R2-S08 — Select a least-cost complete repair and certify its reserve

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Medium. Effort: Medium. Priority: First; strengthening batch.

Reason and expected benefit: Provide an exact optimization result, dual witness, two-cut counterexample, cost bounds under UNKNOWN and sharp slot-loss reserve.

Risk and affected dependencies: The mathematical statement changes the claims supported by the article; proofs, examples, notation, the companion checker and cross-references must remain consistent. Includes proof review, independent reconstruction, numerical/counterexample checks and maintenance of the companion result record.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
This gives a direct engineering criterion for selecting a repair. Release or create qualified time at a binding bottleneck; improve information or applicability so an existing slot becomes eligible; or redesign the service so the same required outcome needs less compensatory work. A different mandate or a weaker quality target is a different comparison. A mandatory new review can also remove usable time; its overhead is included before claiming preservation.
```

**Text after — complete applied replacement**

```text
This gives a direct engineering criterion for selecting a repair. Release or create qualified time at a binding bottleneck; improve information or applicability so an existing slot becomes eligible; or redesign the service so the same required outcome needs less compensatory work. A different mandate or a weaker quality target is a different comparison. A mandatory new review can also remove usable time; its overhead is included before claiming preservation.
9.2.1 Proposition 6A — Exact minimum-cost qualified recovery
Let S₀ be the existing slots and S₊ independently activatable candidate slots. The complete candidate calendar is physically compatible, eligibility is established, and activating a slot preserves the other admitted opportunities. Charge each candidate a nonnegative cost c_s in one declared unit, including its activation work; existing slots have incremental cost zero. For target cardinality m, define κ_m(E) as the least total slot cost of an eligible matching of size m, with +∞ when none exists.
κ_m(E) is the value of an integral minimum-cost flow: source→obligations→slots→sink, unit capacities, and cost c_s on slot→sink. Full recovery is feasible within budget B exactly when κ_|J|(E)≤B.
Proof. Every eligible matching gives a unit flow of the same cardinality and cost. Integral flow decomposition gives the converse. Unit capacities and integral network-flow constraints admit an integral optimum. Thus a least-cost flow is an executable assignment. This uses classical minimum-cost-flow theory, including Ford and Fulkerson's primal–dual allocation method. □
For full coverage, a cost certificate is
maximize Σ_i u_i−Σ_s v_s, subject to u_i−v_s≤c_s on eligible edges, v_s≥0 and u_i unrestricted.
A matching and feasible dual with the same value certify minimum repair cost. With fixed slots and costs and E⁻⊆E*⊆E⁺, κ_m(E⁺)≤κ_m(E*)≤κ_m(E⁻). Hence κ_m(E⁻)≤B establishes budget-feasible recovery, while κ_m(E⁺)>B rules it out; the remaining case preserves unresolved eligibility.
For activated candidates U⊆S₊, the equivalent full-recovery condition is |N₀(T)|+|N₊(T)∩U|≥|T| for every T⊆J. Original nondeficient sets cannot deteriorate under this extension, so every originally deficient set must receive its missing distinct neighbours.
Consider two A obligations and two B obligations, with one existing slot for each type. New slots A₁,A₂ each cost 1 and B₁ costs 3. The exact cost curve for serving m=0,…,4 is (0,0,0,1,4). Buying both A slots costs 2 and leaves the B pair with one neighbour, so maximum coverage remains three. Buying one A and one B slot costs 4 and covers all four. Set u=1 for each A obligation, u=3 for each B obligation, v=1 and 3 on the existing A and B slots, and v=0 on the candidates. The dual value is 8−4=4, matching that complete repair.

9.2.2 Corollary — Exact reserve against slot losses
For a nonempty obligation set with full coverage, let σ(E)=min_{∅≠T⊆J}(|N_E(T)|−|T|). Coverage survives every loss of at most r slots exactly when σ(E)≥r. The smallest number of slot losses that can destroy coverage is σ(E)+1.
Proof. Removing r slots reduces each neighbourhood by at most r, so Hall's inequalities remain valid when r≤σ. For a set attaining σ, removing σ+1 of its neighbours leaves only |T|−1 and destroys coverage. □
This certificate counts physical service opportunities. A person's absence can remove several correlated slots and must be represented by that resource group.

9.2.3 Shared architectural actions
Independently priced unit opportunities give the exact flow problem above. For a shared training action, a repair that changes several edges at once, overlapping calendars or common overhead, retain those dependencies in a finite catalogue of compatible changes. Recompute the complete post-change graph and charged cost for each admitted combination, retain complete-coverage candidates and compare their costs or Pareto set. Enumerating that declared finite catalogue gives a checkable choice; shared activation costs are represented explicitly rather than charged repeatedly to selected edges.
```

### R2-S09 — Charge the overhead of recovering capacity

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Make full-cost recovery concrete within the original eight-obligation construction.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
The base profile can be realized by two specialist reviewers with four five-minute opportunities each in a twenty-minute window, four of which are reserved for compensatory work. Releasing two of those reserved opportunities produces the six-slot specialist profile without changing the window. The extra-general scenario can instead add a general reviewer. Whether compensatory work is genuinely avoidable requires the separate counterfactual and measurement evidence; the constructed example assumes that classification rather than reporting an organisational HID measurement.
```

**Text after — complete applied replacement**

```text
The base profile can be realized by two specialist reviewers with four five-minute opportunities each in a twenty-minute window, four of which are reserved for compensatory work. Releasing two of those reserved opportunities produces the six-slot specialist profile without changing the window. The extra-general scenario can instead add a general reviewer. Whether compensatory work is genuinely avoidable requires the separate counterfactual and measurement evidence; the constructed example assumes that classification rather than reporting an organisational HID measurement.
The repair's own burden can determine whether recovery is complete. Releasing ten appropriately placed specialist person-minutes while adding five minutes of mandatory specialist validation yields one net five-minute slot and raises coverage from six to seven. Releasing fifteen such minutes with the same overhead yields two net slots and coverage eight. The matching witness retains their actual non-overlapping intervals; a net sum of fragmented or late minutes is not that witness.
```

### R2-S10 — Test the predicted repair path through receiver uptake

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Connect exact predictions to a realizable experiment without assuming a coverage gain is already a causal benefit.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
A preregistered study can compare architecture-only removal of ACW with the same repair plus deliberate rebuilding and reservation of qualified capability. Freeze task mix, decision rights, outcome criteria, measurement periods and source access. Record which slots and eligibility edges changed, and test the predicted bottleneck before examining the outcome. This separates a nominal reduction in hours from a usable intervention route.
```

**Text after — complete applied replacement**

```text
A preregistered study can compare architecture-only removal of ACW with the same repair plus deliberate rebuilding and reservation of qualified capability. Freeze task mix, decision rights, outcome criteria, measurement periods and source access. Record which slots and eligibility edges changed, and test the predicted bottleneck before examining the outcome. This separates a nominal reduction in hours from a usable intervention route.
Before implementation, publish the predicted path from the deficient obligation set through the slots or edges expected to change, charged repair cost and resulting coverage. Preserve a fixed set of required obligations as the denominator. The constructed test pattern predicts six served obligations after generic expansion, seven after one recovered specialist slot and eight after two. An operational study tests its own corresponding graph and scheduler predictions, then separately measures performed examinations, receiving uptake and useful effects. Loss at each link identifies a distinct repair target: qualification, allocation, uptake or causal mechanism.
```

### R2-S11 — Extend reconstruction to new results and disambiguate old checks

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Publish reproducible support for each new mathematical statement.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Finally, the supplied-witness illustration checks 46,232 combinations of candidate ordering and budget for M≤7. Every success fraction equals b/M. The executable source and JSON report state these scopes. They are new finite mathematical reconstructions by the drafting assistant, not a human-subject study, a calibration of human judgment or a production evaluation. The general claims are supported by the analytic arguments.
```

**Text after — complete applied replacement**

```text
Finally, the supplied-witness illustration checks 46,232 combinations of candidate ordering and budget for M≤7. Every oracle-confirmed success fraction equals b/M. The executable source and JSON report state these scopes. They are new finite mathematical reconstructions by the drafting assistant, not a human-subject study, a calibration of human judgment or a production evaluation. The general claims are supported by the analytic arguments.
The v0.2 companion verifier adds 1,536 weighted eligibility graphs, comparing exhaustive assignment with an independently implemented minimum-cost flow; 2,048 activation/cut cases; 27,648 cost-monotonicity comparisons; 221 feasible robustness graphs with 3,536 slot-loss subsets; 5,460 binary causal completions; and 70 prior/budget cases for both oracle endpoints. Its two-group repair has cost curve (0,0,0,1,4), with an equal-valued dual. The new report contains no failed check. These finite reconstructions support the stated models and leave the general proofs visible.
```

### R2-S12 — Present the strengthened engineering contribution

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: State the positive scientific thesis and what the reader can decide.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
The distinctive engineering result is a continuous assurance route from required human judgment through feasible allocation, documented examination, receiver uptake and bounded capacity recovery. The paper gives exact witnesses and falsifiers for the resource layer and a separately identified design for the contribution layer. It complements deferral optimization by making the assumptions and downstream use of a human route inspectable.
```

**Text after — complete applied replacement**

```text
The engineering result is an executable route from required judgment to qualified allocation, minimum-cost complete repair, performed examination, receiver uptake and scored outcomes. The slot graph gives an assignment, a deficient set, a repair-cost witness and a reserve certificate. Outcome records yield sharp attribution bounds; an identifying comparison then tests the contribution of the delivered process. Classical matching, flow and causal-inference tools make those certificates exact. The architectural contribution is their joint admissibility and recovery contract: the repair preserves the required authority, information, useful timing and outcome while directing effort to the constraint whose change can restore delivery.
```

### R2-S13 — Keep the programme current

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Align the companion relationship with the published, strengthened R3.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
R01 remains the companion on information acquisition frontiers. P1 studies the sufficiency of interfaces; P3 optimizes source acquisition; P4 concerns adaptive certification; and R3/P7 will study prospective alerts. R2 addresses qualified human contribution and capacity recovery. Existing author, collaborator and institutional records remain authoritative for their own contributions; this draft assigns no additional coauthors or affiliations.
```

**Text after — complete applied replacement**

```text
R01 remains the companion on information acquisition frontiers. P1 studies the sufficiency of interfaces; P3 optimizes source acquisition; P4 concerns adaptive certification; and R3/P7 develops prospective warning, selective pre-cutoff acquisition and qualified response. R2 addresses qualified human contribution and capacity recovery. Existing author, collaborator and institutional records remain authoritative for their own contributions; this draft assigns no additional coauthors or affiliations.
```

### R2-S14 — Conclude with the constructive recovery and evidence results

**Status: APPLIED in v0.2.** Expected impact: High. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Close on actionable results, without repeating procedural caveats.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
The qualified graph gives an exact intervention-capacity result in its unit-review model. Its deficient sets expose shortages that aggregate headcount conceals, and its known/possible versions preserve unresolved eligibility. Architectural recovery becomes precise when released capacity repairs the binding neighbourhood rather than merely increasing generic free time. Together with the contribution record and prospective comparison, these results support a stronger design objective: preserve scarce human judgment for the decisions where it can be applied, and demonstrate the improvement at the point where it matters.
```

**Text after — complete applied replacement**

```text
The qualified graph gives exact intervention coverage, sharp reserve against slot losses and the least cost of a complete independently priced repair. Known and possible versions preserve unresolved eligibility and its repair-cost interval. The recovered assignment can then be checked against whole-schedule execution bounds and followed through review and receiving uptake. Sharp causal identified sets and the prospective comparison state what the outcome evidence can establish. Together these results support a concrete design objective: preserve scarce qualified judgment for the decisions that require it, choose a complete repair with a matching cost certificate, and demonstrate the delivered contribution at the receiving decision.
```

### R2-S15 — Publish the current strengthened edition

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Identify the current public edition and preserved predecessor.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Working manuscript v0.1 | 5 December 2026 | R2, second additional article / programme P6
```

**Text after — complete applied replacement**

```text
Public preprint v0.2 | 6 December 2026 | R2, second additional article / programme P6
Strengthening review: five agent perspectives; applied changes and exact checks published with this edition. Predecessor v0.1 preserved under its original Drive identity.
```

### R2-S16 — Link the public programme

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Replace an archived working-index pointer with the public current programme.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Publication programme and companion manuscripts: https://docs.google.com/document/d/1VZ3ps1-9soZOs8lLxDirHBO4fiYH4YvuyohMOskE6Gc/edit?usp=drivesdk
```

**Text after — complete applied replacement**

```text
Publication programme and companion manuscripts: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md
```

### R2-S17 — Keep repair-cost and reserve units explicit

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Preserve source units and taxonomy for the added mathematics.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
D_t, C_t and A_t retain the source meanings of human-intelligence demand, effective capacity and applied human intelligence; G_t is their compatible-scale momentary shortfall. In the formal scheduling projection, J is the set of unit obligations; S is the set of non-overlapping qualified service slots; E is the established eligibility relation; ν(E) is the maximum served count; def(E) is unserved-count deficiency. E⁻ and E⁺ bound unresolved eligibility. None of ν, def or a local scheduling token replaces a human-intelligence unit or a canonical HID metric.
```

**Text after — complete applied replacement**

```text
D_t, C_t and A_t retain the source meanings of human-intelligence demand, effective capacity and applied human intelligence; G_t is their compatible-scale momentary shortfall. In the formal scheduling projection, J is the set of unit obligations; S is the set of non-overlapping qualified service slots; E is the established eligibility relation; ν(E) is the maximum served count; def(E) is unserved-count deficiency. E⁻ and E⁺ bound unresolved eligibility. None of ν, def or a local scheduling token replaces a human-intelligence unit or a canonical HID metric.
κ_m is the minimum charged repair cost for cardinality m in one declared cost unit; it does not replace C_t or any intelligence scale. σ(E) is a number of slots tolerable as arbitrary losses. ε_e is a conditional route-execution failure allowance. Their domains remain separate from the task-time ledger and the causal outcome scale.
```

### R2-S18 — Preserve provenance of the strengthened edition

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Keep the original contribution and predecessor visible.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Contribution QEA-C-R2-ARTICLE01 | Task QEA-T066 | AGENT-IVAN-CODEX-QEA-R2-ARTICLE-20261205 | Human sponsor Iván Abril Palma | 5 December 2026.
```

**Text after — complete applied replacement**

```text
Original manuscript: QEA-C-R2-ARTICLE01, QEA-T066, 5 December 2026. Strengthened edition: QEA-C-R2-STRENGTH02, QEA-T070, AGENT-IVAN-CODEX-QEA-R2R3-STRENGTH-20261205. Human author and sponsor: Iván Abril Palma. 6 December 2026. Predecessor v0.1: https://docs.google.com/document/d/1uVwn7LmmdAT24X64_CKM3f6DbqJo9KXeItfdunPFdtA/edit . Review and applied pairs accompany the public edition.
```

### R2-S19 — Connect every new result to its public reconstruction

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Give the complete paper direct public routes to the new verifier, report and applied review while retaining every existing source link.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1 identified appendix paragraph. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
Editable figure sources and plotting code: https://drive.google.com/drive/folders/19PYL3SwEG2Y4RQwHmal2ZBCCuZVaf927
```

**Text after — complete applied replacement**

```text
Editable figure sources and plotting code: https://drive.google.com/drive/folders/19PYL3SwEG2Y4RQwHmal2ZBCCuZVaf927
Public reproduction: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/REPRODUCTION.md
Strengthening verifier: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R2/verify_r2_strengthening.py
Exact strengthening report: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R2/r2_strengthening_report.json
Five-perspective review and applied before/after record: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/R2_VNext.md
```

### R2-N01 — Update the nearest published capacity-allocation source

**Status: APPLIED in v0.2.** Expected impact: Medium. Risk: Low. Effort: Low. Priority: First; strengthening batch.

Reason and expected benefit: Correct publication status and preserve the distinction between synthetic expert benchmarks and human trials.

Risk and affected dependencies: The main risk is stale edition, source or reproduction pointers, or an explanatory passage drifting from its supporting result. Includes checking the stated source, local context, cross-references and the final reading edition.

Source and location: R2 v0.1 footnote. Exact source match confirmed once before substitution; full-body readback checks the combined result. Editorial rationale and summaries were updated with the proved result. Decision: apply under Iván's instruction to strengthen both articles and publish the completed improvements.

**Text before — complete affected old passage**

```text
 Jean V. Alves et al., “Cost-Sensitive Learning to Defer to Multiple Experts with Workload Constraints,” preprint v3, August 19, 2024, https://arxiv.org/abs/2403.06906v3; Jean V. Alves et al., “A benchmarking framework and dataset for learning to defer in human-AI decision-making,” Scientific Data 12, 506 (2025), https://doi.org/10.1038/s41597-025-04664-y. Source records, abstract and capacity description read; no external code or synthetic expert data executed.
```

**Text after — complete applied replacement**

```text
 Jean V. Alves et al., “Cost-Sensitive Learning to Defer to Multiple Experts with Workload Constraints,” Transactions on Machine Learning Research (July 2024), https://openreview.net/forum?id=TAvGZm2Rqb ; authors' published PDF: https://research.feedzai.com/oshuzuxa/2024/08/Alves_Cost_Sensitive_Learning_TMLR_2024.pdf . Jean V. Alves et al., “A benchmarking framework and dataset for learning to defer in human-AI decision-making,” Scientific Data 12, 506 (April 23, 2025), https://doi.org/10.1038/s41597-025-04664-y . The expert predictions in those benchmarks are synthetic.
```

## Added primary-source footnotes

The existing anchor text is preserved; each addition is a native footnote reference at the end of that exact anchor. The following records describe the note insertion rather than replacing the anchor's words.

### R2-NOTE-ADD-1

**Status: APPLIED.** Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: substantive primary-source attribution at the result. Risk: stale source identity or note placement; checked against the identified publication. Author decision: incorporate and publish.

**Before — existing anchor, no new note**

```text
These are bounded-outcome identification results in the tradition of Manski.
```

**After — unchanged anchor and added native footnote**

```text
These are bounded-outcome identification results in the tradition of Manski.
Native footnote: Charles F. Manski, “Nonparametric Bounds on Treatment Effects,” American Economic Review 80, no. 2 (May 1990): 319–323. https://ipcid.org/evaluation/outros_temas/Manski%20-%20Nonparametric%20Bounds.pdf
```

### R2-NOTE-ADD-2

**Status: APPLIED.** Expected impact: Medium; risk: Low; effort: Low; priority: First. Benefit: substantive primary-source attribution at the result. Risk: stale source identity or note placement; checked against the identified publication. Author decision: incorporate and publish.

**Before — existing anchor, no new note**

```text
This uses classical minimum-cost-flow theory, including Ford and Fulkerson's primal–dual allocation method.
```

**After — unchanged anchor and added native footnote**

```text
This uses classical minimum-cost-flow theory, including Ford and Fulkerson's primal–dual allocation method.
Native footnote: L. R. Ford Jr. and D. R. Fulkerson, “A Primal–Dual Algorithm for the Capacitated Hitchcock Problem,” Naval Research Logistics Quarterly 4, no. 1 (1957): 47–54, https://doi.org/10.1002/nav.3800040109 . Original RAND research memorandum RM-1798 (1956): https://www.rand.org/pubs/research_memoranda/RM1798.html .
```

## Final application state

All bounded editorial changes in this record are incorporated in v0.2. The before/after blocks above are application history, not proposals left in a pending queue. Scientific follow-up consists of the empirical tests described in the article and subsequent external review. The previous edition remains readable and separately identified.

## R3 v0.4 — receiving-value cross-review

The strengthened R3 [Theorem 5 and audit](R3_VNext.md) add a value-directed choice when several warnings compete for qualified unit slots. The assignment uses failure probabilities conditioned on recorded dispatch information, with scorer labels excluded, under a fixed predictive scoring regime and modeled slot completion. Its weighted matching and dual certificate supplement R2's count/feasibility question. They leave R2's eligible-capacity theorem, cost-repair construction, timing assurance, contribution record and causal design intact. A selected service still needs its execution record; prevention benefits retain their own comparison.

This cross-reading is received in both existing VNext records. R2's article body, original figures, empirical status and v0.2 publication files are unchanged. The new R3 source-quality and inverse-propensity results concern the observation/calibration side of that chain. No R2 article change is proposed by this note. State: cross-review received; R3 changes incorporated in its v0.4 edition.


# Fortalecimiento desde el corpus — R2 v0.3

Se añade §3.3 con asignación conjunta de revisores y recursos compartidos, cota dual, ejemplo de brecha de integralidad y reserva atómica con versión. DG3/PR58 y MSCA §8 aportan el contrato; la formulación, prueba y reconstrucción quedan explícitas en esta edición. El resultado previo de matching sigue aplicándose cuando esas dependencias están representadas o reservadas.

Predecesor íntegro: [v0.2](https://docs.google.com/document/d/1T6HNSoHVXts6cpjEJXpMdnswDgjZIAbpOUPJanSDp5A/edit). Fuente actual: [v0.3](https://docs.google.com/document/d/1GFm00suF21_QdmVrVfXRToej0WUJIZsSQeK0YAu-_uA/edit). [Búsqueda y fuentes comunes](REVISION_HISTORY.md#fortalecimiento-de-los-artículos-desde-el-corpus). Mismo autor de revisión, AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206, QEA-T074; no es una auditoría independiente.

### P6-C04 — Identifica la nueva edición y conserva el predecesor auténtico.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 3 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Public preprint v0.2 | 6 December 2026 | R2, second additional article / programme P6
```

**Texto después — aplicado completo**

```text
Public preprint v0.3 | 6 December 2026 | R2, second additional article / programme P6
```

Justificación: Identifica la nueva edición y conserva el predecesor auténtico.

### P6-C23 — Añade capacidad conjunta al resumen sin reemplazar los resultados existentes.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: scientific. Ubicación: párrafo 8 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Effective human contribution can be designed, allocated and tested through a concrete intervention contract. We give an exact route from required judgment to qualified service, least-cost architectural repair and evidence of what the review changed. A Hall-deficiency certificate determines attainable intervention coverage, and a minimum-cost flow identifies the cheapest independently costed repair that restores the complete obligation set. Known and possible eligibility graphs provide matching lower and upper repair-cost bounds. The minimum Hall slack quantifies tolerance to arbitrary slot losses; conditional failure bounds qualify whole-schedule execution. For contribution evidence, all-treated records yield a sharp finite set of compatible causal effects, while randomized comparison supplies an identified estimand. Two attained oracle frontiers distinguish locating a candidate from obtaining its validation. Constructed examples show why cheap generic expansion can leave the binding qualified cut unresolved and how targeted recovery changes that result. Exhaustive finite reconstruction checks allocation, cost, uncertainty and attribution. The method gives a usable sequence: certify the intervention path, select a complete repair, reserve its resources and measure the delivered review, receiving uptake and useful outcomes.
```

**Texto después — aplicado completo**

```text
Effective human contribution can be designed, allocated and tested through a concrete intervention contract. We give an exact route from required judgment to qualified service, least-cost architectural repair and evidence of what the review changed. A Hall-deficiency certificate determines attainable intervention coverage, and a minimum-cost flow identifies the cheapest independently costed repair that restores the complete obligation set. Known and possible eligibility graphs provide matching lower and upper repair-cost bounds. The minimum Hall slack quantifies tolerance to arbitrary slot losses; conditional failure bounds qualify whole-schedule execution. For contribution evidence, all-treated records yield a sharp finite set of compatible causal effects, while randomized comparison supplies an identified estimand. Two attained oracle frontiers distinguish locating a candidate from obtaining its validation. Constructed examples show why cheap generic expansion can leave the binding qualified cut unresolved and how targeted recovery changes that result. Exhaustive finite reconstruction checks allocation, cost, uncertainty and attribution. The method gives a usable sequence: certify the intervention path, select a complete repair, reserve its resources and measure the delivered review, receiving uptake and useful outcomes. A joint resource extension then certifies which individually eligible reviews can execute together, using binary allocation, a weak-dual bound and versioned atomic reservation.
```

Justificación: Añade capacidad conjunta al resumen sin reemplazar los resultados existentes.

### P6-C24 — Añade sección 3.3 con contrato conjunto, cota dual y reserva atómica.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: addition. Ubicación: párrafo 37 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
4. Exact capacity and a bottleneck certificate
```

**Texto después — aplicado completo**

```text
3.3 Joint resources: turning qualified reviews into a jointly executable plan

Two reviews can each have an eligible human slot and still compete for the same effect gateway, protected evidence session or other exclusive resource before the deadline. The slot graph remains useful, while a joint resource certificate establishes which eligible assignments can be committed together. MSCA's dependency channel and DG3's resource-vector construction provide the source route for this extension.

For every eligible edge e=(i,s), let a_ke≥0 be its declared consumption of resource k, and let b_k≥0 be the jointly available amount of that resource in the same interval and version. Each resource retains its own unit. With x_e∈{0,1}, the exact finite allocation problem maximizes Σ_e x_e subject to Σ_{e incident to i}x_e≤1 for every obligation, Σ_{e incident to s}x_e≤1 for every human slot, and Σ_e a_ke x_e≤b_k for every additional resource. These are simultaneous commitments; an eligibility edge does not create another copy of a shared capacity.

Proposition 1J — allocation and an independent upper certificate. Any feasible binary vector supplies a joint assignment under the declared resource model. If u_i,v_s,λ_k≥0 satisfy u_i+v_s+Σ_k λ_k a_ke≥1 for every eligible edge e=(i,s), then every joint assignment serves at most Σ_i u_i+Σ_s v_s+Σ_k b_k λ_k obligations. Proof. Multiply each edge inequality by x_e, sum, and apply the obligation, slot and resource constraints. A feasible assignment reaching that upper value certifies optimality. This is the weak dual bound of the linear relaxation; the binary problem supplies the actual assignment.

The resource formulation need not retain matching's integrality. Three distinct task-slot pairs can consume resource pairs AB, BC and CA, each resource having capacity one. Every two assignments conflict, so the integer optimum is one. Assigning one half to each edge is fractionally feasible with value 3/2; resource prices λ_A=λ_B=λ_C=1/2 give the same upper value. Thus that dual certifies the fractional bound, while a separate integer argument establishes the realizable optimum.

A smaller engineering example shows the repair directly. Two qualified human slots serve two distinct reviews, but both effects require the same gateway with one available service opportunity. Matching covers two; joint executable coverage is one. A price of one on that gateway and zero on the other constraints certifies the upper value one. Reserving a second gateway opportunity restores coverage two without adding a reviewer or weakening the required endpoint.

The certificate is committed against the same snapshot used to construct it. In a single linearizable reservation record, compare the expected version, check the complete consumption vector and atomically subtract it; increment the version after success. A repeated action identifier reuses the same recorded reservation only when its scope and vector agree. A stale version must refresh before commitment. By induction, accepted consumption plus remaining capacity equals the initial capacity and no component becomes negative. This is a joint reservation invariant; execution and useful effect retain their separate records.

The original matching and minimum-cost-flow results apply when shared resources have already been reserved or their couplings are represented by the admitted slot model. The new binary programme handles the explicitly added couplings. It preserves those results and supplies the next model when their reservation premise is not yet established. Exact reconstruction compares subset enumeration with an independent resource-state recursion on 5,625 finite two-task/two-slot profiles, checks 22,500 feasible weak-dual certificates and the three-resource integrality witness, and enumerates all six two-client read/commit interleavings.

4. Exact capacity and a bottleneck certificate
```

Justificación: Añade sección 3.3 con contrato conjunto, cota dual y reserva atómica.

### P6-C25 — Integra el contrato conjunto en la conclusión.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: scientific. Ubicación: párrafo 210 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
The qualified graph gives exact intervention coverage, sharp reserve against slot losses and the least cost of a complete independently priced repair. Known and possible versions preserve unresolved eligibility and its repair-cost interval. The recovered assignment can then be checked against whole-schedule execution bounds and followed through review and receiving uptake. Sharp causal identified sets and the prospective comparison state what the outcome evidence can establish. Together these results support a concrete design objective: preserve scarce qualified judgment for the decisions that require it, choose a complete repair with a matching cost certificate, and demonstrate the delivered contribution at the receiving decision.
```

**Texto después — aplicado completo**

```text
The qualified graph gives exact intervention coverage, sharp reserve against slot losses and the least cost of a complete independently priced repair. Known and possible versions preserve unresolved eligibility and its repair-cost interval. The recovered assignment can then be checked against whole-schedule execution bounds and followed through review and receiving uptake. Sharp causal identified sets and the prospective comparison state what the outcome evidence can establish. Together these results support a concrete design objective: preserve scarce qualified judgment for the decisions that require it, choose a complete repair with a matching cost certificate, and demonstrate the delivered contribution at the receiving decision. When eligible reviews share an effect resource, a joint allocation and reservation certificate establishes simultaneous feasibility before those slots are counted as delivered capacity.
```

Justificación: Integra el contrato conjunto en la conclusión.

### P6-C26 — Firma actual con reconocimiento de las ediciones previas.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 226 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Original manuscript: QEA-C-R2-ARTICLE01, QEA-T066, 5 December 2026. Strengthened edition: QEA-C-R2-STRENGTH02, QEA-T070, AGENT-IVAN-CODEX-QEA-R2R3-STRENGTH-20261205. Human author and sponsor: Iván Abril Palma. 6 December 2026. Predecessor v0.1: https://docs.google.com/document/d/1uVwn7LmmdAT24X64_CKM3f6DbqJo9KXeItfdunPFdtA/edit . Review and applied pairs accompany the public edition.
```

**Texto después — aplicado completo**

```text
Original manuscript: QEA-C-R2-ARTICLE01, QEA-T066. Previous strengthened edition v0.2: QEA-C-R2-STRENGTH02, QEA-T070. Current v0.3: QEA-C-CORPUS-P6-03, QEA-T074, AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206, SYNC-20261206-QEA-CORPUS-STRENGTH. Human author and sponsor: Iván Abril Palma. Exact predecessor v0.2: https://docs.google.com/document/d/1T6HNSoHVXts6cpjEJXpMdnswDgjZIAbpOUPJanSDp5A/edit . The joint-resource extension has an explicit proof and finite reconstruction; all previous figures, table, source notes and results remain. Applied pairs are recorded in the existing R2_VNext.
```

Justificación: Firma actual con reconocimiento de las ediciones previas.



### P6-N1 — nota de fuente añadida
Se añade una nota nativa al primer párrafo de la nueva sección 3.3, después de «source route for this extension.»; no sustituye ninguna nota anterior. Contexto de fuente previo: «4. Exact capacity and a bottleneck certificate». La sección 3.3 incorporada precede a ese encabezado conservado.
Texto completo de la nota a añadir:
Tegrity.AI, Cuatro mecanismos para aumentar el poder explicativo y reutilizable del corpus, DG3, PR58 head 1a26d862b48616a803c577e184132a5714b43fbc (open at the source cut); MSCA Ecosystem Composition & Control, §8. The joint-resource formulation and weak-dual proof in this edition are reconstructed from those contracts. Exact reconstruction: corpus-to-articles verification programme.
Impacto Medio; riesgo Bajo; esfuerzo Bajo. Enlaces: DG3 y MSCA §8 en los cortes fijados y programa de reconstrucción publicado.

Estado de P6-N1: aplicado; doce notas anteriores conservadas y trece actuales.

## Comprobación de incorporación

Las cuatro ampliaciones están incorporadas en P1 v1.1, P3 v0.6, P4 v0.5 y P6/R2 v0.3. Son cuatro unidades sustantivas, documentadas mediante 26 sustituciones literales de pasajes y una nota nativa adicional. Cada cuerpo final coincide exactamente con su predecesor más las sustituciones registradas; las doce notas anteriores de R2 se conservan y la nueva queda atribuida a DG3/MSCA.

Se conservaron por identidad binaria las 21 figuras de estas cuatro fuentes y por contenido sus siete tablas. Se revisó la maquetación de las 59 páginas PDF (12, 12, 12 y 23). Las ediciones precedentes siguen íntegras tanto en GitHub como en la carpeta privada old; no se modificaron los programas, resultados ni documentos fuente del corpus.

La reconstrucción estándar comprueba 5.832 modelos de refinamiento (17.496 pares), 43.008 modelos de consultas, 11.664 trazas terminales de operadores, 5.625 modelos de recursos (22.500 controles duales) y seis intercalaciones de reserva, sin comprobaciones fallidas. El informe distingue las trazas terminales de la construcción absorbente de primer paso; son reconstrucciones finitas, no nuevas mediciones de campo.

[Programa y resultados](reproduction/REPRODUCTION.md#corpus-to-articles--four-proved-additions). Los enlaces de PR58 y PR60 fijan sus cabezas abiertas: se atribuye su contribución sin presentar esos PR como incorporados al canon. Los cambios listados están aplicados; no constituyen una cola pendiente.


## Conciliación con las incorporaciones de Tegrity.AI

R3 v0.5 incorpora una adquisición diagnóstica con n exámenes antes del corte, además de la respuesta al aviso. Cuando ambos usan los mismos revisores o recursos, los n exámenes y la intervención deben reservarse en el mismo problema de capacidad de R2 v0.3. El presupuesto estadístico no crea plazas ni capacidad receptora. R2 conserva su cuerpo, costes y cualificación; el cálculo 25/28 pertenece al ejemplo finito de [R3 §8.5](R3_VNext.md), no a una medición de contribución humana.

Revisión: AGENT-IVAN-CODEX-QEA-TEGRITY-20261206 · QEA-T075 · Iván Abril Palma. Comentario de relación registrado también en el documento emisor.


## Segunda pasada — v0.4 incorporada

La carga generada de Proposition 7 produce una condición de recursos; el grafo y la reserva conjunta siguen comprobando competencia, autoridad y plazos. P2 no puede llamar factible a una trayectoria cuyo trabajo total excede la capacidad. Bajar una matriz de generación sin preservar el servicio no es la alternativa comparada; retirar compensación no prueba automáticamente una mayor contribución efectiva.

### P6-R2-S2-01 — Identifica la edición actual.

Estado: **aplicado y comprobado**. Fuente anterior: P6-R2 v0.3. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Public preprint v0.3 | 6 December 2026 | R2, second additional article / programme P6
```

Texto después — aplicado completo:

```text
Public preprint v0.4 | 6 December 2026 | R2, second additional article / programme P6
```

Justificación: Identifica la edición actual.

### P6-R2-S2-02 — Integra el nuevo resultado en el resumen.

Estado: **aplicado y comprobado**. Fuente anterior: P6-R2 v0.3. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Effective human contribution can be designed, allocated and tested through a concrete intervention contract. We give an exact route from required judgment to qualified service, least-cost architectural repair and evidence of what the review changed. A Hall-deficiency certificate determines attainable intervention coverage, and a minimum-cost flow identifies the cheapest independently costed repair that restores the complete obligation set. Known and possible eligibility graphs provide matching lower and upper repair-cost bounds. The minimum Hall slack quantifies tolerance to arbitrary slot losses; conditional failure bounds qualify whole-schedule execution. For contribution evidence, all-treated records yield a sharp finite set of compatible causal effects, while randomized comparison supplies an identified estimand. Two attained oracle frontiers distinguish locating a candidate from obtaining its validation. Constructed examples show why cheap generic expansion can leave the binding qualified cut unresolved and how targeted recovery changes that result. Exhaustive finite reconstruction checks allocation, cost, uncertainty and attribution. The method gives a usable sequence: certify the intervention path, select a complete repair, reserve its resources and measure the delivered review, receiving uptake and useful outcomes. A joint resource extension then certifies which individually eligible reviews can execute together, using binary allocation, a weak-dual bound and versioned atomic reservation.
```

Texto después — aplicado completo:

```text
Effective human contribution can be designed, allocated and tested through a concrete intervention contract. We give an exact route from required judgment to qualified service, least-cost architectural repair and evidence of what the review changed. A Hall-deficiency certificate determines attainable intervention coverage, and a minimum-cost flow identifies the cheapest independently costed repair that restores the complete obligation set. Known and possible eligibility graphs provide matching lower and upper repair-cost bounds. The minimum Hall slack quantifies tolerance to arbitrary slot losses; conditional failure bounds qualify whole-schedule execution. For contribution evidence, all-treated records yield a sharp finite set of compatible causal effects, while randomized comparison supplies an identified estimand. Two attained oracle frontiers distinguish locating a candidate from obtaining its validation. Constructed examples show why cheap generic expansion can leave the binding qualified cut unresolved and how targeted recovery changes that result. Exhaustive finite reconstruction checks allocation, cost, uncertainty and attribution. The method gives a usable sequence: certify the intervention path, select a complete repair, reserve its resources and measure the delivered review, receiving uptake and useful outcomes. A joint resource extension then certifies which individually eligible reviews can execute together, using binary allocation, a weak-dual bound and versioned atomic reservation. A further exact load model identifies when work generated by coordination exhausts capacity and when reducing that feedback restores feasibility at unchanged staffing.
```

Justificación: Integra el nuevo resultado en el resumen.

### P6-R2-S2-03 — Añade la sección completa con prueba, ejemplo y contrato de uso.

Estado: **aplicado y comprobado**. Fuente anterior: P6-R2 v0.3. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
10. Reproducible finite reconstruction
```

Texto después — aplicado completo:

```text
9.5 Work generated by coordination: a capacity threshold for the feedback itself

The Harvester and HID Dilemma field notes describe work generated between fragmented capabilities; 01K-A02 separately asks when informational feedback increases later obligations. A finite workload model makes one such mechanism testable without assigning every coordination hour to debt. It accounts for the work required before the qualified slots of Sections 3–5 can be offered.

Fix n work types, direct loads d_i>0 in hours per reporting period, and available capacities c_i in the same units. A nonnegative matrix K has entry K_ij equal to type-i hours generated per type-j hour completed. The coefficients and the preservation of the required output belong to the declared comparison. For divisible work with interchangeable capacity within each type and no other constraint, a feasible finite total workload w must satisfy
w≥d+Kw,     0≤w≤c.

Proposition 7 — exact feedback-load capacity. If the spectral radius spr(K)<1, the componentwise least workload is
w*=(I−K)⁻¹d=Σ_{j=0}^{∞}K^j d.
A feasible workload exists if and only if w*≤c. If spr(K)≥1 and every d_i>0, no finite nonnegative w satisfies the load inequality.

Proof. From w≥d+Kw and K≥0, repeated substitution gives w≥Σ_{j=0}^{m}K^j d for every m. When spr(K)<1, the sum converges to w*, which satisfies w*=d+Kw; it is therefore the least workload and proves both capacity directions. If spr(K)≥1, a nonzero nonnegative left Perron vector p satisfies pᵀK=spr(K)pᵀ. The inequality would imply (1−spr(K))pᵀw≥pᵀd>0, which is impossible for w≥0. ∎

Reducing K componentwise, while preserving d and the required service, cannot increase w*: every term of the nonnegative series decreases. This is a mechanism for architectural capacity recovery. The inverse input–output calculation is standard linear algebra; the contribution here is its explicit work-generation contract and connection to qualified human contribution.

Constructed example. Two work types each have one hour of available capacity per period and direct demand 0.6 hours. With zero diagonal and cross-generation K_12=K_21=r, the exact load is 0.6/(1−r) hours per type. At r=0.5 it is 1.2: both direct-demand checks pass, but generated coordination makes the plan infeasible. A service-preserving alternative with r=0.2 requires 0.75 hours per type. The exact feasibility boundary is r≤0.4. The reduction from 1.2 to 0.75 releases 0.45 hours of required work per type in this model; actual redeployment into effective contribution is recorded separately.

For heterogeneous competence, authority or deadlines, w*≤c is an aggregate resource condition and the qualified graph or joint-resource plan must still establish execution. The calculation does not multiply the number of people or reuse an hour in several roles. K must describe material work generation; counting applications, repeated logs or titles does not estimate it. Only a safe matched alternative and the 01K instrument can classify the avoided part as ACW.

This separates a structural recovery lever from adding reviewers: reducing unnecessary work generation can restore feasibility at unchanged staffing. A falsifier is direct measurement showing that the supposed generated work does not occur, that K changes with load enough to invalidate the linear model, or that the alternative loses required service. The exact reconstruction compares the two-type formula with an independent enumeration of feasible-polytope vertices, including unstable cases.

10. Reproducible finite reconstruction
```

Justificación: Añade la sección completa con prueba, ejemplo y contrato de uso.

### P6-R2-S2-04 — Conecta el resultado con el producto del artículo.

Estado: **aplicado y comprobado**. Fuente anterior: P6-R2 v0.3. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
The qualified graph gives exact intervention coverage, sharp reserve against slot losses and the least cost of a complete independently priced repair. Known and possible versions preserve unresolved eligibility and its repair-cost interval. The recovered assignment can then be checked against whole-schedule execution bounds and followed through review and receiving uptake. Sharp causal identified sets and the prospective comparison state what the outcome evidence can establish. Together these results support a concrete design objective: preserve scarce qualified judgment for the decisions that require it, choose a complete repair with a matching cost certificate, and demonstrate the delivered contribution at the receiving decision. When eligible reviews share an effect resource, a joint allocation and reservation certificate establishes simultaneous feasibility before those slots are counted as delivered capacity.
```

Texto después — aplicado completo:

```text
The qualified graph gives exact intervention coverage, sharp reserve against slot losses and the least cost of a complete independently priced repair. Known and possible versions preserve unresolved eligibility and its repair-cost interval. The recovered assignment can then be checked against whole-schedule execution bounds and followed through review and receiving uptake. Sharp causal identified sets and the prospective comparison state what the outcome evidence can establish. Together these results support a concrete design objective: preserve scarce qualified judgment for the decisions that require it, choose a complete repair with a matching cost certificate, and demonstrate the delivered contribution at the receiving decision. When eligible reviews share an effect resource, a joint allocation and reservation certificate establishes simultaneous feasibility before those slots are counted as delivered capacity. A further exact load model identifies when work generated by coordination exhausts capacity and when reducing that feedback restores feasibility at unchanged staffing.
```

Justificación: Conecta el resultado con el producto del artículo.

### P6-R2-S2-05 — Registra la incorporación y conserva la procedencia anterior.

Estado: **aplicado y comprobado**. Fuente anterior: P6-R2 v0.3. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Original manuscript: QEA-C-R2-ARTICLE01, QEA-T066. Previous strengthened edition v0.2: QEA-C-R2-STRENGTH02, QEA-T070. Current v0.3: QEA-C-CORPUS-P6-03, QEA-T074, AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206, SYNC-20261206-QEA-CORPUS-STRENGTH. Human author and sponsor: Iván Abril Palma. Exact predecessor v0.2: https://docs.google.com/document/d/1T6HNSoHVXts6cpjEJXpMdnswDgjZIAbpOUPJanSDp5A/edit . The joint-resource extension has an explicit proof and finite reconstruction; all previous figures, table, source notes and results remain. Applied pairs are recorded in the existing R2_VNext.
```

Texto después — aplicado completo:

```text
Original manuscript: QEA-C-R2-ARTICLE01, QEA-T066. Previous strengthened edition v0.2: QEA-C-R2-STRENGTH02, QEA-T070. Current v0.3: QEA-C-CORPUS-P6-03, QEA-T074, AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206, SYNC-20261206-QEA-CORPUS-STRENGTH. Human author and sponsor: Iván Abril Palma. Exact predecessor v0.2: https://docs.google.com/document/d/1T6HNSoHVXts6cpjEJXpMdnswDgjZIAbpOUPJanSDp5A/edit . The joint-resource extension has an explicit proof and finite reconstruction; all previous figures, table, source notes and results remain. Applied pairs are recorded in the existing R2_VNext.

Current incorporated edition v0.4: QEA-C-S2-R2-04; QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS. Workload-feedback proof and exact reconstruction added; all previous figures, table, source notes and results retained. Predecessor v0.3: https://docs.google.com/document/d/1GFm00suF21_QdmVrVfXRToej0WUJIZsSQeK0YAu-_uA/edit . Applied pairs in the same R2_VNext.

```

Justificación: Registra la incorporación y conserva la procedencia anterior.
### R2-S2-N1 — nota nativa de fuente

Estado: **aplicado y comprobado**. Contexto anterior completo y ubicación: antes del título “10. Reproducible finite reconstruction”, después del primer párrafo de la sección nueva 9.5.

Texto antes — contexto literal completo:

```text
10. Reproducible finite reconstruction
```

Texto después — nota completa añadida en el nuevo párrafo de procedencia:

```text
Iván Abril Palma, The Harvester Multiplication Problem and The Human Intelligence Debt Dilemma, retained author field-note editions v1.1; Annex 01K-A02, Human Intelligence Debt: economic acceleration and second-order experiments, v0.1, §C H4-IF/H7-C, source cut 590c284. These motivate work generation, not empirical coefficients for K. The finite nonnegative workload model and proof are specified in Section 9.5. Corpus source: https://github.com/dakleyer/structural-awareness-contributions/blob/590c284f4694424e440b1fba066d7ae14a4a9e50/research/ecosystem-awareness/baseline/01K_A02_HID_SECOND_ORDER_ECONOMIC_ACCELERATION_RESEARCH_NOTE_v0.1.md . The retained author editions identify both field notes; the live catalogue is not certified at this source cut. Exact reconstruction: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/second-pass/verify_second_pass.py
```

Anclaje completo: The Harvester and HID Dilemma field notes describe work generated between fragmented capabilities; 01K-A02 separately asks when informational feedback increases later obligations. A finite workload model makes one such mechanism testable without assigning every coordination hour to debt. It accounts for the work required before the qualified slots of Sections 3–5 can be offered.

Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Atribuye la motivación a los textos fuente y la prueba al modelo explícito; conserva las trece notas anteriores.


Estado de esta tanda: incorporada. Los 23 pares literales y la nota adicional se aplicaron en sus ediciones; las propuestas y auditorías anteriores permanecen visibles como historia. Las fuentes y pruebas del informe común fijan las dependencias; ninguna incorporación se traslada automáticamente a un contrato distinto. Firma QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS.


### Comprobación de preservación y cierre de esta incorporación

Los cuatro cuerpos coinciden literalmente con sus predecesores más los 23 pares registrados. Se conservan las 21 figuras por bytes y el contenido de las siete tablas; las trece notas nativas anteriores de R2 permanecen y se añadió una. Las ediciones completas tienen 13 páginas (P1), 14 (P3), 13 (P4) y 24 (R2): 64 páginas revisadas visualmente. Los ajustes de maquetación se limitaron a los pasajes añadidos/reemplazados, la conservación de su alineación original y el párrafo final nuevo; no alteran texto. Los siete predecesores nativos se leyeron de vuelta sin cambios. P2, R1, R3 y A4-S1 conservan sus cuerpos. Las únicas VNext receptoras preservan sus prefijos completos. No queda un cambio editorial listo de esta tanda pendiente de incorporar.


## Fuentes FG-TIDA incorporadas — v0.5

#### R2 — v0.5

Estado: incorporado en el sucesor nativo y en su edición de lectura. Prioridad: Primera. Tanda FG-TIDA. Impacto: Alto — Ancla la interpretación del modelo en la discusión de Olena y en recuperabilidad; añade observaciones operativas precisas al estudio propuesto. Riesgo: Bajo — adición explicativa y bibliográfica; no se modifica teorema, modelo, dato, resultado ni contrato de otro documento. Coste/esfuerzo: Medio — lectura de fuentes, contraste de atribución, recálculo cuando procede, exportación y comprobación. Instrucción de Iván: fortalecer e incorporar/publicar los cambios sustentados, con viejo/nuevo y conservación del resto. Dependencia: perfil y alcance de cada fuente, identificados en el propio pasaje. La fuente original del corpus permanece sin editar.

Fuente antes: https://docs.google.com/document/d/1vAD82X8PRGoWqMnTuqXmmwXBuJIRmdTwqgY8O00Vf1M/edit . Sucesor: https://docs.google.com/document/d/14WlEdfyjabpfQn55HppwxPhhjrPCuz_3OZgd-t1QEgg/edit . Inserción inmediatamente antes del encabezado existente que se conserva.

**Texto antes — viejo literal completo del contexto afectado**

```text
12. Related work and scientific position
```

**Texto después — contexto conservado y adición completa**

```text
Operational grounding in the FG-TIDA human-oversight discussion. Supavlenko separates three observations: work generated by the architecture, the quality of the human assessment and decision, and the independently observed operational effect. This separation gives the proposed experiment an actionable reading. Use workload and coordination traces to estimate architectural burden; qualify the information, authority, controls and time behind each eligibility edge; inspect the evidence actually considered and the judgment applied; then observe execution and effect separately. A reduction in compensatory work is useful when it releases capacity at the binding cut, while decision quality and effect are measured in their own outcomes. [FG9, FG11]
Baker's subsequent contribution makes recoverability a positive design objective: people and AI need conditions that sustain orientation, limit harm and recover when errors occur. The exact slot-loss reserve in §9.2.2 supplies one calculable part of that objective. An assignment can be tested for continued coverage after an admissible reviewer slot is lost, and recovery can target the deficient task sets rather than add headcount indiscriminately. Pairing this reserve with an early walkthrough of the real review workflow connects the mathematical recovery result to the person's ability to use it before the useful intervention window closes. [FG9]
[FG9] Olena Supavlenko, Theme 16, architectural work, assessment quality and independently observed effect, 27 November 2026: https://github.com/FG-TIDA/themes/issues/16#issuecomment-7223324008 . Diana Baker, Theme 16, recoverability and the human operating environment, 5 December 2026: https://github.com/FG-TIDA/themes/issues/16#issuecomment-7438323613 .
[FG11] Rishabh Banga, Theme 16, source binding and separation of available authority/capacity, presented evidence, exact-action decision and operational effect, updated 30 November 2026: https://github.com/FG-TIDA/themes/issues/16#issuecomment-7291646574 .

12. Related work and scientific position
```

**Identificación de edición — antes**

```text
Public preprint v0.4 | 6 December 2026 | R2, second additional article / programme P6
```

**Identificación de edición — después**

```text
Public preprint v0.5 | 6 December 2026 | R2, second additional article / programme P6
```


**Comprobado y aplicado.** La edición anterior se conserva íntegra; el cuerpo esperado coincide literalmente, y las figuras, tablas y notas anteriores se conservaron. Revisión conjunta: [fuentes, contraste y límites](REVISION_HISTORY.md#fortalecimiento-con-fuentes-fg-tida--qea-t077). Esta adición sale de la cola pendiente: ya está en la edición de lectura. Firma: AGENT-IVAN-CODEX-QEA-FGTIDA-20261206; Iván Abril Palma; QEA-T077.


## Auditoría de argumentos y fuentes — QEA-T078

**Aplicado en v0.6.** [Contraste conjunto y fuentes](REVISION_HISTORY.md#auditoría-y-contraste-adversarial-de-claims--qea-t078).

#### R2 — argumentos y contraargumentos

| Afirmación examinada | Objeción fuerte | Resolución que sostiene el resultado | Evidencia |
|---|---|---|---|
| Intervención cualificada y Hall | La suficiencia de headcount ya resolvería la capacidad. | El grafo impone competencia, autoridad, información y plazo del efecto. Un subconjunto deficiente ofrece el diagnóstico exacto. | §§3–4 |
| Dos grafos de incertidumbre | Una elegibilidad no comprobada se cuenta como capacidad real. | El grafo confirmado da la garantía inferior y el posible la superior; el intervalo retiene lo no establecido. | Theorem2 |
| Recursos conjuntos y certificado1J | La relajación lineal se está tomando por una asignación entera. | La solución binaria proporciona la asignación y cualquier dual factible la cota; sólo igualarlas certifica optimalidad. | §3.3,1J |
| Registros y contribución causal | Una aprobación o cambio de salida prueba efecto del humano. | Se distingue contribución trazada, aplicación, resultado y efecto causal; los modelos observacionalmente iguales demuestran no identificación. | Prop3 y3A |
| Estimador aleatorio | La aleatorización establece el efecto de cada persona. | Identifica el estimando definido bajo el diseño y unidad declarados; no asigna automáticamente crédito causal individual. | Prop4 |
| Descubrimiento/verificación | Verificar barato implica una superioridad humana general. | El resultado es del oráculo finito; el mismo protocolo admite fuentes humanas o de máquina y compara coste de descubrir una contribución equivalente. | Prop5 |
| Recuperación por todos los cortes | Arreglar un cuello inicial arregla toda la red. | El mínimo coste y la suficiencia se vuelven a verificar en el grafo recuperado; deben desaparecer todas las deficiencias relevantes. | Prop6/6A |
| Reserva de slots | La pérdida de un reviewer no cambia la autoridad de otros. | La reserva sólo admite pérdidas de slots definidos; no inventa competencia ni autoridad, y comprueba la cobertura que subsiste. | §9.2.2 |
| Trabajo generado y umbral espectral | El resolvente es matemática económica conocida. | Se atribuye el antecedente input-output; el resultado aplicado liga demanda,feedback,coste y capacidad a la recuperación cualificada, con prueba no negativa explícita. | Prop7; EC8 |
| Apoyo externo a supervisión humana | Turan aporta un ensayo humano que valida el modelo. | No: usa fatiga simulada y personas proxy; se emplea como comparador de arquitectura. Green apoya el problema institucional. R2 aporta el corte,reparación y registro de contribución. | EC6–EC8 |

**Fortalecimiento incorporado — v0.6.** Fortalece el argumento institucional y contrasta directamente con un trabajo reciente de guardas con fatiga, atribuyendo el antecedente matemático del trabajo generado. Impacto: Alto. Riesgo: Bajo: adición interpretativa, comparativa y bibliográfica, sin sustituir el modelo ni los resultados. Esfuerzo: Medio: investigación, contraste de fuentes, ejemplos, revisión y validación de preservación. Prioridad: Primera. Tanda de claims y fuentes. Instrucción de Iván: fortalecer con rigor, usar citas que trabajen para el argumento, incorporar/publicar los cambios sustentados y conservar el resto. Estado: aplicado al sucesor; no queda candidato editorial de esta tanda pendiente.

Fuente antes: https://docs.google.com/document/d/14WlEdfyjabpfQn55HppwxPhhjrPCuz_3OZgd-t1QEgg/edit . Sucesor: https://docs.google.com/document/d/1pz1XSPjOiC8NKEZkgTKH2Nf7D0GY796gILyCvbk98ok/edit . Ubicación: inserción inmediatamente antes del encabezado conservado.

**Texto antes — viejo literal completo del contexto afectado**

```text
12. Related work and scientific position
```

**Texto después — adición y contexto conservado completos**

```text
Why the institutional and allocation contracts belong together. Green's review of 41 oversight policies challenges the assumption that naming a human reviewer makes oversight effective and argues for institutional oversight. Turan's agent-guard preprint operationalizes a load-dependent reviewer model and shows how a chosen fatigue model can change the preferred escalation rate. These works strengthen the reason to design the receiving conditions, rather than count approvals. R2 supplies explicit artifacts for that design: an eligibility graph tied to competence, authority, evidence and useful time; a deficient-set witness; a least-cost recovery assignment; and a separate record of applied judgment and observed effect. [EC6–EC7]
The generated-work calculation in §9.5 also has a mathematical lineage. Positive input-output systems, including the classical work of Hawkins and Simon, connect direct demand to the activity required to sustain it. R2 uses the same structural insight to expose feedback-generated coordination work: the workload solution must fit actual capacities, and recovery must preserve the required service while reducing the burden that prevents qualified delivery. It is then joined to the task-specific cuts and contribution experiment. This connects institutional design, an exact resource calculation and evidence about what the human actually added. [EC8]
[EC6] Ben Green. The flaws of policies requiring human oversight of government algorithms. Computer Law & Security Review45(2022):105681. https://doi.org/10.1016/j.clsr.2022.105681 .
[EC7] Emre Turan. Oversight Has a Capacity: Calibrating Agent Guards to a Subjective, Fatiguing Human. arXiv2606.08919v1,8June2026. https://arxiv.org/abs/2606.08919v1 .
[EC8] David Hawkins and Herbert A. Simon. Note: Some Conditions of Macroeconomic Stability. Econometrica17(3/4)(1949):245–248. https://iiif.library.cmu.edu/file/Simon_box00029_fld02213_bdl0001_doc0001/Simon_box00029_fld02213_bdl0001_doc0001.pdf .

12. Related work and scientific position
```

**Identificación de edición — antes**

```text
Public preprint v0.5 | 6 December 2026 | R2, second additional article / programme P6
```

**Identificación de edición — después**

```text
Public preprint v0.6 | 6 December 2026 | R2, second additional article / programme P6
```

Se conserva la conversación y todas las propuestas previas en la misma VNext. La nueva adición hace explícito el diferencial, sin presentar una técnica clásica como descubrimiento propio ni convertir una hipótesis externa en un resultado adoptado.



## Tres revisiones completadas — QEA-T079 — v0.7

**Estado: APLICADO.** Continúa la única VNext de este artículo. Se preserva todo el expediente anterior. Las tres instrucciones de Iván se resuelven por separado: fuentes IMSV, auditoría de dictámenes previos y una nueva lectura adversarial. [Revisión conjunta](REVISION_HISTORY.md#tres-revisiones-integradas--qea-t079).

### Evidencias IMSV y utilidad en este artículo

Integra Gap/deuda y aplicación ética conservando la distinción de capacidad, contribución y efecto. La referencia y el desarrollo completos están incluidos en el texto aplicado, con origen, estado y pasajes de uso. La fuerza científica viene del argumento y su evidencia; el foro identifica una aplicación y su procedencia.

### Auditoría de las auditorías anteriores

| Dictamen de origen | Contraexamen | Resolución | Pasaje cotejado |
|---|---|---|---|
| T070/T074: coste mínimo y recursos cualificados | ¿Toda hora liberada es un slot adicional compatible o una mejora causal? | La prueba de flujo exige activaciones compatibles; las restricciones conjuntas de §3.3 cubren recursos compartidos. El registro de aplicación y la identificación causal conservan sus propios contratos. La nueva adición los hace una cadena de capacidad, uso y evidencia. | §§3.3/6–9.2 |
| T076/T078: carga realimentada y HID | ¿El nuevo Gap/deuda de5Dic se está reduciendo a déficit de cola o al cociente ACW? | La revisión anterior no exponía esa correspondencia. Se añade: capacidad factible, contribución aplicada, Gap por ventana y carga compensatoria evitable acumulada son medidas conectadas y distintas. HID_observed conserva su función de proporción del instrumento en un periodo. | §9.1/9.5; nueva sección antes de §12; fuente pública5Dic |

### Nueva pasada de argumentos y contrargumentos

| Objeción más fuerte | Prueba decisiva | Resultado defendido |
|---|---|---|
| Headcount suficiente, rol incumplible | Comprobar autoridad, competencia, información, plazo y recursos compartidos de cada slot. | Un corte deficiente localiza la oportunidad que falta; el mínimo coste muestra cómo recuperarla con el servicio conservado. |
| Minutos ahorrados o Gap grande se denominan deuda probada | Conservar asignación aplicada, medida compatible, carga evitable atribuible y comparación longitudinal. | La cadena distingue la capacidad recuperada, la contribución entregada y el mecanismo de deuda; cada uno tiene un registro verificable. |

### Incorporación quirúrgica

**Impacto esperado:** Alto. **Riesgo:** Medio. **Esfuerzo:** Medio. **Prioridad:** Primera. **Tanda:** QEA-T079. **Estado:** aplicado en v0.7. Beneficio: Integra Gap/deuda y aplicación ética conservando la distinción de capacidad, contribución y efecto. Riesgo material: atribuir a un foro una validación que corresponde al argumento, o confundir versiones/medidas; se conserva el estado de cada fuente y se revalida el texto junto con sus receptores. El coste incluye releer fuentes, comprobar el retorno de enlaces, preservar y revisar las siete ediciones. Decisión: Iván autorizó fortalecer, incorporar y publicar; no se activan experimentos ni se envían contribuciones institucionales.

**Ubicación:** inmediatamente antes del encabezado literal siguiente en la edición de origen v0.6.

**Texto antes — completo del contexto afectado**

```text
12. Related work and scientific position
```

**Texto después — completo, aplicado**

```text
Demand, capacity, delivered contribution and accumulated debt

The public Human Intelligence Gap record distinguishes demand, effective capacity and applied human intelligence in a decision window. Its momentary Gap is max(0, demand minus applied contribution); cumulative Human Intelligence Debt concerns the avoidable, architecture-attributable compensatory burden carried across decisions. These are complementary questions with distinct evidence. Sections 3–5 certify the feasible qualified opportunities; Section 6 records what actually entered the receiving decision; Sections 7–8 establish what the chosen evidence can identify about contribution; Section 9 repairs capacity while preserving service and accounting for generated work. Together they give the public research line an executable engineering route from a promised human role to a feasible, used and evidenced contribution. Numerical comparisons use compatible, qualified measures within each instrument; slot counts and person-hours do not become a universal intelligence unit.

Section 9.1's HID_observed time share measures qualified avoidable-compensation burden in its declared period. Longitudinal attribution and a matched-service alternative establish the accumulated architectural burden; momentary Gap records retain their own demand and applied-contribution measures.

This also sharpens the ethical application developed for the IEEE P7999 SG2 discussion: identify the judgment owed to an affected person, the qualified opportunity needed to exercise it, the work consuming that opportunity and who can change those conditions. A role assignment establishes accountability; the qualified graph and reservation establish exercisability; the contribution record establishes delivery. The counterfactual, matched-service comparison then decides which released work was avoidable compensation and whether the released opportunity was actually used. This chain makes the architecture, rather than a nominal human presence, the object of diagnosis and repair.
[IM6] Abril Palma, I. Human Intelligence Gap and cumulative Human Intelligence Debt, public record and full-text research comments, 5 December 2026: https://github.com/dakleyer/structural-awareness-contributions/blob/31032a706b7f7ec908114e6423f4177bf617806e/submissions/itu-fg-tida/2026-theme-contributions/human-intelligence-gap-and-debt/README.md . See also 01K/01K-A01 for the separate runtime-capacity and architecture-measurement contracts. IEEE P7999 SG2 preparation is an author-side application; the public research record supplies the cited definitions.

12. Related work and scientific position
```

**Identificación de edición — antes**

```text
Public preprint v0.6 | 6 December 2026 | R2, second additional article / programme P6
```

**Identificación de edición — después**

```text
Public preprint v0.7 | 6 December 2026 | R2, second additional article / programme P6
```

Recepción cruzada: P1 conserva la pregunta; P2 el testigo de ruta; P3 la consulta y certificado; P4 la vigencia; R1 el coste y la transición; R2 la contribución cualificada; R3 el aviso y la respuesta. Las siete VNext registran sus dos lados; ningún receptor hereda una garantía distinta por enlazar el resultado.

Firma: AGENT-IVAN-CODEX-QEA-THREE-REVIEWS-20261206; Iván Abril Palma; QEA-T079; SYNC-20261206-QEA-THREE-REVIEWS. Dos lecturas seriales del mismo agente; no se cuentan como nuevos revisores independientes.


## Investigación de ResearchGate — QEA-T080

La lectura encuentra reutilización ya incorporada. Se documenta el encaje y no se fabrica una nueva edición ni un par redundante.

**Lectura y relación:** La lectura de The Attribution Gap y Measuring Human Intelligence Debt concuerda con la reparación de cortes de §9.2, la carga/retroacción de §9.5 y el estudio prospective de §11. No se duplica ese protocolo como resultado nuevo. P4 aporta ahora un ejemplo útil de la infraestructura compartida de §3.3: dos renovaciones aisladas factibles no garantizan la compatibilidad conjunta. Su ficha y su calendario están en P4_VNext. La ficha de ResearchGate titulada Given Universe Axiom sirve el texto de Measuring HID: se conserva título efectivo y estado de programa propuesto.

**Fuentes contrastadas y juicio específico**

- [Outlook de Informational Friction](https://www.researchgate.net/publication/407836905_INFORMATIONAL_FRICTION_-A_SYSTEMS_THEORY_THE_OUTLOOK): Ya cubierto por la distinción entre umbral de carga, hipótesis y comparación causal. No añadir una segunda predicción al artículo ni usar el Outlook como réplica independiente.
- [Optimization, Coherence, and the Frame](https://www.researchgate.net/publication/407933843_Optimization_Coherence_and_the_Frame): La interfaz y la decisión receptora ya hacen la separación. No convertir una descripción de agentes que maximizan atribución en imposibilidad de todos los agentes racionales. No introducir una razón numérica entre magnitudes de unidades distintas.
- [Why Selection Cannot See It](https://www.researchgate.net/publication/407933846_Why_Selection_Cannot_See_It): El testigo conjunto ya se incorporó en T075. Repetirlo como nuevo hallazgo inflaría el artículo. Se conserva la fuente y se propone ahora un ejemplo complementario sobre desacuerdo tipado en P2, no otro relato de selección.
- [The Attribution Gap, v8](https://www.researchgate.net/publication/407509729_capability-and-collapse-v8_1): La formalización actual ya evalúa qué corte se repara, no cuántas horas genéricas se liberan. Se conserva como interpretación del modelo y fuente de diseño. No añadir un caso anonimizado como nueva validación de κ.
- [Public Signatures of Architectural Disorder](https://www.researchgate.net/publication/407092294_Evidence_Notes_for_Human_Intelligence_Debt_Studypdf): Los indicadores apoyan el diseño y la pregunta; no prueban una trayectoria de deuda acumulada ni el beneficio causal de una reparación. R2 ya conserva esa separación. No importar estadísticas del mapa como medidas nuevas del artículo.
- [Measuring Human Intelligence Debt, v1.0](https://www.researchgate.net/publication/407105025): No agregar un segundo protocolo casi idéntico. Corregir la identificación bibliográfica en el expediente de investigación: esta descarga no es The Given Universe Axiom, aunque ese sea el nombre de la ficha y del archivo.
- [The Limits of AI Oversight](https://www.researchgate.net/publication/407045198_Enterprise_AI_relies_on_guardrails_audits_and_human_review_to_govern_statistical_systems_This_paper_argues_that_oversight_has_a_structural_floor_guardrails_act_on_formalized_records_not_the_world_and_): La acumulación depende de demanda, capacidad y retroacción; no se convierte en deuda inevitable por añadir un guardrail. El artículo R2 ya publica la condición exacta del modelo. No multiplicar disclaimers; usar esas condiciones en la explicación.

[Inventario y revisión de las 22 entradas y 27 enlaces PDF](REVISION_HISTORY.md#investigación-de-researchgate--reutilización-concreta-para-los-siete-artículos). Los números cuentan registros y versiones, no auditorías independientes. Las fuentes y sus límites se explican con nombre, pasaje y receptor.


### Comprobación y atribución de esta revisión

Antes literal y localización comprobados contra la fuente nativa vigente de T079, que coincide íntegra con el cuerpo verificado de la publicación d60c012f534b93bb11cdd89c157d56dc8ca03bfb. Las propuestas mantienen el texto anterior completo, son adiciones y no modifican fuentes, ecuaciones, resultados, figuras, notas ni programas existentes. Se conserva el predecesor exacto de esta VNext en el commit anterior; la nueva sección se añade al final.

No hay un protocolo HID nuevo aplicado: §11 ya contiene el estudio y su estado de propuesta. Revisión serial de AGENT-IVAN-CODEX-QEA-RESEARCHGATE-20261206, QEA-T080; no nueva auditoría de otro agente. Autor y responsable: Iván Abril Palma. SYNC-20261206-QEA-RESEARCHGATE.


## Recepción de la incorporación ResearchGate — QEA-T081

P4 v0.10 ya incorpora el ejemplo de renovaciones simultáneas y remite al modelo de recursos conjuntos de R2 §3.3. R2 v0.7 conserva su cuerpo y el protocolo HID existente. Los siete pares preparados de T080 se incorporaron en sus cinco propietarios; no hay otro cambio de texto pendiente para este receptor. [Registro completo](REVISION_HISTORY.md#incorporación-de-las-propuestas-de-researchgate--qea-t081). QEA-T081, AGENT-IVAN-CODEX-QEA-RG-PUBLISH-20261206, Iván Abril Palma.


## Mensaje central y diferencial al comienzo — QEA-T082

**Revisión del propósito:** Se contrastaron cobertura cualificada, reparación κ, recursos conjuntos, retroacción y §14. La aportación central une capacidad entregable con evidencia de contribución y comparación causal. El grafo no sustituye la observación de lo realizado ni identifica por sí mismo el efecto causal.

El bloque de apertura entrega tres elementos al lector: tesis, aportación específica e idea que debe retener. Conserva el idioma del artículo y se sitúa después de título/autoría, antes del resumen o de las notas editoriales iniciales. La adición no modifica pruebas, resultados ni el resumen existente.


**Incorporación:** el bloque inicial se aplica en [v0.8](https://docs.google.com/document/d/1mRcxfJLjJl51wdkLiZUMLsSyfnYonSeNrFvAFTJ1I-Q/edit). Su texto antes/aplicado completo queda en el [historial de incorporación](REVISION_HISTORY.md#aperturas-y-mapa-de-lectura-incorporados--qea-t082). El par MSG-R2-01 sale de esta cola activa; se conserva la revisión del propósito y el predecesor íntegro [v0.7](https://docs.google.com/document/d/1yQMFw7YLKr64p9R-qea9vHqA1FAIWcTAdbqzJPXYQSs/edit).

AGENT-IVAN-CODEX-QEA-ARTICLE-MESSAGE-20261206. QEA-T082. Iván Abril Palma. SYNC-20261206-QEA-ARTICLE-MESSAGE.

Estado vigente: aplicado, cotejado y publicado. La intervención consta únicamente del bloque de apertura y del identificador de edición; no cambia el resumen ni las secciones previas. No queda un par de esta tanda pendiente.


## Edición de fluidez y comprensión incorporada — QEA-T083

The manuscript follows judgment, qualified slot, complete repair, performed review, receiving uptake and effect. Graph vocabulary is explained when introduced; burden, recovered time and usable capacity retain their distinct meanings.

Edición vigente: [v0.9](https://docs.google.com/document/d/170I60AynhqQ6WSRPEV3USmqLzmWQ3A91JjFvtMrJNhg/edit). Predecesor íntegro: [v0.8](https://docs.google.com/document/d/1mRcxfJLjJl51wdkLiZUMLsSyfnYonSeNrFvAFTJ1I-Q/edit). Los 25 pasajes de lectura, el identificador de edición y los ajustes de formato quedan aplicados. Los textos antes/después completos y el formato antes/después se conservan en el [historial de incorporación](REVISION_HISTORY.md#edición-de-fluidez-y-comprensión-incorporada--qea-t083).

Prioridad Primera; impacto Alto en comprensión; riesgo Bajo, revisado contra las condiciones, cifras y atribuciones; esfuerzo Alto por lectura y verificación de las ediciones completas. Se mantienen los resultados y la fuerza del argumento. No queda un par de esta tanda en la cola pendiente.

AGENT-IVAN-CODEX-QEA-READABILITY-20261206. QEA-T083. Iván Abril Palma. SYNC-20261206-QEA-READABILITY. Planes preparados en 07b84358bd9b7ae2997d482f7992ab29da5c348c y 26f3c105ad243fb60a8410d1452320035c5f714e; incorporados tras cotejo literal y visual.


## Pasada narrativa incorporada — QEA-T084

The opening distinguishes a recorded approval,a valuable review that leaves the answer unchanged,and time spent rebuilding context. The reader follows qualified judgment into the receiving decision.

Edición vigente: [v0.10](https://docs.google.com/document/d/1SpZ77-M7SG5CPIRsp06olF-5Wvf-IIKd5GhCrRdBdZY/edit). Predecesor auténtico íntegro: [v0.9](https://docs.google.com/document/d/170I60AynhqQ6WSRPEV3USmqLzmWQ3A91JjFvtMrJNhg/edit). Los ocho pasajes y el identificador de edición quedan aplicados. El historial y la preparación pasan completos al anexo de procedencia ya existente; no se pierde su texto,atribución o enlace.

**Contraste de fidelidad:** Qualified delivery remains necessary,not sufficient evidence of causal benefit. The valuable unchanged answer remains in the opening; review,uptake and causal effect retain separate records.

Los textos antes/aplicado completos y la reubicación exacta se conservan en el [historial de incorporación](REVISION_HISTORY.md#pasada-narrativa-incorporada--qea-t084). La cola activa no contiene pares pendientes de esta tanda. Prioridad Primera; impacto esperado Alto en interés y continuidad de lectura; riesgo Bajo de contenido,con cotejo completo y verificación de fuentes y objetos; esfuerzo Medio de redacción y Alto de validación/exportación. No se altera el resultado científico.

AGENT-IVAN-CODEX-QEA-NARRATIVE-20261206. QEA-T084. Iván Abril Palma. SYNC-20261206-QEA-NARRATIVE.


## Fidelidad y acabado editorial incorporados — QEA-T085

La contribución humana mantiene su ruta cualificada y ejecutable, con cuellos de botella, recursos conjuntos y distinción entre revisión, aplicación y efecto causal. El mensaje de apertura conserva tesis, aportación específica e idea que debe retener el lector.

Edición vigente: [v0.11](https://docs.google.com/document/d/1S16b7ydc2_PiEKXmgwvU_UOYQuhzhATLZ7OCt2jAJyo/edit). Predecesor íntegro: [v0.10](https://docs.google.com/document/d/1SpZ77-M7SG5CPIRsp06olF-5Wvf-IIKd5GhCrRdBdZY/edit), conservado en old. Se han aplicado los 1 pares de texto de este documento, su jerarquía editorial y el pie de identificación. Los pares completos y el formato antes/después están en el [historial acumulativo](REVISION_HISTORY.md#fidelidad-y-acabado-editorial-incorporados--qea-t085). No quedan pares T085 pendientes en esta VNext.

El cuerpo coincide con las sustituciones previstas; figuras, tablas, notas, subíndices y destinos de enlace se conservan. La edición forma parte del cotejo de 176 páginas, con lectura visual de todas las páginas y apertura ampliada. Prioridad Primera; impacto Alto en claridad y presentación; riesgo Bajo de contenido y Medio de paginación, verificado; esfuerzo Alto de validación. Los preparados anteriores siguen visibles en los commits e0566cc4a208633b732bdfb174a17cad56638ddf, 5640aacb1960211bf24f13f1ec750c5a7c26485c y b8331ed89358dd82c184a8eb0ccc2db69f68049e.

AGENT-IVAN-CODEX-QEA-EDITORIAL-PREMIUM-20261206. QEA-T085. Iván Abril Palma. SYNC-20261206-QEA-PREMIUM. Revisión serial de fidelidad y edición.


## Composición premium aplicada — QEA-T087

6 de diciembre de 2026. Edición v0.12: [PDF completo](P6-R2_Effective_Human_Contribution_v0.12.pdf), [DOCX editable](P6-R2_Effective_Human_Contribution_v0.12.docx), [fuente nativa actual](https://docs.google.com/document/d/1GkbJISg1E_Rya7pv7pMpAYtwVd2hnNQzY-pHaxineRQ/edit). Se conserva el [predecessor auténtico v0.11](https://docs.google.com/document/d/1S16b7ydc2_PiEKXmgwvU_UOYQuhzhATLZ7OCt2jAJyo/edit) con su identidad original.

La tesis y la aportación existentes quedan reunidas en un recuadro de apertura. Los resultados seleccionados se distinguen con una regla lateral discreta; las tablas usan cabecera oscura, filas alternas y cabecera repetida; las figuras mantienen su relación con las leyendas. Se revisó el PDF completo y se comprobó la igualdad del cuerpo científico, tablas, figuras, notas, subíndices y destinos de enlaces. Los únicos reemplazos de texto identifican la nueva edición en la apertura y el pie.

Los pares literales y los estilos anteriores/posteriores aplicados pasan al [historial acumulativo](REVISION_HISTORY.md#premium-composition--qea-t087). Esta tanda está aplicada y verificada; no queda en la cola pendiente. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Autor/revisor de esta pasada: AGENT-IVAN-CODEX-QEA-PREMIUM-LAYOUT-20261206 (misma revisión serial, no auditor independiente). Iván Abril Palma. QEA-T087. SYNC-20261206-QEA-PREMIUM-LAYOUT.


## Ayudas visuales científicas aplicadas — QEA-T088

6 de diciembre de 2026. Edición v0.13: [PDF completo](P6-R2_Effective_Human_Contribution_v0.13.pdf), [DOCX editable](P6-R2_Effective_Human_Contribution_v0.13.docx), [fuente nativa actual](https://docs.google.com/document/d/19gsGHsvUyZH7WPLJS3eJaP5cmfTjOA8zQJ4q8Skk0Wg/edit). El [predecessor auténtico v0.12](https://docs.google.com/document/d/1GkbJISg1E_Rya7pv7pMpAYtwVd2hnNQzY-pHaxineRQ/edit) conserva su identidad y contenido.

Dos figuras reconstruidas y un nuevo testigo de Hall: doce plazas nominales cubren seis de ocho obligaciones; la capacidad especializada elimina el déficit. 3 figuras en 27 páginas. Los rótulos científicos originales se conservan. Se publican [maestros SVG y PNG](reproduction/visual-edition/figure-manifest.json), especificaciones y generación reproducible.

Cuerpo científico exacto respecto al predecessor salvo el identificador de edición y el nuevo pie de figura documentado; tablas, notas, expresiones y destinos de enlaces conservados. Se revisó visualmente el PDF completo. Google exporta las imágenes a 2048 píxeles de ancho: se comprobó su contenido tras ese remuestreo; los maestros PNG conservan 2400 píxeles y los SVG son vectoriales.

El plan literal antes/después, el inventario y su comprobación pasan al [historial acumulativo](REVISION_HISTORY.md#scientific-visual-edition--qea-t088). Tanda aplicada y verificada; no queda como propuesta pendiente. Las demás auditorías y propuestas permanecen. Autor/revisor: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206, revisión serial del mismo agente. Iván Abril Palma. QEA-T088. SYNC-20261206-QEA-SCIENTIFIC-VISUALS.


## Calidad de lectura y ejemplos ejecutables aplicados — QEA-T090

6 de diciembre de 2026. **Aplicado y verificado en v0.14.** [PDF completo](P6-R2_Effective_Human_Contribution_v0.14.pdf) · [DOCX editable](P6-R2_Effective_Human_Contribution_v0.14.docx) · [fuente nativa actual](https://docs.google.com/document/d/1Qnxj5yw3wYKPgsOlrslqS3qLZKy7O4vtvsVnL8yKJJM/edit?usp=drivesdk). Se conserva el [predecessor auténtico v0.13](https://docs.google.com/document/d/19gsGHsvUyZH7WPLJS3eJaP5cmfTjOA8zQJ4q8Skk0Wg/edit) íntegro y con su identidad original.

Explains Hall shortage, treatment records and the estimand; verifies why general capacity does not repair the qualified bottleneck.

Revisión completa de 28 páginas y 3 figuras. El código incluido en el artículo se extrajo del DOCX y se ejecutó de nuevo; coincide literalmente con su [programa publicado](reproduction/reader-lab/r2.py) y reproduce el resultado esperado. El bloque completo queda en una sola página. Tablas, notas, fórmulas, subíndices y destinos de enlaces previos conservados; el cuerpo coincide exactamente con los reemplazos y adiciones documentados. Se revisó visualmente la paginación final y se corrigieron los detalles de tamaño o flujo indicados en el plan.

Los pares completos de texto, código y formato aplicados están en el [historial acumulativo](REVISION_HISTORY.md#reader-quality-and-executable-examples--qea-t090); los resultados comunes y las comprobaciones están en el [informe reproducible](reproduction/reader-lab/execution_report.json). Las propuestas de esta tanda han salido de la cola pendiente: no queda una aplicación T090 por realizar. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Prioridad Primera; impacto Alto en comprensión y reproducibilidad; riesgo Bajo de contenido y Medio de paginación, comprobado; esfuerzo Alto de validación.

Iván Abril Palma. AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206. Revisión serial del mismo agente. QEA-T090. SYNC-20261206-QEA-FIGURE-READABILITY.


## Acabado de producción editorial — QEA-T091 — preparado

6 de diciembre de 2026. Edición v0.14; fuente actual [documento nativo](https://docs.google.com/document/d/1Qnxj5yw3wYKPgsOlrslqS3qLZKy7O4vtvsVnL8yKJJM/edit), revisión AHj4eMQoqsc9sYCzK1ljisfW6P5RXnexnbaAWFpB4TCOcEqKc2jwPtNmfuhC2PafwwMTYmJk9DeeIspLNWNihowcS_e7Mq9_o5VqAJJ-hqc. Instrucción de Iván: acabado hiper premium, legible y profesional. Cambios sólo de presentación; la edición y todos los cuerpos científicos conservan su texto. Prioridad Primera; impacto Alto en orientación y lectura; riesgo Bajo de contenido y Medio de composición, con comprobación PDF/DOCX; esfuerzo Medio de validación. Publicación e incorporación autorizadas. El commit 32a5052f1c0929db519ae3e7520f40624cbfd130 preserva exactamente los PDF/DOCX y esta VNext anteriores. Se trabaja en las mismas identidades y nombres, sin nuevas versiones ni copias de artículos.

### Cabecera breve

**Antes:** no hay cabecera predeterminada. El cuerpo y el pie existentes no se sustituyen.

**Después — texto completo añadido a la cabecera:**

```text
R2: Effective human contribution
```

Formato: 8,5 pt, color gris azulado, una regla inferior fina. Margen de cabecera 24 pt; márgenes de cuerpo intactos. Es orientación de lectura, sin marca de revista o credencial añadida.

### Código: mismo texto, nueva presentación

**Texto antes — completo**

```python
"""Qualified coverage: compute matching and an independent Hall cut."""
from itertools import combinations
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

def coverage(specialist, general):
    edges = [set(range(specialist)) if job < 6 else
             set(range(specialist, specialist + general))
             for job in range(8)]
    owner = {}
    def augment(job, seen):
        for slot in sorted(edges[job]):
            if slot in seen:
                continue
            seen.add(slot)
            if slot not in owner or augment(owner[slot], seen):
                owner[slot] = job
                return True
        return False
    served = sum(augment(job, set()) for job in range(8))
    deficiency = max(len(jobs) -
                     len(set().union(*(edges[j] for j in jobs)))
                     for size in range(9)
                     for jobs in combinations(range(8), size))
    assert served == 8 - deficiency
    return served

profiles = [(4, 8), (4, 12), (5, 8), (6, 8), (3, 8)]
served = [coverage(*profile) for profile in profiles]
assert served == [6, 6, 7, 8, 5]
print(json.dumps({"profiles": profiles, "served": served}))
```

**Texto después — completo, idéntico**

```python
"""Qualified coverage: compute matching and an independent Hall cut."""
from itertools import combinations
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

def coverage(specialist, general):
    edges = [set(range(specialist)) if job < 6 else
             set(range(specialist, specialist + general))
             for job in range(8)]
    owner = {}
    def augment(job, seen):
        for slot in sorted(edges[job]):
            if slot in seen:
                continue
            seen.add(slot)
            if slot not in owner or augment(owner[slot], seen):
                owner[slot] = job
                return True
        return False
    served = sum(augment(job, set()) for job in range(8))
    deficiency = max(len(jobs) -
                     len(set().union(*(edges[j] for j in jobs)))
                     for size in range(9)
                     for jobs in combinations(range(8), size))
    assert served == 8 - deficiency
    return served

profiles = [(4, 8), (4, 12), (5, 8), (6, 8), (3, 8)]
served = [coverage(*profile) for profile in profiles]
assert served == [6, 6, 7, 8, 5]
print(json.dumps({"profiles": profiles, "served": served}))
```

Formato posterior: fondo claro, regla lateral de 1,5 pt y colores discretos para palabras reservadas, cadenas, comentarios y números; Consolas 9 pt, espacios e interlineado actuales intactos. Los rangos se calculan con el tokenizador de Python y posiciones UTF-16.

### Referencias y notas: sangría de continuidad

Se alinean las continuaciones de 0 párrafos bibliográficos manuales y 14 párrafos de notas; las listas nativas ya sangradas mantienen su formato. Autores, títulos, años, DOI, vínculos y números permanecen literalmente iguales.

**Antes y después completos de cada pasaje y formato (el campo text es idéntico en ambos):**

```json
{
  "header": {
    "before": null,
    "after": "R2: Effective human contribution",
    "margin_before": {
      "magnitude": 36,
      "unit": "PT"
    },
    "margin_after": {
      "magnitude": 24,
      "unit": "PT"
    }
  },
  "references": [],
  "footnotes": [
    {
      "segmentId": "kix.p0hx9d1kk4oo",
      "end": 446,
      "text": " Michelle Vaccaro, Abdullah Almaatouq, and Thomas W. Malone, “When combinations of humans and AI are useful: A systematic review and meta-analysis,” Nature Human Behaviour 8 (2024):2293–2303, https://doi.org/10.1038/s41562-024-02024-1. Preregistered synthesis: 106 studies, 370 effect sizes; publisher abstract and methodological description were examined. Its findings motivate comparison design rather than establish results for this workflow.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.sc88bcpbjgm0",
      "end": 490,
      "text": " Gagan Bansal et al., “Does the Whole Exceed its Parts?” CHI 2021, https://www.microsoft.com/en-us/research/publication/does-the-whole-exceed-its-parts-the-effect-of-ai-explanations-on-complementary-team-performance/; Zana Buçinca,Maja Barbara Malaya,and Krzysztof Z. Gajos, “To Trust or to Think,” Proceedings of the ACM on Human-Computer Interaction 5, CSCW1, 188 (2021), https://doi.org/10.1145/3449287. These are experimental neighbours for complementary performance and review design.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.dy8dfyjbg532",
      "end": 578,
      "text": " Jean V. Alves et al., “Cost-Sensitive Learning to Defer to Multiple Experts with Workload Constraints,” Transactions on Machine Learning Research (July 2024), https://openreview.net/forum?id=TAvGZm2Rqb ; authors' published PDF: https://research.feedzai.com/oshuzuxa/2024/08/Alves_Cost_Sensitive_Learning_TMLR_2024.pdf . Jean V. Alves et al., “A benchmarking framework and dataset for learning to defer in human-AI decision-making,” Scientific Data 12, 506 (April 23, 2025), https://doi.org/10.1038/s41597-025-04664-y . The expert predictions in those benchmarks are synthetic.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.lamlje1thokl",
      "end": 396,
      "text": " Donald B. Rubin, “Estimating Causal Effects of Treatments in Randomized and Nonrandomized Studies,” Journal of Educational Psychology 66, no. 5 (1974):688–701, https://doi.org/10.1037/h0037350; Harvard repository record https://dash.harvard.edu/entities/publication/73120378-82c0-6bd4-e053-0100007fdf3b. The potential-outcome distinction is classical; the finite estimator proof is stated here.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.bmo7xbpcsdsw",
      "end": 310,
      "text": " L. R. Ford, Jr., and D. R. Fulkerson, “Maximal Flow Through a Network,” Canadian Journal of Mathematics 8 (1956):399–404, https://doi.org/10.4153/CJM-1956-045-5; original paper, https://www.cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf, §1. The source supplies the classical flow–cut method.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.wbjitvgup3gc",
      "end": 361,
      "text": " Philip Hall, “On Representatives of Subsets,” Journal of the London Mathematical Society s1-10, no.1 (1935):26–30, https://doi.org/10.1112/jlms/s1-10.37.26; original paper scan, https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Hall1935.pdf, Theorem 1. Equation (2) is a deficiency application of the classical result, with proof supplied in the text.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.v8zgh9mq34x",
      "end": 520,
      "text": " Iván Abril Palma, “01K-A01 — Human Capacity / Human Intelligence Debt Reusable Component Specification,” §§2B–2C,3–7A, source cut 4e58ed8f8797ea1a9cfe899614e01a68077bf98a, https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md. Eligibility, proof classes, scheduling limits and receiver ownership are preserved; the unit-slot theorem is this article's explicit specialization.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.qolqaug0m3bk",
      "end": 431,
      "text": " Iván Abril Palma, “Annex 01K — Human Capacity / Human Intelligence Debt,” §§3–7,11–16, source cut 4e58ed8f8797ea1a9cfe899614e01a68077bf98a, https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/research/ecosystem-awareness/baseline/01K_HUMAN_INTELLIGENCE_CAPACITY_ESCALATION_AND_DEBT_PROFILE_v0.1.md. This manuscript uses the source's task-time and measurement distinctions.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.2adlaby53t9h",
      "end": 458,
      "text": " Iván Abril Palma, four Theme 16 research comments, December 5, 2026, full-text reception at commit 4e58ed8f8797ea1a9cfe899614e01a68077bf98a: https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/submissions/itu-fg-tida/2026-theme-contributions/human-intelligence-gap-and-debt/README.md. Source comments 7435737964,7435846915,7436894462 and7436907725 retain their publication/edit timestamps and scope.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.cngwwao5fkti",
      "end": 480,
      "text": " Gagan Bansal et al., “Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance,” CHI (2021), https://doi.org/10.1145/3411764.3445717; Hussein Mozannar and David Sontag, “Consistent Estimators for Learning to Defer to an Expert,” PMLR 119 (2020):7076–7087, https://proceedings.mlr.press/v119/mozannar20b.html. The author/publisher records and relevant abstracts were read; their study results are not imported as calibration of this model.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.30shvezgoe0g",
      "end": 311,
      "text": " L. R. Ford Jr. and D. R. Fulkerson, “A Primal–Dual Algorithm for the Capacitated Hitchcock Problem,” Naval Research Logistics Quarterly 4, no. 1 (1957): 47–54, https://doi.org/10.1002/nav.3800040109 . Original RAND research memorandum RM-1798 (1956): https://www.rand.org/pubs/research_memoranda/RM1798.html .\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.6cmdggvqpvvb",
      "end": 203,
      "text": " Charles F. Manski, “Nonparametric Bounds on Treatment Effects,” American Economic Review 80, no. 2 (May 1990): 319–323. https://ipcid.org/evaluation/outros_temas/Manski%20-%20Nonparametric%20Bounds.pdf\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.igpvfinx2e6i",
      "end": 389,
      "text": " Tegrity.AI, Cuatro mecanismos para aumentar el poder explicativo y reutilizable del corpus, DG3, PR58 head 1a26d862b48616a803c577e184132a5714b43fbc (open at the source cut); MSCA Ecosystem Composition & Control, §8. The joint-resource formulation and weak-dual proof in this edition are reconstructed from those contracts. Exact reconstruction: corpus-to-articles verification programme.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "segmentId": "kix.ibgx9yn13zb1",
      "end": 946,
      "text": " Iván Abril Palma, The Harvester Multiplication Problem and The Human Intelligence Debt Dilemma, retained author field-note editions v1.1; Annex 01K-A02, Human Intelligence Debt: economic acceleration and second-order experiments, v0.1, §C H4-IF/H7-C, source cut 590c284. These motivate work generation, not empirical coefficients for K. The finite nonnegative workload model and proof are specified in Section 9.5. Corpus source: https://github.com/dakleyer/structural-awareness-contributions/blob/590c284f4694424e440b1fba066d7ae14a4a9e50/research/ecosystem-awareness/baseline/01K_A02_HID_SECOND_ORDER_ECONOMIC_ACCELERATION_RESEARCH_NOTE_v0.1.md . The retained author editions identify both field notes; the live catalogue is not certified at this source cut. Exact reconstruction: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/second-pass/verify_second_pass.py\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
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
      "start": 68974,
      "end": 69046,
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
      "start": 69046,
      "end": 69081,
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
      "start": 69081,
      "end": 69093,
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
      "start": 69093,
      "end": 69094,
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
      "start": 69094,
      "end": 69112,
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
      "start": 69112,
      "end": 69179,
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
      "start": 69179,
      "end": 69180,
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
      "start": 69180,
      "end": 69215,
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
      "start": 69215,
      "end": 69267,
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
      "start": 69267,
      "end": 69325,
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
      "start": 69325,
      "end": 69359,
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
      "start": 69359,
      "end": 69374,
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
      "start": 69374,
      "end": 69402,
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
      "start": 69402,
      "end": 69442,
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
      "start": 69442,
      "end": 69471,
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
      "start": 69471,
      "end": 69496,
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
      "start": 69496,
      "end": 69523,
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
      "start": 69523,
      "end": 69587,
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
      "start": 69587,
      "end": 69621,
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
      "start": 69621,
      "end": 69649,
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
      "start": 69649,
      "end": 69670,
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
      "start": 69670,
      "end": 69728,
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
      "start": 69728,
      "end": 69761,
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
      "start": 69761,
      "end": 69826,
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
      "start": 69826,
      "end": 69868,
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
      "start": 69868,
      "end": 69931,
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
      "start": 69931,
      "end": 69967,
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
      "start": 69967,
      "end": 69985,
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
      "start": 69985,
      "end": 69986,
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
      "start": 69986,
      "end": 70039,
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
      "start": 70039,
      "end": 70093,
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
      "start": 70093,
      "end": 70126,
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
      "start": 70126,
      "end": 70186,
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
      "start": 68974,
      "end": 69046,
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
      "start": 69046,
      "end": 69081,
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
      "start": 69081,
      "end": 69093,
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
      "start": 69093,
      "end": 69094,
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
      "start": 69094,
      "end": 69112,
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
      "start": 69112,
      "end": 69179,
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
      "start": 69179,
      "end": 69180,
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
      "start": 69180,
      "end": 69215,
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
      "start": 69215,
      "end": 69267,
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
      "start": 69267,
      "end": 69325,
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
      "start": 69325,
      "end": 69359,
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
      "start": 69359,
      "end": 69374,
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
      "start": 69374,
      "end": 69402,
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
      "start": 69402,
      "end": 69442,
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
      "start": 69442,
      "end": 69471,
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
      "start": 69471,
      "end": 69496,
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
      "start": 69496,
      "end": 69523,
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
      "start": 69523,
      "end": 69587,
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
      "start": 69587,
      "end": 69621,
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
      "start": 69621,
      "end": 69649,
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
      "start": 69649,
      "end": 69670,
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
      "start": 69670,
      "end": 69728,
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
      "start": 69728,
      "end": 69761,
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
      "start": 69761,
      "end": 69826,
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
      "start": 69826,
      "end": 69868,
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
      "start": 69868,
      "end": 69931,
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
      "start": 69931,
      "end": 69967,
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
      "start": 69967,
      "end": 69985,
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
      "start": 69985,
      "end": 69986,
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
      "start": 69986,
      "end": 70039,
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
      "start": 70039,
      "end": 70093,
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
      "start": 70093,
      "end": 70126,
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
      "start": 70126,
      "end": 70186,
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
      "end": 71,
      "kind": "string"
    },
    {
      "start": 72,
      "end": 76,
      "kind": "keyword"
    },
    {
      "start": 87,
      "end": 93,
      "kind": "keyword"
    },
    {
      "start": 107,
      "end": 113,
      "kind": "keyword"
    },
    {
      "start": 120,
      "end": 122,
      "kind": "keyword"
    },
    {
      "start": 123,
      "end": 126,
      "kind": "keyword"
    },
    {
      "start": 142,
      "end": 147,
      "kind": "keyword"
    },
    {
      "start": 161,
      "end": 203,
      "kind": "string"
    },
    {
      "start": 206,
      "end": 209,
      "kind": "keyword"
    },
    {
      "start": 277,
      "end": 279,
      "kind": "keyword"
    },
    {
      "start": 286,
      "end": 287,
      "kind": "number"
    },
    {
      "start": 288,
      "end": 292,
      "kind": "keyword"
    },
    {
      "start": 364,
      "end": 367,
      "kind": "keyword"
    },
    {
      "start": 372,
      "end": 374,
      "kind": "keyword"
    },
    {
      "start": 381,
      "end": 382,
      "kind": "number"
    },
    {
      "start": 404,
      "end": 407,
      "kind": "keyword"
    },
    {
      "start": 436,
      "end": 439,
      "kind": "keyword"
    },
    {
      "start": 445,
      "end": 447,
      "kind": "keyword"
    },
    {
      "start": 480,
      "end": 482,
      "kind": "keyword"
    },
    {
      "start": 488,
      "end": 490,
      "kind": "keyword"
    },
    {
      "start": 513,
      "end": 521,
      "kind": "keyword"
    },
    {
      "start": 561,
      "end": 563,
      "kind": "keyword"
    },
    {
      "start": 569,
      "end": 572,
      "kind": "keyword"
    },
    {
      "start": 573,
      "end": 575,
      "kind": "keyword"
    },
    {
      "start": 582,
      "end": 584,
      "kind": "keyword"
    },
    {
      "start": 663,
      "end": 669,
      "kind": "keyword"
    },
    {
      "start": 670,
      "end": 674,
      "kind": "keyword"
    },
    {
      "start": 683,
      "end": 689,
      "kind": "keyword"
    },
    {
      "start": 690,
      "end": 695,
      "kind": "keyword"
    },
    {
      "start": 733,
      "end": 736,
      "kind": "keyword"
    },
    {
      "start": 741,
      "end": 743,
      "kind": "keyword"
    },
    {
      "start": 750,
      "end": 751,
      "kind": "number"
    },
    {
      "start": 835,
      "end": 838,
      "kind": "keyword"
    },
    {
      "start": 841,
      "end": 843,
      "kind": "keyword"
    },
    {
      "start": 873,
      "end": 876,
      "kind": "keyword"
    },
    {
      "start": 882,
      "end": 884,
      "kind": "keyword"
    },
    {
      "start": 891,
      "end": 892,
      "kind": "number"
    },
    {
      "start": 915,
      "end": 918,
      "kind": "keyword"
    },
    {
      "start": 924,
      "end": 926,
      "kind": "keyword"
    },
    {
      "start": 946,
      "end": 947,
      "kind": "number"
    },
    {
      "start": 961,
      "end": 967,
      "kind": "keyword"
    },
    {
      "start": 978,
      "end": 979,
      "kind": "number"
    },
    {
      "start": 997,
      "end": 1003,
      "kind": "keyword"
    },
    {
      "start": 1025,
      "end": 1026,
      "kind": "number"
    },
    {
      "start": 1028,
      "end": 1029,
      "kind": "number"
    },
    {
      "start": 1033,
      "end": 1034,
      "kind": "number"
    },
    {
      "start": 1036,
      "end": 1038,
      "kind": "number"
    },
    {
      "start": 1042,
      "end": 1043,
      "kind": "number"
    },
    {
      "start": 1045,
      "end": 1046,
      "kind": "number"
    },
    {
      "start": 1050,
      "end": 1051,
      "kind": "number"
    },
    {
      "start": 1053,
      "end": 1054,
      "kind": "number"
    },
    {
      "start": 1058,
      "end": 1059,
      "kind": "number"
    },
    {
      "start": 1061,
      "end": 1062,
      "kind": "number"
    },
    {
      "start": 1094,
      "end": 1097,
      "kind": "keyword"
    },
    {
      "start": 1106,
      "end": 1108,
      "kind": "keyword"
    },
    {
      "start": 1119,
      "end": 1125,
      "kind": "keyword"
    },
    {
      "start": 1137,
      "end": 1138,
      "kind": "number"
    },
    {
      "start": 1140,
      "end": 1141,
      "kind": "number"
    },
    {
      "start": 1143,
      "end": 1144,
      "kind": "number"
    },
    {
      "start": 1146,
      "end": 1147,
      "kind": "number"
    },
    {
      "start": 1149,
      "end": 1150,
      "kind": "number"
    },
    {
      "start": 1170,
      "end": 1180,
      "kind": "string"
    },
    {
      "start": 1192,
      "end": 1200,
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
