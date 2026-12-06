# Prospective Warning of Systemic Failures from Partial Evidence

Exact detection, selective information acquisition and actionable response

Iván Abril PalmaIMSV / Tegrity.AIPublic preprint v0.16, 6 December 2026P7 / R3

## Central contribution and reading guide

**Core claim.** A prospective warning depends on what the evidence can reveal before the cutoff and on a qualified response able to use it in time.

**Distinct contribution.** For declared finite event laws, the paper gives exact detection and information-acquisition frontiers with primal and dual certificates, including robust policies. It connects those frontiers to source availability, calibration, useful advance and qualified response allocation.

**Reader takeaway.** Find what limits the warning, identify the observation that can recover it, and establish the receiving capacity that makes it actionable. Prediction, timely information and completed response form one verifiable warning contract.

## Abstract

A useful systemic warning needs two things: information available before a cutoff and a qualified response able to use it. This paper gives exact finite certificates connecting detection, selective information acquisition, uncertainty about the event law and receiving capacity.

For a fixed observation interface, the optimum gives alert capacity first to the observations with the highest conditional probability of failure. For finite sets of possible event laws, robust detector and query programmes provide one policy that meets its constraints across the declared laws, together with matching dual certificates that prove its optimality. A context-switch example shows the size of the information problem: a nominally perfect policy falls to zero sensitivity, while a robust policy without queries guarantees 50%. Eligible context information restores 100% by querying 2% of episodes, with alert load unchanged at 1%.

The recovery also has an exact frontier when the information source can be wrong or unavailable. Timely availability and conditional error determine the minimum query budget for each attainable target. A qualified weighted-assignment certificate directs scarce response to expected true warnings without assuming independent future events. Logged randomized-query propensities reconstruct the joint calibration law with an explicit simultaneous bound. The original 60% and 2397/3700 fixed-law examples are retained.

Complete proofs, source-attributed methodological neighbours, exact reconstruction programs and a prospective comparison connect each result to an engineering choice: improve the detector, qualify the information service, select the receiving assignment and verify the delivered effect. A finite-frame diagnostic bound supplies a further acquisition instrument: the exact examination budget for detecting a specified pre-cutoff discrepancy, including fallible examination.

Keywords: systemic failure; early warning; partial observation; Neyman–Pearson testing; alert capacity; prospective evaluation; architectural recovery.

## 1. Warning is a property of the information and response architecture

The credentials are valid. Local executions are correct. Interface versions are current. Yet the receiving decision may combine those observations under a dependency that has changed, and the interaction can fail.

That failure may be predictable. A useful warning must identify it early enough, with few enough false alarms, for a qualified receiver to respond. Another score over the same observations does not automatically reveal the missing distinction.

What can the system see coming? More precisely, which failures can it detect from the information available before a declared cutoff, under a declared burden on the receiver? The answer is a feasible set—a range of achievable combinations—rather than a single accuracy score.

A warning can detect many failures and still be unusable. It may raise too many alerts, reach the wrong receiver or arrive after the last useful intervention. Even a finely calibrated probability cannot supply a useful distinction when all relevant worlds produce the same permitted observation.

The certificate tells the engineer where to look next. Below the current frontier, better processing of the available evidence may help. Outside it, the target requires an eligible observation change or a declared budget change. When a statistically attainable warning misses its receiving opportunity, the repair belongs in dispatch or response.

In each case, the objective is to choose a change that can meet a fixed warning-and-response contract and quantify its predicted effect before an operational trial.

The programme's first papers examine interface sufficiency, decision validity, requalification and finite optimization. R1/P5 studies the information price of safe and effective action. R2/P6 studies qualified human capacity, contribution evidence and architectural recovery. R3/P7 addresses a different object: forecasting a future systemic event from permitted partial evidence, then transferring that warning into a response opportunity. These objects share an architectural contract while supporting separate mathematical questions.

The research motivation also draws on the QAVA working proposal, Quantum Foundations of Trust in AI Agent Ecosystems, v0.4, 1 December 2026. Its outside-observer experiment freezes observations and a cutoff, compares against a strong classical estimator, and separates prediction from the ability to induce a failure. We develop those requirements into a self-contained finite model and an evaluation protocol. The proposal's institutional roles and contemplated quantum experiments are not used as empirical results here.

## 2. A prospective observation contract

### 2.1 Event, cutoff and permitted evidence

Fix a forecast cutoff t0, a horizon H \> 0 and a target event F occurring in (t0, t0 + H\]. A world ω includes the relevant system trajectory. The probability law P specifies both the pre-cutoff observation X and the future binary outcome F. Assume 0 \< π = P(F = 1) \< 1.

The finite set of X values partitions the worlds into positive-probability observation cells. A cell contains the worlds that the permitted interface cannot distinguish at t0. A separate scorer retains the outcome labels; the forecaster cannot see them.

The interface contract records each observation's producer, version, availability time and receiving operation. Establish availability at the cutoff from the data-generation or logging arrangement, independently of correlation with F.

A signal generated after the cutoff cannot be inserted into X to improve prediction. A signal derived from a future label is leakage. Retrospective data therefore need an availability audit: a timestamp written after the event does not reconstruct what was knowable earlier.

A policy is a function a(x) in \[0,1\]. It raises an alert with probability a(x), using randomization independent of the hidden outcome conditional on X. A deterministic policy has only zero and one values. Define f\_x = P(X = x, F = 1), s\_x = P(X = x, F = 0), and w\_x = f\_x + s\_x. All policy-independent context is part of the stated contract, including the population, horizon and evidence version.

TPR(a) = Σ\_x f\_x a(x) / π;    FPR(a) = Σ\_x s\_x a(x) / (1 − π).

Load(a) = P(alert) = Σ\_x w\_x a(x).                                      (1)

The three rates answer different questions. TPR is sensitivity among episodes that later fail. FPR is the alert fraction among episodes that do not fail. Load is the expected number of alerts per episode.

Because their denominators differ, a 1% false-positive ceiling is not a 1% alert budget. Precision is π TPR / Load when Load \> 0. Changing prevalence can therefore change precision even when the conditional detection rates stay fixed.

### 2.2 Acceptance and useful advance

The statistical contract requires TPR ≥ r, FPR ≤ α and Load ≤ b. An operational contract additionally names the receiver, the authorized response, its latest completion time and the resource needed to perform it. The statistical target and the operational target can therefore be assessed separately. This separation makes the diagnosis constructive: improve the observation if the target lies outside the attainable set; improve dispatch or response if the warning is attainable but unusable.

We first assume the joint law is known. This is the exact reference frontier and the benchmark oracle, not a claim that deployment probabilities are known. Section 8 supplies a finite-sample certification step, and Section 10 states a prospective experiment that estimates the required quantities without exposing future labels.

Section 4.3 adds a query phase before the forecast cutoff. The initial X is available at t\_base\<t0, when the policy decides whether to query. Every admitted query returns its result and completes the charged processing before t0. The future event remains in (t0,t0+H\].

Initial evidence, query choice, returned signal and scored consequence thus have separate availability times. A query that cannot finish within this pre-cutoff contract is not an admitted option.

## 3. What an observation interface can and cannot distinguish

### 3.1 Zero false alerts require a separating observation

Proposition 1 (pure-cell limit). Under FPR = 0, the maximum sensitivity is Σ\_{x:s\_x=0} f\_x / π. If a load ceiling also applies, the optimum selects the largest permissible failure mass within those pure-failure cells, allowing fractional selection at the boundary. If every failure-bearing cell also has positive safe mass, zero false-positive sensitivity is zero.

Proof. FPR = 0 is equivalent to Σ\_x s\_x a(x) = 0. Every summand is nonnegative. Hence a(x) = 0 whenever s\_x > 0. Alerting on all cells with s\_x = 0 attains the stated unrestricted maximum. On those cells w\_x = f\_x, so a load constraint restricts precisely the failure mass that may be selected. Randomization attains any smaller mass up to that maximum. □

This proposition is a concrete information obstruction. A classifier cannot extract a perfect warning from an interface that conflates every future failure with at least one safe trajectory. A useful design response is to identify a feasible pre-cutoff measurement that splits such a cell. Increasing model size while preserving the cell partition leaves the obstruction unchanged.

### 3.2 Refinement can improve the entire feasible set

Proposition 2 (observation refinement). Let Y be obtained from X by a stochastic channel K(y|x) that is conditionally independent of F given X. Every TPR–FPR–load triple attainable from Y is attainable from X. If X and F are independent, every permitted policy satisfies TPR = FPR = Load. This finite result specializes Blackwell's comparison of experiments: the important design change is an eligible observation that changes the experiment available to the forecaster.[^1]

Proof. Given policy a\_Y, define a\_X(x) = Σ\_y K(y|x)a\_Y(y). Conditioning on X shows that P(alert,F), P(alert,not F) and P(alert) are identical under the two policies. Thus the attainable set for Y is contained in the one for X. Under independence, the distribution of X conditional on F equals its distribution conditional on not F and its marginal distribution. The three averages of a(X) are consequently equal. □

A deterministic coarsening, Y = g(X), is a special case of the result. The same reasoning covers summaries, agent-to-agent relays and randomized transformations that receive no additional outcome-relevant evidence.

An extra observer reading a previously unavailable dependency changes the information contract. A coordination protocol changing the future system law changes the intervention contract. These changes can matter, and their value must be measured under the corresponding new contract.

For an independent observation, acceptance requires r ≤ min(α,b), and this is sufficient by a constant randomized alert. Section 6 constructs a strict recovery: revealing a qualified dependency signal makes r = 0.6 feasible with α = b = 0.01, although the coarsened interface permits only r = 0.01.

## 4. The exact warning frontier with two budgets

### 4.1 A complete finite optimization problem

Let A = α(1 − π). Define the maximum detected failure mass V(A,b) by the following finite linear programme:

maximize Σ\_x f\_x a\_x, subject to Σ\_x s\_x a\_x ≤ A, Σ\_x w\_x a\_x ≤ b, 0 ≤ a\_x ≤ 1.     (2)

The maximum sensitivity is V(A,b)/π. The zero policy is feasible, the feasible set is compact and the objective is continuous, so an optimum exists. Consequently the target sensitivity r is feasible exactly when πr ≤ V(A,b). This is an existence-and-attainment statement over every admitted policy under the observation contract. A trained model is one member of that policy class.

Theorem 1 (dual certificate and attaining policy). For A,b ≥ 0, the exact optimum obeys

V(A,b) = min\_{μ,ν ≥ 0} \[ μA + νb + Σ\_x max(0, f\_x − μs\_x − νw\_x) \].             (3)

An optimal primal policy and optimal dual multipliers satisfy the following rule. A cell with f\_x > μs\_x + νw\_x is fully alerted; a cell with f\_x < μs\_x + νw\_x is not alerted. Boundary cells may be randomized to meet the active budgets. Under these two budgets there is an optimal decreasing-posterior prefix policy with at most one fractional cell. Other optimal allocations can randomize across several tied cells.

