# Prospective Warning of Systemic Failures from Partial Evidence

Exact observation frontiers, false-alert budgets and actionable response

Iván Abril Palma
IMSV / Tegrity.AI
Public preprint v0.1, 5 December 2026
P7 / R3

OpenAI Codex assisted drafting, proof reconstruction and exact finite checks. The author is responsible for this research preprint. The accompanying code evaluates the finite constructions; operational evaluation follows the prospective protocol in Section 10.

## Abstract

An ecosystem can expose many locally valid observations while withholding the combination that determines a future systemic failure. We formulate prospective warning as a contract between an observation interface, a future event, an alert budget and a response opportunity. For finite observations, we characterize the complete attainable warning frontier under simultaneous false-positive and alert-load constraints, including its dual certificate and a policy attaining each optimum. Observation refinement can strictly restore warning feasibility; coordination that only transforms existing observations cannot enlarge the frontier. A four-cell construction moves sensitivity from 1% to 60% at the same 1% expected alert budget by revealing a qualified dependency signal. At a 1% false-positive ceiling and 2% alert budget its exact optimum is 2397/3700, approximately 64.78%. We connect this frontier to held-out calibration, rare-event sample requirements, lead time and qualified response capacity. Two indistinguishable observational models establish why predictive success and preventability require different evidence. The result is a reproducible engineering method: identify what a warning can establish, find the observation change that makes it useful, and test whether the receiving system can act before the consequence.

Keywords: systemic failure; early warning; partial observation; Neyman–Pearson testing; alert capacity; prospective evaluation; architectural recovery.

## 1. Warning is a property of the information and response architecture

A failed interaction may be predictable even when each participating service passes its own checks. Consider an agent ecosystem whose services report valid credentials, correct local executions and current interface versions. A receiving decision can still combine those observations under a dependency that has changed. A useful warning identifies that future problem early enough, with few enough false alarms, for a qualified receiver to respond. Adding another score to the same observations does not automatically supply the missing distinction.

This paper studies the design question directly: which failures can be detected from the information available before a declared cutoff, under a declared burden on the receiver? The answer is a feasible set, rather than a single accuracy score. A warning with high sensitivity can fail because it alerts too often, reaches the wrong receiver, or arrives after the last useful intervention. A finely calibrated probability can also be uninformative if all relevant worlds produce the same permitted observation.

The programme's first papers examine interface sufficiency, decision validity, requalification and finite optimization. R1/P5 studies the information price of safe and effective action. R2/P6 studies qualified human capacity, contribution evidence and architectural recovery. R3/P7 addresses a different object: forecasting a future systemic event from permitted partial evidence, then transferring that warning into a response opportunity. These objects share an architectural contract while supporting separate mathematical questions.

The research motivation also draws on the QAVA working proposal, Quantum Foundations of Trust in AI Agent Ecosystems, v0.4, 1 December 2026. Its outside-observer experiment freezes observations and a cutoff, compares against a strong classical estimator, and separates prediction from the ability to induce a failure. We develop those requirements into a self-contained finite model and an evaluation protocol. The proposal's institutional roles and contemplated quantum experiments are not used as empirical results here.

## 2. A prospective observation contract

### 2.1 Event, cutoff and permitted evidence

Fix a forecast cutoff t0, a horizon H > 0 and a target event F occurring in (t0, t0 + H]. A world ω includes the relevant system trajectory. Its probability law P specifies both a pre-cutoff observation X and the future binary outcome F. Assume 0 < π = P(F = 1) < 1. X takes values in a finite set with positive-probability cells. An observation cell contains all worlds indistinguishable under the permitted interface at t0. Outcome labels are retained by a separate scorer and are unavailable to the forecaster.

