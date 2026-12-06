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
