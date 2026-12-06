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


## Edición de fluidez y comprensión — QEA-T083

Revisión para un lector que llega por primera vez. Se conserva el idioma del artículo. La intervención separa pregunta, definición, resultado y consecuencia; explica términos al introducirlos y organiza ejemplos y conexiones con fuentes en párrafos legibles. Las pruebas, fórmulas, resultados numéricos, figuras, tablas, notas y referencias siguen siendo parte íntegra del manuscrito.

Fuente literal: [v0.10](https://docs.google.com/document/d/1uIe0JJF4D30zR0Y_ShZpwhe9b9JHgqaaPYuimwzrAcQ/edit), publicada en el commit 18b44f33ce2fc4338f529e0267674aec9b2698f8. Se trabaja sobre una edición sucesora v0.11; el predecesor permanece íntegro. Revisor: AGENT-IVAN-CODEX-QEA-READABILITY-20261206, mismo agente, revisión serial. Instrucción de Iván: mejorar fluidez y legibilidad sin perder ni diluir la información; autorización vigente de incorporar y publicar.

Prioridad: Primera. Tanda: edición integral de lectura. Impacto: comprensión más directa del argumento y del uso de cada resultado. Riesgo: Bajo, limitado a formulaciones de prosa; se cotejan las condiciones y la atribución. Esfuerzo: Alto, por la lectura por secciones y la verificación de los ocho documentos y sus exportaciones. Estado: pares preparados, incorporación autorizada en curso.

### READ-P2-01

Ubicación: párrafo fuente 19, índices nativos 2280–2824; fuente v0.10.

Texto antes — viejo literal completo:

```text
Dos referencias pueden ser auténticas, actuales y correctas y dejar de constituir corroboración independiente cuando se descubre que proceden de una misma fuente. El cambio no obliga a declarar falsas las referencias. Obliga a revisar la conclusión que el receptor apoyaba en su combinación. Del mismo modo, una evaluación puede conservar su resultado histórico mientras una nueva finalidad, una dependencia externa o una capacidad de respuesta distinta cambia lo que permite hacer ahora. Éste es el objeto de la cualificación receptora. [1,8]
```

Texto después — propuesto completo:

```text
Dos referencias pueden ser auténticas, actuales y correctas. Si después se descubre que proceden de una misma fuente, dejan de aportar corroboración independiente. No hay que declararlas falsas: hay que revisar la conclusión que se apoyaba en su combinación.
Algo parecido ocurre cuando una evaluación conserva su resultado histórico, pero cambian la finalidad, una dependencia externa o la capacidad de respuesta. La cualificación receptora comprueba qué uso permite ese resultado ahora. [1,8]
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-02

Ubicación: párrafo fuente 20, índices nativos 2824–3306; fuente v0.10.

Texto antes — viejo literal completo:

```text
EA propone producir una posición receptora cualificada: una declaración atribuida y delimitada de la operación, la pregunta, los resultados utilizados y su alcance, las relaciones materiales entre ellos, las condiciones que sostienen la conclusión, los aspectos no establecidos, la ventana útil y la ruta de revisión. La fuente conserva la propiedad de su resultado; el receptor asume el significado de su uso conjunto; la autoridad competente conserva la decisión sobre la acción.
```

Texto después — propuesto completo:

```text
El producto propuesto por EA es una posición receptora cualificada: una declaración atribuida que permite entender y revisar la decisión. Identifica la operación y la pregunta, los resultados utilizados y su alcance, las relaciones materiales entre ellos y las condiciones que sostienen la conclusión. También registra lo no establecido, la ventana útil y la ruta de revisión.
Las responsabilidades quedan separadas: la fuente conserva la propiedad de su resultado; el receptor responde del significado de su uso conjunto; y la autoridad competente decide sobre la acción.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-03

Ubicación: párrafo fuente 21, índices nativos 3306–3807; fuente v0.10.

Texto antes — viejo literal completo:

```text
El diferencial tiene dos dimensiones inseparables. La primera es composicional: lo que cada pieza acredita no determina automáticamente lo que acreditan juntas. La segunda es prospectiva: un sistema preparado para el caso conocido necesita una capacidad general para reconocer cuándo el siguiente contexto deja sin fundamento una inferencia previa. La preparación específica posterior y la capacidad general disponible antes del cambio deben distinguirse, tanto en las pruebas como en su coste. [2–4]
```

Texto después — propuesto completo:

```text
El diferencial tiene dos dimensiones. La composicional pregunta qué puede concluirse al reunir las piezas: lo que cada una acredita no determina automáticamente lo que acreditan juntas. La prospectiva pregunta si el sistema reconocerá que un contexto posterior deja sin fundamento una inferencia previa.
Para comprobar ambas se distingue la reparación preparada después de conocer el caso de la capacidad general que ya estaba disponible antes del cambio. La prueba y el coste deben registrar esa diferencia. [2–4]
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-04

Ubicación: párrafo fuente 24, índices nativos 4358–4813; fuente v0.10.

Texto antes — viejo literal completo:

```text
El corte documental es el 5 de diciembre de 2026. La unidad de comparación es la obligación técnica especificada por un documento, sección, entregable o discusión identificable. Se distinguen norma publicada, RFC informativo, borrador de trabajo, propuesta de charter, discusión, marco de gestión e investigación. El alcance público de una norma permite comparar su objeto; no autoriza a atribuir a cláusulas no consultadas una obligación o una ausencia.
```

Texto después — propuesto completo:

```text
La comparación utiliza el corte documental del 5 de diciembre de 2026. Examina obligaciones técnicas que puedan localizarse en un documento, sección, entregable o discusión identificable. Conserva el estado de cada fuente: norma publicada, RFC informativo, borrador, propuesta de charter, discusión, marco de gestión o investigación.
El alcance público de una norma permite comparar su objeto. Las cláusulas no consultadas permanecen sin determinar: no se les atribuye una obligación ni su ausencia.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-05

Ubicación: párrafo fuente 25, índices nativos 4813–5402; fuente v0.10.

Texto antes — viejo literal completo:

```text
La comparación pregunta: qué objeto se produce; quién lo cualifica; qué conclusión permite al receptor; qué relaciones necesita para su uso conjunto; qué cambio obliga a revisar esa conclusión; y qué prueba comprueba esa obligación. Se registra como cobertura explícita lo que la fuente especifica; como cobertura parcial lo que ofrece piezas reutilizables; como interfaz abierta lo que la propia fuente remite a comparación; y como incremento propuesto la obligación que este artículo formula. Estas categorías evitan confundir compatibilidad de transporte con responsabilidad semántica.
```

Texto después — propuesto completo:

```text
La comparación sigue la ruta hasta el receptor. Para cada fuente pregunta qué objeto produce, quién lo cualifica, qué conclusión permite, qué relaciones necesita al combinarlo con otros resultados, qué cambio exige revisión y cómo se prueba esa obligación.
Se llama cobertura explícita a lo que la fuente especifica; cobertura parcial a las piezas reutilizables que ofrece; interfaz abierta a la comparación que la propia fuente deja planteada; e incremento propuesto a la obligación formulada aquí. Poder transportar dos resultados no establece todavía quién justifica el significado de usarlos juntos.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-06

Ubicación: párrafo fuente 62, índices nativos 8235–8881; fuente v0.10.

Texto antes — viejo literal completo:

```text
SA-O2 establece una separación precisa: si un reporte elimina una distinción necesaria para una pregunta posterior, ningún decodificador de ese reporte separará los estados que ya hizo indistinguibles; un soporte que la conserve puede hacerlo cuando admite una lectura efectiva. SA-O4 caracteriza cuándo un criterio certificado permite evitar comprobaciones conservando la decisión y con ahorro neto, incluyendo el coste de descubrir, instalar y renovar el criterio. SA-O5 construye revisión de estado de reglas e interpretación durante la ejecución. Son resultados condicionales con objeto definido, no una promesa de información ilimitada. [3]
```

Texto después — propuesto completo:

```text
Tres resultados del corpus explican el fundamento. SA-O2 estudia la información perdida: si un reporte elimina una distinción que necesita una pregunta posterior, ningún decodificador del reporte vuelve a separar esos estados. Un soporte que conserve la distinción sí puede servir, si permite leerla efectivamente.
SA-O4 estudia el trabajo que se puede evitar: caracteriza cuándo un criterio certificado conserva la decisión y produce ahorro neto, contando su descubrimiento, instalación y renovación. SA-O5 estudia cómo revisar durante la ejecución el estado de las reglas y su interpretación. Cada resultado declara su objeto y sus condiciones; ninguno presupone información ilimitada. [3]
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-07

Ubicación: párrafo fuente 66, índices nativos 10131–10675; fuente v0.10.

Texto antes — viejo literal completo:

```text
En la trayectoria R2/freeze/R3, la solución convencional puede configurarse y repararse hasta demostrar que resuelve el contexto conocido. Esa igualdad es una base útil. Se fijan después configuración, defensas, fuentes, permisos, recursos y adaptación de ambos participantes, y se introduce un cambio material posterior conforme al contrato de prueba. EA debe demostrar que su mecanismo general reconoce la pérdida de fundamento y dirige una recualificación con información legítima, sin recibir anticipadamente la reparación de ese caso. [2]
```

Texto después — propuesto completo:

```text
La trayectoria R2/freeze/R3 empieza por un caso conocido. La solución convencional puede configurarse y repararse hasta demostrar que lo resuelve; alcanzar esa igualdad sirve como base de comparación.
Después se fijan la configuración, las defensas, las fuentes, los permisos, los recursos y la adaptación de ambos participantes. Se introduce entonces un cambio material permitido por el contrato de prueba. EA debe mostrar que su mecanismo general reconoce qué perdió fundamento y dirige la recualificación con información legítima, sin recibir por adelantado la reparación del nuevo caso. [2]
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-08

Ubicación: párrafo fuente 67, índices nativos 10675–11219; fuente v0.10.

Texto antes — viejo literal completo:

```text
Una solución construida tras conocer el cambio demuestra reparabilidad retrospectiva. No demuestra que la misma capacidad estuviera disponible antes ni que su preparación fuera gratuita. Un nuevo parche abre otra preparación y otro freeze. La comparación debe registrar por separado la eficacia en el caso conocido, la respuesta prospectiva y el coste acumulado. Si una arquitectura convencional ya incorpora la misma función general, se acredita esa capacidad y su coste: se compara la responsabilidad implementada, no el nombre del producto.
```

Texto después — propuesto completo:

```text
Una solución construida después de conocer un cambio demuestra que ese caso se puede reparar. Para demostrar capacidad prospectiva hay que comprobar qué estaba disponible antes del cambio y cuánto costó prepararlo. Cada parche nuevo abre otra preparación y otro freeze.
La comparación registra por separado el éxito en el caso conocido, la respuesta al cambio posterior y el coste acumulado. Si una arquitectura convencional ya ofrece la misma función general, se le reconoce esa capacidad y su coste. Se compara lo implementado, cualquiera que sea el nombre del producto.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-09

Ubicación: párrafo fuente 75, índices nativos 14122–14606; fuente v0.10.

Texto antes — viejo literal completo:

```text
La posición receptora adjunta este conflicto a las mismas versiones y pregunta que cualifica. La autoridad responsable puede entonces coordinar plazos, habilitar una ruta conforme o revisar la especificación mediante su procedimiento competente. Cada alternativa vuelve a comprobarse contra el resultado y los controles vigentes. El valor arquitectónico es localizar la incompatibilidad y su ámbito de reparación, en vez de añadir otra aprobación que tampoco produce una trayectoria.
```

Texto después — propuesto completo:

```text
El receptor vincula el conflicto con la misma pregunta y las mismas versiones que está cualificando. Con ese diagnóstico, la autoridad responsable puede coordinar plazos, habilitar una ruta conforme o revisar la especificación por el procedimiento competente.
Cada alternativa se comprueba de nuevo contra el resultado requerido y los controles vigentes. El valor arquitectónico está en localizar qué exigencias impiden la entrega y dónde puede repararse la incompatibilidad.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-10

Ubicación: párrafo fuente 101, índices nativos 21909–22467; fuente v0.10.

Texto antes — viejo literal completo:

```text
Los ToR de FG-TIDA incluyen terminología, hoja de ruta, casos, criterios de evaluación y benchmarks, arquitecturas, ciclo de vida de confianza y metadatos. Esa combinación permite proponer un contrato de cualificación receptora y perfiles de evaluación. No concede por sí misma un grupo ni amplía el mandato hacia gobernanza general de IA, protocolos agénticos o asuntos ya atendidos por otros grupos ITU-T. El encaje de una línea cuántica se formula aquí como aseguramiento del uso de resultados, con coordinación de los trabajos cuánticos pertinentes. [9]
```

Texto después — propuesto completo:

```text
Los ToR de FG-TIDA abarcan terminología, hoja de ruta, casos, criterios de evaluación y benchmarks, arquitecturas, ciclo de vida de confianza y metadatos. Ese conjunto permite proponer un contrato de cualificación receptora y perfiles para evaluarlo.
El mandato no concede por sí mismo un grupo ni se amplía aquí a gobernanza general de IA, protocolos agénticos o asuntos atendidos por otros grupos ITU-T. La línea cuántica se plantea como aseguramiento del uso de resultados, coordinada con los trabajos cuánticos pertinentes. [9]
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-11

Ubicación: párrafo fuente 170, índices nativos 29997–30462; fuente v0.10.

Texto antes — viejo literal completo:

```text
EA propone un contrato operativo interoperable para esa realización: qué pregunta se cualifica; qué dependencias sostienen su conclusión; qué cambio obliga a revisar; qué resultado sigue siendo utilizable; y qué respuesta está disponible dentro del plazo. Su contribución normativa puede ser un perfil técnico compatible con esos marcos. No sustituye sus procesos de gobierno ni deriva una conclusión de responsabilidad jurídica de una clasificación de ingeniería.
```

Texto después — propuesto completo:

```text
EA propone concretar esos marcos mediante un contrato operativo interoperable. El contrato identifica qué pregunta se cualifica, qué dependencias sostienen la conclusión, qué cambio exige revisarla, qué resultado sigue siendo utilizable y qué respuesta puede completarse dentro del plazo.
Un perfil técnico así puede ser compatible con los marcos de gestión. Conserva sus procesos de gobierno y distingue la clasificación de ingeniería de una conclusión sobre responsabilidad jurídica.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-12

Ubicación: párrafo fuente 171, índices nativos 30462–30859; fuente v0.10.

Texto antes — viejo literal completo:

```text
El valor empresarial corresponde a la misma distinción: evitar continuidad injustificada, reducir pausas generales, orientar la adquisición de evidencia que cambia la decisión y conservar lo ya respaldado. Esos efectos se medirán junto con la carga de cualificación. Pedir más datos o más intervención humana sin relevancia ni capacidad comprobada puede aumentar el coste sin mejorar la decisión.
```

Texto después — propuesto completo:

```text
Para una organización, el beneficio buscado es evitar que continúe una operación sin justificación, reducir pausas generales, obtener la evidencia que cambia la decisión y conservar lo que ya está respaldado. Esos efectos se medirán junto con el trabajo que cuesta cualificar el uso.
Pedir más datos o intervención humana sólo ayuda si son pertinentes y existe capacidad para utilizarlos. En caso contrario, puede aumentar el coste sin mejorar la decisión.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-13

Ubicación: párrafo fuente 172, índices nativos 30859–31564; fuente v0.10.

Texto antes — viejo literal completo:

```text
La integración industrial puede describirse mediante siete fronteras de servicio: descubrimiento; autenticación; representación y delegación; evidencia; autorización; ejecución; y confirmación/atribución. Cada una tiene un contrato propio. La ficha de descubrimiento identifica una oferta; la autenticación vincula un identificador; el mandato da alcance de actuación; la atestación respalda propiedades; la política decide una acción; la ejecución realiza y la confirmación registra el efecto. El perfil receptor conserva la relación de esas salidas con la pregunta, su vigencia y sus dependencias. Así puede añadirse a una pila existente sin atribuir a una sola capa la garantía de la composición. [41]
```

Texto después — propuesto completo:

```text
La integración industrial puede seguirse por siete fronteras de servicio: descubrimiento; autenticación; representación y delegación; evidencia; autorización; ejecución; y confirmación/atribución. Cada frontera tiene su contrato.
La ficha de descubrimiento identifica una oferta. La autenticación vincula un identificador; el mandato delimita la actuación; la atestación respalda propiedades; y la política decide una acción. La ejecución la realiza y la confirmación registra el efecto. El perfil receptor relaciona esas salidas con la pregunta, su vigencia y sus dependencias. Así puede añadirse a una pila existente sin atribuir a una sola capa la garantía de toda la composición. [41]
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-14

Ubicación: párrafo fuente 176, índices nativos 32042–32636; fuente v0.10.

Texto antes — viejo literal completo:

```text
El programa distingue fundamentos matemáticos quantum-like, computación cuántica y transición criptográfica poscuántica. Las tres pueden informar perfiles de confianza; sus garantías tienen objetos diferentes. D3 desarrolla una representación composicional candidata mediante herramientas de contextualidad. QAVA formula estados epistémicos, evoluciones y un certificado de riesgo condicionado al modelo. QAE y la extensión variacional proporcionan posibles recursos de cálculo. La transición poscuántica protege garantías criptográficas que pueden ser entradas de esas decisiones. [4–7,27–36]
```

Texto después — propuesto completo:

```text
La orientación cuántica reúne tres líneas con objetos distintos: fundamentos matemáticos quantum-like, computación cuántica y transición criptográfica poscuántica. Todas pueden informar perfiles de confianza; hay que conservar qué garantiza cada una.
D3 estudia una representación composicional candidata con herramientas de contextualidad. QAVA formula estados epistémicos, evoluciones y un certificado de riesgo condicionado al modelo. QAE y la extensión variacional ofrecen posibles recursos de cálculo. La transición poscuántica protege garantías criptográficas que pueden entrar como evidencia en esas decisiones. [4–7,27–36]
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-15

Ubicación: párrafo fuente 177, índices nativos 32636–33165; fuente v0.10.

Texto antes — viejo literal completo:

```text
La propuesta específica de D4 es estandarizar la correspondencia operativa entre esos objetos y la decisión receptora. El servicio de cálculo recibe una versión del problema; el participante necesita saber si esa versión representa todavía la operación, dependencia y consecuencia que pretende evaluar. Esa pregunta se mantiene cuando el cálculo es clásico y adquiere artefactos adicionales cuando es cuántico: preparación de estado, simulador coherente, observable, Hamiltoniano, circuito, precisión y condiciones de ejecución.
```

Texto después — propuesto completo:

```text
D4 propone estandarizar cómo esos objetos se vinculan con la decisión receptora. El servicio de cálculo recibe una versión del problema. El participante necesita comprobar que esa versión sigue representando la operación, la dependencia y la consecuencia que quiere evaluar.
La pregunta también existe en cálculo clásico. En cálculo cuántico hay que seguir además la preparación de estado, el simulador coherente, el observable, el Hamiltoniano, el circuito, la precisión y las condiciones de ejecución.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-16

Ubicación: párrafo fuente 230, índices nativos 42422–42820; fuente v0.10.

Texto antes — viejo literal completo:

```text
Los siguientes requisitos son candidatos normativos para un perfil de cualificación receptora. El perfil de aplicación debe declarar qué relaciones exige su operación y cuáles son opcionales. Se distingue entre obligación del perfil, mecanismo de implementación y formato de intercambio. Las palabras de obligación de esta sección describen la propuesta de este artículo, no una norma ya adoptada.
```

Texto después — propuesto completo:

```text
Los requisitos siguientes proponen un perfil de cualificación receptora. Cada aplicación debe declarar qué relaciones exige su operación y cuáles son opcionales.
Se mantienen separados tres niveles: la obligación del perfil, el mecanismo que la implementa y el formato que la intercambia. Los verbos de obligación de esta sección describen la propuesta del artículo; no convierten esa propuesta en una norma adoptada.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-17

Ubicación: párrafo fuente 254, índices nativos 47536–48024; fuente v0.10.

Texto antes — viejo literal completo:

```text
Cada prueba fija primero la pregunta, materialidad, evidencia accesible, autoridad, recursos, plazo, oráculo y criterio de resultado. El cambio puede ser un stress context deliberadamente fuera de una cobertura conocida o un holdout de una familia declarada; sus inferencias son distintas y se reportan como tales. Se preserva la capacidad adaptativa legítima de ambos participantes. Se exige que una reparación base demuestre su éxito antes de puntuar su comportamiento bajo cambio. [2]
```

Texto después — propuesto completo:

```text
Antes de probar el sistema se fijan la pregunta, la materialidad del cambio, la evidencia accesible, la autoridad, los recursos, el plazo, el oráculo y el criterio de resultado.
Puede introducirse un stress context, elegido deliberadamente fuera de una cobertura conocida, o reservarse un holdout de una familia declarada. Cada diseño permite inferencias distintas y debe identificarse como tal. Ambos participantes conservan su adaptación legítima. Primero se comprueba que la reparación base resuelve el caso conocido; después se puntúa su respuesta al cambio. [2]
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-18

Ubicación: párrafo fuente 280, índices nativos 50306–50724; fuente v0.10.

Texto antes — viejo literal completo:

```text
La ventaja de la combinación puede proceder de menor preparación repetida, actualización selectiva, menor trabajo inútil, respuesta más temprana o más continuidad legítima. La mejora del algoritmo puede proceder de menos consultas o mejor búsqueda dentro de una versión cualificada. Estas contribuciones se suman sólo cuando la comparación demuestra que se conserva la misma pregunta, calidad y condición de decisión.
```

Texto después — propuesto completo:

```text
La combinación puede ahorrar preparación repetida, permitir actualizaciones selectivas, evitar trabajo inútil, adelantar la respuesta o mantener más continuidad legítima. El algoritmo, por su parte, puede necesitar menos consultas o buscar mejor dentro de una versión cualificada.
Para sumar esas aportaciones, la comparación debe demostrar que mantiene la misma pregunta, calidad y condición de decisión.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-19

Ubicación: párrafo fuente 283, índices nativos 51179–51672; fuente v0.10.

Texto antes — viejo literal completo:

```text
Se propone una responsabilidad editorial explícita para la cualificación receptora y el ciclo de vida de su justificación. Su primer producto es una arquitectura de entradas, relaciones, salidas y propietarios; el segundo, requisitos de composición y revisión; el tercero, perfiles de aplicación; el cuarto, fixtures prospectivos y un informe de evidencia. La orientación cuántica constituye un perfil sustantivo de ese programa, desarrollado con los especialistas del modelo y del algoritmo.
```

Texto después — propuesto completo:

```text
Se propone una responsabilidad editorial para cualificar el uso receptor y mantener su justificación. Su primer producto es una arquitectura que identifica entradas, relaciones, salidas y propietarios. Le siguen los requisitos de composición y revisión, los perfiles de aplicación y, finalmente, fixtures prospectivos con un informe de evidencia.
La orientación cuántica es un perfil sustantivo de ese programa y se desarrolla con especialistas del modelo y del algoritmo.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-20

Ubicación: párrafo fuente 291, índices nativos 54613–55297; fuente v0.10.

Texto antes — viejo literal completo:

```text
El diferencial de Ecosystem Awareness se sitúa donde resultados producidos bajo contratos independientes pasan a constituir el fundamento de una decisión receptora. Su producto es una cualificación de ese uso conjunto y una ruta de recualificación cuando cambian dependencias, pregunta, representación o capacidad. Las fuentes próximas ya reconocen varias piezas y algunas interfaces de esa responsabilidad; hacerlas interoperables, completas para un perfil y verificables es el trabajo que este artículo propone. El testigo conjunto añade una comprobación concreta: cuando no existe, el receptor entrega un núcleo de conflicto con evidencia verificable para coordinar la reparación.
```

Texto después — propuesto completo:

```text
Ecosystem Awareness estudia el paso en que resultados de contratos independientes se convierten en el fundamento de una decisión. Su producto cualifica ese uso conjunto y establece cómo revisarlo cuando cambian dependencias, pregunta, representación o capacidad.
Los trabajos próximos ya ofrecen varias piezas e interfaces. La propuesta es hacerlas interoperables, completas para un perfil y verificables. El testigo conjunto concreta la comprobación: si no existe, el receptor entrega un núcleo de conflicto con evidencia para coordinar la reparación.
```

Razón: Separa función, alcance y consecuencia; explica las categorías y conecta el argumento con una decisión concreta. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-21

Ubicación: párrafo fuente 63, índices nativos 8881–9698; fuente v0.10.

Texto antes — viejo literal completo:

```text
La campaña 00K registra 379 pruebas simbólicas; A16 aporta seis contra-modelos de independencia relativa y A22 enumera 64 firmas P1–P6 con 68 tests en su modelo simplificado. La familia A6/P6 contrasta evidencia repetida y dependencia transitiva con controles que igualan otras señales. A14 añade correcciones y 77 comprobaciones dirigidas, conservando el carácter de instrumentación de los comparadores con lógica compartida. A23 retira el cierre general: P1/P2/P4 quedan como implicaciones de proyección finita y P3/P5/P6 conservan contra-modelos bajo revisión semántica. Sus 65.536 estados son del modelo antiguo; la reconstrucción de 33 campos verifica proyecciones exactas de cada expresión. Esa trazabilidad permite reutilizar resultados concretos y dirigir la revisión de las obligaciones abiertas. [37,39–40]
```

Texto después — propuesto completo:

```text
La campaña 00K registra 379 pruebas simbólicas; A16 aporta seis contra-modelos de independencia relativa y A22 enumera 64 firmas P1–P6 con 68 tests en su modelo simplificado. La familia A6/P6 contrasta evidencia repetida y dependencia transitiva con controles que igualan otras señales. A14 añade correcciones y 77 comprobaciones dirigidas, conservando el carácter de instrumentación de los comparadores con lógica compartida.
A23 retira el cierre general: P1/P2/P4 quedan como implicaciones de proyección finita y P3/P5/P6 conservan contra-modelos bajo revisión semántica. Sus 65.536 estados son del modelo antiguo; la reconstrucción de 33 campos verifica proyecciones exactas de cada expresión. Esa trazabilidad permite reutilizar resultados concretos y dirigir la revisión de las obligaciones abiertas. [37,39–40]
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-22

Ubicación: párrafo fuente 78, índices nativos 14937–15655; fuente v0.10.

Texto antes — viejo literal completo:

```text
Aplicación concreta en FG-TIDA: coexistencia de políticas antes de la acción. El borrador WG2 IBEA 0.4 toma como unidad la decisión en el punto de ejecución de una acción y pide tratar la colisión de políticas y la coexistencia entre políticas de intención y políticas heredadas. La propuesta de elección colectiva de Taddei aborda cómo declarar y examinar la agregación de objetivos. El testigo de §3.3 aporta un objeto complementario y directamente verificable: una misma ruta que satisface a la vez todos los controles obligatorios, o un núcleo mínimo que demuestra por qué ninguna ruta los satisface. No necesita trasladar sin sus hipótesis un teorema de elección social a toda composición de controles. [FG4–FG5]
```

Texto después — propuesto completo:

```text
Aplicación concreta en FG-TIDA: coexistencia de políticas antes de la acción. El borrador WG2 IBEA 0.4 toma como unidad la decisión en el punto de ejecución de una acción y pide tratar la colisión de políticas y la coexistencia entre políticas de intención y políticas heredadas. La propuesta de elección colectiva de Taddei aborda cómo declarar y examinar la agregación de objetivos.
El testigo de §3.3 aporta un objeto complementario y directamente verificable: una misma ruta que satisface a la vez todos los controles obligatorios, o un núcleo mínimo que demuestra por qué ninguna ruta los satisface. No necesita trasladar sin sus hipótesis un teorema de elección social a toda composición de controles. [FG4–FG5]
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-23

Ubicación: párrafo fuente 84, índices nativos 17028–17740; fuente v0.10.

Texto antes — viejo literal completo:

```text
Un comparador formal que también entiende el contexto. Margrave verifica políticas XACML, conserva restricciones del entorno y calcula diferencias semánticas entre versiones. Sus casos detectan interacciones que una corrección local puede dejar expuestas. Aporta un comparador competente para los testigos y contraejemplos de un perfil receptor; la comparación debe conservar esa capacidad. La responsabilidad descrita aquí es mantener cualificados los objetos que se le entregan: pregunta vigente, evidencia aplicable, obligaciones conjuntas, consumidores afectados y condiciones de continuidad. La verificación del modelo y la justificación de usar ese modelo se conectan mediante un contrato explícito. [EC2]
```

Texto después — propuesto completo:

```text
Un comparador formal que también entiende el contexto. Margrave verifica políticas XACML, conserva restricciones del entorno y calcula diferencias semánticas entre versiones. Sus casos detectan interacciones que una corrección local puede dejar expuestas. Aporta un comparador competente para los testigos y contraejemplos de un perfil receptor; la comparación debe conservar esa capacidad.
La responsabilidad descrita aquí es mantener cualificados los objetos que se le entregan: pregunta vigente, evidencia aplicable, obligaciones conjuntas, consumidores afectados y condiciones de continuidad. La verificación del modelo y la justificación de usar ese modelo se conectan mediante un contrato explícito. [EC2]
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-24

Ubicación: párrafo fuente 91, índices nativos 19027–20058; fuente v0.10.

Texto antes — viejo literal completo:

```text
WG4-I-008 y TG4.1-I-004 convierten la composición en una decisión concreta: un proveedor verifica el detector de agua; otro servicio necesita que el aviso llegue a la escuela correcta, con significado, autoridad y tiempo útiles. El producto arquitectónico de este artículo es la ruta conjunta que enlaza esas condiciones y su testigo de viabilidad. Cuatro casos permiten evaluarlo: continuidad cualificada; cambio de una premisa material; aprobación de un actor que no gobierna la acción requerida; y nueva base competente que permite reanudar. El primero exige conservar una ruta legítima, por lo que parar toda actividad no satisface la prueba; los otros tres exigen localizar la obligación afectada y verificar la reparación antes de declararla lograda. La evaluación conserva los controles competentes y hace observable la composición que el receptor necesita. El recorrido también permite reutilizar capacidades existentes cuando sostienen el objetivo, en vez de imponer una sustitución tecnológica como condición de validez.
```

Texto después — propuesto completo:

```text
WG4-I-008 y TG4.1-I-004 convierten la composición en una decisión concreta: un proveedor verifica el detector de agua; otro servicio necesita que el aviso llegue a la escuela correcta, con significado, autoridad y tiempo útiles. El producto arquitectónico de este artículo es la ruta conjunta que enlaza esas condiciones y su testigo de viabilidad.
Cuatro casos permiten evaluarlo: continuidad cualificada; cambio de una premisa material; aprobación de un actor que no gobierna la acción requerida; y nueva base competente que permite reanudar. El primero exige conservar una ruta legítima, por lo que parar toda actividad no satisface la prueba; los otros tres exigen localizar la obligación afectada y verificar la reparación antes de declararla lograda. La evaluación conserva los controles competentes y hace observable la composición que el receptor necesita.
El recorrido también permite reutilizar capacidades existentes cuando sostienen el objetivo, en vez de imponer una sustitución tecnológica como condición de validez.
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-25

Ubicación: párrafo fuente 98, índices nativos 21050–21850; fuente v0.10.

Texto antes — viejo literal completo:

```text
El testigo conjunto de §3.3 debe usar los requisitos efectivamente aplicables. Si ambos predicados φ y ¬φ son obligaciones simultáneas sobre el mismo objeto y versión, no existe trayectoria que satisfaga los dos. Si son informes, alternativas o versiones distintas, primero se conserva esa relación y se determina cuál gobierna la decisión. La reparación es conservar la procedencia y resolver la obligación receptora; la mera supresión de un informe elimina evidencia. Given Universe — Field Notes, C1, aporta esta separación entre informes tipados y afirmaciones del objeto. Fuente de autor: https://www.researchgate.net/publication/407044212_the_given_universe_field_notes_previewpdf . La regla conecta la coherencia lógica con la trazabilidad y la autoridad sin atribuirles una identidad física.
```

Texto después — propuesto completo:

```text
El testigo conjunto de §3.3 debe usar los requisitos efectivamente aplicables. Si ambos predicados φ y ¬φ son obligaciones simultáneas sobre el mismo objeto y versión, no existe trayectoria que satisfaga los dos. Si son informes, alternativas o versiones distintas, primero se conserva esa relación y se determina cuál gobierna la decisión.
La reparación es conservar la procedencia y resolver la obligación receptora; la mera supresión de un informe elimina evidencia. Given Universe — Field Notes, C1, aporta esta separación entre informes tipados y afirmaciones del objeto. Fuente de autor: https://www.researchgate.net/publication/407044212_the_given_universe_field_notes_previewpdf . La regla conecta la coherencia lógica con la trazabilidad y la autoridad sin atribuirles una identidad física.
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P2-VERSION

Ubicación: párrafo fuente 3, índices nativos 186–282; fuente v0.10.

Texto antes — viejo literal completo:

```text
Artículo de investigación y propuesta de estandarización. Versión 0.10. 5 de diciembre de 2026.
```

Texto después — propuesto completo:

```text
Artículo de investigación y propuesta de estandarización. Versión 0.11. 5 de diciembre de 2026.
```

Razón: Identificar la nueva edición de lectura; conservar la fecha de origen y las referencias históricas. Impacto Bajo; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.



### Ajuste de paginación y tipografía detectado al renderizar

La revisión visual identifica separadores que permiten dejar un encabezado al pie de página y un estilo de título heredado en un párrafo de cierre de R1. Se corrige sólo formato, sin cambiar un carácter de contenido. Fuente exacta: edición sucesora v0.11, revisión nativa AHj4eMQ6uEC8thqJ5Ub3JQ0BFHWE1FmrXVCanx2cd8HgVitj4-E42QgeYITYm9ckT0OYQdI35v9ugJvGF62nr3ZeAG6VF9PwKm2CII9idTA. Estos ajustes forman parte de la misma edición de lectura.

#### READ-P2-PAGE-1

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

#### READ-P2-PAGE-2

Encabezado asociado: 3. Diferenciales acumulativos y comportamiento que los hace comprobables

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.

#### READ-P2-PAGE-3

Encabezado asociado: 3.4. Conservar el desacuerdo sin fabricar una contradicción

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.

#### READ-P2-PAGE-4

Encabezado asociado: 6.2. Trabajos cuánticos próximos y posición de la contribución

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.
