# Prospective Warning of Systemic Failures from Partial Evidence

Exact detection, selective information acquisition and actionable response

Iván Abril Palma
IMSV / Tegrity.AI
Public preprint v0.3, 6 December 2026
P7 / R3

OpenAI Codex assisted drafting, proof reconstruction and exact finite checks. The author is responsible for this research preprint. The accompanying code evaluates the finite constructions; operational evaluation follows the prospective protocol in Section 10.

## Abstract

Systemic warning is a design problem over observations, event laws and qualified response. We give exact finite certificates for deciding whether to improve a detector, acquire information or repair the receiving opportunity. For a fixed observation interface, false-positive and alert-load budgets share a posterior ordering and admit an optimal prefix with at most one fractional cell. Selective acquisition is represented by a pre-cutoff query programme and its separable dual. We then derive a robust programme that guarantees one policy across possible event laws, including unequal prevalences, and an attained dual for robust selective acquisition. A context-switch construction shows the engineering consequence: a nominally perfect policy can fall to zero sensitivity, while the robust no-query optimum is 50%; an eligible context marker restores 100% by querying only 2% of episodes at unchanged 1% alert load. Its complete acquisition frontier and inverse target cost are proved. The original four-cell construction retains 60% sensitivity at 1% load and the exact 2397/3700 false-positive-limited optimum. Complementary signals, confidence-set transfer and a qualified receiving-batch calculation connect the certificates to measurable design choices. Exact reconstruction programs, source-version controls and a prospective comparison make the proposed improvement inspectable from observation production to the later outcome.

Keywords: systemic failure; early warning; partial observation; Neyman–Pearson testing; alert capacity; prospective evaluation; architectural recovery.

## 1. Warning is a property of the information and response architecture

A failed interaction may be predictable even when each participating service passes its own checks. Consider an agent ecosystem whose services report valid credentials, correct local executions and current interface versions. A receiving decision can still combine those observations under a dependency that has changed. A useful warning identifies that future problem early enough, with few enough false alarms, for a qualified receiver to respond. Adding another score to the same observations does not automatically supply the missing distinction.

This paper studies the design question directly: which failures can be detected from the information available before a declared cutoff, under a declared burden on the receiver? The answer is a feasible set, rather than a single accuracy score. A warning with high sensitivity can fail because it alerts too often, reaches the wrong receiver, or arrives after the last useful intervention. A finely calibrated probability can also be uninformative if all relevant worlds produce the same permitted observation.

The certificate guides three choices. A policy below the current frontier leaves room for better processing of the available evidence. A target outside that frontier calls for an eligible observation change or a declared budget change. A statistically attainable warning that misses its receiving opportunity calls for a qualified dispatch or response repair. The objective is to choose a change that can meet a fixed warning-and-response contract and quantify its predicted effect before an operational trial.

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

Section 4.3 adds a query phase. Its initial X is already available at t_base<t0, when the query decision is made; every admitted query returns its result and completes the charged processing before t0. The future event remains in (t0,t0+H]. Thus the initial evidence, query choice, returned signal and scored consequence have separate availability times. A query that cannot meet that pre-cutoff contract is absent from the admitted options.

## 3. What an observation interface can and cannot distinguish

### 3.1 Zero false alerts require a separating observation

Proposition 1 (pure-cell limit). Under FPR = 0, the maximum sensitivity is Σ_{x:s_x=0} f_x / π. If a load ceiling also applies, the optimum selects the largest permissible failure mass within those pure-failure cells, allowing fractional selection at the boundary. If every failure-bearing cell also has positive safe mass, zero false-positive sensitivity is zero.

Proof. FPR = 0 is equivalent to Σ_x s_x a(x) = 0. Every summand is nonnegative. Hence a(x) = 0 whenever s_x > 0. Alerting on all cells with s_x = 0 attains the stated unrestricted maximum. On those cells w_x = f_x, so a load constraint restricts precisely the failure mass that may be selected. Randomization attains any smaller mass up to that maximum. □

This proposition is a concrete information obstruction. A classifier cannot extract a perfect warning from an interface that conflates every future failure with at least one safe trajectory. A useful design response is to identify a feasible pre-cutoff measurement that splits such a cell. Increasing model size while preserving the cell partition leaves the obstruction unchanged.

### 3.2 Refinement can improve the entire feasible set

Proposition 2 (observation refinement). Let Y be obtained from X by a stochastic channel K(y|x) that is conditionally independent of F given X. Every TPR–FPR–load triple attainable from Y is attainable from X. If X and F are independent, every permitted policy satisfies TPR = FPR = Load. This finite result specializes Blackwell's comparison of experiments: the important design change is an eligible observation that changes the experiment available to the forecaster.[^1]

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

An optimal primal policy and optimal dual multipliers satisfy the following rule. A cell with f_x > μs_x + νw_x is fully alerted; a cell with f_x < μs_x + νw_x is not alerted. Boundary cells may be randomized to meet the active budgets. Under these two budgets there is an optimal decreasing-posterior prefix policy with at most one fractional cell. Other optimal allocations can randomize across several tied cells.