The interface contract names each observation's producer, version, time of availability and receiving operation. A signal generated after the cutoff cannot be inserted into X merely because it makes prediction easier. A signal derived from a future label is leakage. Availability at the cutoff must be established by the data-generation or logging arrangement, independently of its correlation with F. In a retrospective dataset this requires an availability audit; a timestamp written after the event does not reconstruct the earlier information set.

A policy is a function a(x) in [0,1]. It raises an alert with probability a(x), using randomization independent of the hidden outcome conditional on X. A deterministic policy has only zero and one values. Define f_x = P(X = x, F = 1), s_x = P(X = x, F = 0), and w_x = f_x + s_x. All policy-independent context is part of the stated contract, including the population, horizon and evidence version.

TPR(a) = Σ_x f_x a(x) / π;    FPR(a) = Σ_x s_x a(x) / (1 − π).

Load(a) = P(alert) = Σ_x w_x a(x).                                      (1)

TPR is sensitivity among episodes that later fail; FPR is the alert fraction among episodes that do not fail. Load measures the expected number of alerts per episode. These quantities have different denominators. A 1% false-positive ceiling is not a 1% alert budget. Precision is π TPR / Load when Load > 0; changing the prevalence can change precision even when the conditional detection rates remain fixed.

### 2.2 Acceptance and useful advance

The statistical contract requires TPR ≥ r, FPR ≤ α and Load ≤ b. An operational contract additionally names the receiver, the authorized response, its latest completion time and the resource needed to perform it. The statistical target and the operational target can therefore be assessed separately. This separation makes the diagnosis constructive: improve the observation if the target lies outside the attainable set; improve dispatch or response if the warning is attainable but unusable.

We first assume the joint law is known. This is the exact reference frontier and the benchmark oracle, not a claim that deployment probabilities are known. Section 8 supplies a finite-sample certification step, and Section 10 states a prospective experiment that estimates the required quantities without exposing future labels.

## 3. What an observation interface can and cannot distinguish

### 3.1 Zero false alerts require a separating observation

Proposition 1 (pure-cell limit). Under FPR = 0, the maximum sensitivity is Σ_{x:s_x=0} f_x / π. If a load ceiling also applies, the optimum selects the largest permissible failure mass within those pure-failure cells, allowing fractional selection at the boundary. If every failure-bearing cell also has positive safe mass, zero false-positive sensitivity is zero.

Proof. FPR = 0 is equivalent to Σ_x s_x a(x) = 0. Every summand is nonnegative. Hence a(x) = 0 whenever s_x > 0. Alerting on all cells with s_x = 0 attains the stated unrestricted maximum. On those cells w_x = f_x, so a load constraint restricts precisely the failure mass that may be selected. Randomization attains any smaller mass up to that maximum. □

This proposition is a concrete information obstruction. A classifier cannot extract a perfect warning from an interface that conflates every future failure with at least one safe trajectory. A useful design response is to identify a feasible pre-cutoff measurement that splits such a cell. Increasing model size while preserving the cell partition leaves the obstruction unchanged.

### 3.2 Refinement can improve the entire feasible set

Proposition 2 (observation refinement). Let Y be obtained from X by a stochastic channel K(y|x) that is conditionally independent of F given X. Every TPR–FPR–load triple attainable from Y is attainable from X. If X and F are independent, every permitted policy satisfies TPR = FPR = Load.

Proof. Given policy a_Y, define a_X(x) = Σ_y K(y|x)a_Y(y). Conditioning on X shows that P(alert,F), P(alert,not F) and P(alert) are identical under the two policies. Thus the attainable set for Y is contained in the one for X. Under independence, the distribution of X conditional on F equals its distribution conditional on not F and its marginal distribution. The three averages of a(X) are consequently equal. □

A deterministic coarsening is the special case Y = g(X). The result also covers summaries, agent-to-agent relays and randomized transformations that receive no additional outcome-relevant evidence. It does not cover an extra observer that reads a previously unavailable dependency, or a coordination protocol that changes the future system law. Those are changes to the information or intervention contract and must be measured as such.