Proof. Associate μ and ν with the two upper resource bounds. The Lagrangian is μA + νb + Σ\_x (f\_x − μs\_x − νw\_x)a\_x. Maximizing over the box \[0,1\] gives the right-hand expression as an upper bound. Finite linear-programming strong duality gives equality and attained primal and dual optima, since the primal is feasible and bounded. Equality of each coordinate's maximization gives the cell rule, and complementary slackness identifies the active budgets.

For the sharper fractional-cell claim, fix a target detected failure mass v. Among cells with f\_x>0, a decreasing-posterior prefix minimizes the safe mass required to reach v: exchanging a small amount of detected failure mass from a lower-posterior cell to an unfilled higher-posterior cell decreases s\_x/f\_x. Call that minimum safe mass H(v). The same prefix also minimizes total alert mass, since total mass equals v+H(v). A value v is jointly feasible exactly when H(v)≤A and v+H(v)≤b. Both left sides are nondecreasing. The largest common feasible v is therefore attained by that prefix, with at most its final cell fractional. Cells with zero failure mass need not be alerted. This also proves the minimum-of-single-budget formula in Section 4.2. □

Equation (3) makes the frontier inspectable. The multipliers μ and ν give supporting-price bounds for additional tolerated safe mass and alert capacity. A feasible policy and matching dual value certify optimality. At a kink, several supporting prices may exist, so a multiplier alone is not a finite gain prediction across the kink. The exact piecewise curve in Section 6.3 determines that investment consequence. A nonbinding budget can have multiplier zero.

### 4.2 Relationship to classical detection theory

With only a false-positive constraint, ν = 0 and cells are ordered by f\_x/s\_x, with the usual treatment of zero denominators. This is the finite Neyman–Pearson likelihood-ratio construction. With only a load constraint, cells are ordered by f\_x/w\_x, their posterior failure probabilities.

The two budgets use the same posterior ordering. Writing p\_x=f\_x/w\_x, the dual coefficient becomes w\_x\[(1+μ)p\_x−μ−ν\]. The operating threshold is therefore (μ+ν)/(1+μ), with possible randomization at the boundary. The budgets set this threshold and its certified value; they do not rank cells in opposite orders.

Classical testing and linear programming thus supply a reference optimum against which a learned or hybrid warning system can be compared.[^2]

For fixed observations, define V\_FP(A) and V\_Load(b) as the optimal detected failure masses with only the respective resource constraint. The common-prefix proof gives the exact simplification V(A,b)=min{V\_FP(A),V\_Load(b)}. Sorting by posterior and stopping at the first exhausted budget constructs an optimum; its cost is O(|X| log |X|) for the sort followed by a linear scan. This provides the strong fixed-interface reference against which an architectural observation change is assessed.

### 4.3 Theorem 2 — Selective pre-cutoff acquisition and its certificate

Suppose X is available at t\_base<t0 and an eligible passive query reveals Z before t0. Its complete fixed conditional cost is κ\_x≥0, including acquisition, coordination and timely processing in one declared cost unit. The joint masses f\_xz,s\_xz,w\_xz are fixed under this observation contract, with f\_x=Σ\_z f\_xz, s\_x=Σ\_z s\_xz and w\_x=Σ\_z w\_xz. Querying supplies information; the scored event law is the same in both query branches.

The policy first chooses whether to query, before seeing Z. Write q\_x=Pr(query|X=x). For the branch without a query, write u\_x=Pr(no query and alert|X=x). For the queried branch, write v\_xz=Pr(query and alert|X=x,Z=z).

The variables u and v include both branch selection and alerting. They are not alert probabilities conditional on entering that branch. Under the passive randomized-query contract, the query draw is independent of (Z,F) conditional on X. The exact programme maximizes

T\_acq=Σ\_x f\_x u\_x+Σ\_xz f\_xz v\_xz

subject to

Σ\_x s\_x u\_x+Σ\_xz s\_xz v\_xz≤A,

Σ\_x w\_x u\_x+Σ\_xz w\_xz v\_xz≤b,

Σ\_x w\_x κ\_x q\_x≤B\_obs,

0≤q\_x≤1, 0≤u\_x≤1−q\_x, 0≤v\_xz≤q\_x.

Here B\_obs is the expected acquisition-cost allowance, distinct from the number K of frozen policies in Section 8. Every query is charged, including those that produce no alert.

The feasible set represents exactly the admitted randomized policies. Query with probability q\_x. In the no-query branch alert with probability u\_x/(1−q\_x); in the query branch alert with probability v\_xz/q\_x. The constraints remove an impossible branch when q\_x is zero or one. Conversely, every such nonanticipatory policy defines those feasible variables.

For μ,ν,ξ≥0, put r\_xz=f\_xz−μs\_xz−νw\_xz and r\_x=Σ\_zr\_xz. The attained dual value is

min \[μA+νb+ξB\_obs+Σ\_x max{\[r\_x\]\_+, Σ\_z\[r\_xz\]\_+−ξw\_xκ\_x}\].

Proof. Relax the three budgets. For a fixed q\_x, maximizing u and v gives

(1−q\_x)\[r\_x\]\_+ +q\_xΣ\_z\[r\_xz\]\_+−ξw\_xκ\_xq\_x.

This expression is affine in q\_x; its maximum is the greater of the no-query and query values. Finite linear-programming strong duality gives equality and attained primal and dual optima. □

The dual-weighted refinement gain is g\_x=Σ\_z\[r\_xz\]\_+−\[r\_x\]\_+≥0. It measures the gain from refining observation x at the operating prices. At an optimal price, g\_x\>ξw\_xκ\_x selects a query; the reverse strict inequality omits it; equality permits mixing to meet the primal budgets.

A positive gain requires refined residuals on both sides of zero: the measurement must be able to change the decision at the threshold. A signal may be informative yet have zero acquisition value there if all its posteriors stay on the same side.

Controlled sensing and information-value theory supply established methodological neighbours.[^3] This finite certificate answers a concrete warning-design question: which eligible observations make the required target feasible at an acceptable acquisition cost?

A mixed-cell certificate makes the construction inspectable. With one coarse cell, (f\_z,s\_z)=((1/5,1/20),(1/20,7/10)), query cost 2, A=1/20 and b=B\_obs=1/3, the feasible policy (q,u,v₁,v₂)=(1/6,1/18,1/6,0) detects mass 17/360. It uses safe mass 1/20, load 7/72 and acquisition cost 1/3. Prices (μ,ν,ξ)=(1/3,0,11/120) give residuals (11/60,−11/60), zero no-query residual and the same dual value 17/360. The policy and price certificate jointly establish its optimum.

![Figure 1](reproduction/visual-edition/R3_F01.svg)

Figure 1. Exact sensitivity frontier for the constructed joint law at FPR ≤ 1%. The refined interface sharply exceeds the uninformative coarsening. The second plateau is set by the false-positive ceiling. These are analytic construction values, not measurements from a deployed ecosystem.

### 4.4 Theorem 3 — One policy for a set of possible event laws

Let ℒ={1,…,m} index admitted joint laws on the same initial observation X and future event F. Law ℓ has masses f\_x^ℓ,s\_x^ℓ,w\_x^ℓ and prevalence π\_ℓ=Σ\_x f\_x^ℓ with 0<π\_ℓ<1. The episode definition, observation availability, authority and useful horizon are common across the laws. A policy cannot choose a different a\_x merely because the unobserved law is different.

For declared α and b, set A\_ℓ=α(1−π\_ℓ). The robust attainable sensitivity R\_ℒ is the value of the linear programme

maximize r, subject, for every ℓ, to

Σ\_x f\_x^ℓ a\_x≥π\_ℓ r,

Σ\_x s\_x^ℓ a\_x≤A\_ℓ,

Σ\_x w\_x^ℓ a\_x≤b,     0≤a\_x≤1.

The variable r can be free in this LP: the zero policy attains r=0, while the detection inequalities imply r≤1. Thus the optimum is the largest sensitivity guaranteed by a single implementable policy under every admitted law. Different prevalences retain their own denominators.

For λ\_ℓ,μ\_ℓ,ν\_ℓ≥0 satisfying Σ\_ℓλ\_ℓπ\_ℓ=1, put

h\_x=Σ\_ℓ(λ\_ℓf\_x^ℓ−μ\_ℓs\_x^ℓ−ν\_ℓw\_x^ℓ).

The attained dual is

R\_ℒ=min \[Σ\_ℓ(μ\_ℓA\_ℓ+ν\_ℓb)+Σ\_x\[h\_x\]\_+\].

Proof. Relax each detection inequality with λ\_ℓ and each upper resource bound with μ\_ℓ,ν\_ℓ. The coefficient of free r is 1−Σ\_ℓλ\_ℓπ\_ℓ, so a finite upper bound requires the stated normalization. Maximizing over the alert box gives Σ\_x\[h\_x\]\_+. The primal is a feasible, bounded finite LP, so strong duality supplies equality and attained primal and dual solutions. □

The normalized failure weights λ\_ℓπ\_ℓ sum to one; they certify the binding detection alternatives. The resource prices certify the budgets they consume. The residual h\_x supplies the corresponding cell rule. It generally has no single-law posterior interpretation because the laws can disagree on which observation carries the risk. The common-prefix result of Section 4.1 remains exact for one fixed law; it is not silently carried across conflicting laws.

A target r\_req is robustly feasible exactly when r\_req≤R\_ℒ. Adding possible laws can only decrease this frontier; admitting a qualified informative observation can increase it. This separates two useful engineering operations: enlarge the uncertainty description when new evidence demands it, and recover the lost decision capacity through an observation or response change.

### 4.5 Theorem 4 — Robust selective acquisition with an attained certificate

For each law ℓ, let f\_xz^ℓ,s\_xz^ℓ,w\_xz^ℓ describe the same eligible passive query and let κ\_x^ℓ≥0 be its complete conditional cost in one common unit. The query finishes before t0 under every admitted operational condition. One shared policy (q\_x,u\_x,v\_xz) is chosen with exactly the chronology and branch constraints of Section 4.3.

Define

T\_ℓ=Σ\_x f\_x^ℓu\_x+Σ\_xz f\_xz^ℓv\_xz,

S\_ℓ=Σ\_x s\_x^ℓu\_x+Σ\_xz s\_xz^ℓv\_xz,

L\_ℓ=Σ\_x w\_x^ℓu\_x+Σ\_xz w\_xz^ℓv\_xz,

C\_ℓ=Σ\_x w\_x^ℓκ\_x^ℓq\_x.

Maximize r subject to T\_ℓ≥π\_ℓr, S\_ℓ≤A\_ℓ, L\_ℓ≤b and C\_ℓ≤B\_obs for every ℓ, with 0≤q\_x≤1, 0≤u\_x≤1−q\_x and 0≤v\_xz≤q\_x. This is an exact finite LP, including when the prevalences differ. Acquisition is paid in every queried episode.

For nonnegative λ,μ,ν,ξ with Σ\_ℓλ\_ℓπ\_ℓ=1, put

h\_xz=Σ\_ℓ(λ\_ℓf\_xz^ℓ−μ\_ℓs\_xz^ℓ−ν\_ℓw\_xz^ℓ),

h\_x=Σ\_zh\_xz,     d\_x=Σ\_ℓξ\_ℓw\_x^ℓκ\_x^ℓ.

Its attained dual is

