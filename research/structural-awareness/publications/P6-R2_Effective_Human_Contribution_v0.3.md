# Effective Human Contribution in Agentic Systems

Capacity, evidence and architectural recovery

Iván Abril Palma | IMSV / Tegrity.AI

Public preprint v0.3 | 6 December 2026 | R2, second additional article / programme P6

Strengthening review: five agent perspectives; applied changes and exact checks published with this edition. Predecessor v0.1 preserved under its original Drive identity.

Prepared for scientific and author review. Drafting, formal reconstruction and exact finite checks assisted by OpenAI Codex.

Publication programme and companion manuscripts: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md)

## Abstract

Effective human contribution can be designed, allocated and tested through a concrete intervention contract. We give an exact route from required judgment to qualified service, least-cost architectural repair and evidence of what the review changed. A Hall-deficiency certificate determines attainable intervention coverage, and a minimum-cost flow identifies the cheapest independently costed repair that restores the complete obligation set. Known and possible eligibility graphs provide matching lower and upper repair-cost bounds. The minimum Hall slack quantifies tolerance to arbitrary slot losses; conditional failure bounds qualify whole-schedule execution. For contribution evidence, all-treated records yield a sharp finite set of compatible causal effects, while randomized comparison supplies an identified estimand. Two attained oracle frontiers distinguish locating a candidate from obtaining its validation. Constructed examples show why cheap generic expansion can leave the binding qualified cut unresolved and how targeted recovery changes that result. Exhaustive finite reconstruction checks allocation, cost, uncertainty and attribution. The method gives a usable sequence: certify the intervention path, select a complete repair, reserve its resources and measure the delivered review, receiving uptake and useful outcomes. A joint resource extension then certifies which individually eligible reviews can execute together, using binary allocation, a weak-dual bound and versioned atomic reservation.

Keywords: human–AI collaboration; human oversight; intervention capacity; contribution evidence; qualified matching; architectural debt; human intelligence gap.

## 1. Introduction

An agentic service may record a human approval while the relevant person lacks current information, cannot interrupt the affected action, or shares a deadline with several other commitments. Another service may have a qualified reviewer who performs a valuable examination yet leaves exactly the same final answer as the machine. A third may spend substantial human time reconstructing context that a coherent interface should already supply. These situations call for different engineering responses. They cannot be diagnosed from a human-in-the-loop label or an approval count.

The central object of this article is effective human contribution to a specified decision process. We connect three questions: can the required intervention be delivered; what work and information did the review contribute; and how can the architecture recover capacity for that contribution? The first is a feasibility question. The second requires a review record and, for claims of causal benefit, a defensible comparison. The third concerns the production and allocation of human work, including the avoidable burden introduced by fragmented interfaces.

Human–AI collaboration already has a substantial empirical and algorithmic literature. Complementary team performance, appropriate reliance, learned deferral and capacity-constrained expert assignment provide direct methodological neighbours. Their results make a productive starting point: human presence is not itself the outcome of interest, and assignment must account for the actual strengths and constraints of the available decision makers. [^1]

This article contributes a decision contract that makes intervention feasibility, contribution evidence and architectural recovery separately inspectable and jointly usable. Its formal core applies classical matching and causal-inference tools to that contract. The paper turns those questions into a repair procedure: retain a complete assignment or a deficient-set certificate; identify which unresolved qualification facts can change the verdict; choose a qualified repair at the lowest charged cost under the unchanged outcome contract; and follow the recovered slots through performed review, receiving uptake and scored outcomes. An assignment and an equal-valued cost certificate make the resource decision checkable before implementation. The paper also supplies a concrete record and study design for testing whether human review changed a decision, rather than treating an unusual answer or a signature as that test.

The research lineage includes four full comments contributed by the author to FG-TIDA Theme 16: applied intelligence and the review trace; demand, capacity, application, Gap and Debt; fragility and attribution; and discovery–verification asymmetry. Their full texts are preserved in the Contributions corpus. Here those directions become a self-contained engineering manuscript with explicit models, proofs, counterexamples and a reproducible finite reconstruction. [^2]

The scope differs from the companion R01 article. R01 characterizes information–cost–risk–success frontiers over admitted acquisition policies. R2 asks whether scarce qualified human intervention can be delivered, evidenced and recovered. Its matching theorem does not prove a human answer correct, and its contribution protocol does not replace the R01 information contract. The two articles meet when a human path is proposed as an information or intervention mechanism.

## 2. Demand, capacity, applied contribution and burden

### 2.1 Preserve the objects before measuring them

The source model separates human-intelligence demand D\_t, effective human capacity C\_t and applied human intelligence A\_t within a declared decision window. On a calibrated common scale, its momentary Gap is G\_t=max(0,D\_t−A\_t). Demand names the judgment, interpretation, design, challenge or accountable decision required; capacity names what is actually available with the necessary competence, authority, information and operating conditions; application names what reaches the decision. Headcount determines none of these quantities by itself. [^3]

The formal capacity model below is an operational projection: it counts unit review obligations and qualified service slots. Its deficiency is measured in unserved obligations, not universal units of intelligence. A timely review can still be wrong, a correct answer can reflect necessary confirmation, and a valuable contribution can preserve an existing answer after serious challenge. Those distinctions are retained in the contribution and outcome records.

Human Intelligence Debt has a different object: cumulative avoidable, architecture-attributable compensatory burden. The task ledger distinguishes Genuine Information Contribution (GIC), Necessary Execution and Oversight (NEO), and Avoidable Compensatory Work (ACW). Their primary time classifications are mutually exclusive within a validated scope. Repeated reconciliation may be ACW even when no incident is waiting. Necessary review remains NEO when it is required by the task, authority or accountability contract.

### 2.2 A trace can distinguish contribution from output novelty

The first Theme 16 comment proposes A\_t≈S\_t×K\_t as one experimental orientation: statistical distinctiveness relative to a frozen AI-only baseline, combined with coherence against evidence, context, constraints and purpose. The same comment leaves this open to competing instruments and tests. We therefore preserve S\_t and K\_t as candidate trace descriptors rather than adopting their product as a calibrated measure of applied intelligence.

Three counterexamples determine the instrument requirements. A rare but incoherent answer has high distinctiveness and little useful contribution. A reviewer who independently checks a sound common answer can contribute genuine scrutiny without changing the output string. A machine can also discover a rare coherent alternative. Consequently, the study must observe the review, its relevant content, how the receiving decision used it, and the matched alternative process. Content quality, actor provenance and causal benefit are distinct evidence questions.

### 2.3 What is frozen in a comparison

A comparison declares the task and useful outcome, admissibility and authority, information opportunities, model and retrieval versions, accepted risk conditions, total preparation and operation cost, review service model, useful deadlines and the alternative routes. If information access itself is the tested capability, that difference is stated and priced. All routes are judged against the same required outcome. An inexpensive route that fails the quality requirement does not dominate a more expensive route that satisfies it.

The scope of a human claim is also fixed. A review-completion claim ends at the review. An intervention claim may additionally require delivery, authorized application and an effect before a useful deadline. Readiness, training, context currency, case preparation, communication and the capacity-assessment process have costs even when no alert is raised. Raw latency and person-minutes are retained alongside any declared monetary allocation.

## 3. A qualified intervention contract

### 3.1 Obligations and service opportunities

