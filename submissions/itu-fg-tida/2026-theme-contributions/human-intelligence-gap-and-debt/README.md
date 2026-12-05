# Human Intelligence Gap and cumulative Human Intelligence Debt

Public research presentation by Iván Abril Palma, The Integral Management Society (IMSV) / Tegrity.AI.

The deck preserves the opening research sequence used for discussion on 4 December 2026: the Urda public case record, the demand–capacity–delivery model, and the distinction between the momentary Human Intelligence Gap and cumulative Human Intelligence Debt. It ends before any ethics-specific standards proposal.

## Core distinction

- **Human Intelligence Gap:** the momentary shortfall in a concrete decision window, `G = max(0, D − A)`, where `D` is human intelligence demand and `A` is applied human intelligence.
- **Human Intelligence Debt:** the cumulative, architecture-attributable avoidable compensatory burden that repeatedly creates or carries the Gap across decisions.

Quality of judgment and observed effects are kept separate. Residual indeterminacy is an evidence state, not Debt by itself. A context change triggers reassessment of demand, effective capacity and applied human intelligence.

## Visual summaries for the FG-TIDA discussion

### Demand, capacity and delivery

![Human Intelligence demand, capacity and delivery](./Human_Intelligence_Gap_Demand_Capacity_Delivery_1280x720.png)

This view separates what requires human decision (`D`), what human capacity is available (`C`) and what human intelligence is actually applied (`A`). The momentary Gap is `G = max(0, D − A)`.

### Momentary Gap and cumulative Debt

![Momentary Human Intelligence Gap and cumulative Human Intelligence Debt](./Human_Intelligence_Gap_and_Cumulative_Debt_1280x720.png)

The Gap is recalculated in each decision window. Debt is cumulative: it is the avoidable, architecture-attributable burden that repeatedly creates or carries the Gap.

### Architecture, lifecycle and context

![What changes the Human Intelligence Gap and accumulates Human Intelligence Debt](./Human_Intelligence_Gap_Architecture_Lifecycle_Context_1280x720.png)

Demand, effective capacity and applied human intelligence must be reassessed across architecture, lifecycle transitions and context changes. A changed context can increase the momentary Gap without automatically becoming Debt; only verified, avoidable and architecture-attributable compensatory burden is carried forward.

## Relationship to FG-TIDA Theme #16

**Scope boundary:** the proposed measurement of applied human intelligence is independent experimental research developed outside FG-TIDA and outside the current FG-TIDA Terms of Reference. It is not proposed for inclusion in the Phase 2 charter, a future deliverable or an FG-TIDA requirement.

The narrower connection is conceptual and exploratory: human-intelligence demand, effective capacity, applied human intelligence, the momentary Gap and cumulative Human Intelligence Debt may help analyse the existing Theme #16 escalation structure. Any measurement remains approximate, plural and open to iteration; FG-TIDA does not need to resolve or standardize the measurement of human intelligence.

The discussion sequence is linked here for bidirectional traceability:

1. [Preliminary orientation for measuring applied human intelligence](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435737964)
2. [Demand, capacity, delivery, Gap, Debt, lifecycle and context](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435846915)
3. [Fragility, systemic risk, attribution and value](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7436894462)
4. [Verification-asymmetry hypothesis](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7436907725)
5. [Correspondence with the Theme #16 Human Escalation structure and scope boundary](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7437021009)

## Connected research

- [Structural Awareness — full corpus map](https://tegrity.ai/structural-awareness-program/)
- [Measuring Human Intelligence Debt — measurement proposal and experimental programme](https://tegrity.ai/meassuring-human-intelligence-debt/)
- [The Limits of AI Oversight — bridge between AI Operational Integrity Architecture and the Human Intelligence Gap](https://tegrity.ai/the-limits-of-ai-oversight/)
- [FG-TIDA Theme 16 — Human Intelligence Gap discussion](https://github.com/FG-TIDA/themes/issues/16)

## Rights and status

© 2026 Iván Abril Palma.

Original research text and diagrams are available under CC BY-SA 4.0. Third-party visual material retains its own attribution and status:

- Urda collision diagram: TheWanderingTraders / Wikimedia Commons, CC BY-SA 4.0.
- Urda photograph: © EFE / Ismael Herrero, via RTVE.

This public research deck is independent. It is not an IEEE publication, position or adopted standards text. Presentation of an earlier working version to IEEE P7999 SG2 does not imply endorsement or incorporation.


## Full-text record of the four research comments — 5 December 2026

Iván requested that the corpus contain the comments themselves, rather than only external links. The four source texts below are reproduced in full in their original English, including their diagrams, formulas, references and stated research scope. Each source link identifies the original discussion; the UTC timestamps identify the edition reproduced here.

Read these contributions alongside the existing [01K research profile](../../../../research/ecosystem-awareness/baseline/01K_HUMAN_INTELLIGENCE_CAPACITY_ESCALATION_AND_DEBT_PROFILE_v0.1.md) and [HC-HID component contract](../../../../research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md). This source record preserves the proposals without replacing those documents' definitions or measurement contracts. The fifth scope-and-correspondence clarification remains linked in the Theme #16 discussion sequence above and applies to this record.

| Full text in this corpus | Original discussion |
| --- | --- |
| [Applied human intelligence and the review trace](#comment-7435737964) | [Theme #16 comment 7435737964](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435737964) |
| [Demand, capacity, application, Gap and Debt](#comment-7435846915) | [Theme #16 comment 7435846915](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435846915) |
| [Fragility, systemic risk, attribution and value](#comment-7436894462) | [Theme #16 comment 7436894462](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7436894462) |
| [Discovery–verification asymmetry](#comment-7436907725) | [Theme #16 comment 7436907725](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7436907725) |

<details>
<summary><strong>Read the four complete original comments</strong></summary>


### Comment 7435737964


**Applied human intelligence and the review trace**  
Author: Iván Abril Palma (`dakleyer`) · [Original comment](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435737964)  
Published: 2026-12-05T09:33:44Z · Last edited: 2026-12-05T11:30:25Z


@amsupavlenko-coder @Annskorobog @dianabaker-design-research — thank you. Olena's analytical separation, Anna's operator-facing questions and Diana's proposed human–AI playground point to the same prior question: before estimating Human Intelligence Debt, can we identify how much human intelligence was genuinely applied in the relevant decision window?

### Abstract

This comment offers one provisional measurement orientation, not a validated metric or an IEEE position. For a declared decision window `t`:

`A_t ≈ S_t × K_t`

where `S_t` is the statistical distinctiveness of the human review trace relative to a frozen AI-only baseline and `K_t` is its coherence with the evidence, context, constraints and purpose. `K` is used here so that `C` remains reserved for effective human capacity in the later demand–capacity–delivery model. Distinctiveness without coherence may be noise; coherence without independently evidenced exploration may not establish a separate human contribution. If demand and application can be estimated on compatible scales, `G_t = max(0, D_t − A_t)`. The proposal should be tested through review traces and a bounded playground, not used to grade people.

<details>
<summary><strong>Read more — rationale, boundaries and proposed UC-20 playground</strong></summary>

## Why the review trace matters

A closely related working formulation was presented by IMSV / Tegrity.AI to IEEE P7999 SG2. It is shared here as independent research for discussion, not as an IEEE position or a validated metric.

For the statistical or generative AI systems considered here, a person's presence, approval or selection of the most probable output does not by itself evidence a distinct human contribution. What may matter is the recovery of an alternative, distinction, item of evidence or contextual change that the statistical baseline would be unlikely to produce by itself.

The relevant object is therefore not only the final answer. It is the review trace: alternatives considered, evidence added or challenged, assumptions tested and the reasoning connecting those elements to the decision.

Human confirmation can still be genuine applied intelligence. The record should, however, show independent exploration, assumption-testing or a search for disconfirming evidence. A binary “approve” event cannot establish that by itself.

This keeps three questions separate: whether the answer is unusual relative to the baseline, whether it is coherent and relevant, and whether the system had enough effective human capacity to deliver the required judgment. None can be inferred from the others.

## From application to Gap and Debt

Once required and applied human intelligence can be estimated in the same decision window, the momentary Gap is:

`G_t = max(0, D_t − A_t)`

Human Intelligence Debt is then the cumulative, avoidable and architecture-attributable portion of that Gap:

`HID_T ≈ Σ_t α_t × G_t`

Here `α_t` excludes necessary oversight, legitimate accountability and unavoidable physical or legal work. This formulation is only one possible orientation. The wider programme also uses task episodes, objective traces, graded counterfactuals, genuine information contribution, necessary execution and oversight, avoidable compensatory work and an inter-rater validation gate:

- [Measuring Human Intelligence Debt — measurement proposal and experimental programme](https://tegrity.ai/meassuring-human-intelligence-debt/)
- [Structural Awareness — full Tegrity.AI corpus map](https://tegrity.ai/structural-awareness-program/)
- [The Limits of AI Oversight](https://tegrity.ai/the-limits-of-ai-oversight/)

## Proposed playground and UC-20 connection

A bounded exercise could freeze one task, context and AI-only baseline, then compare:

1. an AI-only response;
2. nominal human confirmation without an independently evidenced review;
3. human review that explores alternatives and adds or challenges evidence; and
4. deliberately unusual but incoherent responses as a noise control.

The exercise would preserve the review trace and assess both statistical distinctiveness and coherence. This connects with [UC-20](https://github.com/FG-TIDA/use-cases/issues/20): the relevant question is not biometric proof that an account belongs to a person, but whether the evidence supports the claim that the required human judgment genuinely occurred when the review may itself be AI-assisted.

If the process can state the human contribution required and the playground can identify a genuine applied contribution, their difference supplies a candidate momentary Gap. Repeated, avoidable and architecture-attributable Gap can then be investigated as cumulative Human Intelligence Debt.

</details>



---


### Comment 7435846915


**Demand, capacity, application, Gap and Debt**  
Author: Iván Abril Palma (`dakleyer`) · [Original comment](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435846915)  
Published: 2026-12-05T09:41:22Z · Last edited: 2026-12-05T11:02:52Z


@amsupavlenko-coder @dianabaker-design-research @Annskorobog @leigao-research — following the preliminary measurement orientation in my previous comment, I would like to share three compact diagrams to clarify the concepts and support further discussion.

A broader version of this work was shared yesterday with IEEE P7999 SG2 in connection with its ethics work. The IEEE-specific ethics material is not reproduced here because it remains subject to its applicable copyright conditions. The three diagrams below are independent IMSV / Tegrity.AI research materials and are shared for consideration in Theme #16.

## 1. Human intelligence demand, capacity and delivery

![Human Intelligence demand, capacity and delivery](https://raw.githubusercontent.com/dakleyer/structural-awareness-contributions/main/submissions/itu-fg-tida/2026-theme-contributions/human-intelligence-gap-and-debt/Human_Intelligence_Gap_Demand_Capacity_Delivery_1280x720.png)

The model is deliberately simple. It separates three quantities that should not be collapsed into headcount:

1. **Human intelligence demand (`D`)** — the amount and type of human judgment, contextual interpretation, challenge, design or accountable decision that the architecture requires during a declared lifecycle stage and decision window.
2. **Effective human capacity (`C`)** — the human-intelligence capacity actually available under the current information, authority, competence, time, workload and operating conditions.
3. **Applied human intelligence (`A`)** — the portion of that capacity that is actually delivered to the decision that requires it.

The key change is to move away from asking only “How many humans are available?” A person is not a fixed unit of intelligence. The same person may contribute a high or low proportion of genuine human intelligence to different processes or at different lifecycle stages. Conversely, a process may require substantial human intelligence and substantial non-human or statistical intelligence at the same time. The architectural question is not how many people are nominally present, but whether the required forms and quantity of intelligence are available and actually applied where needed.

On compatible scales and within the same declared decision window, the momentary Human Intelligence Gap is a subtraction:

`G_t = max(0, D_t − A_t)`

This does not treat all unused human capacity as failure. It asks whether the specific human-intelligence demand of the decision was met.

## 2. Momentary Human Intelligence Gap and cumulative Human Intelligence Debt

![Momentary Human Intelligence Gap and cumulative Human Intelligence Debt](https://raw.githubusercontent.com/dakleyer/structural-awareness-contributions/main/submissions/itu-fg-tida/2026-theme-contributions/human-intelligence-gap-and-debt/Human_Intelligence_Gap_and_Cumulative_Debt_1280x720.png)

The second diagram helps diagnose why applied human intelligence may fall below demand:

- **insufficient effective capacity** for the decision window;
- **capacity that exists but is not applied** where it is required; and
- **misallocated capacity** diverted to work that a statistical system or a more coherent architecture should perform, including avoidable reconciliation, repeated verification and context reconstruction.

Taken together, these three diagnostics describe the operational composition of the momentary Gap: they explain why `A_t` is lower than `D_t`. If they are operationalized as mutually exclusive categories on compatible units, they may be reported as a decomposition of the Gap; otherwise they should remain diagnostic lenses rather than being added mechanically.

These are diagnostic distinctions, not a way to rank or measure the intelligence of individual people. Only the avoidable and architecture-attributable portion should be investigated as Human Intelligence Debt. Necessary oversight, legitimate accountability, legal obligations and irreducibly human work must not be classified as debt merely because they require effort.

The Human Intelligence Gap is momentary. Debt is cumulative: it is the avoidable architectural burden that repeatedly creates or carries that Gap across decisions and lifecycle stages.

## 3. How the Gap changes across architecture, lifecycle and context

![What changes the Human Intelligence Gap and accumulates Human Intelligence Debt](https://raw.githubusercontent.com/dakleyer/structural-awareness-contributions/main/submissions/itu-fg-tida/2026-theme-contributions/human-intelligence-gap-and-debt/Human_Intelligence_Gap_Architecture_Lifecycle_Context_1280x720.png)

The Gap is not a fixed property of a system. For every relevant decision window `t`, the model should reassess `D_t`, `C_t`, `A_t` and therefore `G_t` from three connected perspectives:

1. **Architecture** — whether system design leaves necessary human-intelligence demand uncovered, creates weak handovers or shifts work to people that the system or a more coherent architecture should perform.
2. **Lifecycle** — how demand, effective capacity and actual application change as tools, skills, roles and responsibilities evolve through design, rollout, operation, migration and decommissioning.
3. **Context** — how outages, workload, time constraints, new evidence, authority and other changed conditions alter what human intelligence is required and what can actually be applied now.

This is why the Gap must be recalculated at lifecycle transitions and whenever context changes. A temporary lifecycle or context shock may increase `G_t`, but it does not automatically become Debt. Only verified, avoidable and architecture-attributable compensatory burden should be carried forward and accumulated as Human Intelligence Debt.

## A model to test, not a box for human beings

This is a theoretical and experimental model. It cannot place human intelligence “inside a box”, completely quantify it or replace human understanding with a universal score. It is not an IQ test, and no IQ-style measure could provide what is needed here.

Its value is as a mental and experimental model: it helps us state what human contribution a system needs, observe what was genuinely applied, compare alternative architectures, and test the difference through playgrounds, task traces and bounded cases. It may be useful in safety-critical, regulated and other industries, and it may support trust and assurance, but it is not a panacea or a claim that human intelligence can be fully packaged.

More detail and the surrounding public research slides are available here:

- [Human Intelligence Gap and cumulative Human Intelligence Debt — public deck and visual summaries](https://github.com/dakleyer/structural-awareness-contributions/tree/main/submissions/itu-fg-tida/2026-theme-contributions/human-intelligence-gap-and-debt)

## Possible coordination across the workstreams

@leigao-research, during the IEEE discussion we were asked to explore the possible need for liaison or structured coordination with our work, particularly because IEEE P7999 SG2 is addressing the ethics dimension. No formal liaison is being claimed at this stage. Once the FG-TIDA Phase 2 charter is structured, it may be useful to identify whether there is a bounded interface between Theme #16’s operational human-oversight work and the IEEE ethics work, while preserving the mandate, process and intellectual-property conditions of each group.

This line is also being developed through IMSV / Tegrity.AI contributions to the lifecycle work of ITU-T FG-AI4SSC, particularly TG4.1 on lifecycle management of AI applications in smart sustainable cities and communities. There, the relevant question is how human-system relationships, effective capacity, context changes and accumulated architectural burden should be assessed and requalified across rollout, operation, migration and decommissioning. This is contributor-developed work; I am not implying adoption by FG-AI4SSC.

It would be valuable if, as a team and community, we could progressively connect these discussions: FG-TIDA’s operational human oversight, IEEE’s ethics work and FG-AI4SSC’s lifecycle perspective. I would welcome your comments on the model, the proposed playground and whether these interfaces should be reflected in the future charter.



---


### Comment 7436894462


**Fragility, systemic risk, attribution and value**  
Author: Iván Abril Palma (`dakleyer`) · [Original comment](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7436894462)  
Published: 2026-12-05T11:02:54Z · Last edited: 2026-12-05T11:30:27Z


@amsupavlenko-coder @Annskorobog @dianabaker-design-research @leigao-research — following the two previous comments, I would like to explore what accumulated Human Intelligence Debt may do to systemic risk, fragility, attribution and value creation.

### Abstract

The hypothesis is that a workflow can remain locally “green” while repeated modal answers, correlated evaluators and shrinking independent challenge make it increasingly fragile. Human Intelligence Debt is not a complete risk score and does not prove fragility. It may act as a **systemic-risk amplifier** when architecture-attributable compensatory work consumes the capacity needed to detect model error, explore coherent alternatives, recognise a context change and requalify a decision. This also explains why the provisional measurement direction matters: a statistically distinctive contribution has value only when it is coherent and relevant; such a contribution may add a new informational node rather than merely reproduce the baseline.

<details>
<summary><strong>Read more — risk mechanism, cross-theme interfaces and proposed experiment</strong></summary>

## From a Human Intelligence Gap to a systemic-risk amplifier

Consider a process that repeatedly selects modal outputs from the same statistical baseline, validates them through dependent models or evaluators, and records agreement as confirmation. Its outputs may remain close to the learned centre while the process loses coverage of relevant alternatives and tail conditions.

This does not mean every statistical system returns a literal mean or every typical answer is wrong. The narrower hypothesis is that repeated agreement within the same model family can create selection pressure toward modal answers and correlated error.

One exploratory expression is:

`ΔR_systemic,t = Φ(HID_t, κ_t, I_res,t, Δcontext_t, Γ_t)`

where `HID_t` is accumulated avoidable architecture-attributable debt; `κ_t` is common-mode dependence among models, evaluators and evidence; `I_res,t` is relevant residual indeterminacy; `Δcontext_t` is material context change; and `Γ_t` represents non-linear loss under stress. `Φ` is intentionally unspecified and is unlikely to be linear.

The proposed mechanism should be strongest where independent challenge has been displaced, evaluators share blind spots, unresolved conditions are hidden by aggregation, the context changes and adverse losses are convex. It builds on, but does not replace, the [Human Intelligence Debt measurement programme](https://tegrity.ai/meassuring-human-intelligence-debt/) or [The Limits of AI Oversight](https://tegrity.ai/the-limits-of-ai-oversight/).

These quantities must remain separate. Residual indeterminacy is an evidence state, not Debt by itself. A material context change can increase oversight demand and the momentary Gap without proving that the architecture caused the shortfall. Likewise, high Debt does not prove that a particular judgment was wrong, and low Debt does not establish that oversight was effective. The research question is whether recurring avoidable burden reduces independent challenge and requalification capacity under matched conditions.

The dependence term also matters. Ten reviewers or models do not supply ten independent checks when they inherit the same source, taxonomy, embedding, prompt assumptions or control frame. The proposed risk relationship therefore concerns both available human capacity and the diversity of the bases on which the decision is challenged.

## Fragility, systemic failure and population

Taleb and Douady define fragility through adverse sensitivity to dispersion, volatility and model error, especially under non-linear exposure: [Mathematical Definition, Mapping, and Detection of (Anti)Fragility](https://arxiv.org/abs/1208.1189). The connection proposed here is deliberately narrower. Human Intelligence Debt may reduce the capacity needed to discover model error or requalify action before the response window closes. Adding a person does not automatically make a system antifragile; variation must improve future capability, not merely be survived.

Coherent human challenge, genuinely independent evaluators and learning from stress may create optionality: additional response paths, preserved alternatives and better recognition of when the previous model no longer applies. Whether this becomes antifragility is an empirical question. The system must improve its future capability rather than merely record that a human was present.

[UC-21 — When the controls work but the system fails](https://github.com/FG-TIDA/use-cases/issues/21) supplies the direct systemic-risk connection. Identity checks, authorization, policy verdicts, model evaluations and human acknowledgements can each be locally valid while the composed decision is unsupported after a dependency, authority, version or context change. Debt can worsen this by consuming the capacity needed to reconstruct the common decision basis; residual indeterminacy may then grow behind green local indicators.

[Theme #21 — Reading evaluation at population scale](https://github.com/FG-TIDA/themes/issues/21) provides the population counterpart. A large population does not resolve structural indeterminacy when evaluators share a blind spot. Repetition and agreement are not independent corroboration. A population view should preserve evaluator dependence, taxonomy, scope, observation period and what remains unidentifiable.

This is not an argument against population evidence. Population-level anomalies can reveal patterns invisible in a single case. The boundary is that volume cannot manufacture independence: a larger set of outputs produced or judged through the same dependency may increase apparent confidence while leaving the underlying structural question unanswered.

## Attribution and value

If a process mainly reproduces modal outputs from the same sources, it becomes harder to identify the marginal contribution that changed the result. Statistical typicality is not a legal test of authorship, and a typical output is not automatically ownerless. The narrower point is that repetition supplies neither independent origin nor evidence of a distinct contribution.

This connects the digital-rights and provenance discussion in [Theme #17](https://github.com/FG-TIDA/themes/issues/17) and [UC-21/S6](https://github.com/FG-TIDA/use-cases/issues/21). Identity, provenance, authority, derivation and evidence of actual contribution must remain separate.

A modal output may still create operational value through reliability, speed or cost reduction. It does not necessarily create new information or differentiated capability. Where an architecture suppresses coherent exploration and cannot attribute the remaining high-value contribution, Human Intelligence Debt and the Attribution Gap may compound each other. Tegrity.AI records this as a bridge, not proof that the theories are identical: [Bridge: The Attribution Gap and Capability Loss](https://tegrity.ai/bridge-the-attribution-gap-and-capability-loss/).

The same boundary applies to identity and delegation. Knowing who was authorized to act does not establish which part of the result they contributed, whether their judgment changed the output or whether the output was already determined by the statistical baseline. Authority evidence and contribution evidence must therefore remain distinct.

## Compact interface map

- **Theme #16:** Debt qualifies how much effective capacity remains for meaningful intervention.
- **Theme #21:** population signals may expose anomalies, but correlated evaluators preserve indeterminacy.
- **Theme #22, remote attestation:** attestation can establish measured properties, not the sufficiency of the decision frame or human contribution.
- **Themes #6, #7 and #13:** valid scoped verdicts and ecosystem signals do not establish whole-system support when dependencies are shared or stale.
- **Themes #1, #5, #45 and #57:** identity, authority, delegation and confirmation remain distinct from evidence of independent human judgment.
- **Theme #17 / UC-21-S6:** rights, derivation, permission and contribution require separate evidence.
- **Theme #18:** a modal answer may conceal how competing objectives were weighted; meaningful human contribution may expose rather than silently average the trade-off.
- **Themes #47 and #49:** risk qualification should reflect material changes in configuration and context; Debt is a candidate input about review capacity, not an identity attribute.

## A possible joint experiment

A bounded playground could vary four factors independently: genuine human challenge, evaluator dependence, a material context change and the non-linearity of adverse consequences. It could compare AI-only review, nominal human confirmation, independent coherent human review and a diverse mixed-evaluator configuration.

Observations would include locally green records, detection of material change, residual indeterminacy retained or collapsed, time to requalification, false continuation, tail loss, recovery and whether a new contribution can be attributed. The hypothesis is falsifiable: if increasing Human Intelligence Debt does not reduce change detection, requalification or recovery under matched conditions — or does not interact with evaluator dependence and context change — the proposed mechanism is not supported.

The comparison should keep task, case volume, decision rights and quality/risk requirements fixed where possible. It should distinguish the time spent on necessary oversight from avoidable reconciliation, and preserve both absolute hours and proportions so that adding unrelated work cannot manufacture an apparent improvement. Any claimed benefit should be observed in the decision or recovery process, not inferred from a shorter trace alone.

I would welcome comments on whether this line belongs in the Theme #16 playground and how its interfaces with population, attestation, ecosystem awareness, identity/delegation and digital rights should remain bounded.

</details>



---


### Comment 7436907725


**Discovery–verification asymmetry**  
Author: Iván Abril Palma (`dakleyer`) · [Original comment](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7436907725)  
Published: 2026-12-05T11:03:58Z · Last edited: 2026-12-05T11:30:29Z


@amsupavlenko-coder @Annskorobog @dianabaker-design-research @leigao-research — one further clarification, and apologies for the sequence of comments. I do not want to close the measurement discussion around a single formula.

### Abstract

The proposal is a testable **discovery–verification asymmetry**. A system may estimate how improbable a supplied contribution is relative to a frozen baseline and test dimensions of its coherence and contextual relevance more cheaply than it can search the low-probability space and discover an equivalent contribution within the same time and compute budget. This is not proof of human origin, not a new Turing test and not an RSA claim. It is one experimental direction for asking whether a review trace contains a distinct contribution rather than nominal approval or statistical repetition.

<details>
<summary><strong>Read more — boundaries and proposed test</strong></summary>

Once a person supplies a statistically unusual but highly coherent candidate, checking its probability and testing it against declared evidence, constraints, context and purpose may be feasible. Searching the full space of improbable alternatives for the same candidate may be much more expensive. A person may reach it through judgment, analogy, contextual understanding, creativity or a distinction absent from the baseline.

The analogy with one-way functions is only illustrative. An AI system can also produce rare coherent outputs, and coherence is not perfectly objective. The evidentiary question is whether the preserved review trace shows a distinct contribution under a declared baseline and matched computational budget.

This also connects measurement to fragility and value. A workflow that repeatedly returns to modal outputs may preserve efficiency while losing optionality and independent challenge. A coherent departure can add a new informational node, reveal a context change or open a previously unavailable response.

A bounded playground could freeze the AI-only baseline and compute budget, preserve the human review trace, and compare:

- statistical distinctiveness and coherence;
- the cost and time of verifying the candidate;
- whether the baseline discovers an equivalent candidate under matched conditions; and
- whether the contribution changes detection, requalification, recovery or value creation.

If comparable AI-only candidates are routinely produced under the same conditions and budget, the claimed distinct human contribution should weaken.

This is offered only as one direction, alongside the [fragility, systemic-risk and value extension](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7436894462), the broader [Human Intelligence Debt measurement programme](https://tegrity.ai/meassuring-human-intelligence-debt/) and the evidentiary question in [UC-20](https://github.com/FG-TIDA/use-cases/issues/20). I would welcome alternative formulations and tests.

</details>



---


</details>