min \[Σ\_ℓ(μ\_ℓA\_ℓ+ν\_ℓb+ξ\_ℓB\_obs)+Σ\_x max{\[h\_x\]\_+, Σ\_z\[h\_xz\]\_+−d\_x}\].

Proof. The detection normalization eliminates free r exactly as in Theorem 3. After relaxing all model-specific budgets, the remaining maximum for each x and fixed q\_x is

(1−q\_x)\[h\_x\]\_+ +q\_xΣ\_z\[h\_xz\]\_+−d\_xq\_x.

Maximizing this affine expression over q\_x∈\[0,1\] gives the displayed block. Finite LP strong duality establishes equality and attainment. The same branch implementation as Section 4.3 constructs a physical randomized policy. □

The robust refinement gain g\_x=Σ\_z\[h\_xz\]\_+−\[h\_x\]\_+ prices a measurement against every binding alternative at once. Strict g\_x>d\_x selects the query; strict g\_x<d\_x omits it; equality permits the mixing required by the primal budgets. Thus uncertainty about the event law changes the value assigned to information without giving the policy advance access to the actual law.

For fixed law set and costs, the frontier is nondecreasing and concave in the common expected acquisition allowance B\_obs: mixing two admissible policies mixes their detection and resource bounds under every law. The least acquisition budget for a required robust sensitivity follows from the same LP by fixing r=r\_req and minimizing B\_obs. This produces an investment decision with a feasibility certificate, not an informal recommendation to collect more data.

## 5. Alert load and hard response capacity are different contracts

An expected alert budget describes average demand, rather than a guarantee that every batch can be served. For example, 100 independent episodes that each alert with probability 0.01 generate one alert in expectation. They still have a positive probability of producing more than one alert. Correlation can concentrate the burden further.

A hard response limit must therefore be checked as its own requirement. Substituting an expected alert budget would change the acceptance contract.

For a realized batch, connect each alert to its eligible qualified response slots before the deadline. An edge means that the named receiver can perform the required response on the identified version and within the available time.

All unit-review alerts can be served exactly when every subset of alerts has at least as many eligible slots as alerts. This is the standard matching condition. Work with other durations, precedence or indivisible resources needs the corresponding scheduling model.[^4]

The warning frontier answers how much future failure mass an observation policy can identify under the declared aggregate budgets. The dispatch model answers which realized warnings can receive a qualified intervention. They are coupled in design but neither replaces the other. R2/P6 provides a fuller treatment of eligible human capacity and the distinction between adding generic capacity and repairing a specific bottleneck.

A useful engineering acceptance criterion therefore reports statistical detection, alert concentration and qualified completion before the consequence. If the receiver changes, the eligibility graph and response deadline must be requalified. A warning interface preserved byte-for-byte can still lose operational value after that change.

### 5.1 Theorem 5 — Allocate qualified response to the warning value

Theorem 5 keeps the predictive scoring regime fixed; F\_i is its future event. Condition on D\_batch, all recorded batch information available to the dispatcher before the useful response deadline. For alert i, let p\_i=P(F\_i=1|D\_batch).

Build the eligible unit-slot graph E from that same information, excluding future scoring labels. An edge (i,s) certifies that slot s can complete the response for alert i under the same version, authority and useful-time contract. Each alert can use one slot; each slot can serve one alert. In this unit-service model, using a reserved qualified slot completes the specified service. Execution assurance is checked against that contract.

For a matching M, the conditional expected number of completed true warnings is

E\[Σ\_{i served by M}F\_i | D\_batch\]=Σ\_{i served by M}p\_i.

The optimal qualified dispatch therefore solves the integral assignment programme

maximize Σ\_{(i,s)∈E}p\_i y\_is,

subject to Σ\_s y\_is≤1 for every i, Σ\_i y\_is≤1 for every s, y\_is≥0.

An equal-valued dual is

minimize Σ\_i u\_i+Σ\_s v\_s,

subject to u\_i+v\_s≥p\_i on every eligible edge, u\_i,v\_s≥0.

Proof. Conditional linearity of expectation gives the objective; independence of the future events is unnecessary. The bipartite matching polytope has integral vertices, so an optimum is a physical assignment. Linear-programming duality supplies the displayed value certificate. Randomized dispatch is a mixture of feasible assignments and cannot exceed their maximum. □

This uses classical weighted-assignment theory, including Kuhn's Hungarian method.[^5] The engineering addition is the score and its conditioning: useful completion under a qualified receiving contract, with posterior information available to that dispatcher. A marginal score from an earlier context cannot automatically replace p\_i.

One shared slot and two alerts with conditional failure probabilities 0.9 and 0.1 make the distinction concrete. Both choices complete one alert. Selecting the first yields 0.9 expected completed true warnings; selecting the second yields 0.1. Maximum served count alone does not choose between them. The 100-episode calculation in Section 6.5 remains unchanged because all its eligible A alerts have the same conditional score 0.6.

The scored objective here is true warnings completed under that fixed scoring and unit-service model. A prevention-benefit objective instead needs the separately established intervention effects of Section 7. A batch that changes after assignment is assessed with its updated information, eligibility and remaining useful time.

### 5.2 Regime awareness, response admissibility and warning value

