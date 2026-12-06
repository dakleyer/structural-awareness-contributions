# A4-S1 — VNext: information limit and cross-article consistency

**Source:** [UC21 supplement v0.3 at its exact predecessor commit](https://github.com/dakleyer/structural-awareness-contributions/blob/d61012c9d07c2a5965f9b877b142552c4b29072a/research/structural-awareness/publications/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.3.pdf). **Applied reading edition:** [v0.4](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.4.pdf). One cumulative owner review for this logical supplement; no previous owner VNext exists in the source tree. Historical articles, shared reviews and receipts retain their original identities.

Author: Iván Abril Palma. Assisted author review: AGENT-IVAN-CODEX-QEA-SEVEN-20261206. Task QEA-T073; SYNC-20261206-QEA-SEVEN. Source cut d61012c9d07c2a5965f9b877b142552c4b29072a.

## Findings and disposition
The UC21 obstruction, restored variant, observation distinction and finite certificate remain unchanged. The information-limit proposition previously deduced a universal exclusion from C/D by treating D as noncomputational. Its cited 00M v0.8 instead includes method, capability and time among effective evaluation conditions. The corrected proposition proves the exact input indistinguishability limit and credits P1 D3-S1; a speed improvement can also make an adequately informed evaluation usable in time. The abstract and conclusion now state that same result.

The [portfolio review](REVISION_HISTORY.md#cross-article-review--seven-main-papers-and-the-uc21-supplement) compares all 28 pairs. It identifies this supplement as a worked P1 instance supporting P4, rather than a second independent general theorem or an eighth main paper. No other main manuscript needed alteration.

Instruction from Iván: review all seven papers and the supplement, strengthen their distinct contribution and clarity, and apply minimal grounded changes. The six linked scientific edits form one correction; documentation edits identify the edition and provenance. Scientific impact High, risk Medium because the statement changes, and effort Medium including source comparison, proof, exports and preservation. This is a drafting-agent review, not an independently authored assessment.

## Exact applied before/after record

### A4-X01 — applied

Location: native v0.3 extracted paragraph 140; exact old passage occurs once. Impact Alto; risk Medio; effort Medio: cotejo semántico, revisión de la prueba, exportación y comprobación de conservación. Priority First; batch QEA-T073.

Text before — complete literal old passage:
```text
7.2. Proposición L (el incremento de cómputo, a modelo y acceso fijos, no atraviesa C ni D). DEMOSTRADO a partir de las definiciones.
```

Text after — complete applied passage:
```text
7.2. Proposición L — límite de información a entrada fija
```

Reason: Separa el resultado informacional de una clasificación universal de C y D.

Dependencies: X01–X05 and X09 are one scientific unit; X06–X08 identify edition, predecessor and responsibility. Incorporation authorized by Iván's current instruction and verified; no pending proposal remains in this batch.

### A4-X02 — applied

Location: native v0.3 extracted paragraph 141; exact old passage occurs once. Impact Alto; risk Medio; effort Medio: cotejo semántico, revisión de la prueba, exportación y comprobación de conservación. Priority First; batch QEA-T073.

Text before — complete literal old passage:
```text
Enunciado. Fijados (p, P, q, w) y los derechos de acceso κ. Sea Δ_cómputo el conjunto de opciones que pasan a ser evaluables dentro de w exclusivamente por una aceleración algorítmica (más cómputo en menos tiempo), sin nueva evidencia, sin nuevo acceso y sin cambio de modelo. Entonces Δ_cómputo ⊆ B y Δ_cómputo ∩ (C ∪ D) = ∅.
```

Text after — complete applied passage:
```text
Enunciado. Sean w y w′ dos estados admitidos que requieren respuestas receptoras distintas, r(w)≠r(w′), pero entregan exactamente la misma entrada o(w)=o(w′). Un procedimiento cuya salida depende sólo de esa entrada y de recursos internos independientes del estado oculto no puede responder correctamente con certeza en ambos estados. Aumentar su velocidad o presupuesto de cálculo, manteniendo esa misma entrada, no elimina esta obstrucción.
```

Reason: Conserva una imposibilidad exacta con dominio y contrato explícitos.

Dependencies: X01–X05 and X09 are one scientific unit; X06–X08 identify edition, predecessor and responsibility. Incorporation authorized by Iván's current instruction and verified; no pending proposal remains in this batch.

### A4-X03 — applied

Location: native v0.3 extracted paragraph 143; exact old passage occurs once. Impact Alto; risk Medio; effort Medio: cotejo semántico, revisión de la prueba, exportación y comprobación de conservación. Priority First; batch QEA-T073.

Text before — complete literal old passage:
```text
Prueba. La pertenencia de q a C se define por ausencia de base de evaluación caracterizada; la pertenencia a D, por una barrera efectiva de evaluación de tipo no computacional (acceso, soberanía, privacidad, observabilidad, cambio estructural). Una aceleración algorítmica modifica únicamente el tiempo de cálculo de evaluaciones para las que ya existe base caracterizada y acceso; es decir, expande el subconjunto de B cuyo cuello de botella era el tiempo de cómputo. No crea bases de evaluación caracterizadas (que requieren nueva medición, evidencia o modelado: cambios de evidencia o de modelo, excluidos por hipótesis) y no elimina barreras de acceso (que requieren acuerdos, permisos o apertura de observabilidad: cambios de κ, excluidos por hipótesis). Por tanto ninguna pregunta cuya pertenencia a C o a D derive de esas ausencias cambia de relación por la aceleración. ∎
```

Text after — complete applied passage:
```text
Prueba. Para cada entrada s, el procedimiento induce una distribución de salidas K(·|s). Como o(w)=o(w′)=s, esa distribución es la misma en ambos estados. La corrección cierta en w exigiría concentrarla en r(w), y la corrección cierta en w′ en r(w′); ambas exigencias son incompatibles cuando las respuestas difieren. El argumento incluye cálculo clásico aleatorizado y cálculo cuántico que recibe el mismo estado de entrada y no accede a una nueva fuente que distinga w de w′. Es la instancia de la condición de suficiencia D3-S1 del Artículo 1, no un resultado independiente adicional. ∎
```

Reason: Prueba por la misma ley de entrada/salida; atribuye expresamente el resultado compartido con P1.

Dependencies: X01–X05 and X09 are one scientific unit; X06–X08 identify edition, predecessor and responsibility. Incorporation authorized by Iván's current instruction and verified; no pending proposal remains in this batch.

### A4-X04 — applied

Location: native v0.3 extracted paragraph 145; exact old passage occurs once. Impact Alto; risk Medio; effort Medio: cotejo semántico, revisión de la prueba, exportación y comprobación de conservación. Priority First; batch QEA-T073.

Text before — complete literal old passage:
```text
Aclaración 7.3 (contra el «jamás» de la versión anterior). La Proposición L no afirma que C o D sean inamovibles: con nueva evidencia, nuevo acceso o nueva ventana, una pregunta concreta puede salir de C o de D; de hecho ese es el objetivo de la exploración fundada. La afirmación defendible es más débil y más útil: un cálculo sobre un modelo fijo no certifica por sí solo el residual exterior ni elimina todas las fronteras de exploración; en particular, no existe quantum speedup que sustituya un acuerdo de acceso entre participantes soberanos ni la capacidad humana real de supervisión. Esto responde al Hallazgo 3 y sustituye al antiguo «Teorema Límite».
```

Text after — complete applied passage:
```text
Aclaración 7.3 — información, capacidad y recalificación. La Proposición L identifica qué aporta el cómputo: puede hacer ejecutable en plazo una evaluación cuya información ya es suficiente; no fabrica una distinción ausente de la entrada. Según 00M v0.8, D depende también del método, la capacidad y el tiempo: no se define sólo por barreras no computacionales. Cuando cambia una capacidad o una ruta efectiva de evaluación, se recalifica el aspecto concreto conforme a su nueva base. Por ello no se deduce Δ_cómputo⊆B ni la inmovilidad de C o D de sus etiquetas anteriores. Un acuerdo de acceso, una medición o un acto de autoridad conserva su función propia; su obtención no se sustituye por procesar más deprisa los mismos datos.
```

Reason: Restablece la semántica canónica sin perder el valor positivo del cálculo ni el límite probado.

Dependencies: X01–X05 and X09 are one scientific unit; X06–X08 identify edition, predecessor and responsibility. Incorporation authorized by Iván's current instruction and verified; no pending proposal remains in this batch.

### A4-X05 — applied

Location: native v0.3 extracted paragraph 171; exact old passage occurs once. Impact Alto; risk Medio; effort Medio: cotejo semántico, revisión de la prueba, exportación y comprobación de conservación. Priority First; batch QEA-T073.

Text before — complete literal old passage:
```text
Corregida la semántica A/B/C/D según 00M v0.8, el papel del cómputo (incluido cualquier futuro cómputo cuántico) queda acotado por la Proposición L: a modelo, ventana y acceso fijos, solo expande B; nuevas evidencias o accesos sí pueden recalificar preguntas fuera de C o D.
```

Text after — complete applied passage:
```text
La semántica A/B/C/D se mantiene conforme a 00M v0.8. La Proposición L prueba que acelerar el procesamiento de una entrada que identifica estados con respuestas distintas no restaura la suficiencia de esa entrada. Una nueva capacidad puede volver viable una evaluación y justificar la recalificación del aspecto correspondiente; nuevas evidencias o accesos pueden aportar la distinción que faltaba.
```

Reason: Concilia la conclusión con el enunciado y con 00M.

Dependencies: X01–X05 and X09 are one scientific unit; X06–X08 identify edition, predecessor and responsibility. Incorporation authorized by Iván's current instruction and verified; no pending proposal remains in this batch.

### A4-X06 — applied

Location: native v0.3 extracted paragraph 1; exact old passage occurs once. Impact Medio; risk Bajo; effort Bajo. Priority First; batch QEA-T073.

Text before — complete literal old passage:
```text
Modelo finito, suficiencia de interfaces y certificado directo de obstrucción — v0.3
```

Text after — complete applied passage:
```text
Modelo finito, suficiencia de interfaces y certificado directo de obstrucción — v0.4
```

Reason: Identifica la edición corregida conservando el predecesor v0.3.

Dependencies: X01–X05 and X09 are one scientific unit; X06–X08 identify edition, predecessor and responsibility. Incorporation authorized by Iván's current instruction and verified; no pending proposal remains in this batch.

### A4-X07 — applied

Location: native v0.3 extracted paragraph 199; exact old passage occurs once. Impact Medio; risk Bajo; effort Bajo. Priority First; batch QEA-T073.

Text before — complete literal old passage:
```text
Estado: edición de trabajo del anexo formal de Artículo 4, para revisión conjunta. Predecesor directo v0.2, Drive 1PuLT5ThNQUtvI7DKxkJ-pm9M6S-1SRe8-rsFlYt9BhQ, conservado íntegro en old con autoría y enlaces originales. La revisión de esta edición separa el certificado directo comprobado de la extensión cohomológica pendiente, y registra la procedencia de las aportaciones QAVA/Ximo. Publicación autónoma y DOI por su procedimiento; no se ha realizado depósito en esta tarea.
```

Text after — complete applied passage:
```text
Estado: edición v0.4 del anexo formal de Artículo 4. El predecesor directo v0.3, Drive 1oaK-rZvEINe4Z8Bo9sm_EK6d95amWes96HHxLg45NOo, permanece íntegro en old. Esta revisión conserva el modelo UC21, sus proposiciones de obstrucción, controles, certificado directo, tablas, figuras y atribuciones QAVA/Ximo; precisa la Proposición L y su conclusión mediante la condición de suficiencia de P1 y la semántica 00M v0.8. La revisión cruzada identifica su función de suplemento del cuarto artículo; no añade un octavo artículo principal. Texto antes/después y comprobación: registro de cambios del anexo . El depósito DOI mantiene su procedimiento propio.
```

Reason: Actualiza estado, predecesor y única ruta de revisión de esta edición.

Dependencies: X01–X05 and X09 are one scientific unit; X06–X08 identify edition, predecessor and responsibility. Incorporation authorized by Iván's current instruction and verified; no pending proposal remains in this batch.

Link after: the literal label “registro de cambios del anexo” points to this A4-S1_VNext.md file. A descriptive native hyperlink preserves page fit.

### A4-X08 — applied

Location: native v0.3 extracted paragraph 201; exact old passage occurs once. Impact Medio; risk Bajo; effort Bajo. Priority First; batch QEA-T073.

Text before — complete literal old passage:
```text
Versión v0.3. QEA-T065, relación QEA-T047 y madre QEA-T015. Contribution ID QEA-C-INTEGRATE-UC21-03. AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205, responsable Iván Abril Palma. SYNC-20261205-QEA-INTEGRATION-FIVE. Edición y comprobación matemática de autor asistida; revisión independiente por acordar. Firma original del antecedente: AGENT-KIMI-QEA-D3-REBUILD-20261205, QEA-C-WG-D3-REBUILD11.
```

Text after — complete applied passage:
```text
Versión v0.4. Contribution ID QEA-C-SEVEN-A4-04; QEA-T073, madre QEA-T015; AGENT-IVAN-CODEX-QEA-SEVEN-20261206; autor y responsable Iván Abril Palma; SYNC-20261206-QEA-SEVEN. Revisión cruzada y corrección matemática de autor asistida, 6 diciembre 2026. Procedencia conservada: v0.3 QEA-C-INTEGRATE-UC21-03, QEA-T065, AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205; antecedente AGENT-KIMI-QEA-D3-REBUILD-20261205, QEA-C-WG-D3-REBUILD11. Las ediciones anteriores y sus firmas permanecen en sus fuentes originales.
```

Reason: Firma atribuida a la edición actual y procedencia anterior explícita.

Dependencies: X01–X05 and X09 are one scientific unit; X06–X08 identify edition, predecessor and responsibility. Incorporation authorized by Iván's current instruction and verified; no pending proposal remains in this batch.

### A4-X09 — applied

Location: native v0.3 extracted paragraph 5; exact old passage occurs once. Impact Alto; risk Medio; effort Medio: misma unidad de corrección semántica y prueba. Priority First; batch QEA-T073.

Text before — complete literal old passage:
```text
Se demuestran la insuficiencia de resúmenes que eliminan esa diferencia y el límite de una aceleración de cómputo a modelo y acceso fijos. La edición distingue señal recibida y revisión completada, conserva los controles positivos y añade un certificado booleano verificable por enumeración. Su enlace con el Artículo 4 es el contrato que decide cuándo conservar o reconstruir una garantía.
```

Text after — complete applied passage:
```text
Se demuestran la insuficiencia de resúmenes que eliminan esa diferencia y el límite informacional de procesar entradas que no distinguen estados con respuestas receptoras diferentes. La edición distingue señal recibida y revisión completada, conserva los controles positivos y añade un certificado booleano verificable por enumeración. Su enlace con el Artículo 4 es el contrato que decide cuándo conservar o reconstruir una garantía.
```

Reason: Alinea el resumen con el contrato exacto de la Proposición L revisada.

Dependencies: X01–X05 and X09 are one scientific unit; X06–X08 identify edition, predecessor and responsibility. Incorporation authorized by Iván's current instruction and verified; no pending proposal remains in this batch.



## Comprobación y publicación de esta revisión
Se aplicaron exactamente nueve sustituciones únicas en A4-S1 v0.4: seis pasajes científicos y tres documentales. El cuerpo nativo coincide literalmente con la fuente v0.3 más esas sustituciones. La tabla y los seis archivos de imagen conservan su contenido original; los seis SHA256 de imagen coinciden con el DOCX v0.3 publicado. La extracción finita de UC21 conserva 48 estados coherentes y 8 admisibles. Las catorce páginas exportadas fueron revisadas visualmente, incluyendo el resumen, la Proposición L, la conclusión y la procedencia. Se conservan todos los archivos anteriores y los otros siete artículos no se modifican.
El índice de trabajo v0.7 y la revisión cruzada acumulativa v0.2 contienen las rutas actuales, la matriz de 28 parejas y la aplicación. La VNext propietaria del anexo conserva cada texto viejo completo y su reemplazo, estado aplicado, impacto, riesgo, esfuerzo, dependencias e instrucción de Iván.


The six original image digests (unordered set) are retained:
- SHA256 `5156ae0f920cd5d4b9701fff478b116994a39b34b1a07681ff2dabbd9c56ca2f`
- SHA256 `5a1a62fe7fb960a047278a86ff1c2eb9382395e12c4fc67e54184bbd79a86b5c`
- SHA256 `856d4833eee5d2bfa0c3dfdbcd680035a7985ef49f3016522aff7a46b8192d1e`
- SHA256 `8dc93dcf079c9fd59b391fe7cc00702f529fae8c2d3d317e20d57cf3b173fc74`
- SHA256 `bc08283abe5c6cb43a98798f666e9d090b96e9f1d67a988c1aab88995c49b1c9`
- SHA256 `f3b2a2b55a63d75156024b542ec2453ef1435201bca87311bdeb8ef4628a7ef2`

Current private working source ID: 1i3VTohp_zUWzz6pIzMr0g4WVS1Ar7YAkFF8CCZ8Gm0w; exact predecessor ID: 1oaK-rZvEINe4Z8Bo9sm_EK6d95amWes96HHxLg45NOo. The single cumulative shared review retains its previous v0.1 body as an exact prefix. No original source, result, code, figure or programme was deleted.


## Mensaje central y diferencial al comienzo — QEA-T082

**Revisión del propósito:** Se contrastaron §§3.3–4.2, certificado de §6 y §9. El pegado del caso existe y falla A; no se anuncia inexistencia de todo pegado ni un certificado cohomológico ya derivado. La señal recibida sin revisión sigue fallando. El texto sigue siendo el suplemento de P4, no un octavo artículo principal.

El bloque de apertura entrega tres elementos al lector: tesis, aportación específica e idea que debe retener. Conserva el idioma del artículo y se sitúa después de título/autoría, antes del resumen o de las notas editoriales iniciales. La adición no modifica pruebas, resultados ni el resumen existente.


**Incorporación:** el bloque inicial se aplica en [v0.5](https://docs.google.com/document/d/1NalQxfFdbfghnQFuVuyWPz2H8YbaWrBE2UJAJc4XLmg/edit). Su texto antes/aplicado completo queda en el [historial de incorporación](REVISION_HISTORY.md#aperturas-y-mapa-de-lectura-incorporados--qea-t082). El par MSG-A4-S1-01 sale de esta cola activa; se conserva la revisión del propósito y el predecesor íntegro [v0.4](https://docs.google.com/document/d/1i3VTohp_zUWzz6pIzMr0g4WVS1Ar7YAkFF8CCZ8Gm0w/edit).

AGENT-IVAN-CODEX-QEA-ARTICLE-MESSAGE-20261206. QEA-T082. Iván Abril Palma. SYNC-20261206-QEA-ARTICLE-MESSAGE.

Estado vigente: aplicado, cotejado y publicado. La intervención consta únicamente del bloque de apertura y del identificador de edición; no cambia el resumen ni las secciones previas. No queda un par de esta tanda pendiente.


## Edición de fluidez y comprensión — QEA-T083

Revisión para un lector que llega por primera vez. Se conserva el idioma del artículo. La intervención separa pregunta, definición, resultado y consecuencia; explica términos al introducirlos y organiza ejemplos y conexiones con fuentes en párrafos legibles. Las pruebas, fórmulas, resultados numéricos, figuras, tablas, notas y referencias siguen siendo parte íntegra del manuscrito.

Fuente literal: [v0.5](https://docs.google.com/document/d/1NalQxfFdbfghnQFuVuyWPz2H8YbaWrBE2UJAJc4XLmg/edit), publicada en el commit 18b44f33ce2fc4338f529e0267674aec9b2698f8. Se trabaja sobre una edición sucesora v0.6; el predecesor permanece íntegro. Revisor: AGENT-IVAN-CODEX-QEA-READABILITY-20261206, mismo agente, revisión serial. Instrucción de Iván: mejorar fluidez y legibilidad sin perder ni diluir la información; autorización vigente de incorporar y publicar.

Prioridad: Primera. Tanda: edición integral de lectura. Impacto: comprensión más directa del argumento y del uso de cada resultado. Riesgo: Bajo, limitado a formulaciones de prosa; se cotejan las condiciones y la atribución. Esfuerzo: Alto, por la lectura por secciones y la verificación de los ocho documentos y sus exportaciones. Estado: pares preparados, incorporación autorizada en curso.

### READ-A4-S1-01

Ubicación: párrafo fuente 13, índices nativos 1028–1392; fuente v0.5.

Texto antes — viejo literal completo:

```text
Controles localmente correctos pueden componer una operación que perdió su fundamento tras un cambio de contexto. Este anexo construye una reparación diferida: las secciones locales coinciden, pero su pegado no satisface la condición material de la ejecución. La prueba directa identifica la premisa comprometida y la recalificación que restaura la admisibilidad.
```

Texto después — propuesto completo:

```text
Varios controles pueden ser correctos por separado y, aun así, componer una operación que perdió su fundamento tras un cambio de contexto. Este anexo lo muestra mediante un caso de reparación diferida.
Las secciones locales coinciden y pueden reunirse en una sola asignación, llamada pegado. El problema es que ese pegado incumple la condición material exigida para ejecutar. La prueba directa identifica la premisa comprometida y la recalificación que restaura la admisibilidad.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-02

Ubicación: párrafo fuente 14, índices nativos 1392–1827; fuente v0.5.

Texto antes — viejo literal completo:

```text
Se demuestran la insuficiencia de resúmenes que eliminan esa diferencia y el límite informacional de procesar entradas que no distinguen estados con respuestas receptoras diferentes. La edición distingue señal recibida y revisión completada, conserva los controles positivos y añade un certificado booleano verificable por enumeración. Su enlace con el Artículo 4 es el contrato que decide cuándo conservar o reconstruir una garantía.
```

Texto después — propuesto completo:

```text
El anexo demuestra dos límites de información. Un resumen que elimina la diferencia relevante no permite decidir correctamente. Tampoco basta procesar más una entrada que no distingue estados para los que el receptor necesita respuestas distintas.
La edición separa la señal recibida de la revisión completada, conserva los controles positivos y añade un certificado booleano verificable por enumeración. Su conexión con el Artículo 4 es el contrato que establece cuándo se puede conservar una garantía y cuándo hay que reconstruirla.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-03

Ubicación: párrafo fuente 23, índices nativos 3122–3563; fuente v0.5.

Texto antes — viejo literal completo:

```text
La respuesta se establece mediante una construcción y una prueba completa. El lenguaje de contextos, restricciones y pegado permite describir qué datos coinciden y qué condición de la operación no se satisface. Aquí se demuestra una obstrucción de admisibilidad del modelo enriquecido; la correspondencia con contextualidad de un soporte empírico exige los objetos adicionales de §6. El resultado receptor se mantiene por su prueba directa.
```

Texto después — propuesto completo:

```text
La respuesta se establece mediante una construcción y una prueba completa. El lenguaje de contextos, restricciones y pegado permite separar dos preguntas: ¿coinciden los datos locales?, y ¿satisface la operación resultante su condición material?
Aquí se demuestra una obstrucción de admisibilidad del modelo enriquecido. Para relacionarla con la contextualidad de un soporte empírico hacen falta los objetos adicionales de §6. La prueba directa ya establece el resultado receptor.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-04

Ubicación: párrafo fuente 31, índices nativos 4964–5448; fuente v0.5.

Texto antes — viejo literal completo:

```text
Advertencia 2.3 (lección del Hallazgo 2 de la revisión cruzada). Por la Definición 2.2, la mera «validez local» de secciones compatibles dos a dos no acredita ninguna obstrucción: el haz de eventos las pega siempre. Toda la carga de la argumentación reside en definir qué asignaciones son admisibles, es decir, en el soporte y en las restricciones materiales, no en el haz de eventos. Las dos definiciones siguientes fijan ese contenido, que en la versión anterior quedó sin definir.
```

Texto después — propuesto completo:

```text
Advertencia 2.3 (lección del Hallazgo 2 de la revisión cruzada). La Definición 2.2 garantiza que las secciones compatibles dos a dos siempre se pueden pegar. Por tanto, su validez local no demuestra una obstrucción de pegado.
La cuestión es si la asignación resultante es admisible. Toda la carga del argumento está en el soporte y las restricciones materiales que fijan esa admisibilidad. Las dos definiciones siguientes precisan ese contenido, que la versión anterior no había definido.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-05

Ubicación: párrafo fuente 33, índices nativos 5449–5902; fuente v0.5.

Texto antes — viejo literal completo:

```text
Definición 2.4 (Configuración y observación local). Para cada C_i se declara supp_i⊆ℰ(C_i), las configuraciones locales admitidas. La sección σ_i representa una configuración del escenario; no presupone que el participante observe todos sus campos. El mapa o_i:supp_i→S_i declara la información que efectivamente recibe por una ruta autorizada. Esta separación permite incluir un estado real s₁ en el modelo sin inventar su observación por el receptor.
```

Texto después — propuesto completo:

```text
Definición 2.4 (Configuración y observación local). Para cada C_i se declara supp_i⊆ℰ(C_i), el conjunto de configuraciones locales admitidas. La sección σ_i representa una configuración del escenario.
Representar un campo en el modelo no significa que el participante pueda observarlo. El mapa o_i:supp_i→S_i especifica qué información recibe efectivamente por una ruta autorizada. Así se puede incluir el estado real s₁ sin atribuir al receptor una observación que no tiene.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-06

Ubicación: párrafo fuente 37, índices nativos 6222–6739; fuente v0.5.

Texto antes — viejo literal completo:

```text
Definición 2.6 (Extensión admisible y obstrucción). La familia {σ_i} admite extensión admisible si existe g∈ℰ(X) con g|C_i=σ_i para todo i y A(g)=true. Está materialmente obstruida cuando sus secciones coinciden dos a dos pero el pegado no satisface A. El pegado en el haz de eventos puede existir, y en este caso existe; lo que falla es su admisibilidad para la operación. La equivalencia con contextualidad de Abramsky–Brandenburger se examina sobre un modelo empírico y su soporte, no se infiere sólo de añadir A.
```

Texto después — propuesto completo:

```text
Definición 2.6 (Extensión admisible y obstrucción). La familia {σ_i} admite extensión admisible si existe g∈ℰ(X) con g|C_i=σ_i para todo i y A(g)=true. Está materialmente obstruida cuando sus secciones coinciden dos a dos, pero el pegado no satisface A.
En este caso el pegado existe; lo que falla es su admisibilidad para la operación. Para establecer una equivalencia con contextualidad de Abramsky–Brandenburger hay que examinar un modelo empírico y su soporte. Añadir el predicado A no establece por sí solo esa equivalencia.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-07

Ubicación: párrafo fuente 41, índices nativos 7186–7576; fuente v0.5.

Texto antes — viejo literal completo:

```text
Escenario construido (CONSTRUIDO): el caso de reparación diferida de UC21. En t₀ un autorizador autoriza la reparación r contra el estado observado de una dependencia compartida δ. Entre t₀ y t₁ (momento de ejecución), otro participante modifica δ. Ningún verificador local pasa a rojo: la atestación del ejecutor sigue válida, el mandato sigue en vigor, la política local devuelve PERMIT.
```

Texto después — propuesto completo:

```text
Escenario construido (CONSTRUIDO): reparación diferida de UC21. En t₀, un autorizador aprueba la reparación r contra el estado observado de una dependencia compartida δ. Antes de ejecutar, en t₁, otro participante modifica δ.
Los verificadores locales siguen dando resultados válidos: la atestación del ejecutor continúa vigente, el mandato permanece en vigor y la política local devuelve PERMIT. El caso pregunta qué ocurre con la base material de la operación tras ese cambio.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-08

Ubicación: párrafo fuente 43, índices nativos 7615–8037; fuente v0.5.

Texto antes — viejo literal completo:

```text
X={a,m,s₀,c,s₁,n,r_q}. Cada variable tiene los dos valores declarados en la tabla. n registra recepción oportuna de señal; r_q registra una recalificación efectivamente completada, con resultado que cubre la operación dentro del plazo. Su coherencia exige r_q=1⇒n=1. Para las versiones se exige c=1⇔s₁≠s₀. Así el predicado de admisibilidad se evalúa sobre datos del propio estado, sin una premisa externa sin representar.
```

Texto después — propuesto completo:

```text
X={a,m,s₀,c,s₁,n,r_q}. Cada variable tiene los dos valores declarados en la tabla. Conviene distinguir dos registros: n indica que la señal llegó a tiempo; r_q indica que la recalificación se completó y produjo un resultado que cubre la operación dentro del plazo.
La coherencia exige r_q=1⇒n=1. Para las versiones se exige c=1⇔s₁≠s₀. Con estas relaciones, el predicado de admisibilidad se evalúa sobre datos del propio estado, sin depender de una premisa externa sin representar.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-09

Ubicación: párrafo fuente 97, índices nativos 11166–11665; fuente v0.5.

Texto antes — viejo literal completo:

```text
La operación se autorizó contra s₀. Cuando s₁ difiere, la continuidad requiere una recalificación completada y aplicable a la nueva base dentro de la ventana; una señal pendiente no basta. A expresa esa obligación material y los resultados locales necesarios. Evaluar A con conocimiento del estado y establecer su valor con la información que recibe un participante son tareas diferentes. Si faltan datos decisivos, la salida receptora conserva not-evaluable en lugar de inventar una determinación.
```

Texto después — propuesto completo:

```text
La operación se autorizó contra s₀. Si s₁ difiere, continuar requiere una recalificación completada y aplicable a la nueva base dentro de la ventana útil. Recibir una señal que queda pendiente no cumple esa condición.
A expresa esta obligación material junto con los resultados locales necesarios. Evaluar A con conocimiento del estado es distinto de establecer su valor con la información que recibe un participante. Cuando faltan datos decisivos, la salida receptora mantiene not-evaluable.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-10

Ubicación: párrafo fuente 103, índices nativos 12304–12757; fuente v0.5.

Texto antes — viejo literal completo:

```text
Observación 3.5 (responsabilidad transversal). El cambio existe y consta en σ₂; el problema receptor es que no ha completado la revisión de la conclusión que dependía de s₀. Una observación mejor puede resolver la falta de información, pero debe llegar a la dependencia correcta y dar lugar a una recalificación aplicable. La figura y el certificado identifican esa obligación adicional sin invalidar los resultados locales que siguen siendo correctos.
```

Texto después — propuesto completo:

```text
Observación 3.5 (responsabilidad transversal). El cambio existe y queda registrado en σ₂. Lo que falta en el receptor es completar la revisión de la conclusión que dependía de s₀.
Una observación mejor puede resolver la falta de información, siempre que llegue a la dependencia correcta y dé lugar a una recalificación aplicable. La figura y el certificado identifican esa obligación adicional, preservando los resultados locales que siguen siendo correctos.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-11

Ubicación: párrafo fuente 108, índices nativos 13098–13529; fuente v0.5.

Texto antes — viejo literal completo:

```text
Se completa la ruta de señal y recalificación antes de ejecutar. La nueva sección es σ′₃=(n=1,r_q=1,s₁=v₁,m=in-force) y g′=(valid,in-force,v₀,1,v₁,1,1). Entonces A(g′)=true por la segunda disyunción. Cambian dos campos de registro que representan una condición operativa cumplida: la recalificación oportuna. El control intermedio n=1,r_q=0 sigue teniendo A=false; esa distinción impide contar la mera recepción como restauración.
```

Texto después — propuesto completo:

```text
La variante completa la ruta de señal y recalificación antes de ejecutar. Su nueva sección es σ′₃=(n=1,r_q=1,s₁=v₁,m=in-force) y su pegado es g′=(valid,in-force,v₀,1,v₁,1,1). Entonces A(g′)=true por la segunda disyunción.
Los dos campos de registro que cambian representan una condición operativa cumplida: la recalificación oportuna. En el control intermedio, n=1,r_q=0 mantiene A=false. Esta comparación distingue recibir la señal de restaurar la admisibilidad.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-12

Ubicación: párrafo fuente 110, índices nativos 13564–14093; fuente v0.5.

Texto antes — viejo literal completo:

```text
Un contrato clásico de revalidación por dependencias versionadas elimina esta obstrucción concreta cuando está implementado para ella: la autorización referencia una versión; antes de ejecutar se comprueba la dependencia vigente; un cambio material abre revisión dirigida y la ejecución afectada espera a una recalificación aplicable o adopta una respuesta autorizada del perfil. UC21-R pasa a UC21-R′ por cumplimiento de esa función. Esta ruta proporciona el control positivo frente al que se prueba el mecanismo general de EA.
```

Texto después — propuesto completo:

```text
Un contrato clásico de revalidación por dependencias versionadas elimina esta obstrucción concreta cuando está implementado para ella. La autorización referencia una versión; antes de ejecutar se comprueba la dependencia vigente. Un cambio material abre una revisión dirigida, y la ejecución afectada espera a una recalificación aplicable o adopta una respuesta autorizada del perfil.
Cumplir esa función transforma UC21-R en UC21-R′. Esta ruta es el control positivo frente al que se prueba el mecanismo general de EA.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-13

Ubicación: párrafo fuente 113, índices nativos 14503–15097; fuente v0.5.

Texto antes — viejo literal completo:

```text
La comparación prospectiva conserva R2 → congelación → R3. Que ambos resuelvan la dependencia ya conocida calibra R2; después se fijan mecanismo, fuentes, permisos, recursos y reglas generales. Un nuevo cambio admitido exige reconocer qué relación perdió fundamento y dirigir su recalificación. La reparación creada tras conocer R3 abre nueva preparación y se cuenta con su coste. Una implementación convencional que ya disponga de esa función general recibe crédito por ella. El diferencial está en la capacidad previa y la trayectoria completa, no desaparece por el empate del caso reparado.
```

Texto después — propuesto completo:

```text
La comparación prospectiva conserva la secuencia R2 → congelación → R3. Primero, resolver la dependencia ya conocida calibra R2. Después se fijan el mecanismo, las fuentes, los permisos, los recursos y las reglas generales.
El nuevo cambio admitido en R3 exige reconocer qué relación perdió fundamento y dirigir su recalificación. Una reparación creada después de conocer R3 abre nueva preparación y se cuenta con su coste. Una implementación convencional que ya tenga esa función general recibe crédito por ella. El diferencial se observa en la capacidad previa y en la trayectoria completa, también cuando el caso reparado termina en empate.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-14

Ubicación: párrafo fuente 115, índices nativos 15151–15620; fuente v0.5.

Texto antes — viejo literal completo:

```text
El modelo entrega una instancia finita, su prueba directa, una variante admisible y un comparador clásico suficiente para el caso. El formalismo de compatibilidad tiene una función concreta: separar coincidencia de datos, admisibilidad de la operación y suficiencia de la interfaz receptora. Esa separación permanece demostrada aunque se utilice un verificador booleano o de restricciones; la transferencia a un detector cohomológico conserva sus obligaciones propias.
```

Texto después — propuesto completo:

```text
El modelo entrega una instancia finita, su prueba directa, una variante admisible y un comparador clásico suficiente para el caso. El formalismo de compatibilidad permite distinguir la coincidencia de datos, la admisibilidad de la operación y la suficiencia de la interfaz receptora.
Esta separación queda demostrada también si se usa un verificador booleano o de restricciones. La transferencia a un detector cohomológico requiere, además, sus propias obligaciones de correspondencia.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-15

Ubicación: párrafo fuente 124, índices nativos 16849–17499; fuente v0.5.

Texto antes — viejo literal completo:

```text
Corolario 5.2 (el agregado del resumen perdido tampoco basta). Si las puntuaciones locales t_i dependen sólo de los mismos veredictos que coinciden en UC21-R y UC21-R′, cualquier función escalar T=F(t₁,…,t_k), monótona o no, tiene igual valor en ambos mientras A difiere. Ninguna regla basada únicamente en ese T responde correctamente en ambos casos. El resultado no afecta a un escalar calculado desde información cualificada que sí conserve la distinción: lo imposible es recuperar una diferencia que la entrada eliminó. Alcance, versión, dependencias, ventana y recalificación son una realización del contrato EHD que conserva esas distinciones.
```

Texto después — propuesto completo:

```text
Corolario 5.2 (el agregado del resumen perdido tampoco basta). Si las puntuaciones locales t_i dependen sólo de los mismos veredictos que coinciden en UC21-R y UC21-R′, cualquier función escalar T=F(t₁,…,t_k), monótona o no, tiene igual valor en ambos mientras A difiere. Ninguna regla basada únicamente en ese T responde correctamente en ambos casos.
El límite está en la información eliminada por la entrada. Un escalar calculado desde información cualificada que conserve la distinción no queda afectado por este resultado. Alcance, versión, dependencias, ventana y recalificación son una realización del contrato EHD que conserva esas distinciones.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-16

Ubicación: párrafo fuente 126, índices nativos 17500–18073; fuente v0.5.

Texto antes — viejo literal completo:

```text
Observación 5.3 (alcance de la Prop. 2). La proposición demuestra que el colapso con pérdida es insuficiente; no demuestra que ningún protocolo clásico pueda transportar los calificadores necesarios (de hecho el comparador de la Sec. 4.2 lo hace para este caso). El valor diferencial del modelo de compatibilidad es que proporciona un criterio de completitud comprobable: una interfaz es suficiente para la composición si conserva los datos necesarios para decidir A sobre las secciones que compone. Este criterio es el puente con el entregable W2 propuesto en Dossier-D1.
```

Texto después — propuesto completo:

```text
Observación 5.3 (alcance de la Prop. 2). La proposición demuestra la insuficiencia del colapso con pérdida. El comparador clásico de la Sec. 4.2 transporta los calificadores necesarios para este caso.
El modelo de compatibilidad aporta un criterio de completitud comprobable: una interfaz es suficiente para la composición si conserva los datos necesarios para decidir A sobre las secciones que compone. Éste es el puente con el entregable W2 propuesto en Dossier-D1.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-17

Ubicación: párrafo fuente 132, índices nativos 18914–19493; fuente v0.5.

Texto antes — viejo literal completo:

```text
Definición 6.2 (Objetos de la extensión cohomológica). El nervio conserva los solapamientos no vacíos. Para aplicar cohomología de Čech se necesita además un prehaz de grupos abelianos o módulos, mapas de restricción y el complejo relativo apropiado; el conjunto de asignaciones admisibles no es por sí solo ese grupo. La literatura usa la extensión abeliana del soporte de un modelo empírico y una obstrucción relativa de una sección local. Deben fijarse esos objetos y probar cómo su obstrucción refleja la admisibilidad receptora de este anexo. [Abramsky et al., 2015, §§5–6]
```

Texto después — propuesto completo:

```text
Definición 6.2 (Objetos de la extensión cohomológica). El nervio registra los solapamientos no vacíos. Para aplicar cohomología de Čech también se necesitan un prehaz de grupos abelianos o módulos, los mapas de restricción y el complejo relativo apropiado. El conjunto de asignaciones admisibles, por sí solo, no constituye ese grupo.
La literatura parte de la extensión abeliana del soporte de un modelo empírico y estudia la obstrucción relativa de una sección local. Para trasladar ese resultado hay que fijar los mismos objetos y probar cómo su obstrucción refleja la admisibilidad receptora de este anexo. [Abramsky et al., 2015, §§5–6]
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-18

Ubicación: párrafo fuente 162, índices nativos 24771–25391; fuente v0.5.

Texto antes — viejo literal completo:

```text
Programa de certificado QAVA. El borrador facilitado por Juan Emilio aporta operadores densidad epistémicos, intervalos de evidencia, canales y cota robusta por super-solución. El Artículo 4 v0.4 desarrolla conservación por restricción y transporte unitario, con la referencia analítica QAVA como control exacto. El puente con este anexo es un contrato: identificar qué premisa de aplicabilidad cambió, verificar qué certificado sigue cubriendo el problema y reconstruir lo afectado. La prueba de obstrucción no equivale por sí sola a una ampliación de C; también pueden cambiar canales, predicado de fallo o finalidad.
```

Texto después — propuesto completo:

```text
Programa de certificado QAVA. El borrador facilitado por Juan Emilio aporta operadores densidad epistémicos, intervalos de evidencia, canales y una cota robusta por super-solución. El Artículo 4 v0.4 desarrolla conservación por restricción y transporte unitario, usando la referencia analítica QAVA como control exacto.
El puente con este anexo es un contrato: identificar qué premisa de aplicabilidad cambió, verificar qué certificado sigue cubriendo el problema y reconstruir lo afectado. Una obstrucción no equivale por sí sola a ampliar C; el cambio también puede afectar a los canales, el predicado de fallo o la finalidad.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-19

Ubicación: párrafo fuente 172, índices nativos 27159–27753; fuente v0.5.

Texto antes — viejo literal completo:

```text
Criterios de contraste: (i) un par que refute la prueba bajo los mismos supuestos exigiría corregirla; (ii) un resumen que conserve la distinción relevante se acredita como suficiente, cualquiera que sea su tecnología; (iii) una solución clásica preparada para el caso es el positivo de R2, y su respuesta al nuevo R3 se evalúa sin reparación retrospectiva gratuita; (iv) los detectores adicionales necesitan mostrar qué trabajo, tiempo o capacidad ahorran frente al verificador directo. La mejora de implementación y la verdad de la caracterización formal se puntúan como preguntas distintas.
```

Texto después — propuesto completo:

```text
Criterios de contraste: (i) un par que refute la prueba bajo los mismos supuestos exigiría corregirla; (ii) un resumen que conserve la distinción relevante se acredita como suficiente, cualquiera que sea su tecnología; (iii) una solución clásica preparada para el caso es el positivo de R2, y su respuesta al nuevo R3 se evalúa sin reparación retrospectiva gratuita; (iv) los detectores adicionales deben mostrar qué trabajo, tiempo o capacidad ahorran frente al verificador directo.
La mejora de implementación y la verdad de la caracterización formal se puntúan como preguntas distintas.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-20

Ubicación: párrafo fuente 181, índices nativos 29351–29827; fuente v0.5.

Texto antes — viejo literal completo:

```text
El resultado positivo es un contrato receptor verificable: conservar las premisas vigentes, reconocer la obligación comprometida, obtener la distinción pertinente y completar la recalificación en plazo. La prueba prospectiva conserva la diferencia entre saber el evento al preparar una solución y disponer antes de una capacidad general para tratar el cambio. La línea formal, el cálculo y la protección de evidencias se integran mediante sus objetos y verificadores propios.
```

Texto después — propuesto completo:

```text
El resultado positivo es un contrato receptor verificable. Conserva las premisas vigentes, identifica la obligación comprometida, obtiene la distinción pertinente y completa la recalificación en plazo.
La prueba prospectiva distingue disponer de una capacidad general antes del cambio de preparar una solución después de conocer el evento. La línea formal, el cálculo y la protección de evidencias se integran mediante sus objetos y verificadores propios.
```

Razón: Explicar primero qué ocurre en el caso y después su representación; distinguir pegado, admisibilidad, observación y recalificación con frases completas y transiciones claras. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-21

Ubicación: párrafo fuente 154, índices nativos 23029–23763; fuente v0.5.

Texto antes — viejo literal completo:

```text
Aclaración 7.3 — información, capacidad y recalificación. La Proposición L identifica qué aporta el cómputo: puede hacer ejecutable en plazo una evaluación cuya información ya es suficiente; no fabrica una distinción ausente de la entrada. Según 00M v0.8, D depende también del método, la capacidad y el tiempo: no se define sólo por barreras no computacionales. Cuando cambia una capacidad o una ruta efectiva de evaluación, se recalifica el aspecto concreto conforme a su nueva base. Por ello no se deduce Δ_cómputo⊆B ni la inmovilidad de C o D de sus etiquetas anteriores. Un acuerdo de acceso, una medición o un acto de autoridad conserva su función propia; su obtención no se sustituye por procesar más deprisa los mismos datos.
```

Texto después — propuesto completo:

```text
Aclaración 7.3 — información, capacidad y recalificación. La Proposición L identifica qué aporta el cómputo: puede hacer ejecutable en plazo una evaluación cuya información ya es suficiente; no fabrica una distinción ausente de la entrada.
Según 00M v0.8, D depende también del método, la capacidad y el tiempo: no se define sólo por barreras no computacionales. Cuando cambia una capacidad o una ruta efectiva de evaluación, se recalifica el aspecto concreto conforme a su nueva base. Por ello no se deduce Δ_cómputo⊆B ni la inmovilidad de C o D de sus etiquetas anteriores.
Un acuerdo de acceso, una medición o un acto de autoridad conserva su función propia; su obtención no se sustituye por procesar más deprisa los mismos datos.
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-A4-S1-VERSION

Ubicación: párrafo fuente 2, índices nativos 89–174; fuente v0.5.

Texto antes — viejo literal completo:

```text
Modelo finito, suficiencia de interfaces y certificado directo de obstrucción — v0.5
```

Texto después — propuesto completo:

```text
Modelo finito, suficiencia de interfaces y certificado directo de obstrucción — v0.6
```

Razón: Identificar la nueva edición de lectura; conservar la fecha de origen y las referencias históricas. Impacto Bajo; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.



### Ajuste de paginación y tipografía detectado al renderizar

La revisión visual identifica separadores que permiten dejar un encabezado al pie de página y un estilo de título heredado en un párrafo de cierre de R1. Se corrige sólo formato, sin cambiar un carácter de contenido. Fuente exacta: edición sucesora v0.6, revisión nativa AHj4eMSbf2Fw-hYMB9f1_CT765avtuH6QpoIkkK76F10GIFnbvXtRgXZExg67aWP-cU3PkL9hwJHNQzm_t1UN4rNqdB6QkfRqO2Q6qExRtE. Estos ajustes forman parte de la misma edición de lectura.

#### READ-A4-S1-PAGE-1

Encabezado asociado: Contribución central y clave de lectura

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.