Proof. Associate μ and ν with the two upper resource bounds. The Lagrangian is μA + νb + Σ_x (f_x − μs_x − νw_x)a_x. Maximizing over the box [0,1] gives the right-hand expression as an upper bound. Finite linear-programming strong duality gives equality and attained primal and dual optima, since the primal is feasible and bounded. Equality of each coordinate's maximization gives the cell rule, and complementary slackness identifies the active budgets.

For the sharper fractional-cell claim, fix a target detected failure mass v. Among cells with f_x>0, a decreasing-posterior prefix minimizes the safe mass required to reach v: exchanging a small amount of detected failure mass from a lower-posterior cell to an unfilled higher-posterior cell decreases s_x/f_x. Call that minimum safe mass H(v). The same prefix also minimizes total alert mass, since total mass equals v+H(v). A value v is jointly feasible exactly when H(v)≤A and v+H(v)≤b. Both left sides are nondecreasing. The largest common feasible v is therefore attained by that prefix, with at most its final cell fractional. Cells with zero failure mass need not be alerted. This also proves the minimum-of-single-budget formula in Section 4.2. □

Equation (3) makes the frontier inspectable. The multipliers μ and ν give supporting-price bounds for additional tolerated safe mass and alert capacity. A feasible policy and matching dual value certify optimality. At a kink, several supporting prices may exist, so a multiplier alone is not a finite gain prediction across the kink. The exact piecewise curve in Section 6.3 determines that investment consequence. A nonbinding budget can have multiplier zero.

### 4.2 Relationship to classical detection theory

With only a false-positive constraint, ν = 0 and the decision orders cells by f_x/s_x, with the usual treatment of zero denominators. This is the finite Neyman–Pearson likelihood-ratio construction. With only a load constraint, cells are ordered by f_x/w_x, their posterior failure probabilities. Both budgets share posterior ordering. With p_x=f_x/w_x, the dual coefficient is w_x[(1+μ)p_x−μ−ν], so the operating threshold is (μ+ν)/(1+μ), with possible boundary randomization. The two budgets set that threshold and its certified value; they do not create opposed cell rankings. The classical testing and linear-programming tools supply the reference optimum against which a learned or hybrid warning system must be compared.[^2]

For fixed observations, define V_FP(A) and V_Load(b) as the optimal detected failure masses with only the respective resource constraint. The common-prefix proof gives the exact simplification V(A,b)=min{V_FP(A),V_Load(b)}. Sorting by posterior and stopping at the first exhausted budget constructs an optimum; its cost is O(|X| log |X|) for the sort followed by a linear scan. This provides the strong fixed-interface reference against which an architectural observation change is assessed.

### 4.3 Theorem 2 — Selective pre-cutoff acquisition and its certificate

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

Controlled sensing and information-value theory supply established methodological neighbours.[^3] This finite certificate answers a concrete warning-design question: which eligible observations make the required target feasible at an acceptable acquisition cost?

A mixed-cell certificate makes the construction inspectable. With one coarse cell, (f_z,s_z)=((1/5,1/20),(1/20,7/10)), query cost 2, A=1/20 and b=B_obs=1/3, the feasible policy (q,u,v₁,v₂)=(1/6,1/18,1/6,0) detects mass 17/360. It uses safe mass 1/20, load 7/72 and acquisition cost 1/3. Prices (μ,ν,ξ)=(1/3,0,11/120) give residuals (11/60,−11/60), zero no-query residual and the same dual value 17/360. The policy and price certificate jointly establish its optimum.



![Figure 1](reproduction/R3/warning_frontier.svg)

Figure 1. Exact sensitivity frontier for the constructed joint law at FPR ≤ 1%. The refined interface sharply exceeds the uninformative coarsening. The second plateau is set by the false-positive ceiling. These are analytic construction values, not measurements from a deployed ecosystem.

### 4.4 Theorem 3 — One policy for a set of possible event laws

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

### 4.5 Theorem 4 — Robust selective acquisition with an attained certificate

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

## 5. Alert load and hard response capacity are different contracts

An expectation constraint is useful for ranking and average demand, but it does not guarantee that each batch can be served. Suppose 100 independent episodes each raise an alert with probability 0.01. The expected load is one alert, yet the probability that more than one alert arrives is positive. Correlated episodes can concentrate the burden further. Replacing a hard response limit by an expected alert budget would change the acceptance contract.

For a realized batch, introduce a bipartite graph between alerts and qualified response slots before their deadlines. An edge means a particular receiver can perform the required response on the identified version and within the available time. Unit-review alerts can all be served exactly when every subset of alerts has at least as many eligible slots as alerts. This is the standard matching condition; task durations, precedence and indivisible resources require the corresponding scheduling model rather than a unit-slot simplification.[^4]

The warning frontier answers how much future failure mass an observation policy can identify under the declared aggregate budgets. The dispatch model answers which realized warnings can receive a qualified intervention. They are coupled in design but neither replaces the other. R2/P6 provides a fuller treatment of eligible human capacity and the distinction between adding generic capacity and repairing a specific bottleneck.

A useful engineering acceptance criterion therefore reports statistical detection, alert concentration and qualified completion before the consequence. If the receiver changes, the eligibility graph and response deadline must be requalified. A warning interface preserved byte-for-byte can still lose operational value after that change.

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

