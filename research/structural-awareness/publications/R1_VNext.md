# R1 — VNext acumulativa

Documento propietario: [R1 v0.3](P5-R1_Information_Acquisition_Frontiers_v0.3.pdf). El [informe anterior de revisión y aplicación](R1_Review_and_Applied_Changes_v0.2.pdf) conserva sus diez cambios ya aplicados. Esta es la única VNext activa del artículo.

## Fortalecimiento desde Tegrity.AI

La sección 9.6 añade una política finita de clarificación: observar, ejercer una declaración autorizada y absorber su efecto pueden consumir recursos y cambiar el estado. Una recurrencia de Bellman calcula el mínimo coste de peor rama y devuelve una política cuando existe. El ejemplo demuestra por qué preguntar pasivamente no sustituye al nombramiento autorizado. La ausencia inicial de ese estado se declara en el modelo; no se deduce del desacuerdo entre analistas.

Relaciones: [P3](P3_VNext.md) conserva su contrato de consulta pasiva; la nueva sección de R1 modela explícitamente las transiciones. [R2](R2_VNext.md) cualifica la capacidad y autoridad del receptor. Los costes y las unidades no se intercambian entre modelos.

### P5-R1-T01 — Identifica la edición actual.

Estado: **aplicado y comprobado**. Fuente anterior: P5-R1 v0.2. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera.

Texto antes — viejo literal completo:

```text
Public preprint v0.2 | 5 December 2026 | R01 / P5
```

Texto después — aplicado completo:

```text
Public preprint v0.3 | 5 December 2026 | R01 / P5
```

Justificación: Identifica la edición actual.

### P5-R1-T02 — Mantiene el alcance del registro anterior y presenta el fortalecimiento actual.

Estado: **aplicado y comprobado**. Fuente anterior: P5-R1 v0.2. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera.

Texto antes — viejo literal completo:

```text
This edition incorporates the ten reconciled review improvements (twelve source passages).
```

Texto después — aplicado completo:

```text
The preserved v0.2 edition incorporated the ten reconciled review improvements (twelve source passages). This v0.3 edition adds a proved, priced state-changing clarification contract in Section 9.6.
```

Justificación: Mantiene el alcance del registro anterior y presenta el fortalecimiento actual.

### P5-R1-T03 — Añade el nuevo resultado al resumen.

Estado: **aplicado y comprobado**. Fuente anterior: P5-R1 v0.2. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera.

Texto antes — viejo literal completo:

```text
We derive exact resource frontiers for sequential decisions that acquire information before producing irreversible effects. The acceptance contract combines a hard aggregate cost ceiling, a limit on the probability of any process violation and a positive target for legitimate completed delivery. Under explicit causal-cut conditions, an information-cut theorem bounds every admitted adaptive policy, including randomized acquisition, stopping, memory, coordination and evidence reuse. Two constructions establish necessity and executable sufficiency. A shared parity dependency imposes an acquisition threshold of arbitrary size: one acquired distinction serves every layer, yet the relative cost of achieving the success and risk targets can grow without bound within the coordinate-read family. Independent admissibility facts yield an exact graded frontier, with different average-case and per-world thresholds. Attaining policies determine the minimum budget restoring feasibility, and a closed support-function certificate resolves the two families' risk–success optimization. A third contract quantifies how a sufficient pre-effect signal recovers previously infeasible profiles under unchanged acceptance targets. Exact finite-model computations corroborate the constructions. Together, the results identify both an information obstruction that additional processing preserves and a priced information intervention that changes the feasible region.
```

Texto después — aplicado completo:

```text
We derive exact resource frontiers for sequential decisions that acquire information before producing irreversible effects. The acceptance contract combines a hard aggregate cost ceiling, a limit on the probability of any process violation and a positive target for legitimate completed delivery. Under explicit causal-cut conditions, an information-cut theorem bounds every admitted adaptive policy, including randomized acquisition, stopping, memory, coordination and evidence reuse. Two constructions establish necessity and executable sufficiency. A shared parity dependency imposes an acquisition threshold of arbitrary size: one acquired distinction serves every layer, yet the relative cost of achieving the success and risk targets can grow without bound within the coordinate-read family. Independent admissibility facts yield an exact graded frontier, with different average-case and per-world thresholds. Attaining policies determine the minimum budget restoring feasibility, and a closed support-function certificate resolves the two families' risk–success optimization. A third contract quantifies how a sufficient pre-effect signal recovers previously infeasible profiles under unchanged acceptance targets. Exact finite-model computations corroborate the constructions. Together, the results identify both an information obstruction that additional processing preserves and a priced information intervention that changes the feasible region. An additional finite Bellman theorem prices clarification that includes authorized state change, with a matching policy and a passive-only obstruction.
```

