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


## Edición de fluidez y comprensión incorporada — QEA-T083

La selección de consultas se introduce desde la pregunta práctica, se explica la codificación QUBO y su verificación, y se distinguen suficiencia, optimalidad, reserva de origen y ventana histórica. Se conserva la notación de subíndices.

Edición vigente: [v0.13](https://docs.google.com/document/d/1CmZ5A789s26BEeYi--XClNc-YCoyvsaeN-Vio7JGZ5M/edit). Predecesor íntegro: [v0.12](https://docs.google.com/document/d/1q2vRM-Ui1oNMjw3m5Stm6GrYGHqz6NyVxUX2Y91rQIY/edit). Los 23 pasajes de lectura, el identificador de edición y los ajustes de formato quedan aplicados. Los textos antes/después completos y el formato antes/después se conservan en el [historial de incorporación](REVISION_HISTORY.md#edición-de-fluidez-y-comprensión-incorporada--qea-t083).

Prioridad Primera; impacto Alto en comprensión; riesgo Bajo, revisado contra las condiciones, cifras y atribuciones; esfuerzo Alto por lectura y verificación de las ediciones completas. Se mantienen los resultados y la fuerza del argumento. No queda un par de esta tanda en la cola pendiente.

AGENT-IVAN-CODEX-QEA-READABILITY-20261206. QEA-T083. Iván Abril Palma. SYNC-20261206-QEA-READABILITY. Planes preparados en 07b84358bd9b7ae2997d482f7992ab29da5c348c y 26f3c105ad243fb60a8410d1452320035c5f714e; incorporados tras cotejo literal y visual.


## Pasada narrativa incorporada — QEA-T084

La decisión se atasca en una diferencia precisa; la búsqueda se organiza para resolverla al menor coste legítimo. El cierre conecta esa pregunta con la reducción y el certificado ya demostrados.

Edición vigente: [v0.14](https://docs.google.com/document/d/1rr5GsokHjG8PHAb7H-k4bUdCAhfGDBDHo7qIq0JwZOg/edit). Predecesor auténtico íntegro: [v0.13](https://docs.google.com/document/d/1CmZ5A789s26BEeYi--XClNc-YCoyvsaeN-Vio7JGZ5M/edit). Los ocho pasajes y el identificador de edición quedan aplicados.

**Contraste de fidelidad:** La búsqueda sigue siendo selección de consultas de menor coste legítimo. No se convierte la ruta variacional en una ventaja medida ni se altera la equivalencia del óptimo.

Los textos antes/aplicado completos y la reubicación exacta se conservan en el [historial de incorporación](REVISION_HISTORY.md#pasada-narrativa-incorporada--qea-t084). La cola activa no contiene pares pendientes de esta tanda. Prioridad Primera; impacto esperado Alto en interés y continuidad de lectura; riesgo Bajo de contenido,con cotejo completo y verificación de fuentes y objetos; esfuerzo Medio de redacción y Alto de validación/exportación. No se altera el resultado científico.

AGENT-IVAN-CODEX-QEA-NARRATIVE-20261206. QEA-T084. Iván Abril Palma. SYNC-20261206-QEA-NARRATIVE.


## Fidelidad y acabado editorial incorporados — QEA-T085

La selección de consultas sigue certificando suficiencia y coste; se recupera la condición necesaria explícita de aplicabilidad bajo cambio. El mensaje de apertura conserva tesis, aportación específica e idea que debe retener el lector.

Edición vigente: [v0.15](https://docs.google.com/document/d/1Eprwx2Sw6FBLpiD_DG4O5L6hnYcDwafb-afK0W7vY08/edit). Predecesor íntegro: [v0.14](https://docs.google.com/document/d/1rr5GsokHjG8PHAb7H-k4bUdCAhfGDBDHo7qIq0JwZOg/edit), conservado en old. Se han aplicado los 3 pares de texto de este documento, su jerarquía editorial y el pie de identificación. Los pares completos y el formato antes/después están en el [historial acumulativo](REVISION_HISTORY.md#fidelidad-y-acabado-editorial-incorporados--qea-t085). No quedan pares T085 pendientes en esta VNext.

El cuerpo coincide con las sustituciones previstas; figuras, tablas, notas, subíndices y destinos de enlace se conservan. La edición forma parte del cotejo de 176 páginas, con lectura visual de todas las páginas y apertura ampliada. Prioridad Primera; impacto Alto en claridad y presentación; riesgo Bajo de contenido y Medio de paginación, verificado; esfuerzo Alto de validación. Los preparados anteriores siguen visibles en los commits e0566cc4a208633b732bdfb174a17cad56638ddf, 5640aacb1960211bf24f13f1ec750c5a7c26485c y b8331ed89358dd82c184a8eb0ccc2db69f68049e.

AGENT-IVAN-CODEX-QEA-EDITORIAL-PREMIUM-20261206. QEA-T085. Iván Abril Palma. SYNC-20261206-QEA-PREMIUM. Revisión serial de fidelidad y edición.


## Composición premium aplicada — QEA-T087

6 de diciembre de 2026. Edición v0.16: [PDF completo](P3_Minimal_Requalification_QUBO_Ising_v0.16.pdf), [DOCX editable](P3_Minimal_Requalification_QUBO_Ising_v0.16.docx), [fuente nativa actual](https://docs.google.com/document/d/1a7JUecTplRLTg1hGO92buhhlh2pjeeQAU8Ms_mSQ_xQ/edit). Se conserva el [predecessor auténtico v0.15](https://docs.google.com/document/d/1Eprwx2Sw6FBLpiD_DG4O5L6hnYcDwafb-afK0W7vY08/edit) con su identidad original.

La tesis y la aportación existentes quedan reunidas en un recuadro de apertura. Los resultados seleccionados se distinguen con una regla lateral discreta; las tablas usan cabecera oscura, filas alternas y cabecera repetida; las figuras mantienen su relación con las leyendas. Se revisó el PDF completo y se comprobó la igualdad del cuerpo científico, tablas, figuras, notas, subíndices y destinos de enlaces. Los únicos reemplazos de texto identifican la nueva edición en la apertura y el pie.

Los pares literales y los estilos anteriores/posteriores aplicados pasan al [historial acumulativo](REVISION_HISTORY.md#premium-composition--qea-t087). Esta tanda está aplicada y verificada; no queda en la cola pendiente. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Autor/revisor de esta pasada: AGENT-IVAN-CODEX-QEA-PREMIUM-LAYOUT-20261206 (misma revisión serial, no auditor independiente). Iván Abril Palma. QEA-T087. SYNC-20261206-QEA-PREMIUM-LAYOUT.


## Ayudas visuales científicas aplicadas — QEA-T088

6 de diciembre de 2026. Edición v0.17: [PDF completo](P3_Minimal_Requalification_QUBO_Ising_v0.17.pdf), [DOCX editable](P3_Minimal_Requalification_QUBO_Ising_v0.17.docx), [fuente nativa actual](https://docs.google.com/document/d/1Gb71qwJskzZN__D8LOhqOI7k3qju7Z-f0lVEKFA47uU/edit). El [predecessor auténtico v0.16](https://docs.google.com/document/d/1a7JUecTplRLTg1hGO92buhhlh2pjeeQAU8Ms_mSQ_xQ/edit) conserva su identidad y contenido.

Seis figuras de consultas, certificados, reserva y rutas de resolución. 6 figuras en 18 páginas. Los rótulos científicos originales se conservan. Se publican [maestros SVG y PNG](reproduction/visual-edition/figure-manifest.json), especificaciones y generación reproducible.

Cuerpo científico exacto respecto al predecessor salvo el identificador de edición; tablas, notas, expresiones y destinos de enlaces conservados. Se revisó visualmente el PDF completo. Google exporta las imágenes a 2048 píxeles de ancho: se comprobó su contenido tras ese remuestreo; los maestros PNG conservan 2400 píxeles y los SVG son vectoriales.

El plan literal antes/después, el inventario y su comprobación pasan al [historial acumulativo](REVISION_HISTORY.md#scientific-visual-edition--qea-t088). Tanda aplicada y verificada; no queda como propuesta pendiente. Las demás auditorías y propuestas permanecen. Autor/revisor: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206, revisión serial del mismo agente. Iván Abril Palma. QEA-T088. SYNC-20261206-QEA-SCIENTIFIC-VISUALS.


## Calidad de lectura y ejemplos ejecutables aplicados — QEA-T090

6 de diciembre de 2026. **Aplicado y verificado en v0.18.** [PDF completo](P3_Minimal_Requalification_QUBO_Ising_v0.18.pdf) · [DOCX editable](P3_Minimal_Requalification_QUBO_Ising_v0.18.docx) · [fuente nativa actual](https://docs.google.com/document/d/1FJ2Aw0HFa8L9w_ssxYhA6yIIRd4A874Cin08tP7MCRg/edit?usp=drivesdk). Se conserva el [predecessor auténtico v0.17](https://docs.google.com/document/d/1Gb71qwJskzZN__D8LOhqOI7k3qju7Z-f0lVEKFA47uU/edit) íntegro y con su identidad original.

Explica SA-V6, los espines de Ising y QAOA; enumera las 128 asignaciones y comprueba el menú óptimo Qc de coste 5.

Revisión completa de 18 páginas y 6 figuras. El código incluido en el artículo se extrajo del DOCX y se ejecutó de nuevo; coincide literalmente con su [programa publicado](reproduction/reader-lab/p3.py) y reproduce el resultado esperado. El bloque completo queda en una sola página. Tablas, notas, fórmulas, subíndices y destinos de enlaces previos conservados; el cuerpo coincide exactamente con los reemplazos y adiciones documentados. Se revisó visualmente la paginación final y se corrigieron los detalles de tamaño o flujo indicados en el plan.

Los pares completos de texto, código y formato aplicados están en el [historial acumulativo](REVISION_HISTORY.md#reader-quality-and-executable-examples--qea-t090); los resultados comunes y las comprobaciones están en el [informe reproducible](reproduction/reader-lab/execution_report.json). Las propuestas de esta tanda han salido de la cola pendiente: no queda una aplicación T090 por realizar. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Prioridad Primera; impacto Alto en comprensión y reproducibilidad; riesgo Bajo de contenido y Medio de paginación, comprobado; esfuerzo Alto de validación.

Iván Abril Palma. AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206. Revisión serial del mismo agente. QEA-T090. SYNC-20261206-QEA-FIGURE-READABILITY.


## Acabado de producción editorial — QEA-T091 — preparado

6 de diciembre de 2026. Edición v0.18; fuente actual [documento nativo](https://docs.google.com/document/d/1FJ2Aw0HFa8L9w_ssxYhA6yIIRd4A874Cin08tP7MCRg/edit), revisión AIABs5-gZ1PCsvwpPTs_5f-lmr41jddcpWEfaCvO33ApuV-gePSjphONW8tmkxQCLxPJ0sGjOMOFPRItn06oZK4u_YxCep3KBvBz9xU1CkQ. Instrucción de Iván: acabado hiper premium, legible y profesional. Cambios sólo de presentación; la edición y todos los cuerpos científicos conservan su texto. Prioridad Primera; impacto Alto en orientación y lectura; riesgo Bajo de contenido y Medio de composición, con comprobación PDF/DOCX; esfuerzo Medio de validación. Publicación e incorporación autorizadas. El commit 32a5052f1c0929db519ae3e7520f40624cbfd130 preserva exactamente los PDF/DOCX y esta VNext anteriores. Se trabaja en las mismas identidades y nombres, sin nuevas versiones ni copias de artículos.

### Cabecera breve

**Antes:** no hay cabecera predeterminada. El cuerpo y el pie existentes no se sustituyen.

**Después — texto completo añadido a la cabecera:**

```text
Artículo 3: Recalificación mínima
```

Formato: 8,5 pt, color gris azulado, una regla inferior fina. Margen de cabecera 24 pt; márgenes de cuerpo intactos. Es orientación de lectura, sin marca de revista o credencial añadida.

### Código: mismo texto, nueva presentación

**Texto antes — completo**

```python
"""Exact seven-bit QUBO: compare every assignment with coverage."""
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

rows = []
for bits in product((0, 1), repeat=7):
    a, b, c, s1, s2, s3, s4 = bits
    residual = (a + c - 1 - s1,
                a + b + c - 1 - s2 - 2*s3,
                b + c - 1 - s4)
    cost = 3*a + 3*b + 5*c
    energy = cost + 12*sum(value**2 for value in residual)
    rows.append((energy, bits, not any(residual)))
minimum = min(row[0] for row in rows)
winners = [bits for energy, bits, _ in rows if energy == minimum]
feasible = [(bits[:3], energy)
            for energy, bits, valid in rows if valid]
assert len(rows) == 128 and len(feasible) == 5
assert minimum == 5 and winners == [(0, 0, 1, 0, 0, 0, 0)]
assert all(a+c >= 1 and a+b+c >= 1 and b+c >= 1
           for (a, b, c), _ in feasible)
print(json.dumps({"assignments": len(rows), "minimum": minimum,
                  "selected": ["Qc"], "feasible_menus": feasible}))
```

**Texto después — completo, idéntico**

```python
"""Exact seven-bit QUBO: compare every assignment with coverage."""
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

rows = []
for bits in product((0, 1), repeat=7):
    a, b, c, s1, s2, s3, s4 = bits
    residual = (a + c - 1 - s1,
                a + b + c - 1 - s2 - 2*s3,
                b + c - 1 - s4)
    cost = 3*a + 3*b + 5*c
    energy = cost + 12*sum(value**2 for value in residual)
    rows.append((energy, bits, not any(residual)))
minimum = min(row[0] for row in rows)
winners = [bits for energy, bits, _ in rows if energy == minimum]
feasible = [(bits[:3], energy)
            for energy, bits, valid in rows if valid]
assert len(rows) == 128 and len(feasible) == 5
assert minimum == 5 and winners == [(0, 0, 1, 0, 0, 0, 0)]
assert all(a+c >= 1 and a+b+c >= 1 and b+c >= 1
           for (a, b, c), _ in feasible)
print(json.dumps({"assignments": len(rows), "minimum": minimum,
                  "selected": ["Qc"], "feasible_menus": feasible}))
```

Formato posterior: fondo claro, regla lateral de 1,5 pt y colores discretos para palabras reservadas, cadenas, comentarios y números; Consolas 9 pt, espacios e interlineado actuales intactos. Los rangos se calculan con el tokenizador de Python y posiciones UTF-16.

### Referencias y notas: sangría de continuidad

Se alinean las continuaciones de 21 párrafos bibliográficos manuales y 0 párrafos de notas; las listas nativas ya sangradas mantienen su formato. Autores, títulos, años, DOI, vínculos y números permanecen literalmente iguales.

**Antes y después completos de cada pasaje y formato (el campo text es idéntico en ambos):**

```json
{
  "header": {
    "before": null,
    "after": "Artículo 3: Recalificación mínima",
    "margin_before": {
      "magnitude": 36,
      "unit": "PT"
    },
    "margin_after": {
      "magnitude": 24,
      "unit": "PT"
    }
  },
  "references": [
    {
      "start": 44885,
      "end": 45054,
      "text": "[1] SA-V1–SA-V7, Value of an Unresolved Frontier and Two-Phase Contextual Requalification, v0.3; §6 contiene pares conflictivos y selección de consultas. Texto completo\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        },
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45054,
      "end": 45140,
      "text": "[2] 00M, A/B/C/D Semantics and Mathematical Plausibility, v0.8, §§4/6. Texto completo\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        },
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45140,
      "end": 45198,
      "text": "[3] Artículo 1 (D3), v1.0, D3-S1/C1/C2/R1. Texto completo\n",
      "before": {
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
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45198,
      "end": 45304,
      "text": "[4] Mathematical Utility of Metasyntactic Operations, contenido v0.5, §§8–12; SA-U5/U6/U9. Texto completo\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        },
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45304,
      "end": 45412,
      "text": "[5] Farhi, Goldstone y Gutmann (2014), A Quantum Approximate Optimization Algorithm, §§I–II. Texto completo\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        },
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45412,
      "end": 45503,
      "text": "[6] EAQ01, Ecosystem Awareness y cuántica: recalificación adaptativa, v0.1. Texto completo\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        },
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45503,
      "end": 45651,
      "text": "[7] QAVA, Hilbert-Space Foundations and Quantum-Assisted Certification of Cascading Risk in Agentic AI, discussion draft, 2 páginas. Texto completo\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        },
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45651,
      "end": 45699,
      "text": "[8] R2 reparada/freeze/R3, v0.2. Texto completo\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        },
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45699,
      "end": 45782,
      "text": "[9] A16/A22/A23 y campaña 00K, con sus notas actuales de auditoría. Texto completo\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        },
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45798,
      "end": 45830,
      "text": "Texto completo de la referencia\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        },
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 14,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45932,
      "end": 45964,
      "text": "Texto completo de la referencia\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        },
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 14,
          "unit": "PT"
        }
      }
    },
    {
      "start": 45964,
      "end": 46065,
      "text": "[10] Artículo 4 v0.4, protocolo y ejemplo de actualización local con óptimo no local. Texto completo\n",
      "before": {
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
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 46065,
      "end": 46161,
      "text": "[11] QEA-C002, primer problema de rutas y contrato de observación, v0.1. Fuente: Texto completo\n",
      "before": {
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
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 46161,
      "end": 46315,
      "text": "[12] GIUV QAVA / Joaquín Vila Antúnez, Fundamentos cuánticos de la confianza en sistemas de agentes de IA, v0.4, 1 diciembre 2026. Fuente: Texto completo\n",
      "before": {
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
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 46315,
      "end": 46452,
      "text": "[13] Revisión interna de contenido y estrategia, pregunta de explotación adversarial; propuesta de investigación. Fuente: Texto completo\n",
      "before": {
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
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 46452,
      "end": 46674,
      "text": "[14] Tegrity.AI. Formal core: dynamic sufficiency, bounded distinctions and explicit proof obligations, PR60, §4.1: separación condicional dados los resultados ya disponibles. Borrador abierto, corte fijado. Texto fuente.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 108.00001,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 46674,
      "end": 46964,
      "text": "[15] Clarke, E., Grumberg, O., Jha, S., Lu, Y., y Veith, H. (2003). Counterexample-Guided Abstraction Refinement for Symbolic Model Checking. Journal of the ACM 50(5), 752–794. Vecino metodológico de refinamiento; la prueba V3 de este artículo establece el caso de consultas. Texto fuente.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 108.00001,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 46964,
      "end": 47135,
      "text": "[16] Reconstrucción exacta de ampliaciones del corpus a artículos, QEA-T074: 43.008 perfiles de selección por testigos frente a enumeración completa. Código y resultados.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 108.00001,
        "direction": "LEFT_TO_RIGHT",
        "spaceAbove": {
          "unit": "PT"
        },
        "spaceBelow": {
          "magnitude": 4,
          "unit": "PT"
        }
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 47135,
      "end": 47365,
      "text": "[17] Kompella, K., y Rekhter, Y., eds. (2005). RFC 4202, Routing Extensions in Support of GMPLS, §2.3: grupos de riesgo compartido y dependencias múltiples. Fuente primaria: https://www.rfc-editor.org/rfc/rfc4202.html#section-2.3\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 47365,
      "end": 47653,
      "text": "[18] Reconstrucción exacta QEA-T076: pérdidas por grupo y decodificación tras el fallo, incluidas dependencias superpuestas. https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/second-pass/verify_second_pass.py\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    },
    {
      "start": 47653,
      "end": 48032,
      "text": "[19] 04 General Functional Interfaces Agentic Security v0.5 integrated, procedencia directa/heredada, raíz compartida y cualificación del receptor; corte 590c284. https://github.com/dakleyer/structural-awareness-contributions/blob/590c284f4694424e440b1fba066d7ae14a4a9e50/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "direction": "LEFT_TO_RIGHT",
        "keepWithNext": false
      },
      "after": {
        "indentStart": {
          "magnitude": 14,
          "unit": "PT"
        },
        "indentEnd": {
          "magnitude": 0,
          "unit": "PT"
        },
        "indentFirstLine": {
          "magnitude": 0,
          "unit": "PT"
        }
      }
    }
  ],
  "footnotes": [],
  "code_format_before": [
    {
      "start": 41834,
      "end": 41902,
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
      "start": 41902,
      "end": 41932,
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
      "start": 41932,
      "end": 41944,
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
      "start": 41944,
      "end": 41945,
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
      "start": 41945,
      "end": 41963,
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
      "start": 41963,
      "end": 42030,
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
      "start": 42030,
      "end": 42031,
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
      "start": 42031,
      "end": 42041,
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
      "start": 42041,
      "end": 42080,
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
      "start": 42080,
      "end": 42115,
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
      "start": 42115,
      "end": 42147,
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
      "start": 42147,
      "end": 42190,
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
      "start": 42190,
      "end": 42222,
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
      "start": 42222,
      "end": 42249,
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
      "start": 42249,
      "end": 42308,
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
      "start": 42308,
      "end": 42359,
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
      "start": 42359,
      "end": 42397,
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
      "start": 42397,
      "end": 42463,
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
      "start": 42463,
      "end": 42494,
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
      "start": 42494,
      "end": 42548,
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
      "start": 42548,
      "end": 42595,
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
      "start": 42595,
      "end": 42654,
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
      "start": 42654,
      "end": 42702,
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
      "start": 42702,
      "end": 42743,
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
      "start": 42743,
      "end": 42807,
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
      "start": 42807,
      "end": 42875,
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
      "start": 41834,
      "end": 41902,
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
      "start": 41902,
      "end": 41932,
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
      "start": 41932,
      "end": 41944,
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
      "start": 41944,
      "end": 41945,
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
      "start": 41945,
      "end": 41963,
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
      "start": 41963,
      "end": 42030,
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
      "start": 42030,
      "end": 42031,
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
      "start": 42031,
      "end": 42041,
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
      "start": 42041,
      "end": 42080,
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
      "start": 42080,
      "end": 42115,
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
      "start": 42115,
      "end": 42147,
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
      "start": 42147,
      "end": 42190,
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
      "start": 42190,
      "end": 42222,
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
      "start": 42222,
      "end": 42249,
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
      "start": 42249,
      "end": 42308,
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
      "start": 42308,
      "end": 42359,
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
      "start": 42359,
      "end": 42397,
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
      "start": 42397,
      "end": 42463,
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
      "start": 42463,
      "end": 42494,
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
      "start": 42494,
      "end": 42548,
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
      "start": 42548,
      "end": 42595,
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
      "start": 42595,
      "end": 42654,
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
      "start": 42654,
      "end": 42702,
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
      "start": 42702,
      "end": 42743,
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
      "start": 42743,
      "end": 42807,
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
      "start": 42807,
      "end": 42875,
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
      "end": 67,
      "kind": "string"
    },
    {
      "start": 68,
      "end": 72,
      "kind": "keyword"
    },
    {
      "start": 83,
      "end": 89,
      "kind": "keyword"
    },
    {
      "start": 98,
      "end": 104,
      "kind": "keyword"
    },
    {
      "start": 111,
      "end": 113,
      "kind": "keyword"
    },
    {
      "start": 114,
      "end": 117,
      "kind": "keyword"
    },
    {
      "start": 133,
      "end": 138,
      "kind": "keyword"
    },
    {
      "start": 152,
      "end": 194,
      "kind": "string"
    },
    {
      "start": 207,
      "end": 210,
      "kind": "keyword"
    },
    {
      "start": 216,
      "end": 218,
      "kind": "keyword"
    },
    {
      "start": 228,
      "end": 229,
      "kind": "number"
    },
    {
      "start": 231,
      "end": 232,
      "kind": "number"
    },
    {
      "start": 242,
      "end": 243,
      "kind": "number"
    },
    {
      "start": 305,
      "end": 306,
      "kind": "number"
    },
    {
      "start": 341,
      "end": 342,
      "kind": "number"
    },
    {
      "start": 350,
      "end": 351,
      "kind": "number"
    },
    {
      "start": 380,
      "end": 381,
      "kind": "number"
    },
    {
      "start": 399,
      "end": 400,
      "kind": "number"
    },
    {
      "start": 405,
      "end": 406,
      "kind": "number"
    },
    {
      "start": 411,
      "end": 412,
      "kind": "number"
    },
    {
      "start": 435,
      "end": 437,
      "kind": "number"
    },
    {
      "start": 449,
      "end": 450,
      "kind": "number"
    },
    {
      "start": 451,
      "end": 454,
      "kind": "keyword"
    },
    {
      "start": 461,
      "end": 463,
      "kind": "keyword"
    },
    {
      "start": 505,
      "end": 508,
      "kind": "keyword"
    },
    {
      "start": 543,
      "end": 544,
      "kind": "number"
    },
    {
      "start": 546,
      "end": 549,
      "kind": "keyword"
    },
    {
      "start": 554,
      "end": 556,
      "kind": "keyword"
    },
    {
      "start": 579,
      "end": 582,
      "kind": "keyword"
    },
    {
      "start": 599,
      "end": 601,
      "kind": "keyword"
    },
    {
      "start": 607,
      "end": 609,
      "kind": "keyword"
    },
    {
      "start": 648,
      "end": 649,
      "kind": "number"
    },
    {
      "start": 672,
      "end": 675,
      "kind": "keyword"
    },
    {
      "start": 696,
      "end": 698,
      "kind": "keyword"
    },
    {
      "start": 704,
      "end": 706,
      "kind": "keyword"
    },
    {
      "start": 714,
      "end": 720,
      "kind": "keyword"
    },
    {
      "start": 734,
      "end": 737,
      "kind": "number"
    },
    {
      "start": 738,
      "end": 741,
      "kind": "keyword"
    },
    {
      "start": 759,
      "end": 760,
      "kind": "number"
    },
    {
      "start": 761,
      "end": 767,
      "kind": "keyword"
    },
    {
      "start": 779,
      "end": 780,
      "kind": "number"
    },
    {
      "start": 781,
      "end": 784,
      "kind": "keyword"
    },
    {
      "start": 798,
      "end": 799,
      "kind": "number"
    },
    {
      "start": 801,
      "end": 802,
      "kind": "number"
    },
    {
      "start": 804,
      "end": 805,
      "kind": "number"
    },
    {
      "start": 807,
      "end": 808,
      "kind": "number"
    },
    {
      "start": 810,
      "end": 811,
      "kind": "number"
    },
    {
      "start": 813,
      "end": 814,
      "kind": "number"
    },
    {
      "start": 816,
      "end": 817,
      "kind": "number"
    },
    {
      "start": 820,
      "end": 826,
      "kind": "keyword"
    },
    {
      "start": 838,
      "end": 839,
      "kind": "number"
    },
    {
      "start": 840,
      "end": 843,
      "kind": "keyword"
    },
    {
      "start": 853,
      "end": 854,
      "kind": "number"
    },
    {
      "start": 855,
      "end": 858,
      "kind": "keyword"
    },
    {
      "start": 866,
      "end": 867,
      "kind": "number"
    },
    {
      "start": 879,
      "end": 882,
      "kind": "keyword"
    },
    {
      "start": 896,
      "end": 898,
      "kind": "keyword"
    },
    {
      "start": 927,
      "end": 940,
      "kind": "string"
    },
    {
      "start": 953,
      "end": 962,
      "kind": "string"
    },
    {
      "start": 991,
      "end": 1001,
      "kind": "string"
    },
    {
      "start": 1004,
      "end": 1008,
      "kind": "string"
    },
    {
      "start": 1011,
      "end": 1027,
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