Let J be a finite set of review obligations. Each obligation i specifies a decision, required competence, applicable authority, sufficient input conditions, release time r\_i, review duration, and useful effect deadline d\_i. Let S be a finite set of human service slots. A slot identifies a qualified resource and a reserved time interval after existing commitments. The same person's slots are non-overlapping. Every obligation in the exact model occupies one complete slot of the common duration Δ; it is not split into fractions of several people's attention.

Let b\_i,s be a declared upper bound on the downstream delay from completed review to the required authorized effect when obligation i uses slot s. The edge (i,s) is eligible only if competence, authority, information sufficiency and resource validity are established, the slot starts after r\_i, and its finish plus b\_i,s is no later than d\_i. If review completion itself is the required endpoint, b\_i,s=0 is explicit. Otherwise the effect delay cannot be silently omitted. [^4]

The graph E⊆J×S contains exactly those established edges. It uses a frozen pool snapshot and input version. Any shared actuation resource, exclusive evidence source or additional coupling must already be reserved or represented in the model. The exact theorem treats the declared graph; heterogeneous durations, non-preemptible multi-slot work, handovers or precedence require a richer scheduler or a sufficient conservative reduction.

### 3.2 Witnesses and requalification

A feasible assignment is an injective map from the served obligations into their eligible slots. It provides a schedule witness, not a prediction that every reviewer will reason correctly. Each edge carries the supporting source snapshot, timing proof class, authority scope and validity conditions. The receiver checks that those conditions support its own decision and endpoint.

An executable assessment cycle materializes each obligation and its input version, competence, authority validity, release time, useful effect deadline, complete service duration and downstream effect bound. Construct both eligibility graphs from the same pool snapshot, preserving physical-person identity across role pools. For a selected matching, reserve the named intervals and attach the source snapshot, timing proof class and invalidation conditions. The receiver checks current applicability before admission. Record acknowledgement, completed examination, authorized application and useful effect separately. A changed input, authority, commitment or deadline reopens the remaining window.

This matches the HC-HID component boundary. Capacity qualification returns ordinary evidence about a route. The receiving authority or operation owns admission, fallback, HOLD or escalation. A capacity result does not create authority, certify alert truth or select the system's final action. Updates are versioned: a later effect can requalify the next assessment, while the result of an evaluation cannot serve as independent evidence for a premise of that same evaluation.

### 3.3 Joint resources: turning qualified reviews into a jointly executable plan

Two reviews can each have an eligible human slot and still compete for the same effect gateway, protected evidence session or other exclusive resource before the deadline. The slot graph remains useful, while a joint resource certificate establishes which eligible assignments can be committed together. MSCA's dependency channel and DG3's resource-vector construction provide the source route for this extension.[^5]

For every eligible edge e=(i,s), let a\_ke≥0 be its declared consumption of resource k, and let b\_k≥0 be the jointly available amount of that resource in the same interval and version. Each resource retains its own unit. With x\_e∈{0,1}, the exact finite allocation problem maximizes Σ\_e x\_e subject to Σ\_{e incident to i}x\_e≤1 for every obligation, Σ\_{e incident to s}x\_e≤1 for every human slot, and Σ\_e a\_ke x\_e≤b\_k for every additional resource. These are simultaneous commitments; an eligibility edge does not create another copy of a shared capacity.

Proposition 1J — allocation and an independent upper certificate. Any feasible binary vector supplies a joint assignment under the declared resource model. If u\_i,v\_s,λ\_k≥0 satisfy u\_i+v\_s+Σ\_k λ\_k a\_ke≥1 for every eligible edge e=(i,s), then every joint assignment serves at most Σ\_i u\_i+Σ\_s v\_s+Σ\_k b\_k λ\_k obligations. Proof. Multiply each edge inequality by x\_e, sum, and apply the obligation, slot and resource constraints. A feasible assignment reaching that upper value certifies optimality. This is the weak dual bound of the linear relaxation; the binary problem supplies the actual assignment.

The resource formulation need not retain matching's integrality. Three distinct task-slot pairs can consume resource pairs AB, BC and CA, each resource having capacity one. Every two assignments conflict, so the integer optimum is one. Assigning one half to each edge is fractionally feasible with value 3/2; resource prices λ\_A=λ\_B=λ\_C=1/2 give the same upper value. Thus that dual certifies the fractional bound, while a separate integer argument establishes the realizable optimum.

A smaller engineering example shows the repair directly. Two qualified human slots serve two distinct reviews, but both effects require the same gateway with one available service opportunity. Matching covers two; joint executable coverage is one. A price of one on that gateway and zero on the other constraints certifies the upper value one. Reserving a second gateway opportunity restores coverage two without adding a reviewer or weakening the required endpoint.

The certificate is committed against the same snapshot used to construct it. In a single linearizable reservation record, compare the expected version, check the complete consumption vector and atomically subtract it; increment the version after success. A repeated action identifier reuses the same recorded reservation only when its scope and vector agree. A stale version must refresh before commitment. By induction, accepted consumption plus remaining capacity equals the initial capacity and no component becomes negative. This is a joint reservation invariant; execution and useful effect retain their separate records.

The original matching and minimum-cost-flow results apply when shared resources have already been reserved or their couplings are represented by the admitted slot model. The new binary programme handles the explicitly added couplings. It preserves those results and supplies the next model when their reservation premise is not yet established. Exact reconstruction compares subset enumeration with an independent resource-state recursion on 5,625 finite two-task/two-slot profiles, checks 22,500 feasible weak-dual certificates and the three-resource integrality witness, and enumerates all six two-client read/commit interleavings.

## 4. Exact capacity and a bottleneck certificate

### 4.1 Theorem 1 — Qualified-capacity deficiency

For T⊆J, let N\_E(T) be all slots adjacent to at least one obligation in T. Define the largest capacity deficiency and the maximum number of served obligations:

def(E)=max\_{T⊆J} (|T|−|N\_E(T)|),        ν(E)=maximum matching size.              (1)

The empty set makes def(E)≥0. Under the unit-review contract:

ν(E)=|J|−def(E). Full intervention coverage exists exactly when |N\_E(T)|≥|T| for every T⊆J.                                                                 (2)

Proof. Every matching leaves at least |T|−|N\_E(T)| obligations unmatched within T, so ν(E)≤|J|−def(E). Add def(E) artificial slots adjacent to every obligation. Each nonempty T then has at least |T| neighbours. Hall's theorem gives a matching covering J in the augmented graph. Removing the artificial slots leaves at least |J|−def(E) real assignments. Both bounds coincide. ∎ [^6]

A deficient subset is a decision-relevant certificate: it names obligations competing for too few compatible opportunities. A system can have more total person-minutes than review demand and still fail that certificate. Conversely, an explicit matching supplies an executable allocation under the declared slot model. Classical network-flow methods can produce both the assignment and a cut witness. [^7]

### 4.2 Aggregate capacity can conceal an arbitrarily large shortage

Consider n specialist obligations, one eligible specialist slot, and any number m of general slots that cannot serve them. The total nominal slot count 1+m can exceed n by an arbitrary factor, while ν(E)=1 and def(E)=n−1. Increasing only the general pool leaves the exact shortage unchanged. This separation is a property of qualification and allocation, rather than a failure to count enough people.

The statement has an immediate design consequence. Capacity expansion must change the neighbourhood of a deficient obligation set. More dashboards, more acknowledgements or more unqualified reviewers do not satisfy that missing constraint. Better context packaging, a qualified specialist, an earlier reserved slot or a permitted effect path can change an edge or a slot and therefore change the certificate.

