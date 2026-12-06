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


## Segunda revisión completa de ayudas visuales — QEA-T090

6 de diciembre de 2026. Revisión serial del mismo agente, por nueva instrucción de Iván. Fuente y predecessor exacto: commit 603be96d0668a2f7e975475fe46e6bdb2a2880bd; A4-S1 v0.10. Se inspeccionaron las 43 figuras ampliadas dentro de los PDF, con sus leyendas, y se midieron posición y tamaño de letra a escala de lectura. Todas las imágenes quedan dentro de la página. Los rótulos detectados fuera de sus cajas se corrigen por tipografía local; no se cambian palabras, datos, flechas ni relaciones científicas.

Ajustes de A4-S1: 2 figuras. Impacto: Alto en legibilidad; riesgo: Bajo; esfuerzo: Bajo. Beneficio: devolver los rótulos al interior de sus cajas y mantener separación respecto a flechas y celdas. Se comprueba cada rótulo literal y la igualdad del resto de la geometría.

### A4-S1_F01.svg: atributos tipográficos

**Antes — elemento completo**
```xml
<text x="55" y="213" fill="#102A43" font-family="Arial, DejaVu Sans, sans-serif" font-size="26" font-weight="400" text-anchor="start"><tspan x="55" dy="0">Base de referencia: v₀</tspan><tspan x="55" dy="33.800000000000004">Atestación y mandato válidos</tspan></text>
```

**Después — elemento propuesto completo**
```xml
<text x="55" y="213" fill="#102A43" font-family="Arial, DejaVu Sans, sans-serif" font-size="24" font-weight="400" text-anchor="start"><tspan x="55" dy="0">Base de referencia: v₀</tspan><tspan x="55" dy="33.800000000000004">Atestación y mandato válidos</tspan></text>
```

**Antes — elemento completo**
```xml
<text x="455" y="213" fill="#102A43" font-family="Arial, DejaVu Sans, sans-serif" font-size="26" font-weight="400" text-anchor="start"><tspan x="455" dy="0">La dependencia pasa a v₁</tspan><tspan x="455" dy="33.800000000000004">El origen registra el cambio</tspan></text>
```

**Después — elemento propuesto completo**
```xml
<text x="455" y="213" fill="#102A43" font-family="Arial, DejaVu Sans, sans-serif" font-size="24" font-weight="400" text-anchor="start"><tspan x="455" dy="0">La dependencia pasa a v₁</tspan><tspan x="455" dy="33.800000000000004">El origen registra el cambio</tspan></text>
```

### A4-S1_F04.svg: atributos tipográficos

**Antes — elemento completo**
```xml
<text x="55" y="403" fill="#102A43" font-family="Arial, DejaVu Sans, sans-serif" font-size="26" font-weight="400" text-anchor="start"><tspan x="55" dy="0">Cambio; revisión completada</tspan><tspan x="55" dy="33.800000000000004">Operación justificada</tspan></text>
```

**Después — elemento propuesto completo**
```xml
<text x="55" y="403" fill="#102A43" font-family="Arial, DejaVu Sans, sans-serif" font-size="24" font-weight="400" text-anchor="start"><tspan x="55" dy="0">Cambio; revisión completada</tspan><tspan x="55" dy="33.800000000000004">Operación justificada</tspan></text>
```

### Identificación de edición

**Texto antes — completo**
```text
Modelo finito, suficiencia de interfaces y certificado directo de obstrucción — v0.10
```

**Texto después — completo**
```text
Modelo finito, suficiencia de interfaces y certificado directo de obstrucción — v0.11
```

### Identificación de edición en pie

**Texto antes — completo**
```text
Iván Abril Palma · A4-S1 · v0.10 · Preprint
```

**Texto después — completo**
```text
Iván Abril Palma · A4-S1 · v0.11 · Preprint
```

Preparación para v0.11. Autorización de Iván: revisar y corregir las ayudas visuales, publicar los ajustes. El cuerpo científico, tablas, notas, fórmulas, referencias y pies de figura se conservan. Antes de aplicar se preserva el documento nativo auténtico y el historial de Git. Publicar, releer y retirar esta tanda de la cola pendiente tras verificar la aplicación.

Firma: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; Iván Abril Palma; QEA-T090; SYNC-20261206-QEA-FIGURE-READABILITY.


## Plan consolidado — lectura desde cero y ejemplos ejecutables — QEA-T090

Instrucciones adicionales de Iván: incluir código ejecutable que transmita el resultado principal, auditar sus pruebas y hacer una lectura final desde el punto de vista de quien desconoce siglas y corpus. Este plan completa la revisión visual anterior; A4-S1 tendrá edición v0.11, incluso cuando sus figuras no necesitaban otra corrección. La preparación conserva la edición v0.10 y todo el expediente anterior. Impacto: Alto en comprensión y reproducción; riesgo: Bajo; esfuerzo: Medio, por ejecución y comprobación de la paginación.

### READER-13 — Identificar UC21 para quien llega directamente al anexo.

**Texto antes — literal completo**
```text
Cada control puede tener razón en su propio ámbito y la operación haber perdido su fundamento al cambiar el contexto. El caso de reparación diferida de este anexo permite seguir, paso a paso, cómo ocurre esa separación.
```