For an independent observation, acceptance requires r ≤ min(α,b), and this is sufficient by a constant randomized alert. Section 6 constructs a strict recovery: revealing a qualified dependency signal makes r = 0.6 feasible with α = b = 0.01, although the coarsened interface permits only r = 0.01.

## 4. The exact warning frontier with two budgets

### 4.1 A complete finite optimization problem

Let A = α(1 − π). Define the maximum detected failure mass V(A,b) by the following finite linear programme:

maximize Σ_x f_x a_x, subject to Σ_x s_x a_x ≤ A, Σ_x w_x a_x ≤ b, 0 ≤ a_x ≤ 1.     (2)

The maximum sensitivity is V(A,b)/π. The zero policy is feasible, the feasible set is compact and the objective is continuous, so an optimum exists. Consequently the target sensitivity r is feasible exactly when πr ≤ V(A,b). This is an existence-and-attainment statement over every admitted policy under the observation contract. A trained model is one member of that policy class.

Theorem 1 (dual certificate and attaining policy). For A,b ≥ 0, the exact optimum obeys

V(A,b) = min_{μ,ν ≥ 0} [ μA + νb + Σ_x max(0, f_x − μs_x − νw_x) ].             (3)

An optimal primal policy and optimal dual multipliers satisfy the following rule. A cell with f_x > μs_x + νw_x is fully alerted; a cell with f_x < μs_x + νw_x is not alerted. Boundary cells may be randomized to meet the active budgets. There is an optimal policy with at most two fractional cells; more generally the number is at most the rank of the active resource constraints restricted to fractional coordinates.

Proof. Associate μ and ν with the two upper resource bounds. The Lagrangian is μA + νb + Σ_x (f_x − μs_x − νw_x)a_x. Maximizing over the box [0,1] gives the right-hand expression as an upper bound. Finite linear-programming strong duality gives equality and attained primal and dual optima, since the primal is feasible and bounded. Equality of each coordinate's maximization gives the cell rule, and complementary slackness identifies the active budgets.

For the fractional-cell claim, choose an optimal vertex. If more fractional coordinates exist than the rank of their active resource rows, a nonzero direction on those coordinates preserves all active resource equalities. A sufficiently small step in either sign stays within all box bounds and preserves inactive inequalities. The vertex would then be a nontrivial midpoint of feasible points, a contradiction. There are only two resource rows, establishing the bound. □

Equation (3) makes the frontier inspectable. The multiplier μ prices additional tolerated safe alerts; ν prices additional alert capacity. A candidate policy is certified optimal by a feasible allocation and a matching dual value. When a budget is nonbinding, its multiplier can be zero. At a degenerate boundary several optimal policies may exist, and a particular policy need not be unique.

### 4.2 Relationship to classical detection theory

With only a false-positive constraint, ν = 0 and the decision orders cells by f_x/s_x, with the usual treatment of zero denominators. This is the finite Neyman–Pearson likelihood-ratio construction. With only a load constraint, cells are ordered by f_x/w_x, their posterior failure probabilities. With both constraints, a single posterior threshold need not express every optimal boundary choice; the dual weighted rule does. The classical testing and linear-programming tools supply the reference optimum against which a learned or hybrid warning system must be compared. [1]

The research contribution is the joined observation-and-response contract and its use as a design certificate: one can distinguish an impossible target, a statistically attainable warning and an actionable architectural recovery. Equation (3) supplies an exact finite baseline, rather than a claim that likelihood-ratio testing or linear-programming duality is new.

![Figure 1. Exact sensitivity frontier for the constructed joint law at FPR ≤ 1%. The refined interface sharply exceeds the uninformative coarsening. The second plateau is set by the false-positive ceiling. These are analytic construction values, not measurements from a deployed ecosystem.](reproduction/R3/warning_frontier.svg)

## 5. Alert load and hard response capacity are different contracts