### 4.3 Scope of the exact result

Equation (2) is a Hall-deficiency application, not a new general matching theorem. The paper's intervention contract determines which graph is legitimate: an edge must mean a whole useful intervention can fit its information, authority and timing conditions. This contract makes a familiar exact result usable without interpreting a workload estimate as a complete scheduling proof. For richer workloads, the component should report the schedule it actually proves, a conservative bound or an unresolved result.

## 5. Unresolved eligibility and deadline assurance

### 5.1 Theorem 2 — Two graphs preserve what is unknown

Let E⁻ contain established eligible edges and let E⁺ additionally contain all materially possible edges in the declared candidate universe. The actual graph E\* satisfies E⁻⊆E\*⊆E⁺. An unknown competence, authority, input or timing fact may prevent an edge from entering E⁻ without establishing its absence from E⁺. For an unrestricted edgewise-uncertainty model every intermediate graph is admitted. Known dependencies between unresolved facts may instead restrict that family; the two bounds remain sound but need not give a complete uncertainty characterization.

ν(E⁻)≤ν(E\*)≤ν(E⁺).                                                        (3)

Therefore: if ν(E⁻)=|J|, the known witness establishes full coverage; if ν(E⁺)<|J|, even the most favourable resolution cannot cover J; otherwise these certificates leave coverage unresolved. Proof. A matching in a subgraph is also a matching in every containing graph. Apply this twice. Under unrestricted edgewise uncertainty, the endpoint graphs themselves are admitted, so the intermediate case permits both insufficient and complete coverage. With additional dependence constraints, those constraints may strengthen the conclusion. ∎

Under unrestricted edgewise uncertainty, the third case preserves both alternatives: insufficient coverage and full coverage. It is not a synonym for absence. A material option outside the candidate universe also prevents a proven-unavailability conclusion unless the model justifies excluding it. AVAILABLE versus DEGRADED is then a receiving-policy distinction based on margins, fallback and other established conditions; equation (3) does not invent another runtime state.

### 5.2 Information acquisition can restore a justified decision without adding staff

Suppose the known graph covers six of eight obligations while the possible graph covers all eight. Evidence that two existing specialist slots possess valid authority and current context can promote the required edges into E⁻. The assessment changes because a complete route has become established. No staff were added. If investigation instead rules out those edges and the upper graph falls short, unavailability is established. Either result is more informative than replacing unknown eligibility with an arbitrary zero or one.

Evidence acquisition itself consumes time and work. A qualification obtained after the slot's start may no longer establish that slot. Recompute the graph against the remaining window and record the acquisition cost. This is the connection to R01: information can be the scarce resource that determines which apparently available human capacity can actually be used.

The useful acquisition target is the unresolved fact that changes a binding neighbourhood. In the eight-obligation construction, four specialist slots are established and two further fixed slots, \[5,10\] and \[10,15\], depend on one unresolved authority record; both are five-minute opportunities and the inquiry has its own reserved resource. Evidence completed at minute 1 can establish both and raise known coverage from six to eight. Evidence completed at minute 6 cannot establish the already-started first slot, leaving coverage at seven. Resolving an unrelated general-pool fact leaves coverage at six. The acquisition plan compares the updated matching bounds after paying its own time and resource costs and removing opportunities that expire during the inquiry.

### 5.3 A joint deadline bound

Suppose queue, service and downstream effect delays have upper bounds q\_i, s\_i and a\_i, with failure probabilities at most ε\_Q, ε\_S and ε\_A under a shared conditioning model. The union bound gives

P(queue+service+effect ≤ q\_i+s\_i+a\_i) ≥ 1−ε\_Q−ε\_S−ε\_A.                       (4)

No independence is required. A useful edge may be certified at the receiving assurance level when its start plus the summed bound fits the effect deadline and the declared total failure allowance is acceptable. Two marginal 95% timing bounds alone supply only a 90% guaranteed joint coverage by this argument. Deterministic slot reservations or a dependence-aware joint model can give a stronger witness. A review-completion estimate still needs the downstream effect allowance where the operation requires an effect.

### 5.4 Sharp whole-schedule assurance

Let M be a complete matching selected using frozen pre-outcome information D. Suppose each chosen route has a conditional execution-failure bound P(failure on e | D) ≤ ε\_e valid for that selection. Then

P(all selected interventions complete usefully | D) ≥ max{0,1−Σ\_{e∈M} ε\_e}.

Proof. A failure of complete useful execution lies in the union of the selected route failures. The conditional union bound proves the result. Its lower bound is sharp with only these marginal restrictions: disjoint failure events attain 1−Σ ε\_e when the sum is at most one; failure events covering the whole probability space attain zero when the sum is at least one. □

Two individual 95% guarantees permit only 90% guaranteed joint completion, and eight permit only 60%. A complete matching certifies allocation; the conditional execution bounds certify the reliability claimed for that allocation. Deterministic reservations and stronger joint evidence can improve the latter certificate.

## 6. From a performed review to an applied contribution

### 6.1 A contribution record with an observable route into the decision

A contribution record links five events. First, the review request states the distinction or judgment required. Second, the reviewer records an examination: alternatives explored, evidence obtained or challenged, assumptions tested and relevant context. Third, a review result states what is confirmed, revised, blocked or left unresolved and why. Fourth, the receiving decision records how it used that result under its own authority and scope. Fifth, the action and effect record establishes whether the proposed intervention reached the relevant operation within its useful horizon.

This record can support several real forms of contribution. A reviewer may add a new observation, expose a dependence between supposedly independent assessments, identify a material context change, recover a legitimate alternative, or give a reasoned confirmation after disconfirming tests. A HOLD can be the appropriate review result, while still failing a separate delivery target. The record preserves these outcomes instead of reducing them to a changed answer string.

The minimum reusable record contains decision and input-version references; the relevant review question; source and alternative references; the proposed distinction or confirmation; receiving uptake or reason for rejection; authority and validity; review, action and effect timestamps; and the human and machine work charged. A concise structured record can be sufficient. Word count, model disagreement and the length of a reasoning transcript are not the target variables.

Provenance establishes who or what supplied an item under a declared process. Content assessment establishes its evidential and contextual support. Uptake establishes a relation to a decision. A causal comparison evaluates what difference the review process made. Maintaining these links supports credit without treating identity, permission or originality as interchangeable findings.

![Figure 1](reproduction/R2/contribution_chain.svg)

Figure 1. A contribution becomes inspectable through request, examination, review result, receiver uptake and observed effect. The comparison branch freezes a baseline and assesses outcomes under a declared intervention. The diagram is an evidence architecture, not a model of private human cognition.

### 6.2 Proposition 3 — Approval records do not identify causal contribution

Consider the restricted observation O consisting of a reviewer identity, an approval event and the final accepted outcome Y=1, with the human route always used. Two potential-outcome models produce that same observation. In model A, Y(0)=Y(1)=1: removing the route would leave the outcome unchanged. In model B, Y(0)=0 and Y(1)=1: the route changes it. Thus the same observed record is compatible with a causal difference of zero or one. No statistic of that restricted record identifies which effect occurred. ∎

A richer trace can establish what review was performed and what evidence entered the decision. Its causal interpretation still depends on the comparison assumptions. A supplied final answer's rarity or coherence cannot repair a missing counterfactual merely by being multiplied into a score. The constructive response is to specify the intervention and preserve an appropriate alternative process, rather than equating a signature with a contribution or equating agreement with an absence of thought.

