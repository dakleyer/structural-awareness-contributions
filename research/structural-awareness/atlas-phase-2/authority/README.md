# Perspective Beyond · Atlas de pensamiento

[Lo que el expediente deja fuera · 18 fichas](limites.md) · [Quién sostiene el servicio · 16 fichas](continuidad.md) · [Cómo se comprueba una decisión · 13 fichas](decisiones.md) · [Del billete vendido al viaje realizado · 17 fichas](movilidad.md) · [Nueva Perspectiva, oficio y memoria · 19 fichas](voces.md) · [Cartera, integración y transferencia](portfolio.md)

G0.8 · 166 fichas desarrolladas de 278 · 1.128 relaciones. En [Buscar por tema](site/index.html#temas), las 129 entradas de nueve sitios remiten a 82 fichas desarrolladas.

[Leer las fichas y abrir fuentes](cards.md) · [Ejemplo de composición](cards.md#ea-nfc) · [Nueve recorridos](positions.txt) · [Procedencia de las contribuciones](site/evidence.json) · [Índice técnico](site/atlas.json)

Experimento G0 del 30 de diciembre de 2026. Para navegar en local, abrir **site/index.html** desde una copia completa de esta carpeta. GitHub muestra el código fuente del HTML. Se puede leer **cards.md** directamente en GitHub. El texto editorial en primera persona está en revisión. Las escenas construidas sirven para contrastar las definiciones. Las citas de terceros se comprueban en el documento o comentario enlazado.

## Pregunta de investigación

Cuando varias fuentes responden correctamente dentro de su ámbito, ¿qué conclusión admite su combinación para una pregunta distinta? El ejemplo de un envío conserva tres declaraciones sobre el lote, el ensayo y el pedido. La prueba mantiene esas declaraciones y cambia sólo el destino. Un permiso de destino ausente mantiene la respuesta incompleta. La operación de composición conserva esa carencia y la limitación del propio evaluador.

- [Determinación acotada](cards.md#ea-det) y [suficiencia para una decisión](cards.md#c25) distinguen la respuesta obtenida de las condiciones que la hacen suficiente.
- [Indeterminación residual](cards.md#ea-ri) identifica qué permanece abierto. [C112](cards.md#c112) explica cuándo puede justificarse una propiedad de ese resto.
- [Composición no fungible](cards.md#ea-nfc) conserva la procedencia y el alcance de cada posición. [C123](cards.md#c123) trata el problema diferente de ordenar alternativas con dimensiones que no pueden compensarse libremente.
- [A/B/C/D](cards.md#ea-abcd), [recalificación](cards.md#ea-req) y [distancia epistemológica](cards.md#ea-dist) explican por qué la misma relación puede recibir papeles distintos. En el enlace de G05 a EA-NFC, Tegrity examina la lista entregada y JubAp.US examina las condiciones para cotejar dos hitos.

## Linaje y compatibilidad

Base de investigación de795cadb3e876e5189956c3fc87bee747e1f5d9. Se incorpora el árbol de fichas de d02b9cf838d40190268a3d11a75762f74a52207a. Los criterios de siete jueces, el contrato de temas y las cuatro dependencias del ensayo temático en theme-profile proceden de 0a6229d1e59e8335fe52e9e7b25792efc975a47a. Se mantienen los dos validadores con sus propios ejemplos. No se modifica la baseline protegida.

Los seis archivos de input corresponden al portal y al lector de [Perspective Beyond 3d22597](https://github.com/dakleyer/perspective-beyond/tree/3d22597fbb293070aabc9f61115c1645682b82d8/docs/atlas). La proyección conserva 272 IDs, las 981 aristas originales, sus direcciones y los enlaces de procedencia. Hay 6 conceptos propuestos, 69 aristas nuevas y 76 explicaciones de arista, contando relaciones paralelas ya documentadas. De las 278 fichas, 65 incluyen desarrollo editorial y 213 conservan la síntesis anterior. Las 125 rutas iniciales mantienen sus nombres y destinos anteriores como opciones. Dos temas comienzan en el concepto más específico y se incorporan cuatro entradas. El grafo de fuentes y documentos, los posicionamientos, los códigos QR, el lector ampliado y sus enlaces siguen disponibles en el Atlas original.

Cada ficha tiene HTML, SVG y JSON. Un sitio abre una selección del grafo común y un recorrido propio. Los sitios no duplican la identidad de una ficha ni crean identidades jurídicas compartidas. [Conecta tu bot](site/entry.txt) permite consultar la edición descargada. El lector de producción sigue en su revisión anterior.

## Contrato de lectura

El papel se anota en cada ocurrencia con su posición, prefijo, dirección, capacidad, fecha, justificación y fuentes. A/B/C permiten seguir. D detiene únicamente esa rama. Una base insuficiente abre revisión. Un ciclo, un presupuesto agotado y un corte de pertinencia conservan motivos distintos. El perfil restringido de Jumps & Falls registra elegibilidad, sin asignar resultados. Las 25 ocurrencias son propuestas de ejemplo, con cero rondas independientes realizadas. Para una revisión se aplica el [protocolo de siete jueces](../SEVEN_JUDGE_ABCD_JF_REVIEW_PROFILE_v0.1.md).

El adaptador reutiliza publicAtlas, walk-v1, positioning-v1.3 y reviewAffected sin alterar su selector. Se comprueba cada tramo contra una lectura nueva del origen local, con identificador de arista, dirección y prefijo completo. Los pesos y el presupuesto siguen en manos del lector. El ensayo usa bytes UTF-8 para una prueba de integración, sin estimar consumo real de un modelo. Para medir tokens hay que proporcionar al adaptador el contador de la codificación elegida. No se asignan porcentajes temáticos por coincidencia de palabras.

El operador compose trabaja con predicados explícitos, correspondencias declaradas y tiempos en una misma escala. COVERED indica cobertura de los predicados declarados, incluso si un valor es falso. Ningún resultado autoriza acciones. Dependencias indirectas y fuentes desconocidas quedan fuera de la comprobación. La procedencia compartida conserva un solo origen. Consultar [el perfil de composición](references.json) y [las pruebas](verify.py).

## Reproducción

Desde esta carpeta con Python 3.10+, jsonschema y Node 20+ ejecutar

```sh
python build.py
python verify.py
node test-adapter.mjs
python release-test.py
node ../scripts/validate-phase2.mjs
node ../scripts/validate-language-v02.mjs
node ../scripts/validate-msca-view-v01.mjs
node ../scripts/validate-msca-cartographic-slice-v01.mjs
node ../theme-profile/scripts/test-theme-contract-v01.mjs
```

La prueba opcional con Playwright y Chromium es `python verify.py --browser`. El generador escribe la previsualización no indexable en site. El ensayo de publicación genera en release una copia separada para la ruta candidata /atlas/knowledge/, con enlaces canónicos, diez sitemaps y nueve configuraciones de menú. Se comprueban sus destinos locales. No se instala ningún menú ni se publica en los dominios. La aprobación de cada sitio, la revisión de las fichas y la comprobación HTTP corresponden al paso de integración.

## Suplemento G0.2 · DDS

[25 fichas con sus referencias](dds.md) · [Nueve contrastes del modelo A22](a22-results.json) · [Posición del emisor y del receptor](site/recepcion.json)

A/B/C/D describe la relación de un aspecto con una función bajo condiciones concretas. DDS A/B/C indica si el objeto de evaluación es la especificación, la arquitectura o la implementación ante el problema. R1/R2/R3 identifica posiciones de una comparación condicional. Un papel D cierra esa rama de lectura. El proceso puede conservar incertidumbre residual y aun así resolver una pregunta acotada. Los seis elementos semánticos del intercambio tienen una función distinta de las seis comprobaciones diagnósticas de A22.

La versión anterior de compose admitía un resultado del emisor a partir del par emisor y predicado. Ahora la proyección local exige una regla del receptor con pregunta, significado, ámbito, perfil, procedencia, capacidad, vigencia y fundamento. Sin esa regla no se obtiene cobertura. En el ejemplo, la salida A del almacén se utiliza como base B para expedición. Los componentes ausentes siguen sin declarar. La proyección booleana es deliberadamente limitada, sin resolución de referencias remotas ni inferencia automática de equivalencia.

Desde este directorio, con el árbol completo, ejecutar `python replay.py` para reproducir los 68 controles del modelo y los 18 de interfaz. Los nueve contrastes están dentro del ejemplo de interfaz. No se suman como nueve pruebas adicionales. En el modelo finito, el resultado conjunto cabe en un bit. El diagnóstico completo distingue las 64 combinaciones. Para elegir qué registro revisar se necesitan referencias de procedencia. No se ha ejecutado una campaña de validación en producción ni una evaluación independiente.

Las referencias se encuentran en [dds-refs.json](dds-refs.json). Los 25 pasos de los nueve recorridos son ejemplos editoriales situados, independientes de las suites A22.


## Seeded cartographic discovery · kernel extension

The public kernel now exposes source-grounded cartographic discovery, exact-path occurrence inspection and source-change review. Existing `walk`, `receive`, `compose`, card bodies and graph records remain intact. See [the English authoring and kernel contract](CARTOGRAPHY.md), [the executable extension](cartography.py), [the tests](test_cartography.py), and [the measured verification](cartography-verification.json).

Card authors keep developing the existing full concept pages. Add optional references to source-bound observations and seeds for specific relations/aspects; no global ABCD label or mandatory ABCD chapter is added to a card. A reader or extractor supplies exact-source typed observations; bounded traversal proposes situated qualifications and a source-reading queue. New proposals do not count as independent semantic adjudications. The seven-judge procedure remains the review path.

D terminates its exact branch, direction, relation prefix and aspect. Missing evidence remains pending. MSCA, gradients and Objective Envelopes appear only as a future integration note. Run `python -B -m unittest -q test_cartography` and `python -B verify_cartography_integration.py` from this directory. The pinned real-graph exercise retains 278 concepts, 1,128 relations and all nine existing walks.
