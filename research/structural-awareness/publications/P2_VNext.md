# P2 — VNext acumulativa

Documento propietario: [P2 v0.5](P2_From_Component_Validity_to_Decision_Validity_v0.5.pdf). Esta es la única VNext de este artículo. La fuente histórica D4 conserva su identidad; P2 es el identificador editorial de esta colección.

## Fortalecimiento desde Tegrity.AI

El control local requiere un testigo de trayectoria común para sostener un resultado conjunto. La nueva sección 3.3 prueba el criterio, construye un núcleo de conflicto mínimo por inclusión y distingue ese diagnóstico de una autorización para cambiar mandatos. El ejemplo de tres trayectorias pasa cada pareja de controles pero no la conjunción. La fuente motiva el problema; el argumento matemático y la construcción se especifican en el artículo.

Relación: [P1](P1_VNext.md) trata suficiencia de representación, no la factibilidad conjunta de los controles; [A4-S1](A4-S1_VNext.md) trata otro testigo UC21. No se convierte el ejemplo de P2 en evidencia de una campaña.

### P2-T01 — Identifica la edición fortalecida sin cambiar autoría ni fecha de origen.

Estado: **aplicado y comprobado**. Fuente anterior: P2 v0.4. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera.

Texto antes — viejo literal completo:

```text
Artículo de investigación y propuesta de estandarización. Versión 0.4. 5 de diciembre de 2026.
```

Texto después — aplicado completo:

```text
Artículo de investigación y propuesta de estandarización. Versión 0.5. 5 de diciembre de 2026.
```

Justificación: Identifica la edición fortalecida sin cambiar autoría ni fecha de origen.

### P2-T02 — Presenta la nueva aportación en el resumen.

Estado: **aplicado y comprobado**. Fuente anterior: P2 v0.4. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera.

Texto antes — viejo literal completo:

```text
La orientación cuántica exige mantener la correspondencia entre la decisión real y el modelo, certificado y artefacto de cálculo que la evalúa. El artículo desarrolla ocho diferenciales acumulativos, diez requisitos de interoperabilidad y cinco familias de prueba, con preparación prospectiva, coste completo y conservación de garantías aplicables. [1–8]
```

Texto después — aplicado completo:

```text
La orientación cuántica exige mantener la correspondencia entre la decisión real y el modelo, certificado y artefacto de cálculo que la evalúa. El artículo desarrolla ocho diferenciales acumulativos, diez requisitos de interoperabilidad y cinco familias de prueba, con preparación prospectiva, coste completo y conservación de garantías aplicables. [1–8] Un certificado de testigo conjunto y de conflicto mínimo convierte la compatibilidad entre controles en un diagnóstico reproducible.
```

Justificación: Presenta la nueva aportación en el resumen.

### P2-T03 — Añade compatibilidad conjunta, prueba, certificado de conflicto y ejemplo sin sustituir el programa previo.

Estado: **aplicado y comprobado**. Fuente anterior: P2 v0.4. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera.

Texto antes — viejo literal completo:

```text
4. Posición dentro de FG-TIDA: fuentes, receptor y acción
```

Texto después — aplicado completo:

```text
3.3. Un testigo conjunto y un núcleo de conflicto verificable
La posición receptora también puede identificar por qué varias exigencias defendibles por separado no permiten cumplir juntas el resultado. Informational Friction denomina insolvencia por cumplimiento al caso en que el camino declarado ya no produce el resultado requerido; su variable relevante es la densidad de controles sin integración. La siguiente construcción convierte esa idea en una prueba finita y en un producto de diagnóstico. [44]
Fíjense una versión, operación y horizonte comunes. Sea Π un conjunto finito de trayectorias admitidas por el modelo; G⊆Π, no vacío, las que cumplen el resultado aguas arriba y sus condiciones materiales; y C₁,…,Cₘ⊆Π las trayectorias que satisfacen cada control obligatorio. Un testigo conjunto es una trayectoria de G∩C₁∩···∩Cₘ. El conjunto G se establece antes de la comparación: una salida con daño material no pasa a ser aceptable porque mantenga la producción.
Proposición — compatibilidad local y conflicto mínimo. Que cada G∩Cᵢ sea no vacío, incluso que lo sea cada intersección por pares, no implica que exista un testigo conjunto. Si la intersección total es vacía, existe un subconjunto K de controles que sigue siendo incompatible y para el que retirar cualquiera de sus miembros deja una trayectoria aceptable. Se obtiene con una pasada: partir de todos los controles y retirar uno sólo cuando los restantes siguen sin testigo. Son como máximo m+1 comprobaciones de factibilidad, incluida la inicial.
Prueba. La retirada conserva la intersección vacía y termina porque el conjunto es finito. Si un control se retuvo al examinarlo, quitarlo en aquel momento producía un testigo. Las retiradas posteriores sólo amplían ese conjunto de trayectorias, de modo que aquel testigo sigue sirviendo al finalizar. Por tanto, todos los controles retenidos son necesarios para ese conflicto. El resultado es mínimo por inclusión; otro conflicto puede contener menos controles. ∎
El certificado entrega K, el alcance/versiones y dos clases de evidencia: para cada trayectoria de G, un control de K que la excluye; y para cada i∈K, una trayectoria que cumple todos los demás controles de K. La primera parte comprueba la incompatibilidad; la segunda permite verificar que ningún miembro sobra. Si G ya era vacío, el diagnóstico corresponde a la especificación o capacidad base, antes de atribuir el problema a los controles.
Ejemplo construido. Hay tres rutas aceptables a, b y c. El control de plazo admite {a,b}; el de canal admite {b,c}; el de ubicación admite {a,c}. Cada par conserva respectivamente b, a o c; los tres juntos no conservan ninguna ruta. Tres certificados locales correctos, sustentados por trayectorias diferentes, no forman un certificado de entrega conjunta. Los nombres de los controles ilustran restricciones de un perfil concreto, no exigencias universales de un estándar.
La posición receptora adjunta este conflicto a las mismas versiones y pregunta que cualifica. La autoridad responsable puede entonces coordinar plazos, habilitar una ruta conforme o revisar la especificación mediante su procedimiento competente. Cada alternativa vuelve a comprobarse contra el resultado y los controles vigentes. El valor arquitectónico es localizar la incompatibilidad y su ámbito de reparación, en vez de añadir otra aprobación que tampoco produce una trayectoria.
La reconstrucción compara el procedimiento con la enumeración independiente de todos los subconjuntos de controles en 69.904 modelos; 54.240 carecen de testigo conjunto. El ejemplo de tres rutas conserva todos los pases por pares y falla sólo en la conjunción. Son construcciones finitas reproducibles del contrato descrito. [45]

4. Posición dentro de FG-TIDA: fuentes, receptor y acción
```

Justificación: Añade compatibilidad conjunta, prueba, certificado de conflicto y ejemplo sin sustituir el programa previo.

### P2-T04 — Integra el diagnóstico en la conclusión.

Estado: **aplicado y comprobado**. Fuente anterior: P2 v0.4. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera.

Texto antes — viejo literal completo:

```text
El diferencial de Ecosystem Awareness se sitúa donde resultados producidos bajo contratos independientes pasan a constituir el fundamento de una decisión receptora. Su producto es una cualificación de ese uso conjunto y una ruta de recualificación cuando cambian dependencias, pregunta, representación o capacidad. Las fuentes próximas ya reconocen varias piezas y algunas interfaces de esa responsabilidad; hacerlas interoperables, completas para un perfil y verificables es el trabajo que este artículo propone.
```