### 6.3 Proposition 3A — Sharp limits from all-treated outcomes

Suppose all N units receive the review process and their actual binary outcomes Y\_i(1) are scored, with S₁=Σ\_iY\_i(1). Under the potential-outcome contract of Section 7, the exact compatible finite-population effects are

{(S₁−k)/N : k=0,…,N}.

Proof. The untreated binary outcomes have a sum k between zero and N. Every such k is attainable by assigning exactly k untreated outcomes equal to one, while leaving every observed treated outcome unchanged. □

Writing q=S₁/N, the interval \[q−1,q\] is the convex hull of that finite set, and both endpoints are attained. For N=4 and three treated successes the exact effects are −1/4, 0, 1/4, 1/2 and 3/4. Even complete treated success permits zero causal benefit. In a population-law formulation with observed treated mean q, the sharp identified interval is \[q−1,q\]. If independent comparator evidence bounds the untreated mean in \[ℓ,u\], it sharpens to \[q−u,q−ℓ\]. These are bounded-outcome identification results in the tradition of Manski.[^8] Scored useful outcomes establish q; an approval event alone does not. This makes the missing comparison quantitatively explicit.

## 7. A causal comparison that can test the contribution

### 7.1 Estimand and randomization unit

For an eligible experimental population of N units, define Y\_i(1) and Y\_i(0) for a predeclared outcome under a specified human-review process and its frozen comparator. A unit may be a task, team or complete shift. Shared reviewers create interference between tasks through queues and availability, so randomization should use a cluster that contains the material capacity interactions, or model them explicitly.

For binary or numerical outcomes on an agreed scale, the finite-population average treatment effect is τ=N⁻¹Σ\_i\[Y\_i(1)−Y\_i(0)\]. It measures the effect of the complete assigned process, including its access and workflow. An exclusive cognitive effect of the human requires a more specific design that separates those ingredients. Both the human-only and AI-only comparators can be needed to assess complementary team performance. [^9]

### 7.2 Proposition 4 — A finite randomized estimator

Assume consistent observation of the assigned outcome, no unmodelled cross-unit interference and assignment Z\_i independent of potential outcomes, with known probability 0<e\_i<1. Then

τ̂=N⁻¹Σ\_i\[Z\_iY\_i/e\_i − (1−Z\_i)Y\_i/(1−e\_i)\] is unbiased for τ.              (5)

Proof. Consistency gives Z\_iY\_i=Z\_iY\_i(1). Independence and E\[Z\_i\]=e\_i imply E\[Z\_iY\_i/e\_i\]=Y\_i(1). The corresponding control expectation is Y\_i(0). Subtract and average. ∎ The estimator supplies an explicit identification route; observational implementations must state the additional assumptions supporting their alternative identification strategy.

Outcomes should separately retain decision quality, material violations, change detection, requalification, successful recovery, delay and human burden. A declared utility may summarize compatible outcomes after hard constraints have been checked. The comparison reports both actual workload and error exposure; a shorter review trace alone is not a benefit. Human review that increases overreliance or uses scarce specialist time without improving the required outcome must remain visible.

### 7.3 Four comparison conditions and a falsifier

A bounded study can compare: the frozen AI-only process; nominal confirmation; independently evidenced human examination; and unusual but incoherent candidate responses as a noise control. Where justified, a competent non-human information or verification route is an additional peer. Equal opportunities, preparation and budgets are specified, with route-specific capabilities identified rather than hidden.

A result supports a distinct contribution when the documented mechanism adds a relevant basis, that basis is used appropriately, and the controlled outcome improves or an important assurance requirement is met under the declared comparison. If a matched AI-only route routinely supplies equivalent coherent alternatives at the same or lower full burden, the claimed human-route differential is reduced. If a human review independently confirms an already sound decision, the trace can evidence that examination even when the average outcome effect is zero. These are different conclusions, both worth recording.

## 8. A bounded discovery–verification asymmetry

### 8.1 Proposition 5 — A supplied witness and bounded discovery

The fourth Theme 16 comment motivates a testable distinction between finding a relevant candidate and verifying a supplied one. An elementary oracle model makes one version precise. There are M candidate locations and one valid target chosen uniformly. A classical discovery procedure can query candidates; a failed test reveals only that candidate's failure. Before the target is found, the remaining locations are symmetric. A supplied candidate is checked by one call to the same validity oracle.

For oracle-confirmed discovery, success requires a positive validity response. Any adaptive procedure allowed at most b distinct tests, with 0≤b≤M, succeeds with probability at most b/M; testing b distinct locations attains equality. If the endpoint instead allows one final untested candidate identification, the sharp success bound is min{1,(b+1)/M}.

Proof. Fix the world-independent random seed and follow the all-failure history. At most b locations are tested. Only targets in that list can produce a positive response. A final untested output can add at most one further successful world. Testing b distinct locations and returning another location after all failures attains the identification bound. With b=M−1, the last remaining location is identified with certainty; a positive oracle confirmation has a different endpoint. Averaging over the seed proves both bounds. For a known nonuniform prior, the corresponding optima are the sums of the b and min(M,b+1) largest target probabilities. A supplied valid target requires one validation call. □

The route comparison preserves the same endpoint and charges witness production or retrieval as well as validation. The two exact frontiers isolate what a supplied candidate changes without attributing a general complexity law to human thought.

This is a black-box search illustration, not a computational-complexity lower bound for human thought or a cryptographic claim. It isolates the information advantage of a supplied witness. A fair route comparison also charges its production or retrieval cost, and another machine or authoritative source may supply it. The empirical question is whether a human review supplies a useful candidate within the declared budget that the matched baseline fails to discover, and whether the validity checks themselves are adequate.

### 8.2 How to test the research direction

Freeze the generative baseline, retrieval access, sampling policy, candidate-equivalence criterion and compute/time budget before receiving the human candidate. Evaluate distinctiveness and coherence on separately declared instruments. Measure verification work, baseline discovery of an equivalent candidate, receiving uptake and decision outcomes. A likelihood estimate for a string alone is not a measure of its semantic novelty, human origin or value. The supplied-witness comparison gives the proposed playground a concrete cost and outcome question while leaving those broader measurement constructs open to validation.

## 9. Architectural recovery of the capacity that matters

### 9.1 A bounded task ledger

Within a validated scope, H\_total=H\_GIC+H\_NEO+H\_ACW records mutually exclusive person-time. Modifiers such as avoidable AI-output validation, waiting/rework or transitional compensation annotate episodes; they do not add another copy of their hours. The corresponding source measures include HICR\_time=H\_GIC/H\_total and HID\_observed=H\_ACW/H\_total. Raw hours remain visible so an unrelated increase in the denominator cannot manufacture an improvement.

A bounded counterfactual identifies which ACW can actually be removed under current quality, authority, legal and safety requirements. The source programme grades evidence from demonstrated operational benchmarks, working prototypes and qualified expert attestations. Necessary oversight is preserved. If the recoverable amount lies in \[L,U\], the analysis retains that interval instead of supplying an unsupported midpoint.

The source recovery coefficient ρ\_inf distinguishes releasable time from capacity actually returned to genuine contribution. Its F-HICT expression adds ρ\_inf H\_releasable/H\_total to the observed contribution share. An intervention can free time that is then idle, reassigned to another burden or unusable for the required skill. A measured recovery claim therefore follows the released capacity through qualification, allocation and application; it does not stop at an automation time saving.

### 9.2 Proposition 6 — Recovery must repair every remaining deficient set