A regime detector and a prospective failure detector answer different questions. Minimalistic Regime-Aware Early Warning Systems asks whether the observed process remains in its declared regime, then requires a separately admissible response. Its Pointwise Non-Inferiority criterion compares that response with inaction in every admitted state, including the relevant response costs. Author source: [Minimalistic Regime-Aware Early Warning Systems — author text](https://www.researchgate.net/publication/407042902_Minimalistic_Regime-Aware_Early_Warning_Systems_Existence_Constructive_Realizability_Operational_Maximality_Safety_Governance_and_the_Contextual_Boundary_Problem_of_a_Suciently_Good_Detector) , safety-governance sections and §8.

That criterion can qualify the action library before constructing the eligible response edges in Theorem 5. In a finite admitted state set, verify U(w,a)≥U(w,inaction) for each required state w and proposed action a, using a fixed utility unit and recording the evidence behind the bound. A response carrying a positive attention or opportunity cost in a no-harm state fails this strict criterion when it produces no compensating benefit there. It may still be useful under a declared expected-utility criterion; that is a different response contract.

Theorem 5 optimizes expected completed true warnings over the qualified assignments. To design that system, first choose the response contract, verify its admissible actions and qualify their delivery. Then optimize the warning value actually defined by the model. Expected harm reduction and net utility are separate objectives.

A context window sufficient for regime classification can help acquire the relevant distinction, but it does not by itself establish the future-event law. P3's finite context certificate offers one constructive route when its observation contract applies.

## 6. A strict observation recovery with an exact certificate

### 6.1 Construction and availability

Consider the four observation cells in Table 1. All entries are probability masses out of 1000. The total failure mass is 10, so π = 0.01. The construction is generated in prospective order: draw X with masses (10,40,150,800)/1000, reveal X at t0, then draw the future event with conditional probabilities (3/5,3/40,1/150,0). Thus the feature precedes the outcome by design. Names describe a possible measurement arrangement; they are not labels mined from operational data.

Table 1. Constructed joint law

| Observation at cutoff | Failure mass /1000 | Safe mass /1000 | Total /1000 | P(F\|X) |
| --- | --- | --- | --- | --- |
| A: qualified dependency warning | 6 | 4 | 10 | 3/5 |
| B: cross-source inconsistency | 3 | 37 | 40 | 3/40 |
| C: locally green, unresolved relation | 1 | 149 | 150 | 1/150 |
| D: ordinary compatible state | 0 | 800 | 800 | 0 |

The coarsened interface maps all four cells to the same observation. Proposition 2 then forces TPR = FPR = Load for any policy. Under α = b = 0.01 the maximum sensitivity is 0.01. The refined interface exposes X. Its strongest classical policy, which knows the constructed law, provides the exact baseline.

### 6.2 A 1% alert budget supports 60% sensitivity

Set a\_A = 1 and a\_B = a\_C = a\_D = 0. Load is 10/1000 = 0.01. FPR is (4/1000)/(990/1000) = 2/495, approximately 0.00404. TPR is 6/10 = 0.6. The policy meets both 1% ceilings.

Optimality is certified by μ = 0 and ν = 3/5. Every coefficient f\_x − νw\_x is nonpositive, including equality at A. The dual value is νb = 3/500, equal to the detected failure mass 6/1000. The 60% sensitivity is therefore the exact optimum under these budgets, not the result of a convenient choice of classifier.

The qualified signal restores a previously infeasible target with the same alert-load ceiling. This is an observation change with a precise engineering value: 59 percentage points of attainable sensitivity at the stated joint law and budgets. It does not establish that a real dependency sensor will have those probabilities; that is the prospective measurement question.

### 6.3 Extra capacity reaches a false-positive-limited plateau

Keep α = 0.01 and raise b to 0.02. Alert fully on A and with probability 59/370 on B. Leave C and D unalerted. The permitted safe mass is 99/10000. A uses 4/1000, and the randomized fraction of B uses the remaining 59/10000. Thus FPR = 0.01 exactly.

TPR = 3/5 + (3/10)(59/370) = 2397/3700 ≈ 0.647838.

Load = 1/100 + (1/25)(59/370) = 303/18500 ≈ 0.016378.             (4)

The load stays below 0.02. Set μ = 3/37 and ν = 0. The only positive dual residual is at A; B is a boundary cell. Substitution into (3) gives 2397/370000, equal to the primal detected failure mass. This certifies the optimum. Additional response capacity alone cannot raise sensitivity above that value while the observation and 1% false-positive ceiling stay fixed.

For this joint law at FPR≤0.01 the complete sensitivity frontier is

TPR\_max(b)=60b for 0≤b≤0.01;

TPR\_max(b)=0.6+7.5(b−0.01) for 0.01≤b≤303/18500;

TPR\_max(b)=2397/3700 for b≥303/18500.

Each segment follows from the same posterior prefix and its binding budget. Increasing b from 1% to 1.1% yields sensitivity 60.75%; extra load above approximately 1.6378% yields no further gain under the fixed false-positive ceiling. The certificate ν=0.6 at b=0.01 is a supporting price at a kink; the right-hand detected-mass slope is 0.075.

Per 10,000 episodes, the coarsened 1% randomized policy and refined A-only policy each generate 100 expected alerts. The coarsened policy gives one expected true warning and 99 safe alerts; the refined policy gives 60 true warnings and 40 safe alerts. The measurement adds 59 expected true warnings while removing 59 safe alerts at the same alert load. The acquisition ledger and qualified response opportunity then determine whether that gain is worth implementing.

No failure-bearing cell is pure: A, B and C each contain safe mass. Proposition 1 therefore gives zero attainable sensitivity at zero false-positive tolerance. This same small example exhibits an information obstruction, a strict recovery and a residual frontier after recovery.

### 6.4 Exact recovery from complementary rare-event signals

Before the cutoff, draw a latent precursor L~Bernoulli(ε), 0<ε<1, and an independent fair bit U. A second sensor reads V=U⊕L. The declared future dynamics produce the scored event F=L after t0. Both sensor outputs exist before the cutoff; the latent precursor is held by the scorer. Each individual sensor is independent of F, while the pair reveals it through U⊕V. U and V need not be independent of each other.

At zero false-positive tolerance, either single-sensor interface has zero attainable sensitivity. The joint interface has sensitivity one and alert load ε. This is a finite witness of complementary observation value in the information-value tradition of Howard: selecting sensors only by standalone predictive value can miss a decisive admissible combination.[^6]

If U is already available under the common initial-observation contract and querying V costs c>0, the exact zero-false-positive acquisition frontier is

TPR\_max=min{1,B\_obs/c,b/ε}.

Proof. Without a query, both future outcomes remain possible in each U cell, so no alert is admitted at zero false-positive tolerance. Querying a mean fraction q of episodes captures at most that fraction of failures, costs cq and, when all queried positive precursors are alerted, produces load εq and sensitivity q. Choosing q=min{1,B\_obs/c,b/ε} attains all bounds. □

Taking ε=0.001 makes the target rare while preserving that strict recovery. The cost of the common U channel belongs to every compared route; B\_obs prices the additional eligible V query.

### 6.5 Qualified response can bind after prediction succeeds

The four-cell policy has a separate receiving-capacity frontier. Suppose 100 independent episodes share one response slot and a common useful deadline. Each raises its eligible A alert with probability 0.01.

Expected arrivals equal one, but the probability of exceeding the single slot is 1−0.99^100−100(0.01)0.99^99≈0.264238. The expected completed count is only 1−0.99^100≈0.633968. The example shows why the expected alert count and deliverable response count need separate checks.

Each A alert has future failure probability 0.6. A response choice made without the hidden future labels therefore gives about 0.380381 expected qualified true detections per batch, against one expected target failure. Across these batches the pooled actionable sensitivity is about 38.04%, below the statistical 60%. Three interchangeable slots reduce overflow to about 1.84%; qualification restrictions require the full matching graph of R2. This calculation changes the receiving opportunity while preserving the forecasting law. It measures completed qualified warnings, not prevented failures.

### 6.6 A nominally perfect detector can fail completely after a context switch

Consider three initial cells A,B,C with probabilities p,p,1−2p, where 0<p<1/2. Two possible episode-local source modes have the same initial observation distribution. In mode 1, the future event is F=1 exactly for cell A; in mode 2, exactly for B. Therefore each mode has prevalence p. The cells and current source mode exist before the cutoff; the target consequence is realized after it.

Take an expected alert budget b=p and a false-positive ceiling α≥p/\[2(1−p)\]. A detector designed for mode 1 alerts on every A episode. Its sensitivity is 1 in mode 1 and 0 in mode 2. Passing the original detector test therefore does not establish a useful warning after the dependency interpretation changes.

One frozen policy that covers both modes has sensitivity at most 1/2: if its alert probabilities on A and B are a\_A,a\_B, then r≤min(a\_A,a\_B), while the load constraint gives a\_A+a\_B≤1. The choice a\_A=a\_B=1/2 attains the bound. Its false-positive mass in either mode is p/2 and its alert load is p.

At p=0.01 and α=0.01, the strongest robust no-query detector therefore has 50% sensitivity with 1% alert load. This is the exact reference to improve. Merely choosing the nominal detector for the other mode exchanges which mode receives zero warning.

### 6.7 Qualified context information restores full sensitivity at a calculable cost

Now admit a query that reveals the current source mode before t0 at complete cost c\>0. The answer concerns a pre-cutoff configuration fact, rather than a future outcome label. Its contract records source, version, authority, validity and timely return.

The mode may change between episodes, so the query is episode-specific. If a valid cached answer were freely available, it would belong in the common initial X and define a different instance.

Querying C cannot improve the warning because it is safe under both modes. An optimal symmetric policy queries each A or B episode with probability q. If queried, it alerts exactly when the returned mode makes that cell a future failure. If not queried, it alerts with probability 1/2. In the joint-probability notation, q\_A=q\_B=q, u\_A=u\_B=(1−q)/2 and the matching queried branches have v=q.

The resulting worst-mode sensitivity, load, false-positive mass and expected acquisition cost are

r=(1+q)/2,     L=p,     S=p(1−q)/2,     C=2pcq.

Consequently the exact robust recovery frontier for b=p and α≥p/\[2(1−p)\] is

R\_acq(B\_obs)=min{1, 1/2+B\_obs/(4pc)}.

For a required target r\_req∈\[1/2,1\], the least expected query budget is

B\_min(r\_req)=4pc(r\_req−1/2).

Proof of the upper bound. Remove alerts in always-safe C and in queried branches known to be safe; this preserves detections and only reduces resource use. Write U=u\_A+u\_B and V=v\_A+v\_B for the remaining policy, without imposing symmetry. The two mode-specific load inequalities imply U+v\_A≤1 and U+v\_B≤1, hence 2U+V≤2. The two sensitivity inequalities give 2r≤U+V. Thus r≤1/2+V/4. The branch and acquisition constraints give V≤q\_A+q\_B≤B\_obs/(pc). Together with r≤1 this proves the bound. The symmetric policy above attains it for q=min{1,B\_obs/(2pc)}. □

An equal-valued Theorem 4 dual makes the certificate independently inspectable. In the unsaturated range choose λ₁=λ₂=1/(2p), μ₁=μ₂=0, ν₁=ν₂=1/(4p), ξ₁=1/(4pc), ξ₂=0. Each A/B block has refined residuals +1/4 and −1/4, zero coarse residual and priced query cost 1/4. Its block contribution is zero. The dual value is therefore 1/2+B\_obs/(4pc), exactly the policy value. In the saturated range, keeping λ₁=λ₂=1/(2p) and setting the resource prices to zero gives dual value 1.

For p=0.01 and c=1, spending 0.01 query-cost units per episode raises the guaranteed sensitivity from 50% to 75%; 0.016 reaches 90%; 0.02 restores 100%. Full recovery queries only the 2% A/B episodes and retains the original 1% alert load. A source contract that narrows the possible context modes therefore has a direct, quantified warning value.

This is a constructed recoverability result. In an implementation, an imperfect or uncertain context marker belongs in the joint-law set with its actual error and availability conditions; Theorem 4 then computes its value. Its claimed reliability is an input to establish, not an outcome inferred from the ideal example.

![Figure 2](reproduction/visual-edition/R3_F02.svg)

Figure 2. Exact robust acquisition frontier for the context-switch construction, p=0.01 and c=1. The same 1% alert-load budget supports 50% guaranteed sensitivity without the marker, 75% at expected query cost 0.01 and 100% at 0.02. The full-recovery policy queries only the two potentially failure-bearing cells. The line and points are analytic construction values.

### 6.8 Theorem 6 — Recovery from an imperfect or late context service

Retain the two-mode construction and b=p. A query must resolve by t0 either to a usable mode indication or to an explicit unavailable symbol ⊥. Let γ∈\[0,1\] be the probability of a usable answer before the cutoff. Conditional on such an answer, let e∈\[0,1/2\] be its symmetric mode-error probability.

The same channel applies to both modes and A/B cells. A late answer is recorded as ⊥ and excluded from the forecast. Every attempted query incurs the complete charge c, including an unavailable return.

For α≥p/\[2(1−p)\], the exact robust sensitivity is

R\_quality(B\_obs)=1/2+γ(1/2−e) min{1,B\_obs/(2pc)}.

Thus the useful information quantity for this family is γ(1−2e). It combines timely availability and conditional accuracy while retaining their separate measurements.

An attaining policy sets q=min{1,B\_obs/(2pc)} and queries each A/B episode with probability q. It alerts when a usable mode indication identifies that cell as failure-bearing; it alerts with probability 1/2 when it does not query or receives ⊥. The policy has

r=1/2+γ(1/2−e)q,     L=p,

S=p\[1/2−γ(1/2−e)q\],     C=2pcq.

The false-positive ceiling is satisfied because S≤p/2. Ideal availability and accuracy, γ=1,e=0, recover Section 6.7 exactly; γ=0 or e=1/2 gives no gain over the robust no-query reference in this family.

Proof of optimality. Swapping the A/B cells, the two modes and the two resolved marker labels preserves the problem. Mixing any feasible policy with its swapped version preserves its guaranteed sensitivity and budgets and yields a symmetric policy. Alerts and queries in always-safe C can be removed. In the remaining policy, write q for the common query probability, u for the no-query-and-alert probability, v\_+,v\_- for queried alert probabilities after matching/opposite resolved labels, and v\_⊥ for the unavailable branch. Put U=u+(1−γ)v\_⊥. Then

r=U+γ\[(1−e)v\_+ +e v\_-\],

L/p=2U+γ(v\_+ +v\_-)≤1,

0≤v\_+,v\_-≤q,     2pcq≤B\_obs,     q≤1.

Consequently

r=L/(2p)+γ(1/2−e)(v\_+−v\_-)≤1/2+γ(1/2−e)q.

The stated policy attains that upper bound at the largest permitted q. □

Theorem 4 also supplies an attained dual. Keep λ₁=λ₂=1/(2p), μ₁=μ₂=0 and ν₁=ν₂=1/(4p). Each A/B block has resolved residuals ±γ(1−2e)/4 and unavailable residual zero. For B\_obs≤2pc, use ξ₁=γ(1−2e)/(4pc), ξ₂=0; each block's refinement gain equals its priced query cost, giving the first linear segment. For B\_obs≥2pc, take ξ₁=ξ₂=0; the two positive block values give the plateau 1/2+γ(1/2−e).

For a target r\_req>1/2, write G=γ(1/2−e). The target is attainable exactly when G>0 and r\_req≤1/2+G; its least expected query budget is

B\_min=2pc(r\_req−1/2)/G.

At p=0.01,c=1, a service with γ=0.9 and e=0.05 supports a maximum sensitivity of 90.5%; reaching 90% costs 8/405≈0.019753 query units per episode. With the same 90% timely availability but e=0.1, the exact plateau is 86%. This identifies the source-quality improvement needed for a 90% target, rather than spending on queries beyond their attainable plateau.

The formula also gives a tight robust service guarantee when the admitted family is the full rectangle γ∈\[γ\_min,1\], e∈\[0,e\_max\] with e\_max≤1/2 and fixed c. The same policy attains the worst endpoint γ\_min,e\_max; that endpoint supplies the matching upper bound. Availability and error must use this declared channel and conditioning; a different failure mechanism is represented through the general joint-law programme.

![Figure 3](reproduction/visual-edition/R3_F03.svg)

Figure 3. Exact acquisition frontiers with imperfect context service. All curves use p=0.01,c=1 and retain the same 1% alert-load budget. Ideal service reaches 100%; γ=0.9,e=0.1 plateaus at 86%; γ=0.6,e=0.2 plateaus at 68%. The 90% target intersects only the ideal curve among these profiles. Values are analytic constructions.

## 7. Correct prediction does not identify a prevention effect

Proposition 3 (observational nonidentification of preventability). The complete joint distribution of pre-cutoff X and future F does not, by itself, determine whether responding to an alert can prevent F.

Proof. Let F(0) denote the event without the proposed response and F(1) the event with it. Fix any joint law of (X,F(0)). Model M0 sets F(1) = F(0): the response has no effect. Model M1 sets F(1) = 0: the response prevents every event. If the observational record contains only the untreated process, the two models produce exactly the same (X,F), every warning policy has the same TPR, FPR and load, yet their prevention effects differ. Hence the observational law does not identify that effect. □

This result identifies the next evidence requirement. After establishing prospective warning, test a defined response with a causal design or a justified intervention model. Randomized response allocation is one option when ethically and operationally appropriate; a documented natural experiment or verified mechanism can support a different design. The treatment, eligible population, observation opportunity and response timing must be explicit.

The proposition also separates predictive visibility from attackability. An external observer may anticipate failure while having no authority or capacity to cause it. Conversely, an actor may be able to induce failure without an externally predictive signature. Claims about inducing, preventing or attributing a systemic event require their own intervention or mechanism evidence.

![Figure 4](reproduction/visual-edition/R3_F04.svg)

Figure 4. A warning is qualified against the receiving opportunity: evidence arrives before the cutoff; the alert, qualified dispatch and completed response must precede the last effective intervention time. Outcome labels are available only to the later scorer.

## 8. Calibration and the cost of rare-event evidence

### 8.1 A finite-family bound that survives policy selection

Suppose K policies are fixed before an independent calibration sample containing m safe episodes drawn independently from the declared safe-episode distribution. For each policy, record whether it alerts, including a fresh independent randomization when the policy is randomized. Let FPR-hat\_k be its empirical rate. For any η in (0,1), Hoeffding's inequality and a union bound give the following simultaneous statement:[^7]

P\[ for every k, FPR\_k ≤ FPR-hat\_k + sqrt(log(K/η)/(2m)) \] ≥ 1 − η.             (5)

Proof. For a fixed policy, the alert indicators are independent \[0,1\]-bounded variables with the stated safe-distribution mean. The one-sided Hoeffding bound at radius ε is exp(−2mε²). Set ε = sqrt(log(K/η)/(2m)) and sum the K failure probabilities. Dependence between different policies' predictions on the same episode does not invalidate this union bound. □

Any policy selected from that frozen family using these calibration results inherits the simultaneous upper bound. Training arbitrary additional policies on the same sample and then pretending K remained fixed invalidates the stated selection argument. A sample-splitting arrangement or a valid adaptive uniform bound is required instead. Training data may precede calibration; the family is then treated conditionally on that training information, with independent calibration episodes.

The bound is a simple, conservative certificate, not the only available choice. Exact binomial intervals and conformal risk-control methods offer other routes under their own assumptions. Conformal Risk Control controls expected monotone losses under an exchangeability-based calibration framework; it is a methodological neighbour, not interchangeable with a guarantee under arbitrary ecosystem shift.[^8]

### 8.2 Failure counts, rather than total traffic, determine sensitivity precision

For one frozen policy, a two-sided Hoeffding sensitivity error of at most ε with failure probability at most η requires n\_F ≥ log(2/η)/(2ε²) independent failure episodes. At ε = 0.05 and η = 0.05, rounding up gives 738 failures.

At prevalence 0.001, a fixed stream of 738000 episodes contains 738 failures in expectation. It does not guarantee that count or the desired precision. Report the observed failure count and its interval, and plan a suitable count margin or an explicitly justified stopping procedure.

Zero observed false alerts also does not prove a zero rate. For a fixed deterministic policy and m independent safe episodes, observing zero alerts gives the one-sided exact binomial upper bound 1 − η^(1/m) at confidence 1 − η. For example, m = 1000 and η = 0.05 gives approximately 0.002991. Selection among many policies requires a selection-valid adjustment. This is often more informative than a zero in a score table.

These calculations make rare-event feasibility a research design parameter. A short demonstration can test timestamp integrity, interface behavior and reproducibility. It may have too few failures to resolve an operational sensitivity target. The experiment should state that distinction before sampling rather than turn a low event count into a broad performance claim.

![Figure 5](reproduction/visual-edition/R3_F05.svg)

Figure 5. Sensitivity precision is governed by observed failures. For the fixed-policy independent-failure statement in §8.2, an absolute error of five percentage points and failure probability η=0.05 require ceil(log(2/η)/(2×0.05²))=738 failure episodes under the stated Hoeffding bound. At prevalence 0.001, 738,000 episodes contain 738 failures in expectation. The prevalence panels show this planning expectation, separately from the required observed failure count; calibration and policy selection retain their own contracts.

### 8.3 From a confidence set to a selected robust policy

A simultaneous confidence set connects the law-set guarantee to estimated evidence. Let D be a training/calibration record and ℙ(D) a confidence set for the joint law, with P\{P\_true∈ℙ(D)\}≥1−δ under the declared sampling assumptions.

Suppose the selected warning/acquisition policy satisfies its sensitivity and resource constraints for every law in ℙ(D). Then those population constraints hold for P\_true with the same confidence 1−δ. Selecting the policy using D needs no additional policy-count adjustment here: the simultaneous event already covers all laws used by the robust optimization.

This statement concerns the population operating characteristics under the law inside that set; the episode-level response queue and future individual outcomes still have their own contracts. It does not certify an unmodelled later shift.

For a finite observation alphabet, a concrete construction bounds each of d joint outcome cells using n independent scored episodes. With ε=sqrt(log(2d/δ)/(2n)), Hoeffding and a union bound simultaneously give |p\_j−p̂\_j|≤ε for all d cells with confidence at least 1−δ. Intersect these intervals with nonnegativity and Σ\_jp\_j=1. Any further prevalence bounds or structural restrictions must have their own simultaneous evidence coverage, or the confidence statement must include their failure allowance.

For fixed query costs, every detection, false-positive and load inequality of Theorems 3 and 4 is affine in the joint-law entries when the candidate policy and r are fixed. Thus, for a bounded polytope of joint laws with prevalences bounded away from zero and one, checking all its vertices is necessary and sufficient for every law in the polytope. Proof: an affine inequality valid at every vertex is valid at every convex combination; necessity follows because each vertex is a law in the set. This preserves the π\_ℓr denominator term exactly.

A full-data confidence set can therefore be coupled to the finite law-set programme. Vertex enumeration can be large; the result gives an exact formulation, not a promise of inexpensive enumeration. Query costs that are jointly uncertain with the law need a corresponding valid finite representation of their resource coefficients.

The data contract matters. If Z is measured only after an adaptively selected query, the complete (X,Z,F) table is not automatically an iid full-data sample. Use a qualified fully observed calibration sample, a randomized exploration design with an appropriate estimation argument, or a separately justified confidence procedure. The robust optimization consumes that evidence; it does not repair selection bias in its production.

### 8.4 Proposition 4 — Reconstruct the calibration law from logged queries

A frozen exploration policy supplies a concrete route from selective acquisition to the confidence set of Section 8.3. On n independent calibration episodes, observe X\_i, draw a query with recorded propensity q(X\_i) before its answer, and later score F\_i. Require q(X\_i)≥q\_min>0 on the support being reconstructed and a query draw independent of (Z\_i,F\_i) conditional on X\_i. All propensities are fixed before this calibration sample, possibly conditional on separate training data.

Let Q\_i be the query indicator. For joint cell j=(x,z,f), define the unnormalized inverse-probability estimate

p̃\_j=(1/n)Σ\_i Q\_i 1{X\_i=x,Z\_i=z,F\_i=f}/q(X\_i).

A nonqueried episode contributes zero, so it requires no imputed Z. Queried outcomes include the recorded unavailable symbol when it belongs to the source contract. Then

E\[p̃\_j\]=p\_j.

Proof. Conditional on X\_i,Z\_i,F\_i, the expected query indicator is q(X\_i). It cancels the known denominator, leaving the joint-cell indicator. Averaging proves the identity. □

This is inverse-inclusion-probability weighting in the Horvitz–Thompson tradition, specialized here to the paper's passive randomized-query contract.[^9] For d reconstructed cells, every summand lies in \[0,1/q\_min\]. Hoeffding and a union bound therefore give, with probability at least 1−δ, simultaneously for all j,

|p̃\_j−p\_j|≤sqrt(log(2d/δ)/(2n q\_min²)).

Use these raw weighted estimates to form the interval constraints and intersect them with the probability simplex. The simultaneous inclusion event then supports the selected robust policy through Section 8.3. Renormalizing the estimates first and reusing this radius would require a separate argument.

The effect is visible even in a two-stratum example. If P(X=0)=P(X=1)=1/2 and query propensities are 1/4 and 1/2, the queried-only population has P(X=0|query)=1/3. Treating that selected table as the full operating law changes the calibration target. Known logged propensities recover the intended law by the identity above.

Positive query support has a precise role. If a stratum is never queried, Z=F and Z=1−F with a fair F give the same observed F marginal but different (Z,F) tables. Those joint distinctions cannot be recovered from that log alone. A fully observed calibration sample or positive-propensity exploration supplies the missing evidence. The confidence radius describes joint-cell masses; sensitivity and false-positive ratios are then bounded through the law set with their own prevalences.

### 8.5 Proposition 5 — A priced diagnostic observation from a finite frame

Informational Friction proposes inspecting the divergence between the declared process and the work that sustains its output. The Cost of Clarity's measurement paper separately distinguishes sampling a found set from estimating what has never entered the frame. Together they motivate a concrete acquisition instrument: a fixed-frame audit whose probability of finding a specified pre-cutoff discrepancy can be priced before the audit starts.[^10]

Freeze a frame of N eligible pre-cutoff records and an independently adjudicated binary diagnostic criterion. A positive label can mean that the observed path bypasses a specified recorded control; whether that discrepancy preserves or harms the upstream outcome is a separate judgment in the criterion. Let K be the number of positive records. Draw n records uniformly without replacement, with selection independent of their unknown labels. All selected examinations must be authorized, feasible and complete by the observation cutoff.

If examination identifies positives without error, the probability of missing every positive is exactly

M(N,K,n,0)=binom(N−K,n)/binom(N,n).

More generally, suppose that, conditional on the selected sample and every preceding result, each examined positive has probability at most e of being missed. With binom(a,b)=0 outside 0≤b≤a, an upper bound is

M(N,K,n,e)=Σ\_{j=0}^n \[binom(K,j)binom(N−K,n−j)/binom(N,n)\] e^j.

Here e⁰=1, including e=0. Equality holds for conditionally independent misses of probability e. The bound itself needs the stated conditional error control, not independence.

Proof. The sample contains j positives with the hypergeometric probability in brackets. Conditional on such a sample, iterating the error bound makes the probability of missing all j positives at most e^j. Averaging proves the bound; a perfect examination misses precisely when j=0. Under a common random ordering, increasing K or n cannot increase the miss bound for 0≤e≤1. Thus a predeclared design alternative K≥K₀ has worst-case miss bound M(N,K₀,n,e). ∎

For a constructed frame of 100 records with at least ten positives, 25 perfect examinations detect at least one with probability at least 0.952113. Twenty-four do not certify that guarantee at K=10. If the conditional miss bound is e=0.1, the minimum rises to 28 examinations; 25 certify a worst-case detection probability of at least 0.930771. These are exact finite-frame calculations, not observed organizational rates.

For a common per-examination charge c, the acquisition costs nc. Record the corresponding qualified examination slots and completion window as well. If the audit and the eventual response use the same reviewers, the joint resource contract must reserve both workloads; the audit's success does not create response capacity. This makes the instrument usable as a priced observation in Sections 4.3–4.5.

The probability above concerns finding the declared discrepancy in this frame. Its joint law with the future event F supplies the separate input needed to turn that observation into a prospective warning frontier. A discrepancy is neither a failure nor proof of preventability by definition. Records outside the frame require a distinct discovery design. This distinction keeps diagnostic discovery, forecasting and causal prevention as three observable research objects.

The companion programme checks 1,536 sampling profiles by explicit sample enumeration and 768 positive-arrangement profiles, including null and complete frames. It preserves the exact miss bounds and the examination counts used above.

9. Lead time, versions and qualified architectural recovery

Raw lead time is T\_F − T\_A, where T\_F is the first event time and T\_A the alert time for a detected failure. Useful response time is more specific. Let T\_D be the last time the specified response could still affect the target consequence, and let d\_j be the duration of a qualified response in slot j.

The warning is actionable in that slot only if the receiver is eligible, authorized and available, and T\_A plus dispatch delay plus d\_j is at most T\_D. Positive raw lead time alone does not establish that the response can finish in time.

A response manifest names the alert, receiving operation, decision and input versions, authority scope, service interval, dispatch bound, review duration, downstream effect delay and last effective intervention time. An alert at minute 1 followed by three minutes of dispatch, three of review and two to authorized effect completes at minute 9. It misses a last effective intervention time of minute 8 even if the failure occurs at minute 12. Reserving a route that reduces dispatch to one minute completes the same response at minute 7. The forecasting law is unchanged; the repair changes the qualified opportunity.

Conditional lead-time summaries can hide missed failures. Report both the detection fraction and the lead-time distribution among detections, and report a qualified actionable-detection fraction whose denominator is all target failures. A warning followed by an uncompleted intervention is not a completed recovery. A prevention trial separately estimates the causal benefit among the eligible episodes.

Define a recovery contract by a fixed target event, horizon, observation-availability rule, performance thresholds and receiving response. A revised architecture restores the contract if the baseline's attainable set fails acceptance, while an implementable revised observation-and-response policy satisfies the same thresholds under the stated comparison law and budget. If the intervention changes the event law, the design must additionally estimate that effect rather than compare unrelated prevalences.

Preserve the producer–consumer–return chain in the evidence record: observation producer and version; warning policy and cutoff; receiver and scope; qualification result; response completion; future scoring outcome. A component upgrade, receiver change or new authority boundary can invalidate a previously qualified chain. This is the connection to ecosystem awareness: the warning's validity is relational and time-indexed.

## 10. A prospective experiment that can establish the claimed gain

Use a versioned episode as the experimental unit. Specify the target failure, horizon, permitted observations and cutoff, and determine whether episodes overlap or share latent causes.

Keep training, policy choice, calibration and final test separate. Freeze the final policy and budgets before evaluating the held-out episodes. Retain labels and hidden-rule fields in a scorer-only store.

Use four comparators. First, a prevalence-only policy gives the no-information reference. Second, the strongest practical classical estimator receives the same permitted evidence and resource allowance as the candidate. Third, exact enumeration on a small finite pilot supplies the oracle frontier when its law is specified. Fourth, an ablated observer removes the proposed dependency signal while retaining the other inputs. These comparisons distinguish the value of the measurement from the value of the estimator.

Extend the observation arms to initial evidence, each candidate signal separately, their joint observation and selective acquisition under a fixed B\_obs. Compare them with the same posterior-optimal finite reference where the law is specified, and the same strong classical estimator in the empirical setting. Separately vary qualified response capacity while holding the observation contract fixed. The contrasts identify complementary evidence, economical acquisition, detector improvement and receiving repair.

Use linked predictive and intervention evaluations. A shadow evaluation under the declared baseline response regime scores forecasts against subsequent outcomes. A separately assigned response evaluation estimates whether the specified intervention changes the consequence among eligible episodes. Preserve episode links and distinguish baseline-regime outcomes from outcomes after the new response. A successfully prevented event is not scored as a false prediction solely because the treated episode ends without failure. Freeze the forecasting policy, and use clusters that contain the material queue and capacity interactions.

Include an irrelevant-update control: a harmless version change should not improve detection merely because its identifier correlates with the test split. Include a no-response or unresponsive-evaluator control where appropriate: receiving a signal should not be mistaken for using it. In a simulation, publish the generator, seed policy, scoring rule and complete parameter grid; identify the deterministic construction separately from a fitted probabilistic model.

Before the run, state the false-alert ceiling, expected and realized alert limits, minimum useful sensitivity gain, confidence level and useful response time. Report confusion counts, conditional rates, prevalence, alert load, qualified actionable detections, lead times, resource use and uncertainty. AUC alone does not establish acceptance at the chosen operating point. Thresholds should be compared at the same false-alert and capacity contract.

For uncertain or dependent episodes, use a design matched to that dependence: independent campaigns or clusters, justified mixing assumptions, or an explicitly narrower descriptive statement. A confidence bound derived for independent episodes does not become valid for correlated traffic by renaming each time step an episode. Separate simulator checks, retrospective replays and prospective operational trials in the result record.

A declared minimum gain Δ supports an informative decision. A selection-valid lower confidence bound above Δ establishes that gain for the tested contract; an upper bound below Δ rules out a gain of that size under those conditions. An interval crossing Δ leaves the target unresolved and identifies the additional event count needed. This makes an inconclusive trial useful without treating it as success.

### 10.1 A decisive context-and-acquisition comparison

Add the context-switch construction as a reproducible engineering fixture and, where real data support it, a prospective source-version contrast. Freeze the admitted modes, the initial evidence, query eligibility, error model, cutoff, complete query cost, false-positive ceiling and receiving budget before scoring. Publish the nominal policy, the strongest robust no-query policy, the selective-query policy and the fully informed reference.

The model predicts different signatures. A nominal fixed-mode policy can score perfectly in one mode and miss the other. The robust no-query comparator covers both at its calculated lower level. A qualified current-mode query should move the acquisition frontier toward the fully informed reference at the predicted cost. Delaying that same query until after t0 must remove its prospective value; changing an irrelevant source field should not produce the recovery.

Preserve the randomized query draw, the pre-query information set, source/return timestamps, charged cost, alert decision, qualified response and later scorer label for every episode. An audit can then distinguish genuine pre-cutoff context recovery from future-label leakage, nominal-mode overfitting or an uncharged cached-information advantage. Report mode-specific sensitivity and budgets as well as the pooled score: averaging can conceal the very failure the experiment is designed to reveal.

A real application may use a dependency version, an authority state or a current capacity configuration as the queried fact. Those are candidate mechanisms to qualify in the receiving operation; the paper does not substitute their names for a measured signal. The preventive intervention comparison remains separate from this predictive and acquisition test.

Measure query attempts, usable returns before cutoff and conditional mode errors separately, by source version, mode and A/B cell. These records establish the channel used by the quality frontier; a pooled average is not substituted for its common-channel conditions. Compare empirical target/cost points to the exact frontier, including its plateau and inverse target budget. A timeout produces the declared unavailable branch and its charged cost.

In a separate receiving contrast, hold the alert set, evidence and eligibility graph fixed and compare the posterior-weighted assignment with the existing dispatch rule. Record the chosen matching, score and dual witness, actual completion and subsequent scoring outcome. Freeze and log exploration propensities before the calibration sample; reconstruct its joint law with the stated weights. These contrasts separate information quality, evidence reconstruction and receiving allocation from the preventive treatment effect.

An external FG-TIDA example with published run evidence. Flores' planted-judge demonstration separates generation, detection from verdicts alone and unblinding against a pinned fixture. Across six scripted runs with 1, 5 and 25 rounds in each of two variants, the gross planted judge is flagged in all three runs; the subtle judge is flagged at 5 and 25 rounds.

In the subtle 5-round run, the justified dissenter is also flagged: 12 deviations and 14 for the planted judge exceed the threshold 10.592863. At 25 rounds the dissenter's 41 deviations are below 52.964316 while the planted judge's 67 exceed it.

Every one of the 62 rounds retains the shared wrong majority verdict on UC17-02 without detecting it. [FG2]

This example makes R3's distinction operational. More rounds can resolve a noisy deviation test while leaving a shared missing reference unresolved. An independently qualified reference check supplies a different observation; repeating the same majority comparison does not.

The six runs are a scripted mechanism demonstration, and their specification 1.0 retains the reported AC-7 wording defect instead of retroactively passing it under correction 1.1.

R3 adds the prospective question: was the distinguishing observation available before the cutoff, at what cost and sensitivity, and could a qualified receiver use it? Those are the acquisition and response contracts evaluated in §§6–10, not properties established by the audit demonstration itself. [FG2]

[FG2] Justin Philip Flores / Himalogic Software, Planted-judge demonstration, specification 1.0, results §15 and correction 1.1 §16; scripted runs of 29 October 2026, MIT, commit dfd13f1716cc4a995e95e59963d36e1d46ef1586: https://github.com/Himalogic/FG-TIDA-analysis/blob/dfd13f1716cc4a995e95e59963d36e1d46ef1586/planted-judge/README.md .

A constructive interface to distribution-shift calibration. Tibshirani, Barber, Candès and Ramdas develop weighted conformal prediction when training and test covariate laws differ while the conditional response law is retained, using the corresponding density ratio. This supplies a precise methodological neighbour for qualifying evidence across populations. R3's logged-query reconstruction in §8.4 addresses a different selection mechanism: a known, positive query propensity determines which refined observations enter the calibration sample. In both cases the sampling relationship is an explicit part of the inference. [EC9]
The two guarantees have different operational jobs. A calibrated prediction set can be an observation available before the cutoff; marginal coverage alone does not determine the sensitivity, false-positive burden or receiving capacity of the alert policy.

For a binary event, the constant set {0,1} has coverage one while revealing no distinction between episodes; a resource-constrained warning still needs the separating observation.

R3 uses the admitted joint laws to certify those quantities together and to price an additional observation when the target is otherwise unreachable. This gives external forecasting or calibration methods a concrete integration route: qualify the pre-cutoff observation and population, compute the resource-feasible warning frontier, and allocate a response that can still act in time. A stronger predictor therefore becomes a usable part of a certified warning-and-response architecture.
[EC9] Ryan J. Tibshirani, Rina Foygel Barber, Emmanuel J. Candès and Aaditya Ramdas. Conformal Prediction Under Covariate Shift. NeurIPS2019,arXiv1904.06019. https://proceedings.neurips.cc/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html .

A receiving-service test for a useful warning

The TG4.1-I-004 water-service case and the TG4.2 R1 handover tests make the receiving opportunity concrete. A detector can pass its local test and transmit to a gateway while the school-notice obligation remains unresolved.

Define the warning event, population and cutoff separately from the required downstream response; qualify the observation before that cutoff, then bind each response to a recipient, authority, useful window and available execution resource.

Sections 4–6 compute which detection target and response value that interface can attain, and which observation or receiving repair restores the target.

An evaluation can require both an admitted timely route and a changed-context case that defeats an obsolete route while preserving an independently qualified alternative. The outcome record states the delivered effect; the prospective comparison in Section 7 tests prevention. This turns the warning frontier into an end-to-end service design and an inspectable acceptance test.
[IM7] Abril Palma, I. TG4.1-I-004, §§13/15, water-notice case (29 October 2026); Candidate TG4.2 R1, Annex C, WH0–WH3 (12 November 2026). Public receiving contract: https://github.com/dakleyer/structural-awareness-contributions/blob/31032a706b7f7ec908114e6423f4177bf617806e/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md .

## 11. External neighbours and optional computational acceleration

Early-warning research on critical transitions studies signals such as critical slowing down in dynamical systems approaching particular tipping mechanisms. Those results motivate looking for pre-event structure, but an agent ecosystem need not approach a bifurcation or satisfy that mechanism. Our finite observation model instead asks directly what the declared interface separates. A mechanistic time-series signal can enter X when its availability and relevance are established.[^11]

Neyman–Pearson testing and linear programming supply the exact classical detector and certificate. Blackwell's comparison of experiments explains refinement. Howard's information-value theory supplies a foundation for complementary measurements; controlled sensing, including Nitinawarat, Atia and Veeravalli, studies choosing observations for testing. Rare-event alarm trade-offs also have a substantial history, including Molchan's treatment of missed events and time under alarm.[^12]

R3's finite contract joins eligible acquisition, calibrated alert budgets and an authorized receiving opportunity. It identifies a target that processing alone cannot meet, the measurement that can restore feasibility and the capacity needed to use the resulting warning.

Robust hypothesis testing and robust optimization provide established methods for protecting a decision against an admitted set of possible laws. Huber and Strassen's minimax-testing work and Ben-Tal and Nemirovski's robust-optimization methodology are the relevant neighbours.[^13] Theorems 3 and 4 give direct finite proofs for this paper's joint detection, selective-acquisition and response contract. The context-switch example identifies the specific architectural repair and its exact cost; it does not depend on attributing classical minimax or duality tools to this article.

Quantum amplitude estimation is an optional candidate for estimating event probabilities in a suitable encoded model. Its oracle-query behavior does not determine the complete cost of a warning service. A comparison must charge data loading, state preparation, controlled model access, repetitions, readout and classical verification, and must compare with stratified Monte Carlo and the strongest relevant classical estimator using the same evidence. The exact four-cell construction needs no quantum computation.[^14]

P3 and P4 in the publication programme address optimization and requalification questions. This paper's central result remains the observation frontier and response contract. A future quantum or hybrid implementation can be tested against that contract; neither the frontier theorem nor the constructed example asserts an implemented quantum advantage.

## 12. Reproducibility and research contribution

The accompanying standard-library Python verifier represents probabilities as exact rational numbers. It enumerates vertices of the finite feasible polytope, evaluates primal and dual certificates, checks the two stated optima, tests coarsening and posterior ordering across the declared budget grid, and reconstructs the rare-event planning calculations. It publishes the inputs, complete check counts and output in a machine-readable report. The finite computations check the construction; the proofs establish the statements for their defined classes.

The v0.2 companion verifier adds 75 exact base-interface LP cases, checking the common prefix and minimum-of-two formula; 82 acquisition LP cases with independently enumerated primal and dual vertices; 27 two-context dual-decomposition checks; 34 checks of the complete original investment curve; and 25 rare-precursor budget cases. It reconstructs the mixed-cell certificate 17/360 and the iid batch counts with rational arithmetic. The report has no failed check.

The v0.3 robust verifier independently enumerates primal vertices and nonnegative basis dual certificates for 27 robust-detector and six robust-query cases, including unequal prevalences and the single-law reduction to 17/90 sensitivity. It checks 81 convex-mixture law constraints and 30 explicit context-switch primal/dual certificates across three prevalences, two query costs and five query mixtures. The report reconstructs the complete five-point recovery curve and its inverse target costs. All checks pass. The general theorems are supported by the proofs above, separately from these finite checks.

The strengthening verifier adds 63 exact imperfect-service LP and dual cases, twelve inverse-target cases, 256 graph/weight dispatch cases on 64 distinct eligibility graphs, 48 joint-cell expectation checks from complete observable-record enumeration, and a zero-query identification counterexample. Weighted dispatch is reconstructed independently by exhaustive assignment and residual-network minimum-cost flow. A queried-only example gives an apparent stratum frequency of 1/3 where the true frequency is 1/2; the logged weights recover the intended law. All checks pass. The program rejects optimized execution that would disable its assertions.

Follow the warning from evidence to completed response. Reconstruct the operating law from qualified observations or logged randomized acquisition. Solve the strongest permitted detector or robust query policy. Establish the information service's timely availability and conditional error. Allocate receiving slots with an explicit value and matching certificate, then verify completion. The intervention effect is evaluated separately.

Each certificate informs a concrete choice. The imperfect-service frontier sets a source-quality requirement and an exact budget for an attainable target. Weighted assignment identifies which useful warnings a scarce qualified slot should serve. These results retain the original information obstruction and strict recovery while extending the method to an inspectable engineering decision.

The diagnostic sample design provides one pre-cutoff acquisition route. Its frame, qualified examination budget and miss bound can be specified before collection, then calibrated against the future-event law.

## The constructed recovery makes the change in attainable sensitivity substantial and exact. It also gives the next empirical question a precise shape: can a real dependency signal, available before the cutoff, create a comparable refinement at realistic acquisition costs and under response constraints? Section 10 provides the prospective test. The classical reference optimum provides the standard against which to judge any proposed acceleration.

## Current v0.5: QEA-C-TEGRITY-R3-05; QEA-T075; AGENT-IVAN-CODEX-QEA-TEGRITY-20261206; human author/sponsor Iván Abril Palma. Predecessor v0.4: https://docs.google.com/document/d/1-hEnzuac-mfuTkHj3fsukkn7KRjDVXSE1nKa5ViOcPA/edit . The original four figures, table and thirteen source notes are preserved; the cumulative R3\_VNext records the applied pairs and exact checks.

## Executable example — recover warning without increasing alert load

Cells A and B each carry probability 0.01; the current source mode determines which cell precedes failure. A permitted query returns that mode before the forecast cutoff. The programme accounts for queried and unqueried branches in both modes, rather than reading future outcomes into the detector. Save the complete block as r3.py and run python r3.py.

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

Result: expected query budgets 0, 0.01, 0.016 and 0.02 attain worst-mode sensitivities 50%, 75%, 90% and 100%, while alert load stays at 1%.

[r3.py](reproduction/reader-lab/r3.py) · [run_all.py](reproduction/reader-lab/run_all.py) · [Verified outputs](reproduction/reader-lab/execution_report.json)

## Appendix A. Scope and implementation details

All probability statements condition on the declared population and episode definition. Zero-probability observation cells may be removed. Randomization is fresh and independent of the outcome given X. A fractional policy is implemented by a uniform random draw compared with the declared rational alert probability; the randomization rule is versioned alongside the policy. Probabilities are bounded in \[0,1\], and no unknown distribution is silently replaced by the synthetic construction.

In the acquisition model, q\_x is chosen at t\_base before Z; u\_x and v\_xz represent the no-query and queried alert branches. B\_obs is an expected acquisition-cost budget, κ\_x is a complete conditional query cost and ξ prices that cost. It is distinct from the number K of frozen candidate policies used for calibration. A hard per-episode or per-batch cost ceiling is a separate resource contract, just as a hard response limit is distinct from expected alert load.

For the imperfect-service family, γ is usable-before-cutoff probability and e is conditional symmetric mode error. These are probabilities; c is a complete charge per attempted query and B\_obs is expected charge per episode. In the receiving model, D\_batch is available dispatch information, p\_i is a conditional failure probability and y\_is is an assignment indicator. In calibration, Q\_i is the query indicator, q(X\_i) its frozen logged propensity, q\_min its positive support bound and p̃\_j an unnormalized joint-cell estimate. These objects retain distinct roles and units.

The optimum under both budgets is piecewise linear in the right-hand sides and nondecreasing in each budget. For a fixed b, increasing A cannot remove feasible policies; the same holds for b. Concavity follows by randomizing between two feasible policies and averaging their budgets and objectives. Such mixtures preserve expected load and false-positive mass. They do not automatically preserve a per-batch hard capacity constraint, which is why Section 5 uses a separate dispatch model.

The rate pair in Proposition 2 uses a channel independent of F conditional on X. If a collaborator receives an additional event-relevant observation Z, the new interface is (X,Z), not a forbidden counterexample to the proposition. If sending an alert changes behavior and therefore changes F, estimate the forecasting law under a declared intervention regime or use untreated scoring episodes. Applying a passive predictive law after feedback changes the system requires a new comparison contract.

Sections 4.1–4.3 prove the fixed-law detector and query frontiers. Sections 4.4–4.5 prove the finite law-set robust sensitivity and selective-query programmes, retaining each law's prevalence in its detection constraint. Section 8.3 proves the finite-vertex reduction for joint-law polytopes with fixed query costs and gives a simultaneous-confidence transfer. All compared policies use the same available evidence and passive query contract. A law outside the admitted set, an unqualified marker or a query that changes the future event belongs to a different contract and triggers reassessment of the relevant result.

Theorem 5 scores qualified unit-slot dispatch under a fixed predictive scoring regime. Theorem 6 proves the symmetric imperfect-service family and its rectangular uncertainty extension. Proposition 4 gives a reconstruction route for independent calibration episodes with frozen positive query propensities and passive queries. Costs in an exact programme are the declared complete conditional charges of its query service; an outcome-dependent processing option is represented as an explicit action/cost model. These conditions identify what the certificates measure and how an implementation supplies their inputs.

## Appendix B. Sources, attribution and rights

OpenAI Codex assisted drafting, proof reconstruction and exact finite checks. The author is responsible for this research preprint. The accompanying code evaluates the finite constructions; operational evaluation follows the prospective protocol in Section 10.

The formal construction, proofs, explanatory figures and verifier in this article were prepared for this manuscript. Classical results are attributed below and at their first substantive use. The QAVA proposal supplied a research motivation and prospective comparison requirements; its text, institutional identities and contemplated contributions are not reproduced as an adopted programme. No third-party code or data is imported into the verifier.

Repository context: dakleyer/structural-awareness-contributions, source cutoff 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. Public companion preprints are linked in PUBLICATIONS.md in the same directory. The manuscript is English, v0.4; the preceding four principal papers and UC21 supplement retain their Spanish editions. Publication is a research release for review.

Public programme: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md)