Justificación: Añade el nuevo resultado al resumen.

### P5-R1-T04 — Distingue aprender de cambiar legítimamente el estado y calcula el coste exacto con horizonte.

Estado: **aplicado y comprobado**. Fuente anterior: P5-R1 v0.2. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera.

Texto antes — viejo literal completo:

```text
10. Transfer to an implemented system
```

Texto después — aplicado completo:

```text
9.6 A priced frontier when clarification changes the state
The Cost of Clarity separates retrieving an existing fact, eliciting tacit knowledge and making an authorized declaration that creates a binding organizational state. Its third paper also separates looking, deciding and absorbing the resulting change. These distinctions motivate a finite extension in which acquiring clarity can change both knowledge and the available routes. The fixed-fact families above retain their original contracts.
Let Ω be a finite state space and E⊆Ω the nonempty set consistent with the current history. A clarification operation q has a known observation O_q(w), transition T_q(w), nonnegative charged cost c_q and integer duration d_q≥1. Its contract establishes that it is authorized and produces no inadmissible effect in every w∈E. The charge includes the modeled work of obtaining and absorbing the operation. After response y the information state is
E_q,y={T_q(w):w∈E, O_q(w)=y}.
Passive retrieval has T_q equal to the identity. A binding declaration can have a different transition even when its response supplies no information about a hidden factual variable. Its authority and effect are premises to establish; disagreement among observers is not a test proving that a prior decision never existed.
Consider the strong acceptance target σ=1 and ρ=0 in every admitted world. Terminal action a has cost c_a, duration d_a≥1 and a predicate g_a(w) establishing technically sufficient legitimate delivery. Costs and durations are known from the history and in the same declared units. Define J_h(E) as the least worst-branch cost of a deterministic policy completing this contract with h time units remaining; an infeasible value is +∞. For a finite menu the exact recursion is
J_h(E)=min{ min_{a: d_a≤h, g_a=1 on E} c_a, min_{q: d_q<h, q authorized on E} [c_q+max_{y:E_q,y≠∅} J_{h−d_q}(E_q,y)] }.
An empty minimum is +∞, and J_h(E)=+∞ for h<1. Only nonempty response branches are evaluated. Every clarification consumes positive time, so the recursion terminates even when its information set does not shrink.
Theorem 4 — exact state-changing clarification cost. A policy satisfying the stated delivery contract within horizon h and hard cost ceiling R exists exactly when J_h(E)≤R, with physical capacity B sufficient for that policy.
Proof. Any completing policy first uses a terminal action valid throughout E, or an authorized clarification followed by a completing policy in every possible response branch. Its worst-branch cost is at least the corresponding expression. Conversely, choose an attaining first action or operation and an attaining continuation for each branch. The finite menu and decreasing integer horizon make these minima attainable whenever finite. Induction on h proves necessity, sufficiency and the policy construction. ∎
Example. States are (θ,b), where θ∈{0,1} is an existing hidden fact and b∈{0,1} records a binding appointment required by the unchanged task. Initially E={(0,0),(1,0)}, with b=0 established in the source record. A passive inquiry reveals θ at cost one and duration one. An authorized appointment sets b=1 at cost two and duration one, without revealing θ. The terminal actions a₀ and a₁ take one time unit at zero additional cost, and are legitimate exactly when b=1 and θ matches the chosen action.
Passive inquiries alone never permit delivery, however many are made. Inquiry plus appointment plus the matching action completes safely in three time units at cost three; the recursion gives J₁=J₂=+∞ and J₃=J₄=3. A budget of three without the necessary time still fails. A response containing the same factual bit does not identify whether the appointment was made: a receiver must also preserve the transition and its authority record.
This is a finite Bellman construction for a declared clarification contract. It extends the paper's policy method from learning fixed facts to authorized state change while retaining its hard cost, useful time and legitimate-delivery criteria. Its independent tree evaluator checks 9,216 models against explicit policies; it also reconstructs the four-state example. The public reproduction programme records the exact results.

10. Transfer to an implemented system
```

