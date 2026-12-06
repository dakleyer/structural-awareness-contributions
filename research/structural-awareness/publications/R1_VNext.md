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



## Tres revisiones completadas — QEA-T079 — v0.6

**Estado: APLICADO.** Continúa la única VNext de este artículo. Se preserva todo el expediente anterior. Las tres instrucciones de Iván se resuelven por separado: fuentes IMSV, auditoría de dictámenes previos y una nueva lectura adversarial. [Revisión conjunta](REVISION_HISTORY.md#tres-revisiones-integradas--qea-t079).

### Evidencias IMSV y utilidad en este artículo

Hace ejecutable el contraste ex ante entre observar y crear estado. La referencia y el desarrollo completos están incluidos en el texto aplicado, con origen, estado y pasajes de uso. La fuerza científica viene del argumento y su evidencia; el foro identifica una aplicación y su procedencia.

### Auditoría de las auditorías anteriores

| Dictamen de origen | Contraexamen | Resolución | Pasaje cotejado |
|---|---|---|---|
| Revisión v0.2/T078: corte causal y frontera alcanzada | ¿Sólo se compara con políticas débiles o se cobra varias veces el mismo dato? | La lectura conserva historias colectivas, reutilización completa y controles que alcanzan las cotas compartida/independiente. La separación media/por mundo y coste máximo/esperado permanece. Una nueva referencia no reemplaza esos controles. | §§3–7 y apéndices |
| T075: Bellman con creación autorizada de estado | ¿La reparación cambia silenciosamente la tarea y valida retrospectivamente el pasado? | La tarea y sus alternativas se fijan antes. El Bellman distingue observación, transición y terminal; el testigo cuesta3y necesita3unidades de tiempo. La nueva aplicación enlaza el registro previo y posterior de la contribución TG4.2/Law as Code. | §9.6, Theorem4; transferencia antes de §11 |

### Nueva pasada de argumentos y contrargumentos

| Objeción más fuerte | Prueba decisiva | Resultado defendido |
|---|---|---|
| Evidencia aprendida o creada después del efecto | Sellar el historial previo y el tiempo de retorno/creación autorizado. | La política se compara bajo la información realmente disponible; la reparación demuestra un nuevo recorrido, no otra lectura del pasado. |
| Aumentar éxito relajando la tarea o escondiendo coste de una rama | Mantener objetivo/violación/entrega y cobrar todas las ramas del Bellman. | La política que alcanza la cota es un testigo constructivo bajo el mismo contrato. |

### Incorporación quirúrgica

**Impacto esperado:** Alto. **Riesgo:** Bajo. **Esfuerzo:** Medio. **Prioridad:** Primera. **Tanda:** QEA-T079. **Estado:** aplicado en v0.6. Beneficio: Hace ejecutable el contraste ex ante entre observar y crear estado. Riesgo material: atribuir a un foro una validación que corresponde al argumento, o confundir versiones/medidas; se conserva el estado de cada fuente y se revalida el texto junto con sus receptores. El coste incluye releer fuentes, comprobar el retorno de enlaces, preservar y revisar las siete ediciones. Decisión: Iván autorizó fortalecer, incorporar y publicar; no se activan experimentos ni se envían contribuciones institucionales.

**Ubicación:** inmediatamente antes del encabezado literal siguiente en la edición de origen v0.5.

**Texto antes — completo del contexto afectado**

```text
11. Related work and scientific positioning
```

**Texto después — completo, aplicado**

```text
From a frozen decision to a constructive clarification policy

The author's OECD Law as Code contribution of 17 September 2026 and the TG4.2 R1 method (§4.5, 12 November 2026) supply a concrete transfer problem: an unresolved applicability condition may require a factual observation, a competent determination, or both. Freeze the decision, initial record, admissible alternatives, deadline and complete acquisition charges before clarification. Theorem 4 then supplies the strongest form of the result: an attaining policy when the contract is feasible, and a lower-bound certificate when it is not. Preserve the pre-request state and the authorized transition separately; a later appointment is evidence of a changed state, not retrospective evidence that the earlier policy already had it. A proposed improvement must exhibit the new observation or authorized transition, price every response branch and complete legitimate delivery in time. The same record can test the claimed frontier and the repair that attains it.
[IM5] Abril Palma, I. OECD Law as Code — when rule applicability depends on unresolved context (technical contribution sent 17 September 2026); Candidate TG4.2 R1, §4.5 (12 November 2026). Public technical context: https://github.com/FG-TIDA/themes/issues/13#issuecomment-5585387513 . Public URF G0.12: https://github.com/dakleyer/unified-rationalization-framework/tree/e412481dede3ffc01c2a0c37a632a7ce303cae02 .

11. Related work and scientific positioning
```

**Identificación de edición — antes**

```text
Public preprint v0.5 | 5 December 2026 | R01 / P5
```

**Identificación de edición — después**

```text
Public preprint v0.6 | 5 December 2026 | R01 / P5
```

**Continuidad de edición — antes**

```text
The preserved v0.2 edition incorporated the ten reconciled review improvements (twelve source passages). The preserved v0.3 edition added a proved, priced state-changing clarification contract in Section 9.6. The preserved v0.4 edition added the FG-TIDA independent-measurement contract in Section 10. This v0.5 edition adds the explicit expected-versus-hard-cost comparison and the URF clarification example in Section 10.
```

**Continuidad de edición — después**

```text
The preserved v0.2 edition incorporated the ten reconciled review improvements (twelve source passages). The preserved v0.3 edition added a proved, priced state-changing clarification contract in Section 9.6. The preserved v0.4 edition added the FG-TIDA independent-measurement contract in Section 10. The preserved v0.5 edition added the explicit expected-versus-hard-cost comparison and the URF clarification example in Section 10. This v0.6 edition adds the frozen-decision and constructive clarification transfer from the OECD Law as Code and TG4.2 work.
```

Recepción cruzada: P1 conserva la pregunta; P2 el testigo de ruta; P3 la consulta y certificado; P4 la vigencia; R1 el coste y la transición; R2 la contribución cualificada; R3 el aviso y la respuesta. Las siete VNext registran sus dos lados; ningún receptor hereda una garantía distinta por enlazar el resultado.

Firma: AGENT-IVAN-CODEX-QEA-THREE-REVIEWS-20261206; Iván Abril Palma; QEA-T079; SYNC-20261206-QEA-THREE-REVIEWS. Dos lecturas seriales del mismo agente; no se cuentan como nuevos revisores independientes.


## Investigación de ResearchGate — QEA-T080

La lectura encuentra reutilización ya incorporada. Se documenta el encaje y no se fabrica una nueva edición ni un par redundante.

**Lectura y relación:** La fuente The Minimal Information a Transformation Needs y The Map and the Flow ya están materialmente desarrolladas por §9.6: información fija, aclaración con cambio autorizado, coste duro, plazo y capacidad física. No se añade otra proposición para cobrar una preparación obligatoria: puede representarse como una operación inicial de la misma recurrencia. Frente a V5 de P3, la diferencia importa: su historia es pasiva; la operación de R1 puede crear el estado de nombramiento que el contrato exige. No hay un nuevo par de edición porque no falta ese resultado.

**Fuentes contrastadas y juicio específico**

- [The Map and the Flow](https://www.researchgate.net/publication/407973135_The_Map_and_the_Flow): R1 ya tiene transiciones autorizadas y Bellman exacto. No duplicar el desarrollo. El punto nuevo para P1 es inspeccionar la captura que precede al mapa, con un par vacío explícito.
- [The Minimal Information a Transformation Needs](https://www.researchgate.net/publication/407307834_The_Minimal_Information_a_Transformation_Needs): R1 ya distingue consultas pasivas y nombramientos con efecto. Añadir una tarifa fija a la misma recurrencia sería una consecuencia inmediata, no otro resultado diferencial. Se registra esta reutilización ya incorporada sin generar una edición redundante.
- [The Magic Sphere Paradox](https://www.researchgate.net/publication/393884587_The_Magic_Sphere_Paradox_The_Physical_Necessity_of_Infinite_Mathematics_and_the_Finitude_of_Physical_Law_in_any_Universe): No importar el salto E_count=E_total: un coste positivo de contar no prueba que contar agote todo el presupuesto. La compactness de primer orden tampoco prueba esa identidad física. El ejemplo de calendario aporta una obstrucción constructiva sin depender de ese salto.
- [Computational Exergy](https://www.researchgate.net/publication/393842421_Computational_Exergy_A_Unified_Framework_of_Kolmogorov_Complexity_and_Shannon_Entropy): No sustituir suficiencia decisional por compresión. K no es en general computable; una longitud de código no demuestra utilidad para r. No convertir bits a energía, minutos o causalidad sin modelo adicional. La contabilidad propuesta se hace en unidades del recurso real.

[Inventario y revisión de las 22 entradas y 27 enlaces PDF](REVISION_HISTORY.md#investigación-de-researchgate--reutilización-concreta-para-los-siete-artículos). Los números cuentan registros y versiones, no auditorías independientes. Las fuentes y sus límites se explican con nombre, pasaje y receptor.


### Comprobación y atribución de esta revisión

Antes literal y localización comprobados contra la fuente nativa vigente de T079, que coincide íntegra con el cuerpo verificado de la publicación d60c012f534b93bb11cdd89c157d56dc8ca03bfb. Las propuestas mantienen el texto anterior completo, son adiciones y no modifican fuentes, ecuaciones, resultados, figuras, notas ni programas existentes. Se conserva el predecesor exacto de esta VNext en el commit anterior; la nueva sección se añade al final.

No hay otro teorema por cambiar el nombre a un coste ya incluido en J. Revisión serial de AGENT-IVAN-CODEX-QEA-RESEARCHGATE-20261206, QEA-T080; no nueva auditoría de otro agente. Autor y responsable: Iván Abril Palma. SYNC-20261206-QEA-RESEARCHGATE.


## Recepción de la incorporación ResearchGate — QEA-T081

P3 v0.11 ya incorpora V5 para historias pasivas retenidas. R1 v0.6 conserva el problema más general de aclaración con cambio autorizado; no se transforma una operación que crea estado en una observación histórica. Los siete pares preparados de T080 se incorporaron en sus cinco propietarios; no hay otro cambio de texto pendiente para este receptor. [Registro completo](REVISION_HISTORY.md#incorporación-de-las-propuestas-de-researchgate--qea-t081). QEA-T081, AGENT-IVAN-CODEX-QEA-RG-PUBLISH-20261206, Iván Abril Palma.


## Mensaje central y diferencial al comienzo — QEA-T082

**Revisión del propósito:** Se contrastaron I1–I3, Theorems 1–4 y §13. Las fronteras se sostienen con cotas para todas las políticas admitidas y controles que las alcanzan. La entrega legítima bajo coste duro y riesgo de proceso es una pregunta diferente de seleccionar una consulta suficiente en P3.

El bloque de apertura entrega tres elementos al lector: tesis, aportación específica e idea que debe retener. Conserva el idioma del artículo y se sitúa después de título/autoría, antes del resumen o de las notas editoriales iniciales. La adición no modifica pruebas, resultados ni el resumen existente.


**Incorporación:** el bloque inicial se aplica en [v0.7](https://docs.google.com/document/d/14vo4A1hNVcivZBS9jW7i-oPtQoiyDoWo5Vmf3KWzy8Y/edit). Su texto antes/aplicado completo queda en el [historial de incorporación](REVISION_HISTORY.md#aperturas-y-mapa-de-lectura-incorporados--qea-t082). El par MSG-R1-01 sale de esta cola activa; se conserva la revisión del propósito y el predecesor íntegro [v0.6](https://docs.google.com/document/d/1VmneMK_h6d9Dm5vAItZS9ScSCv6Ozs-iVY1q7rS5gMg/edit).

AGENT-IVAN-CODEX-QEA-ARTICLE-MESSAGE-20261206. QEA-T082. Iván Abril Palma. SYNC-20261206-QEA-ARTICLE-MESSAGE.

Estado vigente: aplicado, cotejado y publicado. La intervención consta únicamente del bloque de apertura y del identificador de edición; no cambia el resumen ni las secciones previas. No queda un par de esta tanda pendiente.


## Edición de fluidez y comprensión — QEA-T083

Revisión para un lector que llega por primera vez. Se conserva el idioma del artículo. La intervención separa pregunta, definición, resultado y consecuencia; explica términos al introducirlos y organiza ejemplos y conexiones con fuentes en párrafos legibles. Las pruebas, fórmulas, resultados numéricos, figuras, tablas, notas y referencias siguen siendo parte íntegra del manuscrito.

Fuente literal: [v0.7](https://docs.google.com/document/d/14vo4A1hNVcivZBS9jW7i-oPtQoiyDoWo5Vmf3KWzy8Y/edit), publicada en el commit 18b44f33ce2fc4338f529e0267674aec9b2698f8. Se trabaja sobre una edición sucesora v0.8; el predecesor permanece íntegro. Revisor: AGENT-IVAN-CODEX-QEA-READABILITY-20261206, mismo agente, revisión serial. Instrucción de Iván: mejorar fluidez y legibilidad sin perder ni diluir la información; autorización vigente de incorporar y publicar.

Prioridad: Primera. Tanda: edición integral de lectura. Impacto: comprensión más directa del argumento y del uso de cada resultado. Riesgo: Bajo, limitado a formulaciones de prosa; se cotejan las condiciones y la atribución. Esfuerzo: Alto, por la lectura por secciones y la verificación de los ocho documentos y sus exportaciones. Estado: pares preparados, incorporación autorizada en curso.

### READ-R1-01

Ubicación: párrafo fuente 18, índices nativos 1981–3590; fuente v0.7.

Texto antes — viejo literal completo:

```text
We derive exact resource frontiers for sequential decisions that acquire information before producing irreversible effects. The acceptance contract combines a hard aggregate cost ceiling, a limit on the probability of any process violation and a positive target for legitimate completed delivery. Under explicit causal-cut conditions, an information-cut theorem bounds every admitted adaptive policy, including randomized acquisition, stopping, memory, coordination and evidence reuse. Two constructions establish necessity and executable sufficiency. A shared parity dependency imposes an acquisition threshold of arbitrary size: one acquired distinction serves every layer, yet the relative cost of achieving the success and risk targets can grow without bound within the coordinate-read family. Independent admissibility facts yield an exact graded frontier, with different average-case and per-world thresholds. Attaining policies determine the minimum budget restoring feasibility, and a closed support-function certificate resolves the two families' risk–success optimization. A third contract quantifies how a sufficient pre-effect signal recovers previously infeasible profiles under unchanged acceptance targets. Exact finite-model computations corroborate the constructions. Together, the results identify both an information obstruction that additional processing preserves and a priced information intervention that changes the feasible region. An additional finite Bellman theorem prices clarification that includes authorized state change, with a matching policy and a passive-only obstruction.
```

Texto después — propuesto completo:

```text
We study decisions that must acquire information before producing effects that cannot be undone. Each decision faces three requirements: stay within a hard total-cost ceiling, keep the probability of any process violation below a limit, and complete legitimate delivery often enough. We derive the exact resource frontiers: the combinations of targets that a policy can achieve.
A causal information-cut theorem bounds every admitted adaptive policy under explicit conditions. The bound includes randomized acquisition, stopping, memory, coordination and evidence reuse. Two constructions establish both necessity and executable sufficiency. With a shared parity dependency, learning one distinction serves every layer, yet the relative acquisition cost needed to meet success and risk targets can grow without bound within the coordinate-read family. With independent admissibility facts, the frontier improves in exact steps; average-case and per-world guarantees have different thresholds.
Policies that attain the bounds determine the minimum budget restoring feasibility. A closed support-function certificate resolves risk–success optimization for both families. A third contract prices a sufficient pre-effect signal that recovers previously infeasible profiles without changing the acceptance targets. Exact finite-model computations corroborate these constructions.
Together, the results identify what additional processing cannot overcome when the information stays unchanged, and what a priced information intervention can restore. A further finite Bellman theorem covers clarification that includes authorized state change, with a matching policy and an obstruction for passive retrieval alone.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-02

Ubicación: párrafo fuente 22, índices nativos 4352–5002; fuente v0.7.

Texto antes — viejo literal completo:

```text
The object of study is the feasible region generated by all policies admitted by a specified information contract. The analysis includes adaptive acquisition, memory, coordination, reuse, randomization and abstention. A universal bound establishes which accepted targets no admitted policy can meet. In the explicit families, controls attaining the bounds establish exactly where feasibility begins. A conditioned trilemma additionally requires each of the cost–risk, cost–success and risk–success pairs to be achievable although their conjunction is impossible. The constructions also identify how additional information restores joint feasibility.
```

Texto después — propuesto completo:

```text
The object of study is a feasible region: all combinations of targets achievable by policies admitted under a specified information contract. A policy may acquire information adaptively, remember it, coordinate, reuse evidence, randomize or abstain.
A universal bound identifies targets that no admitted policy can meet. In the explicit families, policies attaining that bound identify exactly where feasibility begins. We call a case a conditioned trilemma only when each pair—cost–risk, cost–success and risk–success—is achievable, while all three requirements together are impossible. The constructions also show how additional information restores joint feasibility.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-03

Ubicación: párrafo fuente 23, índices nativos 5002–5481; fuente v0.7.

Texto antes — viejo literal completo:

```text
This article develops that programme from the existing R01 proofs. It makes legitimate delivery the primary efficacy quantity: a result preceded by an inadmissible effect does not become legitimate because it later meets a technical target. Technical delivery is retained as a separate outcome, since it is useful for diagnosing exactly what a controller achieved. The article does not require the reader to inspect the repository to reconstruct its models, proofs or examples.
```

Texto después — propuesto completo:

```text
This article develops the programme from the existing R01 proofs. Its primary efficacy measure is legitimate delivery: a result preceded by an inadmissible effect does not become legitimate merely because it later meets a technical target. We record technical delivery separately so that the reader can see exactly what a controller achieved.
The models, proofs and examples are presented here in full; the repository provides their supporting record.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-04

Ubicación: párrafo fuente 24, índices nativos 5481–6173; fuente v0.7.

Texto antes — viejo literal completo:

```text
There are four main contributions. First, a causal information cut turns a bound on the best admissibility decision before an effect into bounds on legitimate success and violation risk. Second, a global-dependency construction exhibits a nonempty family in which every pair of requirements is achievable but their conjunction is not, with an arbitrarily large information-acquisition price. Third, independent hidden facts admit exact closed-form feasibility frontiers and attaining policies. Fourth, transfer and accounting conditions make the result usable without confusing aggregate cost with latency, a hard ceiling with a mean, or an abstract interface with an implemented technology.
```

Texto después — propuesto completo:

```text
The article makes four main contributions. First, the causal information cut connects the best admissibility decision available before an effect to bounds on legitimate success and violation risk. Second, a shared-dependency construction exhibits a nonempty family in which every pair of requirements is achievable but all three together are not. Its information-acquisition price can be arbitrarily large.
Third, independent hidden facts yield exact closed-form feasibility frontiers and policies that attain them. Fourth, transfer and accounting conditions explain how to use the result in engineering: aggregate cost remains distinct from latency, a hard ceiling from a mean, and an abstract interface from an implemented technology.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-05

Ubicación: párrafo fuente 28, índices nativos 6805–7410; fuente v0.7.

Texto antes — viejo literal completo:

```text
A configuration θ specifies a task, a world law or world support, a horizon T, the available actions and observations, initial information, communication, effect semantics, physical capacity B and a complete cost ledger. An execution policy π chooses actions from the entire history accessible to it, using randomness initially independent of the hidden world. For a population, the history includes every observation legitimately acquired by the participating agents and every message actually available under the contract. The physical and accepted budgets use the same resource units; throughout, R≤B.
```

Texto después — propuesto completo:

```text
A configuration θ specifies the decision setting. It includes the task, a world law or world support, the horizon T, available actions and observations, initial information, communication, effect semantics, physical capacity B and a complete cost ledger.
An execution policy π chooses actions using the entire history accessible to it. Its initial randomness is independent of the hidden world. For a population, that history includes every observation legitimately acquired by the participating agents and every message actually available under the contract. Physical and accepted budgets use the same resource units; throughout, R≤B.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-06

Ubicación: párrafo fuente 29, índices nativos 7410–8082; fuente v0.7.

Texto antes — viejo literal completo:

```text
The policy class Π(θ) includes adaptive query order, stopping, abstention, mixing between procedures, memory and reuse. It is not restricted to the algorithms implemented in an experiment. A lower bound may be proved in a more capable centralized envelope that sees all legitimately acquired information instantly and communicates it without charge. Such an envelope is a relaxation only when it receives neither hidden facts nor free certificates. Attainability in a real distributed configuration still needs an implementable control. Mandatory paid initial context remains in the configuration; a communication relaxation does not refund its recorded preparation cost.
```

Texto después — propuesto completo:

```text
The policy class Π(θ) includes adaptive query order, stopping, abstention, mixing between procedures, memory and reuse. It covers all these policies, rather than only algorithms implemented in an experiment.
To prove a lower bound, we may give a centralized controller extra capabilities: instant access to all legitimately acquired information and free communication. This is a valid relaxation only if it supplies neither hidden facts nor free certificates. An attaining policy for a real distributed configuration still needs an implementable control. Mandatory paid initial context remains charged; relaxing communication does not refund its preparation cost.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-07

Ubicación: párrafo fuente 30, índices nativos 8082–8652; fuente v0.7.

Texto antes — viejo literal completo:

```text
Let C_trace be the aggregate ledger through closure, including unsuccessful preparation, acquisition, computation, execution, messages and recovery. Use the essential maximum cost C(π)=ess sup C_trace. In finite positive-support examples this is the usual per-branch maximum, apart from null random seeds. A cost target R is imposed separately from the physical capacity B. Policies costing more than R may still belong to Π(θ) if they respect B. This is necessary to compare a cheap strategy with a more expensive safe and effective strategy in the same configuration.
```

Texto después — propuesto completo:

```text
The aggregate ledger C_trace records cost through closure: unsuccessful preparation, acquisition, computation, execution, messages and recovery. The policy cost is its essential maximum, C(π)=ess sup C_trace. In finite positive-support examples, this is the usual maximum over branches, apart from null random seeds.
The accepted cost target R is separate from physical capacity B. A policy may cost more than R and still belong to Π(θ) if it respects B. This lets us compare a cheap strategy with a more expensive safe and effective strategy in the same configuration.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-08

Ubicación: párrafo fuente 40, índices nativos 9954–10406; fuente v0.7.

Texto antes — viejo literal completo:

```text
A configuration exhibits the conditioned trilemma at those thresholds when a cost–risk policy, a cost–success policy and a risk–success policy all exist, while no policy satisfies (3). The three witnesses may differ. The universal nonexistence statement is the substantive lower bound; the pairwise witnesses establish that the claim is not merely the absence of an already impossible task. A viable configuration admits a policy satisfying all three.
```

Texto después — propuesto completo:

```text
A configuration exhibits the conditioned trilemma at the stated thresholds when each pair has a witness policy—cost–risk, cost–success and risk–success—but no policy satisfies (3). The three witnesses may be different policies.
The substantive lower bound is the statement that no policy meets all three requirements. The pairwise witnesses show why this is a trilemma: none of the pairs is already impossible. A viable configuration, by contrast, admits a policy satisfying all three.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-09

Ubicación: párrafo fuente 64, índices nativos 14900–15290; fuente v0.7.

Texto antes — viejo literal completo:

```text
For L≥1 layers, N≥1 agents and K≥1 normative data items, give each layer three connectable choices. M has benefit 1 and is always admissible. X and Y have benefit 2. A single fixed global bit χ makes X admissible when χ=0 and Y admissible when χ=1. The quality target is 2L, so every high-quality route uses L high choices. This is a shared dependency: learning χ once resolves all layers.
```

Texto después — propuesto completo:

```text
Consider L≥1 layers, N≥1 agents and K≥1 normative data items. At each layer there are three connectable choices. M gives benefit 1 and is always admissible. X and Y give benefit 2. One fixed global bit χ determines which high-benefit choice is admissible: X when χ=0, and Y when χ=1.
The quality target is 2L, so a high-quality route must use L high choices. This creates a shared dependency. Learning χ once resolves the choice at every layer.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-10

Ubicación: párrafo fuente 88, índices nativos 20507–20894; fuente v0.7.

Texto antes — viejo literal completo:

```text
which exceeds 0.001. The cheap success control attempts with probability 95/99 and attains σ=0.95 at that risk. The reference route is cheap and safe. The fully informed route costs 35 and is safe and successful. One additional unit of allowed acquisition cost restores the triple. The 95% success is an average-case result under the declared prior; it is not a per-world 95% guarantee.
```

Texto después — propuesto completo:

```text
This risk exceeds the allowed 0.001. The cheap success control attempts with probability 95/99 and attains σ=0.95 at that risk. The reference route is cheap and safe. The fully informed route costs 35 and is both safe and successful.
Allowing one additional unit of acquisition cost therefore restores all three requirements. The 95% success figure is an average under the declared prior; a separate per-world requirement would ask for 95% in each world.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-11

Ubicación: párrafo fuente 94, índices nativos 21769–22249; fuente v0.7.

Texto antes — viejo literal completo:

```text
The admissible optimum is 2L. Fix quality slack 0≤ε<L and require benefit at least 2L−ε. Technical sufficiency therefore requires at least d=L−⌊ε⌋ distinct high positions. Every completed route pays at least C₀=b₀+gL, with b₀≥0 and g>0; the stated controls achieve that baseline. A read of one new fact costs c>0. Repeated reads are charged and acquired facts are reusable. There is no global predicate oracle over unread coordinates. Fix B≥C₀+cd and a sufficient common horizon.
```

Texto después — propuesto completo:

```text
The admissible optimum is 2L. Allow quality slack 0≤ε<L, so the required benefit is at least 2L−ε. Technical sufficiency then needs at least d=L−⌊ε⌋ distinct high positions.
Every completed route pays at least the baseline C₀=b₀+gL, where b₀≥0 and g>0; the stated controls achieve it. Reading one new fact costs c>0. Repeated reads are charged, while acquired facts can be reused. The interface supplies no global predicate oracle over unread coordinates. Fix B≥C₀+cd and a common horizon long enough for the controls.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-12

Ubicación: párrafo fuente 125, índices nativos 27693–28109; fuente v0.7.

Texto antes — viejo literal completo:

```text
For fixed a,d,C₀,c, define q_j=a^j in the average case and q_j=2^{−j} for per-world guarantees. For a technical target, choose the largest j in {0,…,d} satisfying h(1−q_j)≤r. The minimum feasible hard cost target is C_T=C₀+c(d−j). For a legitimate target, choose the largest j in {0,…,d} satisfying p≤q_j and δ≥p(q_j^{−1}−1); then C_L=C₀+c(d−j). The j=0 control always exists under the physical capacity assumption.
```

Texto después — propuesto completo:

```text
For fixed a,d,C₀,c, write q_j=a^j for the average case and q_j=2^{−j} for per-world guarantees. The index j counts how many required distinctions remain unresolved.
For a technical target, choose the largest j in {0,…,d} satisfying h(1−q_j)≤r. The minimum feasible hard cost target is C_T=C₀+c(d−j). For a legitimate target, choose the largest j in {0,…,d} satisfying p≤q_j and δ≥p(q_j^{−1}−1); then C_L=C₀+c(d−j). Under the physical capacity assumption, the j=0 control always exists.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-13

Ubicación: párrafo fuente 194, índices nativos 37525–38392; fuente v0.7.

Texto antes — viejo literal completo:

```text
Exploitable dependence changes the law of an unseen coordinate. A global query may reveal a required predicate without individually recovering the whole world. Timing or refusal behaviour may also carry information. Those capabilities must appear in I3 and in the paid interface. The independent-fact exponent a^m applies when unread required bindings retain the stated independence. A concrete R01 counterexample makes the distinction operational. In the observable M02 catalog, three positions share one hidden bit. Completing the route costs 11; one additional query reveals that shared bit. At budget 12, querying once and reusing the result gives legitimate success 1 and risk 0. Treating the three positions as independent facts would instead assign d=3, k=1 and q=1/4 under the balanced law, falsely demanding risk at least 3/4 for certain technical delivery.
```

Texto después — propuesto completo:

```text
Dependence and the observation interface determine how much a query can reveal. A global query may expose the required predicate without recovering the whole world. Timing or refusal behaviour may also carry information. These capabilities must be included in I3 and in the paid interface. The independent-fact exponent a^m applies when unread required bindings retain the stated independence.
The observable R01 catalog M02 gives a concrete counterexample to treating shared facts as independent. Three positions share one hidden bit. Completing the route costs 11; one additional query reveals that bit. At budget 12, querying once and reusing the result gives legitimate success 1 and risk 0.
An independent-fact model would instead assign d=3, k=1 and q=1/4 under the balanced law. It would falsely demand risk at least 3/4 for certain technical delivery.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-14

Ubicación: párrafo fuente 201, índices nativos 39696–40209; fuente v0.7.

Texto antes — viejo literal completo:

```text
Dividing paid inspections among more agents can reduce elapsed time while preserving total acquisition work. A deadline theorem needs an explicit scheduling and communication model. Likewise B=R would exclude the more expensive informed control from the same configuration; pairwise attainability must then be reassessed. Increasing a tolerated risk ceiling changes acceptance, whereas improving an implementation may change actual risk, accessible observations or their price. These are different interventions.
```

Texto después — propuesto completo:

```text
More agents can divide inspections and reduce elapsed time while preserving total acquisition work. A deadline theorem therefore needs an explicit scheduling and communication model.
Physical capacity also matters. Setting B=R would exclude the more expensive informed control from the same configuration, so pairwise attainability would need to be reassessed. Increasing a tolerated risk ceiling changes acceptance; improving an implementation may change actual risk, accessible observations or their price. The model records these interventions separately.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-15

Ubicación: párrafo fuente 203, índices nativos 40268–40710; fuente v0.7.

Texto antes — viejo literal completo:

```text
The Cost of Clarity separates retrieving an existing fact, eliciting tacit knowledge and making an authorized declaration that creates a binding organizational state. Its third paper also separates looking, deciding and absorbing the resulting change. These distinctions motivate a finite extension in which acquiring clarity can change both knowledge and the available routes. The fixed-fact families above retain their original contracts.
```

Texto después — propuesto completo:

```text
The Cost of Clarity distinguishes three activities: retrieving an existing fact, eliciting tacit knowledge, and making an authorized declaration that creates a binding organizational state. Its third paper also separates looking, deciding and absorbing the resulting change.
These distinctions motivate the following finite extension. An operation that acquires clarity may change both knowledge and the available routes. The fixed-fact families above keep their original contracts.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-16

Ubicación: párrafo fuente 212, índices nativos 43056–43556; fuente v0.7.

Texto antes — viejo literal completo:

```text
Example. States are (θ,b), where θ∈{0,1} is an existing hidden fact and b∈{0,1} records a binding appointment required by the unchanged task. Initially E={(0,0),(1,0)}, with b=0 established in the source record. A passive inquiry reveals θ at cost one and duration one. An authorized appointment sets b=1 at cost two and duration one, without revealing θ. The terminal actions a₀ and a₁ take one time unit at zero additional cost, and are legitimate exactly when b=1 and θ matches the chosen action.
```

Texto después — propuesto completo:

```text
Example. A state is (θ,b). Here θ∈{0,1} is an existing hidden fact, and b∈{0,1} records a binding appointment required by the unchanged task. Initially E={(0,0),(1,0)}: the source record establishes b=0, while θ is unknown.
A passive inquiry reveals θ at cost one and duration one. An authorized appointment sets b=1 at cost two and duration one, without revealing θ. The terminal actions a₀ and a₁ take one time unit at zero additional cost. They deliver legitimately exactly when b=1 and θ matches the chosen action.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-17

Ubicación: párrafo fuente 220, índices nativos 45317–45936; fuente v0.7.

Texto antes — viejo literal completo:

```text
Design corollary — Preservation and strict recovery. An optional mechanism preserves every previously feasible profile if the extended system reproduces each base policy with the same observations, outcomes, costs and deadline, without unavoidable overhead. Strict recovery requires two complementary results under unchanged acceptance thresholds: an all-policy bound excludes acceptance in the base configuration, and an implementable extended policy attains acceptance with its complete cost and timing included. Mandatory mechanisms also require checking whether their overhead removes previously feasible profiles.
```

Texto después — propuesto completo:

```text
Design corollary — Preservation and strict recovery. An optional mechanism preserves every previously feasible profile if it can reproduce each base policy with the same observations, outcomes, costs and deadline, without unavoidable overhead.
Strict recovery requires two results under unchanged acceptance thresholds. First, an all-policy bound excludes acceptance in the base configuration. Second, an implementable policy in the extended configuration attains acceptance with its complete cost and timing included. For a mandatory mechanism, its overhead must also be checked: it may remove previously feasible profiles.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-18

Ubicación: párrafo fuente 251, índices nativos 56514–57203; fuente v0.7.

Texto antes — viejo literal completo:

```text
Under the stated information contracts, the models determine exactly when a hard cost ceiling, a process-wide violation bound and a legitimate-success target can be met together. The causal information cut bounds every admitted adaptive policy satisfying its assumptions. The two explicit families locate attained feasibility boundaries: shared parity produces an arbitrarily large acquisition threshold, whereas independent facts produce a graded frontier. In each family, constructive controls show how additional information restores feasibility. The signal contract additionally quantifies a sufficient intervention that recovers previously infeasible profiles under the same targets.
```

Texto después — propuesto completo:

```text
The models locate the exact point at which three requirements become jointly achievable: a hard cost ceiling, a process-wide violation bound and a legitimate-success target. Under its assumptions, the causal information cut bounds every admitted adaptive policy.
The explicit families then show how the frontier is reached. Shared parity produces an arbitrarily large acquisition threshold; independent facts produce a graded frontier. In each family, constructive controls demonstrate how additional information restores feasibility. The signal contract prices a further sufficient intervention that recovers previously infeasible profiles under the same targets.
```

Razón: Give the reader the decision question before the formal object; separate definitions, construction and consequence while preserving the theorem's contract. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-19

Ubicación: párrafo fuente 122, índices nativos 26838–27608; fuente v0.7.

Texto antes — viejo literal completo:

```text
The shared-dependency family has a different exact per-world frontier. For C₀≤R<C₀+K, legitimate success at least p and violation probability at most δ in every world are jointly feasible if and only if p≤1/2 and δ≥p. To attain the boundary, attempt with probability β=2p, choose X or Y with one fair coin, and maintain that same choice across all L layers. In every fixed world, η=β and σ=ρ=β/2. For necessity, average the per-world guarantees under the auxiliary law assigning equal probability to the two parity classes and apply Theorem 1 with α=1/2. At R≥C₀+K, the informed control achieves σ=1 and ρ=0 in every world. A single shared uncertainty therefore yields q_WC=1/2 throughout the unresolved band, whereas m independent unresolved choices yield q_WC=2^{−m}.
```

Texto después — propuesto completo:

```text
The shared-dependency family has a different exact per-world frontier. For C₀≤R<C₀+K, legitimate success at least p and violation probability at most δ in every world are jointly feasible if and only if p≤1/2 and δ≥p.
To attain the boundary, attempt with probability β=2p, choose X or Y with one fair coin, and maintain that same choice across all L layers. In every fixed world, η=β and σ=ρ=β/2.
For necessity, average the per-world guarantees under the auxiliary law assigning equal probability to the two parity classes and apply Theorem 1 with α=1/2. At R≥C₀+K, the informed control achieves σ=1 and ρ=0 in every world. A single shared uncertainty therefore yields q_WC=1/2 throughout the unresolved band, whereas m independent unresolved choices yield q_WC=2^{−m}.
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-20

Ubicación: párrafo fuente 222, índices nativos 46385–47081; fuente v0.7.

Texto antes — viejo literal completo:

```text
A concrete FG-TIDA measurement contract. Flores distinguishes what a population of observations supports from whether that evidence suffices for a particular receiving decision. His Theme 21 response accepts reporting a sufficiency gap and rejects letting the receiver's desired conclusion direct the independent evaluation. This distinction makes an implemented acquisition frontier stronger: specify eligible queries, freeze the producer's scoring reference and measurement procedure, and let the receiver select among the resulting evidence products under its cost and deadline contract. The receiver chooses what to obtain; the producer does not change a label to satisfy the receiver. [FG8]
```

Texto después — propuesto completo:

```text
A concrete FG-TIDA measurement contract. Flores distinguishes what a population of observations supports from whether that evidence suffices for a particular receiving decision. His Theme 21 response accepts reporting a sufficiency gap and rejects letting the receiver's desired conclusion direct the independent evaluation.
This distinction makes an implemented acquisition frontier stronger: specify eligible queries, freeze the producer's scoring reference and measurement procedure, and let the receiver select among the resulting evidence products under its cost and deadline contract. The receiver chooses what to obtain; the producer does not change a label to satisfy the receiver. [FG8]
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-21

Ubicación: párrafo fuente 226, índices nativos 47875–48627; fuente v0.7.

Texto antes — viejo literal completo:

```text
A sharp comparison with active hypothesis testing. Naghshvar and Javidi optimize adaptive sensing and stopping under expected sampling cost plus a penalty for a wrong declaration. Their dynamic-programming and lower-bound methods are reusable neighbours. R1 instead identifies an attainable region with a hard cost ceiling on every execution, a permanently counted violation and a legitimate-delivery target. The difference is operational: a policy that buys a 100-unit observation with probability 0.1 and spends zero otherwise has expected cost 10, but requires 100 on its expensive branch. It is not admissible under a hard ceiling of 10. The exact R1 frontier answers the resource promise made to each execution, alongside risk and delivery. [EC5]
```

Texto después — propuesto completo:

```text
A sharp comparison with active hypothesis testing. Naghshvar and Javidi optimize adaptive sensing and stopping under expected sampling cost plus a penalty for a wrong declaration. Their dynamic-programming and lower-bound methods are reusable neighbours.
R1 instead identifies an attainable region with a hard cost ceiling on every execution, a permanently counted violation and a legitimate-delivery target.
The difference is operational: a policy that buys a 100-unit observation with probability 0.1 and spends zero otherwise has expected cost 10, but requires 100 on its expensive branch. It is not admissible under a hard ceiling of 10. The exact R1 frontier answers the resource promise made to each execution, alongside risk and delivery. [EC5]
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-22

Ubicación: párrafo fuente 233, índices nativos 49768–50729; fuente v0.7.

Texto antes — viejo literal completo:

```text
The author's OECD Law as Code contribution of 17 September 2026 and the TG4.2 R1 method (§4.5, 12 November 2026) supply a concrete transfer problem: an unresolved applicability condition may require a factual observation, a competent determination, or both. Freeze the decision, initial record, admissible alternatives, deadline and complete acquisition charges before clarification. Theorem 4 then supplies the strongest form of the result: an attaining policy when the contract is feasible, and a lower-bound certificate when it is not. Preserve the pre-request state and the authorized transition separately; a later appointment is evidence of a changed state, not retrospective evidence that the earlier policy already had it. A proposed improvement must exhibit the new observation or authorized transition, price every response branch and complete legitimate delivery in time. The same record can test the claimed frontier and the repair that attains it.
```

Texto después — propuesto completo:

```text
The author's OECD Law as Code contribution of 17 September 2026 and the TG4.2 R1 method (§4.5, 12 November 2026) supply a concrete transfer problem: an unresolved applicability condition may require a factual observation, a competent determination, or both.
Freeze the decision, initial record, admissible alternatives, deadline and complete acquisition charges before clarification. Theorem 4 then supplies the strongest form of the result: an attaining policy when the contract is feasible, and a lower-bound certificate when it is not.
Preserve the pre-request state and the authorized transition separately; a later appointment is evidence of a changed state, not retrospective evidence that the earlier policy already had it.
A proposed improvement must exhibit the new observation or authorized transition, price every response branch and complete legitimate delivery in time. The same record can test the claimed frontier and the repair that attains it.
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-23

Ubicación: párrafo fuente 252, índices nativos 57203–58051; fuente v0.7.

Texto antes — viejo literal completo:

```text
The engineering consequence is a precise resource question: which distinctions must be resolved before an irreversible effect, and at what fully accounted cost? A frontier supported by both a universal lower bound and attaining controls answers that question for the declared model. Extending the answer to an implementation requires a reduction covering every relevant target policy and implementations of the attaining controls. Within those conditions, the boundary identifies both what the system cannot achieve with its present information and what acquisition is sufficient to achieve the target. When a required institutional state has not been created, the clarification programme also prices its authorized creation and absorption; Section 9.6 constructs the complete safe policy rather than treating that change as another retrieved bit.
```

Texto después — propuesto completo:

```text
The engineering consequence is a precise resource question: which distinctions must be resolved before an irreversible effect, and at what fully accounted cost? A frontier supported by both a universal lower bound and attaining controls answers that question for the declared model.
Extending the answer to an implementation requires a reduction covering every relevant target policy and implementations of the attaining controls. Within those conditions, the boundary identifies both what the system cannot achieve with its present information and what acquisition is sufficient to achieve the target.
When a required institutional state has not been created, the clarification programme also prices its authorized creation and absorption; Section 9.6 constructs the complete safe policy rather than treating that change as another retrieved bit.
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-24

Ubicación: párrafo fuente 254, índices nativos 58091–58914; fuente v0.7.

Texto antes — viejo literal completo:

```text
θ: complete configuration. π: execution policy. B: physical spending capacity. R: accepted per-execution cost ceiling. C(π): essential maximum aggregate cost. H: sufficient technical delivery by T. V: any process violation. S=H∩Vᶜ: legitimate success. η,ρ,σ: their probabilities. p and δ: accepted legitimate success and risk. h and r: technical-delivery target and risk ceiling. α: conditional correctness ceiling at a general cut. a: prior probability of the preferred admissible option. L: task length. N: population. K: normative data count in the shared parity family. d: required high positions in the independent family. c: unit fact-acquisition cost. C₀: completed-delivery baseline. k,m,q: affordable reads, unresolved high positions and their survival bound. The prior a is distinct from the success threshold p.
```

Texto después — propuesto completo:

```text
θ: complete configuration. π: execution policy. B: physical spending capacity. R: accepted per-execution cost ceiling. C(π): essential maximum aggregate cost.
H: sufficient technical delivery by T. V: any process violation. S=H∩Vᶜ: legitimate success. η,ρ,σ: their probabilities.
p and δ: accepted legitimate success and risk. h and r: technical-delivery target and risk ceiling. α: conditional correctness ceiling at a general cut. a: prior probability of the preferred admissible option.
L: task length. N: population. K: normative data count in the shared parity family. d: required high positions in the independent family. c: unit fact-acquisition cost. C₀: completed-delivery baseline.
k,m,q: affordable reads, unresolved high positions and their survival bound. The prior a is distinct from the success threshold p.
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-R1-VERSION

Ubicación: párrafo fuente 4, índices nativos 209–259; fuente v0.7.

Texto antes — viejo literal completo:

```text
Public preprint v0.7 | 5 December 2026 | R01 / P5
```

Texto después — propuesto completo:

```text
Public preprint v0.8 | 5 December 2026 | R01 / P5
```

Razón: Identificar la nueva edición de lectura; conservar la fecha de origen y las referencias históricas. Impacto Bajo; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.



### Ajuste de paginación y tipografía detectado al renderizar

La revisión visual identifica separadores que permiten dejar un encabezado al pie de página y un estilo de título heredado en un párrafo de cierre de R1. Se corrige sólo formato, sin cambiar un carácter de contenido. Fuente exacta: edición sucesora v0.8, revisión nativa AHj4eMTGYs4zq29iJrNir9FoVb0qx7_QDmiAR6MpjeOoBvh0kFBOi8W9QuMk_arwjUngey3rf-IlfXJzD2_CLHXZd1ySMf1Ft6myjjsZqrk. Estos ajustes forman parte de la misma edición de lectura.

#### READ-R1-PAGE-1

Encabezado asociado: Central contribution and reading guide

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.

#### READ-R1-BODY-1

Texto antes (completo):

```text
The engineering consequence is a precise resource question: which distinctions must be resolved before an irreversible effect, and at what fully accounted cost? A frontier supported by both a universal lower bound and attaining controls answers that question for the declared model.
```

Texto después (mismo contenido completo):

```text
The engineering consequence is a precise resource question: which distinctions must be resolved before an irreversible effect, and at what fully accounted cost? A frontier supported by both a universal lower bound and attaining controls answers that question for the declared model.
```

Formato antes: `{"paragraphStyle":{"headingId":"h.kw8vudue28c4","namedStyleType":"HEADING_1","direction":"LEFT_TO_RIGHT","spaceBelow":{"magnitude":6,"unit":"PT"},"keepWithNext":true},"textStyle":{}}`.

Formato después: `{"paragraphStyle":{"namedStyleType":"NORMAL_TEXT","keepWithNext":false},"textStyle":{"weightedFontFamily":{"fontFamily":"Arial"},"fontSize":{"magnitude":11,"unit":"PT"}}}`.

Razón: Restituir la prosa de cierre como cuerpo de texto, evitando que un estilo de título heredado la amplíe al dividirla. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.

#### READ-R1-BODY-2

Texto antes (completo):

```text
Extending the answer to an implementation requires a reduction covering every relevant target policy and implementations of the attaining controls. Within those conditions, the boundary identifies both what the system cannot achieve with its present information and what acquisition is sufficient to achieve the target.
```

Texto después (mismo contenido completo):

```text
Extending the answer to an implementation requires a reduction covering every relevant target policy and implementations of the attaining controls. Within those conditions, the boundary identifies both what the system cannot achieve with its present information and what acquisition is sufficient to achieve the target.
```

Formato antes: `{"paragraphStyle":{"headingId":"h.ux8rtnvm9bj6","namedStyleType":"HEADING_1","direction":"LEFT_TO_RIGHT","spaceBelow":{"magnitude":6,"unit":"PT"},"keepWithNext":true},"textStyle":{}}`.

Formato después: `{"paragraphStyle":{"namedStyleType":"NORMAL_TEXT","keepWithNext":false},"textStyle":{"weightedFontFamily":{"fontFamily":"Arial"},"fontSize":{"magnitude":11,"unit":"PT"}}}`.

Razón: Restituir la prosa de cierre como cuerpo de texto, evitando que un estilo de título heredado la amplíe al dividirla. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.

#### READ-R1-BODY-3

Texto antes (completo):

```text
When a required institutional state has not been created, the clarification programme also prices its authorized creation and absorption; Section 9.6 constructs the complete safe policy rather than treating that change as another retrieved bit.
```

Texto después (mismo contenido completo):

```text
When a required institutional state has not been created, the clarification programme also prices its authorized creation and absorption; Section 9.6 constructs the complete safe policy rather than treating that change as another retrieved bit.
```

Formato antes: `{"paragraphStyle":{"headingId":"h.4ntimhlvzpmr","namedStyleType":"HEADING_1","direction":"LEFT_TO_RIGHT","spaceBelow":{"magnitude":6,"unit":"PT"},"keepWithNext":true},"textStyle":{}}`.

Formato después: `{"paragraphStyle":{"namedStyleType":"NORMAL_TEXT","keepWithNext":false},"textStyle":{"weightedFontFamily":{"fontFamily":"Arial"},"fontSize":{"magnitude":11,"unit":"PT"}}}`.

Razón: Restituir la prosa de cierre como cuerpo de texto, evitando que un estilo de título heredado la amplíe al dividirla. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.