Texto después — aplicado completo:

```text
El diferencial de Ecosystem Awareness se sitúa donde resultados producidos bajo contratos independientes pasan a constituir el fundamento de una decisión receptora. Su producto es una cualificación de ese uso conjunto y una ruta de recualificación cuando cambian dependencias, pregunta, representación o capacidad. Las fuentes próximas ya reconocen varias piezas y algunas interfaces de esa responsabilidad; hacerlas interoperables, completas para un perfil y verificables es el trabajo que este artículo propone. El testigo conjunto añade una comprobación concreta: cuando no existe, el receptor entrega un núcleo de conflicto con evidencia verificable para coordinar la reparación.
```

Justificación: Integra el diagnóstico en la conclusión.

### P2-T05 — Atribuye el mecanismo y enlaza su reconstrucción reproducible.

Estado: **aplicado y comprobado**. Fuente anterior: P2 v0.4. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera.

Texto antes — viejo literal completo:

```text
Anexo B. Control de versión y procedencia
```

Texto después — aplicado completo:

```text
[44] Abril Palma, I. Why Selection Cannot See It, Informational Friction, §§2–4; y The Map and the Flow. Textos de autor retenidos; el primer trabajo sitúa la insolvencia por cumplimiento y la densidad de controles sin integración. La prueba finita y el certificado de §3.3 se desarrollan en esta edición.
[45] Reconstrucción exacta de tres aportaciones de Tegrity.AI a los artículos, QEA-T075. Programa y resultados: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/tegrity-articles/verify_additions.py

Anexo B. Control de versión y procedencia
```

Justificación: Atribuye el mecanismo y enlaza su reconstrucción reproducible.

### P2-T06 — Conserva la firma histórica y añade la procedencia de la incorporación.

Estado: **aplicado y comprobado**. Precisión sobre el nuevo pasaje, anterior a esta publicación; se conserva el par anterior. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera.

Texto antes — viejo literal completo:

```text
Versión 0.4. Contribution ID QEA-C-INTEGRATE-D4-04. QEA-T065, relación QEA-T047 / QEA-T048 y madre QEA-T015. AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205; responsable Iván Abril Palma; UTC 2026-12-05T19:49:52.387Z; SYNC-20261205-QEA-INTEGRATION-FIVE. Edición de trabajo en Inputs; integración documental y revisión matemática/visual de autor asistida. Las figuras numéricas usan las instancias exactas declaradas. Revisión conjunta y autoría final por acordar.
```

Texto después — aplicado completo:

```text
Versión 0.4. Contribution ID QEA-C-INTEGRATE-D4-04. QEA-T065, relación QEA-T047 / QEA-T048 y madre QEA-T015. AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205; responsable Iván Abril Palma; UTC 2026-12-05T19:49:52.387Z; SYNC-20261205-QEA-INTEGRATION-FIVE. Edición de trabajo en Inputs; integración documental y revisión matemática/visual de autor asistida. Las figuras numéricas usan las instancias exactas declaradas. Revisión conjunta y autoría final por acordar.
Edición actual 0.5: P2 / fuente D4. QEA-C-TEGRITY-P2-05; QEA-T075; AGENT-IVAN-CODEX-QEA-TEGRITY-20261206; responsable Iván Abril Palma. Predecesor directo v0.4: https://docs.google.com/document/d/1SPhu9Uneq57UtxYnQPHk_-PnMZ19z-XDr6gM9JIdikc/edit . §3.3 incorpora el testigo y núcleo de conflicto; todo el historial anterior se conserva.
```

Justificación: Conserva la firma histórica y añade la procedencia de la incorporación.

## Comprobación de incorporación