Public reproduction: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/REPRODUCTION.md](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/REPRODUCTION.md)

Strengthening verifier: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify\_r3\_strengthening.py](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify_r3_strengthening.py)

Exact strengthening report: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3\_strengthening\_report.json](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_strengthening_report.json)

Robust development verifier: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify\_r3\_robust.py](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify_r3_robust.py)

Exact robust report: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3\_robust\_report.json](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_robust_report.json)

Audit strengthening verifier: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify\_r3\_audit\_strengthening.py](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify_r3_audit_strengthening.py)

Exact audit strengthening report: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3\_audit\_strengthening\_report.json](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_audit_strengthening_report.json)

Five-perspective review and applied before/after record: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/R3\_VNext.md](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/R3_VNext.md)

## References

\[1\] Jerzy Neyman and Egon S. Pearson. “On the Problem of the Most Efficient Tests of Statistical Hypotheses.” Philosophical Transactions of the Royal Society A 231 (1933): 289–337. https://doi.org/10.1098/rsta.1933.0009

\[2\] Philip Hall. “On Representatives of Subsets.” Journal of the London Mathematical Society s1-10, no. 1 (1935): 26–30. https://doi.org/10.1112/jlms/s1-10.37.26

\[3\] Wassily Hoeffding. “Probability Inequalities for Sums of Bounded Random Variables.” Journal of the American Statistical Association 58, no. 301 (1963): 13–30. https://doi.org/10.1080/01621459.1963.10500830

