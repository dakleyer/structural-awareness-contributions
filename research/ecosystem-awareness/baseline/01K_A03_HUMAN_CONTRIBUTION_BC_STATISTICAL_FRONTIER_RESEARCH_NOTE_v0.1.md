# Human contribution, statistical search and the B–C frontier

**01K-A03 · v0.1 · 5 December 2026.** A bounded mathematical bridge and proposed measurement profile. Author: Iván Abril Palma, IMSV / Tegrity.AI. Formalization and source review assisted by OpenAI Codex. The statements proved below hold in their stated models; no empirical human-exclusivity result is claimed.

**Reading route:** [01K — Human Capacity / HID](./01K_HUMAN_INTELLIGENCE_CAPACITY_ESCALATION_AND_DEBT_PROFILE_v0.1.md) → this note → [00M §1 — A/B/C/D](./00M_ABCD_AND_MATHEMATICAL_PLAUSIBILITY_v0.8_RESEARCH_NOTE.md#abcd-canonical). [Public deck and visual summaries](../../../submissions/itu-fg-tida/2026-theme-contributions/human-intelligence-gap-and-debt/README.md).

## 1. The claim to formalize

An indispensable input may be expensive or inaccessible to discover while being inexpensive to assess once supplied. If a system depends on that input but cannot obtain or effectively assess it, the dependence remains unresolved. A context change that makes the missing distinction decisive exposes a structural failure.

The human-contribution programme asks whether people supply valuable, coherent distinctions outside the productive reach of a declared machine process. Statistical atypicality is one possible observable of that contribution. The production boundary, evaluation boundary, coherence and decision relevance must be represented separately to make the argument mathematical.

This note connects two existing public contributions: the [applied-human-intelligence measurement comment](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435737964) and the [Gap/Debt visual-model comment](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435846915). Both were published on 5 December 2026. The additional assessment/discovery argument developed here is separate from those original comments.

## 2. Objects and definitions

Fix a decision question, operating context, legitimate information access, machine process and resource budget.

- **Machine productive reach** is the set of inputs that this declared process can produce under those conditions. This is not a claim about all conceivable machines.
- **Effective evaluation** is the ability to assess the relevant property of a supplied input within the available method, information, authority and response window. Producing an input and evaluating it are different operations.
- **Coherence** means consistency with the specified evidence and constraints. **Decision relevance** means that the distinction can change the required decision or a declared outcome criterion. **Necessity** means that the required decision cannot be secured without it or an adequate substitute. Coherence alone does not establish either relevance or necessity.
- **Human intelligence, in this model**, denotes an attributable human contribution supplying a valuable contextual distinction outside the productive reach of the declared machine process. This is the programme's operational definition, not an inference of human authorship from an unusual output.
- **Statistical distinctiveness** is relative to a frozen reference generator, representation, task and information state. It is not the probability that a claim is true.

The question is not whether every possible output can be listed. It is whether a particular required distinction is available, assessable and usable by the process making this decision.

## 3. Exact search law: assessing a candidate does not require discovering it

Let a specified search procedure independently draw candidates. Let the probability that one draw satisfies a fixed, externally assessed relevance-and-coherence rule be q, with 0 < q ≤ 1. After N draws:

$$
P(\text{no acceptable candidate in }N\text{ draws})=(1-q)^N.
$$

The expected number of draws to the first acceptable candidate is 1/q. If each draw costs c_s and assessment costs c_v, expected search-and-assessment cost is (c_s+c_v)/q, ignoring other overhead. Once a candidate has been supplied, assessing that candidate costs c_v. Thus the cost ratio is (c_s+c_v)/(q c_v) when c_v>0.

These identities give an exact discovery/assessment asymmetry in this sampling model. They do not require enumeration of all candidates. For example, an assumed success rate q=10^-6 entails one million expected draws; it does not entail that assessing one supplied candidate requires one million comparisons. This is an analytical illustration, not a measured human or AI result.

Here q is the success probability of the whole search procedure under the declared acceptance rule. It is **not** the token likelihood of one answer or the probability mass of an arbitrarily chosen rare sentence. Adaptive, guided, correlated or tool-assisted search requires its own success model. A low nonzero probability is not zero reachability; if the search policy gives every acceptable candidate zero support, that search cannot find one.

## 4. Exact dependence result: the missing input and context-induced failure

Let w be an admissible world/context state, r(w) the record available to a decision process, and d*(w) its required decision. Suppose there are two admissible states w0 and w1 such that

$$
r(w_0)=r(w_1),\qquad d^*(w_0)\ne d^*(w_1).
$$

**Proposition.** No deterministic rule g(r) can deliver the required decision in both states.

**Proof.** Equal records give g the same argument, so it returns the same decision. The two required decisions differ. Therefore its answer is wrong in at least one state. ∎

Randomization does not create the missing information. For two mutually exclusive required answers and identical observable records, the success probabilities in the two states sum to at most one; at least one is at most one half.

If w0 is the operating state in which the current rule is correct, and a context change leads to w1 without changing its available record, the same deterministic decision is now wrong. Any local control that observes only that unchanged record can continue reporting the same result. This is the bounded UC21 failure construction.

An additional input e is valuable here if it distinguishes the states in the way needed for the decision. A human may supply e, but the proof concerns information dependence, regardless of who supplies an adequate substitute. If the affected process has no effective route to assess the relevant effect, the residual is D **for that process and question**.

This proves a precise failure exposure. It does not assign a probability to the context transition, quantify expected loss, or establish that a merely coherent input is indispensable. Those would require additional objects and evidence.

## 5. Where the statistical boundary meets B–C

00M defines B as established grounds, limits and characterized reserve; C as a grounded but still uncharacterized route of exploration; D as material influence beyond effective evaluation. These definitions are retained.

A **statistical profile of the B–C frontier** can be investigated when a process has a characterized reference distribution and there is a grounded route toward relevant distinctions that its normal search rarely reaches, but whose discovery or assessment framework is not yet characterized. Human contribution may help formulate the question, supply evidence or propose a candidate that allows that frontier to be evaluated.

Statistical atypicality does not itself assign a letter:

- A rare but already assessable candidate or known additional measurement can belong to B.
- A relevant avenue without a defensible evaluation frame can be C even when the words used to describe it are common.
- A material influence with an effective evaluation barrier is D for the affected process; a low generation frequency alone does not establish that barrier.
- An input not representable by the reference model has no established likelihood under that representation. “Undefined” must not be reported as “very unlikely.”

There are therefore two useful movements: discovery can bring an avenue in C into characterized B; and a supplied distinction can make a previously inaccessible effect evaluable. The classification is reassessed for the recipient and its current capabilities. A human producer can deliver A while the recipient still lacks a sufficient basis to use it.

If a machine can assess a supplied candidate, its failure to generate that candidate does not establish inability to process it. Conversely, producing fluent text does not establish that its real-world implications are evaluable.

## 6. Bounded measurement proposal

The existing public comment proposes applied human intelligence approximately as statistical distinctiveness multiplied by coherence. This note preserves that formula as an initial orientation. Until the scales and construct validity are established, retain separate observations rather than treating the product as a calibrated quantity.

For one task episode:

1. Freeze the task, context, reference generator/version, sampling and search policy, information access, resource budget and acceptance criteria before inspecting contributions.
2. Preserve the baseline output and the attributable review trace: alternatives explored, evidence obtained or challenged, distinctions recovered, and the decision they supported. New evidence must be recorded; do not withhold it from a comparison arm and call the difference superior reasoning.
3. Assess **semantic distinctiveness**, not merely rare wording or total string likelihood. Use a declared representation, length controls and a reference sample or a justified likelihood method. If probabilities are unavailable or inadequately calibrated, report a comparative score or UNKNOWN, not a manufactured probability.
4. Assess coherence, relevance, necessary constraints and observable decision effects against independent criteria. A judge without the needed evidence may return unresolved.
5. Compare time and full cost to discover a qualifying contribution with time and cost to assess a supplied contribution. This tests the proposed asymmetry without searching the entire universe.

Controls must include ordinary correct review, unusual but incoherent material, coherent but irrelevant material, an AI-generated unusual valid contribution, and an independently evidenced human confirmation of an unchanged final answer. These prevent rarity from masquerading as value, machine output from being relabelled human, or necessary routine oversight from becoming “debt.”

Human provenance, applied contribution, quality, necessity and effect are distinct observations. Neither a high score nor a signed approval establishes all five.

## 7. Link to Human Intelligence Debt, awareness and fragility

Once an indispensable contribution is established, failure to deliver it leaves the required distinction absent. If the cause is avoidable architectural burden, it is a candidate contributor to the cumulative debt investigated by 01K. The public deck distinguishes momentary Gap from cumulative, avoidable architecture-attributable Debt. This note introduces no replacement HID metric, no sum over incompatible decision scales, and no new A01 runtime gate.

The resulting structural chain is:

**required distinction → unavailable or unevaluable input → unresolved dependence → context makes the distinction decisive → inadequately informed decision and failure exposure.**

Statistical search cost explains one way that productive unavailability can arise. The indistinguishability proposition explains why downstream processing cannot compensate for information it does not possess. They are separate arguments.

Awareness can help reveal which perspective or input is missing and direct legitimate exploration or reassessment. Whether the EA mechanism supplies this help at acceptable cost remains a question for comparison. Agreement among agents is not evidence that the missing distinction has been recovered.

## 8. Scientific anchors and review record

The existing 00M semantics and 01K research profile govern this note's corpus interfaces. Source snapshot: `be0eb7889bc7dfce1aec69600ac0f95b681cad4f`. 01K-A03 is additive and outside the controlled/frozen EA baseline and A01 component contract.

Two primary research neighbours support limited comparisons. Cobbe et al., *Training Verifiers to Solve Math Word Problems* (2021), https://arxiv.org/abs/2110.14168, studies verification and candidate selection in a bounded mathematical task; it is not a human-intelligence metric. Holtzman et al., *The Curious Case of Neural Text Degeneration* (2020), https://arxiv.org/abs/1904.09751, shows that decoding choices affect diversity and coherence; it does not support a universal claim that machines can only generate high-density outputs.

These neighbours neither prove the B–C mapping nor validate the proposed human-contribution instrument. The elementary propositions above are proved here within their stated models; no novelty is claimed for geometric waiting times or indistinguishability.

**Self-review by OpenAI Codex, 5 December 2026:** logical pass distinguishes production, evaluation and necessity and supplies counterexamples to equating rarity with D; evidence pass separates the two published comments, source definitions, proved statements and measurement proposal; editorial pass keeps this as one bounded bridge with return links; readability pass is a simulated reader check by the same assistant, not independent review. Pending work is instrument validation, empirical discovery/assessment comparison and review of the proposed statistical profile. No controlled definition, public comment, slide or institutional status is amended.
