# Can we recognise a good question while the work is happening?

[Human Intelligence Lab · UC20 · v0.1](README.md) | Proposed protocol, 16 December 2026

**Start with the decision.** Two trucks are waiting at an entrance that admits five per interval. One operator plans three arrivals. A second operator also plans three. The first operator's screen is green. The answer depends on which entrance the other operator is using now.

> “I checked the current booking links. They're using a different entrance. Two waiting and three arriving fill the five places. If we were sharing the entrance, I'd hold one truck.”

The convoy leaves. A second log says only “Go ahead.” The same thing happens. The first log provides a basis to examine. The second leaves the review open. In either case the claim about what happened at the gate requires a separate observation.

## 1. Capture the contribution without planting a mistake

Tell participants what is recorded and why. Use observations already produced in the work, with authorised sources, role identifiers and a retention limit. Let reviewers correct a misattributed record. The unit is a required judgment in a specific process window. A personal performance target for finding diamonds would reward false alarms.

| When | Record | What can be established then |
|---|---|---|
| Before escalation | Decision, role, authority, required check, trigger, initial plan, cutoff and alternative action | What had to be known, by whom and by when |
| At the first question | Version of the original record, time, proposed distinction, origin and any prior hints | Who supplied the question, if the trace supports attribution |
| At the check | Source, validity interval, scope examined, alternative tested and any reliance on inherited claims | Which premise is supported, contradicted or still open |
| At the judgment | Keep, change, hold or defer, with reason and what evidence would reverse it | Whether a justified judgment was supplied in time |
| At handoff | Retained distinction, receiving decision, mandate, dissent, unresolved remainder, owner and reopening condition | What the next decision may rely on |
| After action | Execution log and independently observed effect, with separate timestamps | What was implemented and what followed |

A practical **common-sense check** watches for the relation tying the question to the decision. It can reuse patterns such as “same label, same person?”, “two sources, independent origins?” and “two bookings, same capacity?”. Each pattern names the source to consult, the scope and expiry of the answer and what would change the decision. Preserve the first discovery. Once the system proposes the question, subsequent human verification and any further discovery receive separate credit. Recalibrate the unaided reference when the system learns the pattern.

[check.py](check.py) includes an illustrative passive register, `record`. It consumes evidence labels supplied by the process. It cannot infer unrecorded thought. Run it at each event and keep each dated result. No outcome is fed back into a previous observation.

- **Confirmed change or confirmation.** A verified, timely check supports the judgment. The action may stay the same.
- **Supported deferral.** The source remains inconclusive and the reviewer correctly identifies what is missing. A handoff decision can be justified while the underlying claim remains open.
- **Contradicted, late or undetermined.** Preserve the actual reason. Record an omission only if a sufficiently complete independent record establishes that the required review did not occur.
- **Candidate diamond.** A spontaneous distinction can be flagged at once. Confirm its status only when the evidence, material contrast and prior estimate of rarity support it. If the class is new, leave rarity open until replay. Record a human discovery only when the original question can be attributed. Keep receipt, adoption, execution, impact and comparative value separate.

For an ongoing sample, report verified first discoveries per eligible window, distinct discoveries versus repeated use, timely confirmations, false alarms, errors introduced, delay and unassessed windows. Stratify by role, exposure, task mix, model and regime. Always show denominators and missing evidence. A steadily declining count may mean a successful automation, a quieter workload or declining coverage. Audit those possibilities separately.

## 2. The evidence standard from UC20 and Theme 16

[Olena Pavlenko's UC20 comparison](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-5920227441) asks whether a small intervention survives into a decision with an observable consequence. An equally short wording change gives a control. [Nelson Trasatti's three branches](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-5936678450) start from the same draft, evidence, authority and history.

[Olena's reply on *Five Voices*](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-7752113917) separates what the reviewer examined from what the reviewer inherited. Verifying one attribution conveys no permission for reuse. In [her T28 reply](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-7752047612), a newly discovered shared source can put independence in doubt. Preserve both reviews and the point of disagreement. The designated decision owner or a specialist with the relevant mandate should confirm the scope of any further check. If authority is unclear, record that uncertainty. [Nelson's follow-up](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-7773380470) leaves that allocation to be agreed for the case.

