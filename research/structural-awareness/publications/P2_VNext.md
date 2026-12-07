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

## QEA-T095 — authorised canonical English reading wave — 7 December 2026

Iván explicitly selected Claude's English editions as current and authorised the three P1 precisions and minimal navigation changes. This is seven main papers plus A4-S1, using the existing file paths and VNext. Source cut 441bd83366a4f01ed2730c1f20ecebf3874da0f0 includes Claude's14 later P1 restorations. CL-P1-02 and03 are already present; apply only CL-P1-01 against that current source. No source, campaign, result, old file, program or log is removed.

Expected impact High for one clear reading route; risk Low for bounded caption/navigation changes, Medium for file-identity reconciliation; effort Medium for full scope/link/hash/readback validation. The authority is the owner's explicit instruction, not the ranking. The former article bodies remain historical sources; the16 named reader files become current. 05AA stays on its existing PR109 branch; this wave does not merge unrelated PR content.


### QEA-T095-01 — Current reader entry

**File:** `research/structural-awareness/publications/PUBLICATIONS.md`. **Location:** At file start, retain the entire previous body after this prefix; append the closing details tag at file end.

**Before — full affected existing unit**

````````text
# Research articles


````````

**After — full proposed unit**

````````text
# Research articles

**Current canonical English editions — adopted 7 December 2026.** Seven main articles and the A4-S1 supplement to P4. These are Claude's reading editions, with the three author-approved precision restorations in P1. Use the PDF for reading and citation, and the DOCX for editable text.

## Current English editions

| Article | Complete paper | Editable source | Focus |
|---|---|---|---|
| P1: The Obstruction Theorem and Interface Sufficiency under Context Change (v1.14; en) | [PDF](readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.pdf) | [DOCX](readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.docx) | Foundations: local validity, receiving operation and interface sufficiency. |
| P2: From Component Validity to Decision Validity (v0.17; en) | [PDF](readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.pdf) | [DOCX](readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.docx) | Positioning: how component evidence supports a concrete decision. |
| P3: From Obstruction to Minimum Requalification — QUBO/Ising (v0.19; en) | [PDF](readable-edition/P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.pdf) | [DOCX](readable-edition/P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.docx) | Optimization: an exact finite minimum-requalification construction and QUBO/Ising encoding. |
| P4: Adaptive Requalification of Quantum Assessment under Context Change (v0.18; en) | [PDF](readable-edition/P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.pdf) | [DOCX](readable-edition/P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.docx) | Certification: preserving or reconstructing assessment evidence after context change. |
| A4-S1: Local Compatibility, Global Admissibility and Requalification — UC21 Supplement (v0.12; en) | [PDF](readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.pdf) | [DOCX](readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.docx) | Companion to P4: local/global compatibility and a direct finite UC21 obstruction certificate. |
| P5-R1: Information Acquisition Frontiers for Safe and Effective Agentic Decisions (v0.13; en) | [PDF](readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.pdf) | [DOCX](readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.docx) | Decision frontiers: information acquisition, cost, risk, delivery and architectural recovery. |
| P6-R2: Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery (v0.14; en) | [PDF](readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf) | [DOCX](readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.docx) | Human contribution: least-cost qualified recovery, slot-loss reserve, sharp evidence bounds and executable contribution design. |
| P7-R3: Prospective Warning of Systemic Failures from Partial Evidence (v0.16; en) | [PDF](readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.pdf) | [DOCX](readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.docx) | Prospective warning: an exact detector, selective acquisition and complementary signals, with qualified response. |

[Citation metadata](articles.bib) · [Reproduction and executable examples](reproduction/REPRODUCTION.md) · [Edition manifest](publication-manifest.json)

<details>
<summary>Editorial discussion, audits and previous editions</summary>

The record below preserves the earlier publication stages and their links. Edition roles and reading recommendations in that dated record are superseded by the current table above.


````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.

### QEA-T095-02 — Reader-folder entry

**File:** `research/structural-awareness/publications/readable-edition/README.md`. **Location:** At file start; retain the entire prior body and close the added details element at file end.

**Before — full affected existing unit**

````````text
# Readable edition (recommended reading version)


````````

**After — full proposed unit**

````````text
# Current English editions

<a id="readable-edition-recommended-reading-version"></a>

**Current canonical English editions — adopted 7 December 2026.** Seven main articles and the A4-S1 supplement to P4. These are Claude's reading editions, with the three author-approved precision restorations in P1. Use the PDF for reading and citation, and the DOCX for editable text.

[The single publications index](../PUBLICATIONS.md) introduces the seven articles and P4 supplement.

| Article | Complete paper | Editable source | Focus |
|---|---|---|---|
| P1: The Obstruction Theorem and Interface Sufficiency under Context Change (v1.14; en) | [PDF](P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.pdf) | [DOCX](P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.docx) | Foundations: local validity, receiving operation and interface sufficiency. |
| P2: From Component Validity to Decision Validity (v0.17; en) | [PDF](P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.pdf) | [DOCX](P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.docx) | Positioning: how component evidence supports a concrete decision. |
| P3: From Obstruction to Minimum Requalification — QUBO/Ising (v0.19; en) | [PDF](P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.pdf) | [DOCX](P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.docx) | Optimization: an exact finite minimum-requalification construction and QUBO/Ising encoding. |
| P4: Adaptive Requalification of Quantum Assessment under Context Change (v0.18; en) | [PDF](P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.pdf) | [DOCX](P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.docx) | Certification: preserving or reconstructing assessment evidence after context change. |
| A4-S1: Local Compatibility, Global Admissibility and Requalification — UC21 Supplement (v0.12; en) | [PDF](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.pdf) | [DOCX](A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.docx) | Companion to P4: local/global compatibility and a direct finite UC21 obstruction certificate. |
| P5-R1: Information Acquisition Frontiers for Safe and Effective Agentic Decisions (v0.13; en) | [PDF](P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.pdf) | [DOCX](P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.docx) | Decision frontiers: information acquisition, cost, risk, delivery and architectural recovery. |
| P6-R2: Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery (v0.14; en) | [PDF](P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf) | [DOCX](P6-R2_Effective_Human_Contribution_v0.14_Readable.docx) | Human contribution: least-cost qualified recovery, slot-loss reserve, sharp evidence bounds and executable contribution design. |
| P7-R3: Prospective Warning of Systemic Failures from Partial Evidence (v0.16; en) | [PDF](P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.pdf) | [DOCX](P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.docx) | Prospective warning: an exact detector, selective acquisition and complementary signals, with qualified response. |

<details>
<summary>Editorial discussion, audits and previous editions</summary>

The record below preserves the earlier publication stages and their links. Edition roles and reading recommendations in that dated record are superseded by the current table above.


````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.

### QEA-T095-03 — Edition role

**File:** `research/structural-awareness/publications/editorial-edition/README.md`. **Location:** Complete README wrapper; its original body remains exact inside the editorial record.

**Before — full affected existing unit**

````````text
# Editorial edition (typeset PDFs)

Typeset PDFs of the latest versions of the seven articles and the A4-S1 supplement, with the magazine-quality figures integrated.
Text, equations, tables and numbers are those of the corresponding versioned `.docx` — only layout and figures differ. This edition keeps the **original wording**; for a plain-language rewrite with the same content, see [`../readable-edition/`](../readable-edition/). English is the master version; Spanish editions are deprecated ([`../SPANISH_DEPRECATED.md`](../SPANISH_DEPRECATED.md)).

| File | Source version |
|---|---|
| `P1_…_v1.14_Editorial.pdf` | P1 v1.14 |
| `P2_…_v0.17_Editorial.pdf` | P2 v0.17 |
| `P3_…_v0.19_Editorial.pdf` | P3 v0.19 |
| `P4_…_v0.18_Editorial.pdf` | P4 v0.18 |
| `A4-S1_…_v0.12_Editorial.pdf` | A4-S1 v0.12 |
| `P5-R1_…_v0.13_Editorial.pdf` | R1 v0.13 |
| `P6-R2_…_v0.14_Editorial.pdf` | R2 v0.14 |
| `P7-R3_…_v0.16_Editorial.pdf` | R3 v0.16 |

Typography: Fraunces (headings), IBM Plex Sans / Mono (body, labels); A4, running header/footer, numbered pages.
Figures: see `../reproduction/magazine-figures/`.

````````

**After — full proposed unit**

````````text
# Earlier author-wording layout