Set a_A = 1 and a_B = a_C = a_D = 0. Load is 10/1000 = 0.01. FPR is (4/1000)/(990/1000) = 2/495, approximately 0.00404. TPR is 6/10 = 0.6. The policy meets both 1% ceilings.

Optimality is certified by μ = 0 and ν = 3/5. Every coefficient f_x − νw_x is nonpositive, including equality at A. The dual value is νb = 3/500, equal to the detected failure mass 6/1000. The 60% sensitivity is therefore the exact optimum under these budgets, not the result of a convenient choice of classifier.

The qualified signal restores a previously infeasible target with the same alert-load ceiling. This is an observation change with a precise engineering value: 59 percentage points of attainable sensitivity at the stated joint law and budgets. It does not establish that a real dependency sensor will have those probabilities; that is the prospective measurement question.

### 6.3 Extra capacity reaches a false-positive-limited plateau

Keep α = 0.01 and raise b to 0.02. Alert fully on A and with probability 59/370 on B. Leave C and D unalerted. The permitted safe mass is 99/10000. A uses 4/1000, and the randomized fraction of B uses the remaining 59/10000. Thus FPR = 0.01 exactly.

TPR = 3/5 + (3/10)(59/370) = 2397/3700 ≈ 0.647838.

Load = 1/100 + (1/25)(59/370) = 303/18500 ≈ 0.016378.             (4)

The load stays below 0.02. Set μ = 3/37 and ν = 0. The only positive dual residual is at A; B is a boundary cell. Substitution into (3) gives 2397/370000, equal to the primal detected failure mass. This certifies the optimum. Additional response capacity alone cannot raise sensitivity above that value while the observation and 1% false-positive ceiling stay fixed.

For this joint law at FPR≤0.01 the complete sensitivity frontier is

TPR_max(b)=60b for 0≤b≤0.01;

TPR_max(b)=0.6+7.5(b−0.01) for 0.01≤b≤303/18500;

TPR_max(b)=2397/3700 for b≥303/18500.

Each segment follows from the same posterior prefix and its binding budget. Increasing b from 1% to 1.1% yields sensitivity 60.75%; extra load above approximately 1.6378% yields no further gain under the fixed false-positive ceiling. The certificate ν=0.6 at b=0.01 is a supporting price at a kink; the right-hand detected-mass slope is 0.075.

Per 10,000 episodes, the coarsened 1% randomized policy and refined A-only policy each generate 100 expected alerts. The coarsened policy gives one expected true warning and 99 safe alerts; the refined policy gives 60 true warnings and 40 safe alerts. The measurement adds 59 expected true warnings while removing 59 safe alerts at the same alert load. The acquisition ledger and qualified response opportunity then determine whether that gain is worth implementing.

No failure-bearing cell is pure: A, B and C each contain safe mass. Proposition 1 therefore gives zero attainable sensitivity at zero false-positive tolerance. This same small example exhibits an information obstruction, a strict recovery and a residual frontier after recovery.

### 6.4 Exact recovery from complementary rare-event signals

Before the cutoff, draw a latent precursor L~Bernoulli(ε), 0<ε<1, and an independent fair bit U. A second sensor reads V=U⊕L. The declared future dynamics produce the scored event F=L after t0. Both sensor outputs exist before the cutoff; the latent precursor is held by the scorer. Each individual sensor is independent of F, while the pair reveals it through U⊕V. U and V need not be independent of each other.

At zero false-positive tolerance, either single-sensor interface has zero attainable sensitivity. The joint interface has sensitivity one and alert load ε. This is a finite witness of complementary observation value in the information-value tradition of Howard: selecting sensors only by standalone predictive value can miss a decisive admissible combination.[^5]

If U is already available under the common initial-observation contract and querying V costs c>0, the exact zero-false-positive acquisition frontier is

TPR_max=min{1,B_obs/c,b/ε}.

Proof. Without a query, both future outcomes remain possible in each U cell, so no alert is admitted at zero false-positive tolerance. Querying a mean fraction q of episodes captures at most that fraction of failures, costs cq and, when all queried positive precursors are alerted, produces load εq and sensitivity q. Choosing q=min{1,B_obs/c,b/ε} attains all bounds. □

Taking ε=0.001 makes the target rare while preserving that strict recovery. The cost of the common U channel belongs to every compared route; B_obs prices the additional eligible V query.

### 6.5 Qualified response can bind after prediction succeeds

The four-cell policy has a separate receiving-capacity frontier. Suppose 100 independent episodes all raise their eligible A alerts against one shared response slot and a common useful deadline. Each episode alerts with probability 0.01. The probability of exceeding the single slot is 1−0.99^100−100(0.01)0.99^99≈0.264238, and the expected completed count is only 1−0.99^100≈0.633968 although expected arrivals equal one.

Each A alert has future failure probability 0.6. A response choice made without the hidden future labels therefore gives about 0.380381 expected qualified true detections per batch, against one expected target failure. Across these batches the pooled actionable sensitivity is about 38.04%, below the statistical 60%. Three interchangeable slots reduce overflow to about 1.84%; qualification restrictions require the full matching graph of R2. This calculation changes the receiving opportunity while preserving the forecasting law. It measures completed qualified warnings, not prevented failures.