Let E be the base intervention graph and E′ an extended graph after a redesign, with the original obligations retained. Removing compensatory work preserves intervention feasibility if every original eligible slot remains reproducible with its previous authority, information and useful timing, so that E is a subgraph of E′ on those resources. Then ν(E′)≥ν(E). Full recovery occurs exactly when def(E′)=0.

For an original deficient set T, any successful repair must supply at least |T|−|N\_E(T)| additional distinct eligible slots in its expanded neighbourhood, or legitimately change the original task contract. Proof. Monotonicity follows by retaining an original matching. Full recovery is equation (2). If the repaired neighbourhood of T still has fewer than |T| distinct slots, its obligations cannot all be assigned. ∎ Satisfying one old bottleneck alone is not a universal sufficiency test: the repaired graph must satisfy every subset constraint.

This gives a direct engineering criterion for selecting a repair. Release or create qualified time at a binding bottleneck; improve information or applicability so an existing slot becomes eligible; or redesign the service so the same required outcome needs less compensatory work. A different mandate or a weaker quality target is a different comparison. A mandatory new review can also remove usable time; its overhead is included before claiming preservation.

#### 9.2.1 Proposition 6A — Exact minimum-cost qualified recovery

Let S₀ be the existing slots and S₊ independently activatable candidate slots. The complete candidate calendar is physically compatible, eligibility is established, and activating a slot preserves the other admitted opportunities. Charge each candidate a nonnegative cost c\_s in one declared unit, including its activation work; existing slots have incremental cost zero. For target cardinality m, define κ\_m(E) as the least total slot cost of an eligible matching of size m, with +∞ when none exists.

κ\_m(E) is the value of an integral minimum-cost flow: source→obligations→slots→sink, unit capacities, and cost c\_s on slot→sink. Full recovery is feasible within budget B exactly when κ\_|J|(E)≤B.

Proof. Every eligible matching gives a unit flow of the same cardinality and cost. Integral flow decomposition gives the converse. Unit capacities and integral network-flow constraints admit an integral optimum. Thus a least-cost flow is an executable assignment. This uses classical minimum-cost-flow theory, including Ford and Fulkerson's primal–dual allocation method.[^10] □

For full coverage, a cost certificate is

maximize Σ\_i u\_i−Σ\_s v\_s, subject to u\_i−v\_s≤c\_s on eligible edges, v\_s≥0 and u\_i unrestricted.

A matching and feasible dual with the same value certify minimum repair cost. With fixed slots and costs and E⁻⊆E\*⊆E⁺, κ\_m(E⁺)≤κ\_m(E\*)≤κ\_m(E⁻). Hence κ\_m(E⁻)≤B establishes budget-feasible recovery, while κ\_m(E⁺)>B rules it out; the remaining case preserves unresolved eligibility.

For activated candidates U⊆S₊, the equivalent full-recovery condition is |N₀(T)|+|N₊(T)∩U|≥|T| for every T⊆J. Original nondeficient sets cannot deteriorate under this extension, so every originally deficient set must receive its missing distinct neighbours.

Consider two A obligations and two B obligations, with one existing slot for each type. New slots A₁,A₂ each cost 1 and B₁ costs 3. The exact cost curve for serving m=0,…,4 is (0,0,0,1,4). Buying both A slots costs 2 and leaves the B pair with one neighbour, so maximum coverage remains three. Buying one A and one B slot costs 4 and covers all four. Set u=1 for each A obligation, u=3 for each B obligation, v=1 and 3 on the existing A and B slots, and v=0 on the candidates. The dual value is 8−4=4, matching that complete repair.

#### 9.2.2 Corollary — Exact reserve against slot losses

For a nonempty obligation set with full coverage, let σ(E)=min\_{∅≠T⊆J}(|N\_E(T)|−|T|). Coverage survives every loss of at most r slots exactly when σ(E)≥r. The smallest number of slot losses that can destroy coverage is σ(E)+1.

Proof. Removing r slots reduces each neighbourhood by at most r, so Hall's inequalities remain valid when r≤σ. For a set attaining σ, removing σ+1 of its neighbours leaves only |T|−1 and destroys coverage. □

This certificate counts physical service opportunities. A person's absence can remove several correlated slots and must be represented by that resource group.

#### 9.2.3 Shared architectural actions

Independently priced unit opportunities give the exact flow problem above. For a shared training action, a repair that changes several edges at once, overlapping calendars or common overhead, retain those dependencies in a finite catalogue of compatible changes. Recompute the complete post-change graph and charged cost for each admitted combination, retain complete-coverage candidates and compare their costs or Pareto set. Enumerating that declared finite catalogue gives a checkable choice; shared activation costs are represented explicitly rather than charged repeatedly to selected edges.

### 9.3 Constructed example: six specialist and two general reviews

There are eight unit obligations: six require a specialist, two can use a separate general pool. A slot lasts five minutes. Four established specialist slots and eight general slots provide twelve nominal opportunities, yet only six obligations can be served. The specialist subset has six obligations and four neighbours, certifying a deficiency of two. Adding four general slots leaves that deficiency unchanged.

A targeted repair that releases two additional specialist slots raises coverage from six to eight. One specialist slot raises it only to seven. A context shock that removes one specialist slot lowers it to five. These are exact schedule-model results. The two recovered slots represent ten qualified person-minutes at the required location and time; they are not ten abstract units of human intelligence.

The base profile can be realized by two specialist reviewers with four five-minute opportunities each in a twenty-minute window, four of which are reserved for compensatory work. Releasing two of those reserved opportunities produces the six-slot specialist profile without changing the window. The extra-general scenario can instead add a general reviewer. Whether compensatory work is genuinely avoidable requires the separate counterfactual and measurement evidence; the constructed example assumes that classification rather than reporting an organisational HID measurement.

The repair's own burden can determine whether recovery is complete. Releasing ten appropriately placed specialist person-minutes while adding five minutes of mandatory specialist validation yields one net five-minute slot and raises coverage from six to seven. Releasing fifteen such minutes with the same overhead yields two net slots and coverage eight. The matching witness retains their actual non-overlapping intervals; a net sum of fragmented or late minutes is not that witness.

| Profile | Specialist slots | General slots | Total slots | Served | Unserved |
| --- | --- | --- | --- | --- | --- |
| Base | 4 | 8 | 12 | 6 | 2 |
| More general slots | 4 | 12 | 16 | 6 | 2 |
| Targeted partial recovery | 5 | 8 | 13 | 7 | 1 |
| Targeted complete recovery | 6 | 8 | 14 | 8 | 0 |
| Specialist shock | 3 | 8 | 11 | 5 | 3 |

Table 1. Exact intervention coverage for the constructed eight-obligation example. The resource slots are five-minute service opportunities with qualification and deadlines already established. The comparison distinguishes generic expansion, targeted recovery and a specialist-capacity shock.

![Figure 2](reproduction/R2/capacity_recovery.svg)

Figure 2. Qualified recovery changes the bottleneck. With eight general slots, specialist expansion serves min(6,s)+2 obligations; with four specialist slots, general expansion serves 4+min(2,g). The required eight reviews are reached only by repairing the specialist deficiency. Curves describe the declared unit-review construction.

### 9.4 Cumulative burden and a systemic-risk hypothesis

