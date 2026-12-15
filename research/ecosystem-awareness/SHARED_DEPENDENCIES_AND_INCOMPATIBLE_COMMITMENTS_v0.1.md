# Two trucks, one effective departure

**Hidden shared dependencies and collectively incompatible commitments**  
Iván Abril Palma · The Integral Management Society / Tegrity.AI · 15 December 2026  
Working research note v0.1 · Synthetic example and proposed comparison · Outside the frozen baseline

Two agents have secured different trucks from different carriers. Both trucks are ready. Each carrier has honoured its vehicle reservation. Can the agents rely on both loads leaving before 10:00?

## Two propositions

> An agent can secure commitments over its known dependencies, but cannot assume that those commitments establish the simultaneous availability of all underlying dependencies across an extended ecosystem.

> Even when every individual component operates correctly, collectively incompatible commitments may emerge through shared, unrepresented or unenforceable dependencies.

The first proposition concerns the inference a receiver can justify. The second concerns what the system can actually deliver. Insufficient evidence of joint capacity leaves the answer open. Establishing incompatibility requires an additional argument about demand, capacity, timing and alternatives.

## From a seat to a chain of dependencies

**Planned overbooking.** In a simplified example, an airline accepts 103 reservations for 100 seats because it expects some passengers to miss the flight. The inventory controller knows the exposure and can plan for a forecast error.

**Accidental double allocation.** Two passengers receive exclusive assignments to seat 12A on the same flight. Alternatively, two dispatchers promise the same truck for incompatible pickups. Where one owner can identify the resource, see both claims and enforce exclusivity before confirmation, an ordinary reservation check should get full credit for preventing the conflict.

**Two valid reservations.** Now give each carrier a different truck. Each dispatch platform uses a different permit provider. Both providers ultimately depend on the same signing service. The agents can reserve vehicles but have no visibility into, or reservation rights over, the final processing slot.

```mermaid
flowchart LR
  A[Agent A] --> TA[Carrier A] --> PA[Dispatch A] --> VA[Permit provider A] --> S[Shared signing service]
  B[Agent B] --> TB[Carrier B] --> PB[Dispatch B] --> VB[Permit provider B] --> S
  S --> W[One completion before 10:00]
```

At 09:56 both requests are ready. Each departure requires its own signed permit. The remaining service capacity allows one completion before 10:00, with no batching, pre-issued permit or alternative route. Assume all other steps can finish in time. Two required completions minus one available completion leaves **at least one missed departure**. A shared service with two available slots would produce no such shortfall.

The two plans implicitly spend the same capacity twice. The service itself may have promised neither party an exclusive slot. An extended system can produce this conflict through normal operation, without a duplicate entry or a software defect.

## Who owns the conflict?

A technical dependency may have no identifiable owner available to the agents. Even if every component has an administrator, responsibility for the compatibility of the end-to-end commitments can remain unassigned. Visibility of the competing demands, authority to arbitrate and the means to enforce an allocation may sit with different parties.

The distinction matters for accountability. A guarantee of truck availability can be satisfied even when departure fails. If the contract guarantees departure itself, assess that obligation separately. A receiver cannot manufacture an enforceable reservation on an unknown fourth-order dependency by collecting more first-order confirmations.

## What the operator can still do

The designer knows the bottleneck. At 09:56 the operator sees two available trucks and two pending permits. Those observations alone also fit a harmless reporting delay. The operator can count two exposed departures but cannot yet infer that one must fail.

Suppose switching carriers releases the original queue position. A replacement provider may reach the same queue. A retry could then sacrifice the only viable departure, consume the remaining review time and disrupt a downstream connection. Each link is a hypothesis to check against timestamps, queue behaviour and actual departures.

| Decision point | Useful check before the deadline | Response within existing authority |
| --- | --- | --- |
| Keep or release a pending request | Can its place be preserved while another route is checked? | Preserve the viable option where permitted, accounting for the capacity it occupies. |
| Count a fallback as additional capacity | Can it complete in parallel within the window? | Record an unconfirmed fallback separately from guaranteed capacity. |
| Prioritise a load | Which downstream commitment becomes irreversible first? | Refer the trade-off to the authorised owner while a choice remains. |
| Continue or stop recovery | Are departures improving, or are retries displacing viable work? | Limit the affected retry loop where justified and verify actual effects on other loads. |

The operational question is how much additional harm can be contained while the cause remains unresolved. Compare delay, lost options and displaced demand as well as successful recoveries. More nominal vehicles may leave the limiting capacity unchanged.

## Research interpretation

Under [00M §§1 and 4](./baseline/00M_ABCD_AND_MATHEMATICAL_PLAUSIBILITY_v0.8_RESEARCH_NOTE.md), fix the producer, question, capabilities and decision window first. A confirmed booking can be **A** for the booking process. Its established scope and a characterised reserve of checks can contribute to **B**. A credible yet uncharacterised investigation route can belong to **C**. A material influence whose effect lies beyond the receiver’s effective evaluation routes can remain **D** for the departure decision. A missing field alone cannot establish D.

[00G §17.8](./baseline/00G_FAILURE_MODE_COLLECTIVE_FALSE_CONTEXT_CONVERGENCE_v0.4.md) asks whether several reports represent independent observations. Here the analogous question concerns independent capacity. A common origin does not by itself prove a capacity conflict. [EA F5–F9](./baseline/03_FUNCTIONAL_ARCHITECTURE_v0.4.part02.md) connect composition and operating-frame assessment to targeted review, explicit limits and observed effects. The authorised owner retains the action decision.

## Separate discovery from a change of regime

1. **Late discovery.** Both providers have always shared a queue. Learning this changes the receiver’s knowledge. The operating mechanism may be unchanged.
2. **Actual transition.** Previously independent queues begin sharing capacity. Under comparable loads, test whether switching providers persistently loses its recovery value. Use the independent service history to verify when the mechanism changed.
3. **Controls.** Include a shared queue with adequate capacity, a transient delay, a legitimate independent fallback and a case with no distinguishing signal before cutoff. A detector can flag departure from an observable baseline without identifying the cause. See [01C](./baseline/01C_EA_REGIME_AWARENESS_INTERFACE_ANNEX_v0.2.md).

For a prospective [DDS comparison](./DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1.md), credit a competent conventional configuration that succeeds. A repair tailored to a disclosed failure establishes what can be fixed once known. For a changed-context run, require demonstrated prior success and freeze each complete adaptation policy before an independent evaluator selects a withheld realisation. This published example is development material. Use a fresh instance, comparable access and budgets, and charge integration, additional capacity, monitoring and human work.

Record the first observable clue, initial loss, additional losses during recovery, time to containment, unaffected service preserved and total cost. Estimate avoided harm only against a matched counterfactual. If identical observations support worlds requiring opposite responses, report the decision limit and the consequences of each available choice.

No comparison has been executed for this note. [DDS method and route definitions](./DDS_CANONICAL_METHOD_INDEX_v0.1.md) govern any future study.
