# P3 — revisión acumulativa y fortalecimiento desde el corpus

Fuente lógica única: Artículo 3 — De la obstrucción a la recalificación mínima: formulación QUBO/Ising y ruta variacional cuántica — v0.6. Este expediente reúne la revisión de sus versiones; no abre una VNext por pasada.

Predecesor intacto: [v0.5](https://docs.google.com/document/d/1fCH-wWCcfGClbfvU_Hb3dObxXbMhOYWSPqHonVA3qjs/edit). Edición incorporada: [v0.6](https://docs.google.com/document/d/1BQMLjAbSSrCr6luDB0WMONZJc5UQ_HF38mzMmmMGWu0/edit). Auditoría común: [búsqueda, fuentes y decisiones](REVISION_HISTORY.md#fortalecimiento-de-los-artículos-desde-el-corpus). Revisión: AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206, QEA-T074. Autor y responsable: Iván Abril Palma.

## Decisión y alcance

Se incorpora selección de consultas por testigos con separación completa, terminación y certificado de óptimo. Hace posible resolver el mismo problema sin construir primero su matriz completa de pares.

Las pruebas, ejemplos y referencias completas están en el artículo. Se mantiene la estructura y toda la evidencia anterior. Beneficio esperado alto; riesgo científico medio por introducir un resultado formal nuevo, controlado mediante prueba explícita y reconstrucción; coste medio de lectura y mantenimiento. Los ajustes documentales llevan su valoración individual. La autorización de Iván incluye aplicar y publicar el fortalecimiento; no modifica la autoridad de sus fuentes.

## Pares literales incorporados

### P3-C02 — Identifica la nueva edición y conserva el predecesor auténtico.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 1 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.5
```

**Texto después — aplicado completo**

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.6
```

Justificación: Identifica la nueva edición y conserva el predecesor auténtico.

### P3-C11 — Expone el nuevo procedimiento en el resumen.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: scientific. Ubicación: párrafo 5 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Una instancia de seis estados y tres fuentes produce siete bits y un mínimo único de coste cinco, verificado por enumeración de 128 asignaciones. El algoritmo variacional propone candidatos; la verificación clásica comprueba su cobertura, coste y vigencia. Se distinguen selección de consultas, búsqueda de insuficiencia y reparación controlada, y se establece qué trabajo puede conservarse bajo cambio.
```

**Texto después — aplicado completo**

```text
Una instancia de seis estados y tres fuentes produce siete bits y un mínimo único de coste cinco, verificado por enumeración de 128 asignaciones. El algoritmo variacional propone candidatos; la verificación clásica comprueba su cobertura, coste y vigencia. Se distinguen selección de consultas, búsqueda de insuficiencia y reparación controlada, y se establece qué trabajo puede conservarse bajo cambio. Se añade un selector por testigos que genera restricciones conforme las necesita, con terminación finita, certificado de optimalidad y contraste exacto frente al problema completo.
```

Justificación: Expone el nuevo procedimiento en el resumen.

### P3-C12 — Añade la sección 6.1 después de la verificación y antes del cambio de contexto.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: addition. Ubicación: párrafo 83 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
7. Cambio de contexto: conservación y reconstrucción selectiva
```

**Texto después — aplicado completo**

```text
6.1. Selección por testigos: resolver sin materializar todos los pares

La construcción de U y D puede dominar el trabajo antes de ejecutar el QUBO. Una alternativa conserva el mismo problema exacto y añade sólo restricciones que un candidato todavía incumple. Se necesita un verificador de separación completo para el dominio W: dado J, devuelve un par w,w′ con o(w)=o(w′), r(w)≠r(w′) y Q_i(w)=Q_i(w′) para todo i∈J, o certifica que no existe tal par. En un dominio explícito puede hacerlo recorriendo las fibras del resumen enriquecido.

Procedimiento V3. Iniciar una lista H⊆U, posiblemente vacía. Resolver exactamente el problema de coste mínimo sujeto a cubrir sólo H. Someter el menú obtenido al separador. Si aparece un par conflictivo, añadirlo a H y repetir. Si el separador certifica ausencia, devolver el menú y su coste. Si el problema maestro resulta infactible, el menú de fuentes tampoco puede resolver el problema completo. Las consultas son las mismas funciones elegibles de §2; el separador trabaja sobre el modelo, no recibe gratuitamente una nueva observación del mundo.

Teorema V3 — terminación y óptimo verificable. Con menú finito, costes no negativos, maestro exacto y separador completo, el procedimiento termina tras como máximo |U|+1 resoluciones del maestro. Si devuelve un menú, éste es globalmente suficiente y de coste mínimo. Prueba. El candidato cubre H, de modo que cada testigo nuevo pertenece a U\H y no puede repetirse. Toda solución del problema completo satisface el maestro; su óptimo es por tanto una cota inferior del coste completo. Al terminar sin testigo, V1 certifica suficiencia global del candidato, y su coste alcanza esa cota inferior. La infactibilidad del maestro excluye cualquier cobertura de U. ∎

El registro de cada vuelta contiene las restricciones activas, el candidato, el coste y el testigo o certificado de separación. Un candidato variacional puede ocupar el lugar de proponente y el separador puede certificar su suficiencia. Para afirmar optimalidad se conserva una cota inferior independiente que alcance su coste; el muestreo variacional por sí solo no proporciona esa cota.

En la instancia de seis estados de §5, el maestro vacío propone ∅ con coste 0 y recibe el par del grupo 1. Su siguiente óptimo es Q_a con coste 3; el separador devuelve el par del grupo 3. Con esas dos restricciones el maestro elige Q_c, coste 5, y el separador confirma la cobertura completa. Tres resoluciones y dos testigos recuperan el óptimo ya demostrado sin almacenar la matriz completa de tres pares.

Esta integración utiliza el problema receptor condicional de SA-V6/PR60 y el patrón metodológico de refinamiento guiado por contraejemplos. Su prueba anterior establece específicamente la selección de consultas de este artículo. El coste del separador, del maestro y de construir sus certificados se registra además del precio de las consultas. Evitar materializar U puede reducir memoria; el ahorro de tiempo depende del separador y se mide frente al maestro completo. [14–15]

El programa de reconstrucción contrasta el procedimiento con un decodificador global independiente y enumeración completa en 43.008 perfiles de cuatro estados, tres consultas, dos observaciones iniciales y tres estructuras de costes. Incluye menús insuficientes, consultas de coste cero, empates y preguntas ya resueltas por o. En ese conjunto el máximo observado fue de cinco resoluciones; la garantía general sigue siendo |U|+1. [16]

7. Cambio de contexto: conservación y reconstrucción selectiva
```

Justificación: Añade la sección 6.1 después de la verificación y antes del cambio de contexto.

### P3-C13 — Conecta la conclusión con el nuevo algoritmo.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: scientific. Ubicación: párrafo 123 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
El beneficio arquitectónico es recuperar y mantener una base suficiente con trabajo dirigido y reutilización verificable. La vía variacional permite estudiar cómo obtener candidatos en familias mayores. Pregunta, evidencia, cálculo y decisión quedan vinculados en un contrato que sobrevive a los cambios sólo cuando sus condiciones siguen establecidas.
```

**Texto después — aplicado completo**

```text
El beneficio arquitectónico es recuperar y mantener una base suficiente con trabajo dirigido y reutilización verificable. La vía variacional permite estudiar cómo obtener candidatos en familias mayores. Pregunta, evidencia, cálculo y decisión quedan vinculados en un contrato que sobrevive a los cambios sólo cuando sus condiciones siguen establecidas. El selector por testigos conserva ese mismo óptimo con una lista creciente de obligaciones, y hace explícito qué cota y qué comprobación permiten certificarlo.
```

Justificación: Conecta la conclusión con el nuevo algoritmo.

### P3-C14 — Añade fuentes y reproducción antes de la firma.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 144 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Anexo B. Versión y firma
```

**Texto después — aplicado completo**

```text
[14] Tegrity.AI. Formal core: dynamic sufficiency, bounded distinctions and explicit proof obligations, PR60, §4.1: separación condicional dados los resultados ya disponibles. Borrador abierto, corte fijado. Texto fuente.
[15] Clarke, E., Grumberg, O., Jha, S., Lu, Y., y Veith, H. (2003). Counterexample-Guided Abstraction Refinement for Symbolic Model Checking. Journal of the ACM 50(5), 752–794. Vecino metodológico de refinamiento; la prueba V3 de este artículo establece el caso de consultas. Texto fuente.
[16] Reconstrucción exacta de ampliaciones del corpus a artículos, QEA-T074: 43.008 perfiles de selección por testigos frente a enumeración completa. Código y resultados.
Anexo B. Versión y firma
```

Justificación: Añade fuentes y reproducción antes de la firma.

### P3-C15 — Actualiza el alcance y predecesor exacto.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 145 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Predecesor directo: Artículo 3 — De la obstrucción a la recalificación mínima: formulación QUBO/Ising y ruta variacional cuántica — v0.4, Drive 1ZDYTCFXvv_ouI0AlALmkOqUQ4iprs9xT5hHKziR11IM, conservado íntegro en old. Esta edición integra aportaciones de las fuentes QAVA/Ximo valoradas en T064, añade ayudas visuales y conserva las pruebas, las tablas y la atribución acumuladas. Las propuestas de experimento mantienen su estado de ejecución.
```

**Texto después — aplicado completo**

```text
Predecesor directo: Artículo 3 v0.5, Drive 1fCH-wWCcfGClbfvU_Hb3dObxXbMhOYWSPqHonVA3qjs, conservado íntegro en old. Esta edición v0.6 conserva el QUBO/Ising, las 128 asignaciones y las tres familias de objetivos, y añade selección por testigos con prueba y reconstrucción independiente. Las fuentes QAVA/Ximo, figuras, tablas y atribuciones anteriores permanecen. La única revisión propietaria es P3_VNext en el índice público.
```

Justificación: Actualiza el alcance y predecesor exacto.

### P3-C16 — Firma actual y procedencia preservada.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 147 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Versión 0.5. Contribution ID QEA-C-INTEGRATE-A3-05. QEA-T065, relación QEA-T047 / QEA-T048 y madre QEA-T015. AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205; responsable Iván Abril Palma; UTC 2026-12-05T19:49:52.387Z; SYNC-20261205-QEA-INTEGRATION-FIVE. Edición de trabajo en Inputs; integración documental y revisión matemática/visual de autor asistida. Las figuras numéricas usan las instancias exactas declaradas. Revisión conjunta y autoría final por acordar.
```

**Texto después — aplicado completo**

```text
Versión 0.6. Contribution ID QEA-C-CORPUS-P3-06; QEA-T074, madre QEA-T015; AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206; autor y responsable Iván Abril Palma; SYNC-20261206-QEA-CORPUS-STRENGTH. Edición asistida y comprobación exacta. Predecesor v0.5: QEA-C-INTEGRATE-A3-05, AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205. La reconstrucción original y el papel de QAVA/Ximo conservan las atribuciones registradas; no se asignan nuevas coautorías.
```

Justificación: Firma actual y procedencia preservada.

## Comprobación de incorporación

Las cuatro ampliaciones están incorporadas en P1 v1.1, P3 v0.6, P4 v0.5 y P6/R2 v0.3. Son cuatro unidades sustantivas, documentadas mediante 26 sustituciones literales de pasajes y una nota nativa adicional. Cada cuerpo final coincide exactamente con su predecesor más las sustituciones registradas; las doce notas anteriores de R2 se conservan y la nueva queda atribuida a DG3/MSCA.

Se conservaron por identidad binaria las 21 figuras de estas cuatro fuentes y por contenido sus siete tablas. Se revisó la maquetación de las 59 páginas PDF (12, 12, 12 y 23). Las ediciones precedentes siguen íntegras tanto en GitHub como en la carpeta privada old; no se modificaron los programas, resultados ni documentos fuente del corpus.

La reconstrucción estándar comprueba 5.832 modelos de refinamiento (17.496 pares), 43.008 modelos de consultas, 11.664 trazas terminales de operadores, 5.625 modelos de recursos (22.500 controles duales) y seis intercalaciones de reserva, sin comprobaciones fallidas. El informe distingue las trazas terminales de la construcción absorbente de primer paso; son reconstrucciones finitas, no nuevas mediciones de campo.

[Programa y resultados](reproduction/REPRODUCTION.md#corpus-to-articles--four-proved-additions). Los enlaces de PR58 y PR60 fijan sus cabezas abiertas: se atribuye su contribución sin presentar esos PR como incorporados al canon. Los cambios listados están aplicados; no constituyen una cola pendiente.


## Conciliación con las incorporaciones de Tegrity.AI

R1 v0.3 incorpora consultas que pueden cambiar el estado institucional mediante una transición autorizada. P3 v0.6 ya exige volver a modelar cuando consultar o declarar cambia el mundo: su selección exacta se refiere a un menú pasivo bajo el contrato declarado. No se traslada la garantía estática de P3 a la política dinámica de R1. Se conserva el cuerpo de P3 y sus costes propios; [R1 §9.6 y pares aplicados](R1_VNext.md) especifican estado, tiempo, coste y política.

Revisión: AGENT-IVAN-CODEX-QEA-TEGRITY-20261206 · QEA-T075 · Iván Abril Palma. Comentario de relación registrado también en el documento emisor.


## Segunda pasada — v0.7 incorporada

La condición de diversidad de raíces conserva suficiencia de P1 tras pérdidas declaradas; no garantiza un error numérico de P1-N1 sin establecer el conjunto de valores de la pregunta. R1 conserva un contrato de políticas con transiciones autorizadas: V4 es una selección pasiva precomprometida. El coste fijo del menú no se convierte en gasto esperado por ejecución. Se registra también la recepción en R1.

### P3-S2-01 — Identifica la edición actual.

Estado: **aplicado y comprobado**. Fuente anterior: P3 v0.6. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.6
```

Texto después — aplicado completo:

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.7
```

Justificación: Identifica la edición actual.

### P3-S2-02 — Integra el nuevo resultado en el resumen.

Estado: **aplicado y comprobado**. Fuente anterior: P3 v0.6. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Una instancia de seis estados y tres fuentes produce siete bits y un mínimo único de coste cinco, verificado por enumeración de 128 asignaciones. El algoritmo variacional propone candidatos; la verificación clásica comprueba su cobertura, coste y vigencia. Se distinguen selección de consultas, búsqueda de insuficiencia y reparación controlada, y se establece qué trabajo puede conservarse bajo cambio. Se añade un selector por testigos que genera restricciones conforme las necesita, con terminación finita, certificado de optimalidad y contraste exacto frente al problema completo.
```

Texto después — aplicado completo:

```text
Una instancia de seis estados y tres fuentes produce siete bits y un mínimo único de coste cinco, verificado por enumeración de 128 asignaciones. El algoritmo variacional propone candidatos; la verificación clásica comprueba su cobertura, coste y vigencia. Se distinguen selección de consultas, búsqueda de insuficiencia y reparación controlada, y se establece qué trabajo puede conservarse bajo cambio. Se añade un selector por testigos que genera restricciones conforme las necesita, con terminación finita, certificado de optimalidad y contraste exacto frente al problema completo. La cobertura se extiende a pérdidas de grupos de origen compartido, con condición necesaria y suficiente y un ejemplo donde dos copias baratas no sustituyen dos raíces distintas.
```

Justificación: Integra el nuevo resultado en el resumen.

### P3-S2-03 — Añade la sección completa con prueba, ejemplo y contrato de uso.

Estado: **aplicado y comprobado**. Fuente anterior: P3 v0.6. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
7. Cambio de contexto: conservación y reconstrucción selectiva
```

Texto después — aplicado completo:

```text
6.2. Consultas suficientes que sobreviven a la pérdida de una raíz común

Una cobertura puede depender de varias copias de una sola fuente. El contrato de procedencia del corpus distingue evidencia directa, heredada y dependencia compartida; la ingeniería de redes trata un problema análogo mediante grupos de riesgo compartido. RFC 4202 §2.3 permite que un enlace pertenezca a varios grupos y mantiene desconocida una agrupación no suministrada. Aquí se fija primero el caso de un grupo g(i) por consulta y pérdidas completas de hasta k grupos conocidos. Las respuestas supervivientes conservan su veracidad y elegibilidad. [17,19]

Proposición V4 — cobertura resistente por grupos. Un menú J sigue siendo suficiente para r tras cualquier pérdida de hasta k grupos si y sólo si, para cada par p∈U,
|{g(i):i∈J y p∈D_i}|≥k+1.

Prueba. Si los separadores seleccionados de un par pertenecen a k grupos o menos, perder esos grupos deja el par indistinguible. Si pertenecen a k+1 grupos o más, ninguna pérdida de hasta k grupos elimina todos sus separadores. Todo par conflictivo sigue cubierto y V1 establece suficiencia. ∎

La selección de coste mínimo sigue siendo exacta. Para cada par p y grupo g, añádase y_pg binaria con
y_pg≤Σ_{i:g(i)=g, p∈D_i}x_i,     Σ_g y_pg≥k+1,
y manténgase el objetivo Σ_i c_i x_i y las demás restricciones del menú. Existe una asignación de y si y sólo si los grupos seleccionados cumplen V4. Las desigualdades pueden convertirse con las holguras y penalizaciones de §4; la cota de penalización se vuelve a establecer para el nuevo objetivo completo. El precio es el del menú precomprometido, sin suponer un reembolso por una consulta caída.

Ejemplo. Dos mundos exigen respuestas 0 y 1. Tres consultas elegibles revelan el bit correcto; cuestan 1, 1 y 4. Las dos baratas dependen de la misma raíz A; la tercera de B. Exigir dos consultas elige las baratas, coste 2, pero perder A elimina ambas. Resistir la pérdida de un grupo exige una consulta de A y la de B: coste mínimo 5. El certificado explica por qué hace falta diversidad de origen en vez de contar copias.

Cuando una consulta depende de varios grupos Γ_i, no se usa el atajo de k+1 etiquetas. La condición exacta es
Σ_{i:p∈D_i, Γ_i∩F=∅}x_i≥1 para todo p∈U y todo F⊆G con |F|≤k.
Se deriva aplicando V1 a las consultas que sobreviven a F. El separador puede devolver el par y el conjunto de grupos cuya pérdida lo deja sin resolver; el procedimiento de §6.1 conserva su argumento de cota inferior sobre esta familia finita de restricciones.

El producto arquitectural es un menú con reserva informacional verificable. Una dependencia de origen desconocida sigue siendo una obligación de cualificación; no se transforma en independencia estadística. Los costes de descubrir grupos, verificar elegibilidad y separar fallos se contabilizan junto al cálculo. La reconstrucción contrasta ambas formulaciones con la decodificación directa después de cada pérdida, incluidas dependencias superpuestas. [18]

7. Cambio de contexto: conservación y reconstrucción selectiva
```

Justificación: Añade la sección completa con prueba, ejemplo y contrato de uso.

### P3-S2-04 — Conecta el resultado con el producto del artículo.

Estado: **aplicado y comprobado**. Fuente anterior: P3 v0.6. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
El beneficio arquitectónico es recuperar y mantener una base suficiente con trabajo dirigido y reutilización verificable. La vía variacional permite estudiar cómo obtener candidatos en familias mayores. Pregunta, evidencia, cálculo y decisión quedan vinculados en un contrato que sobrevive a los cambios sólo cuando sus condiciones siguen establecidas. El selector por testigos conserva ese mismo óptimo con una lista creciente de obligaciones, y hace explícito qué cota y qué comprobación permiten certificarlo.
```

Texto después — aplicado completo:

```text
El beneficio arquitectónico es recuperar y mantener una base suficiente con trabajo dirigido y reutilización verificable. La vía variacional permite estudiar cómo obtener candidatos en familias mayores. Pregunta, evidencia, cálculo y decisión quedan vinculados en un contrato que sobrevive a los cambios sólo cuando sus condiciones siguen establecidas. El selector por testigos conserva ese mismo óptimo con una lista creciente de obligaciones, y hace explícito qué cota y qué comprobación permiten certificarlo. La cobertura se extiende a pérdidas de grupos de origen compartido, con condición necesaria y suficiente y un ejemplo donde dos copias baratas no sustituyen dos raíces distintas.
```

Justificación: Conecta el resultado con el producto del artículo.

### P3-S2-05 — Añade las fuentes y la ruta exacta de reconstrucción.

Estado: **aplicado y comprobado**. Fuente anterior: P3 v0.6. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Anexo B. Versión y firma
```

Texto después — aplicado completo:

```text
[17] Kompella, K., y Rekhter, Y., eds. (2005). RFC 4202, Routing Extensions in Support of GMPLS, §2.3: grupos de riesgo compartido y dependencias múltiples. Fuente primaria: https://www.rfc-editor.org/rfc/rfc4202.html#section-2.3
[18] Reconstrucción exacta QEA-T076: pérdidas por grupo y decodificación tras el fallo, incluidas dependencias superpuestas. https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/second-pass/verify_second_pass.py
[19] 04 General Functional Interfaces Agentic Security v0.5 integrated, procedencia directa/heredada, raíz compartida y cualificación del receptor; corte 590c284. https://github.com/dakleyer/structural-awareness-contributions/blob/590c284f4694424e440b1fba066d7ae14a4a9e50/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md
Anexo B. Versión y firma
```

Justificación: Añade las fuentes y la ruta exacta de reconstrucción.

### P3-S2-06 — Registra la incorporación y conserva la procedencia anterior.

Estado: **aplicado y comprobado**. Fuente anterior: P3 v0.6. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Versión 0.6. Contribution ID QEA-C-CORPUS-P3-06; QEA-T074, madre QEA-T015; AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206; autor y responsable Iván Abril Palma; SYNC-20261206-QEA-CORPUS-STRENGTH. Edición asistida y comprobación exacta. Predecesor v0.5: QEA-C-INTEGRATE-A3-05, AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205. La reconstrucción original y el papel de QAVA/Ximo conservan las atribuciones registradas; no se asignan nuevas coautorías.
```

Texto después — aplicado completo:

```text
Versión 0.6. Contribution ID QEA-C-CORPUS-P3-06; QEA-T074, madre QEA-T015; AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206; autor y responsable Iván Abril Palma; SYNC-20261206-QEA-CORPUS-STRENGTH. Edición asistida y comprobación exacta. Predecesor v0.5: QEA-C-INTEGRATE-A3-05, AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205. La reconstrucción original y el papel de QAVA/Ximo conservan las atribuciones registradas; no se asignan nuevas coautorías.

Edición actual incorporada v0.7: QEA-C-S2-P3-07; QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS. Se añaden prueba y ejemplo de esta segunda pasada; se conservan todas las figuras, tablas, fuentes y resultados anteriores. Predecesor v0.6: https://docs.google.com/document/d/1BQMLjAbSSrCr6luDB0WMONZJc5UQ_HF38mzMmmMGWu0/edit . Pares aplicados en la misma P3_VNext.
```

Justificación: Registra la incorporación y conserva la procedencia anterior.


Estado de esta tanda: incorporada. Los 23 pares literales y la nota adicional se aplicaron en sus ediciones; las propuestas y auditorías anteriores permanecen visibles como historia. Las fuentes y pruebas del informe común fijan las dependencias; ninguna incorporación se traslada automáticamente a un contrato distinto. Firma QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS.


### Comprobación de preservación y cierre de esta incorporación

Los cuatro cuerpos coinciden literalmente con sus predecesores más los 23 pares registrados. Se conservan las 21 figuras por bytes y el contenido de las siete tablas; las trece notas nativas anteriores de R2 permanecen y se añadió una. Las ediciones completas tienen 13 páginas (P1), 14 (P3), 13 (P4) y 24 (R2): 64 páginas revisadas visualmente. Los ajustes de maquetación se limitaron a los pasajes añadidos/reemplazados, la conservación de su alineación original y el párrafo final nuevo; no alteran texto. Los siete predecesores nativos se leyeron de vuelta sin cambios. P2, R1, R3 y A4-S1 conservan sus cuerpos. Las únicas VNext receptoras preservan sus prefijos completos. No queda un cambio editorial listo de esta tanda pendiente de incorporar.


## Fuentes FG-TIDA incorporadas — v0.8

#### P3 — v0.8

Estado: incorporado en el sucesor nativo y en su edición de lectura. Prioridad: Primera. Tanda FG-TIDA. Impacto: Alto — Conecta la reserva de fuentes con las tres relaciones de procedencia discutidas públicamente y hace comprobable la cualificación de cada consulta. Riesgo: Bajo — adición explicativa y bibliográfica; no se modifica teorema, modelo, dato, resultado ni contrato de otro documento. Coste/esfuerzo: Medio — lectura de fuentes, contraste de atribución, recálculo cuando procede, exportación y comprobación. Instrucción de Iván: fortalecer e incorporar/publicar los cambios sustentados, con viejo/nuevo y conservación del resto. Dependencia: perfil y alcance de cada fuente, identificados en el propio pasaje. La fuente original del corpus permanece sin editar.

Fuente antes: https://docs.google.com/document/d/1m5EADsb2l5mJPeHgENuUV_dkEICrqKA8WBAJkkBmvqw/edit . Sucesor: https://docs.google.com/document/d/1nJdgRsiKtgUTPosU7Nyre98-OlNcYTSNYoOQgu8f9s0/edit . Inserción inmediatamente antes del encabezado existente que se conserva.

**Texto antes — viejo literal completo del contexto afectado**

```text
11. Trabajo conjunto y productos normalizables
```

**Texto después — contexto conservado y adición completa**

```text
De los objetos de FG-TIDA a una instancia de consultas verificable. La discusión de Theme 60 distingue referencias con independencia establecida, referencias con una raíz compartida conocida y referencias cuya relación material no se puede establecer. El primer planteamiento fue una comparación propuesta por el autor de este artículo, no un resultado de interoperabilidad ya ejecutado. El contraste da una entrada concreta para §6.2: cada consulta debe vincularse a la evidencia que entrega y a las dependencias de origen efectivamente establecidas; contar proveedores o réplicas no sustituye ese mapa. Una relación desconocida permanece como tal y no crea dos grupos de fallo independientes. [FG7]
Banga añade una separación útil para el verificador: evidencia disponible, evidencia realmente presentada, estado medido/afirmado/no evaluado y decisión sobre la acción exacta. Aplicada aquí, una consulta seleccionada por el optimizador sólo cubre un par cuando el resultado autorizado y disponible en la ventana realmente permite separarlo. El perfil puede registrar esa cadena consulta–resultado–distinción–raíz; el verificador comprueba la cobertura y la reserva con esos objetos, sin exigir un formato universal nuevo. Esto vuelve implementable la reducción QUBO y permite comparar solvers sobre la misma instancia cualificada. [FG11]
[FG7] Pam Dixon, World Privacy Forum, Theme 60, separación entre el contenido del registro de autoridad y el alcance/recencia de su consulta, 6 noviembre 2026: https://github.com/FG-TIDA/themes/issues/60#issuecomment-6684353762 . Iván Abril Palma, tres casos de composición de referencias, 15 noviembre 2026: https://github.com/FG-TIDA/themes/issues/60#issuecomment-6893314577 .
[FG11] Rishabh Banga, Theme 16, source binding and separation of available authority/capacity, presented evidence, exact-action decision and operational effect, updated 30 November 2026: https://github.com/FG-TIDA/themes/issues/16#issuecomment-7291646574 .

11. Trabajo conjunto y productos normalizables
```

**Identificación de edición — antes**

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.7
```

**Identificación de edición — después**

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.8
```


**Comprobado y aplicado.** La edición anterior se conserva íntegra; el cuerpo esperado coincide literalmente, y las figuras, tablas y notas anteriores se conservaron. Revisión conjunta: [fuentes, contraste y límites](REVISION_HISTORY.md#fortalecimiento-con-fuentes-fg-tida--qea-t077). Esta adición sale de la cola pendiente: ya está en la edición de lectura. Firma: AGENT-IVAN-CODEX-QEA-FGTIDA-20261206; Iván Abril Palma; QEA-T077.


## Auditoría de argumentos y fuentes — QEA-T078

**Aplicado en v0.9.** [Contraste conjunto y fuentes](REVISION_HISTORY.md#auditoría-y-contraste-adversarial-de-claims--qea-t078).

#### P3 — argumentos y contraargumentos

| Afirmación examinada | Objeción fuerte | Resolución que sostiene el resultado | Evidencia |
|---|---|---|---|
| Suficiencia/cobertura V1 | Es minimum test cover o set cover conocido. | Se reutiliza esa base explícitamente. U(r/o) conserva sólo los pares relevantes a la respuesta; la instancia nueva demuestra coste1frente2 para identificación completa. | V1; EC3; nueva enumeración4menús |
| QUBO V2 | Un mínimo de energía puede dejar pares sin cubrir. | Con costes no negativos y lambda mayor que su suma, una violación entera cuesta más que una cobertura completa; las holguras necesarias se representan. | §4,V2 |
| Separación perezosa V3 | Un separador incompleto puede dar falso éxito. | La garantía usa maestro exacto y separador completo; cada testigo nuevo elimina un caso distinto y la cota inferior del maestro certifica optimalidad al terminar. | V3 |
| Reserva por grupos V4 | Dos proveedores no son dos fallos independientes. | La condición cuenta raíces establecidas, no marcas; con dependencias solapadas se comprueban pérdidas de grupos mediante las restricciones explícitas. | §6.2,V4 |
| Retorno y permisos de las consultas | Seleccionar una consulta no equivale a recibir su distinción. | La cobertura se verifica sobre el resultado autorizado y oportuno; fuente desconocida o resultado ausente no se rellena con independencia asumida. | FG7/FG11 |
| Ruta variacional y comparación | La formulación QUBO se confunde con ventaja cuántica. | El resultado es una instancia y verificador; la evaluación compara coste completo y suficiencia con solvers clásicos competentes, incluidos test-cover. | §§6,8–10; EC3 |

**Fortalecimiento incorporado — v0.9.** Apoya la reducción en ingeniería de sensores y demuestra con una instancia el ahorro de separar sólo lo que la decisión exige. Impacto: Alto. Riesgo: Bajo: adición interpretativa, comparativa y bibliográfica, sin sustituir el modelo ni los resultados. Esfuerzo: Medio: investigación, contraste de fuentes, ejemplos, revisión y validación de preservación. Prioridad: Primera. Tanda de claims y fuentes. Instrucción de Iván: fortalecer con rigor, usar citas que trabajen para el argumento, incorporar/publicar los cambios sustentados y conservar el resto. Estado: aplicado al sucesor; no queda candidato editorial de esta tanda pendiente.

Fuente antes: https://docs.google.com/document/d/1nJdgRsiKtgUTPosU7Nyre98-OlNcYTSNYoOQgu8f9s0/edit . Sucesor: https://docs.google.com/document/d/1xM4j_MUbMNXZ-pz4hFA5r6aiUWH7bNMTevSH78NYkxw/edit . Ubicación: inserción inmediatamente antes del encabezado conservado.

**Texto antes — viejo literal completo del contexto afectado**

```text
11. Trabajo conjunto y productos normalizables
```

**Texto después — adición y contexto conservado completos**

```text
La selección de sensores ofrece un vecino directamente reutilizable. Sela Perelman y colaboradores formulan la identificación de fallos en redes de agua como minimum test cover y la relacionan con set cover. Ese resultado respalda la traducción de distinciones a cobertura y aporta comparadores clásicos para la selección. El objetivo receptor de este artículo usa los pares U(r|o): separa lo que cambia la respuesta, conservando el resto de la información disponible. [EC3]
El ahorro puede ser estricto. Tómense tres estados a,b,c con el mismo resumen, respuesta r(a)=r(b)=0 y r(c)=1, y dos consultas de coste uno: Q₁=(0,0,1), Q₂=(0,1,0), en ese orden de estados. Q₁ sola permite responder y cuesta uno; identificar los tres estados exige ambas consultas y cuesta dos. La cobertura para la pregunta es un subconjunto de la cobertura para identificación completa, por lo que su óptimo no puede costar más, y esta instancia prueba la desigualdad estricta. A ese objetivo se añaden la elegibilidad de las fuentes, la reserva ante raíces comunes y el verificador de suficiencia: el solver optimiza una necesidad material de la decisión, con un certificado de lo que ha recuperado.
[EC3] Lina Sela Perelman, Waseem Abbas, Xenofon Koutsoukos and Saurabh Amin. Sensor placement for fault location identification in water networks: A minimum test cover approach. Automatica72(2016):166–176;doi10.1016/j.automatica.2016.06.005. https://doi.org/10.1016/j.automatica.2016.06.005 .

11. Trabajo conjunto y productos normalizables
```

**Identificación de edición — antes**

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.8
```

**Identificación de edición — después**

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.9
```

Se conserva la conversación y todas las propuestas previas en la misma VNext. La nueva adición hace explícito el diferencial, sin presentar una técnica clásica como descubrimiento propio ni convertir una hipótesis externa en un resultado adoptado.



## Tres revisiones completadas — QEA-T079 — v0.10

**Estado: APLICADO.** Continúa la única VNext de este artículo. Se preserva todo el expediente anterior. Las tres instrucciones de Iván se resuelven por separado: fuentes IMSV, auditoría de dictámenes previos y una nueva lectura adversarial. [Revisión conjunta](REVISION_HISTORY.md#tres-revisiones-integradas--qea-t079).

### Evidencias IMSV y utilidad en este artículo

Separa certificado del menú, coste de ejecución y cambio institucional. La referencia y el desarrollo completos están incluidos en el texto aplicado, con origen, estado y pasajes de uso. La fuerza científica viene del argumento y su evidencia; el foro identifica una aplicación y su procedencia.

### Auditoría de las auditorías anteriores

| Dictamen de origen | Contraexamen | Resolución | Pasaje cotejado |
|---|---|---|---|
| T074: V3 / 43.008 perfiles | ¿Un muestreador variacional recibe la garantía del maestro exacto? | La prueba requiere separador completo y cota inferior. El candidato sirve como proponente; cobertura y cota coincidente certifican los dos resultados distintos. La nueva aplicación explicita el entregable que puede verificar otro solver. | §6.1 V3; nueva aplicación antes de §11 |
| T076: reserva de fuentes | ¿Contar dos marcas equivale a independencia o crea dos datos gratis? | Se conserva la identidad de raíces y la cobertura después de pérdidas, incluidas dependencias superpuestas. El coste del menú y el de comprobarlo se registran por separado. Los costes desconocidos o retornos ausentes no se convierten en cobertura. | §6.2 V4; recepción de WG4-I-008 |

### Nueva pasada de argumentos y contrargumentos

| Objeción más fuerte | Prueba decisiva | Resultado defendido |
|---|---|---|
| Solución con buena energía pero sin prueba | Decodificar el menú y cubrir todos los pares; comparar una cota inferior de coste. | La primera prueba establece suficiencia; igualdad de la cota con el coste establece optimalidad. |
| Una consulta crea el hecho que pretende medir | Registrar la transición autorizada y evaluar el coste/tiempo con R1. | La recuperación existe como política sobre estados, no como observación retrospectiva del estado inicial. |

### Incorporación quirúrgica

**Impacto esperado:** Alto. **Riesgo:** Bajo. **Esfuerzo:** Medio. **Prioridad:** Primera. **Tanda:** QEA-T079. **Estado:** aplicado en v0.10. Beneficio: Separa certificado del menú, coste de ejecución y cambio institucional. Riesgo material: atribuir a un foro una validación que corresponde al argumento, o confundir versiones/medidas; se conserva el estado de cada fuente y se revalida el texto junto con sus receptores. El coste incluye releer fuentes, comprobar el retorno de enlaces, preservar y revisar las siete ediciones. Decisión: Iván autorizó fortalecer, incorporar y publicar; no se activan experimentos ni se envían contribuciones institucionales.

**Ubicación:** inmediatamente antes del encabezado literal siguiente en la edición de origen v0.9.

**Texto antes — completo del contexto afectado**

```text
11. Trabajo conjunto y productos normalizables
```

**Texto después — completo, aplicado**

```text
Del menú óptimo a una adquisición ejecutable

El método candidato TG4.2 R1 (§4.5) parte de una decisión, sus rutas admitidas, la última hora útil y el trabajo necesario para establecer cada premisa. V1 y V3 precisan el producto que esa adquisición debe entregar: un menú admisible, su coste, la cobertura de cada par relevante y un testigo cuando falta una distinción. El precio optimizado corresponde al contrato de consultas declarado; el registro de ejecución añade acceso, verificación, maestro y separador, y comprueba el retorno útil. Si una consulta crea una autorización u otra condición institucional, se representa como transición de estado y se evalúa con el contrato de R1, en lugar de tratarla como lectura del mundo anterior. Esta separación permite encargar la búsqueda a distintos solvers y aceptar su salida mediante el mismo certificado: cobertura para suficiencia y una cota inferior coincidente para optimalidad. La decisión concreta guía tanto el ahorro informativo como la prueba que debe acompañarlo.
[IM3] Abril Palma, I. WG4-I-008 (21 octubre 2026), TG4.1-I-004 §§9/10/13/15 (29 octubre 2026) y método candidato TG4.2 R1 §4.5 / Anexo C (12 noviembre 2026). Contribuciones técnicas con estado propio; sus reglas operativas se explican aquí. Referencia pública del contrato receptor: https://github.com/dakleyer/structural-awareness-contributions/blob/31032a706b7f7ec908114e6423f4177bf617806e/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md .

11. Trabajo conjunto y productos normalizables
```

**Identificación de edición — antes**

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.9
```

**Identificación de edición — después**

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.10
```

Recepción cruzada: P1 conserva la pregunta; P2 el testigo de ruta; P3 la consulta y certificado; P4 la vigencia; R1 el coste y la transición; R2 la contribución cualificada; R3 el aviso y la respuesta. Las siete VNext registran sus dos lados; ningún receptor hereda una garantía distinta por enlazar el resultado.

Firma: AGENT-IVAN-CODEX-QEA-THREE-REVIEWS-20261206; Iván Abril Palma; QEA-T079; SYNC-20261206-QEA-THREE-REVIEWS. Dos lecturas seriales del mismo agente; no se cuentan como nuevos revisores independientes.


## Investigación de ResearchGate — QEA-T080

**Estado vigente: incorporado y publicado en v0.11, QEA-T081.** Los 3 pares de esta lectura están cerrados. Su texto antes/aplicado completo queda en el [registro de incorporación](REVISION_HISTORY.md#incorporación-de-las-propuestas-de-researchgate--qea-t081); se retira de esta cola activa. La lectura y las decisiones por fuente se conservan debajo.


Los pares de esta lectura se incorporaron en v0.11; véase el cierre y el historial de aplicación.

**Lectura y relación:** R3 pregunta por un evento futuro y una ley de observación; el trabajo RA pregunta por régimen. V5 sólo exige la r declarada y un perfil finito, de modo que puede servir a cualquiera si se justifican sus observaciones. P1 aporta el criterio de suficiencia. R1 conserva una vía diferente para consultas autorizadas que cambian el estado; V5 no las modela como datos históricos pasivos.

**Fuentes contrastadas y juicio específico**

- [The Given Universe — The formalization event](https://www.researchgate.net/publication/407045450_Every_formal_system_begins_after_an_event_it_cannot_perform_on_itself_the_world_becoming_its_own_elements_This_paper_isolates_that_formalization_event_and_defines_the_given_universe_as_forgetting_it_A): Usar el núcleo de factorización. §8 retira expresamente varias pretensiones universales anteriores: ese control de versión evita devolver errores a los artículos al reutilizar fuentes históricas.
- [Minimalistic Regime-Aware Early Warning Systems](https://www.researchgate.net/publication/407042902_Minimalistic_Regime-Aware_Early_Warning_Systems_Existence_Constructive_Realizability_Operational_Maximality_Safety_Governance_and_the_Contextual_Boundary_Problem_of_a_Suciently_Good_Detector): La búsqueda finita propuesta se demuestra y reconstruye aquí. Se distingue régimen, evento futuro y utilidad de respuesta. Una media que sustituye datos no es una refinación de información retenida.
- [Projected Infinite / Paradox of Regularity: seis adjuntos](https://www.researchgate.net/publication/393884759_The_Projected_Infinite_Paradox_Unifying_Constructivism_and_Platonism): La versión de 39 páginas define transformaciones explícitas de índices; eso no demuestra por sí solo que sus imágenes sean sintácticamente inalcanzables. Por ejemplo, una enumeración desplazada i+k−1 tiene inversa elemental para i fijado. Las variantes no son seis verificaciones de un resultado. No cargar sobre V5 una conclusión de inconsistencia de toda construcción.
- [Computational Exergy](https://www.researchgate.net/publication/393842421_Computational_Exergy_A_Unified_Framework_of_Kolmogorov_Complexity_and_Shannon_Entropy): No sustituir suficiencia decisional por compresión. K no es en general computable; una longitud de código no demuestra utilidad para r. No convertir bits a energía, minutos o causalidad sin modelo adicional. La contabilidad propuesta se hace en unidades del recurso real.

[Inventario y revisión de las 22 entradas y 27 enlaces PDF](REVISION_HISTORY.md#investigación-de-researchgate--reutilización-concreta-para-los-siete-artículos). Los números cuentan registros y versiones, no auditorías independientes. Las fuentes y sus límites se explican con nombre, pasaje y receptor.

### Comprobación y atribución de esta revisión

Antes literal y localización comprobados contra la fuente nativa vigente de T079, que coincide íntegra con el cuerpo verificado de la publicación d60c012f534b93bb11cdd89c157d56dc8ca03bfb. La incorporación conserva el pasaje anterior completo y todas las fuentes, ecuaciones, resultados, figuras, notas y programas existentes; sólo añade los bloques aprobados y los identificadores de edición. Se conserva el predecesor exacto de esta VNext en el commit anterior; la nueva sección se añade al final.

La prueba de V5 y la reconstrucción exhaustiva cubren 187.240 perfiles. El ejemplo diferencia ventana mínima y consulta libre. Se conservan el testigo de insuficiencia y el par que acredita minimalidad. Revisión serial de AGENT-IVAN-CODEX-QEA-RESEARCHGATE-20261206, QEA-T080; no nueva auditoría de otro agente. Autor y responsable: Iván Abril Palma. SYNC-20261206-QEA-RESEARCHGATE.


Edición incorporada: [v0.11](https://docs.google.com/document/d/1nrWCFUAZwmDjpnSOUTXmtMTAtKGIm4qCEzbnCc_cF1o/edit). Predecesor íntegro: [v0.10](https://docs.google.com/document/d/1omEoD87OsQB_xfNY-SVIEhDJscmZIZgtSdvbyz6nH8o/edit). Autorización de Iván: «publica todo lo pendiente». Aplicación y cotejo: AGENT-IVAN-CODEX-QEA-RG-PUBLISH-20261206, QEA-T081, SYNC-20261206-QEA-RG-PUBLISH. No queda ningún par T080 pendiente en esta VNext.


## Mensaje central y diferencial al comienzo — QEA-T082

**Revisión del propósito:** Se contrastaron V1–V5, la instancia completa y §12. El foco es obtener un plan de consultas suficiente con coste y certificado. La codificación exacta y la búsqueda variacional tienen funciones claras; la formulación no se convierte en una afirmación de ventaja cuántica medida.

El bloque de apertura entrega tres elementos al lector: tesis, aportación específica e idea que debe retener. Conserva el idioma del artículo y se sitúa después de título/autoría, antes del resumen o de las notas editoriales iniciales. La adición no modifica pruebas, resultados ni el resumen existente.


**Incorporación:** el bloque inicial se aplica en [v0.12](https://docs.google.com/document/d/1q2vRM-Ui1oNMjw3m5Stm6GrYGHqz6NyVxUX2Y91rQIY/edit). Su texto antes/aplicado completo queda en el [historial de incorporación](REVISION_HISTORY.md#aperturas-y-mapa-de-lectura-incorporados--qea-t082). El par MSG-P3-01 sale de esta cola activa; se conserva la revisión del propósito y el predecesor íntegro [v0.11](https://docs.google.com/document/d/1nrWCFUAZwmDjpnSOUTXmtMTAtKGIm4qCEzbnCc_cF1o/edit).

AGENT-IVAN-CODEX-QEA-ARTICLE-MESSAGE-20261206. QEA-T082. Iván Abril Palma. SYNC-20261206-QEA-ARTICLE-MESSAGE.

Estado vigente: aplicado, cotejado y publicado. La intervención consta únicamente del bloque de apertura y del identificador de edición; no cambia el resumen ni las secciones previas. No queda un par de esta tanda pendiente.


## Edición de fluidez y comprensión — QEA-T083

Revisión para un lector que llega por primera vez. Se conserva el idioma del artículo. La intervención separa pregunta, definición, resultado y consecuencia; explica términos al introducirlos y organiza ejemplos y conexiones con fuentes en párrafos legibles. Las pruebas, fórmulas, resultados numéricos, figuras, tablas, notas y referencias siguen siendo parte íntegra del manuscrito.

Fuente literal: [v0.12](https://docs.google.com/document/d/1q2vRM-Ui1oNMjw3m5Stm6GrYGHqz6NyVxUX2Y91rQIY/edit), publicada en el commit 18b44f33ce2fc4338f529e0267674aec9b2698f8. Se trabaja sobre una edición sucesora v0.13; el predecesor permanece íntegro. Revisor: AGENT-IVAN-CODEX-QEA-READABILITY-20261206, mismo agente, revisión serial. Instrucción de Iván: mejorar fluidez y legibilidad sin perder ni diluir la información; autorización vigente de incorporar y publicar.

Prioridad: Primera. Tanda: edición integral de lectura. Impacto: comprensión más directa del argumento y del uso de cada resultado. Riesgo: Bajo, limitado a formulaciones de prosa; se cotejan las condiciones y la atribución. Esfuerzo: Alto, por la lectura por secciones y la verificación de los ocho documentos y sus exportaciones. Estado: pares preparados, incorporación autorizada en curso.

### READ-P3-01

Ubicación: párrafo fuente 13, índices nativos 1015–1401; fuente v0.12.

Texto antes — viejo literal completo:

```text
Cuando cambia el contexto, una decisión puede necesitar evidencia adicional. Este artículo formula la selección de consultas autorizadas que separan todos los pares de estados aún indistinguibles y que requieren respuestas diferentes. La construcción parte de SA-V6 y de la condición de suficiencia del Artículo 1, y da una cobertura ponderada con codificación QUBO/Ising exacta. [1–3]
```

Texto después — propuesto completo:

```text
Cuando cambia el contexto, puede faltar información para decidir. La tarea es elegir consultas autorizadas que distingan los estados que aún parecen iguales al receptor pero exigen respuestas diferentes.
Partiendo de SA-V6 y de la suficiencia del Artículo 1, esa tarea se formula como cobertura ponderada: cada consulta cubre los pares que logra separar. La selección se codifica de forma exacta como QUBO —optimización de variables binarias con un objetivo cuadrático— y como modelo Ising. [1–3]
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-02

Ubicación: párrafo fuente 14, índices nativos 1401–2363; fuente v0.12.

Texto antes — viejo literal completo:

```text
Una instancia de seis estados y tres fuentes produce siete bits y un mínimo único de coste cinco, verificado por enumeración de 128 asignaciones. El algoritmo variacional propone candidatos; la verificación clásica comprueba su cobertura, coste y vigencia. Se distinguen selección de consultas, búsqueda de insuficiencia y reparación controlada, y se establece qué trabajo puede conservarse bajo cambio. Se añade un selector por testigos que genera restricciones conforme las necesita, con terminación finita, certificado de optimalidad y contraste exacto frente al problema completo. La cobertura se extiende a pérdidas de grupos de origen compartido, con condición necesaria y suficiente y un ejemplo donde dos copias baratas no sustituyen dos raíces distintas. La extensión al contexto histórico encuentra la menor ventana suficiente en un perfil finito, o devuelve un par que certifica su insuficiencia; distingue ese objetivo de comprar consultas aisladas.
```

Texto después — propuesto completo:

```text
La instancia completa usa seis estados, tres fuentes y siete bits. Sus 128 asignaciones se enumeran y dan un mínimo único de coste cinco. El algoritmo variacional propone candidatos; la verificación clásica comprueba cobertura, coste y vigencia. Se separan tres tareas: seleccionar consultas, buscar una insuficiencia y planificar una reparación controlada. También se identifica qué trabajo puede conservarse cuando cambia el contexto.
El selector por testigos añade restricciones según las necesita, termina en un número finito de pasos y certifica la optimalidad; su resultado se contrasta exactamente con el problema completo. La cobertura se amplía a pérdidas de grupos de origen compartido, con condición necesaria y suficiente. El ejemplo muestra por qué dos copias baratas no sustituyen dos raíces distintas.
Para el contexto histórico se encuentra la menor ventana suficiente en un perfil finito, o un par que certifica que ninguna ventana admitida basta. Elegir esa ventana y comprar consultas aisladas son objetivos distintos.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-03

Ubicación: párrafo fuente 20, índices nativos 3188–3591; fuente v0.12.

Texto antes — viejo literal completo:

```text
Este problema tiene un objeto propio. Comprobar predicados ya evaluables para un estado dado es distinto de elegir entre fuentes que cubren diferentes obligaciones y comparten costes. La elección puede requerir explorar combinaciones. La presente formulación especifica una familia concreta de esas combinaciones, en lugar de atribuir dificultad combinatoria al mero crecimiento del número de premisas.
```

Texto después — propuesto completo:

```text
Aquí hay que elegir qué fuentes consultar. Aunque todas las condiciones de un estado sean evaluables, distintas fuentes pueden cubrir obligaciones diferentes y compartir costes. Encontrar la mejor selección puede exigir explorar combinaciones.
La formulación especifica exactamente qué combinaciones estudia. La dificultad no se atribuye al mero hecho de tener más premisas, sino al problema de selección que éstas y las fuentes definen.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-04

Ubicación: párrafo fuente 23, índices nativos 3989–4335; fuente v0.12.

Texto antes — viejo literal completo:

```text
Se fija un perfil κ=(q,c,p,h,W,o,r,𝒬,cost): operación y contexto; receptor y horizonte; dominio finito W; observación efectiva o; respuesta receptora r definida con independencia del resumen; menú 𝒬={Q₁,…,Qm} de consultas; y costes de obtención y cualificación. Cada consulta debe estar disponible, autorizada y ser interpretable en el perfil.
```

Texto después — propuesto completo:

```text
El perfil reúne las condiciones de la pregunta y de su evaluación: κ=(q,c,p,h,W,o,r,𝒬,cost). Declara la operación y el contexto, el receptor y el horizonte, el dominio finito W y la observación efectiva o.
La respuesta receptora r se define independientemente del resumen. El menú 𝒬={Q₁,…,Qm} enumera las consultas, y cost recoge su obtención y cualificación. Cada consulta debe estar disponible, autorizada y ser interpretable dentro del perfil.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-05

Ubicación: párrafo fuente 27, índices nativos 5288–5621; fuente v0.12.

Texto antes — viejo literal completo:

```text
Si una consulta modifica el estado —por ejemplo, una declaración que crea autoridad—, debe modelarse como transición y volver a establecer el perfil. La familia de cobertura de este artículo trata consultas de lectura o pruebas cuya obtención no altera el estado de referencia. SA-U6 distingue precisamente esas operaciones. [4, §9]
```

Texto después — propuesto completo:

```text
Las consultas de esta cobertura leen o prueban el estado de referencia sin alterarlo al obtener el resultado. Si una operación cambia ese estado —por ejemplo, una declaración que crea autoridad—, se representa como una transición y se establece de nuevo el perfil. SA-U6 distingue precisamente esas operaciones. [4, §9]
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-06

Ubicación: párrafo fuente 30, índices nativos 5902–6293; fuente v0.12.

Texto antes — viejo literal completo:

```text
Los costes incluyen acceso, adquisición, cualificación, interpretación y verificación. La aditividad es una hipótesis del perfil: si dos consultas comparten preparación, hay dependencias de ejecución o el coste depende del resultado, debe ampliarse la formulación con esas relaciones. No se convierte una estimación informal de esfuerzo en un coeficiente exacto sin declarar cómo se obtuvo.
```

Texto después — propuesto completo:

```text
Cada coste incluye acceso, adquisición, cualificación, interpretación y verificación. El modelo aditivo supone que los costes declarados pueden sumarse.
Si dos consultas comparten preparación, su ejecución tiene dependencias o su coste cambia con la respuesta, esas relaciones deben entrar en una formulación ampliada. Para usar un coeficiente como exacto se declara cómo se obtuvo; una estimación informal de esfuerzo conserva ese carácter.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-07

Ubicación: párrafo fuente 32, índices nativos 6632–7001; fuente v0.12.

Texto antes — viejo literal completo:

```text
Si W se conoce sólo mediante una abstracción conservadora, puede construirse un superconjunto de pares pendientes y exigir cubrirlo. Una cobertura demostrada de ese superconjunto es suficiente para los pares reales contenidos en él; su coste puede ser mayor que el mínimo real. El problema y su conclusión deben identificarse como relativos a la abstracción utilizada.
```

Texto después — propuesto completo:

```text
Puede que W sólo sea accesible mediante una abstracción conservadora. En ese caso se puede cubrir un conjunto de pares que incluya todos los pendientes reales. La cobertura demostrada del conjunto mayor también cubre los pares reales contenidos en él.
Esa precaución puede costar más que la selección mínima real. Por eso se identifica la abstracción utilizada y se interpreta el resultado respecto de ella.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-08

Ubicación: párrafo fuente 35, índices nativos 7279–7562; fuente v0.12.

Texto antes — viejo literal completo:

```text
La codificación binaria puede representar valores de holgura mayores que ku−1. No crean soluciones factibles adicionales: ninguna suma de como máximo ku consultas puede satisfacer la igualdad con una holgura mayor. Todos los valores necesarios de cero a ku−1 sí están representados.
```

Texto después — propuesto completo:

```text
Los bits de holgura pueden codificar valores mayores que ku−1. Esos valores no añaden soluciones factibles: como la suma incluye a lo sumo ku consultas, ninguna puede satisfacer la igualdad con una holgura mayor. Todos los valores que sí se necesitan, desde cero hasta ku−1, quedan representados.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-09

Ubicación: párrafo fuente 85, índices nativos 11260–11718; fuente v0.12.

Texto antes — viejo literal completo:

```text
Un QAOA puede parametrizar candidatos alternando exp(−iγℓ HE) y exp(−iβℓ HM), donde HM es el mezclador, por ejemplo Σb Xb sobre el espacio no restringido. Un optimizador clásico ajusta parámetros a partir de estimaciones de energía; después se miden cadenas de bits y se decodifican. El artículo original de QAOA aporta el marco algorítmico; la contribución aquí es la semántica de la instancia, la conversión conservativa y el contrato de verificación. [5]
```

Texto después — propuesto completo:

```text
QAOA organiza la búsqueda mediante parámetros: alterna exp(−iγℓ HE) y exp(−iβℓ HM). HM es el mezclador; sobre el espacio no restringido puede usarse, por ejemplo, Σb Xb. Un optimizador clásico ajusta los parámetros a partir de estimaciones de energía. Después se miden y decodifican cadenas de bits.
El marco algorítmico procede del artículo original de QAOA. La aportación de este trabajo es definir qué significa la instancia, convertirla conservando el problema y establecer cómo verificar el resultado. [5]
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-10

Ubicación: párrafo fuente 88, índices nativos 12387–12737; fuente v0.12.

Texto antes — viejo literal completo:

```text
El verificador clásico comprueba cuatro cosas separadas: que el candidato cubre todos los pares del perfil; que sus holguras y energía se calculan correctamente; que las consultas elegidas siguen siendo elegibles; y que sus resultados efectivamente obtenidos permiten la respuesta receptora. Seleccionar una consulta no equivale a haberla ejecutado.
```

Texto después — propuesto completo:

```text
El verificador clásico realiza cuatro comprobaciones. Primero, el candidato debe cubrir todos los pares del perfil. Segundo, sus holguras y su energía deben estar calculadas correctamente. Tercero, las consultas elegidas deben seguir siendo elegibles. Cuarto, los resultados realmente obtenidos deben permitir la respuesta receptora.
La selección del optimizador sólo propone qué consultar; la ejecución y el uso de sus respuestas se comprueban después.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-11

Ubicación: párrafo fuente 89, índices nativos 12737–13109; fuente v0.12.

Texto antes — viejo literal completo:

```text
Un candidato factible queda certificado como suficiente para el modelo aunque no se sepa si es óptimo. Certificar optimalidad exige una cota inferior, una resolución exacta o un certificado adicional. La ausencia de testigos encontrados por un heurístico tampoco acredita que no existan. Esta separación permite aprovechar soluciones útiles con afirmaciones verificables.
```

Texto después — propuesto completo:

```text
Una solución factible puede ser útil aunque aún no sepamos si es la mejor: su cobertura certifica que basta para responder en el modelo. Para certificar además que su coste es mínimo hace falta una cota inferior, una resolución exacta o un certificado adicional.
También se distingue una búsqueda sin hallazgos de una prueba de ausencia. Que un heurístico no encuentre un par conflictivo no acredita que ese par no exista. Esta separación permite aceptar soluciones útiles con una afirmación precisa sobre lo demostrado.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-12

Ubicación: párrafo fuente 94, índices nativos 13368–13835; fuente v0.12.

Texto antes — viejo literal completo:

```text
La construcción de U y D puede dominar el trabajo antes de ejecutar el QUBO. Una alternativa conserva el mismo problema exacto y añade sólo restricciones que un candidato todavía incumple. Se necesita un verificador de separación completo para el dominio W: dado J, devuelve un par w,w′ con o(w)=o(w′), r(w)≠r(w′) y Q_i(w)=Q_i(w′) para todo i∈J, o certifica que no existe tal par. En un dominio explícito puede hacerlo recorriendo las fibras del resumen enriquecido.
```

Texto después — propuesto completo:

```text
Construir todos los pares U y todas las coberturas D puede consumir la mayor parte del trabajo previo al QUBO. Una alternativa mantiene el mismo problema exacto y añade únicamente las restricciones que la solución candidata aún incumple.
Para hacerlo se necesita un separador completo sobre W. Dado J, devuelve un par w,w′ con o(w)=o(w′), r(w)≠r(w′) y Q_i(w)=Q_i(w′) para todo i∈J, o certifica que no hay tal par. En un dominio explícito puede recorrer los grupos de estados con el mismo resumen enriquecido: sus fibras.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-13

Ubicación: párrafo fuente 110, índices nativos 16840–17399; fuente v0.12.

Texto antes — viejo literal completo:

```text
Una cobertura puede depender de varias copias de una sola fuente. El contrato de procedencia del corpus distingue evidencia directa, heredada y dependencia compartida; la ingeniería de redes trata un problema análogo mediante grupos de riesgo compartido. RFC 4202 §2.3 permite que un enlace pertenezca a varios grupos y mantiene desconocida una agrupación no suministrada. Aquí se fija primero el caso de un grupo g(i) por consulta y pérdidas completas de hasta k grupos conocidos. Las respuestas supervivientes conservan su veracidad y elegibilidad. [17,19]
```

Texto después — propuesto completo:

```text
Varias consultas pueden ser copias de una sola fuente y fallar juntas. El contrato de procedencia distingue evidencia directa, heredada y dependencia compartida. En redes, los grupos de riesgo compartido tratan un problema análogo: RFC 4202 §2.3 permite que un enlace pertenezca a varios grupos y deja desconocida una agrupación no suministrada.
Primero se estudia el caso de un grupo g(i) por consulta y la pérdida completa de hasta k grupos conocidos. Se supone que las respuestas que sobreviven conservan su veracidad y elegibilidad. [17,19]
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-14

Ubicación: párrafo fuente 139, índices nativos 22229–22876; fuente v0.12.

Texto antes — viejo literal completo:

```text
El número de llamadas no sustituye el coste del separador, la adquisición, los permisos, la validación ni el plazo útil. La monotonicidad se refiere al registro que retiene las observaciones anteriores: recalcular una media que las sustituye puede perder distinciones. Tampoco se deduce un horizonte uniforme para todos los sistemas reales a partir de este perfil finito. La reproducción independiente compara agrupación exhaustiva y búsqueda por testigos en 187.240 perfiles y conserva el contraejemplo entre ventana y consulta. Programa y resultados: reproduction/researchgate/verify_context_and_maintenance.py y researchgate_reuse_report.json.
```

Texto después — propuesto completo:

```text
La cota cuenta llamadas al separador. El coste total añade lo que cuesta ejecutarlo, adquirir los datos, obtener los permisos, validar las respuestas y llegar dentro del plazo útil.
La monotonicidad exige conservar las observaciones anteriores. Una media nueva que las sustituya puede borrar distinciones. El perfil finito tampoco proporciona un horizonte uniforme para todos los sistemas reales. La reproducción independiente compara agrupación exhaustiva y búsqueda por testigos en 187.240 perfiles, y conserva el contraejemplo que distingue ventana y consulta. Programa y resultados: reproduction/researchgate/verify_context_and_maintenance.py y researchgate_reuse_report.json.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-15

Ubicación: párrafo fuente 144, índices nativos 23610–24048; fuente v0.12.

Texto antes — viejo literal completo:

```text
Caso de ampliación. Si aparece un par nuevo, basta evaluar si el conjunto seleccionado también lo separa. Si lo separa, puede conservarse la selección; si no, se añaden o sustituyen consultas para cubrir la diferencia. Una fuente revocada elimina su cobertura legítima. Un cambio de pregunta puede modificar U entero. Estas reglas proporcionan trabajo selectivo verificable, no una obligación de reconstruirlo todo ante cualquier evento.
```

Texto después — propuesto completo:

```text
Caso de ampliación. Ante un par nuevo se comprueba si las consultas seleccionadas ya lo separan. Si lo hacen, la selección puede conservarse. Si no, se añaden o sustituyen consultas para cubrir lo que falta.
Una fuente revocada pierde su cobertura legítima. Un cambio de pregunta puede cambiar U entero. Estas reglas permiten revisar la parte afectada y verificar la nueva selección, sin exigir una reconstrucción completa ante cualquier evento.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-16

Ubicación: párrafo fuente 150, índices nativos 24935–25657; fuente v0.12.

Texto antes — viejo literal completo:

```text
Fase 1 — fidelidad semántica e instancia de dominio. Generar estados, observaciones y preguntas; derivar U y D desde esas funciones y contrastar la suficiencia con V1. La instancia abstracta de seis estados de §5 conserva el control algebraico exacto. El piloto de rutas propuesto por Iván y desarrollado en la aportación de Ximo añade una instancia de dominio: tres agentes —asignación, tiempos y verificación—, dos vehículos, cuatro grupos indivisibles, seis planes candidatos, dos estados de disponibilidad y dos reglas con desempate declarado. Primero se comprueban capacidad y servicio; después se aplica prioridad a puntualidad u ocupación. Los seis planes no se identifican con los seis estados abstractos. [11–12]
```

Texto después — propuesto completo:

```text
Fase 1 — fidelidad semántica e instancia de dominio. Se generan estados, observaciones y preguntas; de esas funciones se derivan U y D y se contrasta suficiencia con V1. Los seis estados abstractos de §5 conservan el control algebraico exacto.
El piloto de rutas propuesto por Iván y desarrollado en la aportación de Ximo añade una instancia de dominio. Tiene tres agentes —asignación, tiempos y verificación—, dos vehículos, cuatro grupos indivisibles, seis planes candidatos, dos estados de disponibilidad y dos reglas con desempate declarado. Primero se comprueban capacidad y servicio; después se prioriza puntualidad u ocupación. Los seis planes no se identifican con los seis estados abstractos. [11–12]
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-17

Ubicación: párrafo fuente 156, índices nativos 27447–27980; fuente v0.12.

Texto antes — viejo literal completo:

```text
Mantener datos, acceso, tolerancias, objetivos y presupuestos comparables. Registrar coste factible, tiempo hasta primer candidato suficiente, brecha frente a cota independiente, fracción infactible, construcción de U/D, compilación, optimización, shots y profundidad de puertas de dos qubits. Simulación ideal, simulación ruidosa y hardware físico se informan por separado. La suficiencia certificada y la optimalidad siguen siendo resultados distintos; muestrear candidatos no acredita haber explorado todas las opciones. [5,7,12]
```

Texto después — propuesto completo:

```text
Las comparaciones mantienen datos, acceso, tolerancias, objetivos y presupuestos comparables. Registran coste factible, tiempo hasta el primer candidato suficiente, brecha frente a una cota independiente y fracción infactible. También cuentan construcción de U/D, compilación, optimización, shots y profundidad de puertas de dos qubits.
Se informan por separado simulación ideal, simulación ruidosa y hardware físico. La suficiencia certificada y la optimalidad siguen siendo resultados distintos; muestrear candidatos no acredita haber explorado todas las opciones. [5,7,12]
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-18

Ubicación: párrafo fuente 166, índices nativos 30698–31230; fuente v0.12.

Texto antes — viejo literal completo:

```text
PC — búsqueda de insuficiencia de una interfaz. El certificado exacto es un par w,w′ factible con o(w)=o(w′) y r(w)≠r(w′). Un optimizador puede buscar ese par imponiendo ambas factibilidades y la igualdad de observaciones, mientras favorece respuestas diferentes. Encontrar una sola configuración con ν>0 demuestra que existe un estado obstruido; no demuestra que la interfaz sea insuficiente, pues una interfaz completa podría identificar correctamente ese estado como no admisible. Esta separación se sigue directamente de D3-S1.
```

Texto después — propuesto completo:

```text
PC — búsqueda de insuficiencia de una interfaz. El certificado exacto es un par w,w′ factible con o(w)=o(w′) y r(w)≠r(w′). Un optimizador puede buscarlo exigiendo que ambos estados sean factibles y tengan la misma observación, mientras favorece respuestas diferentes.
Encontrar un único estado con ν>0 demuestra que existe un estado obstruido. Para demostrar insuficiencia hay que mostrar además la confusión entre estados: una interfaz completa podría reconocer correctamente que ese primer estado no es admisible. La diferencia se sigue de D3-S1.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-19

Ubicación: párrafo fuente 170, índices nativos 32698–33211; fuente v0.12.

Texto antes — viejo literal completo:

```text
PR — reparación controlada. Para un estado inicial observado x₀, las variables de decisión representan intervenciones elegibles, no hechos físicos libremente reescritos. Las restricciones fijan qué campos son observaciones inmutables, qué acciones pueden modificar otros y qué autoridad, secuencia y recursos requieren. Se minimiza coste de intervención más penalizaciones por daño residual y por violaciones de factibilidad. La solución es un plan candidato; su ejecución y la nueva base necesitan verificación.
```

Texto después — propuesto completo:

```text
PR — reparación controlada. Se parte de un estado observado x₀. Las variables eligen intervenciones elegibles; no permiten reescribir libremente hechos físicos.
Las restricciones fijan qué observaciones son inmutables, qué acciones pueden modificar otros campos y qué autoridad, secuencia y recursos requieren. Se minimiza el coste de intervención junto con las penalizaciones por daño residual y por violaciones de factibilidad. El resultado propone un plan: aún hay que verificar su ejecución y la base nueva que produce.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-20

Ubicación: párrafo fuente 195, índices nativos 40870–41726; fuente v0.12.

Texto antes — viejo literal completo:

```text
El beneficio arquitectónico es recuperar y mantener una base suficiente con trabajo dirigido y reutilización verificable. La vía variacional permite estudiar cómo obtener candidatos en familias mayores. Pregunta, evidencia, cálculo y decisión quedan vinculados en un contrato que sobrevive a los cambios sólo cuando sus condiciones siguen establecidas. El selector por testigos conserva ese mismo óptimo con una lista creciente de obligaciones, y hace explícito qué cota y qué comprobación permiten certificarlo. La cobertura se extiende a pérdidas de grupos de origen compartido, con condición necesaria y suficiente y un ejemplo donde dos copias baratas no sustituyen dos raíces distintas. La frontera finita de contexto añade una decisión operativa: qué longitud de historia conserva la respuesta y qué par demuestra que una ventana más corta no basta.
```

Texto después — propuesto completo:

```text
El beneficio arquitectónico es recuperar y mantener una base suficiente mediante trabajo dirigido y reutilización verificable. La vía variacional permite estudiar cómo obtener candidatos en familias mayores. Pregunta, evidencia, cálculo y decisión se vinculan en un contrato que sigue siendo aplicable bajo cambio cuando sus condiciones continúan establecidas.
El selector por testigos conserva el óptimo con una lista creciente de obligaciones y explicita la cota y la comprobación que lo certifican. La cobertura resistente a pérdidas tiene una condición necesaria y suficiente; el ejemplo muestra por qué dos copias baratas no sustituyen dos raíces distintas.
La frontera finita de contexto añade una decisión operativa: qué longitud de historia conserva la respuesta y qué par demuestra que una ventana más corta no basta.
```

Razón: Explica los objetos de optimización con una secuencia comprensible y distingue entrada, búsqueda, certificado y uso. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-21

Ubicación: párrafo fuente 176, índices nativos 34449–35150; fuente v0.12.

Texto antes — viejo literal completo:

```text
De los objetos de FG-TIDA a una instancia de consultas verificable. La discusión de Theme 60 distingue referencias con independencia establecida, referencias con una raíz compartida conocida y referencias cuya relación material no se puede establecer. El primer planteamiento fue una comparación propuesta por el autor de este artículo, no un resultado de interoperabilidad ya ejecutado. El contraste da una entrada concreta para §6.2: cada consulta debe vincularse a la evidencia que entrega y a las dependencias de origen efectivamente establecidas; contar proveedores o réplicas no sustituye ese mapa. Una relación desconocida permanece como tal y no crea dos grupos de fallo independientes. [FG7]
```

Texto después — propuesto completo:

```text
De los objetos de FG-TIDA a una instancia de consultas verificable. La discusión de Theme 60 distingue referencias con independencia establecida, referencias con una raíz compartida conocida y referencias cuya relación material no se puede establecer. El primer planteamiento fue una comparación propuesta por el autor de este artículo, no un resultado de interoperabilidad ya ejecutado.
El contraste da una entrada concreta para §6.2: cada consulta debe vincularse a la evidencia que entrega y a las dependencias de origen efectivamente establecidas; contar proveedores o réplicas no sustituye ese mapa. Una relación desconocida permanece como tal y no crea dos grupos de fallo independientes. [FG7]
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-22

Ubicación: párrafo fuente 182, índices nativos 36901–37604; fuente v0.12.

Texto antes — viejo literal completo:

```text
El ahorro puede ser estricto. Tómense tres estados a,b,c con el mismo resumen, respuesta r(a)=r(b)=0 y r(c)=1, y dos consultas de coste uno: Q₁=(0,0,1), Q₂=(0,1,0), en ese orden de estados. Q₁ sola permite responder y cuesta uno; identificar los tres estados exige ambas consultas y cuesta dos. La cobertura para la pregunta es un subconjunto de la cobertura para identificación completa, por lo que su óptimo no puede costar más, y esta instancia prueba la desigualdad estricta. A ese objetivo se añaden la elegibilidad de las fuentes, la reserva ante raíces comunes y el verificador de suficiencia: el solver optimiza una necesidad material de la decisión, con un certificado de lo que ha recuperado.
```

Texto después — propuesto completo:

```text
El ahorro puede ser estricto. Tómense tres estados a,b,c con el mismo resumen, respuesta r(a)=r(b)=0 y r(c)=1, y dos consultas de coste uno: Q₁=(0,0,1), Q₂=(0,1,0), en ese orden de estados. Q₁ sola permite responder y cuesta uno; identificar los tres estados exige ambas consultas y cuesta dos.
La cobertura para la pregunta es un subconjunto de la cobertura para identificación completa, por lo que su óptimo no puede costar más, y esta instancia prueba la desigualdad estricta.
A ese objetivo se añaden la elegibilidad de las fuentes, la reserva ante raíces comunes y el verificador de suficiencia: el solver optimiza una necesidad material de la decisión, con un certificado de lo que ha recuperado.
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-23

Ubicación: párrafo fuente 187, índices nativos 37944–38922; fuente v0.12.

Texto antes — viejo literal completo:

```text
El método candidato TG4.2 R1 (§4.5) parte de una decisión, sus rutas admitidas, la última hora útil y el trabajo necesario para establecer cada premisa. V1 y V3 precisan el producto que esa adquisición debe entregar: un menú admisible, su coste, la cobertura de cada par relevante y un testigo cuando falta una distinción. El precio optimizado corresponde al contrato de consultas declarado; el registro de ejecución añade acceso, verificación, maestro y separador, y comprueba el retorno útil. Si una consulta crea una autorización u otra condición institucional, se representa como transición de estado y se evalúa con el contrato de R1, en lugar de tratarla como lectura del mundo anterior. Esta separación permite encargar la búsqueda a distintos solvers y aceptar su salida mediante el mismo certificado: cobertura para suficiencia y una cota inferior coincidente para optimalidad. La decisión concreta guía tanto el ahorro informativo como la prueba que debe acompañarlo.
```

Texto después — propuesto completo:

```text
El método candidato TG4.2 R1 (§4.5) parte de una decisión, sus rutas admitidas, la última hora útil y el trabajo necesario para establecer cada premisa. V1 y V3 precisan el producto que esa adquisición debe entregar: un menú admisible, su coste, la cobertura de cada par relevante y un testigo cuando falta una distinción.
El precio optimizado corresponde al contrato de consultas declarado; el registro de ejecución añade acceso, verificación, maestro y separador, y comprueba el retorno útil. Si una consulta crea una autorización u otra condición institucional, se representa como transición de estado y se evalúa con el contrato de R1, en lugar de tratarla como lectura del mundo anterior.
Esta separación permite encargar la búsqueda a distintos solvers y aceptar su salida mediante el mismo certificado: cobertura para suficiencia y una cota inferior coincidente para optimalidad. La decisión concreta guía tanto el ahorro informativo como la prueba que debe acompañarlo.
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P3-VERSION

Ubicación: párrafo fuente 2, índices nativos 59–164; fuente v0.12.

Texto antes — viejo literal completo:

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.12
```

Texto después — propuesto completo:

```text
Formulación QUBO/Ising verificable y ruta variacional cuántica para la suficiencia de decisiones — v0.13
```

Razón: Identificar la nueva edición de lectura; conservar la fecha de origen y las referencias históricas. Impacto Bajo; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.



### Ajuste de paginación y tipografía detectado al renderizar

La revisión visual identifica separadores que permiten dejar un encabezado al pie de página y un estilo de título heredado en un párrafo de cierre de R1. Se corrige sólo formato, sin cambiar un carácter de contenido. Fuente exacta: edición sucesora v0.13, revisión nativa AHj4eMSVKqNphK1BsVd5x-BDP6CWH6kbKyMM2QhWoCnDmKWIKKwQbRD05V9moFXALmMCc-7zy-KySd1UWHu8HNDRFcod9B0af85NqJi_D1Q. Estos ajustes forman parte de la misma edición de lectura.

#### READ-P3-PAGE-1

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

#### READ-P3-PAGE-2

Encabezado asociado: 6.2. Consultas suficientes que sobreviven a la pérdida de una raíz común

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.

#### READ-P3-PAGE-3

Encabezado asociado: 6.3. Ventana histórica mínima con certificado

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.