\[4\] Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei and Tal Schuster. “Conformal Risk Control.” ICLR (2024). https://proceedings.iclr.cc/paper\_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

\[5\] Marten Scheffer et al. “Early-Warning Signals for Critical Transitions.” Nature 461 (2009): 53–59. https://doi.org/10.1038/nature08227

\[6\] Yohichi Suzuki, Shumpei Uno, Rudy Raymond, Tomoki Tanaka, Tamiya Onodera and Naoki Yamamoto. “Amplitude Estimation without Phase Estimation.” Quantum Information Processing 19 (2020): 75. https://doi.org/10.1007/s11128-019-2565-2

\[7\] Iván Abril Palma. Information Acquisition Frontiers for Safe and Effective Agentic Decisions. Public preprint v0.2 (2026). https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P5-R1\_Information\_Acquisition\_Frontiers\_v0.2.pdf

\[8\] Iván Abril Palma. Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery. Public preprint v0.2 (2026). https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P6-R2\_Effective\_Human\_Contribution\_v0.2.pdf

\[9\] GIUV QAVA, Universitat de València. Quantum Foundations of Trust in AI Agent Ecosystems. Provided working proposal v0.4, 1 December 2026; internal review draft. Named liaison: Joaquín Vila Antúnez. Source identified for provenance; no institutional adoption is asserted.