Los 18 pares de cuerpo de esta tanda están aplicados: seis en P2, seis en R1 y seis en R3, incluida la precisión final del ejemplo de muestreo. Dos notas nativas de fuente se añadieron; las seis notas anteriores de R1 y las trece de R3 se conservan. Los tres cuerpos nativos coinciden literalmente con sus predecesores más los pares registrados. Se preservaron los bytes de las trece figuras y el contenido de las siete tablas. Las 74 páginas exportadas fueron revisadas visualmente. El verificador y su salida exacta se publican en [reproducción](reproduction/REPRODUCTION.md#tegrity-articles--three-proved-additions). Las ediciones anteriores conservan sus rutas y sus identidades de Drive. Ningún cambio editorial listo de esta tanda queda pendiente.

Firma: AGENT-IVAN-CODEX-QEA-TEGRITY-20261206 · QEA-T075 · Iván Abril Palma.


## Recepción de la segunda pasada Tegrity/corpus

R2 v0.4 §9.5 calcula el trabajo total que una coordinación declarada genera antes de ofrecer capacidad. En su ejemplo, 0,6 horas directas por tipo se convierten en 1,2 y exceden una hora disponible; la alternativa con menor feedback necesita 0,75. La trayectoria común de P2 §3.3 sigue requiriendo sus propios controles y resultado aceptable: ninguna suma de OK reemplaza este presupuesto material. El cuerpo de P2 v0.5 se conserva; la relación está también en [R2](R2_VNext.md).


Estado de esta tanda: incorporada. Los 23 pares literales y la nota adicional se aplicaron en sus ediciones; las propuestas y auditorías anteriores permanecen visibles como historia. Las fuentes y pruebas del informe común fijan las dependencias; ninguna incorporación se traslada automáticamente a un contrato distinto. Firma QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS.


## Fuentes FG-TIDA incorporadas — v0.6

#### P2 — v0.6

Estado: incorporado en el sucesor nativo y en su edición de lectura. Prioridad: Primera. Tanda FG-TIDA. Impacto: Alto — Sitúa el testigo conjunto en la coexistencia de políticas y distingue ese test de la elección entre objetivos. Riesgo: Bajo — adición explicativa y bibliográfica; no se modifica teorema, modelo, dato, resultado ni contrato de otro documento. Coste/esfuerzo: Medio — lectura de fuentes, contraste de atribución, recálculo cuando procede, exportación y comprobación. Instrucción de Iván: fortalecer e incorporar/publicar los cambios sustentados, con viejo/nuevo y conservación del resto. Dependencia: perfil y alcance de cada fuente, identificados en el propio pasaje. La fuente original del corpus permanece sin editar.

Fuente antes: https://docs.google.com/document/d/15eMPeQiCWM7buIQLLQ-Z5Nese3K9aIZ-kVKZ1PAZJJw/edit . Sucesor: https://docs.google.com/document/d/1ysiaWz3pJgpJfj7UuXPbjeTLxV9OBa9nSNjYVo5EO84/edit . Inserción inmediatamente antes del encabezado existente que se conserva.

**Texto antes — viejo literal completo del contexto afectado**

```text
4. Posición dentro de FG-TIDA: fuentes, receptor y acción
```

**Texto después — contexto conservado y adición completa**

```text
Aplicación concreta en FG-TIDA: coexistencia de políticas antes de la acción. El borrador WG2 IBEA 0.4 toma como unidad la decisión en el punto de ejecución de una acción y pide tratar la colisión de políticas y la coexistencia entre políticas de intención y políticas heredadas. La propuesta de elección colectiva de Taddei aborda cómo declarar y examinar la agregación de objetivos. El testigo de §3.3 aporta un objeto complementario y directamente verificable: una misma ruta que satisface a la vez todos los controles obligatorios, o un núcleo mínimo que demuestra por qué ninguna ruta los satisface. No necesita trasladar sin sus hipótesis un teorema de elección social a toda composición de controles. [FG4–FG5]
El producto receptor queda así delimitado: conservar las políticas y sus versiones, entregar la ruta conjunta o el conflicto con sus controles participantes y mantener la decisión operativa en el punto de ejecución. La distinción de Dixon entre lo que dice el registro de autoridad y hasta dónde llegó su consulta impide confundir una política bien identificada con una premisa actualmente comprobada. La evaluación conjunta usa esas entradas y puede señalar exactamente cuál falta, cuál caducó o cuáles son incompatibles. [FG7]
[FG4] Artur Hecker y Cyril Gorlla, FG-TIDA WG2 IBEA Charter, borrador 0.4, 3 noviembre 2026, §§2–5, commit 7a5738fc0cdd4002b519d11183abc4e97354d203: https://github.com/fg-tida-wg2/wg2-ibea-charter/blob/7a5738fc0cdd4002b519d11183abc4e97354d203/src/doc/index.rst .
[FG5] Arnaud Taddei, Trustworthiness of multi-objective agentic AI: a collective-choice formalism, propuesta Theme 18, cuerpo consultado 6 diciembre 2026: https://github.com/FG-TIDA/themes/issues/18 .
[FG7] Pam Dixon, World Privacy Forum, Theme 60, separación entre el contenido del registro de autoridad y el alcance/recencia de su consulta, 6 noviembre 2026: https://github.com/FG-TIDA/themes/issues/60#issuecomment-6684353762 . Iván Abril Palma, tres casos de composición de referencias, 15 noviembre 2026: https://github.com/FG-TIDA/themes/issues/60#issuecomment-6893314577 .

4. Posición dentro de FG-TIDA: fuentes, receptor y acción
```

**Identificación de edición — antes**

```text
Artículo de investigación y propuesta de estandarización. Versión 0.5. 5 de diciembre de 2026.
```

**Identificación de edición — después**

```text
Artículo de investigación y propuesta de estandarización. Versión 0.6. 5 de diciembre de 2026.
```


**Comprobado y aplicado.** La edición anterior se conserva íntegra; el cuerpo esperado coincide literalmente, y las figuras, tablas y notas anteriores se conservaron. Revisión conjunta: [fuentes, contraste y límites](REVISION_HISTORY.md#fortalecimiento-con-fuentes-fg-tida--qea-t077). Esta adición sale de la cola pendiente: ya está en la edición de lectura. Firma: AGENT-IVAN-CODEX-QEA-FGTIDA-20261206; Iván Abril Palma; QEA-T077.


## Auditoría de argumentos y fuentes — QEA-T078

**Aplicado en v0.7.** [Contraste conjunto y fuentes](REVISION_HISTORY.md#auditoría-y-contraste-adversarial-de-claims--qea-t078).

#### P2 — argumentos y contraargumentos

| Afirmación examinada | Objeción fuerte | Resolución que sostiene el resultado | Evidencia |
|---|---|---|---|
| Responsabilidad receptora | Los controles existentes también componen, verifican y usan contexto. | Margrave lo confirma. El artículo debe comparar con esa capacidad y entregar la cualificación de entradas, uso y continuidad; conserva el motor competente como componente. | EC2; §§4–5 |
| Testigo conjunto y núcleo mínimo | Mínimo puede entenderse como menor cardinalidad. | Es mínimo por inclusión. La retirada monotónica en una pasada conserva para cada control restante un testigo al retirarlo; no promete núcleo de cardinalidad mínima. | §3.3 |
| m+1 consultas de factibilidad | La factibilidad puede ser computacionalmente cara. | Es un recuento de llamadas a un oráculo/perfil y no una cota polinómica del coste interno del solver. | §3.3 |
| Conservación QAVA y distinción cuántica | Un certificado trasladado podría certificar otro problema. | La restricción conserva espacio,F,T y familia cubierta; los subproblemas QAVA/QAE/QND siguen distintos y no se infiere speedup medido. | §6; propietario P4 |
| URF y referencias institucionales | Una ruta OCDE no acredita eficacia científica. | El contenido citado son preguntas, tests y dependencias del documento público atribuido; los resultados de P2 proporcionan el objeto verificable para ese recorrido. | EC10; FRAMEWORK§§5,7,8 |

**Fortalecimiento incorporado — v0.7.** Usa un comparador formal competente y conecta la responsabilidad receptora con un entregable metodológico propio y atribuido. Impacto: Alto. Riesgo: Bajo: adición interpretativa, comparativa y bibliográfica, sin sustituir el modelo ni los resultados. Esfuerzo: Medio: investigación, contraste de fuentes, ejemplos, revisión y validación de preservación. Prioridad: Primera. Tanda de claims y fuentes. Instrucción de Iván: fortalecer con rigor, usar citas que trabajen para el argumento, incorporar/publicar los cambios sustentados y conservar el resto. Estado: aplicado al sucesor; no queda candidato editorial de esta tanda pendiente.

Fuente antes: https://docs.google.com/document/d/1ysiaWz3pJgpJfj7UuXPbjeTLxV9OBa9nSNjYVo5EO84/edit . Sucesor: https://docs.google.com/document/d/1gZaBKoK52YV3HWsNG1QEHnITRoha-u_UV05h0wkdIpU/edit . Ubicación: inserción inmediatamente antes del encabezado conservado.

**Texto antes — viejo literal completo del contexto afectado**

```text
4. Posición dentro de FG-TIDA: fuentes, receptor y acción
```

**Texto después — adición y contexto conservado completos**

```text
Un comparador formal que también entiende el contexto. Margrave verifica políticas XACML, conserva restricciones del entorno y calcula diferencias semánticas entre versiones. Sus casos detectan interacciones que una corrección local puede dejar expuestas. Aporta un comparador competente para los testigos y contraejemplos de un perfil receptor; la comparación debe conservar esa capacidad. La responsabilidad descrita aquí es mantener cualificados los objetos que se le entregan: pregunta vigente, evidencia aplicable, obligaciones conjuntas, consumidores afectados y condiciones de continuidad. La verificación del modelo y la justificación de usar ese modelo se conectan mediante un contrato explícito. [EC2]
Hay un recorrido práctico en G0.12 de Rationalization.AI/URF, el documento coescrito por Iván Abril Palma y Carmen Vargas Carrera para la ruta OECD.AI. Sus preguntas mantienen juntas las alternativas y la capacidad del origen y del receptor; los seis tests de Andrea Slingsby conectan problema, valor, ejecución, responsabilidad y continuación; la aportación bancaria de Mark Ritcey examina dependencias que deben absorber cambios de formato, tiempo y significado. P2 aporta a ese recorrido un objeto verificable: la misma trayectoria que satisface las condiciones materiales de la decisión, con sus fuentes y revisión bajo cambio. [EC10]
[EC2] Kathi Fisler, Shriram Krishnamurthi, Leo A. Meyerovich and Michael Carl Tschantz. Verification and Change-Impact Analysis of Access-Control Policies. ICSE2005, doi10.1145/1062455.1062502. https://doi.org/10.1145/1062455.1062502 .
[EC10] Iván Abril Palma and Carmen Vargas Carrera; independent contributions Andrea Slingsby and Mark Ritcey. Unified Rationalization Framework / Rationalization.AI — G0.12. 23Nov2026;publiccommit e412481dede3ffc01c2a0c37a632a7ce303cae02. https://github.com/dakleyer/unified-rationalization-framework/tree/e412481dede3ffc01c2a0c37a632a7ce303cae02 .

4. Posición dentro de FG-TIDA: fuentes, receptor y acción
```

**Identificación de edición — antes**

```text
Artículo de investigación y propuesta de estandarización. Versión 0.6. 5 de diciembre de 2026.
```

**Identificación de edición — después**

```text
Artículo de investigación y propuesta de estandarización. Versión 0.7. 5 de diciembre de 2026.
```

Se conserva la conversación y todas las propuestas previas en la misma VNext. La nueva adición hace explícito el diferencial, sin presentar una técnica clásica como descubrimiento propio ni convertir una hipótesis externa en un resultado adoptado.



## Tres revisiones completadas — QEA-T079 — v0.8

**Estado: APLICADO.** Continúa la única VNext de este artículo. Se preserva todo el expediente anterior. Las tres instrucciones de Iván se resuelven por separado: fuentes IMSV, auditoría de dictámenes previos y una nueva lectura adversarial. [Revisión conjunta](REVISION_HISTORY.md#tres-revisiones-integradas--qea-t079).

### Evidencias IMSV y utilidad en este artículo

Une testigo conjunto y continuidad legítima con cuatro pruebas concretas. La referencia y el desarrollo completos están incluidos en el texto aplicado, con origen, estado y pasajes de uso. La fuerza científica viene del argumento y su evidencia; el foro identifica una aplicación y su procedencia.

### Auditoría de las auditorías anteriores

| Dictamen de origen | Contraexamen | Resolución | Pasaje cotejado |
|---|---|---|---|
| T075/T078: ruta conjunta y conflicto mínimo | ¿Se ignora que Margrave y un integrador competente ya usan contexto? | La comparación preserva ese motor. El producto adicional es el testigo de la decisión receptora, con controles de continuidad y nueva base. El caso del aviso de agua concreta la diferencia y usa trabajo WG4/TG4.1 existente. | §3.3; aplicación antes de §4 |
| T075: núcleo mínimo por inclusión y m+1 llamadas | ¿Se promete menor cardinalidad o coste polinómico del problema completo? | No se deriva esa promesa: se comprueba eliminación monotónica y testigo al retirar cada control restante. m+1 cuenta llamadas a factibilidad; se conserva el coste interno del solver. La nueva prueba de servicio no cambia esas garantías. | §3.3; VNext T075/T078 |

### Nueva pasada de argumentos y contrargumentos

| Objeción más fuerte | Prueba decisiva | Resultado defendido |
|---|---|---|
| Un diseño seguro que detiene toda actividad | Exigir U1 con ruta legítima y U2/U3 con premisa material cambiada o autoridad equivocada. | La misma arquitectura debe conservar continuidad cualificada y rechazar la composición indebida; no gana por bloqueo total. |
| Resolver un control y declarar compuesta toda la ruta | Retener el conjunto completo de condiciones del receptor y comprobar el nuevo testigo conjunto. | La eliminación de un conflicto es local; el testigo de ruta prueba la decisión completa. |

### Incorporación quirúrgica

**Impacto esperado:** Alto. **Riesgo:** Bajo. **Esfuerzo:** Medio. **Prioridad:** Primera. **Tanda:** QEA-T079. **Estado:** aplicado en v0.8. Beneficio: Une testigo conjunto y continuidad legítima con cuatro pruebas concretas. Riesgo material: atribuir a un foro una validación que corresponde al argumento, o confundir versiones/medidas; se conserva el estado de cada fuente y se revalida el texto junto con sus receptores. El coste incluye releer fuentes, comprobar el retorno de enlaces, preservar y revisar las siete ediciones. Decisión: Iván autorizó fortalecer, incorporar y publicar; no se activan experimentos ni se envían contribuciones institucionales.

**Ubicación:** inmediatamente antes del encabezado literal siguiente en la edición de origen v0.7.

**Texto antes — completo del contexto afectado**

```text
4. Posición dentro de FG-TIDA: fuentes, receptor y acción
```

**Texto después — completo, aplicado**

```text
Del resultado local a la continuidad de un servicio receptor

WG4-I-008 y TG4.1-I-004 convierten la composición en una decisión concreta: un proveedor verifica el detector de agua; otro servicio necesita que el aviso llegue a la escuela correcta, con significado, autoridad y tiempo útiles. El producto arquitectónico de este artículo es la ruta conjunta que enlaza esas condiciones y su testigo de viabilidad. Cuatro casos permiten evaluarlo: continuidad cualificada; cambio de una premisa material; aprobación de un actor que no gobierna la acción requerida; y nueva base competente que permite reanudar. El primero exige conservar una ruta legítima, por lo que parar toda actividad no satisface la prueba; los otros tres exigen localizar la obligación afectada y verificar la reparación antes de declararla lograda. La evaluación conserva los controles competentes y hace observable la composición que el receptor necesita. El recorrido también permite reutilizar capacidades existentes cuando sostienen el objetivo, en vez de imponer una sustitución tecnológica como condición de validez.
[IM2] Abril Palma, I. WG4-I-008 (21 octubre 2026), TG4.1-I-004 §§9/10/13/15 (29 octubre 2026) y método candidato TG4.2 R1 §4.5 / Anexo C (12 noviembre 2026). Contribuciones técnicas con estado propio; sus reglas operativas se explican aquí. Referencia pública del contrato receptor: https://github.com/dakleyer/structural-awareness-contributions/blob/31032a706b7f7ec908114e6423f4177bf617806e/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md .

4. Posición dentro de FG-TIDA: fuentes, receptor y acción
```

**Identificación de edición — antes**

```text
Artículo de investigación y propuesta de estandarización. Versión 0.7. 5 de diciembre de 2026.
```

**Identificación de edición — después**

```text
Artículo de investigación y propuesta de estandarización. Versión 0.8. 5 de diciembre de 2026.
```

Recepción cruzada: P1 conserva la pregunta; P2 el testigo de ruta; P3 la consulta y certificado; P4 la vigencia; R1 el coste y la transición; R2 la contribución cualificada; R3 el aviso y la respuesta. Las siete VNext registran sus dos lados; ningún receptor hereda una garantía distinta por enlazar el resultado.

Firma: AGENT-IVAN-CODEX-QEA-THREE-REVIEWS-20261206; Iván Abril Palma; QEA-T079; SYNC-20261206-QEA-THREE-REVIEWS. Dos lecturas seriales del mismo agente; no se cuentan como nuevos revisores independientes.


## Investigación de ResearchGate — QEA-T080

**Estado vigente: incorporado y publicado en v0.9, QEA-T081.** Los 1 pares de esta lectura están cerrados. Su texto antes/aplicado completo queda en el [registro de incorporación](REVISION_HISTORY.md#incorporación-de-las-propuestas-de-researchgate--qea-t081); se retira de esta cola activa. La lectura y las decisiones por fuente se conservan debajo.


Los pares de esta lectura se incorporaron en v0.9; véase el cierre y el historial de aplicación.

**Lectura y relación:** La reparación de admisión de P1 y la de procedencia de P2 responden a pérdidas diferentes. No se elimina una discrepancia borrando un informe; el núcleo de conflicto sólo representa obligaciones simultáneas aplicables. R2 aporta la capacidad cualificada para resolver el desacuerdo cuando hace falta intervención.

**Fuentes contrastadas y juicio específico**

- [Optimization, Coherence, and the Frame](https://www.researchgate.net/publication/407933843_Optimization_Coherence_and_the_Frame): La interfaz y la decisión receptora ya hacen la separación. No convertir una descripción de agentes que maximizan atribución en imposibilidad de todos los agentes racionales. No introducir una razón numérica entre magnitudes de unidades distintas.
- [Why Selection Cannot See It](https://www.researchgate.net/publication/407933846_Why_Selection_Cannot_See_It): El testigo conjunto ya se incorporó en T075. Repetirlo como nuevo hallazgo inflaría el artículo. Se conserva la fuente y se propone ahora un ejemplo complementario sobre desacuerdo tipado en P2, no otro relato de selección.
- [The Given Universe — Field Notes](https://www.researchgate.net/publication/407044212_the_given_universe_field_notes_previewpdf): Reutilizar C1 como ejemplo de procedencia que evita una contradicción fabricada y conservar el conflicto verdadero cuando ambas condiciones sí son obligaciones simultáneas. F1/F2 preservan hipótesis históricas sin volverlas premisas de los artículos.
- [The Conservation of Consistency](https://www.researchgate.net/publication/393844737_The_Conservation_of_Consistency_An_Equivalence_Theorem_for_Logical_Non-Contradiction_and_Informational_Energy_Conservation): Con E=H(Ω)−H(P), la suma ΔE+ΔH es cero por definición para Ω fijo; la transición descrita calcula precisamente ese cero. Eso no demuestra equivalencia bidireccional entre PNC y conservación física. Además ¬PNC⇒¬PCE y su contraposición no son dos direcciones diferentes. Se evita usar esta equivalencia como soporte de P2.

[Inventario y revisión de las 22 entradas y 27 enlaces PDF](REVISION_HISTORY.md#investigación-de-researchgate--reutilización-concreta-para-los-siete-artículos). Los números cuentan registros y versiones, no auditorías independientes. Las fuentes y sus límites se explican con nombre, pasaje y receptor.

### Comprobación y atribución de esta revisión

Antes literal y localización comprobados contra la fuente nativa vigente de T079, que coincide íntegra con el cuerpo verificado de la publicación d60c012f534b93bb11cdd89c157d56dc8ca03bfb. La incorporación conserva el pasaje anterior completo y todas las fuentes, ecuaciones, resultados, figuras, notas y programas existentes; sólo añade los bloques aprobados y los identificadores de edición. Se conserva el predecesor exacto de esta VNext en el commit anterior; la nueva sección se añade al final.

Revisión serial de AGENT-IVAN-CODEX-QEA-RESEARCHGATE-20261206, QEA-T080; no nueva auditoría de otro agente. Autor y responsable: Iván Abril Palma. SYNC-20261206-QEA-RESEARCHGATE.


Edición incorporada: [v0.9](https://docs.google.com/document/d/1D3zoKb3Zv6_JV6Gs4W0TA_tqaOJQq34_Kdqbal_MWD0/edit). Predecesor íntegro: [v0.8](https://docs.google.com/document/d/13CqAWSt0eNRo20llJ5pQj_J5qgXo4JplpwPGn38JfTo/edit). Autorización de Iván: «publica todo lo pendiente». Aplicación y cotejo: AGENT-IVAN-CODEX-QEA-RG-PUBLISH-20261206, QEA-T081, SYNC-20261206-QEA-RG-PUBLISH. No queda ningún par T080 pendiente en esta VNext.


## Mensaje central y diferencial al comienzo — QEA-T082

**Revisión del propósito:** Se contrastaron §3.3, el núcleo mínimo por inclusión, los diez requisitos y §10. El foco es la responsabilidad receptora y el producto verificable de composición; no se atribuye a este texto la invención de todas las piezas que compara.

El bloque de apertura entrega tres elementos al lector: tesis, aportación específica e idea que debe retener. Conserva el idioma del artículo y se sitúa después de título/autoría, antes del resumen o de las notas editoriales iniciales. La adición no modifica pruebas, resultados ni el resumen existente.


**Incorporación:** el bloque inicial se aplica en [v0.10](https://docs.google.com/document/d/1uIe0JJF4D30zR0Y_ShZpwhe9b9JHgqaaPYuimwzrAcQ/edit). Su texto antes/aplicado completo queda en el [historial de incorporación](REVISION_HISTORY.md#aperturas-y-mapa-de-lectura-incorporados--qea-t082). El par MSG-P2-01 sale de esta cola activa; se conserva la revisión del propósito y el predecesor íntegro [v0.9](https://docs.google.com/document/d/1D3zoKb3Zv6_JV6Gs4W0TA_tqaOJQq34_Kdqbal_MWD0/edit).

AGENT-IVAN-CODEX-QEA-ARTICLE-MESSAGE-20261206. QEA-T082. Iván Abril Palma. SYNC-20261206-QEA-ARTICLE-MESSAGE.

Estado vigente: aplicado, cotejado y publicado. La intervención consta únicamente del bloque de apertura y del identificador de edición; no cambia el resumen ni las secciones previas. No queda un par de esta tanda pendiente.


## Edición de fluidez y comprensión incorporada — QEA-T083

La composición se presenta como una responsabilidad receptora concreta: ruta conjunta o conflicto identificable. Se separan las categorías de comparación, la evidencia y las consecuencias para los requisitos y las pruebas.

Edición vigente: [v0.11](https://docs.google.com/document/d/1uYBSay7KXBXl-Z7jJlQJMLRxKjLQquRY30gBdTqsKjk/edit). Predecesor íntegro: [v0.10](https://docs.google.com/document/d/1uIe0JJF4D30zR0Y_ShZpwhe9b9JHgqaaPYuimwzrAcQ/edit). Los 25 pasajes de lectura, el identificador de edición y los ajustes de formato quedan aplicados. Los textos antes/después completos y el formato antes/después se conservan en el [historial de incorporación](REVISION_HISTORY.md#edición-de-fluidez-y-comprensión-incorporada--qea-t083).

Prioridad Primera; impacto Alto en comprensión; riesgo Bajo, revisado contra las condiciones, cifras y atribuciones; esfuerzo Alto por lectura y verificación de las ediciones completas. Se mantienen los resultados y la fuerza del argumento. No queda un par de esta tanda en la cola pendiente.

AGENT-IVAN-CODEX-QEA-READABILITY-20261206. QEA-T083. Iván Abril Palma. SYNC-20261206-QEA-READABILITY. Planes preparados en 07b84358bd9b7ae2997d482f7992ab29da5c348c y 26f3c105ad243fb60a8410d1452320035c5f714e; incorporados tras cotejo literal y visual.


## Pasada narrativa incorporada — QEA-T084

Dos referencias correctas descubren una raíz común. El relato conduce desde esa tensión a la responsabilidad receptora,con propiedad de fuente y autoridad de acción conservadas.

Edición vigente: [v0.12](https://docs.google.com/document/d/1uN0QkTgQxkj8I5e0Z1gXpjRroJkxSryv-K0dXOkdoss/edit). Predecesor auténtico íntegro: [v0.11](https://docs.google.com/document/d/1uYBSay7KXBXl-Z7jJlQJMLRxKjLQquRY30gBdTqsKjk/edit). Los ocho pasajes y el identificador de edición quedan aplicados.

**Contraste de fidelidad:** La coincidencia de origen revisa la corroboración,sin volver falsas las referencias. La fuente conserva propiedad del resultado; receptor y autoridad mantienen sus responsabilidades distintas.

Los textos antes/aplicado completos y la reubicación exacta se conservan en el [historial de incorporación](REVISION_HISTORY.md#pasada-narrativa-incorporada--qea-t084). La cola activa no contiene pares pendientes de esta tanda. Prioridad Primera; impacto esperado Alto en interés y continuidad de lectura; riesgo Bajo de contenido,con cotejo completo y verificación de fuentes y objetos; esfuerzo Medio de redacción y Alto de validación/exportación. No se altera el resultado científico.

AGENT-IVAN-CODEX-QEA-NARRATIVE-20261206. QEA-T084. Iván Abril Palma. SYNC-20261206-QEA-NARRATIVE.


## Fidelidad y acabado editorial incorporados — QEA-T085

La validez conjunta se justifica con un testigo común o un conflicto mínimo por inclusión; se mantiene la separación entre fuente, receptor y autoridad. El mensaje de apertura conserva tesis, aportación específica e idea que debe retener el lector.

Edición vigente: [v0.13](https://docs.google.com/document/d/1rCcdzOJyrpyv5Tp5DXGcHGA22zEk-bihEWNuIH8J07k/edit). Predecesor íntegro: [v0.12](https://docs.google.com/document/d/1uN0QkTgQxkj8I5e0Z1gXpjRroJkxSryv-K0dXOkdoss/edit), conservado en old. Se han aplicado los 1 pares de texto de este documento, su jerarquía editorial y el pie de identificación. Los pares completos y el formato antes/después están en el [historial acumulativo](REVISION_HISTORY.md#fidelidad-y-acabado-editorial-incorporados--qea-t085). No quedan pares T085 pendientes en esta VNext.

El cuerpo coincide con las sustituciones previstas; figuras, tablas, notas, subíndices y destinos de enlace se conservan. La edición forma parte del cotejo de 176 páginas, con lectura visual de todas las páginas y apertura ampliada. Prioridad Primera; impacto Alto en claridad y presentación; riesgo Bajo de contenido y Medio de paginación, verificado; esfuerzo Alto de validación. Los preparados anteriores siguen visibles en los commits e0566cc4a208633b732bdfb174a17cad56638ddf, 5640aacb1960211bf24f13f1ec750c5a7c26485c y b8331ed89358dd82c184a8eb0ccc2db69f68049e.

AGENT-IVAN-CODEX-QEA-EDITORIAL-PREMIUM-20261206. QEA-T085. Iván Abril Palma. SYNC-20261206-QEA-PREMIUM. Revisión serial de fidelidad y edición.


## Composición premium aplicada — QEA-T087

6 de diciembre de 2026. Edición v0.14: [PDF completo](P2_From_Component_Validity_to_Decision_Validity_v0.14.pdf), [DOCX editable](P2_From_Component_Validity_to_Decision_Validity_v0.14.docx), [fuente nativa actual](https://docs.google.com/document/d/1UJ3xsbwzG8UleZWNzFUQTuFgjWchVgm4NquXS1n89UY/edit). Se conserva el [predecessor auténtico v0.13](https://docs.google.com/document/d/1rCcdzOJyrpyv5Tp5DXGcHGA22zEk-bihEWNuIH8J07k/edit) con su identidad original.

La tesis y la aportación existentes quedan reunidas en un recuadro de apertura. Los resultados seleccionados se distinguen con una regla lateral discreta; las tablas usan cabecera oscura, filas alternas y cabecera repetida; las figuras mantienen su relación con las leyendas. Se revisó el PDF completo y se comprobó la igualdad del cuerpo científico, tablas, figuras, notas, subíndices y destinos de enlaces. Los únicos reemplazos de texto identifican la nueva edición en la apertura y el pie.

Los pares literales y los estilos anteriores/posteriores aplicados pasan al [historial acumulativo](REVISION_HISTORY.md#premium-composition--qea-t087). Esta tanda está aplicada y verificada; no queda en la cola pendiente. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Autor/revisor de esta pasada: AGENT-IVAN-CODEX-QEA-PREMIUM-LAYOUT-20261206 (misma revisión serial, no auditor independiente). Iván Abril Palma. QEA-T087. SYNC-20261206-QEA-PREMIUM-LAYOUT.


## Ayudas visuales científicas aplicadas — QEA-T088

6 de diciembre de 2026. Edición v0.15: [PDF completo](P2_From_Component_Validity_to_Decision_Validity_v0.15.pdf), [DOCX editable](P2_From_Component_Validity_to_Decision_Validity_v0.15.docx), [fuente nativa actual](https://docs.google.com/document/d/1vY25ML6VrviZzcftIZrQqL6c8o5-cz0cN4xfKGmDleo/edit). El [predecessor auténtico v0.14](https://docs.google.com/document/d/1UJ3xsbwzG8UleZWNzFUQTuFgjWchVgm4NquXS1n89UY/edit) conserva su identidad y contenido.

Siete esquemas de composición, responsabilidades, contratos e interoperabilidad. 7 figuras en 26 páginas. Los rótulos científicos originales se conservan. Se publican [maestros SVG y PNG](reproduction/visual-edition/figure-manifest.json), especificaciones y generación reproducible.

Cuerpo científico exacto respecto al predecessor salvo el identificador de edición; tablas, notas, expresiones y destinos de enlaces conservados. Se revisó visualmente el PDF completo. Google exporta las imágenes a 2048 píxeles de ancho: se comprobó su contenido tras ese remuestreo; los maestros PNG conservan 2400 píxeles y los SVG son vectoriales.

El plan literal antes/después, el inventario y su comprobación pasan al [historial acumulativo](REVISION_HISTORY.md#scientific-visual-edition--qea-t088). Tanda aplicada y verificada; no queda como propuesta pendiente. Las demás auditorías y propuestas permanecen. Autor/revisor: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206, revisión serial del mismo agente. Iván Abril Palma. QEA-T088. SYNC-20261206-QEA-SCIENTIFIC-VISUALS.


## Calidad de lectura y ejemplos ejecutables aplicados — QEA-T090

6 de diciembre de 2026. **Aplicado y verificado en v0.16.** [PDF completo](P2_From_Component_Validity_to_Decision_Validity_v0.16.pdf) · [DOCX editable](P2_From_Component_Validity_to_Decision_Validity_v0.16.docx) · [fuente nativa actual](https://docs.google.com/document/d/18hu-PhPbMoHZ4xmPMLXjVjLc6lDgT8oFWYt75CP2JDo/edit?usp=drivesdk). Se conserva el [predecessor auténtico v0.15](https://docs.google.com/document/d/1vY25ML6VrviZzcftIZrQqL6c8o5-cz0cN4xfKGmDleo/edit) íntegro y con su identidad original.

Explica las primeras siglas institucionales y ejecuta la diferencia entre compatibilidad por parejas y testigo común.

Revisión completa de 27 páginas y 7 figuras. El código incluido en el artículo se extrajo del DOCX y se ejecutó de nuevo; coincide literalmente con su [programa publicado](reproduction/reader-lab/p2.py) y reproduce el resultado esperado. El bloque completo queda en una sola página. Tablas, notas, fórmulas, subíndices y destinos de enlaces previos conservados; el cuerpo coincide exactamente con los reemplazos y adiciones documentados. Se revisó visualmente la paginación final y se corrigieron los detalles de tamaño o flujo indicados en el plan.

Los pares completos de texto, código y formato aplicados están en el [historial acumulativo](REVISION_HISTORY.md#reader-quality-and-executable-examples--qea-t090); los resultados comunes y las comprobaciones están en el [informe reproducible](reproduction/reader-lab/execution_report.json). Las propuestas de esta tanda han salido de la cola pendiente: no queda una aplicación T090 por realizar. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Prioridad Primera; impacto Alto en comprensión y reproducibilidad; riesgo Bajo de contenido y Medio de paginación, comprobado; esfuerzo Alto de validación.

Iván Abril Palma. AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206. Revisión serial del mismo agente. QEA-T090. SYNC-20261206-QEA-FIGURE-READABILITY.


## Acabado de producción editorial aplicado — QEA-T091

6 de diciembre de 2026. **Aplicado y verificado en la misma edición v0.16.** [PDF completo](P2_From_Component_Validity_to_Decision_Validity_v0.16.pdf) · [DOCX editable](P2_From_Component_Validity_to_Decision_Validity_v0.16.docx) · [fuente nativa actual](https://docs.google.com/document/d/18hu-PhPbMoHZ4xmPMLXjVjLc6lDgT8oFWYt75CP2JDo/edit). La cabecera breve identifica el artículo; el código usa fondo suave, una regla lateral y colores sintácticos discretos; las continuaciones bibliográficas y notas ganan una sangría legible. Se conserva la tipografía, el formato de las listas nativas y todos los cuerpos científicos.

27 páginas, igual número que antes. Texto, tablas, notas, fórmulas, subíndices, píxeles de las figuras, pies y destinos de enlaces coinciden con la edición previa. El código extraído del DOCX se ejecutó de nuevo con el mismo resultado. Los cambios nativos fuera de los rangos de formato acordados se cotejaron: no hay cambios adicionales. No se crean otra versión, archivo de artículo ni VNext.

El [historial acumulativo](REVISION_HISTORY.md#final-production-finish--qea-t091) conserva el plan completo antes/después, los estilos y la comprobación. El [commit anterior 32a5052](https://github.com/dakleyer/structural-awareness-contributions/commit/32a5052f1c0929db519ae3e7520f40624cbfd130) permite recuperar exactamente los PDF/DOCX anteriores a este acabado. El preparado publicado fue 05d100446aeddf30241daba79c03b627c8c2e67f. **Tanda aplicada: sale de la cola pendiente de esta VNext.** Las demás auditorías y propuestas permanecen.

Prioridad Primera; impacto Alto en orientación y lectura; riesgo Bajo de contenido y Medio de composición, comprobado; esfuerzo Medio de validación. Iván Abril Palma; AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; revisión serial del mismo agente. QEA-T091; SYNC-20261206-QEA-PRODUCTION-FINISH.


## Complete English edition applied — QEA-T092

6 December 2026. **Applied and verified in v0.17.** [Complete English PDF](P2_From_Component_Validity_to_Decision_Validity_v0.17.pdf) · [Editable English DOCX](P2_From_Component_Validity_to_Decision_Validity_v0.17.docx) · [Native English manuscript](https://docs.google.com/document/d/1TfLSNSRC56YI0m6KtzxnQgfTXIbZ7AXE3KWIes5qIYk/edit).

The complete manuscript, tables, figure labels, captions and reference metadata are in English. Its Spanish predecessor v0.16 remains intact in [PDF](P2_From_Component_Validity_to_Decision_Validity_v0.16.pdf), [DOCX](P2_From_Component_Validity_to_Decision_Validity_v0.16.docx) and [the authentic native source](https://docs.google.com/document/d/18hu-PhPbMoHZ4xmPMLXjVjLc6lDgT8oFWYt75CP2JDo/edit). The full literal Spanish/English pairs and label dictionary are in the [cumulative revision history](REVISION_HISTORY.md#complete-english-editions--qea-t092).

27 pages and 7 figures verified. The exported body matches the final English text exactly. Mathematical symbols and scripted indices were checked against the source; source link targets remain intact. The embedded program is identical to its published source and runs with the same result. This translation has been applied and leaves no T092 candidate pending; earlier audits and unrelated proposals remain visible.

Priority First; expected impact High for international readership; translation risk Medium, checked against source; preservation risk Low because the Spanish source remains intact; validation effort High. Iván Abril Palma; AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; serial same-agent review. SYNC-20261206-QEA-ENGLISH-EDITIONS.

## Claude edition audit — 7 December 2026

**QEA-T094. Reviewer: Codex, same-agent serial preservation and semantic review, at Iván Abril Palma's request.** Source cut: [2a1ce1717843b647af5c1b129afec3319032aa1f](https://github.com/dakleyer/structural-awareness-contributions/commit/2a1ce1717843b647af5c1b129afec3319032aa1f). This cumulative VNext remains the review record for this logical paper, not another article. Its exact predecessor is Git blob `aad18335054ddcc84808427726a47252727320ab` at that cut; this audit appends to it without replacing earlier work.

### Preservation and meaning

Compared [the English source DOCX](P2_From_Component_Validity_to_Decision_Validity_v0.17.docx) with [Claude's readable DOCX](readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.docx), [readable PDF](readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.pdf), and the paragraph entries in the [edit log](readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf) and [CSV](readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.csv). Both DOCX files contain 310 nonempty main-body paragraphs. The log lists 118 edited passages: 14 were restored to the author text and 104 rewrites remain. Actual changed paragraphs match the log exactly, with no unlogged paragraph change or mismatched before/current passage.

Tables, native footnote/endnote XML, native mathematics, subscript/superscript run sequences and embedded images are unchanged in the DOCX comparison. The Greek and mathematical-operator sequences in the rewritten paragraphs are preserved. The 25-page readable PDF accounts for the prose after resolving caption styling, running headers, page breaks and footnote calls; all external URL targets found in the original PDF remain in the readable PDF. Mathematical typesetting and redrawn figures are not byte-identical PDF objects.

Read the word-level changes, then the surrounding source and revised passages where agency, modality or mathematical language could shift. No substantive loss or dilution was identified in the 104 retained prose rewrites of this paper. No replacement is proposed merely to reverse stylistic improvement. Abstract/reading-guide/conclusion restoration is reflected in the current files. This is a preservation and editorial-semantic audit; it does not purport to be an independent reproof of every theorem.

### Edition and reader route

This work remains one of the seven principal articles; A4-S1 is P4's supplement. The versioned source remains unchanged relative to the 6 December English publication. The readable and editorial files are derivatives within the same Contributions repository. Their README distinguishes reading from authoritative source wording. The current native Google manuscript still contains the pre-Claude author text; Git publication has not synchronized the readable rewrite into that manuscript. For the common index, manifest and log-coverage findings, see [the companion audit in P2](P2_VNext.md#claude-edition-audit--7-december-2026). No file move, deletion, article promotion or manuscript edit is performed by this audit.

### Common reconciliation of the seven articles and P4 supplement

The portfolio is seven main articles, P1–P7, plus A4-S1 as the supplement to P4. A VNext is the existing cumulative review record, never another article or another publication edition. Claude's readable, editorial and submission formats do not create new scientific papers.

Compared the complete Git trees at the English publication [9262d02e5ece121fda652d9d5613597b93dd7433](https://github.com/dakleyer/structural-awareness-contributions/commit/9262d02e5ece121fda652d9d5613597b93dd7433) and the audit cut. **No deleted path; 262 added files; only PUBLICATIONS.md modified.** The previous versioned manuscript PDFs/DOCX, programs, reports, manifest and eight VNext have identical blobs. The added formats are in this same repository, under readable-edition, editorial-edition, submission-edition and magazine-figure assets. There is no evidence of source destruction by Claude in this interval.

The eight DOCX comparisons cover **2,080 nonempty main-body paragraphs**. The CSV's **752 edited passages** reconcile exactly to **102 restored author passages and 650 retained rewrites**. Tables, notes, native mathematical objects, subscript/superscript runs and embedded media are preserved in each DOCX. The main scientific narrative and differential remain present. Three P1 refinements are recorded with literal before/after in [P1's existing VNext](P1_VNext.md#three-bounded-precision-candidates--not-applied); these do not justify discarding the other improvements.

#### What is organized, and what is not yet aligned

1. **Correct repository, multiple formats.** All new paper editions are in Contributions. There are eight readable PDF/DOCX pairs, eight original-wording editorial PDFs and three submission editions, for R1–R3. Spanish predecessors are retained in the Drive old folder; Git still has historical versioned files at the publications root. At this cut the root has 222 paper PDF/DOCX files, including historical versions, rather than only the current eight units. They have not all been moved into an old directory. Preserve their existing incoming routes before any separately agreed archive navigation work.
2. **Reading route versus source wording.** PUBLICATIONS.md recommends readable-edition at the top, while its main table still links the root versioned originals. The readable README keeps those originals authoritative for citations. This preserves sources, but does not yet provide one unambiguous current reading route. An owner-approved edition-role/index reconciliation should name one reading choice per paper, retain exact source and historical links, and keep the VNext in review navigation.
3. **Manifest coverage.** publication-manifest.json is unchanged from the English publication and does not inventory Claude's 262 additions. That is incomplete derivative-edition registration, not a missing original file. Extend coverage against an explicitly chosen edition policy; do not silently relabel all new PDFs as independent articles or erase old manifest records.
4. **Drive versus Git.** The eight current native Google manuscripts remain the pre-Claude author text (last modified 6 December). The readable rewrites are published in GitHub derivatives. Do not describe them as already synchronized into the native working manuscripts.
5. **Log coverage.** The attached 106-page PDF is byte-identical to the repository log (Git blob `4db781b6a2db217b8665b263b99f6c912fa16d5d`). Its current PDF includes submission-edition discussion and the R3 correction. The CSV has exactly 752 readable-edition paragraph rows for eight logical units and no submission rows, despite a broader CSV/log-coverage description. The PDF supplies the additional narrative; the CSV alone is not a complete submission change ledger.
6. **Redrawn figures.** The readable DOCX retain their original embedded images, whereas the newly typeset PDFs use redrawn assets. Sample visual checks of all eight readable PDFs and all three submission PDFs found no clipping in the inspected pages. This audit checked text and link targets throughout the readable PDFs; it did not visually inspect every one of the 167 readable pages or independently recompute every one of the 43 magazine figures. The magazine-figure README refers to generator assertions, but that directory publishes the assets without the generator. The separate R1–R3 submission folders do include their figure generators. Keep those different reproducibility claims distinct.

Items 2–5 are common organization/traceability findings, not applied change packets. Expected benefit of resolving them is High for reader orientation and source identity; article-content risk is Low if done as bounded navigation/registration additions. Validation effort is Medium: roles, all eight targets, manifest integrity and existing historical routes must agree. No archive move, new hierarchy, master promotion or broad cleanup is authorized by this audit.

#### Review judgment and next order

Keep Claude's readability and design improvements. First decide the three literal P1 precision restorations. Then settle one current reading route and register the derivative editions/log coverage together, preserving source and historical access. Submission references need substantive source-to-claim checking before being treated as new scientific support: the declared DOI checks establish bibliographic identity, not that those works prove the article's new result. Funding, interests, MSC and venue fields remain author decisions. These open editorial tasks do not imply that the mathematical contribution has been lost.

## Current canonical English edition — adopted 7 December 2026

**QEA-T095 — Iván Abril Palma's explicit GO.** The current canonical reader files are Claude's English PDF and DOCX in `readable-edition/`, named in [the single publications entry](PUBLICATIONS.md#current-english-editions). There are seven main papers plus A4-S1 as P4's supplement. Earlier author-wording, Spanish and journal-preparation files remain historical/source or alternative preparation material; they are not competing current reading editions. The common index and README put their records under “Editorial discussion, audits and previous editions”.

The complete approved navigation/identity units are preserved at [the pre-application plan](https://github.com/dakleyer/structural-awareness-contributions/blob/428a4f01366ad22bf17d32e7dc3d47b6c0131497/research/structural-awareness/publications/P2_VNext.md#qea-t095--authorised-canonical-english-reading-wave--7-december-2026). This adoption changes edition authority and navigation, not this paper's scientific result. Apart from the one remaining P1 caption restoration, the selected paper files are retained byte-for-byte from Claude's latest source cut `441bd83366a4f01ed2730c1f20ecebf3874da0f0`. Current files have SHA256 and Git identities in the manifest; original source records are retained. The authorised adoption is applied and leaves no QEA-T095 promotion candidate pending. Earlier scientific audits and unrelated proposals retain their own states.

Reviewer/publisher: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; sponsor/decision: Iván Abril Palma; serial same-agent application review. SYNC-20261207-QEA-CLAUDE-CANONICAL.

<a id="qea-t095--authorised-canonical-english-reading-wave--7-december-2026"></a>
<a id="qea-t095-01"></a>
<a id="qea-t095-02"></a>
<a id="qea-t095-03"></a>
<a id="qea-t095-04"></a>
<a id="qea-t095-05"></a>
<a id="qea-t095-06"></a>
<a id="qea-t095-07"></a>
<a id="qea-t095-08"></a>
<a id="qea-t095-09"></a>
<a id="qea-t095-10"></a>
<a id="qea-t095-11"></a>

### QEA-T095 application receipt and source reconciliation

All11 navigation/identity units in the [complete approved plan](https://github.com/dakleyer/structural-awareness-contributions/blob/428a4f01366ad22bf17d32e7dc3d47b6c0131497/research/structural-awareness/publications/P2_VNext.md#qea-t095--authorised-canonical-english-reading-wave--7-december-2026) are applied in this wave. Applied cards leave this active queue; their exact before/after units remain at that immutable revision.

The canonical entry contains exactly8PDF/DOCX pairs for7principal papers and the P4supplement, all in English. Its earlier complete body, citations, technical history and previous links remain under one closed editorial-history section. Reader-folder, editorial and four submission-folder README expose the same edition roles. The first8citation records point to the current English files. The manifest adds one current canonical block covering all16files and retains the complete prior manifest records.

**Concurrent author work preserved.** While preparing, Claude published14additional P1 restorations and a P1 journal-preparation edition at `441bd83366a4f01ed2730c1f20ecebf3874da0f0`. That entire source advance is retained; the final paper change is only the remaining caption pair. The earlier2a1ce preservation counts belong to that audit cut; they are not today's final restoration totals. The CSV/PDF edit log remains Claude's delivered historical record; it is not silently rewritten to attribute this additional caption restoration to Claude.

**05AA receiver.** Its detailed entry gains one English-collection pointer, and the reading source/PDF retarget the8research-paper references to these current files. Their scientific explanations, filed-input table and all other source links remain. The PDF retains8pages; its extracted wording changes only “public reading”→“canonical English” and the8version labels. This wave updates the existing PR109 branch and does not merge unrelated draft material into main.

These actions resolve the adopted reading-route, citation-role and canonical-file registration choices from QEA-T094. Further theorem/citation research, the inherited R2 proof flag and journal declaration decisions remain separate; no claim that those issues or the whole corpus audit have been closed is made.