The third Theme 16 comment connects recurring avoidable burden with lost capacity for independent challenge, recognition of context change and requalification. Its proposed systemic-risk mechanism is a hypothesis, with evaluator dependence, residual indeterminacy, context change and nonlinear exposure as separate factors. The exact graph result identifies one operational link: burden that consumes a binding qualified neighbourhood can reduce feasible intervention coverage.

It does not supply a universal conversion from HID to failure probability. A useful study tests whether a measured burden change alters timely qualified intervention, change detection and recovery under matched conditions. Repeated outputs or reviewers sharing the same basis do not automatically add independent evidence. The prospective-alert article in the publication programme can investigate those population and signal mechanisms while R2 retains the human-capacity and contribution question.

## 10. Reproducible finite reconstruction

The accompanying standard-library implementation checks the formal constructions independently by several finite methods. It compares exhaustive assignment search, augmenting-path matching and the maximum Hall deficiency on every binary 4-by-3 eligibility graph: 4,096 graphs. No sampled graph or fitted parameter enters that comparison.

For three obligations and three slots, it enumerates all 3⁹=19,683 false/true/unknown edge profiles and all 262,144 compatible binary completions across them. The known graph proves coverage for 3,619 profiles; the possible graph excludes full coverage for 4,051; the remaining 12,013 are unresolved by the two-graph certificate. Every completion respects the lower and upper matching values. These counts apply to unrestricted edgewise uncertainty and the fixed unit-review model.

The five constructed recovery profiles in Table 1 are recomputed by matching and subset deficiency. A separate exact-rational check evaluates all sixteen randomized assignments for four artificial units with potential outcomes Y(0)=(0,1,1,0) and Y(1)=(1,1,0,1). The average treatment effect and the mean of estimator (5) both equal 1/4. The example includes a unit harmed by the review condition; the calculation does not assume that contribution must be positive.

Finally, the supplied-witness illustration checks 46,232 combinations of candidate ordering and budget for M≤7. Every oracle-confirmed success fraction equals b/M. The executable source and JSON report state these scopes. They are new finite mathematical reconstructions by the drafting assistant, not a human-subject study, a calibration of human judgment or a production evaluation. The general claims are supported by the analytic arguments.

The v0.2 companion verifier adds 1,536 weighted eligibility graphs, comparing exhaustive assignment with an independently implemented minimum-cost flow; 2,048 activation/cut cases; 27,648 cost-monotonicity comparisons; 221 feasible robustness graphs with 3,536 slot-loss subsets; 5,460 binary causal completions; and 70 prior/budget cases for both oracle endpoints. Its two-group repair has cost curve (0,0,0,1,4), with an equal-valued dual. The new report contains no failed check. These finite reconstructions support the stated models and leave the general proofs visible.

## 11. Empirical study that can strengthen the engineering result

### 11.1 Instrument validation before debt estimation

The 01K source programme requires an initial instrument study: about 300 task episodes, at least three independent assessors, the task protocol, Krippendorff reliability at or above 0.80 and concordance with objective tracers before substantive organisational HID measurement. These are that research programme's gates. Their purpose here is practical: demonstrate that assessors can separate necessary oversight from avoidable compensation consistently enough to interpret a repair.

The study records uncertainty, disagreements and ambiguous episodes instead of forcing every minute into a confident debt score. Human competency and available slots are measured separately from the classification of the work they were doing. Existing legal or safety requirements are held constant in the counterfactual so that eliminating legitimate accountability cannot be counted as recovery.

### 11.2 A prospective architecture-and-contribution experiment

A preregistered study can compare architecture-only removal of ACW with the same repair plus deliberate rebuilding and reservation of qualified capability. Freeze task mix, decision rights, outcome criteria, measurement periods and source access. Record which slots and eligibility edges changed, and test the predicted bottleneck before examining the outcome. This separates a nominal reduction in hours from a usable intervention route.

Before implementation, publish the predicted path from the deficient obligation set through the slots or edges expected to change, charged repair cost and resulting coverage. Preserve a fixed set of required obligations as the denominator. The constructed test pattern predicts six served obligations after generic expansion, seven after one recovered specialist slot and eight after two. An operational study tests its own corresponding graph and scheduler predictions, then separately measures performed examinations, receiving uptake and useful effects. Loss at each link identifies a distinct repair target: qualification, allocation, uptake or causal mechanism.

The contribution comparison then applies the four conditions of §7, using team or shift randomization where queues create interference. Predeclare equivalent-candidate criteria, independent outcome assessment and the treatment of AI-assisted human review. Keep the final evaluators blind to the contribution condition where feasible. Preserve missing data and off-system work rather than treating absence of telemetry as zero burden.

Primary endpoints can include the fraction of required qualified interventions completed before the effect, justified detection of material change, adequate receiver uptake, material violations and sufficient completed outcomes. Secondary endpoints retain review latency, person-minutes by class, readiness cost, candidate-verification cost and the recovery coefficient if its instrument is supported. Safety-sensitive contexts can use bounded synthetic tasks or appropriate historical records before any live intervention.

Falsifiers are concrete. A repair that increases generic free time but leaves the predicted specialist bottleneck unchanged should not restore full coverage under the model. A documented graph witness that repeatedly misses the useful deadline calls its timing or model premises into question. A coherent-review condition that fails to improve declared outcomes against a competent matched route does not establish a positive causal differential. A debt classification with poor assessor agreement prevents a credible organisational debt estimate.

## 12. Related work and scientific position

Learning to defer supplies an explicit predictor–expert routing formulation. Mozannar and Sontag develop a consistent surrogate for learning when to predict or defer from expert-decision data. Alves and colleagues' DeCCaF work explicitly optimizes error cost under human workload limits, while the 2025 OpenL2D framework provides configurable expert and capacity conditions. Capacity-constrained allocation is therefore an established neighbour, and its models and benchmarks can support future comparative evaluation. [^11]

The present contribution concerns the intervention contract around that allocation: what makes an expert–slot edge admissible before the relevant effect, how unresolved eligibility changes the evidence of feasibility, and how an architectural burden intervention changes the cut that constrains delivery. Hall and network-flow results supply exact tools; the application preserves the competence, authority, evidence and timing predicates that give a matched assignment its operational meaning.

Bansal and colleagues distinguish complementary team performance from improvement against humans alone and show that their explanations did not increase the observed complementary gains. Buçinca, Malaya and Gajos find that cognitive-forcing designs can reduce overreliance, with usability and participant differences. These experiments support testing review design and actual outcomes rather than assuming an approval interface or explanation creates an effective contribution. [^12]

Vaccaro, Almaatouq and Malone's preregistered synthesis covers 106 studies and 370 effect sizes, finding substantial heterogeneity in human–AI combination performance. That provides empirical motivation for matched baselines and task-specific conclusions. R2's formal examples explain a capacity mechanism and an evidence problem; the proposed study investigates their relevance to a concrete workflow. [^13]

Causal-effect identification and randomized estimation use established potential-outcome methodology. The statistical distinctiveness–coherence direction and the discovery–verification illustration serve a different role: generating and testing evidence about review content and candidate acquisition. Combining those descriptions with a causal comparison allows contribution to be investigated without treating unusualness, observed agreement or actor identity as substitutes for the outcome of interest.

The engineering result is an executable route from required judgment to qualified allocation, minimum-cost complete repair, performed examination, receiver uptake and scored outcomes. The slot graph gives an assignment, a deficient set, a repair-cost witness and a reserve certificate. Outcome records yield sharp attribution bounds; an identifying comparison then tests the contribution of the delivered process. Classical matching, flow and causal-inference tools make those certificates exact. The architectural contribution is their joint admissibility and recovery contract: the repair preserves the required authority, information, useful timing and outcome while directing effort to the constraint whose change can restore delivery.