### 6.6 A nominally perfect detector can fail completely after a context switch

Consider three initial cells A,B,C with probabilities p,p,1−2p, where 0<p<1/2. Two possible episode-local source modes have the same initial observation distribution. In mode 1, the future event is F=1 exactly for cell A; in mode 2, exactly for B. Therefore each mode has prevalence p. The cells and current source mode exist before the cutoff; the target consequence is realized after it.

Take an expected alert budget b=p and a false-positive ceiling α≥p/[2(1−p)]. A detector designed for mode 1 alerts on every A episode. Its sensitivity is 1 in mode 1 and 0 in mode 2. Passing the original detector test therefore does not establish a useful warning after the dependency interpretation changes.

One frozen policy that covers both modes has sensitivity at most 1/2: if its alert probabilities on A and B are a_A,a_B, then r≤min(a_A,a_B), while the load constraint gives a_A+a_B≤1. The choice a_A=a_B=1/2 attains the bound. Its false-positive mass in either mode is p/2 and its alert load is p.

At p=0.01 and α=0.01, the strongest robust no-query detector therefore has 50% sensitivity with 1% alert load. This is the exact reference to improve. Merely choosing the nominal detector for the other mode exchanges which mode receives zero warning.

### 6.7 Qualified context information restores full sensitivity at a calculable cost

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



![Figure 2](reproduction/R3/robust_context_recovery.svg)

Figure 2. Exact robust acquisition frontier for the context-switch construction, p=0.01 and c=1. The same 1% alert-load budget supports 50% guaranteed sensitivity without the marker, 75% at expected query cost 0.01 and 100% at 0.02. The full-recovery policy queries only the two potentially failure-bearing cells. The line and points are analytic construction values.

## 7. Correct prediction does not identify a prevention effect

Proposition 3 (observational nonidentification of preventability). The complete joint distribution of pre-cutoff X and future F does not, by itself, determine whether responding to an alert can prevent F.

Proof. Let F(0) denote the event without the proposed response and F(1) the event with it. Fix any joint law of (X,F(0)). Model M0 sets F(1) = F(0): the response has no effect. Model M1 sets F(1) = 0: the response prevents every event. If the observational record contains only the untreated process, the two models produce exactly the same (X,F), every warning policy has the same TPR, FPR and load, yet their prevention effects differ. Hence the observational law does not identify that effect. □

This result identifies the next evidence requirement. After establishing prospective warning, test a defined response with a causal design or a justified intervention model. Randomized response allocation is one option when ethically and operationally appropriate; a documented natural experiment or verified mechanism can support a different design. The treatment, eligible population, observation opportunity and response timing must be explicit.

The proposition also separates predictive visibility from attackability. An external observer may anticipate failure while having no authority or capacity to cause it. Conversely, an actor may be able to induce failure without an externally predictive signature. Claims about inducing, preventing or attributing a systemic event require their own intervention or mechanism evidence.



![Figure 3](reproduction/R3/warning_response_timeline.svg)

Figure 3. A warning is qualified against the receiving opportunity: evidence arrives before the cutoff; the alert, qualified dispatch and completed response must precede the last effective intervention time. Outcome labels are available only to the later scorer.

## 8. Calibration and the cost of rare-event evidence

### 8.1 A finite-family bound that survives policy selection

Suppose K policies are fixed before an independent calibration sample containing m safe episodes drawn independently from the declared safe-episode distribution. For each policy, record whether it alerts, including a fresh independent randomization when the policy is randomized. Let FPR-hat_k be its empirical rate. For any η in (0,1), Hoeffding's inequality and a union bound give the following simultaneous statement:[^6]

P[ for every k, FPR_k ≤ FPR-hat_k + sqrt(log(K/η)/(2m)) ] ≥ 1 − η.             (5)

Proof. For a fixed policy, the alert indicators are independent [0,1]-bounded variables with the stated safe-distribution mean. The one-sided Hoeffding bound at radius ε is exp(−2mε²). Set ε = sqrt(log(K/η)/(2m)) and sum the K failure probabilities. Dependence between different policies' predictions on the same episode does not invalidate this union bound. □

Any policy selected from that frozen family using these calibration results inherits the simultaneous upper bound. Training arbitrary additional policies on the same sample and then pretending K remained fixed invalidates the stated selection argument. A sample-splitting arrangement or a valid adaptive uniform bound is required instead. Training data may precede calibration; the family is then treated conditionally on that training information, with independent calibration episodes.

The bound is a simple, conservative certificate, not the only available choice. Exact binomial intervals and conformal risk-control methods offer other routes under their own assumptions. Conformal Risk Control controls expected monotone losses under an exchangeability-based calibration framework; it is a methodological neighbour, not interchangeable with a guarantee under arbitrary ecosystem shift.[^7]

### 8.2 Failure counts, rather than total traffic, determine sensitivity precision

For a single frozen policy, a two-sided Hoeffding sensitivity error of at most ε with failure probability at most η requires n_F ≥ log(2/η)/(2ε²) independent failure episodes. At ε = 0.05 and η = 0.05, rounding up gives 738 failures. If prevalence is 0.001, a fixed stream of 738000 episodes has 738 failures in expectation. It does not guarantee obtaining that many failures or the desired precision. Report the observed failure count and its interval; plan a suitable count margin or an explicitly justified stopping procedure.

