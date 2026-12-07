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


## Pasada narrativa incorporada — QEA-T084

La identidad y el mandato siguen válidos mientras cambia la premisa. El caso mantiene visible la diferencia entre encajar los datos,recibir una señal y completar la recalificación.

Edición vigente: [v0.7](https://docs.google.com/document/d/15CWteCtXgxXfRXVOEsZN2_xlCOt0iGejOMgYCQroD9k/edit). Predecesor auténtico íntegro: [v0.6](https://docs.google.com/document/d/1GdIsf4rrR4g2WJtFQIBazLFw3fnszqXazpox245YUSw/edit). Los ocho pasajes y el identificador de edición quedan aplicados.

**Contraste de fidelidad:** Las secciones compatibles tienen pegado; ese pegado incumple A. Recibir señal sin revisión sigue fallando, y sólo la recalificación completada restaura el caso definido.

Los textos antes/aplicado completos y la reubicación exacta se conservan en el [historial de incorporación](REVISION_HISTORY.md#pasada-narrativa-incorporada--qea-t084). La cola activa no contiene pares pendientes de esta tanda. Prioridad Primera; impacto esperado Alto en interés y continuidad de lectura; riesgo Bajo de contenido,con cotejo completo y verificación de fuentes y objetos; esfuerzo Medio de redacción y Alto de validación/exportación. No se altera el resultado científico.

AGENT-IVAN-CODEX-QEA-NARRATIVE-20261206. QEA-T084. Iván Abril Palma. SYNC-20261206-QEA-NARRATIVE.


## Fidelidad y acabado editorial incorporados — QEA-T085

El caso conserva el pegado compatible que viola admisibilidad y su control reparado; señal recibida y recalificación completada siguen distinguiéndose. El mensaje de apertura conserva tesis, aportación específica e idea que debe retener el lector.

Edición vigente: [v0.8](https://docs.google.com/document/d/1ZVNZHhewuvhvNuvzZXo_iDTQD6OjVr9YLeuU9prHpH8/edit). Predecesor íntegro: [v0.7](https://docs.google.com/document/d/15CWteCtXgxXfRXVOEsZN2_xlCOt0iGejOMgYCQroD9k/edit), conservado en old. Se han aplicado los 1 pares de texto de este documento, su jerarquía editorial y el pie de identificación. Los pares completos y el formato antes/después están en el [historial acumulativo](REVISION_HISTORY.md#fidelidad-y-acabado-editorial-incorporados--qea-t085). No quedan pares T085 pendientes en esta VNext.

El cuerpo coincide con las sustituciones previstas; figuras, tablas, notas, subíndices y destinos de enlace se conservan. La edición forma parte del cotejo de 176 páginas, con lectura visual de todas las páginas y apertura ampliada. Prioridad Primera; impacto Alto en claridad y presentación; riesgo Bajo de contenido y Medio de paginación, verificado; esfuerzo Alto de validación. Los preparados anteriores siguen visibles en los commits e0566cc4a208633b732bdfb174a17cad56638ddf, 5640aacb1960211bf24f13f1ec750c5a7c26485c y b8331ed89358dd82c184a8eb0ccc2db69f68049e.

AGENT-IVAN-CODEX-QEA-EDITORIAL-PREMIUM-20261206. QEA-T085. Iván Abril Palma. SYNC-20261206-QEA-PREMIUM. Revisión serial de fidelidad y edición.


## Composición premium aplicada — QEA-T087

6 de diciembre de 2026. Edición v0.9: [PDF completo](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.9.pdf), [DOCX editable](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.9.docx), [fuente nativa actual](https://docs.google.com/document/d/1NKpUthinyFdo7ztjoNA6lurbEAEqkuJgF7Rc36bnPbI/edit). Se conserva el [predecessor auténtico v0.8](https://docs.google.com/document/d/1ZVNZHhewuvhvNuvzZXo_iDTQD6OjVr9YLeuU9prHpH8/edit) con su identidad original.

La tesis y la aportación existentes quedan reunidas en un recuadro de apertura. Los resultados seleccionados se distinguen con una regla lateral discreta; las tablas usan cabecera oscura, filas alternas y cabecera repetida; las figuras mantienen su relación con las leyendas. Se revisó el PDF completo y se comprobó la igualdad del cuerpo científico, tablas, figuras, notas, subíndices y destinos de enlaces. Los únicos reemplazos de texto identifican la nueva edición en la apertura y el pie.

Los pares literales y los estilos anteriores/posteriores aplicados pasan al [historial acumulativo](REVISION_HISTORY.md#premium-composition--qea-t087). Esta tanda está aplicada y verificada; no queda en la cola pendiente. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Autor/revisor de esta pasada: AGENT-IVAN-CODEX-QEA-PREMIUM-LAYOUT-20261206 (misma revisión serial, no auditor independiente). Iván Abril Palma. QEA-T087. SYNC-20261206-QEA-PREMIUM-LAYOUT.


## Ayudas visuales científicas aplicadas — QEA-T088

6 de diciembre de 2026. Edición v0.10: [PDF completo](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.10.pdf), [DOCX editable](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.10.docx), [fuente nativa actual](https://docs.google.com/document/d/1uUs3sBmqsgpGE_vt9P69lT130jytan_vZkXTYIikN28/edit). El [predecessor auténtico v0.9](https://docs.google.com/document/d/1NKpUthinyFdo7ztjoNA6lurbEAEqkuJgF7Rc36bnPbI/edit) conserva su identidad y contenido.

Seis figuras del caso UC21, la reparación, la interfaz y el certificado. 6 figuras en 15 páginas. Los rótulos científicos originales se conservan. Se publican [maestros SVG y PNG](reproduction/visual-edition/figure-manifest.json), especificaciones y generación reproducible.

Cuerpo científico exacto respecto al predecessor salvo el identificador de edición; tablas, notas, expresiones y destinos de enlaces conservados. Se revisó visualmente el PDF completo. Google exporta las imágenes a 2048 píxeles de ancho: se comprobó su contenido tras ese remuestreo; los maestros PNG conservan 2400 píxeles y los SVG son vectoriales.

El plan literal antes/después, el inventario y su comprobación pasan al [historial acumulativo](REVISION_HISTORY.md#scientific-visual-edition--qea-t088). Tanda aplicada y verificada; no queda como propuesta pendiente. Las demás auditorías y propuestas permanecen. Autor/revisor: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206, revisión serial del mismo agente. Iván Abril Palma. QEA-T088. SYNC-20261206-QEA-SCIENTIFIC-VISUALS.


## Calidad de lectura y ejemplos ejecutables aplicados — QEA-T090

6 de diciembre de 2026. **Aplicado y verificado en v0.11.** [PDF completo](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.11.pdf) · [DOCX editable](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.11.docx) · [fuente nativa actual](https://docs.google.com/document/d/1KgtPfvzi6u-pxG038RC8OqbUpxsueHC4lIkXD2Cb6jA/edit?usp=drivesdk). Se conserva el [predecessor auténtico v0.10](https://docs.google.com/document/d/1uUs3sBmqsgpGE_vt9P69lT130jytan_vZkXTYIikN28/edit) íntegro y con su identidad original.

Identifica UC21 por su título y ejecuta los 48 estados coherentes y ocho admisibles; la recalificación restaura la admisibilidad sin cambiar la autorización.

Revisión completa de 16 páginas y 6 figuras. El código incluido en el artículo se extrajo del DOCX y se ejecutó de nuevo; coincide literalmente con su [programa publicado](reproduction/reader-lab/a4_s1.py) y reproduce el resultado esperado. El bloque completo queda en una sola página. Tablas, notas, fórmulas, subíndices y destinos de enlaces previos conservados; el cuerpo coincide exactamente con los reemplazos y adiciones documentados. Se revisó visualmente la paginación final y se corrigieron los detalles de tamaño o flujo indicados en el plan.

Los pares completos de texto, código y formato aplicados están en el [historial acumulativo](REVISION_HISTORY.md#reader-quality-and-executable-examples--qea-t090); los resultados comunes y las comprobaciones están en el [informe reproducible](reproduction/reader-lab/execution_report.json). Las propuestas de esta tanda han salido de la cola pendiente: no queda una aplicación T090 por realizar. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Prioridad Primera; impacto Alto en comprensión y reproducibilidad; riesgo Bajo de contenido y Medio de paginación, comprobado; esfuerzo Alto de validación.

Iván Abril Palma. AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206. Revisión serial del mismo agente. QEA-T090. SYNC-20261206-QEA-FIGURE-READABILITY.


## Acabado de producción editorial aplicado — QEA-T091

6 de diciembre de 2026. **Aplicado y verificado en la misma edición v0.11.** [PDF completo](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.11.pdf) · [DOCX editable](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.11.docx) · [fuente nativa actual](https://docs.google.com/document/d/1KgtPfvzi6u-pxG038RC8OqbUpxsueHC4lIkXD2Cb6jA/edit). La cabecera breve identifica el artículo; el código usa fondo suave, una regla lateral y colores sintácticos discretos; las continuaciones bibliográficas y notas ganan una sangría legible. Se conserva la tipografía, el formato de las listas nativas y todos los cuerpos científicos.

16 páginas, igual número que antes. Texto, tablas, notas, fórmulas, subíndices, píxeles de las figuras, pies y destinos de enlaces coinciden con la edición previa. El código extraído del DOCX se ejecutó de nuevo con el mismo resultado. Los cambios nativos fuera de los rangos de formato acordados se cotejaron: no hay cambios adicionales. No se crean otra versión, archivo de artículo ni VNext.

El [historial acumulativo](REVISION_HISTORY.md#final-production-finish--qea-t091) conserva el plan completo antes/después, los estilos y la comprobación. El [commit anterior 32a5052](https://github.com/dakleyer/structural-awareness-contributions/commit/32a5052f1c0929db519ae3e7520f40624cbfd130) permite recuperar exactamente los PDF/DOCX anteriores a este acabado. El preparado publicado fue 05d100446aeddf30241daba79c03b627c8c2e67f. **Tanda aplicada: sale de la cola pendiente de esta VNext.** Las demás auditorías y propuestas permanecen.

Prioridad Primera; impacto Alto en orientación y lectura; riesgo Bajo de contenido y Medio de composición, comprobado; esfuerzo Medio de validación. Iván Abril Palma; AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; revisión serial del mismo agente. QEA-T091; SYNC-20261206-QEA-PRODUCTION-FINISH.


## Complete English edition applied — QEA-T092

6 December 2026. **Applied and verified in v0.12.** [Complete English PDF](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12.pdf) · [Editable English DOCX](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12.docx) · [Native English manuscript](https://docs.google.com/document/d/1qDydqghi7ct4uBpL-9g-MKJfZ0dii_3PaeOrB3HFptY/edit).

The complete manuscript, tables, figure labels, captions and reference metadata are in English. Its Spanish predecessor v0.11 remains intact in [PDF](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.11.pdf), [DOCX](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.11.docx) and [the authentic native source](https://docs.google.com/document/d/1KgtPfvzi6u-pxG038RC8OqbUpxsueHC4lIkXD2Cb6jA/edit). The full literal Spanish/English pairs and label dictionary are in the [cumulative revision history](REVISION_HISTORY.md#complete-english-editions--qea-t092).

15 pages and 6 figures verified. The exported body matches the final English text exactly. Mathematical symbols and scripted indices were checked against the source; source link targets remain intact. The embedded program is identical to its published source and runs with the same result. This translation has been applied and leaves no T092 candidate pending; earlier audits and unrelated proposals remain visible.

Priority First; expected impact High for international readership; translation risk Medium, checked against source; preservation risk Low because the Spanish source remains intact; validation effort High. Iván Abril Palma; AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; serial same-agent review. SYNC-20261206-QEA-ENGLISH-EDITIONS.

## Claude edition audit — 7 December 2026

**QEA-T094. Reviewer: Codex, same-agent serial preservation and semantic review, at Iván Abril Palma's request.** Source cut: [2a1ce1717843b647af5c1b129afec3319032aa1f](https://github.com/dakleyer/structural-awareness-contributions/commit/2a1ce1717843b647af5c1b129afec3319032aa1f). This cumulative VNext remains the review record for this logical paper, not another article. Its exact predecessor is Git blob `2c303ca8a6b1a5325ac5d5921929ae62ffb47538` at that cut; this audit appends to it without replacing earlier work.

### Preservation and meaning

Compared [the English source DOCX](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12.docx) with [Claude's readable DOCX](readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.docx), [readable PDF](readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.pdf), and the paragraph entries in the [edit log](readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf) and [CSV](readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.csv). Both DOCX files contain 186 nonempty main-body paragraphs. The log lists 63 edited passages: 16 were restored to the author text and 47 rewrites remain. Actual changed paragraphs match the log exactly, with no unlogged paragraph change or mismatched before/current passage.

Tables, native footnote/endnote XML, native mathematics, subscript/superscript run sequences and embedded images are unchanged in the DOCX comparison. The Greek and mathematical-operator sequences in the rewritten paragraphs are preserved. The 14-page readable PDF accounts for the prose after resolving caption styling, running headers, page breaks and footnote calls; all external URL targets found in the original PDF remain in the readable PDF. Mathematical typesetting and redrawn figures are not byte-identical PDF objects.

Read the word-level changes, then the surrounding source and revised passages where agency, modality or mathematical language could shift. No substantive loss or dilution was identified in the 47 retained prose rewrites of this paper. No replacement is proposed merely to reverse stylistic improvement. Abstract/reading-guide/conclusion restoration is reflected in the current files. This is a preservation and editorial-semantic audit; it does not purport to be an independent reproof of every theorem.

### Edition and reader route

A4-S1 remains the supplement to P4, with a separate deposit planned; it is not an eighth principal article. The versioned source remains unchanged relative to the 6 December English publication. The readable and editorial files are derivatives within the same Contributions repository. Their README distinguishes reading from authoritative source wording. The current native Google manuscript still contains the pre-Claude author text; Git publication has not synchronized the readable rewrite into that manuscript. For the common index, manifest and log-coverage findings, see [the companion audit in P2](P2_VNext.md#claude-edition-audit--7-december-2026). No file move, deletion, article promotion or manuscript edit is performed by this audit.

## Current canonical English edition — adopted 7 December 2026

**QEA-T095 — Iván Abril Palma's explicit GO.** The current canonical reader files are Claude's English PDF and DOCX in `readable-edition/`, named in [the single publications entry](PUBLICATIONS.md#current-english-editions). There are seven main papers plus A4-S1 as P4's supplement. Earlier author-wording, Spanish and journal-preparation files remain historical/source or alternative preparation material; they are not competing current reading editions. The common index and README put their records under “Editorial discussion, audits and previous editions”.

The complete approved navigation/identity units are preserved at [the pre-application plan](https://github.com/dakleyer/structural-awareness-contributions/blob/428a4f01366ad22bf17d32e7dc3d47b6c0131497/research/structural-awareness/publications/P2_VNext.md#qea-t095--authorised-canonical-english-reading-wave--7-december-2026). This adoption changes edition authority and navigation, not this paper's scientific result. Apart from the one remaining P1 caption restoration, the selected paper files are retained byte-for-byte from Claude's latest source cut `441bd83366a4f01ed2730c1f20ecebf3874da0f0`. Current files have SHA256 and Git identities in the manifest; original source records are retained. The authorised adoption is applied and leaves no QEA-T095 promotion candidate pending. Earlier scientific audits and unrelated proposals retain their own states.

Reviewer/publisher: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; sponsor/decision: Iván Abril Palma; serial same-agent application review. SYNC-20261207-QEA-CLAUDE-CANONICAL.
