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


## Edición de fluidez y comprensión incorporada — QEA-T083

El caso se explica antes de su representación: los datos se pueden pegar y la operación puede incumplir A. Se distingue observar el cambio, recibir la señal y completar la recalificación, conservando el control clásico y la correspondencia formal.

Edición vigente: [v0.6](https://docs.google.com/document/d/1GdIsf4rrR4g2WJtFQIBazLFw3fnszqXazpox245YUSw/edit). Predecesor íntegro: [v0.5](https://docs.google.com/document/d/1NalQxfFdbfghnQFuVuyWPz2H8YbaWrBE2UJAJc4XLmg/edit). Los 21 pasajes de lectura, el identificador de edición y los ajustes de formato quedan aplicados. Los textos antes/después completos y el formato antes/después se conservan en el [historial de incorporación](REVISION_HISTORY.md#edición-de-fluidez-y-comprensión-incorporada--qea-t083).

Prioridad Primera; impacto Alto en comprensión; riesgo Bajo, revisado contra las condiciones, cifras y atribuciones; esfuerzo Alto por lectura y verificación de las ediciones completas. Se mantienen los resultados y la fuerza del argumento. No queda un par de esta tanda en la cola pendiente.

AGENT-IVAN-CODEX-QEA-READABILITY-20261206. QEA-T083. Iván Abril Palma. SYNC-20261206-QEA-READABILITY. Planes preparados en 07b84358bd9b7ae2997d482f7992ab29da5c348c y 26f3c105ad243fb60a8410d1452320035c5f714e; incorporados tras cotejo literal y visual.


## Pasada narrativa y fuerza de lectura — QEA-T084

La edición hace visible el interés que ya está en el argumento: una situación concreta,la tensión que abre la pregunta y el resultado que permite resolverla. Se trabaja la cadencia y el hilo entre apertura y cierre. No añade ejemplos,factores,validaciones o promesas nuevas. El desarrollo formal y el idioma se conservan.

Fuente exacta: [v0.6](https://docs.google.com/document/d/1GdIsf4rrR4g2WJtFQIBazLFw3fnszqXazpox245YUSw/edit), commit 4aefa1d04916e44acd8ecda23d2f6dc6ae8e1b8b. Edición sucesora: v0.7. Instrucción de Iván: una lectura que enganche y sea literaria,diciendo exactamente lo mismo. Incorporación y publicación autorizadas.

**Contraste de fidelidad:** Las secciones compatibles tienen pegado; ese pegado incumple A. Recibir señal sin revisión sigue fallando, y sólo la recalificación completada restaura el caso definido.

Revisor: AGENT-IVAN-CODEX-QEA-NARRATIVE-20261206,mismo agente,lectura serial. Prioridad Primera; impacto Alto en interés y continuidad de lectura; riesgo Bajo limitado a formulaciones de prosa,contrastadas en ambos sentidos con las afirmaciones fuente; esfuerzo Medio de edición y Alto de cotejo y exportación completa. Estado: pares preparados,incorporación autorizada en curso.

### NAR-A4-S1-01

Ubicación: párrafo fuente 6,índices nativos 276–458.

Texto antes — viejo literal completo:

```text
Tesis central. En UC21 pueden seguir siendo válidos la identidad, el mandato y los registros locales mientras una dependencia modificada deja sin justificar la ejecución autorizada.
```

Texto después — propuesto completo:

```text
Tesis central. La identidad sigue siendo válida. El mandato también. Los registros locales son correctos. En UC21, todo eso puede convivir con una dependencia modificada que deja sin justificar la ejecución autorizada.
```

Razón: Dar tensión y ritmo a la misma pregunta científica, conservando el argumento, sus condiciones y su consecuencia. Impacto Alto; riesgo Bajo; coste de redacción Bajo,cotejo Medio. Dependencias: misma pregunta,condiciones,alcance,atribución y conclusión; se coteja el cuerpo completo y los objetos de la exportación. Decisión: edición de estilo autorizada por Iván.

### NAR-A4-S1-02

Ubicación: párrafo fuente 10,índices nativos 795–1019.

Texto antes — viejo literal completo:

```text
Idea que debe quedar. La continuidad de la autorización requiere llevar el cambio hasta la decisión afectada y completar su recalificación. El caso muestra exactamente qué información y qué trabajo deben llegar al receptor.
```

Texto después — propuesto completo:

```text
Idea que debe quedar. El cambio tiene que llegar hasta la decisión que afecta, y su recalificación tiene que completarse para mantener la continuidad de la autorización. El caso precisa la información y el trabajo que deben llegar al receptor.
```

Razón: Dar tensión y ritmo a la misma pregunta científica, conservando el argumento, sus condiciones y su consecuencia. Impacto Alto; riesgo Bajo; coste de redacción Bajo,cotejo Medio. Dependencias: misma pregunta,condiciones,alcance,atribución y conclusión; se coteja el cuerpo completo y los objetos de la exportación. Decisión: edición de estilo autorizada por Iván.

### NAR-A4-S1-03

Ubicación: párrafo fuente 13,índices nativos 1028–1230.

Texto antes — viejo literal completo:

```text
Varios controles pueden ser correctos por separado y, aun así, componer una operación que perdió su fundamento tras un cambio de contexto. Este anexo lo muestra mediante un caso de reparación diferida.
```

Texto después — propuesto completo:

```text
Cada control puede tener razón en su propio ámbito y la operación haber perdido su fundamento al cambiar el contexto. El caso de reparación diferida de este anexo permite seguir, paso a paso, cómo ocurre esa separación.
```

Razón: Dar tensión y ritmo a la misma pregunta científica, conservando el argumento, sus condiciones y su consecuencia. Impacto Alto; riesgo Bajo; coste de redacción Bajo,cotejo Medio. Dependencias: misma pregunta,condiciones,alcance,atribución y conclusión; se coteja el cuerpo completo y los objetos de la exportación. Decisión: edición de estilo autorizada por Iván.

### NAR-A4-S1-04

Ubicación: párrafo fuente 14,índices nativos 1230–1508.

Texto antes — viejo literal completo:

```text
Las secciones locales coinciden y pueden reunirse en una sola asignación, llamada pegado. El problema es que ese pegado incumple la condición material exigida para ejecutar. La prueba directa identifica la premisa comprometida y la recalificación que restaura la admisibilidad.
```

Texto después — propuesto completo:

```text
Los datos locales encajan: se pueden reunir en una sola asignación, el pegado. Pero encajar no basta para ejecutar. Ese pegado incumple la condición material de la operación. La prueba directa localiza la premisa comprometida y la recalificación que devuelve la admisibilidad.
```

Razón: Dar tensión y ritmo a la misma pregunta científica, conservando el argumento, sus condiciones y su consecuencia. Impacto Alto; riesgo Bajo; coste de redacción Bajo,cotejo Medio. Dependencias: misma pregunta,condiciones,alcance,atribución y conclusión; se coteja el cuerpo completo y los objetos de la exportación. Decisión: edición de estilo autorizada por Iván.

### NAR-A4-S1-05

Ubicación: párrafo fuente 21,índices nativos 2636–2963.

Texto antes — viejo literal completo:

```text
Un participante receptor debe decidir una operación a partir de varios resultados entregados por fuentes distintas: identidad, atestación, mandato, estado del plano de control y observaciones operativas. Cada resultado puede ser válido dentro de su propio contrato. La pregunta de este artículo es exclusivamente la siguiente:
```

Texto después — propuesto completo:

```text
El receptor reúne resultados de varias fuentes para decidir una operación: identidad, atestación, mandato, estado del plano de control y observaciones operativas. Cada fuente puede entregar un resultado válido dentro de su contrato. La pregunta formal empieza justo donde esas piezas se encuentran:
```

Razón: Dar tensión y ritmo a la misma pregunta científica, conservando el argumento, sus condiciones y su consecuencia. Impacto Alto; riesgo Bajo; coste de redacción Bajo,cotejo Medio. Dependencias: misma pregunta,condiciones,alcance,atribución y conclusión; se coteja el cuerpo completo y los objetos de la exportación. Decisión: edición de estilo autorizada por Iván.

### NAR-A4-S1-06

Ubicación: párrafo fuente 25,índices nativos 3338–3584.

Texto antes — viejo literal completo:

```text
La respuesta se establece mediante una construcción y una prueba completa. El lenguaje de contextos, restricciones y pegado permite separar dos preguntas: ¿coinciden los datos locales?, y ¿satisface la operación resultante su condición material?
```

Texto después — propuesto completo:

```text
La construcción y la prueba completa permiten separar dos preguntas que el caso vuelve visibles: ¿coinciden los datos locales?, y ¿cumple la operación resultante su condición material? Con ellas se establece la respuesta.
```

Razón: Dar tensión y ritmo a la misma pregunta científica, conservando el argumento, sus condiciones y su consecuencia. Impacto Alto; riesgo Bajo; coste de redacción Bajo,cotejo Medio. Dependencias: misma pregunta,condiciones,alcance,atribución y conclusión; se coteja el cuerpo completo y los objetos de la exportación. Decisión: edición de estilo autorizada por Iván.

### NAR-A4-S1-07

Ubicación: párrafo fuente 47,índices nativos 7483–7709.

Texto antes — viejo literal completo:

```text
Escenario construido (CONSTRUIDO): reparación diferida de UC21. En t₀, un autorizador aprueba la reparación r contra el estado observado de una dependencia compartida δ. Antes de ejecutar, en t₁, otro participante modifica δ.
```

Texto después — propuesto completo:

```text
Escenario construido (CONSTRUIDO): reparación diferida de UC21. En t₀, un autorizador aprueba la reparación r contra el estado observado de la dependencia compartida δ. El cambio decisivo llega antes de ejecutar: en t₁, otro participante modifica δ.
```

Razón: Dar tensión y ritmo a la misma pregunta científica, conservando el argumento, sus condiciones y su consecuencia. Impacto Alto; riesgo Bajo; coste de redacción Bajo,cotejo Medio. Dependencias: misma pregunta,condiciones,alcance,atribución y conclusión; se coteja el cuerpo completo y los objetos de la exportación. Decisión: edición de estilo autorizada por Iván.

### NAR-A4-S1-08

Ubicación: párrafo fuente 199,índices nativos 28721–29098.

Texto antes — viejo literal completo:

```text
La pregunta (P) tiene respuesta afirmativa dentro del modelo: las secciones de UC21-R son compatibles y su pegado único incumple A, mientras completar la recalificación restaura la admisibilidad. El control intermedio de señal recibida sin revisión conserva el fallo. La caracterización distingue obligación material, conocimiento entregado y proceso efectivamente completado.
```

Texto después — propuesto completo:

```text
Dentro del modelo, la respuesta a (P) es afirmativa. Las secciones de UC21-R son compatibles: encajan, y su pegado único incumple A. Completar la recalificación restaura la admisibilidad; recibir la señal sin completar la revisión deja el fallo en pie.
Así se distinguen la obligación material, el conocimiento entregado y el proceso que efectivamente se ha terminado.
```

Razón: Dar tensión y ritmo a la misma pregunta científica, conservando el argumento, sus condiciones y su consecuencia. Impacto Alto; riesgo Bajo; coste de redacción Bajo,cotejo Medio. Dependencias: misma pregunta,condiciones,alcance,atribución y conclusión; se coteja el cuerpo completo y los objetos de la exportación. Decisión: edición de estilo autorizada por Iván.

### NAR-A4-S1-VERSION

Ubicación: párrafo fuente 2,índices nativos 89–174.

Texto antes — viejo literal completo:

```text
Modelo finito, suficiencia de interfaces y certificado directo de obstrucción — v0.6
```

Texto después — propuesto completo:

```text
Modelo finito, suficiencia de interfaces y certificado directo de obstrucción — v0.7
```

Razón: Identificar la edición narrativa manteniendo la fecha original y los antecedentes. Impacto Bajo; riesgo Bajo; coste de redacción Bajo,cotejo Medio. Dependencias: misma pregunta,condiciones,alcance,atribución y conclusión; se coteja el cuerpo completo y los objetos de la exportación. Decisión: edición de estilo autorizada por Iván.

