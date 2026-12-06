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


## Acabado de producción editorial — QEA-T091 — preparado

6 de diciembre de 2026. Edición v0.16; fuente actual [documento nativo](https://docs.google.com/document/d/18hu-PhPbMoHZ4xmPMLXjVjLc6lDgT8oFWYt75CP2JDo/edit), revisión AIABs58pjHsf4flDnfqJQ_-9aM8Z6XyqPH_GLMXddYCJXExmc2l0bpRpkDT76kVWRvghDvaRav8BAzv34-OdXNplu5TkCN72ZxmbqCy-8vg. Instrucción de Iván: acabado hiper premium, legible y profesional. Cambios sólo de presentación; la edición y todos los cuerpos científicos conservan su texto. Prioridad Primera; impacto Alto en orientación y lectura; riesgo Bajo de contenido y Medio de composición, con comprobación PDF/DOCX; esfuerzo Medio de validación. Publicación e incorporación autorizadas. El commit 32a5052f1c0929db519ae3e7520f40624cbfd130 preserva exactamente los PDF/DOCX y esta VNext anteriores. Se trabaja en las mismas identidades y nombres, sin nuevas versiones ni copias de artículos.

### Cabecera breve

**Antes:** no hay cabecera predeterminada. El cuerpo y el pie existentes no se sustituyen.

**Después — texto completo añadido a la cabecera:**

```text
Artículo 2: Validez de la decisión
```

Formato: 8,5 pt, color gris azulado, una regla inferior fina. Margen de cabecera 24 pt; márgenes de cuerpo intactos. Es orientación de lectura, sin marca de revista o credencial añadida.

### Código: mismo texto, nueva presentación

**Texto antes — completo**

```python
"""Joint validity: extract an inclusion-minimal conflicting core."""
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

paths = {"a", "b", "c"}
controls = [{"a", "b"}, {"b", "c"}, {"a", "c"}]

def common(indices, rules):
    result = set(paths)
    for index in indices:
        result &= rules[index]
    return result

core = list(range(len(controls)))
assert all(common([i, j], controls)
           for i in core for j in core if i != j)
assert not common(core, controls)
for index in tuple(core):
    trial = [item for item in core if item != index]
    if not common(trial, controls):
        core = trial
assert all(common([j for j in core if j != i], controls)
           for i in core)
repaired = [controls[0], controls[1], {"b", "c"}]
witness = sorted(common(range(len(repaired)), repaired))
assert witness == ["b"]
print(json.dumps({"conflicting_core": core,
                  "repaired_common_witness": witness}))
```

**Texto después — completo, idéntico**

```python
"""Joint validity: extract an inclusion-minimal conflicting core."""
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

paths = {"a", "b", "c"}
controls = [{"a", "b"}, {"b", "c"}, {"a", "c"}]

def common(indices, rules):
    result = set(paths)
    for index in indices:
        result &= rules[index]
    return result

core = list(range(len(controls)))
assert all(common([i, j], controls)
           for i in core for j in core if i != j)
assert not common(core, controls)
for index in tuple(core):
    trial = [item for item in core if item != index]
    if not common(trial, controls):
        core = trial
assert all(common([j for j in core if j != i], controls)
           for i in core)
repaired = [controls[0], controls[1], {"b", "c"}]
witness = sorted(common(range(len(repaired)), repaired))
assert witness == ["b"]
print(json.dumps({"conflicting_core": core,
                  "repaired_common_witness": witness}))
```

Formato posterior: fondo claro, regla lateral de 1,5 pt y colores discretos para palabras reservadas, cadenas, comentarios y números; Consolas 9 pt, espacios e interlineado actuales intactos. Los rangos se calculan con el tokenizador de Python y posiciones UTF-16.

### Referencias y notas: sangría de continuidad

Se alinean las continuaciones de 80 párrafos bibliográficos manuales y 0 párrafos de notas; las listas nativas ya sangradas mantienen su formato. Autores, títulos, años, DOI, vínculos y números permanecen literalmente iguales.

**Antes y después completos de cada pasaje y formato (el campo text es idéntico en ambos):**

```json
{
  "header": {
    "before": null,
    "after": "Artículo 2: Validez de la decisión",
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
      "start": 61109,
      "end": 61316,
      "text": "[1] Tegrity.AI. Corpus Structural Awareness / Ecosystem Awareness; README, manifest y semántica 00M v0.8. Snapshot Git 3dca288580c20480581c67a21f3a8998a17f5cb0. Índice y estatus gobiernan la interpretación.\n",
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
      "start": 61316,
      "end": 61348,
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
      "start": 61348,
      "end": 61490,
      "text": "[2] Tegrity.AI. Principio R2 reparada/freeze/R3, v0.2, 13-10-2026; §§1–7. Complemento: DDS Canonical Method Index y 00D §4.2, mismo snapshot.\n",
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
      "start": 61490,
      "end": 61522,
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
      "start": 61522,
      "end": 61621,
      "text": "[3] Tegrity.AI. Operational Residual and Online Context Plasticity, v0.1, 27-10-2026; SA-O2/O4/O5.\n",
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
      "start": 61621,
      "end": 61653,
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
      "start": 61653,
      "end": 61812,
      "text": "[4] EAQ01. Ecosystem Awareness y cuántica: recalificación adaptativa, v0.1, 02-12-2026; §§2–6. Antecedente directo de la orientación cuántica de esta edición.\n",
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
      "start": 61812,
      "end": 61844,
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
      "start": 61844,
      "end": 61990,
      "text": "[5] Artículo 1 (D3), El teorema de la obstrucción y la suficiencia de interfaces bajo cambio de contexto, v1.0; D3-S1/C1/C2/R1/O1. Texto completo\n",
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
      "start": 61991,
      "end": 62218,
      "text": "[6] QAVA / Universitat de València, fuente propuesta sujeta a aprobación. Hilbert-Space Foundations and Quantum-Assisted Certification of Cascading Risk in Agentic AI. Discussion draft, 01-12-2026; proposición1, teorema1 y §4.\n",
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
      "start": 62218,
      "end": 62250,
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
      "start": 62250,
      "end": 62395,
      "text": "[7] Artículo 3, De la obstrucción a la recalificación mínima: formulación QUBO/Ising y ruta variacional cuántica, v0.5; §§2–7/10. Texto completo\n",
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
      "start": 62396,
      "end": 62573,
      "text": "[8] Abril Palma / IMSV–Tegrity.AI. Working Group request: Ecosystem Awareness and Situated Trust Architecture, v1.5, 5 diciembre 2026. Propuesta de contribuidor. Texto completo\n",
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
      "start": 62574,
      "end": 62675,
      "text": "[9] ITU-T. FG-TIDA Terms of Reference; §§2–6, §15 y Annex A.2.2/A.2.7. Texto público leído al corte.\n",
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
      "start": 62675,
      "end": 62707,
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
      "start": 62707,
      "end": 62821,
      "text": "[10] FG-TIDA WG1. CDRA charter v0.5, 03-11-2026; §§3–5/8 y D1/D2/D5. SHA08bb699720e596c474d162b1bf79c01645824313.\n",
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
      "start": 62821,
      "end": 62853,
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
      "start": 62853,
      "end": 62965,
      "text": "[11] FG-TIDA WG2. IBEA charter v0.4, 03-11-2026; §§2/4 y D1/D2/D5. SHA7a5738fc0cdd4002b519d11183abc4e97354d203.\n",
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
      "start": 62965,
      "end": 62997,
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
      "start": 62997,
      "end": 63185,
      "text": "[12] FG-TIDA themes, PR61. Agentic AI Trust Control Plane Charter; Scope1, Workstreams C/E, D1/D4/D5/D7 y Open Questions. Propuesta abierta; head c672fd91fa3237a625a8904cc1d9e5c4d7917ff4.\n",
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
      "start": 63185,
      "end": 63217,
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
      "start": 63217,
      "end": 63420,
      "text": "[13] FG-TIDA themes, issue60. Inputs the enforcement point reads at decision time, by object; cuerpo v3 de16-11-2026, B Operation contract y Several locally valid references. Discusión abierta al corte.\n",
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
      "start": 63420,
      "end": 63452,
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
      "start": 63452,
      "end": 63527,
      "text": "[14] IETF. RFC9334, RATS Architecture, enero2023, Informational; §§3/8/10.\n",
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
      "start": 63527,
      "end": 63559,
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
      "start": 63559,
      "end": 63655,
      "text": "[15] IETF. RFC9711, Entity Attestation Token, abril2025, Standards Track; §4 y §§6.3.11–6.3.12.\n",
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
      "start": 63655,
      "end": 63687,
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
      "start": 63687,
      "end": 63777,
      "text": "[16] IETF. RFC8693, OAuth2.0 Token Exchange, enero2020, Standards Track; §§2.1/2.1.1/4.1.\n",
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
      "start": 63777,
      "end": 63809,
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
      "start": 63809,
      "end": 63941,
      "text": "[17] IETF. RFC9943, An Architecture for Trustworthy and Transparent Digital Supply Chains, junio2026, Standards Track; §§1/9.2/9.7.\n",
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
      "start": 63941,
      "end": 63973,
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
      "start": 63973,
      "end": 64064,
      "text": "[18] IETF. WIMSE charter, revisión01, actualizado18-03-2026; Background/Goals y Programme.\n",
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
      "start": 64064,
      "end": 64096,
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
      "start": 64096,
      "end": 64200,
      "text": "[19] OpenID Foundation. CAEP1.0 y Shared Signals Framework1.0, finales29-08-2025; CAEP §3, SSF §§4/6–8.\n",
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
      "start": 64200,
      "end": 64232,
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
      "start": 64232,
      "end": 64341,
      "text": "[20] W3C. PROV-O Recommendation, 30-04-2013; §§3.1–3.3/4, relaciones de derivación, revisión e invalidación.\n",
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
      "start": 64341,
      "end": 64373,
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
      "start": 64373,
      "end": 64467,
      "text": "[21] W3C. Verifiable Credentials Data Model2.0, Recommendation15-05-2025; §§4.9/4.10/5.1/7.1.\n",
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
      "start": 64467,
      "end": 64499,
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
      "start": 64499,
      "end": 64570,
      "text": "[22] NIST. AI RMF1.0, 2023; §5.2 MAP y §5.3 MEASURE. Marco voluntario.\n",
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
      "start": 64570,
      "end": 64602,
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
      "start": 64602,
      "end": 64775,
      "text": "[23] ISO/IEC42001:2023, Artificial intelligence — Management system. Comparación del objeto de gestión a partir de alcance público; sin auditoría de cláusulas restringidas.\n",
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
      "start": 64775,
      "end": 64807,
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
      "start": 64807,
      "end": 64944,
      "text": "[24] ISO/IEC23894:2023, Artificial intelligence — Guidance on risk management. Alcance público; sin auditoría de cláusulas restringidas.\n",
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
      "start": 64944,
      "end": 64976,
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
      "start": 64976,
      "end": 65091,
      "text": "[25] IEC/ISO JTC3/JSC3A, Quantum computing; alcance y WG2 Quantum computing benchmarking, página pública al corte.\n",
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
      "start": 65091,
      "end": 65123,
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
      "start": 65123,
      "end": 65365,
      "text": "[26] IEC/ISO AWI63712, Quantum computing — Hardware benchmarking; proyecto, etapa10.99 desde08-07-2026. Trabajo próximo: IEC/ISO TR63779 sobre benchmarking algorítmico/aplicación, ficha DPS etapa20.99 desde22-10-2026; contenido no comparado.\n",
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
      "start": 65365,
      "end": 65397,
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
      "start": 65421,
      "end": 65560,
      "text": "[27] ITU-T X.506, ISO/IEC9594-13, ex X.migrate; aprobación14-07-2026. Principios/herramientas de migración, resumen público de aprobación.\n",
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
      "start": 65560,
      "end": 65592,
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
      "start": 65592,
      "end": 65743,
      "text": "[28] ITU-T XSTR.qrbp, Under study, objetivo enero2027; XSTR.ig-pqca, Under study, objetivo septiembre2027. Se comparan registros públicos de programa.\n",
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
      "start": 65743,
      "end": 65775,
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
      "start": 65804,
      "end": 65928,
      "text": "[29] ETSI TC CYBER WG-QSC, Terms of Reference, §§1/2/5; ETSI TR104239-1 V1.1.1, marzo2026, implementación quantum-safe, §1.\n",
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
      "start": 65928,
      "end": 65960,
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
      "start": 65960,
      "end": 66066,
      "text": "[30] ETSI GS QKD016 V2.1.1, enero2024; §1, Protection Profile CC:2022 para pares prepare-and-measure QKD.\n",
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
      "start": 66066,
      "end": 66098,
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
      "start": 66098,
      "end": 66242,
      "text": "[31] NIST CSWP39-upd1, Considerations for Achieving Crypto Agility, actualización final29-06-2026; §§3–6. Sustituye la edición CSWP39 anterior.\n",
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
      "start": 66242,
      "end": 66274,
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
      "start": 66274,
      "end": 66423,
      "text": "[32] NIST. FIPS203/204/205, finales13-08-2024; ML-KEM, ML-DSA y SLH-DSA. La aplicabilidad exige revisar las correcciones oficiales correspondientes.\n",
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
      "start": 66423,
      "end": 66455,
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
      "start": 66455,
      "end": 66601,
      "text": "[33] Montanaro, A. Quantum speedup of Monte Carlo methods. Proc.R.Soc.A471,20150301,2015; arXiv v3,2017. Supuestos de acceso y coste de consulta.\n",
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
      "start": 66601,
      "end": 66633,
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
      "start": 66633,
      "end": 66770,
      "text": "[34] Grinko, D., Gacon, J., Zoufal, C. y Woerner, S. Iterative Quantum Amplitude Estimation. npj Quantum Information7,52,2021; arXiv v3.\n",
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
      "start": 66770,
      "end": 66802,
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
      "start": 66802,
      "end": 66911,
      "text": "[35] Egger, D.J., Mareček, J. y Woerner, S. Warm-starting quantum optimization. Quantum5,479,2021; arXiv v4.\n",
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
      "start": 66911,
      "end": 66943,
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
      "start": 66943,
      "end": 67092,
      "text": "[36] Fanizza, M., Hirche, C. y Calsamiglia, J. Ultimate limits for quickest quantum change-point detection. Phys.Rev.Lett.131,020602,2023; arXiv v2.\n",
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
      "start": 67092,
      "end": 67124,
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
      "start": 67124,
      "end": 67296,
      "text": "[37] Tegrity.AI. A16 relative independence, A22 full-cube y A6/P6 transitive-dependency fixture, snapshot3dca288. Readmes, correcciones y límites gobiernan sus resultados.\n",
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
      "start": 67296,
      "end": 67328,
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
      "start": 67328,
      "end": 67489,
      "text": "[38] D2, work/community/attribution record, v0.2, PR109 borrador del corpus de autor. Historial de P1–P5 e interfaces; registro de procedencia, no apoyos al WG.\n",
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
      "start": 67489,
      "end": 67521,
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
      "start": 67840,
      "end": 67930,
      "text": "[39] 00L-A14, correcciones y alcance de los controles compartidos. Fuente: Texto completo\n",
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
      "start": 67930,
      "end": 68007,
      "text": "[40] 00K-A23, estado revisado y proyecciones exactas. Fuente: Texto completo\n",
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
      "start": 68007,
      "end": 68095,
      "text": "[41] FG-TIDA, arquitectura de una interacción verificable, v0.2. Fuente: Texto completo\n",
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
      "start": 68095,
      "end": 68174,
      "text": "[42] QEA-C012, propuesta de Work Package acotado, v0.1. Fuente: Texto completo\n",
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
      "start": 68174,
      "end": 68288,
      "text": "[43] GIUV QAVA / Joaquín Vila Antúnez, propuesta v0.4; perfil poscuántico y transferencia. Fuente: Texto completo\n",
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
      "start": 68288,
      "end": 68594,
      "text": "[44] Abril Palma, I. Why Selection Cannot See It, Informational Friction, §§2–4; y The Map and the Flow. Textos de autor retenidos; el primer trabajo sitúa la insolvencia por cumplimiento y la densidad de controles sin integración. La prueba finita y el certificado de §3.3 se desarrollan en esta edición.\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 110,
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
      "start": 68594,
      "end": 68872,
      "text": "[45] Reconstrucción exacta de tres aportaciones de Tegrity.AI a los artículos, QEA-T075. Programa y resultados: https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/tegrity-articles/verify_additions.py\n",
      "before": {
        "namedStyleType": "NORMAL_TEXT",
        "lineSpacing": 110,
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
      "start": 55763,
      "end": 55832,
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
      "start": 55832,
      "end": 55844,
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
      "start": 55844,
      "end": 55845,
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
      "start": 55845,
      "end": 55863,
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
      "start": 55863,
      "end": 55930,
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
      "start": 55930,
      "end": 55931,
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
      "start": 55931,
      "end": 55955,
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
      "start": 55955,
      "end": 56003,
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
      "start": 56003,
      "end": 56004,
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
      "start": 56004,
      "end": 56032,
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
      "start": 56032,
      "end": 56056,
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
      "start": 56056,
      "end": 56082,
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
      "start": 56082,
      "end": 56113,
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
      "start": 56113,
      "end": 56131,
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
      "start": 56131,
      "end": 56132,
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
      "start": 56132,
      "end": 56166,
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
      "start": 56166,
      "end": 56202,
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
      "start": 56202,
      "end": 56252,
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
      "start": 56252,
      "end": 56286,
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
      "start": 56286,
      "end": 56312,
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
      "start": 56312,
      "end": 56365,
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
      "start": 56365,
      "end": 56401,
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
      "start": 56401,
      "end": 56422,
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
      "start": 56422,
      "end": 56479,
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
      "start": 56479,
      "end": 56505,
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
      "start": 56505,
      "end": 56555,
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
      "start": 56555,
      "end": 56612,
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
      "start": 56612,
      "end": 56636,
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
      "start": 56636,
      "end": 56680,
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
      "start": 56680,
      "end": 56736,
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
      "start": 55763,
      "end": 55832,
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
      "start": 55832,
      "end": 55844,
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
      "start": 55844,
      "end": 55845,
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
      "start": 55845,
      "end": 55863,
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
      "start": 55863,
      "end": 55930,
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
      "start": 55930,
      "end": 55931,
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
      "start": 55931,
      "end": 55955,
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
      "start": 55955,
      "end": 56003,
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
      "start": 56003,
      "end": 56004,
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
      "start": 56004,
      "end": 56032,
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
      "start": 56032,
      "end": 56056,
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
      "start": 56056,
      "end": 56082,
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
      "start": 56082,
      "end": 56113,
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
      "start": 56113,
      "end": 56131,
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
      "start": 56131,
      "end": 56132,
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
      "start": 56132,
      "end": 56166,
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
      "start": 56166,
      "end": 56202,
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
      "start": 56202,
      "end": 56252,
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
      "start": 56252,
      "end": 56286,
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
      "start": 56286,
      "end": 56312,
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
      "start": 56312,
      "end": 56365,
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
      "start": 56365,
      "end": 56401,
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
      "start": 56401,
      "end": 56422,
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
      "start": 56422,
      "end": 56479,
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
      "start": 56479,
      "end": 56505,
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
      "start": 56505,
      "end": 56555,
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
      "start": 56555,
      "end": 56612,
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
      "start": 56612,
      "end": 56636,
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
      "start": 56636,
      "end": 56680,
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
      "start": 56680,
      "end": 56736,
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
      "end": 68,
      "kind": "string"
    },
    {
      "start": 69,
      "end": 75,
      "kind": "keyword"
    },
    {
      "start": 82,
      "end": 84,
      "kind": "keyword"
    },
    {
      "start": 85,
      "end": 88,
      "kind": "keyword"
    },
    {
      "start": 104,
      "end": 109,
      "kind": "keyword"
    },
    {
      "start": 123,
      "end": 165,
      "kind": "string"
    },
    {
      "start": 177,
      "end": 180,
      "kind": "string"
    },
    {
      "start": 182,
      "end": 185,
      "kind": "string"
    },
    {
      "start": 187,
      "end": 190,
      "kind": "string"
    },
    {
      "start": 205,
      "end": 208,
      "kind": "string"
    },
    {
      "start": 210,
      "end": 213,
      "kind": "string"
    },
    {
      "start": 217,
      "end": 220,
      "kind": "string"
    },
    {
      "start": 222,
      "end": 225,
      "kind": "string"
    },
    {
      "start": 229,
      "end": 232,
      "kind": "string"
    },
    {
      "start": 234,
      "end": 237,
      "kind": "string"
    },
    {
      "start": 241,
      "end": 244,
      "kind": "keyword"
    },
    {
      "start": 297,
      "end": 300,
      "kind": "keyword"
    },
    {
      "start": 307,
      "end": 309,
      "kind": "keyword"
    },
    {
      "start": 354,
      "end": 360,
      "kind": "keyword"
    },
    {
      "start": 403,
      "end": 409,
      "kind": "keyword"
    },
    {
      "start": 450,
      "end": 453,
      "kind": "keyword"
    },
    {
      "start": 456,
      "end": 458,
      "kind": "keyword"
    },
    {
      "start": 464,
      "end": 467,
      "kind": "keyword"
    },
    {
      "start": 470,
      "end": 472,
      "kind": "keyword"
    },
    {
      "start": 478,
      "end": 480,
      "kind": "keyword"
    },
    {
      "start": 489,
      "end": 495,
      "kind": "keyword"
    },
    {
      "start": 496,
      "end": 499,
      "kind": "keyword"
    },
    {
      "start": 523,
      "end": 526,
      "kind": "keyword"
    },
    {
      "start": 533,
      "end": 535,
      "kind": "keyword"
    },
    {
      "start": 567,
      "end": 570,
      "kind": "keyword"
    },
    {
      "start": 576,
      "end": 578,
      "kind": "keyword"
    },
    {
      "start": 584,
      "end": 586,
      "kind": "keyword"
    },
    {
      "start": 606,
      "end": 608,
      "kind": "keyword"
    },
    {
      "start": 609,
      "end": 612,
      "kind": "keyword"
    },
    {
      "start": 659,
      "end": 665,
      "kind": "keyword"
    },
    {
      "start": 680,
      "end": 683,
      "kind": "keyword"
    },
    {
      "start": 686,
      "end": 688,
      "kind": "keyword"
    },
    {
      "start": 694,
      "end": 696,
      "kind": "keyword"
    },
    {
      "start": 727,
      "end": 730,
      "kind": "keyword"
    },
    {
      "start": 733,
      "end": 735,
      "kind": "keyword"
    },
    {
      "start": 763,
      "end": 764,
      "kind": "number"
    },
    {
      "start": 776,
      "end": 777,
      "kind": "number"
    },
    {
      "start": 781,
      "end": 784,
      "kind": "string"
    },
    {
      "start": 786,
      "end": 789,
      "kind": "string"
    },
    {
      "start": 849,
      "end": 855,
      "kind": "keyword"
    },
    {
      "start": 868,
      "end": 871,
      "kind": "string"
    },
    {
      "start": 891,
      "end": 909,
      "kind": "string"
    },
    {
      "start": 935,
      "end": 960,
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