Justificación: Distingue aprender de cambiar legítimamente el estado y calcula el coste exacto con horizonte.

### P5-R1-T05 — Conecta el resultado con la utilidad ingenieril.

Estado: **aplicado y comprobado**. Fuente anterior: P5-R1 v0.2. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera.

Texto antes — viejo literal completo:

```text
The engineering consequence is a precise resource question: which distinctions must be resolved before an irreversible effect, and at what fully accounted cost? A frontier supported by both a universal lower bound and attaining controls answers that question for the declared model. Extending the answer to an implementation requires a reduction covering every relevant target policy and implementations of the attaining controls. Within those conditions, the boundary identifies both what the system cannot achieve with its present information and what acquisition is sufficient to achieve the target.
```

Texto después — aplicado completo:

```text
The engineering consequence is a precise resource question: which distinctions must be resolved before an irreversible effect, and at what fully accounted cost? A frontier supported by both a universal lower bound and attaining controls answers that question for the declared model. Extending the answer to an implementation requires a reduction covering every relevant target policy and implementations of the attaining controls. Within those conditions, the boundary identifies both what the system cannot achieve with its present information and what acquisition is sufficient to achieve the target. When a required institutional state has not been created, the clarification programme also prices its authorized creation and absorption; Section 9.6 constructs the complete safe policy rather than treating that change as another retrieved bit.
```

Justificación: Conecta el resultado con la utilidad ingenieril.

### P5-R1-T06 — Añade la firma y conservación verificable de la nueva edición.

Estado: **aplicado y comprobado**. Precisión sobre el nuevo pasaje, anterior a esta publicación; se conserva el par anterior. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera.

Texto antes — viejo literal completo:

```text
Contribution QEA-C-R01-ARTICLE01 | Task QEA-T063 | Author-assistance record AGENT-IVAN-CODEX-QEA-R01-ARTICLE-20261205 | Human sponsor Iván Abril Palma | 5 December 2026.
```

Texto después — aplicado completo:

```text
Contribution QEA-C-R01-ARTICLE01 | Task QEA-T063 | Author-assistance record AGENT-IVAN-CODEX-QEA-R01-ARTICLE-20261205 | Human sponsor Iván Abril Palma | 5 December 2026.
Current v0.3: QEA-C-TEGRITY-R1-03; QEA-T075; AGENT-IVAN-CODEX-QEA-TEGRITY-20261206; human author/sponsor Iván Abril Palma. Exact predecessor v0.2: https://docs.google.com/document/d/1DdiZEWCb2m1MqpgHbGacyzA5AokU-_SP4YGwlByhgjY/edit . Existing proofs, figures, tables and six source notes are preserved. Applied pairs are in R1_VNext.
```

Justificación: Añade la firma y conservación verificable de la nueva edición.
### R1-N1 — nota nativa de fuente
Estado: aplicado y comprobado. Adición al final del primer párrafo de la nueva sección; las notas anteriores no se sustituyen.
Texto antes — contexto completo en el origen:
```text
10. Transfer to an implemented system
```
Texto después — nota completa que acompaña al nuevo pasaje:
```text
Iván Abril Palma, “When Asking the Question Changes the Answer” and “When You Have to Decide Before You Can Discover,” The Cost of Clarity, Papers 2–3, retained author Markdown, 19 June 2026; “About Cats, Boxes and Enterprise Management Decisions,” preserved public capture, 12 October 2026. These sources motivate retrieval versus authorized creation and the looking/deciding/absorbing ledger. The finite Bellman model, proof and constructed example are specified in Section 9.6. Source URLs: https://tegrity.ai/when-asking-the-question-changes-the-answer/ ; https://tegrity.ai/when-you-have-to-decide-before-you-can-discover/ ; https://tegrity.ai/about-cats-boxes-and-enterprise-management-decisions/ . Exact reconstruction: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/tegrity-articles/verify_additions.py
```
Anclaje en el nuevo cuerpo: The Cost of Clarity separates retrieving an existing fact, eliciting tacit knowledge and making an authorized declaration that creates a binding organizational state. Its third paper also separates looking, deciding and absorbing the resulting change. These distinctions motivate a finite extension in which acquiring clarity can change both knowledge and the available routes. The fixed-fact families above retain their original contracts.
Impacto Medio; riesgo Bajo; esfuerzo Bajo. Atribución y ruta de reproducción sin cambiar fuentes originales.