Zero observed false alerts also does not prove a zero rate. For a fixed deterministic policy and m independent safe episodes, observing zero alerts gives the one-sided exact binomial upper bound 1 − η^(1/m) at confidence 1 − η. For example, m = 1000 and η = 0.05 gives approximately 0.002991. Selection among many policies requires a selection-valid adjustment. This is often more informative than a zero in a score table.

These calculations make rare-event feasibility a research design parameter. A short demonstration can test timestamp integrity, interface behavior and reproducibility. It may have too few failures to resolve an operational sensitivity target. The experiment should state that distinction before sampling rather than turn a low event count into a broad performance claim.

### 8.3 From a confidence set to a selected robust policy

The law-set guarantee can be connected to estimated evidence without treating an estimated law as exact. Let D be a training/calibration record and let ℙ(D) be a simultaneous confidence set for the joint law, with P{P_true∈ℙ(D)}≥1−δ under the declared sampling assumptions. Suppose the selected warning/acquisition policy satisfies its sensitivity and resource constraints for every law in ℙ(D). Then, with the same confidence 1−δ, those population constraints hold for P_true. Policy selection using D does not require an additional policy-count adjustment here: the simultaneous event covers all laws used by the robust optimization.

This statement concerns the population operating characteristics under the law inside that set; the episode-level response queue and future individual outcomes still have their own contracts. It does not certify an unmodelled later shift.

For a finite observation alphabet, a concrete construction bounds each of d joint outcome cells using n independent scored episodes. With ε=sqrt(log(2d/δ)/(2n)), Hoeffding and a union bound simultaneously give |p_j−p̂_j|≤ε for all d cells with confidence at least 1−δ. Intersect these intervals with nonnegativity and Σ_jp_j=1. Any further prevalence bounds or structural restrictions must have their own simultaneous evidence coverage, or the confidence statement must include their failure allowance.

For fixed query costs, every detection, false-positive and load inequality of Theorems 3 and 4 is affine in the joint-law entries when the candidate policy and r are fixed. Thus, for a bounded polytope of joint laws with prevalences bounded away from zero and one, checking all its vertices is necessary and sufficient for every law in the polytope. Proof: an affine inequality valid at every vertex is valid at every convex combination; necessity follows because each vertex is a law in the set. This preserves the π_ℓr denominator term exactly.

A full-data confidence set can therefore be coupled to the finite law-set programme. Vertex enumeration can be large; the result gives an exact formulation, not a promise of inexpensive enumeration. Query costs that are jointly uncertain with the law need a corresponding valid finite representation of their resource coefficients.

The data contract matters. If Z is measured only after an adaptively selected query, the complete (X,Z,F) table is not automatically an iid full-data sample. Use a qualified fully observed calibration sample, a randomized exploration design with an appropriate estimation argument, or a separately justified confidence procedure. The robust optimization consumes that evidence; it does not repair selection bias in its production.

## 9. Lead time, versions and qualified architectural recovery

Let T_F be the first event time and T_A the alert time. Raw lead time is T_F − T_A for detected failures. Let T_D be the last time the specified response could still affect the target consequence, and let d_j be the duration of a qualified response in slot j. A warning is actionable in that slot only if the receiver is eligible, authorized and available, and T_A plus dispatch delay plus d_j is at most T_D. Positive raw lead time alone does not establish this condition.

A response manifest names the alert, receiving operation, decision and input versions, authority scope, service interval, dispatch bound, review duration, downstream effect delay and last effective intervention time. An alert at minute 1 followed by three minutes of dispatch, three of review and two to authorized effect completes at minute 9. It misses a last effective intervention time of minute 8 even if the failure occurs at minute 12. Reserving a route that reduces dispatch to one minute completes the same response at minute 7. The forecasting law is unchanged; the repair changes the qualified opportunity.

Conditional lead-time summaries can hide missed failures. Report both the detection fraction and the lead-time distribution among detections, and report a qualified actionable-detection fraction whose denominator is all target failures. A warning followed by an uncompleted intervention is not a completed recovery. A prevention trial separately estimates the causal benefit among the eligible episodes.

Define a recovery contract by a fixed target event, horizon, observation-availability rule, performance thresholds and receiving response. A revised architecture restores the contract if the baseline's attainable set fails acceptance, while an implementable revised observation-and-response policy satisfies the same thresholds under the stated comparison law and budget. If the intervention changes the event law, the design must additionally estimate that effect rather than compare unrelated prevalences.

Preserve the producer–consumer–return chain in the evidence record: observation producer and version; warning policy and cutoff; receiver and scope; qualification result; response completion; future scoring outcome. A component upgrade, receiver change or new authority boundary can invalidate a previously qualified chain. This is the connection to ecosystem awareness: the warning's validity is relational and time-indexed.

## 10. A prospective experiment that can establish the claimed gain

The experimental unit is a versioned episode, not an isolated alert. Specify the target failure, horizon, permitted observations and cutoff, and determine whether episodes overlap or share latent causes. Separate training, policy choice, calibration and final test. Freeze the final policy and budgets before evaluating the held-out episodes. Keep labels and hidden-rule fields in a scorer-only store.