**Texto después — completo**
```text
Cada control puede tener razón en su propio ámbito y la operación haber perdido su fundamento al cambiar el contexto. UC21 es el caso de uso «When the controls work but the system fails»: una operación combina resultados locales válidos y puede perder su fundamento al cambiar una dependencia. El caso de reparación diferida de este anexo permite seguir, paso a paso, cómo ocurre esa separación.
```

Impacto Alto; riesgo Bajo; esfuerzo Bajo. Se comprueba coincidencia literal única en la fuente actual.

### READER-18 — Identificar como historia cronológica las notas antiguas de edición; la versión vigente sigue en portada y pie.

**Texto antes — literal completo**
```text
Control de documento y firma
```

**Texto después — completo**
```text
Historial de ediciones y atribución
```

Impacto Medio; riesgo Bajo; esfuerzo Bajo. Se comprueba coincidencia literal única en la fuente actual.

### Edición

**Texto antes**
```text
Modelo finito, suficiencia de interfaces y certificado directo de obstrucción — v0.10
```

**Texto después**
```text
Modelo finito, suficiencia de interfaces y certificado directo de obstrucción — v0.11
```

### Edición — pie

**Texto antes**
```text
Iván Abril Palma · A4-S1 · v0.10 · Preprint
```

**Texto después**
```text
Iván Abril Palma · A4-S1 · v0.11 · Preprint
```

### Adición del ejemplo ejecutable antes de «9. Conclusiones (acotadas)»

**Texto antes — contexto existente completo**
```text
9. Conclusiones (acotadas)
```

**Texto después — bloque completo y contexto conservado**
```text
Demostración ejecutable — la reparación conserva los hechos y cambia la admisibilidad
Los siete bits representan atestación, mandato, versión original, cambio, versión actual, señal y revisión completada. Se conservan el cambio real y los resultados de autorización. Lo que cambia es que la señal llega y se completa la recalificación. Copiar el bloque completo en a4_s1.py y ejecutar python a4_s1.py.

"""UC21: preserve compatible records and complete requalification."""
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

def coherent(state):
    a, mandate, old, changed, current, signal, review = state
    return changed == (old != current) and review <= signal

def admissible(state):
    a, mandate, old, changed, current, signal, review = state
    return bool(a and mandate and (old == current or signal and review))

states = [s for s in product((0, 1), repeat=7) if coherent(s)]
authorized = [s for s in states if s[0] and s[1]]
before = (1, 1, 0, 1, 1, 0, 0)
after = (1, 1, 0, 1, 1, 1, 1)
assert coherent(before) and coherent(after)
assert before[:2] == after[:2]
assert not admissible(before) and admissible(after)
assert len(states) == 48 and len(authorized) == 12
assert sum(map(admissible, states)) == 8
print(json.dumps({"coherent_states": len(states),
                  "admissible_states": sum(map(admissible, states)),
                  "before": admissible(before),
                  "after_requalification": admissible(after)}))

Resultado: hay 48 estados coherentes y 8 admisibles. El caso original no es admisible; el reparado sí lo es, con la misma autorización y la misma versión nueva.
Fuente completa y comprobación conjunta: a4_s1.py y run_all.py en el paquete reproducible de esta edición.

9. Conclusiones (acotadas)
```

El código mostrado es el archivo Python completo; no hay funciones ocultas ni dependencias externas. El ejecutor común corre los ocho ejemplos, rechaza aserciones desactivadas y contrasta 4.096 mapas de interfaz, 4.096 casos de reglas, 128 asignaciones QUBO, 401 edades del certificado, 80 ramas mundo/política, 81 perfiles de plazas, 90 perfiles modo/servicio y las 128 asignaciones UC21. Además, se ejecutaron los trece verificadores anteriores: los trece informes coinciden con sus referencias publicadas. Son reconstrucciones finitas de los modelos declarados; las demostraciones generales permanecen en el artículo.

Estado: preparado y contrastado, incorporación autorizada por Iván. Antes de dar por aplicada la tanda se comprobarán texto, imágenes, tablas, notas, enlaces, lectura remota y PDF completo. Tras aplicar, el plan literal se conserva en REVISION_HISTORY y esta VNext mantiene sólo su resultado de cierre, sin propuesta pendiente ya ejecutada.


### Última comprobación de paginación — sin cambios de texto


Las notas históricas finales se presentan a diez puntos; se evita que dos líneas queden aisladas en otra página.

**Antes — estilo**
```json
{
  "paragraphStyle": {
    "namedStyleType": "NORMAL_TEXT",
    "lineSpacing": 112,
    "direction": "LEFT_TO_RIGHT",
    "spaceAbove": {
      "unit": "PT"
    },
    "spaceBelow": {
      "magnitude": 6,
      "unit": "PT"
    },
    "keepLinesTogether": false,
    "keepWithNext": false,
    "avoidWidowAndOrphan": true
  },
  "textStyle": {}
}
```

**Después — estilo**
```json
{
  "textStyle": {
    "fontSize": {
      "magnitude": 10,
      "unit": "PT"
    }
  }
}
```

Impacto Medio; riesgo Bajo; esfuerzo Bajo. Localización en la edición de trabajo: índices 36375–37534. Se conserva cada carácter y la comparación completa del cuerpo sigue siendo obligatoria.