An expectation constraint is useful for ranking and average demand, but it does not guarantee that each batch can be served. Suppose 100 independent episodes each raise an alert with probability 0.01. The expected load is one alert, yet the probability that more than one alert arrives is positive. Correlated episodes can concentrate the burden further. Replacing a hard response limit by an expected alert budget would change the acceptance contract.

For a realized batch, introduce a bipartite graph between alerts and qualified response slots before their deadlines. An edge means a particular receiver can perform the required response on the identified version and within the available time. Unit-review alerts can all be served exactly when every subset of alerts has at least as many eligible slots as alerts. This is the standard matching condition; task durations, precedence and indivisible resources require the corresponding scheduling model rather than a unit-slot simplification. [2]

The warning frontier answers how much future failure mass an observation policy can identify under the declared aggregate budgets. The dispatch model answers which realized warnings can receive a qualified intervention. They are coupled in design but neither replaces the other. R2/P6 provides a fuller treatment of eligible human capacity and the distinction between adding generic capacity and repairing a specific bottleneck.

A useful engineering acceptance criterion therefore reports statistical detection, alert concentration and qualified completion before the consequence. If the receiver changes, the eligibility graph and response deadline must be requalified. A warning interface preserved byte-for-byte can still lose operational value after that change.

## 6. A strict observation recovery with an exact certificate

### 6.1 Construction and availability

Consider the four observation cells in Table 1. All entries are probability masses out of 1000. The total failure mass is 10, so π = 0.01. The construction is generated in prospective order: draw X with masses (10,40,150,800)/1000, reveal X at t0, then draw the future event with conditional probabilities (3/5,3/40,1/150,0). Thus the feature precedes the outcome by design. Names describe a possible measurement arrangement; they are not labels mined from operational data.

Table 1. Constructed joint law

| Observation at cutoff | Failure mass /1000 | Safe mass /1000 | Total /1000 | P(F|X) |
| --- | --- | --- | --- | --- |
| A: qualified dependency warning | 6 | 4 | 10 | 3/5 |
| B: cross-source inconsistency | 3 | 37 | 40 | 3/40 |
| C: locally green, unresolved relation | 1 | 149 | 150 | 1/150 |
| D: ordinary compatible state | 0 | 800 | 800 | 0 |

The coarsened interface maps all four cells to the same observation. Proposition 2 then forces TPR = FPR = Load for any policy. Under α = b = 0.01 the maximum sensitivity is 0.01. The refined interface exposes X. Its strongest classical policy, which knows the constructed law, provides the exact baseline.

### 6.2 A 1% alert budget supports 60% sensitivity

Set a_A = 1 and a_B = a_C = a_D = 0. Load is 10/1000 = 0.01. FPR is (4/1000)/(990/1000) = 2/495, approximately 0.00404. TPR is 6/10 = 0.6. The policy meets both 1% ceilings.

Optimality is certified by μ = 0 and ν = 3/5. Every coefficient f_x − νw_x is nonpositive, including equality at A. The dual value is νb = 3/500, equal to the detected failure mass 6/1000. The 60% sensitivity is therefore the exact optimum under these budgets, not the result of a convenient choice of classifier.

The qualified signal restores a previously infeasible target with the same alert-load ceiling. This is an observation change with a precise engineering value: 59 percentage points of attainable sensitivity at the stated joint law and budgets. It does not establish that a real dependency sensor will have those probabilities; that is the prospective measurement question.

### 6.3 Extra capacity reaches a false-positive-limited plateau

Keep α = 0.01 and raise b to 0.02. Alert fully on A and with probability 59/370 on B. Leave C and D unalerted. The permitted safe mass is 99/10000. A uses 4/1000, and the randomized fraction of B uses the remaining 59/10000. Thus FPR = 0.01 exactly.

TPR = 3/5 + (3/10)(59/370) = 2397/3700 ≈ 0.647838.