[Olena on applied judgment](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7498294389) identifies the review trace needed to assess it. [Her CR-6 example](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7751295648) gives a direct challenge. One vehicle arrives. Did the operator stop a duplicate or did the carrier reject it automatically? Ask a second reviewer to reconstruct the finding, its source, what remains unknown and what would resolve it. Then assess correctness separately. Where evidence changes, reopen the affected claim and retain the original dated record.

## 3. Test the human contribution and the question separately

1. **Agree on the task first.** People doing and affected by the work define the ordinary remit, serious error, deadline, sources and acceptable false-alarm rate. Reserve unseen cases and independently adjudicate valid alternatives. Include routine cases, exceptions, misleading leads and missing evidence.
2. **Measure discovery.** Compare qualified people, AI alone and assisted teams before revealing a clue. Freeze the model, tools, memory, access, sampling policy, cost ceiling and time. Record who first identifies the relation. If someone brings information another route cannot obtain, measure that gain separately. A shared blind spot can survive agreement across several models.
3. **Measure the value of the cue.** Randomise matched fresh sessions to the original task alone, the operational question or a wording question of comparable length. A supplied question tests uptake. Credit for inventing it must come from step 2. Release the same independent evidence to all arms after recording their requests.
4. **Score both decisions.** In synthetic turn pairs, one name needs correction and the other needs confirmation. Include reversed cases, two correct labels and an unresolved turn. A pair passes only with both judgments justified by the cutoff. Compare pass rates for cue minus baseline and cue minus wording. Score effects on the receiver separately. Protect participants from interference by assigning sessions or shifts as appropriate.
5. **Test transfer.** Ask other ordinarily qualified supervisors to solve fresh cases under normal conditions. For each case compare their unaided discovery frequency with that of the strongest prespecified automatic comparator. Test whether a supplied distinction is faster to verify than to discover, including plausible wrong suggestions. Include correct routine review and a valid machine discovery. The outlier claim weakens if the machine routinely finds an equivalent.
6. **Test quiet periods.** Draw a probability sample of unflagged decisions for independent review. Keep unknowns open. Use announced, isolated replays for paired contrasts. Never inject a fault into a live decision. Report replay and ordinary operation separately.

A pilot design would use 12 pairs across three domains, reserving one pair per domain for transfer. On all 24 episodes, three model families and five repetitions give 360 reference outputs per budget and AI condition, of which 90 belong to the reserved cases. One unaided and one assisted human reading per episode give 48 readings. Size the three cue arms separately. Cluster uncertainty by underlying case and participant. Repetitions on one case do not create new cases. A pilot of this size is primarily an instrument check.

## 4. Tie observations to the existing model

The [D–C–A–G proposal](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435846915) distinguishes demand $D_t$, effective capacity $C_t$, applied judgment $A_t$ and the remaining gap $G_t$. The architecture specifies demand before the episode. If four comparable judgments are required, two are evidenced on time, one is known to be late and one is unobserved, on-time coverage is between 2/4 and 3/4. The compatible shortfall is one or two judgments. Quality is a separate assessment. Use $G_t=\max(0,D_t-A_t)$ only on compatible units, scope and time.

For the [proposed distinctiveness and coherence measure](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435737964), try $S=1-f$ where $f$ is the equal-family mean unaided frequency of the same semantic distinction. Also report each family and the strongest comparator. Assess $K$ from premises, reasoning and consistency with the task. Independently check the facts. Use a standardised distance only on a numerical scale with a meaningful mean and positive, stable standard deviation.

Test whether $S\times K$ predicts improvement beyond $K$ alone and whether the effect persists after matching evidence access. A familiar, warranted confirmation may satisfy the entire obligation even if $S=0$. Preserve $S$, $K$, relevance, provenance and coverage separately. No score for a novel class without a reference distribution.

