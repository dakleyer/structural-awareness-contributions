# P4 — revisión acumulativa y fortalecimiento desde el corpus

Fuente lógica única: Artículo 4 — Recalificación adaptativa de la evaluación cuántica bajo cambio de contexto — v0.5. Este expediente reúne la revisión de sus versiones; no abre una VNext por pasada.

Predecesor intacto: [v0.4](https://docs.google.com/document/d/1aJ12nqEgZa09kOJXp5uqCOaSRGaTN6iL8tnL47e-PMA/edit). Edición incorporada: [v0.5](https://docs.google.com/document/d/1HHkpa8FVxfgvu-4AjtHCzASxstxpBFQXoDbrpgSBKCQ/edit). Auditoría común: [búsqueda, fuentes y decisiones](REVISION_HISTORY.md#fortalecimiento-de-los-artículos-desde-el-corpus). Revisión: AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206, QEA-T074. Autor y responsable: Iván Abril Palma.

## Decisión y alcance

Se incorpora reutilización de certificados con holguras verificadas en un espacio de estados común. Un defecto pequeño puede conservar una garantía cuantificada y evitar reconstruir desde cero.

Las pruebas, ejemplos y referencias completas están en el artículo. Se mantiene la estructura y toda la evidencia anterior. Beneficio esperado alto; riesgo científico medio por introducir un resultado formal nuevo, controlado mediante prueba explícita y reconstrucción; coste medio de lectura y mantenimiento. Los ajustes documentales llevan su valoración individual. La autorización de Iván incluye aplicar y publicar el fortalecimiento; no modifica la autoridad de sus fuentes.

## Pares literales incorporados

### P4-C03 — Identifica la nueva edición y conserva el predecesor auténtico.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 1 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.4
```

**Texto después — aplicado completo**

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.5
```

Justificación: Identifica la nueva edición y conserva el predecesor auténtico.

### P4-C17 — Anuncia la nueva ruta positiva de conservación.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: scientific. Ubicación: párrafo 5 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Se desarrollan dos vías positivas de conservación: restricción del problema y transporte por reexpresión unitaria fiel. La comparación R2 → congelación → R3 fija el mecanismo general antes del cambio específico y admite evidencia legítima durante la operación. Tres pruebas de cambio y dos controles positivos registran preparación, adaptación, precisión y continuidad. [1–5]
```

**Texto después — aplicado completo**

```text
Se desarrollan dos vías positivas de conservación: restricción del problema y transporte por reexpresión unitaria fiel. La comparación R2 → congelación → R3 fija el mecanismo general antes del cambio específico y admite evidencia legítima durante la operación. Tres pruebas de cambio y dos controles positivos registran preparación, adaptación, precisión y continuidad. [1–5] Una tercera ruta reutiliza certificados fuera de la cobertura anterior mediante defectos operatoriales verificados y una cota corregida que todavía puede satisfacer el umbral.
```

Justificación: Anuncia la nueva ruta positiva de conservación.

### P4-C18 — Añade la sección 4.1 después de las conservaciones exactas.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: addition. Ubicación: párrafo 53 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
5. Actualización selectiva y cálculo variacional
```

**Texto después — aplicado completo**

```text
4.1. Reutilización con defecto verificado: una cota para cambios fuera de la cobertura anterior

La inclusión y el transporte unitario son rutas exactas de conservación. También puede reutilizarse la secuencia W cuando el cambio produce un defecto pequeño y comprobable en sus desigualdades. Esta ruta cuantifica cuánto margen de garantía consume la actualización, en lugar de exigir otra certificación completa por el mero hecho de salir de la familia anterior.

Proposición A4-R3 — certificado con holguras verificadas. Sean W₀,…,W_T efectos hermíticos ya disponibles en el espacio de estados común de ambos perfiles. Para el nuevo perfil, establézcanse números ε_t≥0 y ε_F≥0 tales que
Φ′*_{t,u}(W_{t+1}) ⪯ W_t+ε_t I para todo u admitido y t<T,
F′ ⪯ W_T+ε_F I.
Entonces, para un conjunto inicial no vacío C′,
R′_T ≤ min{1, sup_{ρ∈C′}Tr(W₀ρ)+Σ_{t=0}^{T−1}ε_t+ε_F}.
La probabilidad acotada es la del efecto terminal declarado. Cuando se interpreta como fallo ocurrido durante el horizonte, el perfil conserva el registro absorbente y su correspondencia con el fallo, como en QAVA. [5]

Prueba. Para cada estado normalizado ρ_t y canal nuevo admitido,
Tr(W_{t+1}ρ_{t+1}) ≤ Tr(W_tρ_t)+ε_t.
La suma telescópica da Tr(W_Tρ_T)≤Tr(W₀ρ₀)+Σε_t. La desigualdad terminal añade ε_F, y tomar el supremo sobre los estados iniciales y las evoluciones permitidas prueba la cota. El límite 1 es la cota propia de un efecto. La misma desigualdad cubre una elección del canal dependiente de historia cuando la familia declarada la incluye. ∎

Para una familia finita de canales, el menor defecto escalar de un paso es max{0,max_u λ_max[Φ′*_{t,u}(W_{t+1})−W_t]}; el terminal se obtiene de F′−W_T. Una cota superior certificada de esos autovalores también basta. Reutilizar W evita resolver de nuevo por sus variables, pero requiere comprobar los defectos y reevaluar su cota inicial en C′. Si todos los defectos son cero, se recupera una certificación exacta; si la cota corregida supera τ, esta secuencia no establece el umbral.

Ejemplo absorbente. Con p₀=0, q₀=0,005 y T=10, el certificado QAVA anterior usa W_t=F+[1−(1−q₀)^(T−t)](I−F). Cambie la tasa a q₁=0,006, manteniendo el mismo estado y registro de fallo. La familia anterior ya no cubre esa tasa. Los defectos son ε_t=(q₁−q₀)(1−q₀)^(T−t−1) y ε_F=0. Su suma es 0,00977797390684562…; la cota anterior 0,0488898695342281… pasa a 0,0586678434410738 redondeada al alza. El riesgo exacto nuevo es 1−0,994¹⁰≈0,0584056497897878 . La secuencia reutilizada todavía establece τ=0,06.

La consecuencia positiva es una ruta adicional de continuidad: conservar el objeto de prueba, verificar qué desigualdades cambian y cobrar explícitamente el margen consumido. El ahorro de trabajo se evalúa con la contabilidad de reutilización SA-U5; no se identifica con un ahorro del solver o con ventaja cuántica. [12] La reconstrucción exacta comprueba el ejemplo absorbente y 11.664 trayectorias de efectos terminales en matrices reales de dos dimensiones, con operaciones no conmutativas, sus mezclas y verificación de positividad de las holguras. Estas últimas son pruebas algebraicas del límite terminal, separadas de la interpretación absorbente del ejemplo. [15]

5. Actualización selectiva y cálculo variacional
```

Justificación: Añade la sección 4.1 después de las conservaciones exactas.

### P4-C19 — Integra la nueva capacidad en la conclusión.

Estado: aplicado y comprobado. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tipo: scientific. Ubicación: párrafo 108 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
El protocolo hace comprobable la diferencia entre preparar una solución después de conocer el evento y disponer antes de una capacidad general de recalificación. La computación cuántica participa mediante problemas y accesos cualificados, con precisión, coste y condiciones de reutilización explícitos. El cálculo puede seguir siendo preciso; el contrato establece cuándo esa precisión sigue siendo pertinente para la decisión.
```

**Texto después — aplicado completo**

```text
El protocolo hace comprobable la diferencia entre preparar una solución después de conocer el evento y disponer antes de una capacidad general de recalificación. La computación cuántica participa mediante problemas y accesos cualificados, con precisión, coste y condiciones de reutilización explícitos. El cálculo puede seguir siendo preciso; el contrato establece cuándo esa precisión sigue siendo pertinente para la decisión. La cota con holguras verificadas conserva además una secuencia de prueba cuando su defecto medido aún cabe en el margen de política.
```

Justificación: Integra la nueva capacidad en la conclusión.

### P4-C20 — Añade la referencia de reconstrucción antes de la procedencia.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 125 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Anexo. Edición y procedencia
```

**Texto después — aplicado completo**

```text
[15] Reconstrucción exacta de ampliaciones del corpus a artículos, QEA-T074: ejemplo absorbente y holguras de operadores no conmutativos. Código y resultados.
Anexo. Edición y procedencia
```

Justificación: Añade la referencia de reconstrucción antes de la procedencia.

### P4-C21 — Actualiza alcance y predecesor de la edición.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 126 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Predecesor directo: Artículo 4 — Recalificación adaptativa de la evaluación cuántica bajo cambio de contexto: contrato operativo y pruebas — v0.3, Drive 1Nrw2VdGbWwrU4xVIaN7LUIdw8HnUXm0rY9VQOetWQTo, conservado íntegro en old. Esta edición integra aportaciones de las fuentes QAVA/Ximo valoradas en T064, añade ayudas visuales y conserva las pruebas, las tablas y la atribución acumuladas. Las propuestas de experimento mantienen su estado de ejecución.
```

**Texto después — aplicado completo**

```text
Predecesor directo: Artículo 4 v0.4, Drive 1aJ12nqEgZa09kOJXp5uqCOaSRGaTN6iL8tnL47e-PMA, conservado íntegro en old. Esta edición v0.5 conserva restricción, transporte unitario, matriz de pruebas y atribuciones QAVA/Ximo, y añade la ruta de holguras verificadas con ejemplo absorbente y reconstrucción exacta. Las figuras y tablas originales permanecen. La única revisión propietaria es P4_VNext en el índice público.
```

Justificación: Actualiza alcance y predecesor de la edición.

### P4-C22 — Firma actual y procedencia preservada.

Estado: aplicado y comprobado. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tipo: documentary. Ubicación: párrafo 127 del predecesor; coincidencia literal única comprobada antes de sustituir.

**Texto antes — viejo completo**

```text
Versión 0.4. Contribution ID QEA-C-INTEGRATE-A4-04. QEA-T065, relación QEA-T047 / QEA-T048 y madre QEA-T015. AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205; responsable Iván Abril Palma; UTC 2026-12-05T19:49:52.387Z; SYNC-20261205-QEA-INTEGRATION-FIVE. Edición de trabajo en Inputs; integración documental y revisión matemática/visual de autor asistida. Las figuras numéricas usan las instancias exactas declaradas. Revisión conjunta y autoría final por acordar.
```

**Texto después — aplicado completo**

```text
Versión 0.5. Contribution ID QEA-C-CORPUS-P4-05; QEA-T074, madre QEA-T015; AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206; autor y responsable Iván Abril Palma; SYNC-20261206-QEA-CORPUS-STRENGTH. Edición asistida y prueba algebraica explícita a partir del certificado QAVA. Procedencia conservada: v0.4 QEA-C-INTEGRATE-A4-04, AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205. Las atribuciones y el estado de las aportaciones QAVA/Ximo permanecen; no se asignan nuevas coautorías.
```

Justificación: Firma actual y procedencia preservada.

## Comprobación de incorporación

Las cuatro ampliaciones están incorporadas en P1 v1.1, P3 v0.6, P4 v0.5 y P6/R2 v0.3. Son cuatro unidades sustantivas, documentadas mediante 26 sustituciones literales de pasajes y una nota nativa adicional. Cada cuerpo final coincide exactamente con su predecesor más las sustituciones registradas; las doce notas anteriores de R2 se conservan y la nueva queda atribuida a DG3/MSCA.

Se conservaron por identidad binaria las 21 figuras de estas cuatro fuentes y por contenido sus siete tablas. Se revisó la maquetación de las 59 páginas PDF (12, 12, 12 y 23). Las ediciones precedentes siguen íntegras tanto en GitHub como en la carpeta privada old; no se modificaron los programas, resultados ni documentos fuente del corpus.

La reconstrucción estándar comprueba 5.832 modelos de refinamiento (17.496 pares), 43.008 modelos de consultas, 11.664 trazas terminales de operadores, 5.625 modelos de recursos (22.500 controles duales) y seis intercalaciones de reserva, sin comprobaciones fallidas. El informe distingue las trazas terminales de la construcción absorbente de primer paso; son reconstrucciones finitas, no nuevas mediciones de campo.

[Programa y resultados](reproduction/REPRODUCTION.md#corpus-to-articles--four-proved-additions). Los enlaces de PR58 y PR60 fijan sus cabezas abiertas: se atribuye su contribución sin presentar esos PR como incorporados al canon. Los cambios listados están aplicados; no constituyen una cola pendiente.