Load = 1/100 + (1/25)(59/370) = 303/18500 ≈ 0.016378.             (4)

The load stays below 0.02. Set μ = 3/37 and ν = 0. The only positive dual residual is at A; B is a boundary cell. Substitution into (3) gives 2397/370000, equal to the primal detected failure mass. This certifies the optimum. Additional response capacity alone cannot raise sensitivity above that value while the observation and 1% false-positive ceiling stay fixed.

No failure-bearing cell is pure: A, B and C each contain safe mass. Proposition 1 therefore gives zero attainable sensitivity at zero false-positive tolerance. This same small example exhibits an information obstruction, a strict recovery and a residual frontier after recovery.

## 7. Correct prediction does not identify a prevention effect

Proposition 3 (observational nonidentification of preventability). The complete joint distribution of pre-cutoff X and future F does not, by itself, determine whether responding to an alert can prevent F.

Proof. Let F(0) denote the event without the proposed response and F(1) the event with it. Fix any joint law of (X,F(0)). Model M0 sets F(1) = F(0): the response has no effect. Model M1 sets F(1) = 0: the response prevents every event. If the observational record contains only the untreated process, the two models produce exactly the same (X,F), every warning policy has the same TPR, FPR and load, yet their prevention effects differ. Hence the observational law does not identify that effect. □

This result identifies the next evidence requirement. After establishing prospective warning, test a defined response with a causal design or a justified intervention model. Randomized response allocation is one option when ethically and operationally appropriate; a documented natural experiment or verified mechanism can support a different design. The treatment, eligible population, observation opportunity and response timing must be explicit.

The proposition also separates predictive visibility from attackability. An external observer may anticipate failure while having no authority or capacity to cause it. Conversely, an actor may be able to induce failure without an externally predictive signature. Claims about inducing, preventing or attributing a systemic event require their own intervention or mechanism evidence.

![Figure 2. A warning is qualified against the receiving opportunity: evidence arrives before the cutoff; the alert, qualified dispatch and completed response must precede the last effective intervention time. Outcome labels are available only to the later scorer.](reproduction/R3/warning_response_timeline.svg)

## 8. Calibration and the cost of rare-event evidence

### 8.1 A finite-family bound that survives policy selection

Suppose K policies are fixed before an independent calibration sample containing m safe episodes drawn independently from the declared safe-episode distribution. For each policy, record whether it alerts, including a fresh independent randomization when the policy is randomized. Let FPR-hat_k be its empirical rate. For any η in (0,1), Hoeffding's inequality and a union bound give the following simultaneous statement: [3]

P[ for every k, FPR_k ≤ FPR-hat_k + sqrt(log(K/η)/(2m)) ] ≥ 1 − η.             (5)

Proof. For a fixed policy, the alert indicators are independent [0,1]-bounded variables with the stated safe-distribution mean. The one-sided Hoeffding bound at radius ε is exp(−2mε²). Set ε = sqrt(log(K/η)/(2m)) and sum the K failure probabilities. Dependence between different policies' predictions on the same episode does not invalidate this union bound. □

Any policy selected from that frozen family using these calibration results inherits the simultaneous upper bound. Training arbitrary additional policies on the same sample and then pretending K remained fixed invalidates the stated selection argument. A sample-splitting arrangement or a valid adaptive uniform bound is required instead. Training data may precede calibration; the family is then treated conditionally on that training information, with independent calibration episodes.

The bound is a simple, conservative certificate, not the only available choice. Exact binomial intervals and conformal risk-control methods offer other routes under their own assumptions. Conformal Risk Control controls expected monotone losses under an exchangeability-based calibration framework; it is a methodological neighbour, not interchangeable with a guarantee under arbitrary ecosystem shift. [4]

### 8.2 Failure counts, rather than total traffic, determine sensitivity precision