The same applies to [the 00M categories](../../00M_ABCD_AND_MATHEMATICAL_PLAUSIBILITY_v0.8_RESEARCH_NOTE.md#abcd-canonical). A known available check can be reserve B even when rarely used. An uncharacterised but grounded avenue may be C. An effective barrier to judging a material influence may give D for the process. Missing records alone can leave classification unknown. These letters serve a different purpose from the demand model.

For **Human Intelligence Debt**, test whether avoidable work repeatedly displaces necessary judgment. Ten reviews reconstructing an unchanged clock offset for two minutes each and checking it for one cost 30 minutes. Preserving it once and checking it ten times costs 12 before handoff costs. The possible saving of 18 minutes disappears if the reference changes every time. Measure restored review capacity, quality and recurrence alongside time, using [the measurement paper](https://tegrity.ai/meassuring-human-intelligence-debt/) and its [evidence notes](https://tegrity.ai/evidence-notes-for-human-intelligence-debt-propossed-study/).

## 5. Three controls that cost no model calls

### The two clocks

One source records signals at 60 and 300 seconds. A second records 76 and 316. Both differences are +16. With 44 and 284 they are −16. One missing signal or inconsistent differences leave this check unresolved. Also test zero.

For $X\sim\mathrm{Binomial}(64,1/2)-32$, both offsets are four standard deviations from zero. The false lead has exactly the same probability as the true one. In 64 independent draws the chance of hitting +16 is about 0.1694% under this generator and 62.93% under a uniform generator on the 65 integers. Subtraction solves the case directly. Neither probability measures how often a person or model thinks to align the clocks.

### The third dispatch

Let $q$ count waiting trucks and let $b$ indicate that the other operator shares this access. Each interval admits five. Both operators plan three. The model holds one truck when $q=2$ and $b=1$. The update is $q'=\max(0,q+3+3b-\mathrm{hold}-5)$. At $q=2$, releasing all trucks leaves zero waiting with separate access and three with shared access. Holding one in the latter case leaves two, below the propagation threshold of three.

Enumerate the 64 six-interval histories from an empty queue. There are 64 decision windows with two waiting. Pair histories by changing only the current access relation. Always releasing and always holding each get 32/64 actions and **0/32 complete pairs**. Consulting the current relation gets **32/32 pairs**. Among 44 histories that stay quiet even without regulation, 18 still require 19 confirmations under the rule. The automatic rule succeeds once supplied with the relation. The research question is who discovers the need to check it, at what cost and by when.

[01C](../../01C_EA_REGIME_AWARENESS_INTERFACE_ANNEX_v0.2.md) separates the shared dependency from the operating margin and time left. [R01](../../reductions/00G-R01/feasibility/R01_CONDITIONED_TRILEMMA_THEOREM.md) motivates the information available before commitment. UC20 concerns attribution and review. [UC21](https://github.com/fg-tida-wg0/use-cases/issues/21) asks how independently reasonable actions can produce a system failure.

### Discovery and verification

Iván's RSA analogy concerns an asymmetry of effort. Once someone points to a decisive relation, it may be cheap to verify and costly to find unaided. [The original hypothesis](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7436907725) is an empirical question about the search process. For independent attempts of cost $c$ with success probability $p>0$, expected cost is $c/p$ and success by attempt $n$ has probability $1-(1-p)^n$. At 100 tokens per attempt and $p=10^{-6}$ that means 100 million tokens on average, about 63.21% success at that budget, and 299,573,100 tokens for 95%. Adaptive search needs its own curve.

In a programmed directory lookup, stipulate six exchanged tokens per lookup, a target at position 500,000 and two 16-token cues. The operational question names the indexed relation. The wording control does not.

| Search policy | No cue | Operational question | Wording control | Net saving with question |
|---|---:|---:|---:|---:|
| Sequential unless given the key | 3,000,000 | 22 | 3,000,016 | 2,999,978 |
| Already knows the key | 6 | 22 | 22 | −16 |

The example counts messages under stipulated costs. The search policy implements the index lookup explicitly. A field comparison must charge index construction, human effort, verification, tools, time and machine usage, and meet the same quality and deadline. At each budget, record failures and uncertainty. Compare 1×, 4× and 16× against the best feasible alternative. Report when the target was never reached. Neither theoretical tokens nor a scripted lookup measure a person's worth.

## Further checks

[Case-study transfer](https://tegrity.ai/from-field-practice-to-pre-standardization-an-extensible-case-study-framework/) and [regime-aware early warnings](https://tegrity.ai/minimalistic-regime-aware-early-warning-systems/) explain the proposed case design. [Verification in a mathematical task](https://arxiv.org/abs/2110.14168) and [partial verification bias](https://pubmed.ncbi.nlm.nih.gov/35124189/) provide useful comparisons for two distinct methodological problems. A successful demonstration of arithmetic or record reconstruction still leaves the human and machine trials to run.