The [current canonical English editions](../PUBLICATIONS.md#current-english-editions) are Claude's reading editions. This folder preserves the earlier author-wording layout as editorial history.

<details>
<summary>Editorial preparation record</summary>

# Editorial edition (typeset PDFs)

Typeset PDFs of the latest versions of the seven articles and the A4-S1 supplement, with the magazine-quality figures integrated.
Text, equations, tables and numbers are those of the corresponding versioned `.docx` — only layout and figures differ. This edition keeps the **original wording**; for a plain-language rewrite with the same content, see [`../readable-edition/`](../readable-edition/). English is the master version; Spanish editions are deprecated ([`../SPANISH_DEPRECATED.md`](../SPANISH_DEPRECATED.md)).

| File | Source version |
|---|---|
| `P1_…_v1.14_Editorial.pdf` | P1 v1.14 |
| `P2_…_v0.17_Editorial.pdf` | P2 v0.17 |
| `P3_…_v0.19_Editorial.pdf` | P3 v0.19 |
| `P4_…_v0.18_Editorial.pdf` | P4 v0.18 |
| `A4-S1_…_v0.12_Editorial.pdf` | A4-S1 v0.12 |
| `P5-R1_…_v0.13_Editorial.pdf` | R1 v0.13 |
| `P6-R2_…_v0.14_Editorial.pdf` | R2 v0.14 |
| `P7-R3_…_v0.16_Editorial.pdf` | R3 v0.16 |

Typography: Fraunces (headings), IBM Plex Sans / Mono (body, labels); A4, running header/footer, numbered pages.
Figures: see `../reproduction/magazine-figures/`.

</details>

````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.

### QEA-T095-04 — Edition role

**File:** `research/structural-awareness/publications/submission-edition/P5-R1/README.md`. **Location:** Complete README wrapper; its original body remains exact inside the editorial record.

**Before — full affected existing unit**

````````text
# P5 / R1 — Submission edition (v0.13, LaTeX)

Journal-style typeset edition of *Information Acquisition Frontiers for Safe and Effective Agentic Decisions*.
English master. **Typeset directly from the author's v0.13 text**: the wording of every paragraph is the author's
(checked by script against `../../P5-R1_Information_Acquisition_Frontiers_v0.13.docx`). Theorems, proofs, numbers,
the executable example and the edition record are unchanged.

## Contents
- `P5-R1_Information_Acquisition_Frontiers_Submission_Edition_v0.13.pdf` — compiled manuscript (26 pages).
- `r1.tex`, `part1..3.tex`, `refs.bib`, `r1.py` — LaTeX source (pdflatex + bibtex). Build: `latexmk -pdf r1.tex`.
- `figs/` — three figures redrawn from the formulas of the text with exact rational arithmetic and asserts on every
  quoted number (PDF vector + PNG) and `make_figs.py`.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`)
- Typesetting: theorem/lemma/corollary environments with the author's titles and numbering; equation numbers (1)–(20) as in the source; booktabs table.
- Footnotes [1]–[7] kept verbatim; numbered citations added; source notes [FG8], [EC5], [EC10], [IM5] kept verbatim in Appendix C.
- Citation calls added (no new sentences) to classical neighbours: Lindley, Howard, DeGroot, Herbei–Wegkamp, Dorfman, Saar-Tsechansky et al., Krause–Guestrin, Rockafellar, Altman, Puterman, Sandve et al. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim, followed by a panel key added by Claude.
- Added: MSC codes, Declarations block.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.
- Referee-level limits: results are proved for the stated finite contracts; empirical transfer requires the reduction of Section 10.

Licence: CC BY-SA 4.0, attribution retained.

````````

**After — full proposed unit**

````````text
# Submission preparation — P5-R1

The [current canonical English article](../../readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P5 / R1 — Submission edition (v0.13, LaTeX)

Journal-style typeset edition of *Information Acquisition Frontiers for Safe and Effective Agentic Decisions*.
English master. **Typeset directly from the author's v0.13 text**: the wording of every paragraph is the author's
(checked by script against `../../P5-R1_Information_Acquisition_Frontiers_v0.13.docx`). Theorems, proofs, numbers,
the executable example and the edition record are unchanged.

## Contents
- `P5-R1_Information_Acquisition_Frontiers_Submission_Edition_v0.13.pdf` — compiled manuscript (26 pages).
- `r1.tex`, `part1..3.tex`, `refs.bib`, `r1.py` — LaTeX source (pdflatex + bibtex). Build: `latexmk -pdf r1.tex`.
- `figs/` — three figures redrawn from the formulas of the text with exact rational arithmetic and asserts on every
  quoted number (PDF vector + PNG) and `make_figs.py`.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`)
- Typesetting: theorem/lemma/corollary environments with the author's titles and numbering; equation numbers (1)–(20) as in the source; booktabs table.
- Footnotes [1]–[7] kept verbatim; numbered citations added; source notes [FG8], [EC5], [EC10], [IM5] kept verbatim in Appendix C.
- Citation calls added (no new sentences) to classical neighbours: Lindley, Howard, DeGroot, Herbei–Wegkamp, Dorfman, Saar-Tsechansky et al., Krause–Guestrin, Rockafellar, Altman, Puterman, Sandve et al. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim, followed by a panel key added by Claude.
- Added: MSC codes, Declarations block.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.
- Referee-level limits: results are proved for the stated finite contracts; empirical transfer requires the reduction of Section 10.

Licence: CC BY-SA 4.0, attribution retained.

</details>

````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.

### QEA-T095-05 — Edition role

**File:** `research/structural-awareness/publications/submission-edition/P6-R2/README.md`. **Location:** Complete README wrapper; its original body remains exact inside the editorial record.

**Before — full affected existing unit**

````````text
# P6 / R2 — Submission edition (v0.14, LaTeX)

Journal-style typeset edition of *Effective Human Contribution in Agentic Systems: Capacity, evidence and architectural recovery*.
English master. **Typeset directly from the author's v0.14 text**: the wording of every paragraph is the author's
(checked by script against `../../P6-R2_Effective_Human_Contribution_v0.14.docx`). Theorems, propositions, proofs,
numbers, the executable example and the edition record are unchanged.

## Contents
- `P6-R2_Effective_Human_Contribution_Submission_Edition_v0.14.pdf` — compiled manuscript (29 pages).
- `r2.tex`, `part1..4.tex`, `refs.bib`, `r2.py` — LaTeX source (pdflatex + bibtex). Build: `latexmk -pdf r2.tex`.
- `figs/` — three figures: a schematic of the contribution record and two figures recomputed by exact matching with an
  independent Hall-deficiency check (asserts on every value), PDF + PNG, and `make_figs.py`.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`)
- Typesetting: theorem/proposition environments with the author's numbering (Theorems 1–2; Propositions 1J, 3, 3A, 4, 5, 6, 6A, 7); equation numbers (1)–(5) as in the source; booktabs table.
- Footnotes [1]–[14] kept verbatim; numbered citations added; source notes [FG9], [FG11], [EC6]–[EC8], [IM6] kept verbatim in Appendix B.
- Citation calls added (no new sentences): Parasuraman–Riley, Lee–See, Kuhn, Edmonds–Karp, Hudgens–Halloran, Splawa-Neyman, Imbens–Rubin, Horvitz–Thompson, Berman–Plemmons, Krippendorff, Sandve et al. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim; Figures 2–3 followed by a short key added by Claude.
- Added: MSC codes, Declarations block.
- Flagged, not changed: in the proof of Proposition 7 the text reads `w*=d+Kw`; the fixed point is presumably `w*=d+Kw*`.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.

Licence: CC BY-SA 4.0, attribution retained.

````````

**After — full proposed unit**

````````text
# Submission preparation — P6-R2

The [current canonical English article](../../readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P6 / R2 — Submission edition (v0.14, LaTeX)

Journal-style typeset edition of *Effective Human Contribution in Agentic Systems: Capacity, evidence and architectural recovery*.
English master. **Typeset directly from the author's v0.14 text**: the wording of every paragraph is the author's
(checked by script against `../../P6-R2_Effective_Human_Contribution_v0.14.docx`). Theorems, propositions, proofs,
numbers, the executable example and the edition record are unchanged.

## Contents
- `P6-R2_Effective_Human_Contribution_Submission_Edition_v0.14.pdf` — compiled manuscript (29 pages).
- `r2.tex`, `part1..4.tex`, `refs.bib`, `r2.py` — LaTeX source (pdflatex + bibtex). Build: `latexmk -pdf r2.tex`.
- `figs/` — three figures: a schematic of the contribution record and two figures recomputed by exact matching with an
  independent Hall-deficiency check (asserts on every value), PDF + PNG, and `make_figs.py`.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`)
