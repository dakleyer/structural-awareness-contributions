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


## Edición de fluidez y comprensión incorporada — QEA-T083

The reader meets the three acceptance requirements before the feasible region. The shared and independent constructions, cost accounting, state-changing clarification and transfer conditions are broken into connected steps.

Edición vigente: [v0.8](https://docs.google.com/document/d/1iFonk3oW8RqRc1Au5I_6e5d7K1SCG0ZIyXGgCUcVoE0/edit). Predecesor íntegro: [v0.7](https://docs.google.com/document/d/14vo4A1hNVcivZBS9jW7i-oPtQoiyDoWo5Vmf3KWzy8Y/edit). Los 24 pasajes de lectura, el identificador de edición y los ajustes de formato quedan aplicados. Los textos antes/después completos y el formato antes/después se conservan en el [historial de incorporación](REVISION_HISTORY.md#edición-de-fluidez-y-comprensión-incorporada--qea-t083).

Prioridad Primera; impacto Alto en comprensión; riesgo Bajo, revisado contra las condiciones, cifras y atribuciones; esfuerzo Alto por lectura y verificación de las ediciones completas. Se mantienen los resultados y la fuerza del argumento. No queda un par de esta tanda en la cola pendiente.

AGENT-IVAN-CODEX-QEA-READABILITY-20261206. QEA-T083. Iván Abril Palma. SYNC-20261206-QEA-READABILITY. Planes preparados en 07b84358bd9b7ae2997d482f7992ab29da5c348c y 26f3c105ad243fb60a8410d1452320035c5f714e; incorporados tras cotejo literal y visual.


## Pasada narrativa incorporada — QEA-T084

The opening follows a route,a shared dependency and a recommendation that arrives too late. The result returns as a priced route from the missing distinction to feasible legitimate delivery.

Edición vigente: [v0.9](https://docs.google.com/document/d/1i54C5pXt8H8lc4QAHM_B_OXJQMiOUrc_XpfFvopw7TQ/edit). Predecesor auténtico íntegro: [v0.8](https://docs.google.com/document/d/1iFonk3oW8RqRc1Au5I_6e5d7K1SCG0ZIyXGgCUcVoE0/edit). Los ocho pasajes y el identificador de edición quedan aplicados. El historial y la preparación pasan completos al anexo de procedencia ya existente; no se pierde su texto,atribución o enlace.

**Contraste de fidelidad:** Process-wide risk and legitimate delivery remain distinct from technical completion. A delivery preceded by a violation remains illegitimate; authorized state creation is not rewritten as passive retrieval.

Los textos antes/aplicado completos y la reubicación exacta se conservan en el [historial de incorporación](REVISION_HISTORY.md#pasada-narrativa-incorporada--qea-t084). La cola activa no contiene pares pendientes de esta tanda. Prioridad Primera; impacto esperado Alto en interés y continuidad de lectura; riesgo Bajo de contenido,con cotejo completo y verificación de fuentes y objetos; esfuerzo Medio de redacción y Alto de validación/exportación. No se altera el resultado científico.

AGENT-IVAN-CODEX-QEA-NARRATIVE-20261206. QEA-T084. Iván Abril Palma. SYNC-20261206-QEA-NARRATIVE.


## Fidelidad y acabado editorial incorporados — QEA-T085

Las fronteras conservan el coste duro, el riesgo del proceso y la entrega legítima; adquirir hechos y efectuar una aclaración autorizada siguen separados. El mensaje de apertura conserva tesis, aportación específica e idea que debe retener el lector.

Edición vigente: [v0.10](https://docs.google.com/document/d/11RmGSnPfye2B1eySTcnZH8VrJbA-2lpiXyMBYkRY4L4/edit). Predecesor íntegro: [v0.9](https://docs.google.com/document/d/1i54C5pXt8H8lc4QAHM_B_OXJQMiOUrc_XpfFvopw7TQ/edit), conservado en old. Se han aplicado los 1 pares de texto de este documento, su jerarquía editorial y el pie de identificación. Los pares completos y el formato antes/después están en el [historial acumulativo](REVISION_HISTORY.md#fidelidad-y-acabado-editorial-incorporados--qea-t085). No quedan pares T085 pendientes en esta VNext.

El cuerpo coincide con las sustituciones previstas; figuras, tablas, notas, subíndices y destinos de enlace se conservan. La edición forma parte del cotejo de 176 páginas, con lectura visual de todas las páginas y apertura ampliada. Prioridad Primera; impacto Alto en claridad y presentación; riesgo Bajo de contenido y Medio de paginación, verificado; esfuerzo Alto de validación. Los preparados anteriores siguen visibles en los commits e0566cc4a208633b732bdfb174a17cad56638ddf, 5640aacb1960211bf24f13f1ec750c5a7c26485c y b8331ed89358dd82c184a8eb0ccc2db69f68049e.

AGENT-IVAN-CODEX-QEA-EDITORIAL-PREMIUM-20261206. QEA-T085. Iván Abril Palma. SYNC-20261206-QEA-PREMIUM. Revisión serial de fidelidad y edición.


## Composición premium aplicada — QEA-T087

6 de diciembre de 2026. Edición v0.11: [PDF completo](P5-R1_Information_Acquisition_Frontiers_v0.11.pdf), [DOCX editable](P5-R1_Information_Acquisition_Frontiers_v0.11.docx), [fuente nativa actual](https://docs.google.com/document/d/1eoDFiPL2pFqj0L0XlAQXS1itxtQyhKycULpqQWs0cUw/edit). Se conserva el [predecessor auténtico v0.10](https://docs.google.com/document/d/11RmGSnPfye2B1eySTcnZH8VrJbA-2lpiXyMBYkRY4L4/edit) con su identidad original.

La tesis y la aportación existentes quedan reunidas en un recuadro de apertura. Los resultados seleccionados se distinguen con una regla lateral discreta; las tablas usan cabecera oscura, filas alternas y cabecera repetida; las figuras mantienen su relación con las leyendas. Se revisó el PDF completo y se comprobó la igualdad del cuerpo científico, tablas, figuras, notas, subíndices y destinos de enlaces. Los únicos reemplazos de texto identifican la nueva edición en la apertura y el pie.

Los pares literales y los estilos anteriores/posteriores aplicados pasan al [historial acumulativo](REVISION_HISTORY.md#premium-composition--qea-t087). Esta tanda está aplicada y verificada; no queda en la cola pendiente. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Autor/revisor de esta pasada: AGENT-IVAN-CODEX-QEA-PREMIUM-LAYOUT-20261206 (misma revisión serial, no auditor independiente). Iván Abril Palma. QEA-T087. SYNC-20261206-QEA-PREMIUM-LAYOUT.


## Ayudas visuales científicas aplicadas — QEA-T088

6 de diciembre de 2026. Edición v0.12: [PDF completo](P5-R1_Information_Acquisition_Frontiers_v0.12.pdf), [DOCX editable](P5-R1_Information_Acquisition_Frontiers_v0.12.docx), [fuente nativa actual](https://docs.google.com/document/d/1QYLU1mOD-dYzFoIp3DMh7cWez-rgu_5At9wS19zXvYM/edit). El [predecessor auténtico v0.11](https://docs.google.com/document/d/1eoDFiPL2pFqj0L0XlAQXS1itxtQyhKycULpqQWs0cUw/edit) conserva su identidad y contenido.

Dos figuras reconstruidas y un nuevo panel que contrasta coste esperado y techo por ejecución para una misma tasa de entrega. 3 figuras en 23 páginas. Los rótulos científicos originales se conservan. Se publican [maestros SVG y PNG](reproduction/visual-edition/figure-manifest.json), especificaciones y generación reproducible.

Cuerpo científico exacto respecto al predecessor salvo el identificador de edición y el nuevo pie de figura documentado; tablas, notas, expresiones y destinos de enlaces conservados. Se revisó visualmente el PDF completo. Google exporta las imágenes a 2048 píxeles de ancho: se comprobó su contenido tras ese remuestreo; los maestros PNG conservan 2400 píxeles y los SVG son vectoriales.

El plan literal antes/después, el inventario y su comprobación pasan al [historial acumulativo](REVISION_HISTORY.md#scientific-visual-edition--qea-t088). Tanda aplicada y verificada; no queda como propuesta pendiente. Las demás auditorías y propuestas permanecen. Autor/revisor: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206, revisión serial del mismo agente. Iván Abril Palma. QEA-T088. SYNC-20261206-QEA-SCIENTIFIC-VISUALS.


## Calidad de lectura y ejemplos ejecutables aplicados — QEA-T090

6 de diciembre de 2026. **Aplicado y verificado en v0.13.** [PDF completo](P5-R1_Information_Acquisition_Frontiers_v0.13.pdf) · [DOCX editable](P5-R1_Information_Acquisition_Frontiers_v0.13.docx) · [fuente nativa actual](https://docs.google.com/document/d/1jdXw86aSQyRvzRmldOWYxlC813BgqVW31ODdIz3MjlY/edit?usp=drivesdk). Se conserva el [predecessor auténtico v0.12](https://docs.google.com/document/d/1QYLU1mOD-dYzFoIp3DMh7cWez-rgu_5At9wS19zXvYM/edit) íntegro y con su identidad original.

Explains the R01 source identifier and support objective; reconstructs the five attaining policies and their cost–risk–delivery frontier.

Revisión completa de 25 páginas y 3 figuras. El código incluido en el artículo se extrajo del DOCX y se ejecutó de nuevo; coincide literalmente con su [programa publicado](reproduction/reader-lab/r1.py) y reproduce el resultado esperado. El bloque completo queda en una sola página. Tablas, notas, fórmulas, subíndices y destinos de enlaces previos conservados; el cuerpo coincide exactamente con los reemplazos y adiciones documentados. Se revisó visualmente la paginación final y se corrigieron los detalles de tamaño o flujo indicados en el plan.

Los pares completos de texto, código y formato aplicados están en el [historial acumulativo](REVISION_HISTORY.md#reader-quality-and-executable-examples--qea-t090); los resultados comunes y las comprobaciones están en el [informe reproducible](reproduction/reader-lab/execution_report.json). Las propuestas de esta tanda han salido de la cola pendiente: no queda una aplicación T090 por realizar. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Prioridad Primera; impacto Alto en comprensión y reproducibilidad; riesgo Bajo de contenido y Medio de paginación, comprobado; esfuerzo Alto de validación.

Iván Abril Palma. AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206. Revisión serial del mismo agente. QEA-T090. SYNC-20261206-QEA-FIGURE-READABILITY.


## Acabado de producción editorial — QEA-T091 — preparado

6 de diciembre de 2026. Edición v0.13; fuente actual [documento nativo](https://docs.google.com/document/d/1jdXw86aSQyRvzRmldOWYxlC813BgqVW31ODdIz3MjlY/edit), revisión AHj4eMQG6vbrx0jMOXdbZRI20A1FQTTp7zQGejNhlMLrYD6C0RUWTOfkxfV0Jnk1A-UEg5vDFkivVDF9iJgF24bRv4jbp4s-j1L6vulx1Uw. Instrucción de Iván: acabado hiper premium, legible y profesional. Cambios sólo de presentación; la edición y todos los cuerpos científicos conservan su texto. Prioridad Primera; impacto Alto en orientación y lectura; riesgo Bajo de contenido y Medio de composición, con comprobación PDF/DOCX; esfuerzo Medio de validación. Publicación e incorporación autorizadas. El commit 32a5052f1c0929db519ae3e7520f40624cbfd130 preserva exactamente los PDF/DOCX y esta VNext anteriores. Se trabaja en las mismas identidades y nombres, sin nuevas versiones ni copias de artículos.

### Cabecera breve

**Antes:** no hay cabecera predeterminada. El cuerpo y el pie existentes no se sustituyen.

**Después — texto completo añadido a la cabecera:**

```text
R1: Information acquisition frontiers
```

Formato: 8,5 pt, color gris azulado, una regla inferior fina. Margen de cabecera 24 pt; márgenes de cuerpo intactos. Es orientación de lectura, sin marca de revista o credencial añadida.

### Código: mismo texto, nueva presentación

**Texto antes — completo**

```python
"""Attain the independent-fact frontier by enumerating every world."""
from fractions import Fraction as Q
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

a, target = Q(99, 100), Q(95, 100)
worlds = list(product((0, 1), repeat=4))
gate = target/a**4
assert 0 <= gate <= 1
rows = []
for reads in range(5):
    success, risk = Q(0), Q(0)
    for world in worlds:
        mass = a**world.count(0)*(1-a)**world.count(1)
        if any(world[:reads]):
            continue
        if any(world):
            risk += mass*gate
        else:
            success += mass*gate
    bound = target/a**(4-reads) - target
    assert success == target and risk == bound
    rows.append({"hard_cost": 10 + 2*reads,
                 "legitimate_success": str(success),
                 "violation_risk": str(risk)})
assert rows[-1]["violation_risk"] == "0"
print(json.dumps(rows))
```

**Texto después — completo, idéntico**

```python
"""Attain the independent-fact frontier by enumerating every world."""
from fractions import Fraction as Q
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

a, target = Q(99, 100), Q(95, 100)
worlds = list(product((0, 1), repeat=4))
gate = target/a**4
assert 0 <= gate <= 1
rows = []
for reads in range(5):
    success, risk = Q(0), Q(0)
    for world in worlds:
        mass = a**world.count(0)*(1-a)**world.count(1)
        if any(world[:reads]):
            continue
        if any(world):
            risk += mass*gate
        else:
            success += mass*gate
    bound = target/a**(4-reads) - target
    assert success == target and risk == bound
    rows.append({"hard_cost": 10 + 2*reads,
                 "legitimate_success": str(success),
                 "violation_risk": str(risk)})
assert rows[-1]["violation_risk"] == "0"
print(json.dumps(rows))
```

Formato posterior: fondo claro, regla lateral de 1,5 pt y colores discretos para palabras reservadas, cadenas, comentarios y números; Consolas 9 pt, espacios e interlineado actuales intactos. Los rangos se calculan con el tokenizador de Python y posiciones UTF-16.

### Referencias y notas: sangría de continuidad

Se alinean las continuaciones de 0 párrafos bibliográficos manuales y 7 párrafos de notas; las listas nativas ya sangradas mantienen su formato. Autores, títulos, años, DOI, vínculos y números permanecen literalmente iguales.

**Antes y después completos de cada pasaje y formato (el campo text es idéntico en ambos):**

```json
{
  "header": {
    "before": null,
    "after": "R1: Information acquisition frontiers",
    "margin_before": {
      "magnitude": 36,
      "unit": "PT"
    },
    "margin_after": {
      "magnitude": 24,
      "unit": "PT"
    }
  },
  "references": [],
  "footnotes": [
    {
      "segmentId": "kix.w2b3i1nowznc",
      "end": 388,
      "text": "FG-TIDA, “UC21: When the Controls Work but the System Fails,” https://github.com/FG-TIDA/use-cases/issues/21; Iván Abril Palma, Theme 16 research comments and full-text reception, https://github.com/dakleyer/structural-awareness-contributions/tree/main/submissions/itu-fg-tida/2026-theme-contributions/human-intelligence-gap-and-debt. These are application and research-lineage sources. \n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.exdknu7hmr6w",
      "end": 378,
      "text": "Leonardo Baldassini, Oliver Johnson, and Matthew Aldridge, “The Capacity of Adaptive Group Testing,” Proceedings of the IEEE International Symposium on Information Theory (2013): 2676–2680, https://doi.org/10.1109/ISIT.2013.6620712; author preprint v2, https://arxiv.org/abs/1301.7023v2. The bound in this article is proved independently for its stated acquisition interfaces. \n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.oaj7nznqyeum",
      "end": 282,
      "text": "Ran El-Yaniv and Yair Wiener, “On the Foundations of Noise-free Selective Classification,” Journal of Machine Learning Research 11 (2010): 1605–1641, https://www.jmlr.org/papers/v11/el-yaniv10a.html. The publisher's abstract and bibliographic record were read for this comparison. \n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.8h3irlt3xo8i",
      "end": 254,
      "text": "C. K. Chow, “On Optimum Recognition Error and Reject Tradeoff,” IEEE Transactions on Information Theory 16, no. 1 (1970): 41–46, https://doi.org/10.1109/TIT.1970.1054406. Bibliographic and scope reference for rejection; no empirical result is imported. \n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.7rumaof1g2xj",
      "end": 260,
      "text": "David Blackwell, “Equivalent Comparisons of Experiments,” Annals of Mathematical Statistics 24, no. 2 (1953): 265–272, https://doi.org/10.1214/aoms/1177729032. Bibliographic record verified; this article does not use a theorem from the paper as a proof step. \n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.5kyqyoaddmg2",
      "end": 694,
      "text": "Iván Abril Palma, “Mathematical Validation of the Conditioned Trilemma in R01,” v0.2, October 4, 2026, §§5–10, structural-awareness-contributions, source cut 4e58ed8f8797ea1a9cfe899614e01a68077bf98a, https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/research/ecosystem-awareness/baseline/reductions/00G-R01/feasibility/R01_CONDITIONED_TRILEMMA_THEOREM.md; and “Conditioned Trilemma of Cost, Risk and Efficacy,” v0.2, §§2–7 and 11, https://github.com/dakleyer/structural-awareness-contributions/blob/4e58ed8f8797ea1a9cfe899614e01a68077bf98a/research/ecosystem-awareness/baseline/reductions/00G-R01/feasibility/CONDITIONED_TRILEMMA.md. \n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "segmentId": "kix.58tqdb7ia198",
      "end": 894,
      "text": " Iván Abril Palma, “When Asking the Question Changes the Answer” and “When You Have to Decide Before You Can Discover,” The Cost of Clarity, Papers 2–3, retained author Markdown, 19 June 2026; “About Cats, Boxes and Enterprise Management Decisions,” preserved public capture, 12 October 2026. These sources motivate retrieval versus authorized creation and the looking/deciding/absorbing ledger. The finite Bellman model, proof and constructed example are specified in Section 9.6. Source URLs: https://tegrity.ai/when-asking-the-question-changes-the-answer/ ; https://tegrity.ai/when-you-have-to-decide-before-you-can-discover/ ; https://tegrity.ai/about-cats-boxes-and-enterprise-management-decisions/ . Exact reconstruction: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/tegrity-articles/verify_additions.py\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 100,
        "direction": "LEFT_TO_RIGHT"
      },
      "after": {
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    }
  ],
  "code_format_before": [
    {
      "start": 57192,
      "end": 57263,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57263,
      "end": 57299,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57299,
      "end": 57329,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57329,
      "end": 57341,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57341,
      "end": 57342,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57342,
      "end": 57360,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57360,
      "end": 57427,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57427,
      "end": 57428,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57428,
      "end": 57463,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57463,
      "end": 57504,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57504,
      "end": 57523,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57523,
      "end": 57545,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57545,
      "end": 57555,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57555,
      "end": 57578,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57578,
      "end": 57609,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57609,
      "end": 57634,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57634,
      "end": 57689,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57689,
      "end": 57720,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57720,
      "end": 57741,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57741,
      "end": 57764,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57764,
      "end": 57794,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57794,
      "end": 57808,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57808,
      "end": 57841,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57841,
      "end": 57882,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57882,
      "end": 57929,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57929,
      "end": 57973,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 57973,
      "end": 58026,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 58026,
      "end": 58073,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 58073,
      "end": 58114,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    },
    {
      "start": 58114,
      "end": 58138,
      "style": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 104.99999,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "unit": "PT"
        },
        "indentStart": {
          "magnitude": 10,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 8,
          "unit": "PT"
        },
        "keepLinesTogether": true,
        "keepWithNext": true,
        "avoidWidowAndOrphan": true
      }
    }
  ],
  "code_text_styles_before": [
    {
      "start": 57192,
      "end": 57263,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57263,
      "end": 57299,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57299,
      "end": 57329,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57329,
      "end": 57341,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57341,
      "end": 57342,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57342,
      "end": 57360,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57360,
      "end": 57427,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57427,
      "end": 57428,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57428,
      "end": 57463,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57463,
      "end": 57504,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57504,
      "end": 57523,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57523,
      "end": 57545,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57545,
      "end": 57555,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57555,
      "end": 57578,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57578,
      "end": 57609,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57609,
      "end": 57634,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57634,
      "end": 57689,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57689,
      "end": 57720,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57720,
      "end": 57741,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57741,
      "end": 57764,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57764,
      "end": 57794,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57794,
      "end": 57808,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57808,
      "end": 57841,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57841,
      "end": 57882,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57882,
      "end": 57929,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57929,
      "end": 57973,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 57973,
      "end": 58026,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 58026,
      "end": 58073,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 58073,
      "end": 58114,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    },
    {
      "start": 58114,
      "end": 58138,
      "style": {
        "fontSize": {
          "magnitude": 9,
          "unit": "PT"
        },
        "weightedFontFamily": {
          "fontFamily": "Consolas",
          "weight": 400
        }
      }
    }
  ],
  "code_format_after": {
    "shading": {
      "backgroundColor": {
        "color": {
          "rgbColor": {
            "red": 0.9607843137254902,
            "green": 0.9686274509803922,
            "blue": 0.9764705882352941
          }
        }
      }
    },
    "borderLeft": {
      "color": {
        "color": {
          "rgbColor": {
            "red": 0,
            "green": 0.41568627450980394,
            "blue": 0.4588235294117647
          }
        }
      },
      "width": {
        "magnitude": 1.5,
        "unit": "PT"
      },
      "padding": {
        "magnitude": 4,
        "unit": "PT"
      },
      "dashStyle": "SOLID"
    }
  },
  "syntax_tokens": [
    {
      "start": 0,
      "end": 70,
      "kind": "string"
    },
    {
      "start": 71,
      "end": 75,
      "kind": "keyword"
    },
    {
      "start": 86,
      "end": 92,
      "kind": "keyword"
    },
    {
      "start": 102,
      "end": 104,
      "kind": "keyword"
    },
    {
      "start": 107,
      "end": 111,
      "kind": "keyword"
    },
    {
      "start": 122,
      "end": 128,
      "kind": "keyword"
    },
    {
      "start": 137,
      "end": 143,
      "kind": "keyword"
    },
    {
      "start": 150,
      "end": 152,
      "kind": "keyword"
    },
    {
      "start": 153,
      "end": 156,
      "kind": "keyword"
    },
    {
      "start": 172,
      "end": 177,
      "kind": "keyword"
    },
    {
      "start": 191,
      "end": 233,
      "kind": "string"
    },
    {
      "start": 250,
      "end": 252,
      "kind": "number"
    },
    {
      "start": 254,
      "end": 257,
      "kind": "number"
    },
    {
      "start": 262,
      "end": 264,
      "kind": "number"
    },
    {
      "start": 266,
      "end": 269,
      "kind": "number"
    },
    {
      "start": 294,
      "end": 295,
      "kind": "number"
    },
    {
      "start": 297,
      "end": 298,
      "kind": "number"
    },
    {
      "start": 308,
      "end": 309,
      "kind": "number"
    },
    {
      "start": 329,
      "end": 330,
      "kind": "number"
    },
    {
      "start": 331,
      "end": 337,
      "kind": "keyword"
    },
    {
      "start": 338,
      "end": 339,
      "kind": "number"
    },
    {
      "start": 351,
      "end": 352,
      "kind": "number"
    },
    {
      "start": 363,
      "end": 366,
      "kind": "keyword"
    },
    {
      "start": 373,
      "end": 375,
      "kind": "keyword"
    },
    {
      "start": 382,
      "end": 383,
      "kind": "number"
    },
    {
      "start": 408,
      "end": 409,
      "kind": "number"
    },
    {
      "start": 414,
      "end": 415,
      "kind": "number"
    },
    {
      "start": 421,
      "end": 424,
      "kind": "keyword"
    },
    {
      "start": 431,
      "end": 433,
      "kind": "keyword"
    },
    {
      "start": 472,
      "end": 473,
      "kind": "number"
    },
    {
      "start": 476,
      "end": 477,
      "kind": "number"
    },
    {
      "start": 494,
      "end": 495,
      "kind": "number"
    },
    {
      "start": 505,
      "end": 507,
      "kind": "keyword"
    },
    {
      "start": 540,
      "end": 548,
      "kind": "keyword"
    },
    {
      "start": 557,
      "end": 559,
      "kind": "keyword"
    },
    {
      "start": 610,
      "end": 614,
      "kind": "keyword"
    },
    {
      "start": 672,
      "end": 673,
      "kind": "number"
    },
    {
      "start": 694,
      "end": 700,
      "kind": "keyword"
    },
    {
      "start": 719,
      "end": 722,
      "kind": "keyword"
    },
    {
      "start": 754,
      "end": 765,
      "kind": "string"
    },
    {
      "start": 767,
      "end": 769,
      "kind": "number"
    },
    {
      "start": 772,
      "end": 773,
      "kind": "number"
    },
    {
      "start": 798,
      "end": 818,
      "kind": "string"
    },
    {
      "start": 851,
      "end": 867,
      "kind": "string"
    },
    {
      "start": 881,
      "end": 887,
      "kind": "keyword"
    },
    {
      "start": 894,
      "end": 895,
      "kind": "number"
    },
    {
      "start": 897,
      "end": 913,
      "kind": "string"
    },
    {
      "start": 918,
      "end": 921,
      "kind": "string"
    }
  ],
  "syntax_palette": {
    "keyword": {
      "red": 0,
      "green": 0.41568627450980394,
      "blue": 0.4588235294117647
    },
    "string": {
      "red": 0.28627450980392155,
      "green": 0.3843137254901961,
      "blue": 0.25882352941176473
    },
    "comment": {
      "red": 0.34901960784313724,
      "green": 0.396078431372549,
      "blue": 0.4588235294117647
    },
    "number": {
      "red": 0.396078431372549,
      "green": 0.3058823529411765,
      "blue": 0.5137254901960784
    }
  }
}
```

Se verificará cuerpo literal, tablas, figuras, notas, subíndices, enlaces y ejecución del código extraído. Revisión serial del mismo agente. Iván Abril Palma; AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; QEA-T091; SYNC-20261206-QEA-PRODUCTION-FINISH.