Use four comparators. First, a prevalence-only policy gives the no-information reference. Second, the strongest practical classical estimator receives the same permitted evidence and resource allowance as the candidate. Third, exact enumeration on a small finite pilot supplies the oracle frontier when its law is specified. Fourth, an ablated observer removes the proposed dependency signal while retaining the other inputs. These comparisons distinguish the value of the measurement from the value of the estimator.

Extend the observation arms to initial evidence, each candidate signal separately, their joint observation and selective acquisition under a fixed B_obs. Compare them with the same posterior-optimal finite reference where the law is specified, and the same strong classical estimator in the empirical setting. Separately vary qualified response capacity while holding the observation contract fixed. The contrasts identify complementary evidence, economical acquisition, detector improvement and receiving repair.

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

## 11. External neighbours and optional computational acceleration

Early-warning research on critical transitions studies signals such as critical slowing down in dynamical systems approaching particular tipping mechanisms. Those results motivate looking for pre-event structure, but an agent ecosystem need not approach a bifurcation or satisfy that mechanism. Our finite observation model instead asks directly what the declared interface separates. A mechanistic time-series signal can enter X when its availability and relevance are established.[^8]

Neyman–Pearson testing and linear programming supply the exact classical detector and certificate. Blackwell's comparison of experiments explains refinement. Howard's information-value theory supplies a foundation for complementary measurements; controlled sensing, including Nitinawarat, Atia and Veeravalli, studies choosing observations for testing. Rare-event alarm trade-offs also have a substantial history, including Molchan's treatment of missed events and time under alarm.[^9] R3's finite contract joins eligible acquisition, calibrated alert budgets and an authorized receiving opportunity. It identifies a target that processing alone cannot meet, the measurement that can restore feasibility and the capacity needed to use the resulting warning.

Robust hypothesis testing and robust optimization provide established methods for protecting a decision against an admitted set of possible laws. Huber and Strassen's minimax-testing work and Ben-Tal and Nemirovski's robust-optimization methodology are the relevant neighbours.[^10] Theorems 3 and 4 give direct finite proofs for this paper's joint detection, selective-acquisition and response contract. The context-switch example identifies the specific architectural repair and its exact cost; it does not depend on attributing classical minimax or duality tools to this article.

Quantum amplitude estimation is an optional candidate for estimating event probabilities in a suitable encoded model. Its oracle-query behavior does not determine the complete cost of a warning service. A comparison must charge data loading, state preparation, controlled model access, repetitions, readout and classical verification, and must compare with stratified Monte Carlo and the strongest relevant classical estimator using the same evidence. The exact four-cell construction needs no quantum computation.[^11]

P3 and P4 in the publication programme address optimization and requalification questions. This paper's central result remains the observation frontier and response contract. A future quantum or hybrid implementation can be tested against that contract; neither the frontier theorem nor the constructed example asserts an implemented quantum advantage.

## 12. Reproducibility and research contribution

The accompanying standard-library Python verifier represents probabilities as exact rational numbers. It enumerates vertices of the finite feasible polytope, evaluates primal and dual certificates, checks the two stated optima, tests coarsening and posterior ordering across the declared budget grid, and reconstructs the rare-event planning calculations. It publishes the inputs, complete check counts and output in a machine-readable report. The finite computations check the construction; the proofs establish the statements for their defined classes.

The v0.2 companion verifier adds 75 exact base-interface LP cases, checking the common prefix and minimum-of-two formula; 82 acquisition LP cases with independently enumerated primal and dual vertices; 27 two-context dual-decomposition checks; 34 checks of the complete original investment curve; and 25 rare-precursor budget cases. It reconstructs the mixed-cell certificate 17/360 and the iid batch counts with rational arithmetic. The report has no failed check.

The v0.3 robust verifier independently enumerates primal vertices and nonnegative basis dual certificates for 27 robust-detector and six robust-query cases, including unequal prevalences and the single-law reduction to 17/90 sensitivity. It checks 81 convex-mixture law constraints and 30 explicit context-switch primal/dual certificates across three prevalences, two query costs and five query mixtures. The report reconstructs the complete five-point recovery curve and its inverse target costs. All checks pass. The general theorems are supported by the proofs above, separately from these finite checks.

The contract supplies a complete sequence of design decisions. Solve the fixed-interface detector; preserve materially possible event laws and compare the required sensitivity with the robust attainable set; price eligible pre-cutoff acquisition with a matching primal and dual certificate; then reserve and test the qualified receiving opportunity. Theorems 3 and 4 keep one actual policy across uncertain laws rather than granting it the unobserved context. The constructed context repair raises a 50% robust warning to 100% at a precise acquisition cost while preserving the original alert budget. Complementary measurements and receiving repair address separate constraints. Together the results explain which change can improve the system, what it costs and what evidence can establish its effect.

The constructed strict recovery demonstrates the method with a substantial, exact change in attainable sensitivity. The next empirical question is whether a real pre-cutoff dependency signal creates a comparable refinement under realistic acquisition costs and response constraints. That question has a concrete prospective test in Section 10 and a classical reference optimum against which any proposed acceleration can be judged.

## Appendix A. Scope and implementation details