## 13. Programme integration and evidence status

The four Theme 16 research comments are treated as the author's independent research lineage. Their source explicitly places experimental measurement of applied human intelligence outside FG-TIDA's current terms of reference. The operational connection to Theme 16 is the sufficiency of the escalation path; lifecycle work in FG-AI4SSC motivates reassessment across rollout, operation, migration and decommissioning. Prior discussion in IEEE P7999 SG2 is contributor context, not institutional adoption. This manuscript reproduces no third-party Urda photograph or IEEE-specific ethics material.

R01 remains the companion on information acquisition frontiers. P1 studies the sufficiency of interfaces; P3 optimizes source acquisition; P4 concerns adaptive certification; and R3/P7 develops prospective warning, selective pre-cutoff acquisition and qualified response. R2 addresses qualified human contribution and capacity recovery. Existing author, collaborator and institutional records remain authoritative for their own contributions; this draft assigns no additional coauthors or affiliations.

This edition establishes formal statements for declared finite and potential-outcome models, constructs exact examples and supplies exhaustive checks. Measuring an organisation's human intelligence, empirical HID, human-effect distributions or real intervention reliability requires the stated instruments and study. The article is a complete working manuscript for review, with those empirical tests specified rather than replaced by fabricated observations.

## 14. Conclusion

Effective human contribution has an engineering structure. The required judgment must have a qualified route to the decision before its useful deadline; the review must leave evidence of what it examined and supplied; and the receiving process must show how that contribution informed action. A causal comparison then asks what difference the specified review process made.

The qualified graph gives exact intervention coverage, sharp reserve against slot losses and the least cost of a complete independently priced repair. Known and possible versions preserve unresolved eligibility and its repair-cost interval. The recovered assignment can then be checked against whole-schedule execution bounds and followed through review and receiving uptake. Sharp causal identified sets and the prospective comparison state what the outcome evidence can establish. Together these results support a concrete design objective: preserve scarce qualified judgment for the decisions that require it, choose a complete repair with a matching cost certificate, and demonstrate the delivered contribution at the receiving decision. When eligible reviews share an effect resource, a joint allocation and reservation certificate establishes simultaneous feasibility before those slots are counted as delivered capacity.

## Appendix A. Notation and model correspondence

D\_t, C\_t and A\_t retain the source meanings of human-intelligence demand, effective capacity and applied human intelligence; G\_t is their compatible-scale momentary shortfall. In the formal scheduling projection, J is the set of unit obligations; S is the set of non-overlapping qualified service slots; E is the established eligibility relation; ν(E) is the maximum served count; def(E) is unserved-count deficiency. E⁻ and E⁺ bound unresolved eligibility. None of ν, def or a local scheduling token replaces a human-intelligence unit or a canonical HID metric.

κ\_m is the minimum charged repair cost for cardinality m in one declared cost unit; it does not replace C\_t or any intelligence scale. σ(E) is a number of slots tolerable as arbitrary losses. ε\_e is a conditional route-execution failure allowance. Their domains remain separate from the task-time ledger and the causal outcome scale.

Δ is the common slot duration; r\_i and d\_i are release and useful effect deadline; b\_i,s is downstream effect delay. Timing bounds use their declared joint conditioning. H\_total, H\_GIC, H\_NEO, H\_ACW, H\_releasable and ρ\_inf retain the component's task-time and recovery meanings. N, Z\_i, e\_i, Y\_i(0), Y\_i(1), τ and τ̂ belong only to the causal study. M and b denote candidate count and query budget in the classical oracle illustration; they do not identify a general cognitive model.

## Appendix B. Reproduction, sources and review agenda

The binary checker enumerates all twelve edge bits for four obligations and three slots. Exhaustive assignment recursion either leaves a task unserved or assigns an unused adjacent slot; an independent augmenting-path routine computes matching; subset enumeration computes deficiency. For tri-state inputs, all nine positions take false/true/unknown, and every binary resolution is checked using cached exact matching values. The estimator and search checks use integer or rational arithmetic.

Primary corpus cut: 4e58ed8f8797ea1a9cfe899614e01a68077bf98a. Theme 16 full-text record blob 9df7253dbbc8cb5535c0dfd3e37f13dc64560d9f; 01K profile blob fe4830b7dbcf70cc8368fef5b5f4b2f70cf62d5f; component specification blob a60ea6991692dd0666203bb99e89b25564628745; verification record blob a7b92744291f58d27e1dee84dccf0f828c33589d. Sections cited describe the exact sources used, rather than a claim that every programme publication was independently revalidated.

Review priorities are: validate the intervention graph against a real bounded scheduler; check qualification and effect-delay evidence; challenge the causal estimand and interference unit; validate the GIC/NEO/ACW instrument; and compare the qualified route with competent alternative architectures. The supplied-witness claim should be assessed only under its stated oracle semantics. The next revision should resolve these by proposition, source and model, while preserving the strong exact results already obtained.

Executable finite reconstruction: [https://drive.google.com/file/d/1U\_PKMNQpWgMbcRX0ghRzKIMMBZBA92YS/view?usp=drivesdk](https://drive.google.com/file/d/1U_PKMNQpWgMbcRX0ghRzKIMMBZBA92YS/view?usp=drivesdk)

Exact results: [https://drive.google.com/file/d/1qPYCx-Itzi608LowDtqCg8yCtzlVfHcl/view?usp=drivesdk](https://drive.google.com/file/d/1qPYCx-Itzi608LowDtqCg8yCtzlVfHcl/view?usp=drivesdk)

Editable figure sources and plotting code: https://drive.google.com/drive/folders/19PYL3SwEG2Y4RQwHmal2ZBCCuZVaf927

Public reproduction: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/REPRODUCTION.md](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/REPRODUCTION.md)

Strengthening verifier: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R2/verify\_r2\_strengthening.py](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R2/verify_r2_strengthening.py)

Exact strengthening report: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R2/r2\_strengthening\_report.json](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/R2/r2_strengthening_report.json)

Five-perspective review and applied before/after record: [https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/R2\_VNext.md](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/R2_VNext.md)

Original manuscript: QEA-C-R2-ARTICLE01, QEA-T066. Previous strengthened edition v0.2: QEA-C-R2-STRENGTH02, QEA-T070. Current v0.3: QEA-C-CORPUS-P6-03, QEA-T074, AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206, SYNC-20261206-QEA-CORPUS-STRENGTH. Human author and sponsor: Iván Abril Palma. Exact predecessor v0.2: https://docs.google.com/document/d/1T6HNSoHVXts6cpjEJXpMdnswDgjZIAbpOUPJanSDp5A/edit . The joint-resource extension has an explicit proof and finite reconstruction; all previous figures, table, source notes and results remain. Applied pairs are recorded in the existing R2\_VNext.

