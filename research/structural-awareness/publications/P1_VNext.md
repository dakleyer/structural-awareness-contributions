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


## Segunda pasada — v1.2 incorporada

P1-N1 mide precisión de una cantidad numérica con unidades fijadas. P3-V4 compra distinciones resistentes a pérdidas de origen, no una cota numérica gratuita. P4-R4 conserva la cota aplicable durante el uso; sus límites de edad pertenecen a la cualificación del certificado. Se mantienen los roles A/B/C/D y UNKNOWN fuera de cualquier escala ordinal.

### P1-S2-01 — Identifica la edición actual.

Estado: **aplicado y comprobado**. Fuente anterior: P1 v1.1. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Consistencia local, conservación de distinciones y recalificación de la decisión receptora — v1.1
```

Texto después — aplicado completo:

```text
Consistencia local, conservación de distinciones y recalificación de la decisión receptora — v1.2
```

Justificación: Identifica la edición actual.

### P1-S2-02 — Integra el nuevo resultado en el resumen.

Estado: **aplicado y comprobado**. Fuente anterior: P1 v1.1. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
El desarrollo conecta los resultados del corpus con la reparación diferida y la delegación UC21. Su valor positivo es adquirir la distinción pertinente, conservar pruebas válidas y evitar reconstrucciones innecesarias. La orientación cuántica concreta una familia de selección de consultas que desarrolla el Artículo 3. [1–7,13] Se añade una condición dinámica de suficiencia, un refinamiento finito mínimo de la interfaz y una palabra testigo que identifica la distinción requerida por el siguiente uso.
```

Texto después — aplicado completo:

```text
El desarrollo conecta los resultados del corpus con la reparación diferida y la delegación UC21. Su valor positivo es adquirir la distinción pertinente, conservar pruebas válidas y evitar reconstrucciones innecesarias. La orientación cuántica concreta una familia de selección de consultas que desarrolla el Artículo 3. [1–7,13] Se añade una condición dinámica de suficiencia, un refinamiento finito mínimo de la interfaz y una palabra testigo que identifica la distinción requerida por el siguiente uso. La respuesta numérica recibe además un radio de error óptimo por fibra, con un ejemplo de dos resúmenes de igual tamaño que sólo uno satisface la tolerancia.
```

Justificación: Integra el nuevo resultado en el resumen.

### P1-S2-03 — Añade la sección completa con prueba, ejemplo y contrato de uso.

Estado: **aplicado y comprobado**. Fuente anterior: P1 v1.1. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
4. El teorema de la obstrucción, con dos instancias
```

Texto después — aplicado completo:

```text
3.2. Precisión de una respuesta numérica: cuánto pierde exactamente el resumen

D3-S1 caracteriza respuestas exactas. Si la pregunta receptora pide una cantidad q:W→R con valores y unidades definidos sobre un W finito no vacío, puede fijar una tolerancia absoluta η en lugar de exigir igualdad. Esta extensión se refiere a esa cantidad numérica; justified, not-justified y not-evaluable conservan sus significados propios. Para cada salida s de o, sean m_s=min{q(w):o(w)=s} y M_s=max{q(w):o(w)=s}. [4, §§5–6]

Proposición D3-N1 — radio exacto de una interfaz numérica. El menor error absoluto garantizable por un decodificador numérico de o es
E*(o)=min_d max_w |d(o(w))−q(w)|=(1/2)max_s(M_s−m_s).
Lo alcanza d*(s)=(m_s+M_s)/2. Por tanto existe una respuesta con error máximo η si y sólo si cada fibra tiene diámetro como máximo 2η.

Prueba. Dentro de una fibra, para cualquier valor comunicado z, |M_s−m_s|≤|M_s−z|+|z−m_s|. Alguno de los dos errores es al menos la mitad del diámetro. El punto medio alcanza exactamente esa mitad para todos los valores de la fibra. Tomar el máximo sobre fibras demuestra la igualdad y el criterio de tolerancia. Si o′ refina o, cada nueva fibra es un subconjunto de una antigua y E*(o′)≤E*(o). ∎

Ejemplo con la misma cantidad de datos. Cuatro estados admitidos tienen riesgos 0,01; 0,03; 0,07; 0,09. Un resumen de dos clases que agrupe {0,01;0,03} y {0,07;0,09} tiene E*=0,01. Otro resumen de dos clases que agrupe {0,01;0,09} y {0,03;0,07} tiene E*=0,04. Ambos entregan una de dos etiquetas; sólo el primero cumple η=0,015. El tamaño del mensaje no decide su suficiencia.

Para la pregunta «¿q≤0,05?», la primera agrupación permite resolver ambas clases. En la segunda, cada clase admite respuestas opuestas. El receptor puede comunicar el intervalo [m_s,M_s], afirmar el umbral si M_s≤τ, rechazarlo si m_s>τ y conservar not-evaluable para esa pregunta cuando el intervalo cruza τ. Una estimación central por sí sola no certifica el umbral. La conclusión sobre riesgo tampoco constituye autorización de la operación.

El resultado ofrece dos productos: una cota cuantitativa del error preservado y un testigo extremo que dirige la siguiente consulta hacia la fibra que impide la tolerancia. El Artículo 3 decide cómo adquirir esa distinción; el Artículo 4 mantiene vigente la cota que la utiliza. Son versiones operativas del principio de relevancia para la pregunta, no una nueva medida global del residual. La reconstrucción enumera decodificadores sobre una rejilla que contiene todos los puntos medios de sus instancias y contrasta además cada refinamiento. [21]

4. El teorema de la obstrucción, con dos instancias
```

Justificación: Añade la sección completa con prueba, ejemplo y contrato de uso.

### P1-S2-04 — Conecta el resultado con el producto del artículo.

Estado: **aplicado y comprobado**. Fuente anterior: P1 v1.1. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Ecosystem Awareness aporta una capacidad general de conservar fronteras y evidencias revisables, reconocer esa pérdida, conseguir la distinción pertinente y conservar las pruebas que siguen siendo aplicables. El corpus ofrece clases positivas de información, reducción de trabajo y plasticidad operacional que sustentan esa aportación. Su unión con cuántica se vuelve concreta al mantener cualificado el problema que se calcula y al seleccionar, con verificación posterior, la recalificación necesaria. La suficiencia dinámica añade un producto verificable: la memoria estable y la secuencia de uso que justifica cada nueva distinción.
```

Texto después — aplicado completo:

```text
Ecosystem Awareness aporta una capacidad general de conservar fronteras y evidencias revisables, reconocer esa pérdida, conseguir la distinción pertinente y conservar las pruebas que siguen siendo aplicables. El corpus ofrece clases positivas de información, reducción de trabajo y plasticidad operacional que sustentan esa aportación. Su unión con cuántica se vuelve concreta al mantener cualificado el problema que se calcula y al seleccionar, con verificación posterior, la recalificación necesaria. La suficiencia dinámica añade un producto verificable: la memoria estable y la secuencia de uso que justifica cada nueva distinción. La respuesta numérica recibe además un radio de error óptimo por fibra, con un ejemplo de dos resúmenes de igual tamaño que sólo uno satisface la tolerancia.
```