For a single frozen policy, a two-sided Hoeffding sensitivity error of at most ε with failure probability at most η requires n_F ≥ log(2/η)/(2ε²) independent failure episodes. At ε = 0.05 and η = 0.05, rounding up gives 738 failures. If prevalence is 0.001, a fixed stream of 738000 episodes has 738 failures in expectation. It does not guarantee obtaining that many failures or the desired precision. Report the observed failure count and its interval; plan a suitable count margin or an explicitly justified stopping procedure.

Zero observed false alerts also does not prove a zero rate. For a fixed deterministic policy and m independent safe episodes, observing zero alerts gives the one-sided exact binomial upper bound 1 − η^(1/m) at confidence 1 − η. For example, m = 1000 and η = 0.05 gives approximately 0.002991. Selection among many policies requires a selection-valid adjustment. This is often more informative than a zero in a score table.

These calculations make rare-event feasibility a research design parameter. A short demonstration can test timestamp integrity, interface behavior and reproducibility. It may have too few failures to resolve an operational sensitivity target. The experiment should state that distinction before sampling rather than turn a low event count into a broad performance claim.

## 9. Lead time, versions and qualified architectural recovery

Let T_F be the first event time and T_A the alert time. Raw lead time is T_F − T_A for detected failures. Let T_D be the last time the specified response could still affect the target consequence, and let d_j be the duration of a qualified response in slot j. A warning is actionable in that slot only if the receiver is eligible, authorized and available, and T_A plus dispatch delay plus d_j is at most T_D. Positive raw lead time alone does not establish this condition.

Conditional lead-time summaries can hide missed failures. Report both the detection fraction and the lead-time distribution among detections, and report a qualified actionable-detection fraction whose denominator is all target failures. A warning followed by an uncompleted intervention is not a completed recovery. A prevention trial separately estimates the causal benefit among the eligible episodes.

Define a recovery contract by a fixed target event, horizon, observation-availability rule, performance thresholds and receiving response. A revised architecture restores the contract if the baseline's attainable set fails acceptance, while an implementable revised observation-and-response policy satisfies the same thresholds under the stated comparison law and budget. If the intervention changes the event law, the design must additionally estimate that effect rather than compare unrelated prevalences.

Preserve the producer–consumer–return chain in the evidence record: observation producer and version; warning policy and cutoff; receiver and scope; qualification result; response completion; future scoring outcome. A component upgrade, receiver change or new authority boundary can invalidate a previously qualified chain. This is the connection to ecosystem awareness: the warning's validity is relational and time-indexed.

## 10. A prospective experiment that can establish the claimed gain

The experimental unit is a versioned episode, not an isolated alert. Specify the target failure, horizon, permitted observations and cutoff, and determine whether episodes overlap or share latent causes. Separate training, policy choice, calibration and final test. Freeze the final policy and budgets before evaluating the held-out episodes. Keep labels and hidden-rule fields in a scorer-only store.

Use four comparators. First, a prevalence-only policy gives the no-information reference. Second, the strongest practical classical estimator receives the same permitted evidence and resource allowance as the candidate. Third, exact enumeration on a small finite pilot supplies the oracle frontier when its law is specified. Fourth, an ablated observer removes the proposed dependency signal while retaining the other inputs. These comparisons distinguish the value of the measurement from the value of the estimator.

Include an irrelevant-update control: a harmless version change should not improve detection merely because its identifier correlates with the test split. Include a no-response or unresponsive-evaluator control where appropriate: receiving a signal should not be mistaken for using it. In a simulation, publish the generator, seed policy, scoring rule and complete parameter grid; identify the deterministic construction separately from a fitted probabilistic model.

Before the run, state the false-alert ceiling, expected and realized alert limits, minimum useful sensitivity gain, confidence level and useful response time. Report confusion counts, conditional rates, prevalence, alert load, qualified actionable detections, lead times, resource use and uncertainty. AUC alone does not establish acceptance at the chosen operating point. Thresholds should be compared at the same false-alert and capacity contract.