All probability statements condition on the declared population and episode definition. Zero-probability observation cells may be removed. Randomization is fresh and independent of the outcome given X. A fractional policy is implemented by a uniform random draw compared with the declared rational alert probability; the randomization rule is versioned alongside the policy. Probabilities are bounded in [0,1], and no unknown distribution is silently replaced by the synthetic construction.

In the acquisition model, q_x is chosen at t_base before Z; u_x and v_xz represent the no-query and queried alert branches. B_obs is an expected acquisition-cost budget, κ_x is a complete conditional query cost and ξ prices that cost. It is distinct from the number K of frozen candidate policies used for calibration. A hard per-episode or per-batch cost ceiling is a separate resource contract, just as a hard response limit is distinct from expected alert load.

The optimum under both budgets is piecewise linear in the right-hand sides and nondecreasing in each budget. For a fixed b, increasing A cannot remove feasible policies; the same holds for b. Concavity follows by randomizing between two feasible policies and averaging their budgets and objectives. Such mixtures preserve expected load and false-positive mass. They do not automatically preserve a per-batch hard capacity constraint, which is why Section 5 uses a separate dispatch model.

The rate pair in Proposition 2 uses a channel independent of F conditional on X. If a collaborator receives an additional event-relevant observation Z, the new interface is (X,Z), not a forbidden counterexample to the proposition. If sending an alert changes behavior and therefore changes F, estimate the forecasting law under a declared intervention regime or use untreated scoring episodes. Applying a passive predictive law after feedback changes the system requires a new comparison contract.

Sections 4.1–4.3 prove the fixed-law detector and query frontiers. Sections 4.4–4.5 prove the finite law-set robust sensitivity and selective-query programmes, retaining each law's prevalence in its detection constraint. Section 8.3 proves the finite-vertex reduction for joint-law polytopes with fixed query costs and gives a simultaneous-confidence transfer. All compared policies use the same available evidence and passive query contract. A law outside the admitted set, an unqualified marker or a query that changes the future event belongs to a different contract and triggers reassessment of the relevant result.

## Appendix B. Sources, attribution and rights

The formal construction, proofs, explanatory figures and verifier in this article were prepared for this manuscript. Classical results are attributed below and at their first substantive use. The QAVA proposal supplied a research motivation and prospective comparison requirements; its text, institutional identities and contemplated contributions are not reproduced as an adopted programme. No third-party code or data is imported into the verifier.

Repository context: dakleyer/structural-awareness-contributions, source cutoff 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. Public companion preprints are linked in PUBLICATIONS.md in the same directory. The manuscript is English, v0.3; the preceding four principal papers and UC21 supplement retain their Spanish editions. Publication is a research release for review.

Public programme: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md

Public reproduction: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/REPRODUCTION.md

Strengthening verifier: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify_r3_strengthening.py

Exact strengthening report: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_strengthening_report.json

Robust development verifier: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/verify_r3_robust.py

Exact robust report: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R3/r3_robust_report.json

Five-perspective review and applied before/after record: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/R3_VNext.md

## References

[1] Jerzy Neyman and Egon S. Pearson. “On the Problem of the Most Efficient Tests of Statistical Hypotheses.” Philosophical Transactions of the Royal Society A 231 (1933): 289–337. https://doi.org/10.1098/rsta.1933.0009

[2] Philip Hall. “On Representatives of Subsets.” Journal of the London Mathematical Society s1-10, no. 1 (1935): 26–30. https://doi.org/10.1112/jlms/s1-10.37.26

[3] Wassily Hoeffding. “Probability Inequalities for Sums of Bounded Random Variables.” Journal of the American Statistical Association 58, no. 301 (1963): 13–30. https://doi.org/10.1080/01621459.1963.10500830

[4] Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei and Tal Schuster. “Conformal Risk Control.” ICLR (2024). https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

[5] Marten Scheffer et al. “Early-Warning Signals for Critical Transitions.” Nature 461 (2009): 53–59. https://doi.org/10.1038/nature08227

[6] Yohichi Suzuki, Shumpei Uno, Rudy Raymond, Tomoki Tanaka, Tamiya Onodera and Naoki Yamamoto. “Amplitude Estimation without Phase Estimation.” Quantum Information Processing 19 (2020): 75. https://doi.org/10.1007/s11128-019-2565-2

[7] Iván Abril Palma. Information Acquisition Frontiers for Safe and Effective Agentic Decisions. Public preprint v0.2 (2026). https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P5-R1_Information_Acquisition_Frontiers_v0.2.pdf

[8] Iván Abril Palma. Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery. Public preprint v0.2 (2026). https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P6-R2_Effective_Human_Contribution_v0.2.pdf

[9] GIUV QAVA, Universitat de València. Quantum Foundations of Trust in AI Agent Ecosystems. Provided working proposal v0.4, 1 December 2026; internal review draft. Named liaison: Joaquín Vila Antúnez. Source identified for provenance; no institutional adoption is asserted.

[10] David Blackwell. “Equivalent Comparisons of Experiments.” Annals of Mathematical Statistics 24, no. 2 (1953): 265–272. https://doi.org/10.1214/aoms/1177729032