Justificación: Conecta el resultado con el producto del artículo.

### P1-S2-05 — Añade las fuentes y la ruta exacta de reconstrucción.

Estado: **aplicado y comprobado**. Fuente anterior: P1 v1.1. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Anexo B. Versión y firma
```

Texto después — aplicado completo:

```text
[21] Reconstrucción exacta de la segunda pasada Tegrity/corpus, QEA-T076: radio numérico, diversidad de fuentes, vida útil y carga realimentada. Código y resultados: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/second-pass/verify_second_pass.py
Anexo B. Versión y firma
```

Justificación: Añade las fuentes y la ruta exacta de reconstrucción.

### P1-S2-06 — Registra la incorporación y conserva la procedencia anterior.

Estado: **aplicado y comprobado**. Fuente anterior: P1 v1.1. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Versión 1.1. Contribution ID QEA-C-CORPUS-P1-11; QEA-T074, madre QEA-T015; AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206; autor y responsable Iván Abril Palma; SYNC-20261206-QEA-CORPUS-STRENGTH. Edición asistida con reconstrucción matemática exacta. Procedencia conservada: v1.0 QEA-C-INTEGRATE-D3-10, AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205; la reconstrucción anterior mantiene la atribución ya registrada en este anexo. Fuentes y colaboradores conservan su autoría; no se asignan nuevas coautorías.
```

Texto después — aplicado completo:

```text
Versión 1.1. Contribution ID QEA-C-CORPUS-P1-11; QEA-T074, madre QEA-T015; AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206; autor y responsable Iván Abril Palma; SYNC-20261206-QEA-CORPUS-STRENGTH. Edición asistida con reconstrucción matemática exacta. Procedencia conservada: v1.0 QEA-C-INTEGRATE-D3-10, AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205; la reconstrucción anterior mantiene la atribución ya registrada en este anexo. Fuentes y colaboradores conservan su autoría; no se asignan nuevas coautorías.

Edición actual incorporada v1.2: QEA-C-S2-P1-12; QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS. Se añaden prueba y ejemplo de esta segunda pasada; se conservan todas las figuras, tablas, fuentes y resultados anteriores. Predecesor v1.1: https://docs.google.com/document/d/1_5e4UMwTLuMYkdycPXrE5Y2Sp6VvQAz6KKGDN8oZTE8/edit . Pares aplicados en la misma P1_VNext.
```

Justificación: Registra la incorporación y conserva la procedencia anterior.


Estado de esta tanda: incorporada. Los 23 pares literales y la nota adicional se aplicaron en sus ediciones; las propuestas y auditorías anteriores permanecen visibles como historia. Las fuentes y pruebas del informe común fijan las dependencias; ninguna incorporación se traslada automáticamente a un contrato distinto. Firma QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS.


### Comprobación de preservación y cierre de esta incorporación

Los cuatro cuerpos coinciden literalmente con sus predecesores más los 23 pares registrados. Se conservan las 21 figuras por bytes y el contenido de las siete tablas; las trece notas nativas anteriores de R2 permanecen y se añadió una. Las ediciones completas tienen 13 páginas (P1), 14 (P3), 13 (P4) y 24 (R2): 64 páginas revisadas visualmente. Los ajustes de maquetación se limitaron a los pasajes añadidos/reemplazados, la conservación de su alineación original y el párrafo final nuevo; no alteran texto. Los siete predecesores nativos se leyeron de vuelta sin cambios. P2, R1, R3 y A4-S1 conservan sus cuerpos. Las únicas VNext receptoras preservan sus prefijos completos. No queda un cambio editorial listo de esta tanda pendiente de incorporar.


## Fuentes FG-TIDA incorporadas — v1.3

#### P1 — v1.3

Estado: incorporado en el sucesor nativo y en su edición de lectura. Prioridad: Primera. Tanda FG-TIDA. Impacto: Alto — Añade un ejemplo externo real y una operación receptora concreta al teorema de suficiencia, con recálculo de etiquetas publicadas. Riesgo: Bajo — adición explicativa y bibliográfica; no se modifica teorema, modelo, dato, resultado ni contrato de otro documento. Coste/esfuerzo: Medio — lectura de fuentes, contraste de atribución, recálculo cuando procede, exportación y comprobación. Instrucción de Iván: fortalecer e incorporar/publicar los cambios sustentados, con viejo/nuevo y conservación del resto. Dependencia: perfil y alcance de cada fuente, identificados en el propio pasaje. La fuente original del corpus permanece sin editar.

Fuente antes: https://docs.google.com/document/d/1WKPeaIgqJUv_Q0_zFBJC3MfajXq9y7rFTfKKy2VgC3g/edit . Sucesor: https://docs.google.com/document/d/1L3XDo44uPNXCOxMZpjalB0a5ucPDb-pJQtwvyEpCVuY/edit . Inserción inmediatamente antes del encabezado existente que se conserva.

**Texto antes — viejo literal completo del contexto afectado**

```text
11. Conclusión
```

**Texto después — contexto conservado y adición completa**

```text
Un ejemplo externo: mismas tasas aparentes, decisiones sobre casos diferentes. En el conjunto matched-v2 de CTGT, el análisis de Flores para FG-TIDA Theme 21 encuentra 1.638 respuestas válidas y cuatro jueces. Nuestra recomputación de las etiquetas publicadas confirma 1.400 acuerdos unánimes y κ de Fleiss = 0,722635. En las 818 respuestas de la condición sensible, GPT-5 mini asigna la etiqueta graduada a 161 casos (19,682%) y Sonnet a 162 (19,804%); coinciden en 125, con 198 en la unión y 73 señalados por uno solo. [FG1]
Estos datos dan una instancia operativa del problema de la interfaz: comparar tasas puede servir para describir frecuencias, pero no identifica qué respuestas requieren revisión. Permutar los identificadores conservando los recuentos deja intacta la tasa y puede cambiar la respuesta correcta a «¿debe revisarse este caso?». Para esa pregunta receptora hacen falta la asociación caso–evaluador–etiqueta y la definición de la categoría, no sólo el agregado. El teorema especifica exactamente qué distinción debe recuperarse; el conjunto externo muestra por qué esa distinción importa en una evaluación publicada. El acuerdo medido describe coincidencia entre jueces, sin aportar por sí mismo una referencia de corrección. [FG1]
[FG1] CTGT, lineage-eval, matched-v2, data/results/blog-v1/matched-v2-full-data.json, commit 82c5528b0edc381dc20a2dc52cd412698142fb53; datos y anotaciones CC BY 4.0, con derechos específicos de terceros descritos en data/README.md. Justin Philip Flores / Himalogic, judge-agreement, commit dfd13f1716cc4a995e95e59963d36e1d46ef1586, análisis MIT: https://github.com/Himalogic/FG-TIDA-analysis/tree/dfd13f1716cc4a995e95e59963d36e1d46ef1586/judge-agreement . Datos: https://github.com/CTGT-Inc/lineage-eval/blob/82c5528b0edc381dc20a2dc52cd412698142fb53/data/results/blog-v1/README.md .

11. Conclusión
```

**Identificación de edición — antes**