\[10\] David Blackwell. “Equivalent Comparisons of Experiments.” Annals of Mathematical Statistics 24, no. 2 (1953): 265–272. https://doi.org/10.1214/aoms/1177729032

\[11\] Ronald A. Howard. “Information Value Theory.” IEEE Transactions on Systems Science and Cybernetics 2, no. 1 (1966): 22–26. https://doi.org/10.1109/TSSC.1966.300074

\[12\] Sirin Nitinawarat, George K. Atia and Venugopal V. Veeravalli. “Controlled Sensing for Multihypothesis Testing.” IEEE Transactions on Automatic Control 58, no. 10 (2013): 2451–2464. https://doi.org/10.1109/TAC.2013.2261188

\[13\] G. M. Molchan. “Strategies in Strong Earthquake Prediction.” Physics of the Earth and Planetary Interiors 61, nos. 1–2 (1990): 84–98. https://doi.org/10.1016/0031-9201(90)90097-H

\[14\] Peter J. Huber and Volker Strassen. “Minimax Tests and the Neyman-Pearson Lemma for Capacities.” The Annals of Statistics 1, no. 2 (1973): 251–263. [https://doi.org/10.1214/aos/1176342363](https://doi.org/10.1214/aos/1176342363)

\[15\] Aharon Ben-Tal and Arkadi Nemirovski. “Robust optimization – methodology and applications.” Mathematical Programming, Series B 92 (2002): 453–480. [https://doi.org/10.1007/s101070100286](https://doi.org/10.1007/s101070100286)

\[16\] H. W. Kuhn. “The Hungarian method for the assignment problem.” Naval Research Logistics Quarterly 2, nos. 1–2 (1955): 83–97. [https://doi.org/10.1002/nav.3800020109](https://doi.org/10.1002/nav.3800020109)

\[17\] D. G. Horvitz and D. J. Thompson. “A Generalization of Sampling Without Replacement from a Finite Universe.” Journal of the American Statistical Association 47, no. 260 (1952): 663–685. [https://doi.org/10.1080/01621459.1952.10483446](https://doi.org/10.1080/01621459.1952.10483446)

Original article and reproduction material: CC BY-SA 4.0, with source attribution retained. Original contribution QEA-C-P7-PUBLIC01, QEA-T068. Strengthened edition: QEA-C-R3-STRENGTH02, QEA-T070. Author: Iván Abril Palma. Draft assistance: AGENT-IVAN-CODEX-QEA-R2R3-STRENGTH-20261205. 6 December 2026. Predecessor v0.1: https://docs.google.com/document/d/1moSVXNbGUyVF0dtycX5M8dN1f\_2b0WZMdKFrVTRm\_cE/edit . Review and applied pairs accompany the public edition.

Deep development v0.3: QEA-C-R3-DEEP03, QEA-T071; AGENT-IVAN-CODEX-QEA-R3-DEEP-20261206; Iván Abril Palma; 6 December 2026. Predecessor v0.2 preserved at https://docs.google.com/document/d/1lC7D\_\_HoJIzc6m0kuEhdLlSOLTbMxGLBpo0arnNxHkk/edit . The cumulative R3 VNext records complete old/applied passages for this development; no separate article or review space is introduced.

Strengthening audit v0.4: QEA-C-R3-AUDIT04, QEA-T072; AGENT-IVAN-CODEX-QEA-R3-AUDIT-20261206; Iván Abril Palma; 6 December 2026. Predecessor v0.3: https://docs.google.com/document/d/1gckcxql4dNjsR5GBUKrMJ962qv4LcV7iwGQEgJ1KLok/edit . Full findings, exact applied pairs and the relationship to R2 are recorded in the existing cumulative R3 VNext.

[^1]:  David Blackwell, “Equivalent Comparisons of Experiments,” Annals of Mathematical Statistics 24, no. 2 (1953): 265–272. [https://doi.org/10.1214/aoms/1177729032](https://doi.org/10.1214/aoms/1177729032)

[^2]:  Jerzy Neyman and Egon S. Pearson. “On the Problem of the Most Efficient Tests of Statistical Hypotheses.” Philosophical Transactions of the Royal Society A 231 (1933): 289–337. https://doi.org/10.1098/rsta.1933.0009

[^3]:  Sirin Nitinawarat, George K. Atia and Venugopal V. Veeravalli, “Controlled Sensing for Multihypothesis Testing,” IEEE Transactions on Automatic Control 58, no. 10 (2013): 2451–2464, [https://doi.org/10.1109/TAC.2013.2261188](https://doi.org/10.1109/TAC.2013.2261188) . Authors' published paper: [https://vvv.ece.illinois.edu/papers/journal/niti-atia-veer-tac-2013.pdf](https://vvv.ece.illinois.edu/papers/journal/niti-atia-veer-tac-2013.pdf) .

[^4]:  Philip Hall. “On Representatives of Subsets.” Journal of the London Mathematical Society s1-10, no. 1 (1935): 26–30. https://doi.org/10.1112/jlms/s1-10.37.26

[^5]:  H. W. Kuhn, “The Hungarian method for the assignment problem,” Naval Research Logistics Quarterly 2, nos. 1–2 (1955): 83–97, [https://doi.org/10.1002/nav.3800020109](https://doi.org/10.1002/nav.3800020109) . Original paper: [https://www.math.u-szeged.hu/~hajnal/courses/BSc\_Opkut/Kuhn.pdf](https://www.math.u-szeged.hu/~hajnal/courses/BSc_Opkut/Kuhn.pdf) .

[^6]:  Ronald A. Howard, “Information Value Theory,” IEEE Transactions on Systems Science and Cybernetics 2, no. 1 (1966): 22–26. [https://doi.org/10.1109/TSSC.1966.300074](https://doi.org/10.1109/TSSC.1966.300074)

[^7]:  Wassily Hoeffding. “Probability Inequalities for Sums of Bounded Random Variables.” Journal of the American Statistical Association 58, no. 301 (1963): 13–30. https://doi.org/10.1080/01621459.1963.10500830

[^8]:  Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei and Tal Schuster. “Conformal Risk Control.” ICLR (2024). https://proceedings.iclr.cc/paper\_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

[^9]:  D. G. Horvitz and D. J. Thompson, “A Generalization of Sampling Without Replacement from a Finite Universe,” Journal of the American Statistical Association 47, no. 260 (1952): 663–685, [https://doi.org/10.1080/01621459.1952.10483446](https://doi.org/10.1080/01621459.1952.10483446) . Original paper: [https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf](https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf) .

[^10]:  Iván Abril Palma, “Why Selection Cannot See It,” Informational Friction, §§2–4, retained author HTML; and “How to Measure the Cost of Not Knowing,” The Cost of Clarity, Paper 5, retained author Markdown, 19 June 2026. The first motivates a map–flow diagnostic; the second separates the sampled found set from the undiscovered set. Proposition 5 gives the explicit finite-frame sampling proof and constructed budget calculation. No empirical finding is transferred between the two programmes. Sources: [https://tegrity.ai/why-selection-cannot-see-it/](https://tegrity.ai/why-selection-cannot-see-it/) ; [https://tegrity.ai/how-to-measure-the-cost-of-not-knowing/](https://tegrity.ai/how-to-measure-the-cost-of-not-knowing/) . Exact reconstruction: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/tegrity-articles/verify\_additions.py](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/tegrity-articles/verify_additions.py)

[^11]:  Marten Scheffer et al. “Early-Warning Signals for Critical Transitions.” Nature 461 (2009): 53–59. https://doi.org/10.1038/nature08227

[^12]:  G. M. Molchan, “Strategies in Strong Earthquake Prediction,” Physics of the Earth and Planetary Interiors 61, nos. 1–2 (1990): 84–98. [https://doi.org/10.1016/0031-9201(90)90097-H](https://doi.org/10.1016/0031-9201(90)90097-H)

[^13]:  Peter J. Huber and Volker Strassen, “Minimax Tests and the Neyman-Pearson Lemma for Capacities,” The Annals of Statistics 1, no. 2 (1973): 251–263, [https://doi.org/10.1214/aos/1176342363](https://doi.org/10.1214/aos/1176342363) . Aharon Ben-Tal and Arkadi Nemirovski, “Robust optimization – methodology and applications,” Mathematical Programming, Series B 92 (2002): 453–480, [https://doi.org/10.1007/s101070100286](https://doi.org/10.1007/s101070100286) .

[^14]:  Yohichi Suzuki, Shumpei Uno, Rudy Raymond, Tomoki Tanaka, Tamiya Onodera and Naoki Yamamoto. “Amplitude Estimation without Phase Estimation.” Quantum Information Processing 19 (2020): 75. https://doi.org/10.1007/s11128-019-2565-2

Incorporated edition v0.9. QEA-T081, authorized by Iván Abril Palma. Adds RG-R3-01 exactly as published in the existing R3_VNext. Previous edition v0.8: https://docs.google.com/document/d/1aOLuDZ_gzzZkXzPGJ6_h1uMV1lgMrqtigdocsmn83XY/edit . All earlier figures, tables, notes, results and programmes remain. Agent: AGENT-IVAN-CODEX-QEA-RG-PUBLISH-20261206. SYNC-20261206-QEA-RG-PUBLISH.
