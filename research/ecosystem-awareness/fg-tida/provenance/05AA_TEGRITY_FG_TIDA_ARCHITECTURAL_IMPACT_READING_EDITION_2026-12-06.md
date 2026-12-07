# Making trust results work together

**Tegrity.AI's architectural contributions to FG-TIDA, from the first public comment to the QEA–QAVA Working Group proposal**
Iván Abril Palma · Reading edition · 6 December 2026

[Open the designed PDF](./05AA_TEGRITY_FG_TIDA_ARCHITECTURAL_IMPACT_READING_EDITION_2026-12-06.pdf) · [Browse all 149 dated Tegrity.AI entries](./FG_TIDA_TEGRITY_PUBLIC_SEQUENCE_2026-08-29_TO_2026-12-05.md) · [Consult the detailed 05AA evidence record](./05AA_FG_TIDA_PUBLIC_HISTORY_AND_INTERFACE_EVIDENCE_v0.1_DRAFT.md)

## The architectural question

FG-TIDA, the ITU-T Focus Group on Trust and Identity for Humans and Agentic AI, has themes and working groups that produce different kinds of trust results. One may establish who an agent is. Another evaluates a delegation, an attestation, a signal, a population measure, a human intervention or the conditions for one action. Each result can be sound within its own scope. **What do those results warrant together for a participant about to act?**

That is the question Tegrity.AI developed across FG-TIDA. The proposed function, **Ecosystem Awareness (EA)**, identifies the receiving operation, reads each source result within its stated scope, tests the relationships between results, preserves material unknowns and directs a bounded review when the basis changes. Its positive product is a **qualified receiving position**: the grounds for a particular use, their dependencies, their time and context limits, and the next question that would change the answer.

For example, two apparently independent assessments may turn out to rely on the same earlier source. Neither assessment necessarily becomes false. Their joint use as independent corroboration changes. In another case, a connection remains valid while the evidence for one proposed operation needs reassessment. In a third, a human approval exists but the reviewer lacked time or usable information to alter the outcome. These are different failures of the *relationship between results and use*. They cannot be reduced to the freshness of one certificate.