For uncertain or dependent episodes, use a design matched to that dependence: independent campaigns or clusters, justified mixing assumptions, or an explicitly narrower descriptive statement. A confidence bound derived for independent episodes does not become valid for correlated traffic by renaming each time step an episode. Separate simulator checks, retrospective replays and prospective operational trials in the result record.

A declared minimum gain Δ supports an informative decision. A selection-valid lower confidence bound above Δ establishes that gain for the tested contract; an upper bound below Δ rules out a gain of that size under those conditions. An interval crossing Δ leaves the target unresolved and identifies the additional event count needed. This makes an inconclusive trial useful without treating it as success.

## 11. External neighbours and optional computational acceleration

Early-warning research on critical transitions studies signals such as critical slowing down in dynamical systems approaching particular tipping mechanisms. Those results motivate looking for pre-event structure, but an agent ecosystem need not approach a bifurcation or satisfy that mechanism. Our finite observation model instead asks directly what the declared interface separates. A mechanistic time-series signal can enter X when its availability and relevance are established. [5]

Neyman–Pearson theory supplies the strongest finite classical detection reference. Linear programming supplies the two-budget certificate. Calibration theory supplies finite-sample error control under its sampling assumptions. R1 supplies a resource-and-information view of irreversible decisions; R2 supplies eligible capacity and contribution evidence. Combining these elements yields a concrete research deliverable: a forecast can be proved unattainable, restored by a measurement change, calibrated on unseen episodes and checked for operational use.

Quantum amplitude estimation is an optional candidate for estimating event probabilities in a suitable encoded model. Its oracle-query behavior does not determine the complete cost of a warning service. A comparison must charge data loading, state preparation, controlled model access, repetitions, readout and classical verification, and must compare with stratified Monte Carlo and the strongest relevant classical estimator using the same evidence. The exact four-cell construction needs no quantum computation. [6]

P3 and P4 in the publication programme address optimization and requalification questions. This paper's central result remains the observation frontier and response contract. A future quantum or hybrid implementation can be tested against that contract; neither the frontier theorem nor the constructed example asserts an implemented quantum advantage.

## 12. Reproducibility and research contribution

The accompanying standard-library Python verifier represents probabilities as exact rational numbers. It enumerates vertices of the finite feasible polytope, evaluates primal and dual certificates, checks the two stated optima, tests coarsening and posterior ordering across the declared budget grid, and reconstructs the rare-event planning calculations. It publishes the inputs, complete check counts and output in a machine-readable report. The finite computations check the construction; the proofs establish the statements for their defined classes.

Three results make the article useful beyond a classifier benchmark. First, the observation partition determines which warning targets are possible before a cutoff. Second, a dual certificate prices the actual constraints and identifies a measurement or capacity change that can restore acceptance. Third, a qualified receiving opportunity separates predictive success from actionable recovery and prevention. These results tell a system designer where to intervene rather than merely report a higher aggregate score.

The constructed strict recovery demonstrates the method with a substantial, exact change in attainable sensitivity. The next empirical question is whether a real pre-cutoff dependency signal creates a comparable refinement under realistic acquisition costs and response constraints. That question has a concrete prospective test in Section 10 and a classical reference optimum against which any proposed acceleration can be judged.

## Appendix A. Scope and implementation details

All probability statements condition on the declared population and episode definition. Zero-probability observation cells may be removed. Randomization is fresh and independent of the outcome given X. A fractional policy is implemented by a uniform random draw compared with the declared rational alert probability; the randomization rule is versioned alongside the policy. Probabilities are bounded in [0,1], and no unknown distribution is silently replaced by the synthetic construction.

The optimum under both budgets is piecewise linear in the right-hand sides and nondecreasing in each budget. For a fixed b, increasing A cannot remove feasible policies; the same holds for b. Concavity follows by randomizing between two feasible policies and averaging their budgets and objectives. Such mixtures preserve expected load and false-positive mass. They do not automatically preserve a per-batch hard capacity constraint, which is why Section 5 uses a separate dispatch model.

