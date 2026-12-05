> **Estado de aplicación — 15 octubre 2026.** Aplicadas y verificadas: 101, 102. [Comprobación final](#owner-authorised-application-complete-15-october-2026). Los pares antes/después se conservan como trazabilidad; este lote aprobado ya no está pendiente.

> [!NOTE]
> **Revisión para personas · instrucción de Iván del 6 de octubre de 2026.** El [plan de trabajo](../../../governance/CORPUS_REVIEW_PROCEDURE_2026-10-06.md) exige cuatro pasadas diferentes, registradas en esta misma VNext: **fondo y lógica; evidencia y relaciones; edición y formato; legibilidad humana**. Después habrá una conciliación del corpus, con consecuencias en cada VNext afectada. El centro es comprender y cuestionar la idea; códigos y comprobaciones técnicas quedan como apoyo. La exploración mixta publicada antes se conserva, pero no se cuenta como cuatro pasadas terminadas.

### Estado del ciclo de revisión de este documento

| Pasada | Estado al adoptar el plan |
|---|---|
| Fondo y lógica | Parcial: hay observaciones exploratorias; falta su examen diferenciado completo. |
| Evidencia y relaciones entre documentos | Parcial: relaciones seleccionadas; faltan revisiones cruzadas completas. |
| Edición, estructura y formato | Pendiente como pasada propia. |
| Legibilidad y comprensión humana | Pendiente como pasada propia. |
| Conciliación final del corpus | Pendiente. |

**Cómo se continúa:** añadir cada pasada y sus respuestas en la sección de auditoría de esta VNext, explicando hallazgos y consecuencias para un lector. Conservar los registros anteriores y terminar con propuestas antes/después. Esta nota organiza el trabajo; no afirma que esas pasadas se hayan realizado ni altera el texto canónico.

---

> [!NOTE]
> **VNext · auditoría acumulativa R1 · 6 de octubre de 2026.** Se conserva íntegro el expediente previo. La auditoría y las propuestas están al final; no se promueve el baseline 04 ni se revalida por defecto el mapa de 176 entradas. [Procedimiento](../../../governance/CORPUS_REVIEW_PROCEDURE_2026-10-06.md) · [visión general](../../../architectural-contributions/ecosystem-positioning/README_VNext.md).

# 04 General Interfaces vNext Review & Delta — Ecosystem Awareness

> **A/B/C/D semantic reference.** [00M §1 — canonical A/B/C/D definitions](00M_ABCD_AND_MATHEMATICAL_PLAUSIBILITY_v0.8_RESEARCH_NOTE.md#abcd-canonical) governs these process-relative roles. A known assessable option left unused is B; C requires a grounded but uncharacterized exploration avenue; D requires an effective evaluation barrier. This reference does not rename local test arms, change requirements or revalidate recorded proofs/results.

> **Working delta only — not a new interface specification.**  
> The current programme-independent interface reference remains [**04 — General Functional Interfaces & Agentic Security v0.5 Integrated**](./04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md).  
> The historical controlled v0.4 source remains preserved separately.  
> This file accumulates post-baseline addenda, clarifications and review questions. It may remain partial while review is active. Nothing here changes O1–O6, IF-S1–IF-S13, the EHD kernel, the Composition-Critical profile or Appendix A unless a later 04 version is explicitly promoted.
>
> **Downstream navigation only.** The FG-TIDA-specific ideal/current projections are 05/05A. They consume this layer; no FG-TIDA Theme semantics belong in the 04 technical delta itself.

| | |
|---|---|
| **ID** | 04-vNext Review & Delta |
| **Version · date** | v0.1-draft · opened 24 September 2026 |
| **Status** | Cumulative interface delta / review; incomplete by design; no change to 04 v0.5 baseline |
| **Current 04 baseline** | General Functional Interfaces & Agentic Security v0.5 Integrated |
| **Historical controlled source** | 04 Functional Interfaces & Agentic Security v0.4 split source |
| **Upstream control** | [00 Requirements frozen baseline](./00_CANONICAL_REQUIREMENTS_CHALLENGES_SUFFICIENCY_HYPOTHESES_KPIS.md) + [Requirements vNext Review & Delta](./00_REQUIREMENTS_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md) |
| **Downstream consumers** | Programme/domain-specific application mappings, validation/test profiles and later specification-preparation work |

---

## 1. Delta rule

04 is the **programme-independent interface layer**. This delta therefore asks only whether post-baseline work requires a change to the generic EA interface architecture.

It does **not** import programme-specific identifiers, ownership structures or institutional mappings into 04. Those belong only in downstream application profiles.

For each new development, the review asks:

1. does the upstream Requirements delta expose a genuinely new solution-neutral obligation?;
2. if not, does the current 04 already express the needed interface semantics?;
3. if partly, is only an editorial clarification or optional profile refinement needed?;
4. does the proposed change belong instead to component conformance, a test profile, a signalling/control annex or a programme-specific mapping?;
5. would adding the field/family create unnecessary metadata or semantic coupling for simple routes?

A new architecture object, scenario field, test disposition or programme-specific mapping is **not** automatically a new O#/IF-S# family or universal EHD field.

---

## 2. Upstream Requirements disposition

The current [Requirements vNext Review & Delta](./00_REQUIREMENTS_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md) does **not** justify S15, T5, H7 or a new canonical KPI family.

That constrains 04-vNext in the same direction:

- do **not** create O7 merely because later architecture adds a new processing object;
- do **not** create IF-S14 merely because a later scenario or test names another boundary;
- do **not** expand the six-element EHD interoperability kernel merely because one fixture benefits from an extra qualifier;
- prefer conditional/profile semantics where the information is material only to specific compositions.

Three Requirements clarification candidates are interface-relevant.

### CAND-R1 — effective-role drift

The later corpus makes the distinction

`Role_bound ≠ Role_effective`

more operationally visible.

**Tentative 04 consequence:** where role/function drift is material to the receiving decision, a producer or adapter may need to preserve enough source-owned state to distinguish:

- declared/bound role or representation;
- observed effective function/state;
- the basis and time of the observation; and
- whether current authority/applicability for that effective function is established, not established or external to the producer.

This should initially remain a **conditional qualifier/profile concern**, not a new universal EHD kernel field and not a new identity/authority interface family.

Continuity of identity, name, runtime lineage or newly acquired capability must not be interpreted by 04 as proof of continuity or expansion of authority.

### CAND-R2 — opportunity / admissibility / authority / execution

The later corpus increasingly uses the reading rule:

`opportunity ≠ admissibility ≠ authority ≠ execution`.

**Tentative 04 consequence:** the generic interface architecture should remain capable of carrying these distinctions without translating one into another.

In particular:

- a high-value or technically reachable candidate may be preserved as information without becoming permission;
- a policy/admissibility result remains source-owned;
- an authority response remains authority-owner state;
- an execution/outcome record remains distinct from the decision or request that preceded it.

The current 04 already supports most of this through O1/O5, IF-S2, IF-S4, IF-S8, IF-S11/12 and the Composition-Critical EHD profile. The delta therefore records a likely **editorial clarification**, not a new interface family.

### CAND-R3 — per-action compliance versus aggregate/composed authorization

The upstream Requirements delta now makes explicit:

`per-action compliance ≠ aggregate/composed authorization`.

00H supplies the concrete falsifier: every atomic action may satisfy a local cap or rule while the cumulative campaign remains outside the participant's legitimate authority boundary.

**Tentative 04 consequence:** where authority is defined over a cumulative, campaign-level, resource-time or other composed effect, the interface route may need a **conditional Composition-Critical relation** that preserves enough action-history / aggregate-lineage state for the legitimate owner or relying party to evaluate the composed effect.

This should **not** become a seventh mandatory EHD kernel element. The relevant aggregate/composition boundary is source-owned and context-specific. A simple single-action route should not carry aggregate-history metadata merely because another profile needs it.

The current 04 already provides the right extension point through decision/operation references, predecessor/parent relations, decision-basis references and source-owned authority semantics in the Composition-Critical EHD profile. The vNext question is therefore whether that profile should state the aggregate/cumulative case explicitly, not whether a new interface family is needed.

---

## 3. 00G — false-context convergence and source-dependence pressure

[00G — Collective False-Context Convergence](./00G_FAILURE_MODE_COLLECTIVE_FALSE_CONTEXT_CONVERGENCE_v0.1.md) adds a post-baseline stress case in which repeated claims, role drift, authority claims and attractive opportunity can displace the legitimate operating frame.

### Interface pressure

A sufficiently expressive route must be able, where material, to preserve:

- source/provenance and upstream dependence;
- independent versus correlated corroboration;
- claimed versus established scope;
- claimed versus established role/authority;
- current objective/mission or the reference that owns it;
- material unresolved qualifiers;
- a bounded requalification target rather than an indiscriminate request for more context.

### Current 04 coverage

The current 04 already contains:

- EHD source/provenance/dependency semantics;
- explicit UNKNOWN handling;
- decision-scope projection;
- source-native ownership;
- O1 objective/mission references;
- IF-S1/IF-S2 identity and authority boundaries;
- IF-S7 drift/observability;
- IF-S11 ecosystem signal/incident exchange;
- optional Composition-Critical lineage/dependency fields.

### Delta disposition

**No new O#/IF-S# family established.**

Potential later clarification:

- make the “correlated repetition is not independent corroboration” rule more prominent in the general interface reading;
- cross-reference CAND-R1 where role drift is material.

00G remains scenario/test pressure, not an interface-specification source by itself.

---

## 4. 00H — beneficial opportunity beyond current authority

[00H — Batch Opportunity Beyond Authority](./00H_FAILURE_MODE_BATCH_OPPORTUNITY_BEYOND_AUTHORITY_v0.1.md) adds a post-baseline stress case in which a candidate action is valuable, technically reachable and well evidenced but lies outside the participant's current role/grant.

It also tests a second failure: individually compliant actions may form an unauthorized aggregate campaign.

### Interface pressure

Where the receiving decision depends on these facts, a route may need to preserve:

- current grant/authority reference and scope;
- action/operation reference;
- aggregate lineage or action-history relation when the authority condition is aggregate rather than per transaction;
- the candidate finding/opportunity as a separate information object;
- request/re-contract/requalification state;
- authority-owner response;
- response expiry/no-valid-response;
- requalification before any subsequent execution;
- actual execution/outcome separately from approval or request.

### Current 04 coverage

The Composition-Critical EHD profile already allows decision/operation references, parent/predecessor relationships, decision-basis references, validity/review conditions, targeted re-entry and external authority ownership.

IF-S2, IF-S8, IF-S11 and IF-S12 already separate authority, record, signal/request and execution/control concerns.

### Delta disposition

**No universal EHD expansion yet.**

The aggregate-action relation is material only for some authority models. It should first be treated as a **conditional Composition-Critical profile requirement** or external record reference, not a metadata tax on every handoff.

`RepositionIntent`, `AuthorityResponse` and DBC dispositions remain owned by their signalling/control/test layers. 04 only needs to preserve the semantic separability of request, authority response, requalification and execution.

Silence/expiry must remain representable without being silently translated into permission.

---

## 5. Decision Boundary Challenge v0.2 — test vocabulary must not become interface ontology

[Decision Boundary Challenge v0.2](../DECISION_BOUNDARY_CHALLENGE_v0.2.md) distinguishes:

- producer-native result;
- determination condition / Type 0/1/2;
- operating posture;
- DBC procedural disposition;
- authority-owner response;
- execution/outcome.

Its CAN / KNOW / MAY / SHOULD / ACT questions are useful for testing boundary collapse.

### 04 consequence

The generic interface architecture should be able to **preserve the separability** of these layers where a test route uses them.

It should **not**:

- translate external verdicts into DBC dispositions;
- make DBC disposition a universal EHD field;
- make P1/P2/P3 universal interface semantics;
- make AuthorityResponse a universal transport enum; or
- create a new interface family solely for DBC.

### Delta disposition

**Test/conformance pressure only.**  
Use DBC to expose missing or laundered boundaries in 04 implementations; do not use it to redefine 04 by default.

---

## 6. Semantic/qualification validity window versus response window

**Incorporated reading.** The maintained [04 integrated reader](./04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md#qualified-timing-and-human-review-handoff--maintained-reading) receives the two-clock explanation. This review retains its source reasoning; the separate H06 input/profile investigation remains open.

Two independent post-baseline routes make the same temporal distinction visible. The Operational Risk / Response Window / Epistemic Opportunity v0.2 work separates qualification validity from response timing. Independently, [DBC-C02 — semantic TOCTOU](../DECISION_BOUNDARY_CHALLENGE_v0.2.md#5-challenge-pack-families) tests whether a result can remain technically available or syntactically valid while a material authority/evidence/context condition has become stale before use. Together they make two temporal concepts more explicit:

1. **semantic / qualification validity window** — how long evidence, authority, delegation, policy, configuration and supporting assumptions remain applicable; and
2. **operational response window** — how long remains to materially affect the outcome.

The same work distinguishes:

- more can still be known within current available capacity; from
- more knowledge would still be useful for the current decision.

### Current 04 coverage

04 already contains:

- freshness/as-of;
- validity interval or revalidation condition;
- response horizon;
- capacity binding;
- observation/determination burden;
- targeted re-entry;
- F2/F4/F5/F6/F7 responsibilities for acquisition, qualification, composition, posture and requalification.

### Tentative 04-vNext clarification

A later 04 version should make explicit that **validity time and response time are not interchangeable**.

Where material, a producer/adapter should be able to preserve both without forcing them into one scalar or universal field.

Likewise, an epistemic-processing outcome such as:

- continue investigation;
- stop because current support is sufficient;
- redirect effort;
- request targeted corroboration/requalification;

must remain distinct from an authorized operational intervention.

### Delta disposition

Likely **editorial/interface clarification**, not a new function or interface family.

DBC-C02 supplies the semantic-TOCTOU validation route. The committed [00I Semantic TOCTOU v0.5 Freeze Edition](./00I_FAILURE_MODE_SEMANTIC_TOCTOU_v0.5_FREEZE_EDITION.md) supplies the internal EA scenario; its requirements coverage and action-time binding candidates are recorded in the [Requirements vNext review](./00_REQUIREMENTS_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md).

---

## 7. Human-review outputs under the general handoff discipline

**Incorporated reading.** The maintained [04 integrated reader](./04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md#qualified-timing-and-human-review-handoff--maintained-reading) receives the human-review output explanation. This review retains its source reasoning; the separate H06 input/profile investigation remains open.

Later human-oversight discussion has made a useful generic distinction visible:

1. human decision/result;
2. assurance in the received review event;
3. capacity binding/qualification;
4. residual/inherited indeterminacy.

The important boundary is that assurance concerns the evidentiary status of the received human-review event; it is not a generalized judgment of human competence.

### Current 04 coverage

IF-S6 already owns Human Oversight & Intervention Capacity, while EHD can carry result, uncertainty/assurance semantics, capacity and residual qualifiers conditionally.

### Tentative 04-vNext consequence

A future editorial pass may make explicit that **human-produced outputs are not exempt from bounded epistemic handoff discipline** merely because the channel is authenticated or the actor is authorized.

That does not require every human decision to carry a complex score. Lightweight categorical/structured qualifiers remain sufficient where they preserve the material distinction.

### Delta disposition

Candidate clarification within IF-S6/EHD guidance.  
No new mandatory kernel field at this stage.

---

## 8. IF-S11 external signal / incident peer capability — preserve, do not redesign

The current 04 already states that an external incident-signal / affected-scope mechanism is a concrete **IF-S11 peer capability** that EA can consume rather than reproduce, and that EA may also be needed where no incident or malicious participant exists.

This is the correct programme-independent boundary:

**external signal / incident capability ↔ EA qualification / requalification**

Both sides may be independently implemented and tested. The external mechanism owns its signal/lifecycle semantics; EA owns decision-scoped systemic qualification. Neither side gains action authority merely by emitting a signal, assessment or request.

### Delta disposition

**No generic architectural change required. Preserve the current peer-capability boundary.**

A later 04 editorial revision may make the bidirectionality easier to read while keeping every programme-specific owner, Theme number, lifecycle name or institutional mapping outside 04.

---

## 9. Downstream specialization rule

The change-control order is generic:

**Requirements baseline**  
→ **Requirements delta/review**  
→ **04 General Interfaces baseline**  
→ **04 General Interfaces delta/review**  
→ **programme/domain-specific mappings**

Therefore:

- a downstream application may specialize, map or narrow a reviewed 04 capability;
- a downstream application cannot create a new generic EA interface merely because its local programme needs it;
- current-state application profiles may be narrower than an ideal application profile;
- a downstream issue that reveals a genuine generic gap returns upstream to this 04 delta rather than silently changing 04 semantics.

---

## 10. Current delta determination

The post-baseline material reviewed through 24 September 2026 does **not** currently justify:

- O7;
- IF-S14;
- a seventh mandatory EHD kernel element;
- a mandatory DBC/ACC/MSCA/programme-specific vocabulary in the generic interface layer; or
- a new universal human-review or incident payload.

The strongest likely 04-vNext changes are presently **clarifications and conditional profile refinements**:

1. make effective-role drift preservable where material without treating observed function as authority;
2. make opportunity / admissibility / authority / execution separation visually explicit;
3. make per-action compliance versus aggregate/composed authorization explicit where the authority boundary is cumulative;
4. distinguish qualification-validity time from operational response time;
5. clarify that human review outputs can carry bounded assurance/capacity/residual qualification;
6. reinforce source-dependence / independent-corroboration preservation;
7. treat cumulative/aggregate action-history as a **conditional Composition-Critical profile element** where the authority rule is aggregate rather than per transaction, without adding it to the universal EHD kernel; and
8. preserve the current IF-S11 peer-capability relation while making generic bidirectionality easier to read.

This delta remains open and cumulative. New post-baseline interface findings should be appended here first. The 04 v0.5 Integrated baseline is not silently rewritten while review is active.

---

## 11. Input-interface contract working starting point — 30 September 2026

The owner-authorized [**EA Input Interface Contract v0.4**](./04_INPUT_INTERFACE_CONTRACT/04_INPUT_INTERFACE_CONTRACT_v0.4.md) ([preserved Word](./04_INPUT_INTERFACE_CONTRACT/04_Contrato_interfaces_entrada_EA_v0.4.docx)) is published **within 04** as the starting point for input-interface work. It is programme-independent and precedes any 05/05A projection. It does not specify EA outputs.

The contract preserves the 176 reviewed input bullets across O1–O6 / IF-S1–IF-S13 and proposes their component-level decomposition. It adds a reader guide, classification diagram, N01–N13, 17 recorded findings, 44 analytical adversarial cases, worked discovery/retrieval examples and one semantic profile represented through HTTP, a message queue and a file batch. These are specification and mapping artefacts, not executed adapters or empirical transport-equivalence results.

### Proposed input boundary

- A is the producer's functional product; its value goes to its operational consumer and is excluded from this EA handoff route.
- B preserves already-established meaning, support, coverage and limits about A, to the extent they are outside the functional product.
- C preserves a recognized, insufficiently characterized possibility that was not examined through an available path, with its existing exclusion reason or the honest absence of that reason.
- D preserves a recognized dependency beyond the declared effective determination boundary, with the existing limit/reason. Lack of control alone does not establish D; the communicated subset does not exhaust unknown residuals.
- Packaging does not change the producer frame. Capture/transport overhead is distinct from new epistemic computation. Missing reasons are not reconstructed.
- N13 allows a process to be declared **family not classified** instead of forcing it into the nearest family. This is independent of A/B/C/D; it does not add O7 or IF-S14 automatically.

### Integration work that remains open

| Item | Concrete work in 04 | Closure boundary |
|---|---|---|
| **H06 — exclusion of A** | Reconcile §2's EHD kernel, §8's local-output requirement, Appendix-A routes and §7/F9 consumers with the metadata-only input profile. Identify uses that remain unsupported without A. | Not closed by relabelling operational results as B or by publishing this contract. No claim that all F1–F9 uses remain sufficient. |
| **Topology terminology** | Align the producer-relative A/B/C/D definitions with the current topology, preserving the distinction between communicated D and unenumerated structural residual. | Explicit semantic review before promoting a successor baseline. |
| **O2 expression** | Explicitly map any natively available omitted catalogue/path/reason and out-of-scope dependency into the discovery profile; the existing seven O2 bullets do not enumerate these pieces fully. | Do not claim those components are already requested, generated or implemented; no new producer computation merely to populate them. |
| **Profile and route conformance** | Review producer-owned meanings and, for implementations, exercise adapters for preservation, missingness, duplicates, time, versions and burden. | Illustrative mappings and analytical cases are not execution evidence. |

**Disposition:** published working input-contract proposal and review starting point inside 04. The 04 v0.5 body and earlier controlled source semantics remain preserved. Publication adds this explicit delta and navigation; it is not promotion to an integrated successor, downstream adoption or closure of H06. The prior §10 determination is dated to 24 September and remains part of the review history.


---

## 12. Recognition guide and practical bidirectional map — Working Proposal — 2 October 2026

A new [**04 A/B/C/D Recognition Guide and Example EA Interface Map v0.1 — Working Proposal**](./04_EA_ABCD_RECOGNITION_AND_INTERFACE_MAP_v0.1_WORKING_PROPOSAL.md) has been added as a candidate successor direction for 04. It does **not** replace the v0.5 baseline and is not a promotion decision.

The proposed purpose of 04 is now made explicit in two parts:

1. **Recognition guide:** operationalize the canonical 00M A/B/C/D semantics enough to classify real interface assertions without treating field names as epistemic categories.
2. **Practical input/output example:** retain O1–O6 / IF-S1–IF-S13 as one worked EA interface map, with every included assertion assigned a producer-relative role or explicitly left PROFILE-DEPENDENT / UNRESOLVED.

This proposal also records a candidate disposition for the earlier **H06 — exclusion of A** tension. The metadata-only route remains legitimate where it is sufficient, but a future 04 successor should not impose a universal exclusion of A. A declared profile may use either:

- `A + eligible B/C/D → EA`, or
- `A_ref + eligible B/C/D → EA`.

A metadata-only profile must not claim support for a use that requires the value of A, and A must not be relabelled as B to pass through the route. The historical H06 finding remains valid for the older input-only proposal until a successor is explicitly reviewed and promoted.

The new proposal deliberately leaves the current 176-row decomposition as source material rather than claiming it has been fully revalidated under 00M v0.8. Promotion requires family-by-family review and at least one end-to-end input/output worked profile.

Related mechanism-to-requirements traceability is recorded separately in [**00M-A01 — Mechanism-to-Requirements Traceability v0.1 — Working Proposal**](./00M_A01_MECHANISM_TO_REQUIREMENTS_TRACEABILITY_v0.1_WORKING_PROPOSAL.md). That document is a traceability aid only and does not change the canonical S1–S14 / T1–T4 / H1–H6 / KPI basis.


---

## Auditoría realizada por Codex — IF04-VNEXT-AUD-001

**Fecha:** 6 de octubre de 2026. **Fuente:** commit `1d24b7bfe88fa366e6c619fa88f6f7904d1380db`, VNext blob `8c970a1785df5150cf1b128656e498c815a64dac`; 04 v0.5 blob `2b563c102f62d029c6037b47b047e4ac21755e5b`; Recognition Guide blob `63ceba1e68fb500b9b4f32226b1a1b9622705add`; Input Contract blob `de6c58c62ad70b3182085333106b41b63a9fef18`. **Lectura:** VNext completo, Recognition Guide completo, 00M §1 y 00M-A01 completo; pasajes de EHD/result/freshness/ownership en el baseline. Input Contract recuperado como referencia: **no lectura/auditoría íntegra de las 176 filas ni de sus 44 casos**. Misma identidad Codex; no independencia externa ni tests ejecutados.

### Instrucciones de Iván y relaciones

IVAN-20261006-START-SEQUENTIAL-AUDITS autoriza la publicación secuencial de auditorías en la VNext existente. Requirements VNext fue revisado antes de este paso. No se adquiere autoridad para incorporar deltas al baseline. 04 debe preservar las obligaciones S/T/H sin importar semánticas de Theme; 05 y 05A son consumidores posteriores. El Recognition Guide propone el futuro sentido de 04, mientras el Input Contract permanece fuente histórica y starting point, no baseline promovido.

| Hallazgo | Evaluación y evidencia | Estado |
|---|---|---|
| IF04-R1-F001 | §11 excluye A de la ruta metadata-only; el kernel de 04 §2 exige operational result/closure y el baseline reconoce H06 abierto. §12 y Recognition Guide §4 proponen A o A_ref condicionado al perfil, sin declarar cierre. | Tensión real entre perfiles, explícitamente reconocida; no contradicción resuelta por una nota ni promoción tácita. |
| IF04-R1-F002 | Recognition Guide R0–R7 y 00M §1 distinguen producer/process/question/scope/capability/time. Un dato puede ser A de un productor y B para una pregunta distinta; el sentido no lo fija la dirección de transporte. | Correspondencia conceptual positiva; clasificación por familia y assertion sigue pendiente. |
| IF04-R1-F003 | §6 aún dice «If a future 00I ... is committed», aunque Requirements VNext y el router ya enlazan 00I v0.5. §3/§4 enlazan 00G/00H v0.1 mientras las rutas actuales usan v0.4/v0.5. | Desfase temporal de este registro, no ausencia del escenario. Preservar originales y proponer precisión de época. |
| IF04-R1-F004 | §2 enumera tres clarification candidates; la nueva lectura Requirements incluye CAND-R4 sobre binding check-to-use. §6 trata ventanas, pero dos timestamps no demuestran que ejecución consuma el estado requalificado. | Adjudicar CAND-R4 como obligación de perfil/consumidor/actuation owner; no sumar un field universal por reflejo. |
| IF04-R1-F005 | §12 y Recognition Guide §8 mantienen el mapa176 sin revalidación general bajo 00M v0.8; §9 exige familia a familia y un ejemplo end-to-end. | Gate abierto. Las 19 filas ilustrativas no sustituyen una auditoría de 176 assertions. |
| IF04-R1-F006 | No añadir O7/IF-S14 se sostiene como control de namespace, no como demostración de que toda futura interacción esté cubierta. 00M-A01 diferencia mecanismo plausible de cumplimiento S/T. | Mantener esa limitación junto a «no new family»; cualquier fallo real vuelve a Requirements/04 VNext. |

**Navegación de la fuente:** 13 enlaces locales a 11 rutas distintas, presentes en el árbol. No se certifica transporte equivalente, implementación ni capacidad real de consumidores.

### Conversación de auditoría

**Codex, respuesta a H06:** el disposition candidato del 2 de octubre es coherente con que A siga siendo fuente A, pero no basta para cerrar H06. Para un perfil A_ref debe existir un binding verificable a productor/perfil/versión/instancia, semántica de missing/stale y declaración de qué decisiones requieren el valor. Si el consumidor no puede recuperar o interpretar ese valor, una referencia sintáctica no equivale a result preservation. No se pide copiar todo A en todas las rutas ni fabricar B para eludir la exclusión histórica.

**Codex, respuesta a §6:** la separación qualification-validity/response-window es necesaria documentalmente y está apoyada por T2/T4. Su suficiencia operacional exige el puente al estado realmente consumido; se remite a CAND-R4 sin afirmar que un campo temporal prueba ese puente.

## Propuestas quirúrgicas — IF04-R1, pendientes

### IF04-R1-DELTA-002 — H06: candidato de lectura del elemento4 para un successor

**Aplicado — autorización de Iván, 12 octubre 2026.** Cambio19 incorporado en `research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md`. Fuera de pendientes. El par y su ficha anteriores se conservan en Git, predecessor `9fb9421711521decde6843b04914a143a1f04c35`.

### Cobertura restante

Auditoría documental parcial: 176-row revalidation, Appendix-A route conformance, adapter execution, costo/latencia, estados de salida de F1–F9 y evidencia externa quedan abiertos. No se promueve ningún successor de 04.


---

## Quinta pasada — investigación externa, diferencial y reutilización

**Instrucción de Iván, 6 de octubre de 2026. Estado: contraste específico pendiente.** Esta quinta pasada se realiza después de las cuatro y queda dentro de esta misma VNext. No se crea otro expediente ni se incorporan propuestas a la fuente por esta anotación.

**Pregunta de este documento:** Contrastar interfaces generales con protocolos y planos de control actuales. Identificar qué transporte, estados y mecanismos de seguridad son reutilizables y qué semántica de calificación necesita un mapping explícito; no presentar una propuesta como protocolo desplegado.

Se fijarán trabajos primarios de FG-TIDA y de otras líneas relevantes, incluidos antecedentes y actualizaciones posteriores, con autor, versión, fecha y alcance realmente leído. Aquí se justificará qué coincide, qué diferencia podría sostenerse y qué pieza concreta conviene reutilizar, con sus condiciones de atribución, adaptación y compatibilidad.

El [mapa externo preparatorio](../../../governance/review/EP_EXTERNAL_RESEARCH_REVIEW_2026-10-06.md) aporta fuentes iniciales; no completa esta pasada. El [plan 1.6](../../../governance/CORPUS_REVIEW_PROCEDURE_2026-10-06.md#quinta-pasada--trabajos-externos-diferencial-y-reutilización) gobierna método y cierre. Las cuatro lecturas previas mantienen sus estados reales y se reabren si aparece evidencia que las afecte. Codex, mismo asistente de IA; anotación de alcance, sin independencia externa.


### Primer contraste preparatorio de infraestructura externa

**Auditoría realizada por Codex, 6 de octubre de 2026. Alcance parcial:** apartados de las especificaciones, sin tests de interoperabilidad.

[A2A 1.0.0](https://a2a-protocol.org/latest/specification/) ofrece tareas, comunicación y acceso definidos por el agente; [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) acota autorización por recurso/audiencia. Son candidatos de infraestructura y peer, con versiones/licencias por examinar en la pieza elegida.

**Juicio del documento:** reutilizar transporte/seguridad requiere conservar semántica del productor y el binding decisional; identificar esos mecanismos existentes tampoco prueba que el EHD propuesto tenga diferencial o esté implementado. El mapping, total burden y consumidores quedan pendientes. No se cambió un payload ni se ejecutó un SDK.


---

## Sexta pasada unificadora — preparación y continuidad

**Instrucción de Iván, 6 de octubre de 2026. Preparación registrada por Codex, mismo asistente de IA. Estado: pendiente de lanzamiento después de las cinco pasadas del corpus.** Esta anotación organiza el trabajo futuro; no declara una auditoría unificadora realizada ni cambia el estado de las lecturas anteriores.

**Pregunta de consolidación de este documento:** Conciliar el contrato general con 05/05A, perfiles y protocolos externos: éxito de transporte, identidad o autorización no sustituye calificación, binding semántico ni efecto.

Los hallazgos concretos se comentarán aquí y en las VNext de los documentos relacionados, conservando respuestas y desacuerdos. Se cotejarán las propuestas con la fuente actual y sus consumidores antes de presentar candidatos consolidados antes/después. La [sexta pasada del plan](../../../governance/CORPUS_REVIEW_PROCEDURE_2026-10-06.md#sexta-pasada-unificadora-y-consolidación) fija el lanzamiento y el método. Se preservan fuente, historia y decisión de Iván para incorporar cambios.


---

## Prioridades del plan de cambios — revisión del corte

**Revisión realizada por Codex, 6 octubre de 2026, mismo asistente de IA.** Se revisan las auditorías y propuestas ya registradas para valorar impacto esperado, riesgo y esfuerzo. La fuente pública del corte es `7500dd5ee05c1a5052a28d35a8cefaf2c530707f`; los viejos y pares anteriores permanecen íntegros. Esta revisión no completa las pasadas pendientes ni la sexta.

El [plan 1.11](../../../governance/CORPUS_REVIEW_PROCEDURE_2026-10-06.md#prioridad-de-cada-cambio--impacto-riesgo-y-esfuerzo) explica los criterios y el [listado completo](../../../governance/review/change-priorities-2026-10-06/priorities.json) conserva las fuentes y los pares. La prioridad sirve para preparar tandas de decisión; la incorporación depende de Iván y de las comprobaciones indicadas.

| Cambio | Prioridad / tanda | Impacto esperado | Riesgo | Esfuerzo | Estado |
|---|---|---|---|---|---|
| 19 · Condicionar cuándo un A_ref conserva el resultado | Primera · 3 — Contratos y protocolo de evaluación | Alto | Alto | Alto | Pendiente de decisión |

### Cambio 19 — Condicionar cuándo un A_ref conserva el resultado

**Impacto esperado: Alto. Riesgo: Alto. Coste/esfuerzo: Alto. Prioridad: Primera.** Permitir perfiles de referencia útiles sin fingir acceso al valor ni fabricar B.

**Qué podría quedar desactualizado o afectado:** Cambiar el kernel EHD puede afectar los 176 mappings, privacidad, permisos y decisiones que exigen resultado; una referencia unavailable no vale como A.

**Qué cuesta prepararlo:** Adjudicar H06, revisar perfiles full-result/metadata-only, consumers y correspondencia del contrato de entrada.

**Dependencias conocidas:** [04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md](04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md) · [04_EA_ABCD_RECOGNITION_AND_INTERFACE_MAP_v0.1_WORKING_PROPOSAL.md](04_EA_ABCD_RECOGNITION_AND_INTERFACE_MAP_v0.1_WORKING_PROPOSAL.md) · [04_INPUT_INTERFACE_CONTRACT_v0.4.md](04_INPUT_INTERFACE_CONTRACT/04_INPUT_INTERFACE_CONTRACT_v0.4.md) · [05_FG_TIDA_IDEAL_CROSS_THEME_INTERFACE_CONTRACTS_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md](../fg-tida/interfaces/05_FG_TIDA_IDEAL_CROSS_THEME_INTERFACE_CONTRACTS_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md) · [05A_FG_TIDA_CURRENT_STATE_CONFORMANCE_BRIDGE_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md](../fg-tida/interfaces/05A_FG_TIDA_CURRENT_STATE_CONFORMANCE_BRIDGE_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md). La lista es el mapa conocido para preparar la decisión, no certificación de todos los consumidores.

**Estado y condición:** Pendiente de decisión. Conciliar contrato y consumidores. H06, 176 filas y ejemplos de acceso/freshness/binding pendientes; successor y controles por perfil, sin promover baseline.

**Viejo y nuevo:** el par literal sigue en [la entrada anterior](04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md#if04-r1-delta-002--h06-candidato-de-lectura-del-elemento4-para-un-successor); el viejo tiene una coincidencia en [la fuente actual](04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md), blob `2b563c102f62d029c6037b47b047e4ac21755e5b`. Localizar el viejo no prueba compatibilidad de la propuesta ni autoriza incorporación.


---

## Recepción de 01J y significado de D — contraste cruzado

**Auditoría realizada por Codex, mismo asistente de IA, 6 de octubre de 2026.** Se leyó completo01J y se cotejó con00M§§1.4–1.5 y su ejemplo de telemetría. La correspondencia signalling/EHD debe conservar tanto un residual efectivo como un campo no establecido, sin convertirlos automáticamente en lo mismo. No se propone nuevo EHD/O#/IF-S ni se certifican todos los adapters por esta lectura.

[01J VNext](01J_VNext.md) conserva el relato, contraejemplos propios y pares68/69/70, con impactoAlto/riesgoAlto/esfuerzoMedio/prioridadPrimera. Misma regla en prosa, síntesis y esquema; cotejar campos materiales y consumidores antes de decidir. No se aplicó ninguna propuesta ni se transformó la relectura en auditoría independiente. Quinta específica de01J realizada en alcance declarado; segunda material y sexta global permanecen abiertas. [Evidencia](../../../governance/review/Signalling-full-2026-10-06/evidence.json).


---

## Revisión a fondo de los planes de cambio — 6 octubre 2026

**Evaluación realizada por Codex, mismo asistente de IA, para que una persona pueda decidir.** Se revisan el plan, sus motivos de auditoría, pares literales, impacto, riesgo, esfuerzo y dependencias; no es la sexta pasada científica global ni acredita el cierre de las cinco. Fuente de este cotejo: commit `03db21016d6a0831a43d7a99d3640854ab549777`, [documento propietario](04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md), blob `2b563c102f62d029c6037b47b047e4ac21755e5b`. Los registros anteriores y sus viejos completos permanecen íntegros.

La valoración actual distingue una mejora documental de una modificación conceptual o de contrato. **Candidato para revisión documental significa preparado para leer y decidir, no autorizado para incorporar.** Los originales siguen en sólo lectura; no se ejecuta ninguno de estos pares.

| Cambio | Calidad/estado actual | Impacto esperado | Riesgo | Esfuerzo | Prioridad |
|---|---|---|---|---|---|
| 19 | Cambio acoplado; no listo; Pendiente de decisión | Alto | Alto | Alto | Primera |

**Cambio 19 — Cambio acoplado; no listo.** A_ref sólo conserva el resultado si el receptor puede resolver e interpretar la referencia aplicable. Una cita sintáctica no cierraH06.

**Beneficio esperado:** Permitir perfiles de referencia útiles sin fingir acceso al valor ni fabricar B. **Riesgo concreto:** Cambiar el kernel EHD puede afectar los 176 mappings, privacidad, permisos y decisiones que exigen resultado; una referencia unavailable no vale como A. **Coste de preparar y mantener:** Adjudicar H06, revisar perfiles full-result/metadata-only, consumers y correspondencia del contrato de entrada.

**Localización actual:** viejo completo 1 coincidencia(s); texto propuesto 0 coincidencia(s), fuente actual completa. No se interpreta una cita o una subcadena del encabezado como modificación aplicada.

**Condición y orden de decisión:** Seleccionar perfil/successor; binding productor/perfil/versión/instancia, missing/stale y decisiones que requieren el valor. Examinar176 filas y 44 casos pertinentes; registrar excepciones. Revisar junto con 16, 43. La decisión concreta de Iván sigue siendo necesaria para incorporar; publicar esta evaluación no la sustituye.

[Visión conjunta y tandas en EP README VNext](../../../architectural-contributions/ecosystem-positioning/README_VNext.md#revisión-a-fondo-de-los-planes-de-cambio--6-octubre-2026). Mantener tres niveles de README, fuentes congeladas, resultados y binarios. Reorganización, nueva campaña, experimentos e incorporación canónica permanecen fuera de esta entrega.


---

## Relación material con funciones y taxonomía — 6 octubre 2026

**Codex, mismo asistente, contraste nuevo de evidencia.** Fuente `f7d8ed0846b301617197ade855d5237cbd2280f9`;03partes 1–3 completas,ArticleIVpartes 1–2 completas como procedencia y Foundation 1.1A/ § §2/3.4/3.5 focales. No otra firma independiente ni nueva ejecución.

Lectura completa de 03F3/F4/F8/ §5: califican operational result/claim yproducen statement/envelope acotados sin transferir autoridad. Elkernel genérico debe preservar lo relevante para elreceptor; A_ref sólo sirve conbinding/resolución/interpretación delperfil. Esta evidencia textual amplíaIF04-R1-F001,pero no cierra 19/H06,176assertions otests delInputContract. A/B/C/Dde 00M gobierna lectura actual sinrevalidar mapas/controles congelados.

Elorigen delcontraste está en [03 Functional VNext](03_FUNCTIONAL_VNext.md) y [Foundation VNext](01_FOUNDATIONAL_VNext.md). Allí se conserva laversión/fuente,explicación humana ylímites. Las demás lecturas previas no se repiten como si fueran nuevas; quinta ysexta mantienen sus estados reales. Canon,programas y resultados intactos.


---

<a id="ola4-integracion-00i-00j"></a>



## Propuestas aplicadas retiradas

Por autorización de Iván del 12 octubre 2026 se retiran las fichas completas de cambios ya incorporados: textos, títulos, justificaciones, valoraciones y filas de prioridad. Las auditorías y las propuestas pendientes permanecen. Las decisiones y fichas completas se consultan en la [predecesora de esta limpieza](https://github.com/dakleyer/structural-awareness-contributions/blob/884e892a6fe1d0deffea493931c9fc5acf8e0258/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md).



<details>
<summary>Historial de las propuestas incorporadas</summary>

<a id="if04-r1-delta-001--referencia-temporal-a-00i"></a>
<a id="cambio-18--actualizar-la-referencia-de-04-a-00i-existente"></a>
<a id="ola-4--coherencia-de-escenarios-internos-y-rutas-de-interfaces"></a>
<a id="pasaje-1--6-delta-disposition"></a>
<a id="cierre-de-ola-4--aplicado"></a>
<a id="bloques-aplicados-retirados"></a>

Las fichas retiradas se conservan completas en la [edición anterior](https://github.com/dakleyer/structural-awareness-contributions/blob/884e892a6fe1d0deffea493931c9fc5acf8e0258/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_VNEXT_REVIEW_AND_DELTA_v0.1_DRAFT.md). Los enlaces anteriores siguen llevando a este historial.

</details>


## Aplicación completa autorizada — 12 octubre 2026

Iván acepta y autoriza incorporar las propuestas pendientes concretas. Se cotejan los viejos con main y se aplica exclusivamente cada par vigente; las auditorías permanecen. Las fichas incorporadas salen de pendientes, con su predecessor Git identificable.

| Cambio | Finalidad | Fuente aplicada | Estado |
|---|---|---|---|
| 19 | Condicionar cuándo un A_ref conserva el resultado | research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md | Aplicado |

H06 conserva sus obligaciones de revisión end-to-end: el texto aprobado permite una referencia sólo cuando el receptor resuelve e interpreta el valor necesario a tiempo. No convierte las176filas en conformes ni los44casos en integraciones verificadas.



## Third independent review — input-contract edition custody and proposals 101–102, 14 October 2026

The isolated reviewer sealed the following first custody comparison of the current input-contract Markdown with its original publication. The current dated B/C amendment is retained. The issue is the remaining wording that describes the living Markdown as an unchanged reproduction of the original Word. This warrants edition-caption clarification, not restoration of the earlier B/C interpretation or regeneration of the original assets.

This contract was already published within the 04 layer and linked in this existing cumulative 04 dossier. Its source, Word, diagrams and publication manifest remain one material input-contract unit here; no separate VNext is created. Source blob `de6c58c62ad70b3182085333106b41b63a9fef18`; preserved Word blob `d597a31c5f085119faa570a0b93d96c8f00ff4d1`, SHA-256 `831dc4b6f1b728da246ea51efcf3a31825b03745ad3966fc3ab512deaa3f6768`. The coordinator checked both complete before passages as unique, both proposed passages as absent, the current N04 amendment and the unchanged Word hash.

**Proposal 101** changes only the HTML custody comment: impact Low, risk Low, effort Low. **Proposal 102** changes only the visible Conservation paragraph: expected impact Medium, risk Low, effort Low. Both have priority After and belong to the same edition-clarification wave. Existing opening notices already identify the semantic amendment, so these captions follow substantive source/receiver work. The original reviewer rates the combined custody clarification Medium; this finer ranking does not rewrite that first judgement. Exact pairs, benefits, dependencies and Iván's named GO remain in the plan; nothing is applied.

The first record was sealed at `2026-10-14T21:19:32.094094+00:00`. Markdown SHA-256 `aa0863e21b4907d6e69855f62a1b443eeaaec11ffd377f9e1768b15abe624665`; original JSON snapshot SHA-256 `7840c27cc54cc058618f76ab99c432e9b71509c1890fb3c9bb5a7f3cdf0dba6f`. It reports actual XML/text comparison and PNG viewing, with Word-page and SVG rendering still pending; it does not claim rendered equivalence. Its source-exposure disclosure remains visible in the original text below.

<details>
<summary>Original independent custody judgement and both complete literal pairs</summary>

# First scoped judgement: input-contract custody status

Sealed 2026-10-14T21:19:32.094094+00:00. Phase A; whole source/receiver cohort incomplete.

The current Markdown contains dated semantic amendments. The preserved approved Word and original Markdown retain the previous contract, so the current literal unchanged-reproduction claim requires clarification. The complete original body text is accounted comparatively, but Word rendering remains unread. This is a custody correction, not reversal of the current B/C amendment.

Current location: research/ecosystem-awareness/baseline/04_INPUT_INTERFACE_CONTRACT/04_INPUT_INTERFACE_CONTRACT_v0.4.md; blob de6c58c62ad70b3182085333106b41b63a9fef18. Each before passage occurs exactly once.

Complete current before, line 1:

```html
<!-- Approved v0.4 Word body reproduced below in document order. -->
```

Complete proposed after:

```html
<!-- Preserved approved v0.4 Word body forms the historical base; the current Markdown includes the explicitly dated semantic amendments identified below. -->
```

Complete current before, line 17:

**Conservación:** a continuación se reproduce íntegro el cuerpo del Word aprobado, en español, con sus tablas y diagrama. Sus declaraciones de estado corresponden a la revisión previa a esta publicación. Esta publicación añade rutas y un registro en el delta; no atribuye ejecuciones ni cierra incompatibilidades. El [manifiesto](./PUBLICATION_MANIFEST.json) identifica los archivos y el snapshot de origen. Los nombres de los campos del ejemplo de transporte son ilustrativos.

Complete proposed after:

**Conservación:** el Word aprobado, en español, con sus tablas y diagrama, se conserva íntegro como fuente histórica. El Markdown actual parte de ese cuerpo y contiene las enmiendas semánticas fechadas e identificadas en esta página; por ello no es una reproducción literal inalterada del Word. Las declaraciones de estado del cuerpo histórico corresponden a la revisión previa a su publicación. El [manifiesto](./PUBLICATION_MANIFEST.json) identifica los archivos originales y el snapshot de origen; sus hashes describen esa publicación histórica y no certifican las modificaciones posteriores del Markdown. Se conservan las rutas y el registro del delta. No se atribuyen ejecuciones ni se cierran incompatibilidades. Los nombres de los campos del ejemplo de transporte son ilustrativos.

Impact Medium; risk Low; effort Low. Preserve original assets and the dated manifest unchanged. Benefit: honest authentication and navigation between original publication and current amendments. Cost: two local status edits; no regeneration. Acceptance: unique literal matches, original hashes preserved, current amendment/field IDs/links preserved, no execution or incompatibility-closure claim. Ivan’s named wave/passages GO is required; nothing applied.

The JSON freezes exact identities, supporting original/current clauses and contemporaneous reading/exposure records. A later A23 audit execution-record exposure is disclosed there; it contributes no input-contract evidence.


</details>


## Unified restoration candidates 15 October 2026

The [independent unified plan](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1_VNext.md#unified-restoration-plan-15-october-2026) re-evaluates these existing proposals against their current sources and receivers. The passages below are complete current preparations, pending their stated decision gates. Earlier alternatives and audits remain visible.


### Existing candidate 101

Current Markdown itself contains explicit dated semantic amendments; unchanged-reproduction comment is misleading. Preserve Word/graphics/manifest bytes.

**Impact / risk / effort:** Bajo / Bajo / Bajo. **State:** Pending named exact Ivan GO; additional gates in plan apply

**Source:** [research/ecosystem-awareness/baseline/04_INPUT_INTERFACE_CONTRACT/04_INPUT_INTERFACE_CONTRACT_v0.4.md](https://github.com/dakleyer/structural-awareness-contributions/blob/89273f548f6b5ed8f7e0576040f615b5653ffaf6/research/ecosystem-awareness/baseline/04_INPUT_INTERFACE_CONTRACT/04_INPUT_INTERFACE_CONTRACT_v0.4.md), blob `de6c58c62ad70b3182085333106b41b63a9fef18`. Dependencies: preserve original Word, historical MD, diagram and manifest bytes with original hashes; retain current semantic amendment and actual field IDs/source anchors; resolve final existing owner and return routes after source baseline; no new owner collection; Ivan named wave/passages GO before incorporation; Companion proposal 102; publish the two custody descriptions consistently.

**Text before — complete current passage (1).**

``````text
<!-- Approved v0.4 Word body reproduced below in document order. -->
``````

**Text after — complete proposal.**

``````text
<!-- Preserved approved v0.4 Word body forms the historical base; the current Markdown includes the explicitly dated semantic amendments identified below. -->
``````

This is the same pending proposal, with its unified-review assessment, rather than another action under an alias. The complete earlier record remains above. Apply only an explicitly selected pair/wave; preserve every other source byte and its recorded freezes, evidence and results. [Joint plan and acceptance checks](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1_VNext.md#unified-restoration-plan-15-october-2026).


### Existing candidate 102

Current dated amendment and historical manifest require an honest original-vs-current custody explanation; no reversal of B/C correction or rendered-parity assertion.

**Impact / risk / effort:** Medio / Bajo / Bajo. **State:** Pending named exact Ivan GO; additional gates in plan apply

**Source:** [research/ecosystem-awareness/baseline/04_INPUT_INTERFACE_CONTRACT/04_INPUT_INTERFACE_CONTRACT_v0.4.md](https://github.com/dakleyer/structural-awareness-contributions/blob/89273f548f6b5ed8f7e0576040f615b5653ffaf6/research/ecosystem-awareness/baseline/04_INPUT_INTERFACE_CONTRACT/04_INPUT_INTERFACE_CONTRACT_v0.4.md), blob `de6c58c62ad70b3182085333106b41b63a9fef18`. Dependencies: preserve original Word, historical MD, diagram and manifest bytes with original hashes; retain current semantic amendment and actual field IDs/source anchors; resolve final existing owner and return routes after source baseline; no new owner collection; Ivan named wave/passages GO before incorporation; Companion proposal 101; publish the two custody descriptions consistently.

**Text before — complete current passage (1).**

``````text
**Conservación:** a continuación se reproduce íntegro el cuerpo del Word aprobado, en español, con sus tablas y diagrama. Sus declaraciones de estado corresponden a la revisión previa a esta publicación. Esta publicación añade rutas y un registro en el delta; no atribuye ejecuciones ni cierra incompatibilidades. El [manifiesto](./PUBLICATION_MANIFEST.json) identifica los archivos y el snapshot de origen. Los nombres de los campos del ejemplo de transporte son ilustrativos.
``````

**Text after — complete proposal.**

``````text
**Conservación:** el Word aprobado, en español, con sus tablas y diagrama, se conserva íntegro como fuente histórica. El Markdown actual parte de ese cuerpo y contiene las enmiendas semánticas fechadas e identificadas en esta página; por ello no es una reproducción literal inalterada del Word. Las declaraciones de estado del cuerpo histórico corresponden a la revisión previa a su publicación. El [manifiesto](./PUBLICATION_MANIFEST.json) identifica los archivos originales y el snapshot de origen; sus hashes describen esa publicación histórica y no certifican las modificaciones posteriores del Markdown. Se conservan las rutas y el registro del delta. No se atribuyen ejecuciones ni se cierran incompatibilidades. Los nombres de los campos del ejemplo de transporte son ilustrativos.
``````

This is the same pending proposal, with its unified-review assessment, rather than another action under an alias. The complete earlier record remains above. Apply only an explicitly selected pair/wave; preserve every other source byte and its recorded freezes, evidence and results. [Joint plan and acceptance checks](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1_VNext.md#unified-restoration-plan-15-october-2026).


## Literal plan check 15 October 2026

Review by Codex AI assistant, 15 October 2026, against published main `0aa9718afb40ba917ce21a45f20b4dfd7e73d925`. This is a new reading by the same assistant, not an additional independent auditor.

**Pairs checked here: 101,102.** Both complete old/new publication descriptions match the source. Their joint proposed meaning distinguishes the preserved Word/manifest/diagram edition from dated living Markdown amendments. Neither pair changes those binaries or recalculates the historical manifest. Both remain one companion decision after edition/return-route reconciliation.

Complete old and proposed blocks remain above; they were not replaced by this receipt. The [joint plan check](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1_VNext.md#literal-plan-check-15-october-2026) records the selected92variant,33pairs across ten existing VNext, the48-file custody scope and the actual conditions still open. Published review is complete; source incorporation remains pending its named decision.


### Application 101 — 15 October 2026

**Applied; removed from the pending queue.** Iván authorised incorporation of the reviewed literal plan. Applied 1 complete literal replacement to `research/ecosystem-awareness/baseline/04_INPUT_INTERFACE_CONTRACT/04_INPUT_INTERFACE_CONTRACT_v0.4.md`; resulting source blob `1bbc76f673d79e3b5bb52117aeeb3d68af0d5387`. Each step has an exact inverse: every byte outside its approved old/new unit is identical. The complete earlier before/after and audit remain application history, not pending work. No campaign, run, result or code was changed.


### Application 102 — 15 October 2026

**Applied; removed from the pending queue.** Iván authorised incorporation of the reviewed literal plan. Applied 1 complete literal replacement to `research/ecosystem-awareness/baseline/04_INPUT_INTERFACE_CONTRACT/04_INPUT_INTERFACE_CONTRACT_v0.4.md`; resulting source blob `407a009999326cd051cb26e003ad78f8cf8e3162`. Each step has an exact inverse: every byte outside its approved old/new unit is identical. The complete earlier before/after and audit remain application history, not pending work. No campaign, run, result or code was changed.


**Verified application commits — 06_attribution_and_editions:** [101](https://github.com/dakleyer/structural-awareness-contributions/commit/b6a4ba78bb7b5135dcdc7da71fd6d1821f54963c), [102](https://github.com/dakleyer/structural-awareness-contributions/commit/29c1d0da83c333348787944540ca99462515c03b).


## Owner authorised application complete 15 October 2026

**Applied and verified:** 101, 102. Iván authorised the reviewed plan on15 October2026. The current proposal queue for these items is empty; the older audits and complete old/new pairs remain their dated application history.

The source and actual step commits are recorded in the application receipts above. Every approved replacement preserved all other source bytes; the source/output check was repeated against the final composed main tree. [Joint application record](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1_VNext.md#owner-authorised-application-complete-15-october-2026).


## Execution reaudit 15 October 2026

Re-read101/102 with the current semantic amendment and original publication description. The two caption changes do not replace the original Word, diagram, frozen Markdown or manifest, and do not promote v0.4 over current integration ownership. The actual approved pair replay and full source-prefix/suffix comparison pass; every earlier literal block in this owning VNext remains present. The applied state is now also correct in the effective registry and CSV. [Joint execution re-audit](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1_VNext.md#execution-reaudit-15-october-2026).


## Historical interface reception — 15 October 2026

Reviewer A read the complete 1,869-line 04 v0.5 body and compared all three current v0.4 bodies line by line, reading their differing blocks. All 78 historical units received clause-specific judgments. Renaming S1–S13 to IF-S1–IF-S13 preserves thirteen interface families, O1–O6 and F1–F9 while separating interface labels from requirements and DAOS challenges. Identity, authority, attestation, appraisal, capacity, privacy, records, population and response retain their owners. Theme numbers remain in v0.4 and 05/05A; their removal from the general body does not remove those functions.

The fourth EHD element survives: current line 99 accepts a source-bound reference only if the receiving profile can resolve and interpret it at decision time. An unavailable, stale or insufficiently bound reference retains UNKNOWN and cannot support uses needing the value. The line 9 notice still leaves H06 open for input contracts and EHD/F9 uses; historical reception does not settle that substantive tension.

Current A/B/C/D corrections retain result/basis, characterised reserve, uncharacterised exploration and effective evaluation barrier, together with provenance/process/question/scope/time. Earlier definitions remain lineage, without automatic theorem or empirical transfer. ICR conditions are retained and strengthened: maintainer-declared materiality is identified; route and aggregations are declared before execution; later-discovered aggregation is a mapping defect. A distinct mapping reviewer and a material objection still block sufficiency. Nondeterministic tests retain distribution/dispersion; the original three classes remain alongside adversarial assertion. A simulated boundary is not independent interoperability.

Competing intents retain the same decision/resource-time binding and owner precedence. Continuity/re-entry remains conditional and creates no universal hierarchy, O7, IF-S14 or actuation authority. IF-S2 at line 758 directly says EA consumes authority and neither originates grants nor decides legal standing, reinforcing the Charter receiver chain. No source restoration follows. The [03 owner](03_FUNCTIONAL_VNext.md#historical-functional-architecture-reception--15-october-2026) and [Foundation owner](01_FOUNDATIONAL_VNext.md#continued-foundation-and-charter-lineage-reception--15-october-2026) record both relationships.



## Historical interface custody and semantic reception — 15 October 2026

D read the complete 1,038-line current input contract, its 176 rows across 19 families and all 58 changed historical units. The original field IDs and row literals remain. Original Word, SVG, PNG and historical Markdown identities match the historical manifest, while the amended current text keeps its dated semantic amendment. The two objects answer different identity questions; the historical manifest is not recast as a hash for the amended current body.

The B/C corrections and custody descriptions are legitimate receiving changes. No field, option or explanatory reason from the examined unit history needs blind restoration. This retention judgement does not admit every classification or close H06/F9, the stated A-exclusion question or O2. Those remain visible in their source contracts. No programme or result was executed or altered by this reading.


## Historical contract and review reception — 15 October 2026

B's completed prose-control reading confirms the distinction between generic 04 semantics and programme-specific 05/05A mappings. The current A_ref route keeps unavailable, stale and unbound values as UNKNOWN; H06 end-to-end reconciliation remains a real requirement. Retiring applied navigation/editorial dossiers does not settle that contract question or reactivate an older alternative.

The two visible ./PUBLICATION_MANIFEST.json strings inside the preserved 101/102 input-contract before/after material are literal source-relative context. Their named source is 04_INPUT_INTERFACE_CONTRACT; operative owner links reach the current contract 407a0099 and its manifest 3934ed2b. Both actual receivers were read. Rewriting the quoted URLs would falsify the complete old/proposed passages, so no such patch is proposed. The current input-contract semantics and 176-row conditional map retain their own review limits. The [baseline consolidation](./README_VNext.md#historical-reception-and-restoration-decisions--15-october-2026) records the cross-document decision.


## Taxonomy audit and literal candidates — 26 October 2026

**Audit by Codex AI assistant, for human review; baseline `1b5a07f916d3f65cf467628e2bec5b13b769a029`.** This is the existing cumulative owner VNext. The [cross-corpus taxonomy assessment](https://github.com/dakleyer/structural-awareness-contributions/blob/main/architectural-contributions/ecosystem-positioning/README_VNext.md#additional-nomenclature-semantic-and-taxonomy-audit--26-october-2026) explains the common axes, public sources, counter-readings, priorities and remaining H06 integration question. The private terminology email guided the question; unpublished glossary entries are not available and are not reconstructed or published.

**What holds:** producer meaning, evidence, judgment, authority, capacity, timing and actual effects retain different owners and states. The following prose candidates make existing distinctions legible; they do not create another glossary, event schema or audit VNext. Related receptors are Foundation, IF-S5/S6, 01K/component, 05A and the DDS reader route as linked in the common assessment. Changes remain proposals; no source text or old audit is removed.

**H06 remains open.** The current general EHD includes operational result/producer verdict, whereas [Input Contract N02](https://github.com/dakleyer/structural-awareness-contributions/blob/1b5a07f916d3f65cf467628e2bec5b13b769a029/research/ecosystem-awareness/baseline/04_INPUT_INTERFACE_CONTRACT/04_INPUT_INTERFACE_CONTRACT_v0.4.md#n02-mantener-a-fuera-de-la-entrada) excludes the functional A value. The source explicitly retains this integration gap. Its resolution needs a named route/ownership decision; neither TAX26-04 nor TAX26-05 removes it or permits relabelling A as B. High impact / High semantic-integration risk / effort not yet estimable. Preserve the two routes until their relationship is agreed.

### TAX26-04 — Make human-review evidence interpretable at IF-S6

**Status:** PROPOSED, NOT APPLIED. **Priority:** First. **Expected positive impact:** High. **Risk:** Low. **Effort:** Low.

**Current source/location:** [research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md](https://github.com/dakleyer/structural-awareness-contributions/blob/1b5a07f916d3f65cf467628e2bec5b13b769a029/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md#L978) · IF-S6, Boundary. Source blob `02f4c9712d1b4be76a7c18a98452ee133a069661`. The complete old passage below matches once in this baseline; no source change is made by this card.

**Finding and benefit:** The current evidence-considered input and outcome/reconciliation input are too compressed to explain what was actually observed. Expand their reading without adding mandatory EHD fields or changing interface payloads.

**Evidence:** https://github.com/FG-TIDA/themes/issues/16#issuecomment-6302053285 ; https://github.com/FG-TIDA/themes/issues/16#issuecomment-5715075656

**Risk and cost:** The receiving reader must retain the source's case/profile/time/authority limits. The edit is prose only; an implementer must not turn its distinctions into a new mandatory schema or silently regrade historical evidence. Effort includes checking current source, related dictionary/interface/reader passages and all incoming links. No repeated campaign or runtime migration is needed for this exact pair.

**Dependencies / order:** No source-schema, oracle or frozen-result change. Apply only after Iván selects this literal pair.

**Texto antes — complete current passage**

````markdown
Human oversight owns human capacity and intervention. EA consumes human-capacity state as one dependency among many. Human approval does not retroactively validate an upstream world model. Repeated escalation, review and evidence requests also consume finite human attention in the extended human-agent system; EA may therefore identify the human channel itself as capacity-binding or Type-1-amplifying without taking ownership of the human decision.
````

**Texto después — complete proposed passage**

````markdown
Human oversight owns human capacity and intervention. EA consumes human-capacity state as one dependency among many. Human approval does not retroactively validate an upstream world model. Repeated escalation, review and evidence requests also consume finite human attention in the extended human-agent system; EA may therefore identify the human channel itself as capacity-binding or Type-1-amplifying without taking ownership of the human decision. Where a human-review profile uses them, distinguish evidence available, evidence presented, human notice and assessed comprehension; presentation or notice alone does not establish comprehension. Keep the recorded decision, execution acknowledgement, confirmed intervention and independently observed effect separate.
````

**Acceptance and Iván's decision:** Promote only on Iván's GO naming this pair or its explicitly selected wave. Reconfirm literal old-text uniqueness and the owning source version, preserve the exact predecessor, apply this replacement only, and verify the full inverse/diff, related reader/consumer routes and public readback. The original source, frozen cases, all other bytes, enums, schemas, outputs and history remain unchanged. This audit does not supply that incorporation GO.

### TAX26-05 — Scope the meaning of appraisal at IF-S5

**Status:** PROPOSED, NOT APPLIED. **Priority:** Next. **Expected positive impact:** Medium. **Risk:** Low. **Effort:** Low.

**Current source/location:** [research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md](https://github.com/dakleyer/structural-awareness-contributions/blob/1b5a07f916d3f65cf467628e2bec5b13b769a029/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md#L880) · IF-S5, Generic role. Source blob `02f4c9712d1b4be76a7c18a98452ee133a069661`. The complete old passage below matches once in this baseline; no source change is made by this card.

**Finding and benefit:** Entitled to be relied upon can be misread as a general authorization. Name the appraisal policy and claim scope while preserving the distinct receiving judgment and decision owner.

**Evidence:** https://github.com/FG-TIDA/use-cases/issues/20#issuecomment-6301163175 ; https://github.com/FG-TIDA/themes/issues/16#issuecomment-5872506565

**Risk and cost:** The receiving reader must retain the source's case/profile/time/authority limits. The edit is prose only; an implementer must not turn its distinctions into a new mandatory schema or silently regrade historical evidence. Effort includes checking current source, related dictionary/interface/reader passages and all incoming links. No repeated campaign or runtime migration is needed for this exact pair.

**Dependencies / order:** No source-schema, oracle or frozen-result change. Apply only after Iván selects this literal pair.

**Texto antes — complete current passage**

````markdown
Checks whether evidence/records/claims are entitled to be relied upon and produces explicit appraisal or rejection outcomes. This aligns with evidence-appraisal patterns such as RATS appraisal.
````

**Texto después — complete proposed passage**

````markdown
Appraises evidence, records or claims against the declared appraisal policy and claim scope, and produces explicit appraisal or rejection outcomes. This aligns with evidence-appraisal patterns such as RATS appraisal. The appraisal result is an input to the receiving decision; it does not itself grant authority for that decision or establish the execution outcome.
````

**Acceptance and Iván's decision:** Promote only on Iván's GO naming this pair or its explicitly selected wave. Reconfirm literal old-text uniqueness and the owning source version, preserve the exact predecessor, apply this replacement only, and verify the full inverse/diff, related reader/consumer routes and public readback. The original source, frozen cases, all other bytes, enums, schemas, outputs and history remain unchanged. This audit does not supply that incorporation GO.


## 5 December 2026 — Authorized wave 1–2: receiving question and executable support

**Decision:** Iván authorized the worked 00M/04 connection and its DDS executable check in this chat ("Adelante, adelante con uno y dos, por favor"). Article D3 revision is outside this wave. **State:** exact pairs prepared for incorporation.

**Review by OpenAI Codex (same assistant, not an independent reviewer).** Logic: the receiving question is fixed before projection; an aggregate answer, diagnostic vector and source-owned re-entry target have different information needs. Evidence/relations: reuse the unchanged A22 model, the current 00M factorization and 04 conditional EHD profile; [00M source review](./00M_VNext.md) and [DDS receiving review](../DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1_VNext.md). Editing: additive units preserve every prior source byte and heading. Human reading: one worked progression replaces a universal field-minimum claim with three concrete questions; six P-signature bits remain distinct from the six EHD kernel elements.

**Impact:** High — joins the explanation, existing interface contract and inspectable counterexamples. **Risk:** Low–Medium — no schema or frozen fixture changes; a reader could overgeneralize finite support or mistake it for independent ICR acceptance, so the receiving source names the model class and A.4 gate. **Effort:** Medium — source mapping, executable adverse controls, regression checks and review maintenance. **Priority:** First; one coupled wave.

**Evidence:** 18 new unittest cases and the existing 68 A22 tests pass locally. The support enumerates 64 existing A22 states and four authored stable/change/requalified/different-source cases. Same local positives can conceal a changed basis; a qualified projection preserves the declared answer and exact re-entry target. The original 379 count, frozen artifacts and source program stay unchanged. These checks do not close D3 C1/C2 or a full independent ICR.

**Predecessor:** the complete review and each old source unit remain at [the exact base](https://github.com/dakleyer/structural-awareness-contributions/tree/3dca288580c20480581c67a21f3a8998a17f5cb0). Preserve every prior review entry; the new wave alone is retired to an anchored receipt after incorporation.

### I1 — task-specific acceptance method in existing Appendix A

**Location:** `research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md`; addition immediately after the complete existing unit below.

**Texto antes — complete literal current unit**

````text

- **Disclosure and burden.** Did the route remain within the declared disclosure boundary and was its material operational burden observed?
````

**Texto después — complete proposed unit**

````text

- **Disclosure and burden.** Did the route remain within the declared disclosure boundary and was its material operational burden observed?

### A.5.4 Fix the receiving question before testing a projection

State the receiving question in the ICR before selecting material qualifiers. Recovering a current result, preserving its diagnosis and identifying the basis to revisit after change are different tasks. [00M §4.1.1](./00M_ABCD_AND_MATHEMATICAL_PLAUSIBILITY_v0.8_RESEARCH_NOTE.md#411-worked-example-answer-diagnosis-and-requalification) works through this distinction using the existing A22 model and a bounded material-change example.

| Declared receiving task | Preservation check |
| --- | --- |
| Recover the current answer. | States producing the same payload give the same answer to the independently fixed question. A conjunction answer need not reveal its whole diagnostic vector. |
| Recover the diagnostic state. | The receiver can distinguish the relevant satisfied and unsatisfied requirements; a single aggregate answer cannot substitute for that declared diagnosis. |
| Identify re-entry after material change. | The receiver can identify the affected source-owned basis and versions, and distinguish a pending review from completed requalification. An unchanged local verdict is not a substitute for that information. |

Test a proposed projection by holding the declared model and receiving question fixed, grouping cases by delivered payload and seeking a pair with different required responses. Preserve a discovered pair as evidence of the missing distinction. The [local checker](../gate-diagnostic/interface_task_sufficiency.py) and [18 regression tests](../gate-diagnostic/test_interface_task_sufficiency.py) implement this bounded check, including redacted material qualification and separate authority. Their tuple projection illustrates existing conditional qualifiers; it introduces no new EHD wire fields or universal qualifier minimum.

These are model-level supporting checks in the [DDS instrument route](../DDS_CANONICAL_METHOD_INDEX_v0.1.md#14-select-the-method-profile-and-its-instruments). An ICR conclusion additionally requires the entry conditions, named distinct reviewer and declared route of A.3–A.5.3. The executable example supplies neither independent adapter review nor permission to execute a receiving action.

````

**Verification/order:** publish these exact pairs first; then incorporate the authorized units together, verify inverse preservation and unchanged unrelated blob IDs, run the two test sets, and read back the public result. ICR independent review remains a separate requirement.