```text
Consistencia local, conservación de distinciones y recalificación de la decisión receptora — v1.2
```

**Identificación de edición — después**

```text
Consistencia local, conservación de distinciones y recalificación de la decisión receptora — v1.3
```


**Comprobado y aplicado.** La edición anterior se conserva íntegra; el cuerpo esperado coincide literalmente, y las figuras, tablas y notas anteriores se conservaron. Revisión conjunta: [fuentes, contraste y límites](REVISION_HISTORY.md#fortalecimiento-con-fuentes-fg-tida--qea-t077). Esta adición sale de la cola pendiente: ya está en la edición de lectura. Firma: AGENT-IVAN-CODEX-QEA-FGTIDA-20261206; Iván Abril Palma; QEA-T077.


## Auditoría de argumentos y fuentes — QEA-T078

**Aplicado en v1.4.** [Contraste conjunto y fuentes](REVISION_HISTORY.md#auditoría-y-contraste-adversarial-de-claims--qea-t078).

#### P1 — argumentos y contraargumentos

| Afirmación examinada | Objeción fuerte | Resolución que sostiene el resultado | Evidencia |
|---|---|---|---|
| Factorización D3-S1 y límite de indistinguibilidad | Es sólo una identidad de factorización o data processing. | La equivalencia es exacta; el objeto entregable añade la pregunta receptora y un testigo de la distinción que debe recuperar el perfil. | D3-S1/corolario; EC1; testigo de valor cero |
| Cociente operativo D3-D1 | Conservar una respuesta hoy no conserva las transiciones. | La prueba exige estabilidad por cada operación; muestra la condición necesaria y suficiente para calcular la transición en el cociente. | D3-D1 |
| Refinamiento mínimo D3-D2 | La memoria mínima podría depender de todas las palabras futuras. | El punto fijo refina la interfaz inicial y cierra las operaciones del modelo finito; la inducción cubre las palabras finitas. | D3-D2; refinamiento clásico ya atribuido |
| Radio numérico D3-N1 | Una buena media puede ocultar un extremo del intervalo. | La cota se obtiene por la mitad del rango de la respuesta en cada fibra; el punto medio alcanza el peor caso. | §3.2 y reconstrucción publicada T076 |
| Obstrucción D3-O1 | La disyunción preservado/recalificado es una tautología. | Su fuerza es el contrato de premisas y el testigo de escape, con semántica y dos instancias; no se atribuye a esa identidad la invención de toda lógica de composición. | §4, UC21 y delegación |
| Cambio de pregunta D3-C1 | Una representación suficiente debería seguir bastando. | Suficiencia es relativa a r; un nuevo r puede separar un par que el anterior no necesitaba distinguir. | D3-C1 |
| Distinción conservada D3-C2 | Guardar más no garantiza saber interpretarlo. | La respuesta exige factorización efectiva por la representación conservada; traza recibida y capacidad de lectura se mantienen como premisas. | D3-C2 |
| Recuperación D3-R1 | La consulta puede no existir o llegar tarde. | El menú es efectivo y autorizado; cubrir cada par relevante certifica suficiencia. La elegibilidad precede a la optimización. | D3-R1; receptor P3 |
| Ejemplo CTGT y fuerza externa | Tasas parecidas prueban que un juez está equivocado. | Las cifras prueban desacuerdo de conjuntos y pérdida de localización al agregar; no identifican la verdad de cada respuesta. El nuevo testigo valor cero explica el objeto distinto del RL. | FG1 recomputado; EC1 |

**Fortalecimiento incorporado — v1.4.** Defiende el objeto propio frente a abstracciones que preservan valor y añade un testigo exacto del dato que falta. Impacto: Alto. Riesgo: Bajo: adición interpretativa, comparativa y bibliográfica, sin sustituir el modelo ni los resultados. Esfuerzo: Medio: investigación, contraste de fuentes, ejemplos, revisión y validación de preservación. Prioridad: Primera. Tanda de claims y fuentes. Instrucción de Iván: fortalecer con rigor, usar citas que trabajen para el argumento, incorporar/publicar los cambios sustentados y conservar el resto. Estado: aplicado al sucesor; no queda candidato editorial de esta tanda pendiente.

Fuente antes: https://docs.google.com/document/d/1L3XDo44uPNXCOxMZpjalB0a5ucPDb-pJQtwvyEpCVuY/edit . Sucesor: https://docs.google.com/document/d/1y1sidB5-3RAnqBJ3L1DkIQTQcrl7LHIIR1rAOjTJYKg/edit . Ubicación: inserción inmediatamente antes del encabezado conservado.

**Texto antes — viejo literal completo del contexto afectado**

```text
11. Conclusión
```

**Texto después — adición y contexto conservado completos**

```text
Diferencial frente a la abstracción que preserva valor. Abel y colaboradores caracterizan cuándo una abstracción de estados y opciones conserva políticas de alto valor y cómo se compone jerárquicamente. Ese trabajo aporta una referencia constructiva para diseñar interfaces pequeñas con una garantía declarada. Aquí la garantía se refiere a la respuesta receptora concreta, que puede incluir una obligación que la función de recompensa no representa. [EC1]
Un testigo mínimo hace visible la diferencia: dos estados con una sola acción, transición a sí mismos y recompensa cero tienen valor óptimo cero. El resumen de un único valor conserva ese valor exactamente. Si la autorización de la operación es distinta en ambos estados, la respuesta permitida difiere y ese resumen no basta. D3-S1 identifica la distinción que debe incorporarse; D3-D1/D2 comprueban que siga disponible tras las operaciones. El producto es un contrato de compresión comprobable por pregunta y evolución: conserva lo necesario, demuestra cuándo falta y guía la recuperación de esa información.
[EC1] David Abel, Nathan Umbanhowar, Khimya Khetarpal, Dilip Arumugam, Doina Precup and Michael L. Littman. Value Preserving State-Action Abstractions. AISTATS 2020, PMLR108:1639–1650. https://proceedings.mlr.press/v108/abel20a.html .

11. Conclusión
```

**Identificación de edición — antes**

```text
Consistencia local, conservación de distinciones y recalificación de la decisión receptora — v1.3
```

**Identificación de edición — después**

```text
Consistencia local, conservación de distinciones y recalificación de la decisión receptora — v1.4
```

Se conserva la conversación y todas las propuestas previas en la misma VNext. La nueva adición hace explícito el diferencial, sin presentar una técnica clásica como descubrimiento propio ni convertir una hipótesis externa en un resultado adoptado.



## Tres revisiones completadas — QEA-T079 — v1.5

**Estado: APLICADO.** Continúa la única VNext de este artículo. Se preserva todo el expediente anterior. Las tres instrucciones de Iván se resuelven por separado: fuentes IMSV, auditoría de dictámenes previos y una nueva lectura adversarial. [Revisión conjunta](REVISION_HISTORY.md#tres-revisiones-integradas--qea-t079).

### Evidencias IMSV y utilidad en este artículo

Convierte Law as Code en un falsificador y una vía verificable de recuperación. La referencia y el desarrollo completos están incluidos en el texto aplicado, con origen, estado y pasajes de uso. La fuerza científica viene del argumento y su evidencia; el foro identifica una aplicación y su procedencia.

### Auditoría de las auditorías anteriores

| Dictamen de origen | Contraexamen | Resolución | Pasaje cotejado |
|---|---|---|---|
| D3-S1 / T078: factorización exacta y testigo de indistinguibilidad | ¿Un resultado de abstención se vende como imposibilidad general? | Se mantiene el conjunto de mundos y la pregunta explícitos. El par con igual o y distinto r refuta ese resumen; un decodificador correcto en cada fibra lo rehabilita. La nueva aplicación Law as Code entrega ambos objetos sin alterar el teorema. | §§3–4; nueva aplicación antes de §11 |
| D3-N1 / T076: radio exacto, no promedio | ¿La media numérica se usa como permiso de cruzar un umbral? | La prueba conserva extremos y punto medio. El ejemplo 0,01/0,04 y el umbral 0,05 distinguen error numérico de resolución del predicado. Sigue intacto y es la lectura que recibe P3. | §3.2; receptor P3 |

### Nueva pasada de argumentos y contrargumentos

| Objeción más fuerte | Prueba decisiva | Resultado defendido |
|---|---|---|
| Reglas locales correctas, aplicabilidad global distinta | Construir dos mundos con igual resumen y distinta excepción competente; conservar la diferencia o recuperar la determinación. | El par refuta suficiencia del resumen; un decodificador sobre todas las fibras o una interfaz refinada establece la recuperación. |
| Misma cantidad de bits, distinto error | Comparar las dos particiones y sus extremos numéricos de §3.2. | El radio exacto distingue qué resumen satisface la tolerancia; el tamaño del mensaje no decide la prueba. |

### Incorporación quirúrgica

**Impacto esperado:** Alto. **Riesgo:** Bajo. **Esfuerzo:** Medio. **Prioridad:** Primera. **Tanda:** QEA-T079. **Estado:** aplicado en v1.5. Beneficio: Convierte Law as Code en un falsificador y una vía verificable de recuperación. Riesgo material: atribuir a un foro una validación que corresponde al argumento, o confundir versiones/medidas; se conserva el estado de cada fuente y se revalida el texto junto con sus receptores. El coste incluye releer fuentes, comprobar el retorno de enlaces, preservar y revisar las siete ediciones. Decisión: Iván autorizó fortalecer, incorporar y publicar; no se activan experimentos ni se envían contribuciones institucionales.

**Ubicación:** inmediatamente antes del encabezado literal siguiente en la edición de origen v1.4.

**Texto antes — completo del contexto afectado**

```text
11. Conclusión
```

**Texto después — completo, aplicado**

```text
Aplicación: una regla computable y una decisión justificable

El caso remitido por el autor a la consulta OECD Law as Code el 17 de septiembre de 2026 hace operativa la pregunta de este artículo: un agente combina reglas de distintas autoridades o versiones mientras una excepción de aplicabilidad sigue abierta. Dos situaciones pueden producir el mismo resultado local y exigir distinta respuesta a la pregunta receptora. D3-S1 entrega la prueba decisiva: mostrar ese par o construir un decodificador que responda correctamente en toda la fibra. Una resolución competente que establece una nueva condición produce otro estado, con su autor, alcance y fecha; D3-C1 y el cociente operativo permiten comprobar qué distinciones y transiciones debe conservar la interfaz. La aportación convierte un problema de aplicabilidad normativa en un objeto verificable: pregunta, mundos admitidos, distinción necesaria y vía cualificada para recuperarla. La comunicación a la OCDE documenta el origen de la aplicación; el argumento matemático y su certificado sostienen la conclusión.
[IM1] Abril Palma, I. OECD Law as Code — when rule applicability depends on unresolved context, contribución técnica remitida el 17 septiembre 2026. Contexto técnico público: https://github.com/FG-TIDA/themes/issues/13#issuecomment-5585387513 .

11. Conclusión
```

**Identificación de edición — antes**

```text
Consistencia local, conservación de distinciones y recalificación de la decisión receptora — v1.4
```

**Identificación de edición — después**

```text
Consistencia local, conservación de distinciones y recalificación de la decisión receptora — v1.5
```

Recepción cruzada: P1 conserva la pregunta; P2 el testigo de ruta; P3 la consulta y certificado; P4 la vigencia; R1 el coste y la transición; R2 la contribución cualificada; R3 el aviso y la respuesta. Las siete VNext registran sus dos lados; ningún receptor hereda una garantía distinta por enlazar el resultado.

Firma: AGENT-IVAN-CODEX-QEA-THREE-REVIEWS-20261206; Iván Abril Palma; QEA-T079; SYNC-20261206-QEA-THREE-REVIEWS. Dos lecturas seriales del mismo agente; no se cuentan como nuevos revisores independientes.


## Investigación de ResearchGate — QEA-T080

**Estado vigente: incorporado y publicado en v1.6, QEA-T081.** Los 1 pares de esta lectura están cerrados. Su texto antes/aplicado completo queda en el [registro de incorporación](REVISION_HISTORY.md#incorporación-de-las-propuestas-de-researchgate--qea-t081); se retira de esta cola activa. La lectura y las decisiones por fuente se conservan debajo.


Los pares de esta lectura se incorporaron en v1.6; véase el cierre y el historial de aplicación.

**Lectura y relación:** P2 conserva quién afirma qué y para qué uso; P1 establece si el registro recibido conserva la distinción de r. Conservar dos informes puede reparar procedencia sin resolver todavía el mundo. P3 transforma la distinción pendiente en adquisición o ventana suficiente. Comentarios de recepción registrados en P2_VNext y P3_VNext.

**Fuentes contrastadas y juicio específico**

- [The Given Universe — Field Notes](https://www.researchgate.net/publication/407044212_the_given_universe_field_notes_previewpdf): Reutilizar C1 como ejemplo de procedencia que evita una contradicción fabricada y conservar el conflicto verdadero cuando ambas condiciones sí son obligaciones simultáneas. F1/F2 preservan hipótesis históricas sin volverlas premisas de los artículos.
- [The Limits of AI Oversight](https://www.researchgate.net/publication/407045198_Enterprise_AI_relies_on_guardrails_audits_and_human_review_to_govern_statistical_systems_This_paper_argues_that_oversight_has_a_structural_floor_guardrails_act_on_formalized_records_not_the_world_and_): La acumulación depende de demanda, capacidad y retroacción; no se convierte en deuda inevitable por añadir un guardrail. El artículo R2 ya publica la condición exacta del modelo. No multiplicar disclaimers; usar esas condiciones en la explicación.
- [The Given Universe — The formalization event](https://www.researchgate.net/publication/407045450_Every_formal_system_begins_after_an_event_it_cannot_perform_on_itself_the_world_becoming_its_own_elements_This_paper_isolates_that_formalization_event_and_defines_the_given_universe_as_forgetting_it_A): Usar el núcleo de factorización. §8 retira expresamente varias pretensiones universales anteriores: ese control de versión evita devolver errores a los artículos al reutilizar fuentes históricas.
- [The Given Universe — A Dialogue](https://www.researchgate.net/publication/407048435_The_Given_Universe_dialoguepdf): Reutilizar la estructura explicativa, no insertar el diálogo completo ni presentarlo como prueba adicional. Los dos estados, el fallo y la reparación bastan para el párrafo de P1.
- [The Projection Mechanism](https://www.researchgate.net/publication/393802750_The_Projection_Mechanism_How_Practical_Incompleteness_Infiltrates_Formal_Systems): Usar la pregunta de admisión y una factorización demostrable. No reimportar que Separation presuponga decidibilidad ni el colapso universal del primer validador: Given Universe §8 los retira. La copia de 38 páginas dentro de RG15 pertenece a esta línea, no es otro resultado.
- [Practical Incompleteness](https://www.researchgate.net/publication/393799525_Practical_Incompleteness_A_Set-Theoretic_Framework_for_Concrete_Decision_Procedures): §5.3 interpreta no trivial como no decidir todos los inputs: bajo esa premisa el dominio propio es una conclusión condicional inmediata. No generalizar a toda máquina no constante; decidir la paridad de la longitud es total. Esta lectura evita criticar al autor por una definición que sí explica y evita promoverla a teorema universal.

[Inventario y revisión de las 22 entradas y 27 enlaces PDF](REVISION_HISTORY.md#investigación-de-researchgate--reutilización-concreta-para-los-siete-artículos). Los números cuentan registros y versiones, no auditorías independientes. Las fuentes y sus límites se explican con nombre, pasaje y receptor.

### Comprobación y atribución de esta revisión

Antes literal y localización comprobados contra la fuente nativa vigente de T079, que coincide íntegra con el cuerpo verificado de la publicación d60c012f534b93bb11cdd89c157d56dc8ca03bfb. La incorporación conserva el pasaje anterior completo y todas las fuentes, ecuaciones, resultados, figuras, notas y programas existentes; sólo añade los bloques aprobados y los identificadores de edición. Se conserva el predecesor exacto de esta VNext en el commit anterior; la nueva sección se añade al final.

Revisión serial de AGENT-IVAN-CODEX-QEA-RESEARCHGATE-20261206, QEA-T080; no nueva auditoría de otro agente. Autor y responsable: Iván Abril Palma. SYNC-20261206-QEA-RESEARCHGATE.


Edición incorporada: [v1.6](https://docs.google.com/document/d/1kTi4OdR0Xj84UJ0FBHZhYM2zIJp-U6J9jUfHMi9rDsk/edit). Predecesor íntegro: [v1.5](https://docs.google.com/document/d/1mkGnDjo34cwIZF4_1UCBmrb7uYdic3-zZJfK2jRbT1E/edit). Autorización de Iván: «publica todo lo pendiente». Aplicación y cotejo: AGENT-IVAN-CODEX-QEA-RG-PUBLISH-20261206, QEA-T081, SYNC-20261206-QEA-RG-PUBLISH. No queda ningún par T080 pendiente en esta VNext.


## Mensaje central y diferencial al comienzo — QEA-T082

**Revisión del propósito:** Se contrastaron D3-S1, D3-D1/D2, D3-N1 y la conclusión. El foco es suficiencia de la interfaz para la respuesta, no el tamaño del resumen. P3 adquiere información y P4 conserva el certificado: sus productos se distinguen del criterio de P1.

El bloque de apertura entrega tres elementos al lector: tesis, aportación específica e idea que debe retener. Conserva el idioma del artículo y se sitúa después de título/autoría, antes del resumen o de las notas editoriales iniciales. La adición no modifica pruebas, resultados ni el resumen existente.


**Incorporación:** el bloque inicial se aplica en [v1.7](https://docs.google.com/document/d/1C_C1EeVyWuU14DsAGhWrz4qq4lTXbuvhWh08KE41eY4/edit). Su texto antes/aplicado completo queda en el [historial de incorporación](REVISION_HISTORY.md#aperturas-y-mapa-de-lectura-incorporados--qea-t082). El par MSG-P1-01 sale de esta cola activa; se conserva la revisión del propósito y el predecesor íntegro [v1.6](https://docs.google.com/document/d/1kTi4OdR0Xj84UJ0FBHZhYM2zIJp-U6J9jUfHMi9rDsk/edit).

AGENT-IVAN-CODEX-QEA-ARTICLE-MESSAGE-20261206. QEA-T082. Iván Abril Palma. SYNC-20261206-QEA-ARTICLE-MESSAGE.

Estado vigente: aplicado, cotejado y publicado. La intervención consta únicamente del bloque de apertura y del identificador de edición; no cambia el resumen ni las secciones previas. No queda un par de esta tanda pendiente.


## Edición de fluidez y comprensión incorporada — QEA-T083

Se explica la distinción que necesita el receptor antes de introducir fibra, testigo y conservación; se separan información disponible, entrega y suficiencia. Los ejemplos de captura, cambio y aplicación normativa se leen por pasos.

Edición vigente: [v1.8](https://docs.google.com/document/d/1DqOnI0mhvGeM-G5vBcRZR_L7XNOnjUc2FTgPbIly2oE/edit). Predecesor íntegro: [v1.7](https://docs.google.com/document/d/1C_C1EeVyWuU14DsAGhWrz4qq4lTXbuvhWh08KE41eY4/edit). Los 23 pasajes de lectura, el identificador de edición y los ajustes de formato quedan aplicados. Los textos antes/después completos y el formato antes/después se conservan en el [historial de incorporación](REVISION_HISTORY.md#edición-de-fluidez-y-comprensión-incorporada--qea-t083).

Prioridad Primera; impacto Alto en comprensión; riesgo Bajo, revisado contra las condiciones, cifras y atribuciones; esfuerzo Alto por lectura y verificación de las ediciones completas. Se mantienen los resultados y la fuerza del argumento. No queda un par de esta tanda en la cola pendiente.

AGENT-IVAN-CODEX-QEA-READABILITY-20261206. QEA-T083. Iván Abril Palma. SYNC-20261206-QEA-READABILITY. Planes preparados en 07b84358bd9b7ae2997d482f7992ab29da5c348c y 26f3c105ad243fb60a8410d1452320035c5f714e; incorporados tras cotejo literal y visual.


## Pasada narrativa incorporada — QEA-T084

La reparación v₀→v₁ abre una pregunta visible: todo puede seguir siendo correcto localmente y faltar la distinción que permite decidir. El cierre vuelve a esa pregunta sin cambiar el criterio de suficiencia.

Edición vigente: [v1.9](https://docs.google.com/document/d/1_2vkxt5AJTw34RDwS-oqTJjf_a6E02xKu6YXSQs07tw/edit). Predecesor auténtico íntegro: [v1.8](https://docs.google.com/document/d/1DqOnI0mhvGeM-G5vBcRZR_L7XNOnjUc2FTgPbIly2oE/edit). Los ocho pasajes y el identificador de edición quedan aplicados.

**Contraste de fidelidad:** Se conserva la suficiencia relativa a la pregunta y la separación entre dato disponible,entrega y decisión. El episodio v₀→v₁ no se convierte en fallo general de toda autorización.

Los textos antes/aplicado completos y la reubicación exacta se conservan en el [historial de incorporación](REVISION_HISTORY.md#pasada-narrativa-incorporada--qea-t084). La cola activa no contiene pares pendientes de esta tanda. Prioridad Primera; impacto esperado Alto en interés y continuidad de lectura; riesgo Bajo de contenido,con cotejo completo y verificación de fuentes y objetos; esfuerzo Medio de redacción y Alto de validación/exportación. No se altera el resultado científico.

AGENT-IVAN-CODEX-QEA-NARRATIVE-20261206. QEA-T084. Iván Abril Palma. SYNC-20261206-QEA-NARRATIVE.


## Fidelidad y acabado editorial incorporados — QEA-T085

La interfaz debe conservar las distinciones que exige la decisión; el criterio exacto, la memoria estable y la precisión numérica siguen explícitos. El mensaje de apertura conserva tesis, aportación específica e idea que debe retener el lector.

Edición vigente: [v1.10](https://docs.google.com/document/d/1_8hyBR-eedhns1CoL1jWGt4tRhM-q7TdjZr191rtN7c/edit). Predecesor íntegro: [v1.9](https://docs.google.com/document/d/1_2vkxt5AJTw34RDwS-oqTJjf_a6E02xKu6YXSQs07tw/edit), conservado en old. Se han aplicado los 2 pares de texto de este documento, su jerarquía editorial y el pie de identificación. Los pares completos y el formato antes/después están en el [historial acumulativo](REVISION_HISTORY.md#fidelidad-y-acabado-editorial-incorporados--qea-t085). No quedan pares T085 pendientes en esta VNext.

El cuerpo coincide con las sustituciones previstas; figuras, tablas, notas, subíndices y destinos de enlace se conservan. La edición forma parte del cotejo de 176 páginas, con lectura visual de todas las páginas y apertura ampliada. Prioridad Primera; impacto Alto en claridad y presentación; riesgo Bajo de contenido y Medio de paginación, verificado; esfuerzo Alto de validación. Los preparados anteriores siguen visibles en los commits e0566cc4a208633b732bdfb174a17cad56638ddf, 5640aacb1960211bf24f13f1ec750c5a7c26485c y b8331ed89358dd82c184a8eb0ccc2db69f68049e.

AGENT-IVAN-CODEX-QEA-EDITORIAL-PREMIUM-20261206. QEA-T085. Iván Abril Palma. SYNC-20261206-QEA-PREMIUM. Revisión serial de fidelidad y edición.


## Composición premium aplicada — QEA-T087

6 de diciembre de 2026. Edición v1.11: [PDF completo](P1_Obstruction_and_Interface_Sufficiency_v1.11.pdf), [DOCX editable](P1_Obstruction_and_Interface_Sufficiency_v1.11.docx), [fuente nativa actual](https://docs.google.com/document/d/1n-Q1rByn9SzHevW8w_FW7IYmp9N0VPJo6cggM4BzigI/edit). Se conserva el [predecessor auténtico v1.10](https://docs.google.com/document/d/1_8hyBR-eedhns1CoL1jWGt4tRhM-q7TdjZr191rtN7c/edit) con su identidad original.

La tesis y la aportación existentes quedan reunidas en un recuadro de apertura. Los resultados seleccionados se distinguen con una regla lateral discreta; las tablas usan cabecera oscura, filas alternas y cabecera repetida; las figuras mantienen su relación con las leyendas. Se revisó el PDF completo y se comprobó la igualdad del cuerpo científico, tablas, figuras, notas, subíndices y destinos de enlaces. Los únicos reemplazos de texto identifican la nueva edición en la apertura y el pie.

Los pares literales y los estilos anteriores/posteriores aplicados pasan al [historial acumulativo](REVISION_HISTORY.md#premium-composition--qea-t087). Esta tanda está aplicada y verificada; no queda en la cola pendiente. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Autor/revisor de esta pasada: AGENT-IVAN-CODEX-QEA-PREMIUM-LAYOUT-20261206 (misma revisión serial, no auditor independiente). Iván Abril Palma. QEA-T087. SYNC-20261206-QEA-PREMIUM-LAYOUT.


## Ayudas visuales científicas aplicadas — QEA-T088

6 de diciembre de 2026. Edición v1.12: [PDF completo](P1_Obstruction_and_Interface_Sufficiency_v1.12.pdf), [DOCX editable](P1_Obstruction_and_Interface_Sufficiency_v1.12.docx), [fuente nativa actual](https://docs.google.com/document/d/1uo0GsIdTOs3IylSdAV7Vh_lS2xhtrOyFxA0ThwBO78k/edit). El [predecessor auténtico v1.11](https://docs.google.com/document/d/1n-Q1rByn9SzHevW8w_FW7IYmp9N0VPJo6cggM4BzigI/edit) conserva su identidad y contenido.

Seis esquemas de obstrucción, suficiencia, memoria y error. 6 figuras en 17 páginas. Los rótulos científicos originales se conservan. Se publican [maestros SVG y PNG](reproduction/visual-edition/figure-manifest.json), especificaciones y generación reproducible.

Cuerpo científico exacto respecto al predecessor salvo el identificador de edición; tablas, notas, expresiones y destinos de enlaces conservados. Se revisó visualmente el PDF completo. Google exporta las imágenes a 2048 píxeles de ancho: se comprobó su contenido tras ese remuestreo; los maestros PNG conservan 2400 píxeles y los SVG son vectoriales.

El plan literal antes/después, el inventario y su comprobación pasan al [historial acumulativo](REVISION_HISTORY.md#scientific-visual-edition--qea-t088). Tanda aplicada y verificada; no queda como propuesta pendiente. Las demás auditorías y propuestas permanecen. Autor/revisor: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206, revisión serial del mismo agente. Iván Abril Palma. QEA-T088. SYNC-20261206-QEA-SCIENTIFIC-VISUALS.


## Calidad de lectura y ejemplos ejecutables aplicados — QEA-T090

6 de diciembre de 2026. **Aplicado y verificado en v1.13.** [PDF completo](P1_Obstruction_and_Interface_Sufficiency_v1.13.pdf) · [DOCX editable](P1_Obstruction_and_Interface_Sufficiency_v1.13.docx) · [fuente nativa actual](https://docs.google.com/document/d/1HEhF4oYja7hle9dGk6cFBrCVolw1aT_Hwiek6U8_RRQ/edit?usp=drivesdk). Se conserva el [predecessor auténtico v1.12](https://docs.google.com/document/d/1uo0GsIdTOs3IylSdAV7Vh_lS2xhtrOyFxA0ThwBO78k/edit) íntegro y con su identidad original.

Aclara las tres condiciones de recalificación y demuestra con un par separador qué distinción debe conservar la interfaz.

Revisión completa de 18 páginas y 6 figuras. El código incluido en el artículo se extrajo del DOCX y se ejecutó de nuevo; coincide literalmente con su [programa publicado](reproduction/reader-lab/p1.py) y reproduce el resultado esperado. El bloque completo queda en una sola página. Tablas, notas, fórmulas, subíndices y destinos de enlaces previos conservados; el cuerpo coincide exactamente con los reemplazos y adiciones documentados. Se revisó visualmente la paginación final y se corrigieron los detalles de tamaño o flujo indicados en el plan.

Los pares completos de texto, código y formato aplicados están en el [historial acumulativo](REVISION_HISTORY.md#reader-quality-and-executable-examples--qea-t090); los resultados comunes y las comprobaciones están en el [informe reproducible](reproduction/reader-lab/execution_report.json). Las propuestas de esta tanda han salido de la cola pendiente: no queda una aplicación T090 por realizar. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Prioridad Primera; impacto Alto en comprensión y reproducibilidad; riesgo Bajo de contenido y Medio de paginación, comprobado; esfuerzo Alto de validación.

Iván Abril Palma. AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206. Revisión serial del mismo agente. QEA-T090. SYNC-20261206-QEA-FIGURE-READABILITY.


## Acabado de producción editorial — QEA-T091 — preparado

6 de diciembre de 2026. Edición v1.13; fuente actual [documento nativo](https://docs.google.com/document/d/1HEhF4oYja7hle9dGk6cFBrCVolw1aT_Hwiek6U8_RRQ/edit), revisión AIABs5-Bh6vWB6jxzMGEgEaA9GWzsF9--dmAsqE1xOmtmcII62uHwxwReVYop2VqdumIcNFdhEylW5oBcMCfy40XY-VqdpeqivWJMX88o9U. Instrucción de Iván: acabado hiper premium, legible y profesional. Cambios sólo de presentación; la edición y todos los cuerpos científicos conservan su texto. Prioridad Primera; impacto Alto en orientación y lectura; riesgo Bajo de contenido y Medio de composición, con comprobación PDF/DOCX; esfuerzo Medio de validación. Publicación e incorporación autorizadas. El commit 32a5052f1c0929db519ae3e7520f40624cbfd130 preserva exactamente los PDF/DOCX y esta VNext anteriores. Se trabaja en las mismas identidades y nombres, sin nuevas versiones ni copias de artículos.

### Cabecera breve

**Antes:** no hay cabecera predeterminada. El cuerpo y el pie existentes no se sustituyen.

**Después — texto completo añadido a la cabecera:**

```text
Artículo 1: Suficiencia de interfaces
```

Formato: 8,5 pt, color gris azulado, una regla inferior fina. Margen de cabecera 24 pt; márgenes de cuerpo intactos. Es orientación de lectura, sin marca de revista o credencial añadida.

### Código: mismo texto, nueva presentación

**Texto antes — completo**

```python
"""Interface sufficiency: return a decoder or a separating pair."""
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

worlds = list(product((0, 1), repeat=2))
answer = lambda world: world[1]

def certify(observe):
    seen = {}
    for world in worlds:
        value, key = answer(world), observe(world)
        if key in seen and seen[key][0] != value:
            return {"sufficient": False,
                    "witness": [seen[key][1], world]}
        seen[key] = (value, world)
    return {"sufficient": True, "decoder":
            [[key, value] for key, (value, _) in seen.items()]}

coarse = certify(lambda world: world[0])
refined = certify(lambda world: world)
assert not coarse["sufficient"] and refined["sufficient"]
print(json.dumps({"coarse": coarse, "refined": refined}))
```

**Texto después — completo, idéntico**

```python
"""Interface sufficiency: return a decoder or a separating pair."""
from itertools import product
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

worlds = list(product((0, 1), repeat=2))
answer = lambda world: world[1]

def certify(observe):
    seen = {}
    for world in worlds:
        value, key = answer(world), observe(world)
        if key in seen and seen[key][0] != value:
            return {"sufficient": False,
                    "witness": [seen[key][1], world]}
        seen[key] = (value, world)
    return {"sufficient": True, "decoder":
            [[key, value] for key, (value, _) in seen.items()]}

coarse = certify(lambda world: world[0])
refined = certify(lambda world: world)
assert not coarse["sufficient"] and refined["sufficient"]
print(json.dumps({"coarse": coarse, "refined": refined}))
```

Formato posterior: fondo claro, regla lateral de 1,5 pt y colores discretos para palabras reservadas, cadenas, comentarios y números; Consolas 9 pt, espacios e interlineado actuales intactos. Los rangos se calculan con el tokenizador de Python y posiciones UTF-16.

### Referencias y notas: sangría de continuidad

Se alinean las continuaciones de 25 párrafos bibliográficos manuales y 0 párrafos de notas; las listas nativas ya sangradas mantienen su formato. Autores, títulos, años, DOI, vínculos y números permanecen literalmente iguales.

**Antes y después completos de cada pasaje y formato (el campo text es idéntico en ambos):**

```json
{
  "header": {
    "before": null,
    "after": "Artículo 1: Suficiencia de interfaces",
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
      "start": 43378,
      "end": 43466,
      "text": "[1] 00M, A/B/C/D Semantics and Mathematical Plausibility, v0.8, §§1/4/6. Texto completo\n",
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
      "start": 43466,
      "end": 43543,
      "text": "[2] SA-MATH-VALUE-01, v0.3, SA-V1–SA-V7, especialmente §§3–7. Texto completo\n",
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
      "start": 43543,
      "end": 43596,
      "text": "[3] SA-MATH-OP-01, v0.1, SA-O2/O4/O5. Texto completo\n",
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
      "start": 43596,
      "end": 43728,
      "text": "[4] Mathematical Utility of Metasyntactic Operations, contenido v0.5 en nombre estable v0.1, §§8–12; SA-U5/U6/U8/U9. Texto completo\n",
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
      "start": 43728,
      "end": 43786,
      "text": "[5] Principio R2 reparada/freeze/R3, v0.2. Texto completo\n",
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
      "start": 43786,
      "end": 43869,
      "text": "[6] Campaña 00K y A16/A22/A23, con sus notas actuales de auditoría. Texto completo\n",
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
      "start": 43869,
      "end": 43901,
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
      "start": 43917,
      "end": 43949,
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
      "start": 43949,
      "end": 44040,
      "text": "[7] EAQ01, Ecosystem Awareness y cuántica: recalificación adaptativa, v0.1. Texto completo\n",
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
      "start": 44040,
      "end": 44166,
      "text": "[8] Abramsky y Brandenburger (2011), The Sheaf-Theoretic Structure of Non-Locality and Contextuality, §§2–3/6. Texto completo\n",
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
      "start": 44166,
      "end": 44252,
      "text": "[9] Field Note: About Cats, Boxes and Enterprise Management Decisions. Texto completo\n",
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
      "start": 44252,
      "end": 44366,
      "text": "[10] Field Note: What Goes Unpriced Is Paid in Human Intelligence, actualización 3 noviembre 2026. Texto completo\n",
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
      "start": 44366,
      "end": 44515,
      "text": "[11] QAVA, Hilbert-Space Foundations and Quantum-Assisted Certification of Cascading Risk in Agentic AI, discussion draft, 2 páginas. Texto completo\n",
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
      "start": 44722,
      "end": 44754,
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
      "start": 44754,
      "end": 44786,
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
      "start": 44786,
      "end": 44844,
      "text": "[12] SA-MATH-METAEX-01, v0.1, SA-E3/E5/E6. Texto completo\n",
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
      "start": 44844,
      "end": 44931,
      "text": "[13] Artículo 3, v0.5, selección de consultas y QUBO/Ising verificable. Texto completo\n",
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
      "start": 44931,
      "end": 45025,
      "text": "[14] Artículo 4 v0.4, contrato operativo y pruebas de recalificación cuántica. Texto completo\n",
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
      "start": 45025,
      "end": 45136,
      "text": "[15] 01K-A03, Human contribution, statistical search and the B–C frontier, v0.1, §§3–4. Fuente: Texto completo\n",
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
      "start": 45136,
      "end": 45221,
      "text": "[16] 00L-A14, correcciones tras auditoría transversal, §§1–3. Fuente: Texto completo\n",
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
      "start": 45221,
      "end": 45311,
      "text": "[17] 00K-A23, revisión de suficiencia y fidelidad de proyecciones. Fuente: Texto completo\n",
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
      "start": 45311,
      "end": 45531,
      "text": "[18] Tegrity.AI. Formal core: dynamic sufficiency, §2–3, PR60, y Cuatro mecanismos para aumentar el poder explicativo y reutilizable del corpus, DG1, PR58. Borradores abiertos en los cortes fijados. Fuentes: PR60 y DG1.\n",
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
      "start": 45531,
      "end": 45740,
      "text": "[19] Dean, T., y Givan, R. (1997). Model Minimization in Markov Decision Processes. AAAI-97, 106–111. Vecino metodológico para particiones estables; aquí se usa el modelo determinista declarado. Texto fuente.\n",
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
      "start": 45740,
      "end": 45909,
      "text": "[20] Reconstrucción exacta de las ampliaciones del corpus a artículos, QEA-T074: refinamiento, palabras testigo y tres desarrollos complementarios. Código y resultados.\n",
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
      "start": 45909,
      "end": 46238,
      "text": "[21] Reconstrucción exacta de la segunda pasada Tegrity/corpus, QEA-T076: radio numérico, diversidad de fuentes, vida útil y carga realimentada. Código y resultados: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/second-pass/verify_second_pass.py\n",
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
      "start": 39565,
      "end": 39633,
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
      "start": 39633,
      "end": 39663,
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
      "start": 39663,
      "end": 39675,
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
      "start": 39675,
      "end": 39676,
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
      "start": 39676,
      "end": 39694,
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
      "start": 39694,
      "end": 39761,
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
      "start": 39761,
      "end": 39762,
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
      "start": 39762,
      "end": 39803,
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
      "start": 39803,
      "end": 39835,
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
      "start": 39835,
      "end": 39836,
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
      "start": 39836,
      "end": 39858,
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
      "start": 39858,
      "end": 39872,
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
      "start": 39872,
      "end": 39897,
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
      "start": 39897,
      "end": 39948,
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
      "start": 39948,
      "end": 39998,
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
      "start": 39998,
      "end": 40039,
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
      "start": 40039,
      "end": 40093,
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
      "start": 40093,
      "end": 40128,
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
      "start": 40128,
      "end": 40171,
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
      "start": 40171,
      "end": 40235,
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
      "start": 40235,
      "end": 40236,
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
      "start": 40236,
      "end": 40277,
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
      "start": 40277,
      "end": 40316,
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
      "start": 40316,
      "end": 40374,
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
      "start": 40374,
      "end": 40432,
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
      "start": 39565,
      "end": 39633,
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
      "start": 39633,
      "end": 39663,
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
      "start": 39663,
      "end": 39675,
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
      "start": 39675,
      "end": 39676,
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
      "start": 39676,
      "end": 39694,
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
      "start": 39694,
      "end": 39761,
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
      "start": 39761,
      "end": 39762,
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
      "start": 39762,
      "end": 39803,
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
      "start": 39803,
      "end": 39835,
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
      "start": 39835,
      "end": 39836,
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
      "start": 39836,
      "end": 39858,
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
      "start": 39858,
      "end": 39872,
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
      "start": 39872,
      "end": 39897,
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
      "start": 39897,
      "end": 39948,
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
      "start": 39948,
      "end": 39998,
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
      "start": 39998,
      "end": 40039,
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
      "start": 40039,
      "end": 40093,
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
      "start": 40093,
      "end": 40128,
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
      "start": 40128,
      "end": 40171,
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
      "start": 40171,
      "end": 40235,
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
      "start": 40235,
      "end": 40236,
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
      "start": 40236,
      "end": 40277,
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
      "start": 40277,
      "end": 40316,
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
      "start": 40316,
      "end": 40374,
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
      "start": 40374,
      "end": 40432,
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
      "start": 220,
      "end": 221,
      "kind": "number"
    },
    {
      "start": 223,
      "end": 224,
      "kind": "number"
    },
    {
      "start": 234,
      "end": 235,
      "kind": "number"
    },
    {
      "start": 247,
      "end": 253,
      "kind": "keyword"
    },
    {
      "start": 267,
      "end": 268,
      "kind": "number"
    },
    {
      "start": 271,
      "end": 274,
      "kind": "keyword"
    },
    {
      "start": 311,
      "end": 314,
      "kind": "keyword"
    },
    {
      "start": 321,
      "end": 323,
      "kind": "keyword"
    },
    {
      "start": 391,
      "end": 393,
      "kind": "keyword"
    },
    {
      "start": 398,
      "end": 400,
      "kind": "keyword"
    },
    {
      "start": 406,
      "end": 409,
      "kind": "keyword"
    },
    {
      "start": 420,
      "end": 421,
      "kind": "number"
    },
    {
      "start": 445,
      "end": 451,
      "kind": "keyword"
    },
    {
      "start": 453,
      "end": 465,
      "kind": "string"
    },
    {
      "start": 467,
      "end": 472,
      "kind": "keyword"
    },
    {
      "start": 494,
      "end": 503,
      "kind": "string"
    },
    {
      "start": 516,
      "end": 517,
      "kind": "number"
    },
    {
      "start": 567,
      "end": 573,
      "kind": "keyword"
    },
    {
      "start": 575,
      "end": 587,
      "kind": "string"
    },
    {
      "start": 589,
      "end": 593,
      "kind": "keyword"
    },
    {
      "start": 595,
      "end": 604,
      "kind": "string"
    },
    {
      "start": 632,
      "end": 635,
      "kind": "keyword"
    },
    {
      "start": 652,
      "end": 654,
      "kind": "keyword"
    },
    {
      "start": 688,
      "end": 694,
      "kind": "keyword"
    },
    {
      "start": 708,
      "end": 709,
      "kind": "number"
    },
    {
      "start": 730,
      "end": 736,
      "kind": "keyword"
    },
    {
      "start": 751,
      "end": 757,
      "kind": "keyword"
    },
    {
      "start": 758,
      "end": 761,
      "kind": "keyword"
    },
    {
      "start": 769,
      "end": 781,
      "kind": "string"
    },
    {
      "start": 783,
      "end": 786,
      "kind": "keyword"
    },
    {
      "start": 795,
      "end": 807,
      "kind": "string"
    },
    {
      "start": 827,
      "end": 835,
      "kind": "string"
    },
    {
      "start": 845,
      "end": 854,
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
