# The Human Side of AI
## Can we trace what a person contributed, keep its meaning intact and give the right person credit?

**Iván Abril Palma · The Integral Management Society / Tegrity.AI**  
Human Intelligence Lab · Independent research proposal v0.1 · 17 December 2026  
[Lab overview](README.md) · [Observation protocol](PROTOCOL.md) · [Two-reviewer exercise](#a-test-for-two-reviewers)

A transcript identifies the right speaker. A summary quotes her accurately. The editor credits her by name. One problem remains. She said, “We could discuss sharing the recording.” The minutes say, “She agreed to share it.”

Where did a suggestion become a commitment? Who could have made that commitment? What would a person receiving only the minutes be able to establish?

That example is constructed. The question comes from [Carmen Vargas Carrera’s *Five Voices, Two Names*](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-7751254913). Two transcripts of the same conversation disagreed on six of ten speaker attributions. The comparison establishes disagreement. An authorised person with access to the relevant evidence must still determine which voice belongs to whom.

**I propose following one human contribution from its first appearance to one decision that depends on it.** A question, a restriction or a correction may consist of very few words. Its importance depends on what somebody else needs to decide.

![Identify the human input, follow its meaning and limits across handoffs, then attribute each action to the person who performed it.](figures/02-identify-preserve-attribute.png)

*Figure 1. Three checks on the same contribution. Two reviewers should be able to show where their evidence ends.*

### 1. Identify what mattered

Start at the receiving end. What was someone about to do? Which human input could have changed that decision, including a reason to leave a correct decision alone?

Consider a reviewer who asks, “Does the name on the screen identify the person speaking at this point?” The question may change the evidence examined even if the spelling in the final transcript stays exactly the same. Keep the draft, the question, its origin and the evidence it prompted someone to consult. If a model suggested the question and a person checked it, record both actions. A byline or a writing style alone cannot settle their respective contributions.

### 2. Prevent dilution

For each handoff, ask the next person to make the same assessment using only what reached them by the deadline. Keep the proposed action, source version, purpose and authority fixed. Could they recover the condition that mattered? A translation can preserve it perfectly. Two identical copies of an incomplete summary inherit the same omission.

Look for the **first material change**. A condition may disappear, a tentative statement may become a promise, or a correction may arrive after dispatch. Distinguish a change in meaning from a delivery failure. If an intermediate version is missing, report the interval in which the loss occurred. Assigning it to a particular system would require more evidence.

### 3. Attribute each action

Who proposed the idea, checked it, authorised the use and acted on it? Those can be four different people. Record which claim each source supports. Credit for an observation, authority to grant permission and responsibility for an outcome each require their own evidence.

A useful check is to remove one piece of evidence. If the author’s name disappears while a separately authenticated permission remains in force, which finding should change? Now keep the name and remove the restriction. Does the review detect a different problem?

## One method, four decisions

![Four applications of the three checks, covering a human edit, a reuse condition, an intervention and an accessibility request.](figures/03-four-applications.png)

*Figure 2. Read across a row to follow a case. Read down a column to compare the same question across settings. A summary may retain a byline and lose a restriction.*

| Setting | Receiving decision | Evidence that could settle it |
| --- | --- | --- |
| [UC20](https://github.com/fg-tida-wg0/use-cases/issues/20) | Can the editor mark a speaker label as checked? | A turn-specific review tied to an authorised source. |
| [UC72](https://github.com/fg-tida-wg0/use-cases/issues/72) | Is this proposed use covered? | The applicable terms, their scope and the mandate of the person granting them. |
| [Theme 16](https://github.com/FG-TIDA/themes/issues/16) | Can we credit the operator with stopping a duplicate? | The instruction, its timing and the carrier’s reason for stopping it. |
| Accessible transport | Can the passenger rely on the corrected booking? | The accepted request, the provider’s confirmation and separate evidence of the service delivered. |

### UC20. What changed when somebody asked one question?

Use [Nelson’s three-way comparison](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-5936678450). Give each participant one fresh copy of the same synthetic transcript. Two turns carry the same account name. In one version, add nothing. In another, ask the question about the speaker. In the third, ask an equally short question about capitalisation. Keep the tools, evidence available on request, time and authority identical.

First record who asks for a source tied to each turn. Then give everyone the same authorised evidence. It shows that the name is wrong on the first turn and right on the second. Score a correction and a justified confirmation separately. A list of edits misses the second decision. For a blind exercise, use fresh examples and keep this answer key away from participants.

[Olena Pavlenko’s observation](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-5920227441) suggests the practical comparison. Does the small intervention improve the number of cases in which **both** decisions are justified on time? Count needless changes and delays as well. If a second look at the wording works just as well, the proposed benefit of the specific question remains unproven.

### UC72. Can a summary change what the author allowed?

[Alexandre Leforestier’s UC72 proposal](https://github.com/fg-tida-wg0/use-cases/issues/72) distinguishes uses of a published text. The workshop shown below is a proposal. UC72 v0.5 identifies AI Notice v2.1 as the confirmed production reference and separate RAG coverage as planned for v2.2. The figure uses that planned distinction for discussion.

![A search permission becomes ‘reuse permitted’ in a summary. The comparison asks who can authorise training and how to verify the speaker.](figures/04-permission-and-reuse.png)

*Figure 3. The editorial exercise is synthetic. The transcript comparison is Carmen’s field observation. Neither establishes a failure of a publishing platform.*

Suppose a rights holder confirms this instruction for a particular version of an article.

> Only provider A may retrieve this text to answer questions with a citation. Training is excluded.

The summary names the right author and says, “Retrieval with citation is permitted.” A second system repeats the summary. Provider B asks to retrieve the article for a cited answer.

| Evidence available at decision time | Claim being tested | Finding |
| --- | --- | --- |
| Verified instruction and mandate | A may retrieve for a cited answer | **Supported.** The provider and purpose match. |
| Same evidence | B may retrieve for a cited answer | **Contradicted.** The instruction says “only provider A”. |
| Summary and a copy of it | B may retrieve for a cited answer | **Unresolved.** Neither record establishes permission for B. |
| Verified instruction and mandate | A may train on the article | **Contradicted.** Only the purpose has changed from the first row. |
| A faithful paraphrase with the verified mandate and source link | B may retrieve for a cited answer | **Contradicted.** Different words preserve the restriction. |

The decisive loss occurs at summarisation. **A system could withhold the text in both cases and still lose the reason.** With the original, the reviewer can explain the exclusion. With the summary alone, the reviewer must recover the missing scope. Record the evidentiary finding, the action selected and the use actually observed separately.

[Xinghua Zhao’s reply to Carmen](https://github.com/fg-tida-wg0/use-cases/issues/72#issuecomment-7798277407) separates verified attribution, authority and the status of a commitment. This exercise adds a question about change over time. At which handoff did one of those answers first become impossible to recover?

### Human oversight. One vehicle arrives. Who stopped the other one?

![The same journey can follow a human cancellation or an automatic rejection. Check the order, deadline and carrier response.](figures/05-human-oversight.png)

*Figure 4. Olena Pavlenko’s reading of Lei Gao’s CR-6 example in [Theme 16](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7751295648). Hold the service outcome fixed and vary the evidence of intervention.*

Imagine the same passenger and journey in three records.

- **Operator action.** The operator recognises the duplicate. Dispatch receives the cancellation before the deadline. The carrier’s event record identifies that order as the reason the second journey stopped.
- **Automatic rejection.** The carrier rejects the duplicate before the operator’s order arrives. The operator may have recognised the problem and acted competently. The timing rules out credit for stopping this dispatch.
- **Outcome alone.** One vehicle arrives. We lack the decision and carrier records. The service outcome is known. The operator’s contribution remains open.

A reviewer should be able to distinguish the opportunity to intervene, the judgement exercised, the action taken and its observed effect. The first record supports a route from the order to the cancellation. Estimating what would have happened without the operator requires a separate comparison. That distinction also matters when discussing accountability in AI ethics oversight.

### Accessible transport. Did the correction reach the driver in time?

![A passenger requests step-free access. Follow the request to dispatch, the driver and the journey, recording who requested, decided and delivered it.](figures/06-accessible-transport.png)

*Figure 5. A proposed accessibility exercise for discussion. The passenger, the officer and the provider each hold a different part of the evidence.*

A passenger corrects a booking to request step-free access. The service confirms the edit on screen. Compare two dispatch records. One carries the full requirement. The other says only “assistance requested”. Give each dispatcher the same vehicle choices and deadline. Can they tell which vehicle is suitable? Can the passenger check the answer through a channel they can use?

Repeat with a faithful instruction delivered too late. Its meaning survived. The opportunity to use it did not. Finally, check what the driver received and what happened on the journey. An accessible vehicle may have arrived by chance.

Where staff repeatedly reconstruct the same lost request, measure the avoidable time and the remaining time to act. Keep necessary assistance in the service. The [Human Intelligence Debt analysis](https://tegrity.ai/meassuring-human-intelligence-debt/) concerns the burden that an improved process could remove while preserving quality.

## A test for two reviewers

Start with the provider example. Prepare two unlabelled packets, one with the original terms and one with the summary. Use the same article, version, provider B, purpose, mandate information and cutoff. Vary only the text available to the recipient. Give both reviewers the same summary packet independently, with the expected findings hidden. Keep the original sealed until the second pass so that neither reviewer can fill in the missing term from memory.

**First pass.** Capture what each person can justify from the packet alone. Seal both assessments before sharing the source history. **Second pass.** Open the original packet, repeat the assessment and reveal the version chain. Ask each reviewer to locate the first change, identify the affected decisions and specify the smallest additional record that would resolve an open question. Preserve disagreements before reconciliation.

Copy this record once per reviewer and decision. Use **supported**, **contradicted** or **unresolved** for each precise claim. Cite the source and passage or event for each answer.

| Entry | What to record |
| --- | --- |
| Decision | Reviewer, packet, work and version, actor, purpose, cutoff, exact claim. |
| Identification | Human input, how it entered the record, why it mattered and any AI assistance. |
| Preservation | Original condition, wording received, first material change or bounded interval, arrival time. |
| Attribution | Originator, verifier, person with authority, executor and evidence for each role. |
| Outcome | Decision, instruction, execution and observed result, each with its own time and source. |
| Resolution | Missing evidence, dissent, affected downstream uses and result after correction. |

For a correction, replay just the decisions that depended on the missing term. Restoring “only provider A” should change the finding for B from unresolved to contradicted. It should leave a separately verified speaker identity untouched. A receipt proves delivery only to the point recorded. Check subsequent use separately.

### What would justify keeping these checks?

Compare the three checks with the strongest existing review record, giving both the same evidence, tools and time. Report correct findings by claim, unsupported approvals, incorrect refusals, unjustified credit, unresolved cases, elapsed time and agreement before reconciliation. Give counts and denominators. Score the location of a loss only where a reference history establishes it. Two reviewers can agree and still inherit the same error.

If the existing record already preserves the distinction, reuse it. If the extra checks consume time without improving decisions, narrow them or drop them. For the first trial I would ask each reviewer to bring back just **one pair of records that looked equivalent until a human contribution was traced**. Which single piece of evidence changed the answer?

---

### Research lineage and sources

- The Lab’s [UC20 study](README.md) and [observation protocol](PROTOCOL.md) separate discovery, verification and an unobserved decision. This companion follows a contribution through later transformations. [P6-R2 v0.14, §§6–8](../../../../structural-awareness/publications/P6-R2_Effective_Human_Contribution_v0.14.md) distinguishes a documented review from a causal comparison.
- [01K v0.2](../../01K_HUMAN_INTELLIGENCE_CAPACITY_ESCALATION_AND_DEBT_PROFILE_v0.1.md) covers capacity and debt. [00J-A01 v0.1](../../00J_A01_PANODYSSEY_TEMS_RIGHTS_PORTABILITY_IMPLEMENTATION_PROFILE_v0.1_DRAFT.md) studies rights evidence under a change of context. Its implementation scenarios remain unexecuted. The [corpus manifest](../../CANONICAL_CORPUS_MANIFEST.md) defines the baseline.
- [Field practice and case design](https://tegrity.ai/from-field-practice-to-pre-standardization-an-extensible-case-study-framework/) explains how a decision can be tested across settings. [Five Voices, Two Names](https://tida-datatracker.org/doc/fg-tida-contribution-159/) and [Carmen’s UC72 contribution](https://github.com/fg-tida-wg0/use-cases/issues/72#issuecomment-7751194210) supply the field context. Use synthetic records for open exercises. The field observation grants no permission to circulate recordings.
- Figures 1–5 reproduce slides 2–6 of *The Human Side of AI*, Iván Abril Palma, IMSV, 17 December 2026. The programme, workshop and institutional connections in these discussion slides are proposals. The examples and expected findings above are test designs. Independent reviewer trials remain open.
- Research direction and original framework by Iván Abril Palma. Drafting and consistency checks assisted by OpenAI Codex. [Base revision 11cb5a6a](https://github.com/dakleyer/structural-awareness-contributions/commit/11cb5a6ab9f1f42ed3e35cf2d25e73bdae36119b).