**Remote and dynamic attestation belong to WG1's source work.** Tegrity.AI's documented WG1 contribution concerns the handoff from an attestation result to its later use: unchanged subject, policy-relevant change, irrelevant change and insufficient change evidence. That handoff is one part of the wider architecture, alongside authority, discovery, signals, measurement, human capacity, composition, action and requalification. [WG1 four-case input](https://github.com/fg-tida-wg1/wg1-cdra-ra-aai/pull/2#issuecomment-6748238096) · [Xinghua's paragraph in PR #2](https://github.com/fg-tida-wg1/wg1-cdra-ra-aai/pull/2#issuecomment-6970268782).

## From QEA–QAVA research to a proposed Working Group

The Working Group request grows out of the **Quantum Ecosystem Awareness (QEA)–QAVA** programme and Tegrity.AI's public FG-TIDA exchange. The working dossier sits in the programme's *Justificación working group* area. Its D1 v2.4 charter request names a **cross-axis receiving qualification architecture**: technical functions, the lifecycle of a use, and the obligations that give each result meaning. The QAVA/Universitat de València collaboration contributes a separate mathematical and test-design strand. The programme's public [research collection](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md) supplies seven main papers and the UC21 supplement; the FG-TIDA route supplies the dated conversations, five filed inputs and shared cases.

The proposed group's centre is **Theme #13's F2 interpretation function as a receiving-side, independently testable responsibility**. Theme #13 F1 distributes signals and F3 coordinates response. F2 asks what the signals and other qualified results jointly mean for a participant's operation. The function also serves operations beyond an ecosystem-defence incident. The [first #13 intervention](https://github.com/FG-TIDA/themes/issues/13#issuecomment-5462867033), [Ward's placement of F2](https://github.com/FG-TIDA/themes/issues/13#issuecomment-5571476256) and [Nelson's boundary clarification](https://github.com/FG-TIDA/themes/issues/13#issuecomment-5560490031) show how that placement developed.

D1 v2.4 turns the question into four proposed work products:

| Work product | Plain-language purpose |
| --- | --- |
| **W1 · EA-CORE** | Assign the receiving function and its responsibilities across FG-TIDA objects. |
| **W2 · EA-EHD** | Specify what two participants exchange about a finding, a qualified position and a certificate. |
| **W3 · maintenance and requalification** | Identify which part of the basis needs review after a material change. |
| **W4 · EA-CONF** | Test positive, boundary and negative cases against existing mechanisms and explicit alternatives. |

The request follows five filed Tegrity.AI contributions: the cross-cutting architecture in **P1**, the action interface in **P2**, the control-plane interface in **P3**, attestation-at-use in **P4** and common terms in **P5**. Their placement at Paris put P1/P3 on the incubation route, P2 with WG2, P4 with WG1 and P5 with WG0. [Paris contribution dispatch](https://github.com/FG-TIDA/meetings/blob/main/dispatch/2026-11-30-paris-dispatch-report-1-contributions-v0.10.md).

## How the contribution developed

| Period | Tegrity.AI's move | What followed in FG-TIDA |
| --- | --- | --- |
| **29 August** | The [first comment, in #16 at 12:46 UTC](https://github.com/FG-TIDA/themes/issues/16#issuecomment-5462496736), asked whether human oversight had the capacity and useful time to intervene. The [#13 comment at 14:08 UTC](https://github.com/FG-TIDA/themes/issues/13#issuecomment-5462867033) separated detection from intervention; [#9](https://github.com/FG-TIDA/themes/issues/9#issuecomment-5462981430) raised unresolved authority. | Three connected interfaces became visible: human capacity, collective interpretation of signals and the treatment of an authority question that cannot yet be settled. |
| **1–7 September** | Tegrity.AI specified the gap between a valid source result and a usable collective position. | [Nelson built on the detection/intervention distinction](https://github.com/FG-TIDA/themes/issues/13#issuecomment-5497153159); [Cyril added a scoped `indeterminate` state to #6](https://github.com/FG-TIDA/themes/issues/6#issuecomment-5504068551); [Lei set the #16 boundary](https://github.com/FG-TIDA/themes/issues/16#issuecomment-5549970992); [Ward located EA in #13](https://github.com/FG-TIDA/themes/issues/13#issuecomment-5571476256). |
| **September** | The functions, scope of a result and response capacity became more explicit. Tegrity.AI opened [UC20](https://github.com/fg-tida-wg0/use-cases/issues/20), [UC21](https://github.com/fg-tida-wg0/use-cases/issues/21), [PR #19](https://github.com/fg-tida-wg0/use-cases/pull/19), [PR #22](https://github.com/fg-tida-wg0/use-cases/pull/22) and a [maintained EA repository request](https://github.com/FG-TIDA/spec-template/issues/1). | [Olha's #16 matrix v0.2](https://github.com/FG-TIDA/themes/issues/16#issuecomment-5749174755) and [Oleksii's #13 matrix v0.2](https://github.com/FG-TIDA/themes/issues/13#issuecomment-5783505043) represented capacity, knowledge opportunity, response time and requalification more precisely. |
| **October** | The interfaces became paired intervention cases, temporal UC21 checks and scenario corrections. | [Steven incorporated UC21 cases](https://github.com/fg-tida-wg0/use-cases/issues/21#issuecomment-5913014591) and [corrected scenario mappings](https://github.com/fg-tida-wg0/use-cases/issues/21#issuecomment-5921902005); [Olena developed UC20's effect chain](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-5920227441); [H1](https://github.com/FG-TIDA/themes/issues/13#issuecomment-6188764689) described four receiver handoffs. |
| **9–18 November** | Tegrity.AI tested the receiving question against [WG1](https://github.com/fg-tida-wg1/wg1-cdra-ra-aai/pull/2), [WG2](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/7), [the native-object comparison in #60](https://github.com/FG-TIDA/themes/issues/60) and [control-plane PR #61](https://github.com/FG-TIDA/themes/pull/61). | [Xinghua wrote the attestation-at-use paragraph](https://github.com/fg-tida-wg1/wg1-cdra-ra-aai/pull/2#issuecomment-6970268782); [Lei carried the two-way #13/#16 handoff into phase-two charter work](https://github.com/FG-TIDA/themes/issues/16#issuecomment-6972857772). |
| **26–30 November** | Eight further theme interfaces, a [WG0 terminology question](https://github.com/fg-tida-wg0/wg0-uct-charter/issues/3), and P1–P5 made the receiving function and its proposed institutional home explicit. | Replies located the producer's and receiver's responsibilities. The [Paris dispatch](https://github.com/FG-TIDA/meetings/blob/main/dispatch/2026-11-30-paris-dispatch-report-1-contributions-v0.10.md) assigned the filings to their review routes. |
| **5 December** | Five #16 comments extended the architecture to **human-intelligence demand, effective capacity, actual application, gap and avoidable architectural debt**. [Last own comment, 11:13 UTC](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7437021009). | [Diana added resilience and recovery](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7438323613) to the discussion. |

The [dated index of 149 Tegrity.AI comments and openings](./FG_TIDA_TEGRITY_PUBLIC_SEQUENCE_2026-08-29_TO_2026-12-05.md) preserves the full sequence between those endpoints.

## Where each contribution sits

### Authority and inherited uncertainty

Tegrity.AI asked how a receiving participant can use an authority result when the available evidence does not settle the permission, and how restrictions survive a summary of mandates. [Original #9 question](https://github.com/FG-TIDA/themes/issues/9#issuecomment-5462981430) · [later evidence condition](https://github.com/FG-TIDA/themes/issues/9#issuecomment-6177147259). Cyril Gorlla brought this question together with inputs from Pam Dixon, Oleh Vasylenko and #16, then [added a scoped fifth state, `indeterminate`, to #6](https://github.com/FG-TIDA/themes/issues/6#issuecomment-5504068551). Pam asked who made the aggregation and under which authority. [Pam's response](https://github.com/FG-TIDA/themes/issues/9#issuecomment-6179863862). The receiving architecture retains the origin of an unresolved state when other results depend on it.

### Attestation at use, discovery and measurement

WG1 produces the remote-attestation result. Tegrity.AI contributed [four conditions for using that result later](https://github.com/fg-tida-wg1/wg1-cdra-ra-aai/pull/2#issuecomment-6748238096); [Xinghua added corresponding text in open PR #2](https://github.com/fg-tida-wg1/wg1-cdra-ra-aai/pull/2#issuecomment-6970268782). In discovery, Tegrity.AI asked that an answer carry its assessed scope, source, validity and explicit “not assessed” conditions. [#62 proposal](https://github.com/FG-TIDA/themes/issues/62#issuecomment-7195712696). [Kim placed the search answer with its provider and use sufficiency with the relying party](https://github.com/FG-TIDA/themes/issues/62#issuecomment-7211674521); [Xinghua called for a negative “not assessed” test](https://github.com/FG-TIDA/themes/issues/62#issuecomment-7221574246). In population measurement, [Justin distinguished what observations establish from what a receiver may rely on for one decision](https://github.com/FG-TIDA/themes/issues/21#issuecomment-5903046577). Tegrity.AI later pinned [one five-round run and its exact receiving claim](https://github.com/FG-TIDA/themes/issues/21#issuecomment-7195859835).

### Signals, operating regime and human intervention

Theme #13 carries a signal, interprets it and coordinates response. Tegrity.AI's [detection/intervention distinction](https://github.com/FG-TIDA/themes/issues/13#issuecomment-5462867033) informed Nelson's model; Ward placed the interpretation in F2. Oleksii's matrix separated the opportunity to know, the lifetime of a qualification and the time available to act. [Matrix v0.2](https://github.com/FG-TIDA/themes/issues/13#issuecomment-5783505043). Theme #18 adds operating regime and operator context: [Tegrity.AI's example](https://github.com/FG-TIDA/themes/issues/18#issuecomment-6171043104) and [Arnaud's interface response](https://github.com/FG-TIDA/themes/issues/18#issuecomment-6173025205) explain why the same evidence may support different uses under changed conditions.

The first #16 contribution asked whether human review could *actually* alter an outcome within the useful window. UC20 turned that into paired cases with and without intervention, following **intervention → retained change → receiving decision → observed consequence**. [Tegrity.AI's paired-case proposal](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-5914102614) · [Olena's continuation](https://github.com/fg-tida-wg0/use-cases/issues/20#issuecomment-5920227441). Tegrity.AI's later **Human Intelligence Debt** work asks how much review effort a multi-system architecture creates through avoidable reconciliation and lost context. [27 November formulation](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7215417816) · [measurement options](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7218814640). On 5 December it distinguished required human judgment **D**, available effective capacity **C**, actually applied intelligence **A**, and the momentary gap **G = max(0, D − A)**. [Measurement orientation and UC20 connection](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435737964) · [three diagrams](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7435846915) · [final D–C–A–G mapping](https://github.com/FG-TIDA/themes/issues/16#issuecomment-7437021009).

### Composition, action and runnable cases

Tegrity.AI's P3 asks which function qualifies **what a combination establishes**. [Issue #60](https://github.com/FG-TIDA/themes/issues/60) names existing objects, owners, consumers and use moments so that this question can be tested against native mechanisms. [Laurent recorded the #13 F2 interface in control-plane PR #61](https://github.com/FG-TIDA/themes/pull/61#issuecomment-6920321106). WG2 retains the per-action decision. Tegrity.AI separated a check of the action's immediate preconditions from coverage of declared dependencies and exclusions; [Mohamed accepted the split for WG2 analysis](https://github.com/FG-TIDA/themes/issues/4#issuecomment-6637696904) and opened the [#13/WG2 coordination issue](https://github.com/fg-tida-wg2/wg2-ibea-charter/issues/7).

[UC21](https://github.com/fg-tida-wg0/use-cases/issues/21) supplies situations in which controls work locally while the composed service fails. Steven incorporated three cases into an executable example; Tegrity.AI identified [scenario-label corrections](https://github.com/fg-tida-wg0/use-cases/issues/21#issuecomment-5921902005) and [five later package changes](https://github.com/fg-tida-wg0/use-cases/issues/21#issuecomment-6006822904). [UC72](https://github.com/fg-tida-wg0/use-cases/issues/72) concerns identity and rights over published text: Alexandre Leforestier supplied Panodyssey source facts, Olena Pavlenko the method, and Iván Abril Palma wrote EA and traceability integration for Tegrity.AI. The separate [WG0-057 filing](https://tida-datatracker.org/doc/fg-tida-contribution-97/revision/0.5/) carries that case. Tegrity.AI's [WG0-058 terminology filing](https://tida-datatracker.org/doc/fg-tida-contribution-102/revision/0.7/) addresses how the groups express sufficiency, inherited uncertainty and material change.

### The November cross-theme extension

Tegrity.AI carried the same receiving question into eight additional conversations. They show distinct producer/receiver boundaries rather than eight names for a single source mechanism:

| Thread | Tegrity.AI's receiving question | Visible response |
| --- | --- | --- |
| [#44 · composed claims](https://github.com/FG-TIDA/themes/issues/44#issuecomment-7195570315) | What happens when a dependency of a derived claim changes? | [LGD-Eval asked for the re-appraiser, pinned source version and material dependency](https://github.com/FG-TIDA/themes/issues/44#issuecomment-7221480045). |
| [#31 · context memory](https://github.com/FG-TIDA/themes/issues/31#issuecomment-7195638839) | Is faithful preservation enough for the current use? | Preservation and current sufficiency became separate questions. |
| [#62 · discovery](https://github.com/FG-TIDA/themes/issues/62#issuecomment-7195712696) | What was actually assessed by a search answer? | [Kim](https://github.com/FG-TIDA/themes/issues/62#issuecomment-7211674521) and [Xinghua](https://github.com/FG-TIDA/themes/issues/62#issuecomment-7221574246) separated answer limits and receiver decision. |
| [#29 · connections](https://github.com/FG-TIDA/themes/issues/29#issuecomment-7195732847) | Can a connection remain valid while a particular use needs review? | [AntoBud accepted the companion case for requirements analysis](https://github.com/FG-TIDA/themes/issues/29#issuecomment-7222588586). |
| [#50 · coverage map](https://github.com/FG-TIDA/themes/issues/50#issuecomment-7195802190) | Which obligation, source and evidence support a coverage entry? | [Hernán supported the coordination question](https://github.com/FG-TIDA/themes/issues/50#issuecomment-7217555073) and separated declaration, assurance, effect and use evidence. |
| [#21 · measurement](https://github.com/FG-TIDA/themes/issues/21#issuecomment-7195859835) | What claim does one pinned run support? | Flags, report and specification history remained separately addressable. |
| [#70 · multi-level delegation](https://github.com/FG-TIDA/themes/issues/70#issuecomment-7196306818) | Does chain validity settle the current task? | [Kang Chu welcomed the distinction for group refinement](https://github.com/FG-TIDA/themes/issues/70#issuecomment-7213878904). |
| [#69 · registries and conventions](https://github.com/FG-TIDA/themes/issues/69#issuecomment-7196346124) | Which assurance still serves this transaction after an amendment? | [Xinghua separated endorsement from present authorization](https://github.com/FG-TIDA/themes/issues/69#issuecomment-7221573225). |

The broader [05A interface map](https://github.com/dakleyer/structural-awareness-contributions/blob/ed0683dd61c4bea49a1a89fb5129a207349da59e/research/ecosystem-awareness/fg-tida/interfaces/05A_FG_TIDA_CURRENT_STATE_CONFORMANCE_BRIDGE_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md) also traces privileges, action evidence, delegated protection, verification, rights, physical interaction, model trust, supply chains and telecommunications identity. The [detailed 05AA record](./05AA_FG_TIDA_PUBLIC_HISTORY_AND_INTERFACE_EVIDENCE_v0.1_DRAFT.md) preserves named technical actions and the six sourced input → response → artefact chains.

## What entered the work, and where the proposal goes next

| Kind of progress | Concrete result |
| --- | --- |
| **Written change** | Theme #6's `indeterminate` state; #13 and #16 matrices v0.2; WG1 PR #2's attestation-at-use paragraph; UC20 and UC21 cases and UC21 code corrections. |
| **Agreed interface boundary** | Responses by Nelson, Ward, Lei, Justin, Kim, Mohamed, AntoBud and others located source-owned results and the receiving question. |
| **Proposed institutional work** | P1–P5 and D1 v2.4 set out the cross-axis function, handoffs, requalification, tests and vocabulary for a proposed Working Group. |

The next architectural step is to specify **who maintains the qualified receiving position**, what it consumes and produces, which change triggers reassessment, and how the question returns to the right owner. The [#60 native-object comparison](https://github.com/FG-TIDA/themes/issues/60) and UC20/UC21 provide concrete tests for that responsibility.

## Publications and filed inputs

The research labels P1–P7 below are **Tegrity.AI's seven main papers**; the P1–P5 in the second table are **five FG-TIDA DataTracker inputs**. They serve different roles. Current canonical English editions are listed in the [publications index](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md).

| Research line | What it contributes |
| --- | --- |
| [P1 v1.14 · interface sufficiency](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.pdf) | The distinctions that a handoff must preserve for a receiving operation. |
| [P2 v0.17 · decision validity](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.pdf) | How valid component results become a positioned decision product. |
| [P3 v0.19 · minimal requalification](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.pdf) | A finite selection of questions that cover missing distinctions. |
| [P4 v0.18 · certificates under change](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.pdf) | Conditions for preserving or rebuilding assessment evidence. |
| [A4-S1 v0.12 · UC21 supplement](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.pdf) | A worked case where local compatibility does not warrant joint use. |
| [P5/R1 v0.13 · information acquisition](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.pdf) | Information, cost, risk and delivery frontiers. |
| [P6/R2 v0.14 · human contribution](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf) | Effective capacity, evidence of contribution and architectural recovery. |
| [P7/R3 v0.16 · prospective warning](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.pdf) | Partial evidence, early warning and a qualified opportunity to respond. |

| FG-TIDA input filed by Tegrity.AI | Architectural role and Paris route |
| --- | --- |
| [P1 · INCUBATION-020 v0.5](https://tida-datatracker.org/doc/fg-tida-contribution-98/revision/0.5/) | Cross-cutting receiving qualification; incubation. |
| [P2 · WG2-010 v0.8](https://tida-datatracker.org/doc/fg-tida-contribution-99/revision/0.8/) | Action-decision interface; WG2. |
| [P3 · INCUBATION-021 v0.6](https://tida-datatracker.org/doc/fg-tida-contribution-100/revision/0.6/) | Control-plane and directed-review interface; incubation. |
| [P4 · WG1-008 v0.5](https://tida-datatracker.org/doc/fg-tida-contribution-101/revision/0.5/) | Attestation at receiving use; WG1. |
| [P5 · WG0-058 v0.7](https://tida-datatracker.org/doc/fg-tida-contribution-102/revision/0.7/) | Shared vocabulary; WG0. |

## Reading the architecture in one sentence

**Tegrity.AI's proposal gives FG-TIDA a way to say what independently produced trust results jointly warrant for one operation, while preserving their sources, limits, human and institutional capacity, and a targeted path for change.**

Detailed evidence: [05AA technical history](./05AA_FG_TIDA_PUBLIC_HISTORY_AND_INTERFACE_EVIDENCE_v0.1_DRAFT.md) · [149-entry chronological index](./FG_TIDA_TEGRITY_PUBLIC_SEQUENCE_2026-08-29_TO_2026-12-05.md) · [Paris Working Group dispatch](https://github.com/FG-TIDA/meetings/blob/main/dispatch/2026-11-30-paris-dispatch-report-2-working-groups-v0.7.md).