[11] Ronald A. Howard. “Information Value Theory.” IEEE Transactions on Systems Science and Cybernetics 2, no. 1 (1966): 22–26. https://doi.org/10.1109/TSSC.1966.300074

[12] Sirin Nitinawarat, George K. Atia and Venugopal V. Veeravalli. “Controlled Sensing for Multihypothesis Testing.” IEEE Transactions on Automatic Control 58, no. 10 (2013): 2451–2464. https://doi.org/10.1109/TAC.2013.2261188

[13] G. M. Molchan. “Strategies in Strong Earthquake Prediction.” Physics of the Earth and Planetary Interiors 61, nos. 1–2 (1990): 84–98. https://doi.org/10.1016/0031-9201(90)90097-H

[14] Peter J. Huber and Volker Strassen. “Minimax Tests and the Neyman-Pearson Lemma for Capacities.” The Annals of Statistics 1, no. 2 (1973): 251–263. https://doi.org/10.1214/aos/1176342363

[15] Aharon Ben-Tal and Arkadi Nemirovski. “Robust optimization – methodology and applications.” Mathematical Programming, Series B 92 (2002): 453–480. https://doi.org/10.1007/s101070100286

Original article and reproduction material: CC BY-SA 4.0, with source attribution retained. Original contribution QEA-C-P7-PUBLIC01, QEA-T068. Strengthened edition: QEA-C-R3-STRENGTH02, QEA-T070. Author: Iván Abril Palma. Draft assistance: AGENT-IVAN-CODEX-QEA-R2R3-STRENGTH-20261205. 6 December 2026. Predecessor v0.1: https://docs.google.com/document/d/1moSVXNbGUyVF0dtycX5M8dN1f_2b0WZMdKFrVTRm_cE/edit . Review and applied pairs accompany the public edition.

Deep development v0.3: QEA-C-R3-DEEP03, QEA-T071; AGENT-IVAN-CODEX-QEA-R3-DEEP-20261206; Iván Abril Palma; 6 December 2026. Predecessor v0.2 preserved at https://docs.google.com/document/d/1lC7D__HoJIzc6m0kuEhdLlSOLTbMxGLBpo0arnNxHkk/edit . The cumulative R3 VNext records complete old/applied passages for this development; no separate article or review space is introduced.

[^1]: David Blackwell, “Equivalent Comparisons of Experiments,” Annals of Mathematical Statistics 24, no. 2 (1953): 265–272. https://doi.org/10.1214/aoms/1177729032

[^2]: Jerzy Neyman and Egon S. Pearson. “On the Problem of the Most Efficient Tests of Statistical Hypotheses.” Philosophical Transactions of the Royal Society A 231 (1933): 289–337. https://doi.org/10.1098/rsta.1933.0009

[^3]: Sirin Nitinawarat, George K. Atia and Venugopal V. Veeravalli, “Controlled Sensing for Multihypothesis Testing,” IEEE Transactions on Automatic Control 58, no. 10 (2013): 2451–2464, https://doi.org/10.1109/TAC.2013.2261188 . Authors' published paper: https://vvv.ece.illinois.edu/papers/journal/niti-atia-veer-tac-2013.pdf .

[^4]: Philip Hall. “On Representatives of Subsets.” Journal of the London Mathematical Society s1-10, no. 1 (1935): 26–30. https://doi.org/10.1112/jlms/s1-10.37.26

[^5]: Ronald A. Howard, “Information Value Theory,” IEEE Transactions on Systems Science and Cybernetics 2, no. 1 (1966): 22–26. https://doi.org/10.1109/TSSC.1966.300074

[^6]: Wassily Hoeffding. “Probability Inequalities for Sums of Bounded Random Variables.” Journal of the American Statistical Association 58, no. 301 (1963): 13–30. https://doi.org/10.1080/01621459.1963.10500830

[^7]: Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei and Tal Schuster. “Conformal Risk Control.” ICLR (2024). https://proceedings.iclr.cc/paper_files/paper/2024/file/f3549ef9b5ff520a7e41ff3cc306ab2b-Paper-Conference.pdf

[^8]: Marten Scheffer et al. “Early-Warning Signals for Critical Transitions.” Nature 461 (2009): 53–59. https://doi.org/10.1038/nature08227

[^9]: G. M. Molchan, “Strategies in Strong Earthquake Prediction,” Physics of the Earth and Planetary Interiors 61, nos. 1–2 (1990): 84–98. https://doi.org/10.1016/0031-9201(90)90097-H

[^10]: Peter J. Huber and Volker Strassen, “Minimax Tests and the Neyman-Pearson Lemma for Capacities,” The Annals of Statistics 1, no. 2 (1973): 251–263, https://doi.org/10.1214/aos/1176342363 . Aharon Ben-Tal and Arkadi Nemirovski, “Robust optimization – methodology and applications,” Mathematical Programming, Series B 92 (2002): 453–480, https://doi.org/10.1007/s101070100286 .

[^11]: Yohichi Suzuki, Shumpei Uno, Rudy Raymond, Tomoki Tanaka, Tamiya Onodera and Naoki Yamamoto. “Amplitude Estimation without Phase Estimation.” Quantum Information Processing 19 (2020): 75. https://doi.org/10.1007/s11128-019-2565-2