- Typesetting: theorem/proposition environments with the author's numbering (Theorems 1–2; Propositions 1J, 3, 3A, 4, 5, 6, 6A, 7); equation numbers (1)–(5) as in the source; booktabs table.
- Footnotes [1]–[14] kept verbatim; numbered citations added; source notes [FG9], [FG11], [EC6]–[EC8], [IM6] kept verbatim in Appendix B.
- Citation calls added (no new sentences): Parasuraman–Riley, Lee–See, Kuhn, Edmonds–Karp, Hudgens–Halloran, Splawa-Neyman, Imbens–Rubin, Horvitz–Thompson, Berman–Plemmons, Krippendorff, Sandve et al. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim; Figures 2–3 followed by a short key added by Claude.
- Added: MSC codes, Declarations block.
- Flagged, not changed: in the proof of Proposition 7 the text reads `w*=d+Kw`; the fixed point is presumably `w*=d+Kw*`.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.

Licence: CC BY-SA 4.0, attribution retained.

</details>

````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.

### QEA-T095-06 — Edition role

**File:** `research/structural-awareness/publications/submission-edition/P7-R3/README.md`. **Location:** Complete README wrapper; its original body remains exact inside the editorial record.

**Before — full affected existing unit**

````````text
# P7 / R3 — Submission edition (v0.16, LaTeX)

Journal-style typeset edition of *Prospective Warning of Systemic Failures from Partial Evidence*.
English master. Scientific content, theorems, proofs, numbers and constructed examples are those of
`P7-R3_Prospective_Warning_Frontiers_v0.16`; nothing was removed or diluted.

> **Correction (7 December 2026).** The first version of this edition (commit 3f38c80) was typeset from the
> readable edition instead of the author's v0.16 text. Every paragraph has now been returned to the author's
> wording and checked by script against the v0.16 .docx; all corrections are listed line by line in
> `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`.

## Contents
- `P7-R3_Prospective_Warning_Submission_Edition_v0.16.pdf` — compiled manuscript (34 pages).
- `r3.tex`, `part1..4.tex`, `refs.bib`, `r3.py` — LaTeX source (pdflatex + bibtex, `natbib`, `unsrtnat`, `cleveref`).
  Build: `latexmk -pdf r3.tex`.
- `figs/` — five figures redrawn from the closed-form expressions of the text (exact `Fraction` arithmetic with asserts),
  PDF (vector) + PNG, and `make_figs.py`. Figure numbering and placement follow the source (Figure 4 chronology, Figure 5 failure-count precision).

## Editorial changes (declared)
1. Typesetting: numbered theorem environments, equation numbering, booktabs table, running heads, cross-references by label.
2. Figures: redrawn in a uniform journal style (serif Computer-Modern text, colour-blind-safe palette, panel letters, no in-image titles). Captions are the author's captions verbatim followed by a panel key.
3. Bibliography: 52 entries (was 24 inline mentions). 28 added references are classical or methodological neighbours
   (Neyman–Pearson, Dantzig–Wald, Blackwell, Howard, Hoeffding, Clopper–Pearson, Horvitz–Thompson, Heckman, TRIPOD, …).
   All DOIs were resolved against Crossref. **The added references were checked at record level only (title, authors, year, DOI); they were not read in full.**
4. Text additions (small, flagged in the edit log): a *Notation* paragraph in §1; one sentence in §4.2 relating Eq. (3) to the
   generalized Neyman–Pearson lemma (Dantzig–Wald); one clause in §4.3 citing active feature-value acquisition; the subsection heading "External illustrations"; a Declarations block; MSC line.
5. (Withdrawn 7 Dec.) The earlier change of a Section 7 cross-reference was reverted to the author's text.
6. Stale line corrected: "Spanish editions retained" → Spanish editions are deprecated (English is master).

## To be completed by the author before submission
- Competing-interests and funding statements (placeholders in *Declarations*).
- Choice of venue and its template; venue suggestions were deliberately not made in the manuscript.
- Referee-style limits to be aware of: all results are for constructed finite laws, with no empirical validation yet;
  novelty relative to the generalized Neyman–Pearson lemma lies in acquisition, robustness and receiving-capacity certificates.

Licence: CC BY-SA 4.0, attribution retained.

````````

**After — full proposed unit**

````````text
# Submission preparation — P7-R3