[^1]: Gagan Bansal et al., “Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance,” CHI (2021), [https://doi.org/10.1145/3411764.3445717](https://doi.org/10.1145/3411764.3445717); Hussein Mozannar and David Sontag, “Consistent Estimators for Learning to Defer to an Expert,” PMLR 119 (2020):7076–7087, [https://proceedings.mlr.press/v119/mozannar20b.html](https://proceedings.mlr.press/v119/mozannar20b.html). The author/publisher records and relevant abstracts were read; their study results are not imported as calibration of this model.

[^2]: Iván Abril Palma, four Theme 16 research comments, December 5, 2026, full-text reception at commit 4e58ed8f8797ea1a9cfe899614e01a68077bf98a: [https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/submissions/itu-fg-tida/2026-theme-contributions/human-intelligence-gap-and-debt/README.md](https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/submissions/itu-fg-tida/2026-theme-contributions/human-intelligence-gap-and-debt/README.md). Source comments 7435737964,7435846915,7436894462 and7436907725 retain their publication/edit timestamps and scope.

[^3]: Iván Abril Palma, “Annex 01K — Human Capacity / Human Intelligence Debt,” §§3–7,11–16, source cut 4e58ed8f8797ea1a9cfe899614e01a68077bf98a, [https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/research/ecosystem-awareness/baseline/01K\_HUMAN\_INTELLIGENCE\_CAPACITY\_ESCALATION\_AND\_DEBT\_PROFILE\_v0.1.md](https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/research/ecosystem-awareness/baseline/01K_HUMAN_INTELLIGENCE_CAPACITY_ESCALATION_AND_DEBT_PROFILE_v0.1.md). This manuscript uses the source's task-time and measurement distinctions.

[^4]: Iván Abril Palma, “01K-A01 — Human Capacity / Human Intelligence Debt Reusable Component Specification,” §§2B–2C,3–7A, source cut 4e58ed8f8797ea1a9cfe899614e01a68077bf98a, [https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/research/ecosystem-awareness/baseline/01K\_A01\_HUMAN\_CAPACITY\_HID\_COMPONENT\_SPEC\_v0.1.md](https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md). Eligibility, proof classes, scheduling limits and receiver ownership are preserved; the unit-slot theorem is this article's explicit specialization.

[^5]: Tegrity.AI, [Cuatro mecanismos para aumentar el poder explicativo y reutilizable del corpus](https://github.com/dakleyer/structural-awareness-contributions/blob/1a26d862b48616a803c577e184132a5714b43fbc/research/ecosystem-awareness/baseline/01I-artifacts/acc-auxiliary-model-v0.1/review/incremental-audit-2026-10-26/GENERATIVE_DEVELOPMENT_2026-10-28.md), DG3, PR58 head 1a26d862b48616a803c577e184132a5714b43fbc (open at the source cut); [MSCA Ecosystem Composition & Control](https://github.com/dakleyer/structural-awareness-contributions/blob/cc5a1d4c75aec064891fbdb0b42b2b93c4bea986/standards/minimum-sufficient-control/03_MSCA_ECOSYSTEM_COMPOSITION_AND_CONTROL.md), §8. The joint-resource formulation and weak-dual proof in this edition are reconstructed from those contracts. Exact reconstruction: [corpus-to-articles verification programme](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/corpus-to-articles/verify_additions.py).

[^6]: Philip Hall, “On Representatives of Subsets,” Journal of the London Mathematical Society s1-10, no.1 (1935):26–30, [https://doi.org/10.1112/jlms/s1-10.37.26](https://doi.org/10.1112/jlms/s1-10.37.26); original paper scan, [https://deltadbu.github.io/UCAS\_algorithm\_course/Lectures/Hall1935.pdf](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Hall1935.pdf), Theorem 1. Equation (2) is a deficiency application of the classical result, with proof supplied in the text.

[^7]: L. R. Ford, Jr., and D. R. Fulkerson, “Maximal Flow Through a Network,” Canadian Journal of Mathematics 8 (1956):399–404, [https://doi.org/10.4153/CJM-1956-045-5](https://doi.org/10.4153/CJM-1956-045-5); original paper, [https://www.cs.yale.edu/homes/lans/readings/routing/ford-max\_flow-1956.pdf](https://www.cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf), §1. The source supplies the classical flow–cut method.

[^8]: Charles F. Manski, “Nonparametric Bounds on Treatment Effects,” American Economic Review 80, no. 2 (May 1990): 319–323. [https://ipcid.org/evaluation/outros\_temas/Manski%20-%20Nonparametric%20Bounds.pdf](https://ipcid.org/evaluation/outros_temas/Manski%20-%20Nonparametric%20Bounds.pdf)

[^9]: Donald B. Rubin, “Estimating Causal Effects of Treatments in Randomized and Nonrandomized Studies,” Journal of Educational Psychology 66, no. 5 (1974):688–701, [https://doi.org/10.1037/h0037350](https://doi.org/10.1037/h0037350); Harvard repository record [https://dash.harvard.edu/entities/publication/73120378-82c0-6bd4-e053-0100007fdf3b](https://dash.harvard.edu/entities/publication/73120378-82c0-6bd4-e053-0100007fdf3b). The potential-outcome distinction is classical; the finite estimator proof is stated here.

[^10]: L. R. Ford Jr. and D. R. Fulkerson, “A Primal–Dual Algorithm for the Capacitated Hitchcock Problem,” Naval Research Logistics Quarterly 4, no. 1 (1957): 47–54, [https://doi.org/10.1002/nav.3800040109](https://doi.org/10.1002/nav.3800040109) . Original RAND research memorandum RM-1798 (1956): [https://www.rand.org/pubs/research\_memoranda/RM1798.html](https://www.rand.org/pubs/research_memoranda/RM1798.html) .

[^11]: Jean V. Alves et al., “Cost-Sensitive Learning to Defer to Multiple Experts with Workload Constraints,” Transactions on Machine Learning Research (July 2024), [https://openreview.net/forum?id=TAvGZm2Rqb](https://openreview.net/forum?id=TAvGZm2Rqb) ; authors' published PDF: [https://research.feedzai.com/oshuzuxa/2024/08/Alves\_Cost\_Sensitive\_Learning\_TMLR\_2024.pdf](https://research.feedzai.com/oshuzuxa/2024/08/Alves_Cost_Sensitive_Learning_TMLR_2024.pdf) . Jean V. Alves et al., “A benchmarking framework and dataset for learning to defer in human-AI decision-making,” Scientific Data 12, 506 (April 23, 2025), [https://doi.org/10.1038/s41597-025-04664-y](https://doi.org/10.1038/s41597-025-04664-y) . The expert predictions in those benchmarks are synthetic.

[^12]: Gagan Bansal et al., “Does the Whole Exceed its Parts?” CHI 2021, [https://www.microsoft.com/en-us/research/publication/does-the-whole-exceed-its-parts-the-effect-of-ai-explanations-on-complementary-team-performance/](https://www.microsoft.com/en-us/research/publication/does-the-whole-exceed-its-parts-the-effect-of-ai-explanations-on-complementary-team-performance/); Zana Buçinca,Maja Barbara Malaya,and Krzysztof Z. Gajos, “To Trust or to Think,” Proceedings of the ACM on Human-Computer Interaction 5, CSCW1, 188 (2021), [https://doi.org/10.1145/3449287](https://doi.org/10.1145/3449287). These are experimental neighbours for complementary performance and review design.

[^13]: Michelle Vaccaro, Abdullah Almaatouq, and Thomas W. Malone, “When combinations of humans and AI are useful: A systematic review and meta-analysis,” Nature Human Behaviour 8 (2024):2293–2303, [https://doi.org/10.1038/s41562-024-02024-1](https://doi.org/10.1038/s41562-024-02024-1). Preregistered synthesis: 106 studies, 370 effect sizes; publisher abstract and methodological description were examined. Its findings motivate comparison design rather than establish results for this workflow.
