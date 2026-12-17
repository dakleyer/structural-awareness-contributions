# Human Intelligence Lab | When common sense is a logical outlier

**UC20 · Independent research draft v0.1 · 16 December 2026**  
Research direction and original examples by Iván Abril Palma, IMSV / Tegrity.AI. Formalisation, drafting and executable checks assisted by OpenAI Codex.

A supervisor receives two bookings. Both operators have checked their own schedules. Both are ready to dispatch. The supervisor asks one question.

> Are these two bookings using the same physical capacity right now?

If the answer is yes, hold one truck. If the answer is no, let the convoy go. Either way, the question can be the most valuable contribution in the room. We expect a supervisor to exercise ordinary judgment under a deadline. Asking them to solve a Millennium Prize Problem would test something else.

**Can a distinction be common sense to a qualified supervisor and a rare discovery for a machine that can readily check it once supplied?** We call a rare, coherent and decision-relevant distinction a *diamond* relative to a specified search process. Its words can be quite ordinary. A positive finding can support a decision to leave everything as it is.

The result below is exact for the information a check reveals. The proposed link to everyday human judgment is testable on matched cases. The hardest part of monitoring is what happens when nobody raises a flag.

[The Human Side of AI · three checks and five figures](THE_HUMAN_SIDE_OF_AI.md) · [Field protocol and live observations](PROTOCOL.md) · [Executable checks](check.py) · [Research record and sources](#research-record)

## 1. What is the human contribution?

[The original UC20 exchange](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-5900227163) provides a case about itself. An AI proposed a test for UC4. Iván asked how to assess the contribution of the human and the AI to the very reply being drafted. The AI wrote the reply. Who supplied the question that changed the test? Would the AI have found it unaided?

The first question concerns provenance. The second needs a comparison. The same distinction appears in [Carmen Vargas Carrera's *Five Voices, Two Names*](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-7751254913). A name on a connection can match one speaker turn and misidentify the next. A reviewer who asks for turn-specific evidence may have to correct one name and justify retaining another. Counting edits would miss half the job.

The scientific object is **the distinction a decision needed**. A question identifies what to check. A source supplies evidence. An authorised person or process decides what follows. Record who contributed each step. A system can learn the question and reuse it long after the original discovery.

## 2. A partial isomorphism that can be proved

Start with a single escalation window. Hold the initial record, task, deadline, mandate and means of access fixed. Let $W$ be a finite set of situations that look identical at the start. Fix the required judgment $d(w)$ in each situation before seeing anyone's answer. It can prescribe a justified deferral.

A feasible check $q$ returns an observable signal $s_q(w)$ in time. Specify the check and its sources without using the hidden answer. For now the observations are deterministic. Represent unavailability explicitly if it is part of the task. Two phrasings count as one **logical distinction** when they induce the same partition $P_q$ of $W$ by equal answers. Keep provenance and costs alongside that partition.

On the operational side, record the pairs of situations the supervisor can tell apart using the check. For a partition $P$ let

$$
\Phi(P)=\{\{u,v\}\subseteq W \mid u\ne v,\ [u]_P\ne[v]_P\}.
$$

Obtain these pairs from the authorised evidence and its timing in the case. Merely labelling two scenarios differently gives the supervisor no information.

**Proposition 1.** Order logical partitions from coarser to finer. Order operational pair sets by inclusion. On the fragment with faithful evidence, these two representations are isomorphic. Combining compatible checks corresponds to taking the union of their pair sets. A check permits a correct decision rule in every situation exactly when

$$
\Phi(P_d)\subseteq\Phi(P_q).
$$

Here $P_d$ groups situations requiring the same judgment. Faithful evidence means two situations yield distinguishable operational records exactly when their check answers differ. Restrict both sides to checks actually feasible for this role. A combination must itself fit the mandate and deadline.

**Proof.** From an operational set $E$, put $u$ and $v$ in one block if they coincide or their pair is absent from $E$. This recovers the logical partition uniquely when non-separation is an equivalence relation. Conversely, every set with that property is recovered from its blocks. Refinement preserves every old separation, and preserving every separation implies refinement. A tuple of answers differs if at least one component differs, giving the union rule.

If a required pair remains indistinguishable, a rule on the observed answer has to return the same decision for both situations and fails in at least one. Conversely, if all required pairs are separated, each observed block has a single required judgment. Assign that judgment to the block. This constructs the rule. ∎

This last step is the bridge to escalation. Look for an affordable check, or a set of checks, that covers every pair requiring different treatment. An inclusion-minimal set loses coverage when any check is removed. Several different sets can suffice. A question can matter without being uniquely necessary.

### Three ways to try to break the map

| Starting record | Missing distinction | Two judgments when the source is conclusive | What breaks the transfer |
|---|---|---|---|
| A transcript labels a turn L | Who spoke at that instant? | Retain L or correct the attribution | Both sources inherit the same label. The identity can remain open. |
| Two local dispatch plans are green | Do the bookings draw on the same access at this time? | Release or hold one truck | An expired mapping cannot establish the present relation. |
| Individual adjustments are authorised | Does the mandate cover the group action? | Permit or hold the group action | The action log alone cannot show whether the larger finding was preserved. |

For each row, reduce the case to two hidden states, the initial view and a reliable query returning before cutoff. Before the query the warranted verdict is open. Afterwards it follows the answer. Mapping the two states, the observation step and the three verdicts in both directions gives **36 verdict checks**. This compares the information and judgment only. Transporting costs, legal authority, transitions or a full system would require further separate tests.

The inverse fails if we keep only whether a final action changed. Even keeping all pairs that require different decisions can lose information. With required decisions $(0,0,1)$, a check that separates the third state from the other two and a check that distinguishes all three are both sufficient. Only the latter separates the first two states. A screen showing just the action cannot reconstruct the check, much less the actor.

## 3. What turns the distinction into a diamond?

Use the map above to compare meanings across traces. For case $i$, fix a qualifying family of checks by the distinctions they recover, the sources that can justify them and the time and authority available. Accept functionally sufficient substitutes in a second, broader analysis. Count an unaided hit only if the route proposes the check before a hint and justifies the resulting judgment. Also log proposal alone, so that missing access can be diagnosed.

For each matched case family, estimate three probabilities using the same eligible population and predeclared tests.

| Event | What counts |
|---|---|
| $H$ | A qualified supervisor finds and applies a qualifying check unaided within an ordinary shift's constraints. |
| $M$ | The frozen machine route does so unaided with comparable evidence and a declared budget. |
| $V$ | Given the nominated check in a fresh session, the machine verifies its evidential basis and rejects a plausible false lead. |

The supplied check in $V$ is fixed independently for **every** eligible case, including those where humans fail to discover it. Sampling only the successful human cases would change the denominator.

Call the rates $h,m,v$. Define *ordinary* for this role independently of machine rarity, through a task analysis and unaided performance of other qualified supervisors on unseen cases. Define *rare* against the frozen machine route. To call a question rare, measure how often an equivalent question is proposed unaided, even if the answer later fails. A low completion rate alone could mean the question is obvious but the evidence is missing. Choose cutoffs and uncertainty rules before testing. An exact common-sense check may be frequent for both. A rare insight may require a specialist. **The overlap is the hypothesis.**

A direct test uses a library of independently qualified, decision-relevant distinctions. For each, estimate the supervisor's unaided success rate, the machine's unaided **proposal** rate and the machine's supplied verification rate. Require the first and third lower confidence bounds to exceed the prespecified ordinary and verification thresholds and the second upper bound to fall below the rarity threshold. Leave borderline classes open. Compare against held-out routine checks, rare irrelevant questions and difficult specialist checks. Report how many eligible classes qualify and their frequency in ordinary work. The next bound describes episodes within a fixed class, a different denominator.

**Proposition 2.** On this common population the probability of an ordinary human success, an unaided machine miss and successful machine verification satisfies

$$
\max(0,h-m+v-1)\ \leq\Pr(H\cap M^c\cap V)\ \leq\min(h,1-m,v).
$$

**Proof.** The complement is the union of human failure, machine discovery and verification failure. Its probability is at most the sum of those three probabilities. The intersection is contained in each of its events. ∎

For illustration, $h=0.8$, $m=0.1$ and $v=0.9$ force an overlap between **60% and 80%**, even with dependent errors. The code constructs both endpoints. These are hypothetical rates. With matched triplets, count the joint event directly. With separately estimated marginals, propagate simultaneous uncertainty through the bounds. A single unaided miss supplies no estimate of rarity.

**What a probabilistic isomorphism would require.** The structural map transports any given distribution on distinctions to one on pair sets. An independently observed operational law agrees with that transport exactly when every corresponding class has the same mass, including abstentions. In the finite case, agreement on singletons implies agreement on every event by summation. Test each route's transfer across cases on held-out data. Human and machine discovery frequencies can differ on the same logical structure. Indeed, the proposed advantage depends on that difference. A shared structure does not prove equal probabilities.

## 4. Why silence is harder to measure

If a supervisor supplies a distinction, we can often check its basis right away. When neither the supervisor nor the machine reports an exception, what will certify that there was none?

**Proposition 3.** Even perfect verification of every alert does not, in general, identify how many exceptions were missed.

| Hypothetical population of 100 windows | Verified alerts | Silent windows | Actual exceptions inside silence | Detection rate |
|---|---:|---:|---:|---:|
| A | 10 | 90 | 0 | 10/10 |
| B | 10 | 90 | 40 | 10/50 |

**Proof.** The observable records agree if silent windows have no independent labels. The detection rates differ. Any function of the available records must give the same answer in both populations. More generally, with $a>0$ confirmed true alerts, $u$ unverified quiet windows and no other cases, the feasible rates are $a/(a+k)$ for integers $0\leq k\leq u$. Every such value is attained by placing the corresponding number of exceptions among the quiet windows. With no alerts, zero missed exceptions and many missed exceptions are observationally compatible. If there are no actual exceptions, sensitivity has no denominator. ∎

A documented confirmation can resolve a particular window. For the rest, randomly audit a representative sample against a genuinely independent source. With $n>0$ equally likely sampled windows from $u$ silent ones, $u$ times the sample missed fraction estimates the number missed without bias. Each window has inclusion probability $n/u$, so its expected weighted contribution is its true indicator. The ratio obtained by plugging that estimate into sensitivity need not be unbiased. Report uncertainty, coverage and unresolved audits. A second reader limited to the same incomplete source may be unable to resolve the question.

This gives the Lab two complementary instruments. **Capture verified discoveries and confirmations as work happens. Study silent windows independently.** Neither requires misleading the supervisor.

## 5. How to challenge the result

Run `python3 check.py` from this directory. The script enumerates all 75 partitions on labelled sets of one to five elements, all 2,959 same-size ordered pairs of partitions and 1,954 partition / binary-judgment combinations. It independently constructs decision tables, tries every candidate separation graph at these sizes and tests combinations of checks. It also reproduces the probability example, the silent-window counterexample, the clock and dispatch controls and a small passive register. These are mathematical and synthetic checks. [The field study](PROTOCOL.md) remains open.

The practical claim weakens if a competent automatic route discovers and verifies the distinction just as reliably at comparable full cost. The common-sense interpretation fails if only specialists can discover it. The transfer fails where the purported evidence does not separate the corresponding situations, even if the labels match.

## Research record

The working route starts at [the manifest](../../CANONICAL_CORPUS_MANIFEST.md) and [00M v0.8 §1](../../00M_ABCD_AND_MATHEMATICAL_PLAUSIBILITY_v0.8_RESEARCH_NOTE.md#abcd-canonical). [01K v0.2](../../01K_HUMAN_INTELLIGENCE_CAPACITY_ESCALATION_AND_DEBT_PROFILE_v0.1.md) retains v0.1 in its filename. [01K-A01 §6](../../01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) covers the time ledger. [01K-A02](../../01K_A02_HID_SECOND_ORDER_ECONOMIC_ACCELERATION_RESEARCH_NOTE_v0.1.md) asks how avoidable work can grow. [01K-A03 v0.1](https://github.com/dakleyer/structural-awareness-contributions/blob/8617f0ed29ffe19eb57fb349b9812d928900972f/research/ecosystem-awareness/baseline/01K_A03_HUMAN_CONTRIBUTION_BC_STATISTICAL_FRONTIER_RESEARCH_NOTE_v0.1.md) is a separate [draft in PR 108](https://github.com/dakleyer/structural-awareness-contributions/pull/108).

[P6-R2 v0.14](../../../../structural-awareness/publications/readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf) ([searchable text, §§6–8](../../../../structural-awareness/publications/P6-R2_Effective_Human_Contribution_v0.14.md)) supplies the contribution record, counterfactual and search comparison. [R01 and human escalation](../../reductions/00G-R01/extensions/HUMAN_ESCALATION_WHISPERING.md) and [R01–S4](../../00H-extensions/UC21-S4-R01-01/README.md) motivate the restricted transfer. Base revision [3172e6fb](https://github.com/dakleyer/structural-awareness-contributions/commit/3172e6fb403f4a6deb8d74df1814320ebe60806e).

This is a proposal from IMSV / Tegrity.AI. The UC20 and Theme 16 discussions identify the questions and evidence constraints. The mathematical formulation, hypothetical rates and experiments here belong to the Lab. The controlled corpus and institutional records remain unchanged.
