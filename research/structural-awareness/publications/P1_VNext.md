# P1 — revisión acumulativa y fortalecimiento desde el corpus

Fuente lógica única: Artículo 1 — El teorema de la obstrucción y la suficiencia de interfaces bajo cambio de contexto — v1.1. Este expediente reúne la revisión de sus versiones; no abre una VNext por pasada.

Predecesor intacto: [v1.0](https://docs.google.com/document/d/1q6nUKI20IY7KXlbXqffuq3Wapj0Vd-4qLaeSaB1qpiU/edit). Edición incorporada: [v1.1](https://docs.google.com/document/d/1_5e4UMwTLuMYkdycPXrE5Y2Sp6VvQAz6KKGDN8oZTE8/edit). Auditoría común: [búsqueda, fuentes y decisiones](REVISION_HISTORY.md#fortalecimiento-de-los-artículos-desde-el-corpus). Revisión: AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206, QEA-T074. Autor y responsable: Iván Abril Palma.

## Decisión y alcance

Se incorpora suficiencia dinámica con refinamiento estable, límite finito y palabra testigo. Fortalece el resultado estático mediante una memoria que preserva la decisión a lo largo de las operaciones declaradas.

Las pruebas, ejemplos y referencias completas están en el artículo. Se mantiene la estructura y toda la evidencia anterior. Beneficio esperado alto; riesgo científico medio por introducir un resultado formal nuevo, controlado mediante prueba explícita y reconstrucción; coste medio de lectura y mantenimiento. Los ajustes documentales llevan su valoración individual. La autorización de Iván incluye aplicar y publicar el fortalecimiento; no modifica la autoridad de sus fuentes.

## Pares literales incorporados

### P1-C01 — Identifica la nueva edición y conserva el predecesor auténtico.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 1 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Consistencia local, conservación de distinciones y recalificación de la decisión receptora — v1.0
```

**Texto después — aplicado completo**

```text
Consistencia local, conservación de distinciones y recalificación de la decisión receptora — v1.1
```

Justificación: Identifica la nueva edición y conserva el predecesor auténtico.

### P1-C05 — Hace visible la ampliación dinámica sin reemplazar el resumen anterior.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: scientific. Ubicación: párrafo 5 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
El desarrollo conecta los resultados del corpus con la reparación diferida y la delegación UC21. Su valor positivo es adquirir la distinción pertinente, conservar pruebas válidas y evitar reconstrucciones innecesarias. La orientación cuántica concreta una familia de selección de consultas que desarrolla el Artículo 3. [1–7,13]
```

**Texto después — aplicado completo**

```text
El desarrollo conecta los resultados del corpus con la reparación diferida y la delegación UC21. Su valor positivo es adquirir la distinción pertinente, conservar pruebas válidas y evitar reconstrucciones innecesarias. La orientación cuántica concreta una familia de selección de consultas que desarrolla el Artículo 3. [1–7,13] Se añade una condición dinámica de suficiencia, un refinamiento finito mínimo de la interfaz y una palabra testigo que identifica la distinción requerida por el siguiente uso.
```

Justificación: Hace visible la ampliación dinámica sin reemplazar el resumen anterior.

### P1-C06 — Inserta la sección 3.1 completa antes de la sección 4; conserva el encabezado existente.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: addition. Ubicación: párrafo 42 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
4. El teorema de la obstrucción, con dos instancias
```

**Texto después — aplicado completo**

```text
3.1. Suficiencia dinámica: qué debe conservar la interfaz para el siguiente uso

La condición D3-S1 responde a la pregunta actual. Para reutilizar una interfaz durante una secuencia de operaciones hace falta además que sus distinciones sobrevivan a las transiciones del perfil. Fijemos W finito, una observación o y una respuesta r=d∘o, junto con un conjunto finito Σ de operaciones deterministas totales F_u:W→W. Las operaciones y su elegibilidad pertenecen al modelo declarado; una diferencia en acciones permitidas también debe conservarse en la salida del perfil.

Proposición D3-D1 — cociente operativo exacto. Existen transiciones sobre la imagen del resumen, F̄_u, tales que o∘F_u=F̄_u∘o para todo u, si y sólo si o(w)=o(w′) implica o(F_u(w))=o(F_u(w′)) para todos los estados y operaciones. Prueba. La igualdad hace independiente del representante la definición F̄_u(o(w))=o(F_u(w)). La existencia de F̄_u obliga a esa misma igualdad. Por inducción, cualquier palabra finita de operaciones puede ejecutarse sobre el cociente y conserva la respuesta r de cada paso. Es la especialización determinista de la suficiencia dinámica reconstruida en PR60; el refinamiento de modelos tiene su antecedente clásico en Dean y Givan. [18–19]

El resultado es constructivo. Sea R₀ la equivalencia de observación o(w)=o(w′). Iteramos
Rₖ₊₁ = Rₖ ∩ ⋂_{u∈Σ}{(w,w′):(F_u(w),F_u(w′))∈Rₖ}.
Cada iteración sólo divide clases. Se alcanza una equivalencia estable R∞ después de, como máximo, |W|−|W/R₀| refinamientos estrictos.

Proposición D3-D2 — memoria estable más gruesa que conserva la interfaz. R∞ es la mayor equivalencia estable contenida en R₀. Prueba. Las intersecciones y preimágenes conservan equivalencias. Un paso estricto aumenta el número de clases y éste no supera |W|. En el punto fijo, cada operación lleva una clase a otra de forma bien definida. Si S⊆R₀ ya es estable, la inducción da S⊆Rₖ para todo k y por tanto S⊆R∞. La minimalidad se refiere a refinamientos de la interfaz actual bajo esas operaciones.

Cada separación tiene un testigo interpretable. Una diferencia inicial de salida usa la palabra vacía; si los sucesores se separan por una palabra v, sus predecesores se separan por u seguido de v. Un recorrido del grafo de pares obtiene una palabra testigo. Esa palabra explica qué uso futuro necesita una distinción adicional, en vez de pedir más contexto sin una función identificada.

Ejemplo. Para estados (x,z)∈{0,1}², la salida actual o=x y la operación u∈{0,1} definida por x⁺=x⊕uz, z⁺=z, dos clases bastan para informar del presente. Los estados 00 y 01 tienen la misma salida, pero u=1 produce salidas 0 y 1. El refinamiento obtiene cuatro clases en un paso; la palabra testigo es (1). Una consulta elegible sobre z puede realizar esa memoria enriquecida.

El producto para la arquitectura es una obligación concreta de observación, con una secuencia que la justifica. La síntesis del modelo identifica la distinción necesaria; la selección de fuentes de D3-R1 y del Artículo 3 comprueba cómo adquirirla. Una respuesta conservadora puede seguir siendo adecuada para otro contrato; aquí se certifica una respuesta exacta a las trazas declaradas. La reconstrucción exhaustiva contrasta refinamiento y búsqueda independiente de palabras en 5.832 modelos de tres estados y dos operaciones, con 17.496 cotejos de pares. [20]

4. El teorema de la obstrucción, con dos instancias
```

Justificación: Inserta la sección 3.1 completa antes de la sección 4; conserva el encabezado existente.

### P1-C07 — Integra el resultado añadido en la conclusión.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: scientific. Ubicación: párrafo 118 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Ecosystem Awareness aporta una capacidad general de conservar fronteras y evidencias revisables, reconocer esa pérdida, conseguir la distinción pertinente y conservar las pruebas que siguen siendo aplicables. El corpus ofrece clases positivas de información, reducción de trabajo y plasticidad operacional que sustentan esa aportación. Su unión con cuántica se vuelve concreta al mantener cualificado el problema que se calcula y al seleccionar, con verificación posterior, la recalificación necesaria.
```

**Texto después — aplicado completo**

```text
Ecosystem Awareness aporta una capacidad general de conservar fronteras y evidencias revisables, reconocer esa pérdida, conseguir la distinción pertinente y conservar las pruebas que siguen siendo aplicables. El corpus ofrece clases positivas de información, reducción de trabajo y plasticidad operacional que sustentan esa aportación. Su unión con cuántica se vuelve concreta al mantener cualificado el problema que se calcula y al seleccionar, con verificación posterior, la recalificación necesaria. La suficiencia dinámica añade un producto verificable: la memoria estable y la secuencia de uso que justifica cada nueva distinción.
```

Justificación: Integra el resultado añadido en la conclusión.

### P1-C08 — Añade atribución a los cortes de PR60/PR58, vecino clásico y reproducción antes del anexo de versión.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 147 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Anexo B. Versión y firma
```

**Texto después — aplicado completo**

```text
[18] Tegrity.AI. Formal core: dynamic sufficiency, §2–3, PR60, y Cuatro mecanismos para aumentar el poder explicativo y reutilizable del corpus, DG1, PR58. Borradores abiertos en los cortes fijados. Fuentes: PR60 y DG1.
[19] Dean, T., y Givan, R. (1997). Model Minimization in Markov Decision Processes. AAAI-97, 106–111. Vecino metodológico para particiones estables; aquí se usa el modelo determinista declarado. Texto fuente.
[20] Reconstrucción exacta de las ampliaciones del corpus a artículos, QEA-T074: refinamiento, palabras testigo y tres desarrollos complementarios. Código y resultados.
Anexo B. Versión y firma
```

Justificación: Añade atribución a los cortes de PR60/PR58, vecino clásico y reproducción antes del anexo de versión.

### P1-C09 — Actualiza la procedencia de la edición ampliada.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 148 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Predecesor directo: Artículo 1 — El teorema de la obstrucción y la suficiencia de interfaces bajo cambio de contexto — v0.9, Drive 1fCOSLqQ9L82AEESu4GpOnQIxg6OXDIyreGDKbATgEjU, conservado íntegro en old. Esta edición integra aportaciones de las fuentes QAVA/Ximo valoradas en T064, añade ayudas visuales y conserva las pruebas, las tablas y la atribución acumuladas. Las propuestas de experimento mantienen su estado de ejecución.
```

**Texto después — aplicado completo**

```text
Predecesor directo: Artículo 1 v1.0, Drive 1q6nUKI20IY7KXlbXqffuq3Wapj0Vd-4qLaeSaB1qpiU, conservado íntegro en old. Esta edición v1.1 añade suficiencia dinámica, refinamiento y palabras testigo, con prueba y reconstrucción exacta. Las pruebas estáticas, instancias UC21, tablas, figuras y atribuciones anteriores permanecen. La única revisión propietaria es P1_VNext en el índice público de publicaciones.
```

Justificación: Actualiza la procedencia de la edición ampliada.

### P1-C10 — Firma de la nueva edición con procedencia acumulada.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 150 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Versión 1.0. Contribution ID QEA-C-INTEGRATE-D3-10. QEA-T065, relación QEA-T047 / QEA-T048 y madre QEA-T015. AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205; responsable Iván Abril Palma; UTC 2026-12-05T19:49:52.387Z; SYNC-20261205-QEA-INTEGRATION-FIVE. Edición de trabajo en Inputs; integración documental y revisión matemática/visual de autor asistida. Las figuras numéricas usan las instancias exactas declaradas. Revisión conjunta y autoría final por acordar.
```

**Texto después — aplicado completo**

```text
Versión 1.1. Contribution ID QEA-C-CORPUS-P1-11; QEA-T074, madre QEA-T015; AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206; autor y responsable Iván Abril Palma; SYNC-20261206-QEA-CORPUS-STRENGTH. Edición asistida con reconstrucción matemática exacta. Procedencia conservada: v1.0 QEA-C-INTEGRATE-D3-10, AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205; la reconstrucción anterior mantiene la atribución ya registrada en este anexo. Fuentes y colaboradores conservan su autoría; no se asignan nuevas coautorías.
```

Justificación: Firma de la nueva edición con procedencia acumulada.

## Comprobación de incorporación

Las cuatro ampliaciones están incorporadas en P1 v1.1, P3 v0.6, P4 v0.5 y P6/R2 v0.3. Son cuatro unidades sustantivas, documentadas mediante 26 sustituciones literales de pasajes y una nota nativa adicional. Cada cuerpo final coincide exactamente con su predecesor más las sustituciones registradas; las doce notas anteriores de R2 se conservan y la nueva queda atribuida a DG3/MSCA.

Se conservaron por identidad binaria las 21 figuras de estas cuatro fuentes y por contenido sus siete tablas. Se revisó la maquetación de las 59 páginas PDF (12, 12, 12 y 23). Las ediciones precedentes siguen íntegras tanto en GitHub como en la carpeta privada old; no se modificaron los programas, resultados ni documentos fuente del corpus.

La reconstrucción estándar comprueba 5.832 modelos de refinamiento (17.496 pares), 43.008 modelos de consultas, 11.664 trazas terminales de operadores, 5.625 modelos de recursos (22.500 controles duales) y seis intercalaciones de reserva, sin comprobaciones fallidas. El informe distingue las trazas terminales de la construcción absorbente de primer paso; son reconstrucciones finitas, no nuevas mediciones de campo.

[Programa y resultados](reproduction/REPRODUCTION.md#corpus-to-articles--four-proved-additions). Los enlaces de PR58 y PR60 fijan sus cabezas abiertas: se atribuye su contribución sin presentar esos PR como incorporados al canon. Los cambios listados están aplicados; no constituyen una cola pendiente.


## Conciliación con las incorporaciones de Tegrity.AI

P2 v0.5 añade la intersección no vacía entre trayectorias aceptables y todos los controles obligatorios, con un núcleo de conflicto mínimo por inclusión. P1 sigue probando suficiencia de una interfaz para la operación declarada y su memoria futura. Una representación suficiente puede describir perfectamente un problema sin solución común; una trayectoria existente no garantiza que la interfaz permita decidirla. Los dos certificados se complementan sin sustituirse. El cuerpo de P1 v1.1 permanece idéntico. Véase [P2 y sus pares aplicados](P2_VNext.md).

Revisión: AGENT-IVAN-CODEX-QEA-TEGRITY-20261206 · QEA-T075 · Iván Abril Palma. Comentario de relación registrado también en el documento emisor.
