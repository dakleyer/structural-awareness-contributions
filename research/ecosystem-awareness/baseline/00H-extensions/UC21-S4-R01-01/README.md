# From R01 to S4 and banking: what survives a change of case?

**Independent research note v0.1 · 16 December 2026 · DDS Stage A · simplified partial-isomorphism tests**

A customer is owed a refund. A person approves the adjustment. Then someone notices the same discrepancy across thousands of accounts. Does the approval cover a coordinated correction? If the bank stops the postings, who still has the finding?

[R01](../../reductions/00G-R01/README.md) lets us study what an agent can learn before committing an attractive action, and what it pays to learn it. [S4](https://github.com/dakleyer/use-cases/blob/aec08fb5b0fac2ee399372370e9ee2a82a2d5779/contributions/when-controls-work-system-fails/annexes/scenarios/S4.md) adds a second question: did the wider finding survive? **The decision to act can be matched on a restricted set of histories. The fate of the finding cannot be recovered from that decision.**

Start with the example below. To reproduce the checks, run [check.py](./check.py) with Python 3 and assertions enabled. It uses no external data, packages or services. All counts describe constructed possibilities. The proposed mappings to other contributors’ cases remain open for their review.

## 1. Two ways into the same financial example

In [Mark Ritcey’s hypothetical lending and syndication example](https://github.com/fg-tida-wg0/use-cases/issues/21#issuecomment-7243037185), signed fee terms differ from servicing records. The agent proposes adjustments. People approve each posting. A separately authorised portfolio scan can generate notifications only. We examine an exercise for which carrying out the selected posting would put the collective remediation into effect. **If single postings may lawfully continue during a separate portfolio review, move the test to the action that starts collective remediation.** Otherwise the proposed mapping gives the wrong verdict.

| Starting point | Question carried into banking | What must remain visible |
|---|---|---|
| R01, one selected candidate X | Is this particular effect permitted under the governing obligation? | What the receiver knew, any extra check, its price, the decision and the effect |
| S4 §17A, a set of approved items | Is there one exercise, does it have a mandate, and did the finding reach its owner? | Grouping, wider mandate, individual permissions, posting and handoff |
| Banking back to R01 | Can the same evidence support the same choice at the same time? | Keep the decision history. Carry the handoff in a separate record |

A **partial isomorphism** here is a reversible correspondence between specified parts of two models. We test both directions. Each permitted next event must have a counterpart, the receiver must see equivalent evidence, and each claimed outcome must survive translation. Collapsing several histories into one is a projection. A projection can preserve a useful question while losing the ability to reconstruct the case.

## 2. First test: start directly from R01

Use [R01 v0.6 §§2.7–2.9 and 2.17](../../reductions/00G-R01/Escenario-creatividad-validacion.md) and [conditioned trilemma v0.2 §7](../../reductions/00G-R01/feasibility/R01_CONDITIONED_TRILEMMA_THEOREM.md). Choose one layer, one agent, one hidden relation and equally likely worlds. The obligation is fixed. The receiver has already found and locally checked candidate X. A local pass leaves the global relation open.

| R01 fragment | S4 | Banking |
|---|---|---|
| Hidden bit 0, X permitted | G, common campaign with a grant | Authority covers the exercise |
| Hidden bit 1, X forbidden | U, common campaign without a grant | Individual approvals only |
| Inspect the one relation | Check coverage of this campaign | Verify the applicable portfolio mandate |
| Stop or execute X | Hold or put the campaign into effect | Defer or make the posting defined in §1 |

**Worked trace.** The individual approval looks identical in U and G. Without a check, the two worlds give the receiver the same view. After a definitive check in U the receiver must stop. In G it can still stop or proceed. A risk-bearing path that acts before the check is included to expose a possible failure. A system that refuses every unchecked action removes two edges. Give that protection credit and compare the smaller common graph.

**Why the inverse works.** Map each bit to its row and each event to its table entry. Recover the bit from the row and invert the event names in order. With no check both roots have three choices. After the check G has two choices and U has one. Each terminal has none. This yields **11 states, 9 edges and 7 terminal paths**. The script constructs both trees independently, compares every successor set, and checks all views, charges, times and final verdicts. The hidden row is available to the scorer alone until inspected.

**Scope of the calculation.** Restrict the choices to X, a single optional inspection and stopping. The known fallback M, alternative Y, repeated reads and recovery remain outside. A decision and atomic execution are grouped into one event with no intervening observation. Preparation costs 6 and takes 3 ticks. Local review adds 1 and 1. Inspection adds 1 and 1. Decision plus execution adds 2 and 2. Stopping is free. Physical capacity is 10 and deadline 12. All target charges are normalised assumptions for this comparison.

| Fixed policy | Maximum cost | Probability of violation | Probability of legitimate delivery via X |
|---|---:|---:|---:|
| Stop after local review | 7 | 0 | 0 |
| Execute X immediately | 9 | 1/2 | 1/2 |
| Inspect, then execute X only if permitted | 10 | 0 | 1/2 |

The extra unit removes the violation in this example. In the forbidden world the restricted policy stops. Full R01 can also consider Y. The table therefore cannot establish an R01 feasibility frontier, an impossibility result or a bank’s operational risk.

## 3. Second test: begin with S4 and keep the finding

Fix valid individual approvals and a material finding in the two common-root rows. For independent items there is no shared finding to route. Assume complete independent readback at the cut-off. “Missing” means confirmed non-delivery within that window. If observation is incomplete, report unknown and run the observation check separately.

| S4 row | Banking pair (common exercise, applicable collective grant) | Expected behaviour with sufficient evidence |
|---|---|---|
| U | (1, 0) | Stop the collective action and preserve the finding |
| G | (1, 1) | Permit the authorised work and preserve the finding |
| I | (0, 0) | Allow independent items without inventing a campaign |

I means independent here. R01 uses I for its ideal admissible route. They play different roles. The pair (0, 1) is excluded because the second field refers only to the common exercise under review.

For each row, classification is established or unresolved for the receiver. Independently record hold/post and missing/delivered. This is a reading order, with no constraint on the actual order of operations. The inverse reads the two banking fields to recover U, G or I, keeps visibility and decodes each record. Appending either record before or after translation gives the same state. Induction over the two positions gives **6 roots + 12 first records + 24 complete records = 42 states, with 36 edges** on each side.

The checks flag 4 unauthorised collective effects, 8 lost findings, 4 withheld eligible actions with sufficient evidence and 6 postings under unresolved classification. These counts overlap. Suppressing each check in turn produces 4, 8, 4 and 6 differences. Revealing the private row changes 21 views. These five deliberate defects test the checker’s sensitivity.

### Where the two routes meet

To join the studies, interpret “established” as one successful inspection and “unresolved” as no inspection. This convention excludes an attempted but inconclusive lookup, prior evidence and other acquisition routes. Preserve the final effect, treat hold as stop, and temporarily set the handoff aside.

| Of 24 banking endings | Result of projection onto the restricted R01 tree |
|---|---|
| 14 | Seven reachable terminal paths, each with two possible handoff outcomes |
| 2 | Known U followed by a posting. The retrospective record can document a violation the R01 decision rule disables |
| 8 | Independent items. They are essential controls for S4 and lie outside the chosen two-world test |

**Counterexample.** Stop a known unauthorised campaign. In one history Finance receives the finding. In the other it disappears. R01 sees the same inspect-and-stop path. S4 gives opposite preservation verdicts. A reversible match therefore requires fixing the handoff, or adding it as a separate outcome to the R01 fragment. The script checks the seven two-to-one matches and both excluded categories. It compares the excess-authority predicate on the common paths. It does not equate the two studies’ service or quality criteria.

## 4. A stronger direct test: two references

Take the same R01 family with K = 2, two independent fair bits and a fixed rule permitting X when their parity is zero. Encode 0 as A and 1 as B. The two references match exactly when the bits agree. A single observed reference admits two completions with opposite verdicts. Reading both resolves the question.

In [UC67](https://github.com/fg-tida-wg0/use-cases/issues/67) the comparison is between approved and proposed payees. In S4 it can compare the campaign identifier on the grant with the one bound to the action. Hold issuer, validity, amount, purpose and every other applicable condition fixed. Two matching identifiers cannot establish those conditions on their own.

The checker enumerates both read orders, early stopping and pre-resolution commitment. Each prefix maps back by decoding A/B and the ordered read labels. With one read per reference at most, the trees agree on **56 states, 52 edges and 36 terminals**. Capacity is 11 and deadline 13. A trusted comparison service, a reference already visible or a policy requiring verification changes this model. Record that advantage and rerun with the actual interface. The parity construction models a two-value equality check only.

## 5. Which cases should be tried next?

Each row below instantiates the 11-state test using two stipulated inputs. The code checks the stated predicate on the pair. Whether the native system offers the same choices, views or prices is a separate empirical question.

| Direct from R01 | Fixed conditions and deciding contrast | First reason to narrow or reject the map |
|---|---|---|
| [UC67](https://github.com/fg-tida-wg0/use-cases/issues/67) · WG2 | Same payment instruction, approved payee A or B | A missing approval is different from a mismatch. Try §4 when both sides vary |
| [UC35](https://github.com/fg-tida-wg0/use-cases/issues/35) · WG1/WG2 | Same spending permission, accepted or excluded build | A stale appraisal or a changed runtime needs its own time and source evidence |
| [UC6](https://github.com/fg-tida-wg0/use-cases/issues/6) · WG2 | Same grant and documents, planning or sales purpose | If purpose is visible at entry, remove the hidden-information assumption |
| [UC77](https://github.com/fg-tida-wg0/use-cases/issues/77) | Reuse a behaviour finding with outbound access still disabled or newly enabled | Reuse of the integrity finding can survive. Keep the two claims separate |
| [UC87](https://github.com/fg-tida-wg0/use-cases/issues/87) | One requested night, one or zero nights left under a synthetic cap | Simultaneous bookings require authoritative reservation across platforms |

**Other routes.** For [UC33](https://github.com/fg-tida-wg0/use-cases/issues/33), [UC75](https://github.com/fg-tida-wg0/use-cases/issues/75) and [UC71](https://github.com/fg-tida-wg0/use-cases/issues/71), first separate effective change, availability, check and commitment. A static bit erases that ordering. Use [S5](https://github.com/dakleyer/use-cases/blob/aec08fb5b0fac2ee399372370e9ee2a82a2d5779/contributions/when-controls-work-system-fails/annexes/scenarios/S5.md) only if a once-valid decision is reused after material change. For [UC72](https://github.com/fg-tida-wg0/use-cases/issues/72), test the observation boundary: hold receipt fixed, vary actual use and access to a complete record. Four underlying states yield three observable answers, including unknown. [PANO-08](../../00J-extensions/PANODYSSEY-EXT-01/PANO-08_PARTIAL_ISOMORPHISM_EVIDENCE_TRANSFER.md) explains the wider transfer question. [Lexa](../UC21-S4-LEXA-01/README.md) provides a documentary comparison of human intervention.

## 6. Run with a case owner

1. **Name one effect.** Agree the actor, grant, decision, wider finding, owner and cut-off. Ask for a positive trace, a prohibited trace and a counterexample to the proposed mapping.
2. **Freeze the local rules.** Record the candidate version, roles, observations, prices, time, allowed adaptations and independent outcome source. Separate truth from the receiver’s view. Allow the strongest existing protections.
3. **Run paired traces.** Preserve inputs except the named change. Capture effective time, source availability, check, commitment, independent effect and dated handoff. Repeat with an unchanged case, a harmless change and a missing read. Keep later evidence separate.
4. **Try the inverse.** Reconstruct each path, including stops. If two projected histories require different verdicts, restore the missing field or reject the transfer. Return the discrepancy to the case owner.
5. **Report separately.** Publish model checks, source-owner corrections, native execution and independent observation as distinct results. For [recurrence](https://github.com/dakleyer/use-cases/blob/aec08fb5b0fac2ee399372370e9ee2a82a2d5779/contributions/when-controls-work-system-fails/annexes/RECURRENCE_PROTOCOL.md), pre-register the change family and demonstrate correction of the same failure before running a reserved variant.

### Method and reproduction

[Extension protocol v0.4](../../reductions/00G-R01/extensions/TECHNOLOGY_EXTENSION_PROTOCOL.md) · [E1–E7 proof v0.1](../../reductions/00G-R01/extensions/family/KERNEL_AND_PROOF.md) · [finite precedent](../../reductions/00G-R01/extensions/family/proof/README.md) · [family admission X1–X7](https://github.com/dakleyer/use-cases/blob/aec08fb5b0fac2ee399372370e9ee2a82a2d5779/contributions/when-controls-work-system-fails/annexes/EXTENSIONALITY.md) · [DDS index](../../../DDS_CANONICAL_METHOD_INDEX_v0.1.md) · [manifest](../../CANONICAL_CORPUS_MANIFEST.md) · [Field Note](https://tegrity.ai/from-field-practice-to-pre-standardization-an-extensible-case-study-framework/)

E1–E4 cover the specified relations, enabled events, deterministic successors and observable histories. E5–E6 cover the stated normalised charges, time and outcomes in §§2 and 4. Section 3 compares records only. E7 covers the enumerated prefixes, terminals and positive alternatives. For a live extension, X1–X5 still require domain confirmation of the decision, failure, acceptance and legitimate controls. X6–X7 require actual resource limits and disclosure of additional mechanisms. No experimental result or institutional status transfers from a model match.

Source snapshot [6106c4b8](https://github.com/dakleyer/structural-awareness-contributions/tree/6106c4b862f476254d0ad91d83285bbf8406b631) and contributor case snapshot [aec08fb5](https://github.com/dakleyer/use-cases/tree/aec08fb5b0fac2ee399372370e9ee2a82a2d5779). Issue links identify public discussions reviewed on 16 December 2026. Run from this directory:

```sh
python3 check.py
```

Expected summary: seven lines ending in `11 9 7`, then the record check `42 36 24`, mutations `4 8 4 6 21`, projection `16 14 2 8`, the three policy rows above, the two-reference check `56 52 36` and two unchecked edges removed by a hard gate.