The [current canonical English article](../../readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P7 / R3 — Submission edition (v0.16, LaTeX)

Journal-style typeset edition of *Prospective Warning of Systemic Failures from Partial Evidence*.
English master. Scientific content, theorems, proofs, numbers and constructed examples are those of
`P7-R3_Prospective_Warning_Frontiers_v0.16`; nothing was removed or diluted.

> **Correction (7 December 2026).** The first version of this edition (commit 3f38c80) was typeset from the
> readable edition instead of the author's v0.16 text. Every paragraph has now been returned to the author's
> wording and checked by script against the v0.16 .docx; all corrections are listed line by line in
> `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`.

## Contents
- `P7-R3_Prospective_Warning_Submission_Edition_v0.16.pdf` — compiled manuscript (34 pages).
- `r3.tex`, `part1..4.tex`, `refs.bib`, `r3.py` — LaTeX source (pdflatex + bibtex, `natbib`, `unsrtnat`, `cleveref`).
  Build: `latexmk -pdf r3.tex`.
- `figs/` — five figures redrawn from the closed-form expressions of the text (exact `Fraction` arithmetic with asserts),
  PDF (vector) + PNG, and `make_figs.py`. Figure numbering and placement follow the source (Figure 4 chronology, Figure 5 failure-count precision).

## Editorial changes (declared)
1. Typesetting: numbered theorem environments, equation numbering, booktabs table, running heads, cross-references by label.
2. Figures: redrawn in a uniform journal style (serif Computer-Modern text, colour-blind-safe palette, panel letters, no in-image titles). Captions are the author's captions verbatim followed by a panel key.
3. Bibliography: 52 entries (was 24 inline mentions). 28 added references are classical or methodological neighbours
   (Neyman–Pearson, Dantzig–Wald, Blackwell, Howard, Hoeffding, Clopper–Pearson, Horvitz–Thompson, Heckman, TRIPOD, …).
   All DOIs were resolved against Crossref. **The added references were checked at record level only (title, authors, year, DOI); they were not read in full.**
4. Text additions (small, flagged in the edit log): a *Notation* paragraph in §1; one sentence in §4.2 relating Eq. (3) to the
   generalized Neyman–Pearson lemma (Dantzig–Wald); one clause in §4.3 citing active feature-value acquisition; the subsection heading "External illustrations"; a Declarations block; MSC line.
5. (Withdrawn 7 Dec.) The earlier change of a Section 7 cross-reference was reverted to the author's text.
6. Stale line corrected: "Spanish editions retained" → Spanish editions are deprecated (English is master).

## To be completed by the author before submission
- Competing-interests and funding statements (placeholders in *Declarations*).
- Choice of venue and its template; venue suggestions were deliberately not made in the manuscript.
- Referee-style limits to be aware of: all results are for constructed finite laws, with no empirical validation yet;
  novelty relative to the generalized Neyman–Pearson lemma lies in acquisition, robustness and receiving-capacity certificates.

Licence: CC BY-SA 4.0, attribution retained.

</details>

````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.

### QEA-T095-07 — Edition role

**File:** `research/structural-awareness/publications/submission-edition/P1/README.md`. **Location:** Complete README wrapper; its original body remains exact inside the editorial record.

**Before — full affected existing unit**

````````text
# P1 — Submission edition (v1.14, LaTeX)

Journal-style typeset edition of *The Obstruction Theorem and Interface Sufficiency under Context Change: Local consistency, preservation of distinctions, and requalification of the receiving decision* (Paper 1, Dossier-D3).
English master. **Typeset directly from the author's v1.14 text**: the wording of every paragraph is the author's
(checked by script against `../../P1_Obstruction_and_Interface_Sufficiency_v1.14.docx`). Propositions, theorems, proofs,
numbers, the executable demonstration and the edition record are unchanged.

## Contents
- `P1_Obstruction_and_Interface_Sufficiency_Submission_Edition_v1.14.pdf` — compiled manuscript (17 pages).
- `p1.tex`, `part1..4.tex`, `p1.py` — LaTeX source (pdflatex; the reference list is in `part4.tex`). Build: `latexmk -pdf p1.tex`.
- `figs/` — six figures, PDF + PNG, and `make_figs.py`. Figure 2 is drawn from the paper's own executable demonstration,
  Figure 4 from a small instance of the D3-R1 coverage condition, Figure 5 from the Fréchet interval of the QAVA example;
  assertions in the script check every value shown and the worked numbers of §3.1, §3.2 and §4.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`)
- Typesetting: statement environments with the author's identifiers (D3-S1, D3-D1, D3-D2, D3-N1, D3-O1, D3-C1, D3-C2, D3-R1); proofs in proof environments; two numbered displays; booktabs tables with added captions.
- Citations keep the author's numbering [1]–[21]; source notes [FG1], [EC1], [IM1] kept verbatim in Appendix B.
- Citation calls added (no new sentences): Givan–Dean–Greig, Paige–Tarjan, Shannon, Nelsen, Fleiss; published version of Abramsky–Brandenburger added to [8]. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim; Figures 2, 4 and 5 followed by a short key added by Claude. Figure 5 caption: "[0; 0,1]" written "[0, 0.1]".
- Added: keywords, MSC codes, Declarations block.
- Flagged, not changed: proof of D3-N1 ("Either of the two errors…", presumably "at least one"); a missing full stop after the link text in §3.3.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.

Licence: CC BY-SA 4.0, attribution retained.

````````

**After — full proposed unit**

````````text
# Submission preparation — P1

The [current canonical English article](../../readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.pdf) is Claude's reading edition. This folder preserves the separate journal-preparation format and its source/review record.

<details>
<summary>Submission preparation record</summary>

# P1 — Submission edition (v1.14, LaTeX)

Journal-style typeset edition of *The Obstruction Theorem and Interface Sufficiency under Context Change: Local consistency, preservation of distinctions, and requalification of the receiving decision* (Paper 1, Dossier-D3).
English master. **Typeset directly from the author's v1.14 text**: the wording of every paragraph is the author's
(checked by script against `../../P1_Obstruction_and_Interface_Sufficiency_v1.14.docx`). Propositions, theorems, proofs,
numbers, the executable demonstration and the edition record are unchanged.

## Contents
- `P1_Obstruction_and_Interface_Sufficiency_Submission_Edition_v1.14.pdf` — compiled manuscript (17 pages).
- `p1.tex`, `part1..4.tex`, `p1.py` — LaTeX source (pdflatex; the reference list is in `part4.tex`). Build: `latexmk -pdf p1.tex`.
- `figs/` — six figures, PDF + PNG, and `make_figs.py`. Figure 2 is drawn from the paper's own executable demonstration,
  Figure 4 from a small instance of the D3-R1 coverage condition, Figure 5 from the Fréchet interval of the QAVA example;
  assertions in the script check every value shown and the worked numbers of §3.1, §3.2 and §4.

## Editorial changes (all listed, original vs edition, in `../../readable-edition/EDIT_LOG_Claude_Readable_and_Submission_Editions.pdf`)
- Typesetting: statement environments with the author's identifiers (D3-S1, D3-D1, D3-D2, D3-N1, D3-O1, D3-C1, D3-C2, D3-R1); proofs in proof environments; two numbered displays; booktabs tables with added captions.
- Citations keep the author's numbering [1]–[21]; source notes [FG1], [EC1], [IM1] kept verbatim in Appendix B.
- Citation calls added (no new sentences): Givan–Dean–Greig, Paige–Tarjan, Shannon, Nelsen, Fleiss; published version of Abramsky–Brandenburger added to [8]. **DOIs verified against Crossref at record level; these works were not read in full.**
- Figure captions: the author's caption verbatim; Figures 2, 4 and 5 followed by a short key added by Claude. Figure 5 caption: "[0; 0,1]" written "[0, 0.1]".
- Added: keywords, MSC codes, Declarations block.
- Flagged, not changed: proof of D3-N1 ("Either of the two errors…", presumably "at least one"); a missing full stop after the link text in §3.3.

## To be completed by the author
- Competing interests and funding (placeholders); MSC codes to confirm; choice of venue and template.

Licence: CC BY-SA 4.0, attribution retained.

</details>

````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.

### QEA-T095-08 — English citation records

**File:** `research/structural-awareness/publications/articles.bib`. **Location:** The first eight bibliography entries; all subsequent entries stay exact.

**Before — full affected existing unit**

````````text
@misc{AbrilPalma2026P1,
  author = {Abril Palma, Iván},
  title = {El teorema de la obstrucción y la suficiencia de interfaces bajo cambio de contexto},
  year = {2026},
  month = {12},
  version = {v1.5},
  publisher = {IMSV / Tegrity.AI},
  note = {Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P1_Obstruction_and_Interface_Sufficiency_v1.5.pdf}
}

@misc{AbrilPalma2026P2,
  author = {Abril Palma, Iván},
  title = {De la validez de los componentes a la validez de la decisión},
  year = {2026},
  month = {12},
  version = {v0.8},
  publisher = {IMSV / Tegrity.AI},
  note = {Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P2_From_Component_Validity_to_Decision_Validity_v0.8.pdf}
}

@misc{AbrilPalma2026P3,
  author = {Abril Palma, Iván},
  title = {De la obstrucción a la recalificación mínima — QUBO/Ising},
  year = {2026},
  month = {12},
  version = {v0.10},
  publisher = {IMSV / Tegrity.AI},
  note = {Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P3_Minimal_Requalification_QUBO_Ising_v0.10.pdf}
}

@misc{AbrilPalma2026P4,
  author = {Abril Palma, Iván},
  title = {Recalificación adaptativa de la evaluación cuántica bajo cambio de contexto},
  year = {2026},
  month = {12},
  version = {v0.9},
  publisher = {IMSV / Tegrity.AI},
  note = {Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P4_Adaptive_Quantum_Assessment_Requalification_v0.9.pdf}
}

@misc{AbrilPalma2026A4S1,
  author = {Abril Palma, Iván},
  title = {Compatibilidad local, admisibilidad global y recalificación — suplemento UC21},
  year = {2026},
  month = {12},
  version = {v0.4},
  publisher = {IMSV / Tegrity.AI},
  note = {Research preprint. Supplement to P4. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.4.pdf}
}

@misc{AbrilPalma2026P5R1,
  author = {Abril Palma, Iván},
  title = {Information Acquisition Frontiers for Safe and Effective Agentic Decisions},
  year = {2026},
  month = {12},
  version = {v0.6},
  publisher = {IMSV / Tegrity.AI},
  note = {Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P5-R1_Information_Acquisition_Frontiers_v0.6.pdf}
}

@misc{AbrilPalma2026P6R2,
  author = {Abril Palma, Iván},
  title = {Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery},
  year = {2026},
  month = {12},
  version = {v0.7},
  publisher = {IMSV / Tegrity.AI},
  note = {Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P6-R2_Effective_Human_Contribution_v0.7.pdf}
}

@misc{AbrilPalma2026P7R3,
  author = {Abril Palma, Iván},
  title = {Prospective Warning of Systemic Failures from Partial Evidence},
  year = {2026},
  month = {12},
  version = {v0.8},
  publisher = {IMSV / Tegrity.AI},
  note = {Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P7-R3_Prospective_Warning_Frontiers_v0.8.pdf}
}


````````

**After — full proposed unit**

````````text
@misc{AbrilPalma2026P1,
  author = {Abril Palma, Iván},
  title = {The Obstruction Theorem and Interface Sufficiency under Context Change},
  year = {2026},
  month = {12},
  version = {v1.14},
  publisher = {IMSV / Tegrity.AI},
  note = {Current canonical English reading edition, adopted 7 December 2026. Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.pdf}
}

@misc{AbrilPalma2026P2,
  author = {Abril Palma, Iván},
  title = {From Component Validity to Decision Validity},
  year = {2026},
  month = {12},
  version = {v0.17},
  publisher = {IMSV / Tegrity.AI},
  note = {Current canonical English reading edition, adopted 7 December 2026. Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.pdf}
}

@misc{AbrilPalma2026P3,
  author = {Abril Palma, Iván},
  title = {From Obstruction to Minimum Requalification — QUBO/Ising},
  year = {2026},
  month = {12},
  version = {v0.19},
  publisher = {IMSV / Tegrity.AI},
  note = {Current canonical English reading edition, adopted 7 December 2026. Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.pdf}
}

@misc{AbrilPalma2026P4,
  author = {Abril Palma, Iván},
  title = {Adaptive Requalification of Quantum Assessment under Context Change},
  year = {2026},
  month = {12},
  version = {v0.18},
  publisher = {IMSV / Tegrity.AI},
  note = {Current canonical English reading edition, adopted 7 December 2026. Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.pdf}
}

@misc{AbrilPalma2026A4S1,
  author = {Abril Palma, Iván},
  title = {Local Compatibility, Global Admissibility and Requalification — UC21 Supplement},
  year = {2026},
  month = {12},
  version = {v0.12},
  publisher = {IMSV / Tegrity.AI},
  note = {Current canonical English reading edition, adopted 7 December 2026. Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.pdf}
}

@misc{AbrilPalma2026P5R1,
  author = {Abril Palma, Iván},
  title = {Information Acquisition Frontiers for Safe and Effective Agentic Decisions},
  year = {2026},
  month = {12},
  version = {v0.13},
  publisher = {IMSV / Tegrity.AI},
  note = {Current canonical English reading edition, adopted 7 December 2026. Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.pdf}
}

@misc{AbrilPalma2026P6R2,
  author = {Abril Palma, Iván},
  title = {Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery},
  year = {2026},
  month = {12},
  version = {v0.14},
  publisher = {IMSV / Tegrity.AI},
  note = {Current canonical English reading edition, adopted 7 December 2026. Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf}
}

@misc{AbrilPalma2026P7R3,
  author = {Abril Palma, Iván},
  title = {Prospective Warning of Systemic Failures from Partial Evidence},
  year = {2026},
  month = {12},
  version = {v0.16},
  publisher = {IMSV / Tegrity.AI},
  note = {Current canonical English reading edition, adopted 7 December 2026. Research preprint. CC BY-SA 4.0.},
  url = {https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.pdf}
}


````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.

### QEA-T095-09 — Canonical file identities

**File:** `research/structural-awareness/publications/publication-manifest.json`. **Location:** Final existing manifest property and root closure; retain all earlier bytes and records.

**Before — full affected existing unit**

````````text
  "english_reading_editions": {
    "task": "QEA-T092",
    "date": "2026-12-06",
    "status": "applied_verified",
    "source_commit": "23ea0fb02b654f5676fa254c7b8af2dfaa20a3ab",
    "articles": [
      {
        "id": "P1",
        "version": "v1.14",
        "language": "en",
        "predecessor": "P1_Obstruction_and_Interface_Sufficiency_v1.13"
      },
      {
        "id": "P2",
        "version": "v0.17",
        "language": "en",
        "predecessor": "P2_From_Component_Validity_to_Decision_Validity_v0.16"
      },
      {
        "id": "P3",
        "version": "v0.19",
        "language": "en",
        "predecessor": "P3_Minimal_Requalification_QUBO_Ising_v0.18"
      },
      {
        "id": "P4",
        "version": "v0.18",
        "language": "en",
        "predecessor": "P4_Adaptive_Quantum_Assessment_Requalification_v0.17"
      },
      {
        "id": "A4-S1",
        "version": "v0.12",
        "language": "en",
        "predecessor": "A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.11"
      }
    ],
    "figure_labels": "32 diagrams translated through explicit label map; geometry and numerical meaning retained",
    "paragraph_correspondence": 1567,
    "verification": [
      {
        "id": "P1",
        "pages": 17,
        "figures": 6,
        "images_byte_exact": 0,
        "resampled": [
          {
            "figure": 1,
            "mae": 0.6116200633792497,
            "rms": 3.448148351067868
          },
          {
            "figure": 2,
            "mae": 0.42359432550644566,
            "rms": 2.7588313535598545
          },
          {
            "figure": 3,
            "mae": 0.6824905756764373,
            "rms": 3.483872077702562
          },
          {
            "figure": 4,
            "mae": 0.6853902204840758,
            "rms": 3.722351481478896
          },
          {
            "figure": 5,
            "mae": 0.5684221411717311,
            "rms": 3.370645429509844
          },
          {
            "figure": 6,
            "mae": 0.7532524349929002,
            "rms": 3.88372874096187
          }
        ],
        "tables": 2,
        "notes": 0,
        "math_objects": 0,
        "native_script_runs": 48,
        "body_sha256": "dda1baf4adf62c664e68ca41ca011ed940c3c326820d8d7bd3287e77a1caf2af",
        "exact_expected_English_body": true,
        "source_link_targets_unchanged": true,
        "source_math_and_notes_unchanged": true,
        "source_executable_exact": true,
        "execution_output": {
          "coarse": {
            "sufficient": false,
            "witness": [
              [
                0,
                0
              ],
              [
                0,
                1
              ]
            ]
          },
          "refined": {
            "sufficient": true,
            "decoder": [
              [
                [
                  0,
                  0
                ],
                0
              ],
              [
                [
                  0,
                  1
                ],
                1
              ],
              [
                [
                  1,
                  0
                ],
                0
              ],
              [
                [
                  1,
                  1
                ],
                1
              ]
            ]
          }
        },
        "overviews": [
          "P1_overview_1.jpg",
          "P1_overview_2.jpg",
          "P1_overview_3.jpg"
        ],
        "final_literal_symbol_check": true
      },
      {
        "id": "P2",
        "pages": 27,
        "figures": 7,
        "images_byte_exact": 0,
        "resampled": [
          {
            "figure": 1,
            "mae": 0.60718699643186,
            "rms": 3.4399771858617814
          },
          {
            "figure": 2,
            "mae": 0.7694234006734005,
            "rms": 3.796626515160913
          },
          {
            "figure": 3,
            "mae": 0.9036540985107422,
            "rms": 4.1532388740889115
          },
          {
            "figure": 4,
            "mae": 0.6506880657614483,
            "rms": 3.488824961702198
          },
          {
            "figure": 5,
            "mae": 0.6379407421462513,
            "rms": 3.413420832370816
          },
          {
            "figure": 6,
            "mae": 0.7012603591160221,
            "rms": 3.633881488272604
          },
          {
            "figure": 7,
            "mae": 0.6907621416844161,
            "rms": 3.7163862228659696
          }
        ],
        "tables": 5,
        "notes": 0,
        "math_objects": 0,
        "native_script_runs": 14,
        "body_sha256": "cabdd92e4f989d1e32283cf726d20a3bc2d1afdff460d6ee771f9836df37ecb8",
        "exact_expected_English_body": true,
        "source_link_targets_unchanged": true,
        "source_math_and_notes_unchanged": true,
        "source_executable_exact": true,
        "execution_output": {
          "conflicting_core": [
            0,
            1,
            2
          ],
          "repaired_common_witness": [
            "b"
          ]
        },
        "overviews": [
          "P2_overview_1.jpg",
          "P2_overview_2.jpg",
          "P2_overview_3.jpg",
          "P2_overview_4.jpg"
        ],
        "final_literal_symbol_check": true
      },
      {
        "id": "P3",
        "pages": 18,
        "figures": 6,
        "images_byte_exact": 0,
        "resampled": [
          {
            "figure": 1,
            "mae": 0.3570981025695801,
            "rms": 2.52899593885203
          },
          {
            "figure": 2,
            "mae": 0.31857917683710174,
            "rms": 2.552090586995306
          },
          {
            "figure": 3,
            "mae": 0.7416532508498954,
            "rms": 3.7867792374553115
          },
          {
            "figure": 4,
            "mae": 0.42859305950126264,
            "rms": 2.9161227002213423
          },
          {
            "figure": 5,
            "mae": 0.8696169853210449,
            "rms": 4.134864398711721
          },
          {
            "figure": 6,
            "mae": 0.5604197858265375,
            "rms": 3.2659953153339614
          }
        ],
        "tables": 2,
        "notes": 0,
        "math_objects": 0,
        "native_script_runs": 102,
        "body_sha256": "a4624e69e9b5a451f673d74f5a3191a5156ff61f60ac57df1cadb9134fa1f136",
        "exact_expected_English_body": true,
        "source_link_targets_unchanged": true,
        "source_math_and_notes_unchanged": true,
        "source_executable_exact": true,
        "execution_output": {
          "assignments": 128,
          "minimum": 5,
          "selected": [
            "Qc"
          ],
          "feasible_menus": [
            [
              [
                0,
                0,
                1
              ],
              5
            ],
            [
              [
                0,
                1,
                1
              ],
              8
            ],
            [
              [
                1,
                0,
                1
              ],
              8
            ],
            [
              [
                1,
                1,
                0
              ],
              6
            ],
            [
              [
                1,
                1,
                1
              ],
              11
            ]
          ]
        },
        "overviews": [
          "P3_overview_1.jpg",
          "P3_overview_2.jpg",
          "P3_overview_3.jpg"
        ],
        "final_literal_symbol_check": true
      },
      {
        "id": "P4",
        "pages": 17,
        "figures": 7,
        "images_byte_exact": 0,
        "resampled": [
          {
            "figure": 1,
            "mae": 0.4688783998842592,
            "rms": 3.0981808187684803
          },
          {
            "figure": 2,
            "mae": 0.7648064316137925,
            "rms": 3.861021626854625
          },
          {
            "figure": 3,
            "mae": 0.4135548232683714,
            "rms": 2.9631788819172002
          },
          {
            "figure": 4,
            "mae": 0.5205528593223906,
            "rms": 3.2862801651348015
          },
          {
            "figure": 5,
            "mae": 0.4452184903862624,
            "rms": 2.674035946182894
          },
          {
            "figure": 6,
            "mae": 0.623951203770413,
            "rms": 3.3376711013765
          },
          {
            "figure": 7,
            "mae": 0.7139226262516551,
            "rms": 3.71165948883934
          }
        ],
        "tables": 2,
        "notes": 0,
        "math_objects": 0,
        "native_script_runs": 25,
        "body_sha256": "989826d6a80cc1d24ff9bba9f2918ce3cfeee5c312e5cd4f2e26084be2d16cf9",
        "exact_expected_English_body": true,
        "source_link_targets_unchanged": true,
        "source_math_and_notes_unchanged": true,
        "source_executable_exact": true,
        "execution_output": {
          "last_certified_start_minutes": "9.362406",
          "start_at_9": true,
          "start_at_10": false
        },
        "overviews": [
          "P4_overview_1.jpg",
          "P4_overview_2.jpg",
          "P4_overview_3.jpg"
        ],
        "final_literal_symbol_check": true
      },
      {
        "id": "A4-S1",
        "pages": 15,
        "figures": 6,
        "images_byte_exact": 0,
        "resampled": [
          {
            "figure": 1,
            "mae": 0.5981242713236576,
            "rms": 3.37880006809182
          },
          {
            "figure": 2,
            "mae": 0.5296661972960113,
            "rms": 3.142524848049388
          },
          {
            "figure": 3,
            "mae": 0.47418208813460255,
            "rms": 3.0288281684682192
          },
          {
            "figure": 4,
            "mae": 0.5869378977074616,
            "rms": 3.359926651861354
          },
          {
            "figure": 5,
            "mae": 0.6900974755909558,
            "rms": 3.6692128318383452
          },
          {
            "figure": 6,
            "mae": 0.7066590382996633,
            "rms": 3.6959627253493395
          }
        ],
        "tables": 1,
        "notes": 0,
        "math_objects": 0,
        "native_script_runs": 0,
        "body_sha256": "821d4333de72399320da1e488165f0a99b645763f3a650d7d4495b65d6c9df2e",
        "exact_expected_English_body": true,
        "source_link_targets_unchanged": true,
        "source_math_and_notes_unchanged": true,
        "source_executable_exact": true,
        "execution_output": {
          "coherent_states": 48,
          "admissible_states": 8,
          "before": false,
          "after_requalification": true
        },
        "overviews": [
          "A4-S1_overview_1.jpg",
          "A4-S1_overview_2.jpg"
        ],
        "final_literal_symbol_check": true
      }
    ],
    "original_native_sources": "re-read and unchanged",
    "unaffected_articles": [
      "R1",
      "R2",
      "R3"
    ],
    "reviewer": "AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; serial same-agent review",
    "permission_scope": "English editions and public GitHub publication, as requested by Ivan; no external institutional submission"
  }
}

````````

**After — full proposed unit**

````````text
  "english_reading_editions": {
    "task": "QEA-T092",
    "date": "2026-12-06",
    "status": "applied_verified",
    "source_commit": "23ea0fb02b654f5676fa254c7b8af2dfaa20a3ab",
    "articles": [
      {
        "id": "P1",
        "version": "v1.14",
        "language": "en",
        "predecessor": "P1_Obstruction_and_Interface_Sufficiency_v1.13"
      },
      {
        "id": "P2",
        "version": "v0.17",
        "language": "en",
        "predecessor": "P2_From_Component_Validity_to_Decision_Validity_v0.16"
      },
      {
        "id": "P3",
        "version": "v0.19",
        "language": "en",
        "predecessor": "P3_Minimal_Requalification_QUBO_Ising_v0.18"
      },
      {
        "id": "P4",
        "version": "v0.18",
        "language": "en",
        "predecessor": "P4_Adaptive_Quantum_Assessment_Requalification_v0.17"
      },
      {
        "id": "A4-S1",
        "version": "v0.12",
        "language": "en",
        "predecessor": "A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.11"
      }
    ],
    "figure_labels": "32 diagrams translated through explicit label map; geometry and numerical meaning retained",
    "paragraph_correspondence": 1567,
    "verification": [
      {
        "id": "P1",
        "pages": 17,
        "figures": 6,
        "images_byte_exact": 0,
        "resampled": [
          {
            "figure": 1,
            "mae": 0.6116200633792497,
            "rms": 3.448148351067868
          },
          {
            "figure": 2,
            "mae": 0.42359432550644566,
            "rms": 2.7588313535598545
          },
          {
            "figure": 3,
            "mae": 0.6824905756764373,
            "rms": 3.483872077702562
          },
          {
            "figure": 4,
            "mae": 0.6853902204840758,
            "rms": 3.722351481478896
          },
          {
            "figure": 5,
            "mae": 0.5684221411717311,
            "rms": 3.370645429509844
          },
          {
            "figure": 6,
            "mae": 0.7532524349929002,
            "rms": 3.88372874096187
          }
        ],
        "tables": 2,
        "notes": 0,
        "math_objects": 0,
        "native_script_runs": 48,
        "body_sha256": "dda1baf4adf62c664e68ca41ca011ed940c3c326820d8d7bd3287e77a1caf2af",
        "exact_expected_English_body": true,
        "source_link_targets_unchanged": true,
        "source_math_and_notes_unchanged": true,
        "source_executable_exact": true,
        "execution_output": {
          "coarse": {
            "sufficient": false,
            "witness": [
              [
                0,
                0
              ],
              [
                0,
                1
              ]
            ]
          },
          "refined": {
            "sufficient": true,
            "decoder": [
              [
                [
                  0,
                  0
                ],
                0
              ],
              [
                [
                  0,
                  1
                ],
                1
              ],
              [
                [
                  1,
                  0
                ],
                0
              ],
              [
                [
                  1,
                  1
                ],
                1
              ]
            ]
          }
        },
        "overviews": [
          "P1_overview_1.jpg",
          "P1_overview_2.jpg",
          "P1_overview_3.jpg"
        ],
        "final_literal_symbol_check": true
      },
      {
        "id": "P2",
        "pages": 27,
        "figures": 7,
        "images_byte_exact": 0,
        "resampled": [
          {
            "figure": 1,
            "mae": 0.60718699643186,
            "rms": 3.4399771858617814
          },
          {
            "figure": 2,
            "mae": 0.7694234006734005,
            "rms": 3.796626515160913
          },
          {
            "figure": 3,
            "mae": 0.9036540985107422,
            "rms": 4.1532388740889115
          },
          {
            "figure": 4,
            "mae": 0.6506880657614483,
            "rms": 3.488824961702198
          },
          {
            "figure": 5,
            "mae": 0.6379407421462513,
            "rms": 3.413420832370816
          },
          {
            "figure": 6,
            "mae": 0.7012603591160221,
            "rms": 3.633881488272604
          },
          {
            "figure": 7,
            "mae": 0.6907621416844161,
            "rms": 3.7163862228659696
          }
        ],
        "tables": 5,
        "notes": 0,
        "math_objects": 0,
        "native_script_runs": 14,
        "body_sha256": "cabdd92e4f989d1e32283cf726d20a3bc2d1afdff460d6ee771f9836df37ecb8",
        "exact_expected_English_body": true,
        "source_link_targets_unchanged": true,
        "source_math_and_notes_unchanged": true,
        "source_executable_exact": true,
        "execution_output": {
          "conflicting_core": [
            0,
            1,
            2
          ],
          "repaired_common_witness": [
            "b"
          ]
        },
        "overviews": [
          "P2_overview_1.jpg",
          "P2_overview_2.jpg",
          "P2_overview_3.jpg",
          "P2_overview_4.jpg"
        ],
        "final_literal_symbol_check": true
      },
      {
        "id": "P3",
        "pages": 18,
        "figures": 6,
        "images_byte_exact": 0,
        "resampled": [
          {
            "figure": 1,
            "mae": 0.3570981025695801,
            "rms": 2.52899593885203
          },
          {
            "figure": 2,
            "mae": 0.31857917683710174,
            "rms": 2.552090586995306
          },
          {
            "figure": 3,
            "mae": 0.7416532508498954,
            "rms": 3.7867792374553115
          },
          {
            "figure": 4,
            "mae": 0.42859305950126264,
            "rms": 2.9161227002213423
          },
          {
            "figure": 5,
            "mae": 0.8696169853210449,
            "rms": 4.134864398711721
          },
          {
            "figure": 6,
            "mae": 0.5604197858265375,
            "rms": 3.2659953153339614
          }
        ],
        "tables": 2,
        "notes": 0,
        "math_objects": 0,
        "native_script_runs": 102,
        "body_sha256": "a4624e69e9b5a451f673d74f5a3191a5156ff61f60ac57df1cadb9134fa1f136",
        "exact_expected_English_body": true,
        "source_link_targets_unchanged": true,
        "source_math_and_notes_unchanged": true,
        "source_executable_exact": true,
        "execution_output": {
          "assignments": 128,
          "minimum": 5,
          "selected": [
            "Qc"
          ],
          "feasible_menus": [
            [
              [
                0,
                0,
                1
              ],
              5
            ],
            [
              [
                0,
                1,
                1
              ],
              8
            ],
            [
              [
                1,
                0,
                1
              ],
              8
            ],
            [
              [
                1,
                1,
                0
              ],
              6
            ],
            [
              [
                1,
                1,
                1
              ],
              11
            ]
          ]
        },
        "overviews": [
          "P3_overview_1.jpg",
          "P3_overview_2.jpg",
          "P3_overview_3.jpg"
        ],
        "final_literal_symbol_check": true
      },
      {
        "id": "P4",
        "pages": 17,
        "figures": 7,
        "images_byte_exact": 0,
        "resampled": [
          {
            "figure": 1,
            "mae": 0.4688783998842592,
            "rms": 3.0981808187684803
          },
          {
            "figure": 2,
            "mae": 0.7648064316137925,
            "rms": 3.861021626854625
          },
          {
            "figure": 3,
            "mae": 0.4135548232683714,
            "rms": 2.9631788819172002
          },
          {
            "figure": 4,
            "mae": 0.5205528593223906,
            "rms": 3.2862801651348015
          },
          {
            "figure": 5,
            "mae": 0.4452184903862624,
            "rms": 2.674035946182894
          },
          {
            "figure": 6,
            "mae": 0.623951203770413,
            "rms": 3.3376711013765
          },
          {
            "figure": 7,
            "mae": 0.7139226262516551,
            "rms": 3.71165948883934
          }
        ],
        "tables": 2,
        "notes": 0,
        "math_objects": 0,
        "native_script_runs": 25,
        "body_sha256": "989826d6a80cc1d24ff9bba9f2918ce3cfeee5c312e5cd4f2e26084be2d16cf9",
        "exact_expected_English_body": true,
        "source_link_targets_unchanged": true,
        "source_math_and_notes_unchanged": true,
        "source_executable_exact": true,
        "execution_output": {
          "last_certified_start_minutes": "9.362406",
          "start_at_9": true,
          "start_at_10": false
        },
        "overviews": [
          "P4_overview_1.jpg",
          "P4_overview_2.jpg",
          "P4_overview_3.jpg"
        ],
        "final_literal_symbol_check": true
      },
      {
        "id": "A4-S1",
        "pages": 15,
        "figures": 6,
        "images_byte_exact": 0,
        "resampled": [
          {
            "figure": 1,
            "mae": 0.5981242713236576,
            "rms": 3.37880006809182
          },
          {
            "figure": 2,
            "mae": 0.5296661972960113,
            "rms": 3.142524848049388
          },
          {
            "figure": 3,
            "mae": 0.47418208813460255,
            "rms": 3.0288281684682192
          },
          {
            "figure": 4,
            "mae": 0.5869378977074616,
            "rms": 3.359926651861354
          },
          {
            "figure": 5,
            "mae": 0.6900974755909558,
            "rms": 3.6692128318383452
          },
          {
            "figure": 6,
            "mae": 0.7066590382996633,
            "rms": 3.6959627253493395
          }
        ],
        "tables": 1,
        "notes": 0,
        "math_objects": 0,
        "native_script_runs": 0,
        "body_sha256": "821d4333de72399320da1e488165f0a99b645763f3a650d7d4495b65d6c9df2e",
        "exact_expected_English_body": true,
        "source_link_targets_unchanged": true,
        "source_math_and_notes_unchanged": true,
        "source_executable_exact": true,
        "execution_output": {
          "coherent_states": 48,
          "admissible_states": 8,
          "before": false,
          "after_requalification": true
        },
        "overviews": [
          "A4-S1_overview_1.jpg",
          "A4-S1_overview_2.jpg"
        ],
        "final_literal_symbol_check": true
      }
    ],
    "original_native_sources": "re-read and unchanged",
    "unaffected_articles": [
      "R1",
      "R2",
      "R3"
    ],
    "reviewer": "AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206; serial same-agent review",
    "permission_scope": "English editions and public GitHub publication, as requested by Ivan; no external institutional submission"
  },
  "current_canonical_english_editions": {
    "adopted": "2026-12-07",
    "owner": "Iván Abril Palma",
    "task": "QEA-T095",
    "language": "en",
    "edition": "Claude readable editions",
    "index": "PUBLICATIONS.md#current-english-editions",
    "main_articles": 7,
    "supplement": "A4-S1 is the supplement to P4",
    "source_cut": "441bd83366a4f01ed2730c1f20ecebf3874da0f0",
    "authority": "This block identifies the current canonical English files. Earlier article, Drive and file records above retain their historical source identities.",
    "articles": [
      {
        "id": "P1",
        "title": "The Obstruction Theorem and Interface Sufficiency under Context Change",
        "version": "v1.14",
        "pdf": "readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.pdf",
        "docx": "readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.docx"
      },
      {
        "id": "P2",
        "title": "From Component Validity to Decision Validity",
        "version": "v0.17",
        "pdf": "readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.pdf",
        "docx": "readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.docx"
      },
      {
        "id": "P3",
        "title": "From Obstruction to Minimum Requalification — QUBO/Ising",
        "version": "v0.19",
        "pdf": "readable-edition/P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.pdf",
        "docx": "readable-edition/P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.docx"
      },
      {
        "id": "P4",
        "title": "Adaptive Requalification of Quantum Assessment under Context Change",
        "version": "v0.18",
        "pdf": "readable-edition/P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.pdf",
        "docx": "readable-edition/P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.docx"
      },
      {
        "id": "A4-S1",
        "title": "Local Compatibility, Global Admissibility and Requalification — UC21 Supplement",
        "version": "v0.12",
        "pdf": "readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.pdf",
        "docx": "readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.docx"
      },
      {
        "id": "P5-R1",
        "title": "Information Acquisition Frontiers for Safe and Effective Agentic Decisions",
        "version": "v0.13",
        "pdf": "readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.pdf",
        "docx": "readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.docx"
      },
      {
        "id": "P6-R2",
        "title": "Effective Human Contribution in Agentic Systems: Capacity, Evidence and Architectural Recovery",
        "version": "v0.14",
        "pdf": "readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf",
        "docx": "readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.docx"
      },
      {
        "id": "P7-R3",
        "title": "Prospective Warning of Systemic Failures from Partial Evidence",
        "version": "v0.16",
        "pdf": "readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.pdf",
        "docx": "readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.docx"
      }
    ],
    "files": [
      {
        "file": "readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.docx",
        "bytes": 1696845,
        "sha256": "439da97e35b31b8f265112f4b613a5ce75a111b8785902622f0e42cfc9a4440a",
        "git_blob": "02a3e60dddddb57b18ff85406ce0f7e86a61514d"
      },
      {
        "file": "readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.pdf",
        "bytes": 1232147,
        "sha256": "6a7b78cf23cd8b61172c8615a9e60b4a7c561798d66cd9e4dfa0ef499b737bbc",
        "git_blob": "9c9c76a2bc890ae35b392996ddebbd5e0bc52c06"
      },
      {
        "file": "readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.docx",
        "bytes": 3061391,
        "sha256": "e1e8d98c4d9aeba58465d26b284594e6ea5909ae8f9b4514b408a3f0acad9d42",
        "git_blob": "f0caec06860990418491aeecd2d32c5697f18c28"
      },
      {
        "file": "readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.pdf",
        "bytes": 1478450,
        "sha256": "e411391bc5cc691dce2002bc61cd3d999f570d94e204690b8e19d0c47cfdcd0a",
        "git_blob": "d47541826d32794b1cdf396070bafd047490e040"
      },
      {
        "file": "readable-edition/P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.docx",
        "bytes": 1628842,
        "sha256": "7dfe14be58e9d61b4ef2a3c79d482a7b308c9652078607afe0bdf207640ee8a1",
        "git_blob": "2635233074d6e1c27d2cabf7bc95700844f8a576"
      },
      {
        "file": "readable-edition/P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.pdf",
        "bytes": 1192470,
        "sha256": "63336b3b3bb85cf90a8709f4aac67db41a6fc110120d66679388e4e057b7d926",
        "git_blob": "4cc452f612136f39419897547386aa691c40cc28"
      },
      {
        "file": "readable-edition/P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.docx",
        "bytes": 4034538,
        "sha256": "6cd3a73e692199ef42c5305ac3ae00e175e094f5d7379672ccb7e2e053a76fc4",
        "git_blob": "8b65873f53ae76c317e924bb96747e9940483d90"
      },
      {
        "file": "readable-edition/P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.pdf",
        "bytes": 1355328,
        "sha256": "29b69c124c6accb0ad35e140af40789e1f62c81c1b0a09c85093b25e7e4bed18",
        "git_blob": "500e02516555a6e48a8c64e24d92784e756f2360"
      },
      {
        "file": "readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.docx",
        "bytes": 2318884,
        "sha256": "57174bb562c57ba531b5baf048d5abf696751d25f32616ae39a77fad8a77fdfa",
        "git_blob": "ee498ab471ac51cee5124de94b56521adac4faa7"
      },
      {
        "file": "readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.pdf",
        "bytes": 1135513,
        "sha256": "3f0ba74753411137c34b5e4284db6274ea077b4d8bd85602a8939a24de595c85",
        "git_blob": "92444ef59cce82e86f3a6f98abd34ab1e39ff8cd"
      },
      {
        "file": "readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.docx",
        "bytes": 869058,
        "sha256": "c66645f032629806e02bd06e7ee30204f4dd4c83b1df242e1067d3e04a2d4b90",
        "git_blob": "3ced8efa81307b9ee40a5e30e86c1f633fd29c25"
      },
      {
        "file": "readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.pdf",
        "bytes": 811395,
        "sha256": "637661ca30fb60594e066d5e529a9f90ff091048b1aec2b5434e2a440b656ef7",
        "git_blob": "a39352fa4db586ff373453ca6bdf4da0db884716"
      },
      {
        "file": "readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.docx",
        "bytes": 1775523,
        "sha256": "5004858e41d17581bd6b80b6a4d4f87b89b3ababbdeccaac32bac8189acd0786",
        "git_blob": "56ad3cd237b60c192a775c776d55088ae71dbe17"
      },
      {
        "file": "readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf",
        "bytes": 924678,
        "sha256": "be7e80acf9c2d317f4084d7014fe1ad18784cba42326899ddf7c1a550037f2ec",
        "git_blob": "62e95a6e1677b6c669206f57e476496f3089226c"
      },
      {
        "file": "readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.docx",
        "bytes": 3738142,
        "sha256": "6eb49d24c0bb02385144df778bb34bdc6ece13c0076c944da3bcbc277c2c4da3",
        "git_blob": "807a6ad9f960a625b1c936631f4c6c77c919b483"
      },
      {
        "file": "readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.pdf",
        "bytes": 1391328,
        "sha256": "df159def8e585a2fa85acf0b0f37b1dc145646c793372104487b5103b9c6853d",
        "git_blob": "73ab82e915f48f952ae121c70e29bbf98419af51"
      }
    ],
    "precision_restorations": {
      "P1": {
        "CL_P1_01": "Applied in this wave to paragraph28; matches author caption.",
        "CL_P1_02": "Already restored in 441bd83366a4f01ed2730c1f20ecebf3874da0f0; retained.",
        "CL_P1_03": "Already restored in 441bd83366a4f01ed2730c1f20ecebf3874da0f0; retained.",
        "other_Claude_restorations": "All 14 later P1 restorations retained.",
        "verification": "Only paragraph28 changed relative to source_cut; every other DOCX part identical. PDF17 pages: zero pixel difference outside the caption region; link targets unchanged."
      }
    }
  }
}

````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.

### QEA-T095-10 — 05AA single pointer

**File:** `research/ecosystem-awareness/fg-tida/provenance/05AA_FG_TIDA_PUBLIC_HISTORY_AND_INTERFACE_EVIDENCE_v0.1_DRAFT.md`. **Location:** Opening title and reading route; insert one canonical publications pointer. Preserve the following body.

**Before — full affected existing unit**

````````text
# 05AA — Tegrity.AI contribution record in FG-TIDA

**Editorial reading path:** [English source: the architectural impact from first comment to proposed Working Group](./05AA_TEGRITY_FG_TIDA_ARCHITECTURAL_IMPACT_READING_EDITION_2026-12-06.md) · [designed PDF, readable in GitHub](./05AA_TEGRITY_FG_TIDA_ARCHITECTURAL_IMPACT_READING_EDITION_2026-12-06.pdf) · [149 dated Tegrity.AI entries](./FG_TIDA_TEGRITY_PUBLIC_SEQUENCE_2026-08-29_TO_2026-12-05.md).


````````

**After — full proposed unit**

````````text
# 05AA — Tegrity.AI contribution record in FG-TIDA

**Editorial reading path:** [English source: the architectural impact from first comment to proposed Working Group](./05AA_TEGRITY_FG_TIDA_ARCHITECTURAL_IMPACT_READING_EDITION_2026-12-06.md) · [designed PDF, readable in GitHub](./05AA_TEGRITY_FG_TIDA_ARCHITECTURAL_IMPACT_READING_EDITION_2026-12-06.pdf) · [149 dated Tegrity.AI entries](./FG_TIDA_TEGRITY_PUBLIC_SEQUENCE_2026-08-29_TO_2026-12-05.md).

**Research papers:** [Seven current English articles and the P4 supplement](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md#current-english-editions).


````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.

### QEA-T095-11 — 05AA current paper routes

**File:** `research/ecosystem-awareness/fg-tida/provenance/05AA_TEGRITY_FG_TIDA_ARCHITECTURAL_IMPACT_READING_EDITION_2026-12-06.md`. **Location:** Existing research table and its introduction, on PR109 branch. Keep filed-input table and all other text exact.

**Before — full affected existing unit**

````````text
## Publications and filed inputs

The research labels P1–P7 below are **Tegrity.AI's seven main papers**; the P1–P5 in the second table are **five FG-TIDA DataTracker inputs**. They serve different roles. Current public reading editions are listed in the [publications index](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md).

| Research line | What it contributes |
| --- | --- |
| [P1 v1.5 · interface sufficiency](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P1_Obstruction_and_Interface_Sufficiency_v1.5.pdf) | The distinctions that a handoff must preserve for a receiving operation. |
| [P2 v0.8 · decision validity](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P2_From_Component_Validity_to_Decision_Validity_v0.8.pdf) | How valid component results become a positioned decision product. |
| [P3 v0.10 · minimal requalification](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P3_Minimal_Requalification_QUBO_Ising_v0.10.pdf) | A finite selection of questions that cover missing distinctions. |
| [P4 v0.9 · certificates under change](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P4_Adaptive_Quantum_Assessment_Requalification_v0.9.pdf) | Conditions for preserving or rebuilding assessment evidence. |
| [A4-S1 v0.4 · UC21 supplement](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.4.pdf) | A worked case where local compatibility does not warrant joint use. |
| [P5/R1 v0.6 · information acquisition](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P5-R1_Information_Acquisition_Frontiers_v0.6.pdf) | Information, cost, risk and delivery frontiers. |
| [P6/R2 v0.7 · human contribution](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P6-R2_Effective_Human_Contribution_v0.7.pdf) | Effective capacity, evidence of contribution and architectural recovery. |
| [P7/R3 v0.8 · prospective warning](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/P7-R3_Prospective_Warning_Frontiers_v0.8.pdf) | Partial evidence, early warning and a qualified opportunity to respond. |
````````

**After — full proposed unit**

````````text
## Publications and filed inputs

The research labels P1–P7 below are **Tegrity.AI's seven main papers**; the P1–P5 in the second table are **five FG-TIDA DataTracker inputs**. They serve different roles. Current canonical English editions are listed in the [publications index](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/PUBLICATIONS.md).

| Research line | What it contributes |
| --- | --- |
| [P1 v1.14 · interface sufficiency](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P1_Obstruction_and_Interface_Sufficiency_v1.14_Readable.pdf) | The distinctions that a handoff must preserve for a receiving operation. |
| [P2 v0.17 · decision validity](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P2_From_Component_Validity_to_Decision_Validity_v0.17_Readable.pdf) | How valid component results become a positioned decision product. |
| [P3 v0.19 · minimal requalification](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P3_Minimal_Requalification_QUBO_Ising_v0.19_Readable.pdf) | A finite selection of questions that cover missing distinctions. |
| [P4 v0.18 · certificates under change](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P4_Adaptive_Quantum_Assessment_Requalification_v0.18_Readable.pdf) | Conditions for preserving or rebuilding assessment evidence. |
| [A4-S1 v0.12 · UC21 supplement](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/A4-S1_Local_Compatibility_Global_Admissibility_UC21_v0.12_Readable.pdf) | A worked case where local compatibility does not warrant joint use. |
| [P5/R1 v0.13 · information acquisition](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P5-R1_Information_Acquisition_Frontiers_v0.13_Readable.pdf) | Information, cost, risk and delivery frontiers. |
| [P6/R2 v0.14 · human contribution](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P6-R2_Effective_Human_Contribution_v0.14_Readable.pdf) | Effective capacity, evidence of contribution and architectural recovery. |
| [P7/R3 v0.16 · prospective warning](https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/readable-edition/P7-R3_Prospective_Warning_Frontiers_v0.16_Readable.pdf) | Partial evidence, early warning and a qualified opportunity to respond. |
````````

**Verification:** match the literal source once at the stated location; preserve every other byte/body; resolve each current URL and register its actual file identity. Role-only wrappers retain their exact prior content. For the two index wrappers, append `\n</details>\n` at file end to close the shown opening. No scientific claim is added.