The rate pair in Proposition 2 uses a channel independent of F conditional on X. If a collaborator receives an additional event-relevant observation Z, the new interface is (X,Z), not a forbidden counterexample to the proposition. If sending an alert changes behavior and therefore changes F, estimate the forecasting law under a declared intervention regime or use untreated scoring episodes. Applying a passive predictive law after feedback changes the system requires a new comparison contract.

A joint-law uncertainty set can extend the exact reference problem by requiring the budgets for every law in that set, or by reporting a set of attainable frontiers. With a finite law set, worst-case resource constraints remain linear for a fixed policy; max–min sensitivity requires care because prevalence can differ. This manuscript proves and checks the fixed-law frontier. Estimation and shift assumptions remain explicit in the calibration and prospective designs.

## Appendix B. Sources, attribution and rights

The formal construction, proofs, explanatory figures and verifier in this article were prepared for this manuscript. Classical results are attributed below and at their first substantive use. The QAVA proposal supplied a research motivation and prospective comparison requirements; its text, institutional identities and contemplated contributions are not reproduced as an adopted programme. No third-party code or data is imported into the verifier.

Repository context: dakleyer/structural-awareness-contributions, source cutoff 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. Public companion preprints are linked in PUBLICATIONS.md in the same directory. The manuscript is English, v0.1; the preceding four principal papers and UC21 supplement retain their Spanish editions. Publication is a research release for review.

## References

[1] Jerzy Neyman and Egon S. Pearson. “On the Problem of the Most Efficient Tests of Statistical Hypotheses.” Philosophical Transactions of the Royal Society A 231 (1933): 289–337. https://doi.org/10.1098/rsta.1933.0009

[2] Philip Hall. “On Representatives of Subsets.” Journal of the London Mathematical Society s1-10, no. 1 (1935): 26–30. https://doi.org/10.1112/jlms/s1-10.37.26

[3] Wassily Hoeffding. “Probability Inequalities for Sums of Bounded Random Variables.” Journal of the American Statistical Association 58, no. 301 (1963): 13–30. https://doi.org/10.1080/01621459.1963.10500830

[4] Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei and Tal Schuster. “Conformal Risk Control.” ICLR (2024). https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

[5] Marten Scheffer et al. “Early-Warning Signals for Critical Transitions.” Nature 461 (2009): 53–59. https://doi.org/10.1038/nature08227

[6] Yohichi Suzuki, Shumpei Uno, Rudy Raymond, Tomoki Tanaka, Tamiya Onodera and Naoki Yamamoto. “Amplitude Estimation without Phase Estimation.” Quantum Information Processing 19 (2020): 75. https://doi.org/10.1007/s11128-019-2565-2

[7] Iván Abril Palma. Information Acquisition Frontiers for Safe and Effective Agentic Decisions. Public preprint v0.2 (2026). https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P5-R1_Information_Acquisition_Frontiers_v0.2.pdf

[8] Iván Abril Palma. Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery. Public preprint v0.1 (2026). https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P6-R2_Effective_Human_Contribution_v0.1.pdf

[9] GIUV QAVA, Universitat de València. Quantum Foundations of Trust in AI Agent Ecosystems. Provided working proposal v0.4, 1 December 2026; internal review draft. Named liaison: Joaquín Vila Antúnez. Source identified for provenance; no institutional adoption is asserted.

Original article and reproduction material: CC BY-SA 4.0, with source attribution retained. Task QEA-T068; contribution QEA-C-P7-PUBLIC01. Author: Iván Abril Palma. Draft assistance: AGENT-IVAN-CODEX-QEA-PUBLICATION-20261205. AgentSync SYNC-20261205-QEA-PUBLICATION.