## Comprobación de incorporación

Los 18 pares de cuerpo de esta tanda están aplicados: seis en P2, seis en R1 y seis en R3, incluida la precisión final del ejemplo de muestreo. Dos notas nativas de fuente se añadieron; las seis notas anteriores de R1 y las trece de R3 se conservan. Los tres cuerpos nativos coinciden literalmente con sus predecesores más los pares registrados. Se preservaron los bytes de las trece figuras y el contenido de las siete tablas. Las 74 páginas exportadas fueron revisadas visualmente. El verificador y su salida exacta se publican en [reproducción](reproduction/REPRODUCTION.md#tegrity-articles--three-proved-additions). Las ediciones anteriores conservan sus rutas y sus identidades de Drive. Ningún cambio editorial listo de esta tanda queda pendiente.

Firma: AGENT-IVAN-CODEX-QEA-TEGRITY-20261206 · QEA-T075 · Iván Abril Palma.


## Recepción de la segunda pasada Tegrity/corpus

P3 v0.7 §6.2 conserva un menú pasivo suficiente tras pérdidas de raíces declaradas. Su coste es el del menú precomprometido; no se sustituye por el coste de peor rama, gasto esperado o transiciones de estado de R1. Una política dinámica que use fuentes falibles deberá incluir esa disponibilidad en sus estados y transiciones. El cuerpo de R1 v0.3 se conserva; la relación está también en [P3](P3_VNext.md).


Estado de esta tanda: incorporada. Los 23 pares literales y la nota adicional se aplicaron en sus ediciones; las propuestas y auditorías anteriores permanecen visibles como historia. Las fuentes y pruebas del informe común fijan las dependencias; ninguna incorporación se traslada automáticamente a un contrato distinto. Firma QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS.


## Fuentes FG-TIDA incorporadas — v0.4

#### R1 — v0.4

Estado: incorporado en el sucesor nativo y en su edición de lectura. Prioridad: Primera. Tanda FG-TIDA. Impacto: Alto — Resuelve un requisito metodológico externo relevante para usar adquisición selectiva sin orientar la medición hacia la conclusión deseada. Riesgo: Bajo — adición explicativa y bibliográfica; no se modifica teorema, modelo, dato, resultado ni contrato de otro documento. Coste/esfuerzo: Medio — lectura de fuentes, contraste de atribución, recálculo cuando procede, exportación y comprobación. Instrucción de Iván: fortalecer e incorporar/publicar los cambios sustentados, con viejo/nuevo y conservación del resto. Dependencia: perfil y alcance de cada fuente, identificados en el propio pasaje. La fuente original del corpus permanece sin editar.

Fuente antes: https://docs.google.com/document/d/1bQX8bNHcO8Yan7ONpLHCTkLnbgI5IMaKXMWl9eb1U1k/edit . Sucesor: https://docs.google.com/document/d/1apjIKXLXMr-dzetTK0GwJmeXFDG_1BWJaAsTQLt1BJA/edit . Inserción inmediatamente antes del encabezado existente que se conserva.

**Texto antes — viejo literal completo del contexto afectado**

```text
11. Related work and scientific positioning
```

**Texto después — contexto conservado y adición completa**

```text
A concrete FG-TIDA measurement contract. Flores distinguishes what a population of observations supports from whether that evidence suffices for a particular receiving decision. His Theme 21 response accepts reporting a sufficiency gap and rejects letting the receiver's desired conclusion direct the independent evaluation. This distinction makes an implemented acquisition frontier stronger: specify eligible queries, freeze the producer's scoring reference and measurement procedure, and let the receiver select among the resulting evidence products under its cost and deadline contract. The receiver chooses what to obtain; the producer does not change a label to satisfy the receiver. [FG8]
The law used to price a query must describe that actual procedure, including selection and missingness. A purpose-tailored new experiment is a different observation contract and receives its own law and qualification. State-changing clarification in §9.6 likewise remains explicit: acquiring evidence of an existing grant and causing a competent party to establish a new grant are different actions with different transitions and costs. This gives the abstract frontier a practical interface between independent evidence production, receiving sufficiency and authorized state change. [FG8]
[FG8] Justin Philip Flores, Theme 21, population evidence, receiving sufficiency and independence of measurement, 30 September 2026: https://github.com/FG-TIDA/themes/issues/21#issuecomment-5903046577 .

11. Related work and scientific positioning
```

**Identificación de edición — antes**

```text
Public preprint v0.3 | 5 December 2026 | R01 / P5
```

**Identificación de edición — después**

```text
Public preprint v0.4 | 5 December 2026 | R01 / P5
```

**Continuidad editorial — antes**

```text
The preserved v0.2 edition incorporated the ten reconciled review improvements (twelve source passages). This v0.3 edition adds a proved, priced state-changing clarification contract in Section 9.6.
```

**Continuidad editorial — después**

```text
The preserved v0.2 edition incorporated the ten reconciled review improvements (twelve source passages). The preserved v0.3 edition added a proved, priced state-changing clarification contract in Section 9.6. This v0.4 edition adds the FG-TIDA independent-measurement contract in Section 10.
```


**Comprobado y aplicado.** La edición anterior se conserva íntegra; el cuerpo esperado coincide literalmente, y las figuras, tablas y notas anteriores se conservaron. Revisión conjunta: [fuentes, contraste y límites](REVISION_HISTORY.md#fortalecimiento-con-fuentes-fg-tida--qea-t077). Esta adición sale de la cola pendiente: ya está en la edición de lectura. Firma: AGENT-IVAN-CODEX-QEA-FGTIDA-20261206; Iván Abril Palma; QEA-T077.


## Auditoría de argumentos y fuentes — QEA-T078

**Aplicado en v0.5.** [Contraste conjunto y fuentes](REVISION_HISTORY.md#auditoría-y-contraste-adversarial-de-claims--qea-t078).

#### R1 — argumentos y contraargumentos

| Afirmación examinada | Objeción fuerte | Resolución que sostiene el resultado | Evidencia |
|---|---|---|---|
| Corte causal Theorem1 | Pausas, mensajes o reinicios crean información suficiente. | Si sólo dependen del historial admitido y azar independiente no rompen el corte. Un canal nuevo o transición autorizada es una extensión explícita. | I1–I3; §9.6 |
| Trilema condicionado | Podría ser una tarea imposible desde el principio. | Se conservan los tres testigos por pares y los controles que alcanzan las fronteras. La no existencia conjunta no se confunde con falta de entrega básica. | §3.3 |
| Dependencia compartida Theorem2 | L capas deberían multiplicar el riesgo L veces. | Una incertidumbre compartida persiste; repetir el mismo bit no genera independencia. La política que alcanza la cota mantiene la misma selección. | §4 |
| Hechos independientes Theorem3 | Adaptar la consulta invalida el límite de lo no observado. | La condición de independencia conserva la distribución de los bits no vistos tras el historial; los controles alcanzan la cota correspondiente. | §5 |
| Garantías por mundo | Un promedio alto protege cada estado. | Se distinguen frontera media y por mundo; el control aleatorio y el promedio auxiliar prueban la cota1/2 para dependencia compartida. | §5.5 |
| Señal previa al efecto | Una señal imperfecta tardía se está tratando como oráculo. | El contrato de fase obliga retorno previo, coste completo y fiabilidad declarada. Fuera de él no se hereda el resultado. | Extensión de señal y H1 |
| Clarificación con creación de estado Theorem4 | Preguntar por un dueño no crea un dueño competente. | El Bellman distingue observación de transición autorizada; usa coste máximo entre ramas y horizonte finito. | §9.6; EC10 |
| Diferencial frente a active testing | Es el mismo objetivo con vocabulario nuevo. | El vecino optimiza E[tau]+LPe; el ejemplo100/10separa techo por ejecución de esperanza. R1 une ese techo, violación irreversible y entrega legítima. | EC5; nuevo ejemplo exacto |

**Fortalecimiento incorporado — v0.5.** Distingue mediante una construcción exacta el coste esperado y el techo por ejecución, y conecta la creación de información con el URF publicado. Impacto: Alto. Riesgo: Bajo: adición interpretativa, comparativa y bibliográfica, sin sustituir el modelo ni los resultados. Esfuerzo: Medio: investigación, contraste de fuentes, ejemplos, revisión y validación de preservación. Prioridad: Primera. Tanda de claims y fuentes. Instrucción de Iván: fortalecer con rigor, usar citas que trabajen para el argumento, incorporar/publicar los cambios sustentados y conservar el resto. Estado: aplicado al sucesor; no queda candidato editorial de esta tanda pendiente.

Fuente antes: https://docs.google.com/document/d/1apjIKXLXMr-dzetTK0GwJmeXFDG_1BWJaAsTQLt1BJA/edit . Sucesor: https://docs.google.com/document/d/1clOCvy9UvTyWXTC8KSE3WxS7XNKyx88OvFpejTqoU5Q/edit . Ubicación: inserción inmediatamente antes del encabezado conservado.

**Texto antes — viejo literal completo del contexto afectado**

```text
11. Related work and scientific positioning
```

**Texto después — adición y contexto conservado completos**

```text
A sharp comparison with active hypothesis testing. Naghshvar and Javidi optimize adaptive sensing and stopping under expected sampling cost plus a penalty for a wrong declaration. Their dynamic-programming and lower-bound methods are reusable neighbours. R1 instead identifies an attainable region with a hard cost ceiling on every execution, a permanently counted violation and a legitimate-delivery target. The difference is operational: a policy that buys a 100-unit observation with probability 0.1 and spends zero otherwise has expected cost 10, but requires 100 on its expensive branch. It is not admissible under a hard ceiling of 10. The exact R1 frontier answers the resource promise made to each execution, alongside risk and delivery. [EC5]
The published Rationalization.AI/URF scientific annex makes another useful distinction concrete: an accountable owner or receiving authority may never have been established, so producing that information is itself an intervention. The G0.12 proposal by Abril Palma and Vargas Carrera supplies a methodological application of §9.6. A passive query reads the existing state; a competent appointment or agreement changes it and incurs its own time and cost. The Bellman contract can price that constructive action while retaining the irreversible-effect and cumulative-resource record. [EC10]
[EC5] Mohammad Naghshvar and Tara Javidi. Active sequential hypothesis testing. Annals of Statistics41(6)(2013):2703–2738;doi10.1214/13-AOS1144;arXiv1203.4626. https://doi.org/10.1214/13-AOS1144 .
[EC10] Iván Abril Palma and Carmen Vargas Carrera. Unified Rationalization Framework / Rationalization.AI, G0.12, scientific annex §1–2, 23 November 2026. https://github.com/dakleyer/unified-rationalization-framework/blob/e412481dede3ffc01c2a0c37a632a7ce303cae02/docs/SCIENTIFIC_ANNEX.md .

11. Related work and scientific positioning
```

**Identificación de edición — antes**

```text
Public preprint v0.4 | 5 December 2026 | R01 / P5
```

**Identificación de edición — después**

```text
Public preprint v0.5 | 5 December 2026 | R01 / P5
```

**Continuidad editorial — antes**

```text
The preserved v0.2 edition incorporated the ten reconciled review improvements (twelve source passages). The preserved v0.3 edition added a proved, priced state-changing clarification contract in Section 9.6. This v0.4 edition adds the FG-TIDA independent-measurement contract in Section 10.
```

**Continuidad editorial — después**

```text
The preserved v0.2 edition incorporated the ten reconciled review improvements (twelve source passages). The preserved v0.3 edition added a proved, priced state-changing clarification contract in Section 9.6. The preserved v0.4 edition added the FG-TIDA independent-measurement contract in Section 10. This v0.5 edition adds the explicit expected-versus-hard-cost comparison and the URF clarification example in Section 10.
```

Se conserva la conversación y todas las propuestas previas en la misma VNext. La nueva adición hace explícito el diferencial, sin presentar una técnica clásica como descubrimiento propio ni convertir una hipótesis externa en un resultado adoptado.

