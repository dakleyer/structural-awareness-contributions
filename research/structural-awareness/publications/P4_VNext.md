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


## Segunda pasada — v0.6 incorporada

La cota de precisión de P1 se usa sólo si su dominio sigue cualificado. A4-R4 añade el tiempo de terminar la renovación, que una decisión de R3 necesita antes de su corte útil; caducar una garantía no significa predecir que ocurra el fallo. El comentario receptor está en R3. La copia de un certificado no reinicia ni reduce por sí misma la edad o el riesgo.

### P4-S2-01 — Identifica la edición actual.

Estado: **aplicado y comprobado**. Fuente anterior: P4 v0.5. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.5
```

Texto después — aplicado completo:

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.6
```

Justificación: Identifica la edición actual.

### P4-S2-02 — Integra el nuevo resultado en el resumen.

Estado: **aplicado y comprobado**. Fuente anterior: P4 v0.5. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Se desarrollan dos vías positivas de conservación: restricción del problema y transporte por reexpresión unitaria fiel. La comparación R2 → congelación → R3 fija el mecanismo general antes del cambio específico y admite evidencia legítima durante la operación. Tres pruebas de cambio y dos controles positivos registran preparación, adaptación, precisión y continuidad. [1–5] Una tercera ruta reutiliza certificados fuera de la cobertura anterior mediante defectos operatoriales verificados y una cota corregida que todavía puede satisfacer el umbral.
```

Texto después — aplicado completo:

```text
Se desarrollan dos vías positivas de conservación: restricción del problema y transporte por reexpresión unitaria fiel. La comparación R2 → congelación → R3 fija el mecanismo general antes del cambio específico y admite evidencia legítima durante la operación. Tres pruebas de cambio y dos controles positivos registran preparación, adaptación, precisión y continuidad. [1–5] Una tercera ruta reutiliza certificados fuera de la cobertura anterior mediante defectos operatoriales verificados y una cota corregida que todavía puede satisfacer el umbral. La nueva ventana de continuidad transforma el margen certificado y su deriva en una fecha límite de renovación que incluye la latencia de completar el trabajo.
```

Justificación: Integra el nuevo resultado en el resumen.

### P4-S2-03 — Añade la sección completa con prueba, ejemplo y contrato de uso.

Estado: **aplicado y comprobado**. Fuente anterior: P4 v0.5. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
5. Actualización selectiva y cálculo variacional
```

Texto después — aplicado completo:

```text
4.2. Vida útil del certificado y momento de iniciar su renovación

La garantía de §4.1 permite calcular cuándo debe estar terminada una nueva cualificación. Distínganse el horizonte T del riesgo evaluado y la edad u del certificado en tiempo operativo. Para cada uso a edad u, el perfil debe cubrir el conjunto inicial y todos los canales del horizonte T completo. Supónganse cotas cualificadas
b(u)≤b₀+L₀u,     ε_t(u)≤ε_t,0+L_tu,     ε_F(u)≤ε_F,0+L_Fu,
con coeficientes no negativos. b acota el término inicial de A4-R3; las otras cantidades acotan sus defectos de paso y terminal. Son datos que debe establecer la cualificación, no constantes inferidas de que el reloj haya avanzado.

Proposición A4-R4 — ventana de continuidad con latencia. Defínanse β₀=b₀+Σε_t,0+ε_F,0 y L=L₀+ΣL_t+L_F. La misma secuencia W certifica
R_T(u)≤min{1,β₀+Lu}.
Si β₀≤τ<1 y L>0, la envolvente mantiene el umbral hasta H=(τ−β₀)/L, inclusive. Si una nueva cualificación tarda como máximo ℓ, debe iniciarse a más tardar en H−ℓ. Para empezar a renovar Δ unidades después de la cualificación actual, la condición suficiente es Δ+ℓ≤H.

Prueba. Sustituir las cotas afines en A4-R3 da β₀+Lu. Esta envolvente es no decreciente. Su última edad certificada se obtiene resolviendo β₀+Lu≤τ, y la cualificación sucesora debe terminar antes de ese límite. La condición temporal se sigue sumando inicio y latencia máxima. ∎

Si L=0, esta envolvente no consume margen con la edad; siguen vigentes las demás condiciones y revocaciones del perfil. Si β₀>τ, el certificado ya no establece el umbral. Si ℓ>H, la ruta de renovación propuesta no garantiza continuidad desde ese punto. La nueva cualificación debe producir un certificado que vuelva a sostener el uso; renovar no reduce por sí solo el riesgo físico.

Ejemplo absorbente. Manténganse T=10 pasos, q₀=0,005 y τ=0,06. Para este ejemplo, una fuente establece que todo el horizonte de uso a edad u minutos tiene tasa a lo sumo q₀+0,0001u; esa envolvente ya incluye cualquier evolución durante la ejecución. Con el W de §4.1,
β₀=1−0,995¹⁰≈0,04888987,
L=0,0001Σ_{j=0}^{9}0,995^j≈0,0009777974 por minuto.
La ventana es H≈11,36241 minutos. Con latencia máxima ℓ=2, el último inicio certificado es aproximadamente 9,36241. Iniciar en el minuto 9 termina a tiempo; iniciar en el 10 termina en el 12 y ya no conserva esta garantía. H es el vencimiento de esta envolvente, no una predicción de fallo en ese instante.

DG2 calcula una vida útil de observación desde una dinámica y su error; el control por eventos de Tabuada aporta un vecino metodológico para programar trabajo según el estado y su margen, incluyendo tiempo de ejecución. A4-R4 aplica esa idea a los defectos explícitos del certificado receptor. [16–17] Su efecto práctico es separar «hay que actualizar» de «hay que empezar antes de esta hora». El coste, la capacidad y el resultado de la renovación se registran; una cola que incumple ℓ no satisface el contrato. La reconstrucción usa fracciones exactas para los plazos, las desigualdades y el ejemplo absorbente. [18]

5. Actualización selectiva y cálculo variacional
```

Justificación: Añade la sección completa con prueba, ejemplo y contrato de uso.

### P4-S2-04 — Conecta el resultado con el producto del artículo.

Estado: **aplicado y comprobado**. Fuente anterior: P4 v0.5. Impacto Alto; riesgo Medio; esfuerzo Medio; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
El protocolo hace comprobable la diferencia entre preparar una solución después de conocer el evento y disponer antes de una capacidad general de recalificación. La computación cuántica participa mediante problemas y accesos cualificados, con precisión, coste y condiciones de reutilización explícitos. El cálculo puede seguir siendo preciso; el contrato establece cuándo esa precisión sigue siendo pertinente para la decisión. La cota con holguras verificadas conserva además una secuencia de prueba cuando su defecto medido aún cabe en el margen de política.
```

Texto después — aplicado completo:

```text
El protocolo hace comprobable la diferencia entre preparar una solución después de conocer el evento y disponer antes de una capacidad general de recalificación. La computación cuántica participa mediante problemas y accesos cualificados, con precisión, coste y condiciones de reutilización explícitos. El cálculo puede seguir siendo preciso; el contrato establece cuándo esa precisión sigue siendo pertinente para la decisión. La cota con holguras verificadas conserva además una secuencia de prueba cuando su defecto medido aún cabe en el margen de política. La nueva ventana de continuidad transforma el margen certificado y su deriva en una fecha límite de renovación que incluye la latencia de completar el trabajo.
```

Justificación: Conecta el resultado con el producto del artículo.

### P4-S2-05 — Añade las fuentes y la ruta exacta de reconstrucción.

Estado: **aplicado y comprobado**. Fuente anterior: P4 v0.5. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Anexo. Edición y procedencia
```

Texto después — aplicado completo:

```text
[16] Tegrity.AI, Cuatro mecanismos para aumentar el poder explicativo y reutilizable del corpus, DG2: vida útil de observación y renovación calculada. Borrador PR58, corte 1a26d862. https://github.com/dakleyer/structural-awareness-contributions/blob/1a26d862b48616a803c577e184132a5714b43fbc/research/ecosystem-awareness/baseline/01I-artifacts/acc-auxiliary-model-v0.1/review/incremental-audit-2026-10-26/GENERATIVE_DEVELOPMENT_2026-10-28.md
[17] Tabuada, P. Event-Triggered Real-Time Scheduling of Stabilizing Control Tasks. Borrador de autor, §§2–4: disparo por estado/error, ejecución y planificación. Fuente primaria: https://www.seas.ucla.edu/~tabuada/Papers/EventTriggered.pdf
[18] Reconstrucción exacta QEA-T076: ventanas de certificado, latencia y ejemplo absorbente. https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/second-pass/verify_second_pass.py
Anexo. Edición y procedencia
```

Justificación: Añade las fuentes y la ruta exacta de reconstrucción.

### P4-S2-06 — Registra la incorporación y conserva la procedencia anterior.

Estado: **aplicado y comprobado**. Fuente anterior: P4 v0.5. Impacto Medio; riesgo Bajo; esfuerzo Bajo; prioridad Primera. Tanda QEA-T076. Dependencias: prueba, fuentes y conciliación descritas en esta sección; incorporación editorial autorizada por Iván.

Texto antes — viejo literal completo:

```text
Versión 0.5. Contribution ID QEA-C-CORPUS-P4-05; QEA-T074, madre QEA-T015; AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206; autor y responsable Iván Abril Palma; SYNC-20261206-QEA-CORPUS-STRENGTH. Edición asistida y prueba algebraica explícita a partir del certificado QAVA. Procedencia conservada: v0.4 QEA-C-INTEGRATE-A4-04, AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205. Las atribuciones y el estado de las aportaciones QAVA/Ximo permanecen; no se asignan nuevas coautorías.
```

Texto después — aplicado completo:

```text
Versión 0.5. Contribution ID QEA-C-CORPUS-P4-05; QEA-T074, madre QEA-T015; AGENT-IVAN-CODEX-QEA-CORPUS-STRENGTH-20261206; autor y responsable Iván Abril Palma; SYNC-20261206-QEA-CORPUS-STRENGTH. Edición asistida y prueba algebraica explícita a partir del certificado QAVA. Procedencia conservada: v0.4 QEA-C-INTEGRATE-A4-04, AGENT-IVAN-CODEX-QEA-VISUAL-EDITION-20261205. Las atribuciones y el estado de las aportaciones QAVA/Ximo permanecen; no se asignan nuevas coautorías.

Edición actual incorporada v0.6: QEA-C-S2-P4-06; QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS. Se añaden prueba y ejemplo de esta segunda pasada; se conservan todas las figuras, tablas, fuentes y resultados anteriores. Predecesor v0.5: https://docs.google.com/document/d/1HHkpa8FVxfgvu-4AjtHCzASxstxpBFQXoDbrpgSBKCQ/edit . Pares aplicados en la misma P4_VNext.
```

Justificación: Registra la incorporación y conserva la procedencia anterior.


Estado de esta tanda: incorporada. Los 23 pares literales y la nota adicional se aplicaron en sus ediciones; las propuestas y auditorías anteriores permanecen visibles como historia. Las fuentes y pruebas del informe común fijan las dependencias; ninguna incorporación se traslada automáticamente a un contrato distinto. Firma QEA-T076; AGENT-IVAN-CODEX-QEA-SECOND-PASS-20261206; Iván Abril Palma; SYNC-20261206-QEA-SECOND-PASS.


### Comprobación de preservación y cierre de esta incorporación

Los cuatro cuerpos coinciden literalmente con sus predecesores más los 23 pares registrados. Se conservan las 21 figuras por bytes y el contenido de las siete tablas; las trece notas nativas anteriores de R2 permanecen y se añadió una. Las ediciones completas tienen 13 páginas (P1), 14 (P3), 13 (P4) y 24 (R2): 64 páginas revisadas visualmente. Los ajustes de maquetación se limitaron a los pasajes añadidos/reemplazados, la conservación de su alineación original y el párrafo final nuevo; no alteran texto. Los siete predecesores nativos se leyeron de vuelta sin cambios. P2, R1, R3 y A4-S1 conservan sus cuerpos. Las únicas VNext receptoras preservan sus prefijos completos. No queda un cambio editorial listo de esta tanda pendiente de incorporar.


## Fuentes FG-TIDA incorporadas — v0.7

#### P4 — v0.7

Estado: incorporado en el sucesor nativo y en su edición de lectura. Prioridad: Primera. Tanda FG-TIDA. Impacto: Alto — Da un encaje operativo concreto al horizonte del certificado y a la renovación bajo cambio de contexto. Riesgo: Bajo — adición explicativa y bibliográfica; no se modifica teorema, modelo, dato, resultado ni contrato de otro documento. Coste/esfuerzo: Medio — lectura de fuentes, contraste de atribución, recálculo cuando procede, exportación y comprobación. Instrucción de Iván: fortalecer e incorporar/publicar los cambios sustentados, con viejo/nuevo y conservación del resto. Dependencia: perfil y alcance de cada fuente, identificados en el propio pasaje. La fuente original del corpus permanece sin editar.

Fuente antes: https://docs.google.com/document/d/1oBksnBiyu6_3LGtUxerAKMtMvPwLHfyHIeaKByCgfyg/edit . Sucesor: https://docs.google.com/document/d/1FmOcNRMK-13hZ9C4KqXtJ5AB83ZAWDWj1izzbFbInFE/edit . Inserción inmediatamente antes del encabezado existente que se conserva.

**Texto antes — viejo literal completo del contexto afectado**

```text
9. Integración del dossier y siguiente trabajo
```

**Texto después — contexto conservado y adición completa**

```text
Un uso concreto del horizonte de validez: attestation y autorización conservadas por separado. El borrador CDRA de Birkholz y Labiod pide resultados frescos ante cambios de componentes, delegación, llamadas a herramientas e intermitencia de conexión; también contempla credenciales para sistemas heredados cuya duración no exceda la del resultado de attestation que las sustenta. Ese contrato da una aplicación directa a §4.2: el certificado debe cubrir la duración completa del uso y la renovación debe comenzar con tiempo para terminar antes del límite calculado. El horizonte procede de la cota y del perfil declarados; el documento CDRA aporta el requisito de ciclo de vida, no una cota numérica intercambiable entre sistemas. [FG3]
El caso de propósito cambiado discutido por Gao conserva la aprobación humana histórica y vuelve a comprobar su aplicabilidad al propósito nuevo antes de continuar. Es la misma disciplina de conservación que usa este artículo: mantener el certificado anterior y recalificar sólo las premisas afectadas. Una historia íntegra permite explicar qué sigue valiendo y qué cálculo debe renovarse, mientras la autoridad para continuar permanece en su dueño operativo. [FG10]
[FG3] Henk Birkholz and Houda Labiod, FG-TIDA WG1 CDRA Charter, draft 0.5, 3 November 2026, §§2–5 and 8, commit 08bb699720e596c474d162b1bf79c01645824313: https://github.com/fg-tida-wg1/wg1-cdra-charter/blob/08bb699720e596c474d162b1bf79c01645824313/charter.md .
[FG10] Lei Gao, Theme 16, applicability of an earlier approval after purpose change, 25 November 2026: https://github.com/FG-TIDA/themes/issues/16#issuecomment-7162116154 .

9. Integración del dossier y siguiente trabajo
```

**Identificación de edición — antes**

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.6
```

**Identificación de edición — después**

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.7
```


**Comprobado y aplicado.** La edición anterior se conserva íntegra; el cuerpo esperado coincide literalmente, y las figuras, tablas y notas anteriores se conservaron. Revisión conjunta: [fuentes, contraste y límites](REVISION_HISTORY.md#fortalecimiento-con-fuentes-fg-tida--qea-t077). Esta adición sale de la cola pendiente: ya está en la edición de lectura. Firma: AGENT-IVAN-CODEX-QEA-FGTIDA-20261206; Iván Abril Palma; QEA-T077.


## Auditoría de argumentos y fuentes — QEA-T078

**Aplicado en v0.8.** [Contraste conjunto y fuentes](REVISION_HISTORY.md#auditoría-y-contraste-adversarial-de-claims--qea-t078).

#### P4 — argumentos y contraargumentos

| Afirmación examinada | Objeción fuerte | Resolución que sostiene el resultado | Evidencia |
|---|---|---|---|
| Reutilización A4-R1 | Restringir C no basta si cambia la dinámica. | También debe estar cubierta toda evolución nueva, con espacio,F,T conservados. | A4-R1 |
| Transporte A4-R2 | Una unitaria podría cambiar la operación física en vez de reexpresarla. | Se transportan juntos C,F,canales,W; la identidad de trazas prueba la misma cota para ese mismo problema reexpresado. | A4-R2 |
| Defectos A4-R3 | Una norma pequeña no equivale a riesgo pequeño sin acumulación. | La prueba acumula las holguras de cada paso y el defecto terminal sobre los estados iniciales admitidos. | A4-R3 |
| Plazo A4-R4 | Frescura al inicio no cubre toda la ejecución ni la cola de renovación. | El perfil de edad cubre el horizonte entero y la renovación usa la latencia máxima; el ejemplo distingue inicio9deinicio10. | A4-R4; reconstrucción T076 |
| Cadena absorbente analítica | La fórmula podría ser sólo una cota arbitraria. | La igualdad se alcanza en la cadena declarada de dos estados; no se traslada a toda dinámica por analogía. | §4; referencia QAVA |
| Interfaz con runtime assurance | Un safety filter clásico ya resuelve la continuidad. | Aporta el patrón monitor/controlador. P4 especifica qué certificado se mantiene y prueba cuándo puede reutilizarse o debe renovarse bajo el perfil receptor. | EC4; A4-R1–R4 |

**Fortalecimiento incorporado — v0.8.** Conecta la recalificación con una arquitectura de control operativo reconocida y aclara el artefacto específico que se conserva. Impacto: Alto. Riesgo: Bajo: adición interpretativa, comparativa y bibliográfica, sin sustituir el modelo ni los resultados. Esfuerzo: Medio: investigación, contraste de fuentes, ejemplos, revisión y validación de preservación. Prioridad: Primera. Tanda de claims y fuentes. Instrucción de Iván: fortalecer con rigor, usar citas que trabajen para el argumento, incorporar/publicar los cambios sustentados y conservar el resto. Estado: aplicado al sucesor; no queda candidato editorial de esta tanda pendiente.

Fuente antes: https://docs.google.com/document/d/1FmOcNRMK-13hZ9C4KqXtJ5AB83ZAWDWj1izzbFbInFE/edit . Sucesor: https://docs.google.com/document/d/1QbkcYiu-IPjovKdY3bGoSN2aQWCQkoog7K2wpQNUmJU/edit . Ubicación: inserción inmediatamente antes del encabezado conservado.

**Texto antes — viejo literal completo del contexto afectado**

```text
9. Integración del dossier y siguiente trabajo
```

**Texto después — adición y contexto conservado completos**

```text
Una arquitectura operativa para usar el certificado. El trabajo de Hobbs y colaboradores sobre runtime assurance separa el controlador que busca rendimiento del mecanismo que monitoriza y modifica una entrada insegura. Esa separación aporta un patrón de integración: un cálculo avanzado puede proponer, mientras un verificador comprueba la garantía que permite usar su resultado. [EC4]
Este artículo hace explícita la continuidad de esa garantía. El receptor conserva el perfil (C,F,Φ,T), los efectos W, sus holguras y el plazo completo del uso. Ante un cambio, A4-R1 permite conservar por restricción; A4-R2 transporta por equivalencia unitaria; A4-R3 cuantifica el defecto nuevo; A4-R4 calcula cuándo debe comenzar la renovación. Así, una modificación no obliga a descartar toda la evaluación ni permite heredarla por una firma intacta. El producto entregable es la evidencia exacta de qué certificado sigue sosteniendo la operación, con qué margen y durante cuánto tiempo.
[EC4] Kerianne L. Hobbs, Mark L. Mote, Matthew C. L. Abate, Samuel Coogan and Eric Feron. Runtime Assurance for Safety-Critical Systems: An Introduction to Safety Filtering Approaches for Complex Control Systems. IEEE Control Systems43(2)(2023):28–65;doi10.1109/MCS.2023.3234380;arXiv2110.03506v2. https://doi.org/10.1109/MCS.2023.3234380 .

9. Integración del dossier y siguiente trabajo
```

**Identificación de edición — antes**

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.7
```

**Identificación de edición — después**

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.8
```

Se conserva la conversación y todas las propuestas previas en la misma VNext. La nueva adición hace explícito el diferencial, sin presentar una técnica clásica como descubrimiento propio ni convertir una hipótesis externa en un resultado adoptado.



## Tres revisiones completadas — QEA-T079 — v0.9

**Estado: APLICADO.** Continúa la única VNext de este artículo. Se preserva todo el expediente anterior. Las tres instrucciones de Iván se resuelven por separado: fuentes IMSV, auditoría de dictámenes previos y una nueva lectura adversarial. [Revisión conjunta](REVISION_HISTORY.md#tres-revisiones-integradas--qea-t079).

### Evidencias IMSV y utilidad en este artículo

Ancla el certificado a evidencia disponible y renovación terminada a tiempo. La referencia y el desarrollo completos están incluidos en el texto aplicado, con origen, estado y pasajes de uso. La fuerza científica viene del argumento y su evidencia; el foro identifica una aplicación y su procedencia.

### Auditoría de las auditorías anteriores

| Dictamen de origen | Contraexamen | Resolución | Pasaje cotejado |
|---|---|---|---|
| T074: restricción, transporte y holgura | ¿Un certificado se aplica a otro problema sólo por conservar el número? | Se conservan objeto, F, T, canales y familia cubierta; A4-R2 transporta todos los objetos juntos y A4-R3 acumula los defectos. Las nuevas referencias operativas hacen inspeccionable el perfil sin cambiar su demostración. | A4-R1–R3 |
| T076: expiración y comienzo de renovación | ¿Una fecha retroactiva o un sello reciente sustituye a la evidencia disponible? | La cota H y el inicio H−ℓ siguen vigentes. La nueva adición distingue emisión/recepción/efectividad y demuestra por qué un dato emitido10:30 no era visible a09:00. El sucesor tiene que terminar a tiempo y sostener el uso. | A4-R4; nueva aplicación antes de §9 |

### Nueva pasada de argumentos y contrargumentos

| Objeción más fuerte | Prueba decisiva | Resultado defendido |
|---|---|---|
| Renovación empieza dentro de H pero termina fuera | Contrastar ℓy el último inicio H−ℓ; ejemplo de inicio9frente10. | La finalización dentro de ventana sostiene continuidad; comenzar tarde deja un intervalo sin esa garantía. |
| Base efectiva09:00 emitida10:30 | Comparar el historial disponible a09:00 y la nueva base recibida después. | La revisión del pasado y la cualificación del nuevo uso son decisiones separadas con registros auténticos. |

### Incorporación quirúrgica

**Impacto esperado:** Alto. **Riesgo:** Bajo. **Esfuerzo:** Medio. **Prioridad:** Primera. **Tanda:** QEA-T079. **Estado:** aplicado en v0.9. Beneficio: Ancla el certificado a evidencia disponible y renovación terminada a tiempo. Riesgo material: atribuir a un foro una validación que corresponde al argumento, o confundir versiones/medidas; se conserva el estado de cada fuente y se revalida el texto junto con sus receptores. El coste incluye releer fuentes, comprobar el retorno de enlaces, preservar y revisar las siete ediciones. Decisión: Iván autorizó fortalecer, incorporar y publicar; no se activan experimentos ni se envían contribuciones institucionales.

**Ubicación:** inmediatamente antes del encabezado literal siguiente en la edición de origen v0.8.

**Texto antes — completo del contexto afectado**

```text
9. Integración del dossier y siguiente trabajo
```

**Texto después — completo, aplicado**

```text
Reloj del certificado y disponibilidad de la evidencia

TG4.1-I-004 y el anexo operativo Cost of Clarity v0.4 separan emisión, verificación, fecha efectiva y última hora útil. Esa distinción hace auditable A4-R4: el registro identifica el estado inicial cualificado, la secuencia W, los defectos admitidos, el horizonte de uso, la ventana restante y la finalización exigida a su sucesor. Una determinación emitida a las 10:30 con efecto declarado desde las 09:00 no era una observación disponible para una política que decidió a las 09:00. Conservar ambos tiempos permite revisar la decisión original y usar la nueva base desde su recepción cualificada. La continuidad se demuestra mediante el margen del certificado y un sucesor terminado dentro de la ventana; un sello reciente o una fecha retroactiva no sustituyen ese cálculo. El anexo de autor suministra el diseño del registro, mientras A4-R1–R4 suministran las condiciones matemáticas de conservación y renovación.
[IM4] Abril Palma, I. TG4.1-I-004 §§9–15; Cost of Clarity for lifecycle decisions, anexo interno candidato v0.4, 29 octubre 2026, apartados de tiempos y establecimiento de premisas. Referencia pública del contrato receptor: https://github.com/dakleyer/structural-awareness-contributions/blob/31032a706b7f7ec908114e6423f4177bf617806e/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md .

9. Integración del dossier y siguiente trabajo
```

**Identificación de edición — antes**

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.8
```

**Identificación de edición — después**

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.9
```

Recepción cruzada: P1 conserva la pregunta; P2 el testigo de ruta; P3 la consulta y certificado; P4 la vigencia; R1 el coste y la transición; R2 la contribución cualificada; R3 el aviso y la respuesta. Las siete VNext registran sus dos lados; ningún receptor hereda una garantía distinta por enlazar el resultado.

Firma: AGENT-IVAN-CODEX-QEA-THREE-REVIEWS-20261206; Iván Abril Palma; QEA-T079; SYNC-20261206-QEA-THREE-REVIEWS. Dos lecturas seriales del mismo agente; no se cuentan como nuevos revisores independientes.


## Investigación de ResearchGate — QEA-T080

**Estado vigente: incorporado y publicado en v0.10, QEA-T081.** Los 1 pares de esta lectura están cerrados. Su texto antes/aplicado completo queda en el [registro de incorporación](REVISION_HISTORY.md#incorporación-de-las-propuestas-de-researchgate--qea-t081); se retira de esta cola activa. La lectura y las decisiones por fuente se conservan debajo.


Los pares de esta lectura se incorporaron en v0.10; véase el cierre y el historial de aplicación.

**Lectura y relación:** Receptor R2: las renovaciones consumen los recursos conjuntos de §3.3; el calendario permite verificar si la latencia ℓ de A4-R4 cubre realmente ambas. La renovación necesita un certificado sucesor que sostenga el uso, además de finalizar en plazo. La motivación térmica no sustituye este contrato operativo.

**Fuentes contrastadas y juicio específico**

- [The Magic Sphere Paradox](https://www.researchgate.net/publication/393884587_The_Magic_Sphere_Paradox_The_Physical_Necessity_of_Infinite_Mathematics_and_the_Finitude_of_Physical_Law_in_any_Universe): No importar el salto E_count=E_total: un coste positivo de contar no prueba que contar agote todo el presupuesto. La compactness de primer orden tampoco prueba esa identidad física. El ejemplo de calendario aporta una obstrucción constructiva sin depender de ese salto.
- [Computational Exergy](https://www.researchgate.net/publication/393842421_Computational_Exergy_A_Unified_Framework_of_Kolmogorov_Complexity_and_Shannon_Entropy): No sustituir suficiencia decisional por compresión. K no es en general computable; una longitud de código no demuestra utilidad para r. No convertir bits a energía, minutos o causalidad sin modelo adicional. La contabilidad propuesta se hace en unidades del recurso real.
- [Dual Arrows of Time in Computational Thermodynamics](https://www.researchgate.net/publication/393842484_Dual_Arrows_of_Time_in_Computational_Thermodynamics_A_Framework_for_Measured_and_Unmeasured_Universes): No aporta una nueva condición necesaria al resultado actual. No importar una segunda flecha física del tiempo o una ley inversa de entropía como validación de decisiones. Mantenerla como programa vecino y usar la pregunta operativa verificable.
- [Structural Conservation of Computational Exergy in Open Systems](https://www.researchgate.net/publication/393842538_Structural_Conservation_of_Computational_Exergy_in_Open_Systems_An_Information-Theroretic_Extension_of_Thermodynamics): La ecuación E_tot=C−K_s−K_b no se conserva sólo porque K_s y K_b aumenten juntos: con C fijo, ambos aumentos reducen E_tot. Se conserva la pregunta de investigación y se usa un nuevo ejemplo de calendario, no una identidad energética no establecida.
- [The Logic Fields Approach — Addressing Criticisms](https://www.researchgate.net/publication/393843743_The_Logic_Fields_Approach_Addressing_Criticisms_and_Clarifying_Conceptspdf): No incorporar terminología de campos lógicos que el lector de los siete artículos no necesita. Conservarla como contexto de la línea térmica. El identificador de exergía que cita no crea por sí solo un DOI independiente para este adjunto.

[Inventario y revisión de las 22 entradas y 27 enlaces PDF](REVISION_HISTORY.md#investigación-de-researchgate--reutilización-concreta-para-los-siete-artículos). Los números cuentan registros y versiones, no auditorías independientes. Las fuentes y sus límites se explican con nombre, pasaje y receptor.

### Comprobación y atribución de esta revisión

Antes literal y localización comprobados contra la fuente nativa vigente de T079, que coincide íntegra con el cuerpo verificado de la publicación d60c012f534b93bb11cdd89c157d56dc8ca03bfb. La incorporación conserva el pasaje anterior completo y todas las fuentes, ecuaciones, resultados, figuras, notas y programas existentes; sólo añade los bloques aprobados y los identificadores de edición. Se conserva el predecesor exacto de esta VNext en el commit anterior; la nueva sección se añade al final.

Revisión serial de AGENT-IVAN-CODEX-QEA-RESEARCHGATE-20261206, QEA-T080; no nueva auditoría de otro agente. Autor y responsable: Iván Abril Palma. SYNC-20261206-QEA-RESEARCHGATE.


Edición incorporada: [v0.10](https://docs.google.com/document/d/10GvuXXPJ0c5WQcDBLfFI_mcXTlu3-1WpO6fpmIoOlxc/edit). Predecesor íntegro: [v0.9](https://docs.google.com/document/d/1Eg9dVRWsXt9f0DJJtTcMfflcVxFez9tb-i7EZAOIKHw/edit). Autorización de Iván: «publica todo lo pendiente». Aplicación y cotejo: AGENT-IVAN-CODEX-QEA-RG-PUBLISH-20261206, QEA-T081, SYNC-20261206-QEA-RG-PUBLISH. No queda ningún par T080 pendiente en esta VNext.


## Mensaje central y diferencial al comienzo — QEA-T082

**Revisión del propósito:** Se contrastaron A4-R1–R4, el calendario conjunto y §10. El foco es continuidad de una garantía bajo cambio, con prueba reutilizable y renovación realizable. La precisión del cálculo y la aplicabilidad del certificado siguen siendo objetos distintos.

El bloque de apertura entrega tres elementos al lector: tesis, aportación específica e idea que debe retener. Conserva el idioma del artículo y se sitúa después de título/autoría, antes del resumen o de las notas editoriales iniciales. La adición no modifica pruebas, resultados ni el resumen existente.


**Incorporación:** el bloque inicial se aplica en [v0.11](https://docs.google.com/document/d/1Z4T86Vi_Ah3LWP5TrGqCS7lTc7ArxqeTPJz5Co3nwm8/edit). Su texto antes/aplicado completo queda en el [historial de incorporación](REVISION_HISTORY.md#aperturas-y-mapa-de-lectura-incorporados--qea-t082). El par MSG-P4-01 sale de esta cola activa; se conserva la revisión del propósito y el predecesor íntegro [v0.10](https://docs.google.com/document/d/10GvuXXPJ0c5WQcDBLfFI_mcXTlu3-1WpO6fpmIoOlxc/edit).

AGENT-IVAN-CODEX-QEA-ARTICLE-MESSAGE-20261206. QEA-T082. Iván Abril Palma. SYNC-20261206-QEA-ARTICLE-MESSAGE.

Estado vigente: aplicado, cotejado y publicado. La intervención consta únicamente del bloque de apertura y del identificador de edición; no cambia el resumen ni las secciones previas. No queda un par de esta tanda pendiente.


## Edición de fluidez y comprensión — QEA-T083

Revisión para un lector que llega por primera vez. Se conserva el idioma del artículo. La intervención separa pregunta, definición, resultado y consecuencia; explica términos al introducirlos y organiza ejemplos y conexiones con fuentes en párrafos legibles. Las pruebas, fórmulas, resultados numéricos, figuras, tablas, notas y referencias siguen siendo parte íntegra del manuscrito.

Fuente literal: [v0.11](https://docs.google.com/document/d/1Z4T86Vi_Ah3LWP5TrGqCS7lTc7ArxqeTPJz5Co3nwm8/edit), publicada en el commit 18b44f33ce2fc4338f529e0267674aec9b2698f8. Se trabaja sobre una edición sucesora v0.12; el predecesor permanece íntegro. Revisor: AGENT-IVAN-CODEX-QEA-READABILITY-20261206, mismo agente, revisión serial. Instrucción de Iván: mejorar fluidez y legibilidad sin perder ni diluir la información; autorización vigente de incorporar y publicar.

Prioridad: Primera. Tanda: edición integral de lectura. Impacto: comprensión más directa del argumento y del uso de cada resultado. Riesgo: Bajo, limitado a formulaciones de prosa; se cotejan las condiciones y la atribución. Esfuerzo: Alto, por la lectura por secciones y la verificación de los ocho documentos y sus exportaciones. Estado: pares preparados, incorporación autorizada en curso.

### READ-P4-01

Ubicación: párrafo fuente 13, índices nativos 980–1360; fuente v0.11.

Texto antes — viejo literal completo:

```text
Una evaluación cuántica puede seguir calculando con precisión una cantidad que ya no responde a la decisión actual. Este artículo mantiene la correspondencia entre operación, pregunta, evidencia, modelo, certificado y cálculo cuando cambia el contexto. El protocolo identifica el cambio material, conserva garantías aplicables y reconstruye lo afectado dentro de la ventana útil.
```

Texto después — propuesto completo:

```text
Una evaluación cuántica puede seguir calculando con precisión una cantidad que ya no responde a la decisión actual. El problema aparece cuando cambia el contexto: hay que comprobar que la operación, la pregunta, la evidencia, el modelo, el certificado y el cálculo siguen correspondiéndose.
Este artículo ofrece un protocolo para mantener esa correspondencia. Identifica el cambio material, conserva las garantías que siguen siendo aplicables y reconstruye la parte afectada dentro de la ventana útil.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-02

Ubicación: párrafo fuente 14, índices nativos 1360–2072; fuente v0.11.

Texto antes — viejo literal completo:

```text
Se desarrollan dos vías positivas de conservación: restricción del problema y transporte por reexpresión unitaria fiel. La comparación R2 → congelación → R3 fija el mecanismo general antes del cambio específico y admite evidencia legítima durante la operación. Tres pruebas de cambio y dos controles positivos registran preparación, adaptación, precisión y continuidad. [1–5] Una tercera ruta reutiliza certificados fuera de la cobertura anterior mediante defectos operatoriales verificados y una cota corregida que todavía puede satisfacer el umbral. La nueva ventana de continuidad transforma el margen certificado y su deriva en una fecha límite de renovación que incluye la latencia de completar el trabajo.
```

Texto después — propuesto completo:

```text
El artículo desarrolla dos vías positivas para conservar garantías: restringir el problema y transportarlas mediante una reexpresión unitaria fiel. La comparación R2 → congelación → R3 fija el mecanismo general antes del cambio específico y admite evidencia legítima durante la operación. Tres pruebas de cambio y dos controles positivos registran preparación, adaptación, precisión y continuidad. [1–5]
Una tercera vía permite reutilizar un certificado fuera de su cobertura anterior. Para ello se verifica el defecto operatorial y se calcula una cota corregida que todavía puede satisfacer el umbral. Finalmente, la ventana de continuidad convierte el margen certificado y su deriva en una fecha límite de renovación. Esa fecha incluye la latencia necesaria para completar el trabajo.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-03

Ubicación: párrafo fuente 18, índices nativos 2321–2868; fuente v0.11.

Texto antes — viejo literal completo:

```text
Dos agentes tienen probabilidad marginal de fallo 0,1. Esos valores admiten probabilidad conjunta entre cero y 0,1; si hay independencia justificada, el valor es 0,01. Una decisión que requiere riesgo conjunto robusto menor o igual que 0,05 no queda sustentada sólo por las marginales ni por un cálculo muy preciso del caso independiente. El borrador QAVA presenta ese ejemplo con distribuciones diagonales clásicas: su función es mostrar la distinción que debe conservar el modelo, no atribuir coherencia física a los agentes. [5, proposición 1]
```

Texto después — propuesto completo:

```text
Dos agentes tienen, cada uno, una probabilidad de fallo de 0,1. Esos dos valores no determinan por sí solos la probabilidad de que fallen juntos: ésta puede estar entre cero y 0,1. Si la independencia está justificada, el valor conjunto es 0,01.
Supongamos que una decisión requiere un riesgo conjunto robusto menor o igual que 0,05. Las probabilidades individuales no bastan para justificarla. Tampoco basta calcular con gran precisión el caso independiente si esa independencia no está establecida. El borrador QAVA presenta el ejemplo mediante distribuciones diagonales clásicas: muestra qué distinción debe conservar el modelo, sin atribuir coherencia física a los agentes. [5, proposición 1]
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-04

Ubicación: párrafo fuente 19, índices nativos 2868–3280; fuente v0.11.

Texto antes — viejo literal completo:

```text
La intervención puede ser positiva. Una fuente cualificada que establezca para la nueva operación una cota conjunta de 0,03 proporciona una base suficiente para el umbral 0,05, si siguen establecidas las demás condiciones. El proceso puede recuperar continuidad sin reconstruir el ecosistema completo. La búsqueda de esa fuente pertenece a la recalificación; el cálculo posterior responde al modelo actualizado.
```

Texto después — propuesto completo:

```text
La recalificación puede recuperar una base suficiente para decidir. Si una fuente cualificada establece para la nueva operación una cota conjunta de 0,03, se satisface el umbral de 0,05 siempre que sigan establecidas las demás condiciones.
Así se recupera continuidad sin reconstruir el ecosistema completo. Buscar esa fuente es parte de la recalificación; el cálculo posterior utiliza el modelo ya actualizado.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-05

Ubicación: párrafo fuente 45, índices nativos 5321–5712; fuente v0.11.

Texto antes — viejo literal completo:

```text
Una evaluación es utilizable para una operación cuando su pregunta coincide con la requerida, el modelo cubre la base admitida, las fuentes y el acceso siguen siendo elegibles, la garantía matemática o estadística aplica a esa versión y la respuesta alcanza la precisión y el plazo declarados. La autoridad de actuar se comprueba por su propia ruta; un riesgo bajo no constituye un permiso.
```

Texto después — propuesto completo:

```text
Para saber si una evaluación puede usarse en una operación, se comprueban cinco correspondencias. La pregunta debe ser la requerida; el modelo debe cubrir la base admitida; las fuentes y el acceso deben seguir siendo elegibles; la garantía matemática o estadística debe aplicar a esa versión; y la respuesta debe alcanzar la precisión y el plazo declarados.
La autoridad para actuar se comprueba por su propia ruta. Un riesgo bajo no constituye un permiso.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-06

Ubicación: párrafo fuente 46, índices nativos 5712–6124; fuente v0.11.

Texto antes — viejo literal completo:

```text
El proceso registra cuatro disposiciones: conservar con una prueba de aplicabilidad; revalidar obligaciones identificadas; reconstruir la parte que perdió correspondencia; o declarar que la base no queda establecida dentro de las condiciones actuales. Las ramas cuyo fundamento sigue vigente pueden continuar. La regla de decisión debe identificar el cambio observable y qué relación o conclusión depende de él.
```

Texto después — propuesto completo:

```text
El proceso permite cuatro respuestas al cambio: conservar, aportando una prueba de aplicabilidad; revalidar obligaciones identificadas; reconstruir la parte que perdió correspondencia; o declarar que la base no queda establecida en las condiciones actuales.
Las ramas cuyo fundamento sigue vigente pueden continuar. La regla de decisión debe indicar qué cambio observable se ha producido y qué relación o conclusión depende de él.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-07

Ubicación: párrafo fuente 81, índices nativos 12899–13571; fuente v0.11.

Texto antes — viejo literal completo:

```text
La consecuencia positiva es una ruta adicional de continuidad: conservar el objeto de prueba, verificar qué desigualdades cambian y cobrar explícitamente el margen consumido. El ahorro de trabajo se evalúa con la contabilidad de reutilización SA-U5; no se identifica con un ahorro del solver o con ventaja cuántica. [12] La reconstrucción exacta comprueba el ejemplo absorbente y 11.664 trayectorias de efectos terminales en matrices reales de dos dimensiones, con operaciones no conmutativas, sus mezclas y verificación de positividad de las holguras. Estas últimas son pruebas algebraicas del límite terminal, separadas de la interpretación absorbente del ejemplo. [15]
```

Texto después — propuesto completo:

```text
Esta tercera vía conserva el objeto de prueba, comprueba qué desigualdades cambian y contabiliza el margen consumido. El ahorro de trabajo se evalúa con la contabilidad de reutilización SA-U5; se distingue del ahorro del solver y de la ventaja cuántica. [12]
La reconstrucción exacta comprueba el ejemplo absorbente y 11.664 trayectorias de efectos terminales en matrices reales de dos dimensiones. Incluye operaciones no conmutativas, sus mezclas y la verificación de positividad de las holguras. Estas últimas son pruebas algebraicas del límite terminal, separadas de la interpretación absorbente del ejemplo. [15]
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-08

Ubicación: párrafo fuente 102, índices nativos 15998–16617; fuente v0.11.

Texto antes — viejo literal completo:

```text
DG2 calcula una vida útil de observación desde una dinámica y su error; el control por eventos de Tabuada aporta un vecino metodológico para programar trabajo según el estado y su margen, incluyendo tiempo de ejecución. A4-R4 aplica esa idea a los defectos explícitos del certificado receptor. [16–17] Su efecto práctico es separar «hay que actualizar» de «hay que empezar antes de esta hora». El coste, la capacidad y el resultado de la renovación se registran; una cola que incumple ℓ no satisface el contrato. La reconstrucción usa fracciones exactas para los plazos, las desigualdades y el ejemplo absorbente. [18]
```

Texto después — propuesto completo:

```text
La fecha de renovación conecta con dos trabajos previos. DG2 calcula una vida útil de observación a partir de una dinámica y de su error. El control por eventos de Tabuada programa trabajo según el estado y su margen, incluyendo el tiempo de ejecución. A4-R4 aplica esta idea a los defectos explícitos del certificado receptor. [16–17]
El resultado práctico es una hora de inicio: además de saber que hay que actualizar, se sabe cuándo debe empezar la renovación. Se registran su coste, capacidad y resultado; una cola que incumple ℓ no satisface el contrato. La reconstrucción usa fracciones exactas para los plazos, las desigualdades y el ejemplo absorbente. [18]
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-09

Ubicación: párrafo fuente 110, índices nativos 17473–18053; fuente v0.11.

Texto antes — viejo literal completo:

```text
La comprobación reutiliza el modelo de recursos conjuntos de R2, §3.3: cada renovación es una obligación con fecha límite H_i, cualificación y consumo por intervalo; el plan reserva todos los recursos de cada tarea sin superponer usos incompatibles. En el modelo finito, una asignación completa que satisface esos consumos y termina a más tardar en cada H_i es el testigo de renovación conjunta. El resultado R4 conserva su condición: iniciar a tiempo y completar el sucesor antes de agotar el margen certificado. El nuevo testigo establece cuándo la capacidad permite cumplirla.
```

Texto después — propuesto completo:

```text
Para comprobar si varias renovaciones pueden completarse juntas, se reutiliza el modelo de recursos de R2, §3.3. Cada renovación es una obligación con fecha límite H_i, cualificación y consumo por intervalo. El plan reserva todos los recursos de cada tarea sin superponer usos incompatibles.
En el modelo finito, el testigo de renovación conjunta es una asignación completa que respeta esos consumos y termina a más tardar en cada H_i. R4 sigue exigiendo iniciar a tiempo y completar el sucesor antes de agotar el margen certificado. El nuevo testigo establece cuándo la capacidad disponible permite cumplir esa condición.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-10

Ubicación: párrafo fuente 117, índices nativos 19449–19813; fuente v0.11.

Texto antes — viejo literal completo:

```text
La continuidad selectiva distingue por ello: términos del modelo reutilizados, condiciones revalidadas, inicialización o estado reutilizado, subcircuitos conservados y trabajo de búsqueda efectivamente ahorrado. Warm-start es una estrategia a medir; una actualización local no le garantiza una cuenca óptima ni una búsqueda confinada a los términos cambiados. [9]
```

Texto después — propuesto completo:

```text
Para medir la continuidad selectiva se registran por separado los términos del modelo reutilizados, las condiciones revalidadas, la inicialización o el estado reutilizado, los subcircuitos conservados y el trabajo de búsqueda efectivamente ahorrado.
El warm-start —reutilizar una inicialización previa— es una estrategia que debe medirse. Una actualización local no garantiza por sí sola una cuenca óptima ni una búsqueda confinada a los términos cambiados. [9]
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-11

Ubicación: párrafo fuente 124, índices nativos 20928–21360; fuente v0.11.

Texto antes — viejo literal completo:

```text
R3. Se admite un cambio material no cubierto por la preparación específica defendida, sin retirar defensas legítimas ni entregar a ninguno la reparación del evento puntuado. Se conserva la oportunidad de observación y acceso acordada. La información legítima puede llegar después del cambio; la capacidad para captarla, conservarla y revisarla estaba instalada antes. No se confunde preparación general con conocimiento del futuro.
```

Texto después — propuesto completo:

```text
R3. Se introduce un cambio material que no estaba cubierto por la preparación específica defendida. Se mantienen las defensas legítimas y la oportunidad de observación y acceso acordada, sin entregar a ninguno la reparación del evento puntuado.
La información legítima puede llegar después del cambio. Lo que estaba instalado antes era la capacidad general para captarla, conservarla y revisarla. Ésta es la diferencia entre preparación general y conocimiento del futuro.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-12

Ubicación: párrafo fuente 152, índices nativos 24580–25450; fuente v0.11.

Texto antes — viejo literal completo:

```text
CP2 comprueba la precisión de p para el mismo problema; el certificado robusto exige además las obligaciones sobre C y Φ. Repetir dos estimaciones próximas no prueba que el modelo siga correspondiendo a la operación. El protocolo de Ximo añade un módulo de alerta temprana separado: episodios reservados, señales disponibles antes de una hora límite y tasa sintética de estrés 0,1 %. Se fijan horizonte, falsas alarmas, mejora mínima útil y nivel de confianza. La precisión solicitada debe discriminar ese régimen de probabilidad. Para una mejora definida como diferencia frente al mejor comparador clásico, si el límite superior de su intervalo queda por debajo de la mejora mínima, se descarta esa ventaja en las condiciones ensayadas; si cruza el umbral, sigue sin resolverse. La calidad predictiva de la alerta y el coste de estimar p se informan por separado. [13]
```

Texto después — propuesto completo:

```text
CP2 comprueba la precisión de p para el mismo problema. El certificado robusto exige además cumplir las obligaciones sobre C y Φ: dos estimaciones próximas no prueban, por sí solas, que el modelo siga correspondiendo a la operación.
El protocolo de Ximo incorpora un módulo separado de alerta temprana. Usa episodios reservados, señales disponibles antes de una hora límite y una tasa sintética de estrés de 0,1 %. Se fijan el horizonte, las falsas alarmas, la mejora mínima útil y el nivel de confianza. La precisión solicitada debe permitir distinguir ese régimen de probabilidad.
La mejora se define frente al mejor comparador clásico. Si el límite superior de su intervalo queda por debajo de la mejora mínima, se descarta esa ventaja en las condiciones ensayadas. Si el intervalo cruza el umbral, la cuestión sigue sin resolverse. La calidad predictiva de la alerta y el coste de estimar p se informan por separado. [13]
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-13

Ubicación: párrafo fuente 153, índices nativos 25450–26110; fuente v0.11.

Texto antes — viejo literal completo:

```text
Se incluyen cinco controles complementarios: modificación irrelevante; fuente nueva material; capacidad de respuesta que deja de llegar a tiempo; contraejemplo de óptimo no local de §5; y evaluador deliberadamente insensible a un dato decisivo, siguiendo el control de Xinghua recogido por Ximo. Este último debe registrar una omisión de revisión; el cambio irrelevante debe conservar una conclusión respaldada. Las métricas separan conclusiones sin respaldo, omisiones de revisión y derivaciones innecesarias. Detección, revisión completada, decisión autorizada y efecto observado permanecen diferenciados: emitir una solicitud no cuenta como atenderla. [13]
```

Texto después — propuesto completo:

```text
Se incluyen cinco controles complementarios: una modificación irrelevante; una fuente nueva material; una capacidad de respuesta que deja de llegar a tiempo; el contraejemplo de óptimo no local de §5; y un evaluador deliberadamente insensible a un dato decisivo, siguiendo el control de Xinghua recogido por Ximo.
El último control debe registrar una omisión de revisión; el cambio irrelevante debe conservar una conclusión respaldada. Las métricas distinguen conclusiones sin respaldo, omisiones de revisión y derivaciones innecesarias. También distinguen detección, revisión completada, decisión autorizada y efecto observado: emitir una solicitud no cuenta como atenderla. [13]
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-14

Ubicación: párrafo fuente 158, índices nativos 27048–27506; fuente v0.11.

Texto antes — viejo literal completo:

```text
El coste completo comprende descubrimiento, captura y conservación de trazas, adquisición y cualificación de fuentes, modelado, construcción del problema, compilación, preparación, cálculo, verificación, intervención humana, mantenimiento y nueva preparación por cambio. Se declara qué es compartido, qué se amortiza y qué sigue sin medir. Tiempo, recursos computacionales, coste económico y capacidad humana se mantienen comparables dentro de cada balance.
```

Texto después — propuesto completo:

```text
El balance de coste sigue el proceso completo: descubrimiento; captura y conservación de trazas; adquisición y cualificación de fuentes; modelado y construcción del problema; compilación y preparación; cálculo y verificación; intervención humana; mantenimiento; y nueva preparación ante un cambio.
Se indica qué trabajo es compartido, qué coste se amortiza y qué sigue sin medir. Dentro de cada balance se mantienen comparables el tiempo, los recursos computacionales, el coste económico y la capacidad humana.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-15

Ubicación: párrafo fuente 161, índices nativos 28461–28864; fuente v0.11.

Texto antes — viejo literal completo:

```text
Un resultado completo entrega una trayectoria: base inicial, cambio observable, reconocimiento, obligaciones conservadas y reabiertas, evidencia obtenida, nueva conclusión, acción autorizada y efecto. Se compara calidad de decisión, cumplimiento de plazo, residual material explícito, coste total y continuidad. Así se preserva el diferencial prospectivo junto con el valor positivo de la conservación.
```

Texto después — propuesto completo:

```text
El resultado completo se presenta como una trayectoria: base inicial, cambio observable, reconocimiento, obligaciones conservadas y reabiertas, evidencia obtenida, nueva conclusión, acción autorizada y efecto.
Esa trayectoria permite comparar la calidad de la decisión, el cumplimiento del plazo, el residual material explícito, el coste total y la continuidad. Así se preservan tanto el diferencial prospectivo como el valor positivo de conservar lo que sigue siendo válido.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-16

Ubicación: párrafo fuente 168, índices nativos 30889–31479; fuente v0.11.

Texto antes — viejo literal completo:

```text
Este artículo hace explícita la continuidad de esa garantía. El receptor conserva el perfil (C,F,Φ,T), los efectos W, sus holguras y el plazo completo del uso. Ante un cambio, A4-R1 permite conservar por restricción; A4-R2 transporta por equivalencia unitaria; A4-R3 cuantifica el defecto nuevo; A4-R4 calcula cuándo debe comenzar la renovación. Así, una modificación no obliga a descartar toda la evaluación ni permite heredarla por una firma intacta. El producto entregable es la evidencia exacta de qué certificado sigue sosteniendo la operación, con qué margen y durante cuánto tiempo.
```

Texto después — propuesto completo:

```text
La continuidad de la garantía se comprueba conservando el perfil (C,F,Φ,T), los efectos W, sus holguras y el plazo completo del uso. Cada resultado aporta una vía concreta: A4-R1 permite conservar por restricción; A4-R2 transporta por equivalencia unitaria; A4-R3 cuantifica el defecto nuevo; y A4-R4 calcula cuándo debe comenzar la renovación.
Así se puede mantener parte de una evaluación tras un cambio, con una prueba de su aplicabilidad. Una firma intacta no basta para heredarla. El producto entregable identifica qué certificado sigue sosteniendo la operación, con qué margen y durante cuánto tiempo.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-17

Ubicación: párrafo fuente 183, índices nativos 35488–36209; fuente v0.11.

Texto antes — viejo literal completo:

```text
El protocolo hace comprobable la diferencia entre preparar una solución después de conocer el evento y disponer antes de una capacidad general de recalificación. La computación cuántica participa mediante problemas y accesos cualificados, con precisión, coste y condiciones de reutilización explícitos. El cálculo puede seguir siendo preciso; el contrato establece cuándo esa precisión sigue siendo pertinente para la decisión. La cota con holguras verificadas conserva además una secuencia de prueba cuando su defecto medido aún cabe en el margen de política. La nueva ventana de continuidad transforma el margen certificado y su deriva en una fecha límite de renovación que incluye la latencia de completar el trabajo.
```

Texto después — propuesto completo:

```text
El protocolo permite comprobar una diferencia central: preparar una solución después de conocer el evento frente a disponer, antes de él, de una capacidad general de recalificación. La computación cuántica participa mediante problemas y accesos cualificados, con precisión, coste y condiciones de reutilización explícitos.
Un cálculo puede seguir siendo preciso después de un cambio. El contrato establece cuándo esa precisión sigue siendo pertinente para la decisión. La cota con holguras verificadas conserva una secuencia de prueba cuando su defecto medido aún cabe en el margen de política. La ventana de continuidad convierte ese margen y su deriva en una fecha límite de renovación que incluye el tiempo necesario para completar el trabajo.
```

Razón: Separar la pregunta, el mecanismo y su consecuencia práctica; explicar la secuencia sin alterar condiciones ni resultados. Impacto Alto; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-18

Ubicación: párrafo fuente 162, índices nativos 28864–29601; fuente v0.11.

Texto antes — viejo literal completo:

```text
Un uso concreto del horizonte de validez: attestation y autorización conservadas por separado. El borrador CDRA de Birkholz y Labiod pide resultados frescos ante cambios de componentes, delegación, llamadas a herramientas e intermitencia de conexión; también contempla credenciales para sistemas heredados cuya duración no exceda la del resultado de attestation que las sustenta. Ese contrato da una aplicación directa a §4.2: el certificado debe cubrir la duración completa del uso y la renovación debe comenzar con tiempo para terminar antes del límite calculado. El horizonte procede de la cota y del perfil declarados; el documento CDRA aporta el requisito de ciclo de vida, no una cota numérica intercambiable entre sistemas. [FG3]
```

Texto después — propuesto completo:

```text
Un uso concreto del horizonte de validez: attestation y autorización conservadas por separado. El borrador CDRA de Birkholz y Labiod pide resultados frescos ante cambios de componentes, delegación, llamadas a herramientas e intermitencia de conexión; también contempla credenciales para sistemas heredados cuya duración no exceda la del resultado de attestation que las sustenta.
Ese contrato da una aplicación directa a §4.2: el certificado debe cubrir la duración completa del uso y la renovación debe comenzar con tiempo para terminar antes del límite calculado. El horizonte procede de la cota y del perfil declarados; el documento CDRA aporta el requisito de ciclo de vida, no una cota numérica intercambiable entre sistemas. [FG3]
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-19

Ubicación: párrafo fuente 173, índices nativos 31877–32793; fuente v0.11.

Texto antes — viejo literal completo:

```text
TG4.1-I-004 y el anexo operativo Cost of Clarity v0.4 separan emisión, verificación, fecha efectiva y última hora útil. Esa distinción hace auditable A4-R4: el registro identifica el estado inicial cualificado, la secuencia W, los defectos admitidos, el horizonte de uso, la ventana restante y la finalización exigida a su sucesor. Una determinación emitida a las 10:30 con efecto declarado desde las 09:00 no era una observación disponible para una política que decidió a las 09:00. Conservar ambos tiempos permite revisar la decisión original y usar la nueva base desde su recepción cualificada. La continuidad se demuestra mediante el margen del certificado y un sucesor terminado dentro de la ventana; un sello reciente o una fecha retroactiva no sustituyen ese cálculo. El anexo de autor suministra el diseño del registro, mientras A4-R1–R4 suministran las condiciones matemáticas de conservación y renovación.
```

Texto después — propuesto completo:

```text
TG4.1-I-004 y el anexo operativo Cost of Clarity v0.4 separan emisión, verificación, fecha efectiva y última hora útil. Esa distinción hace auditable A4-R4: el registro identifica el estado inicial cualificado, la secuencia W, los defectos admitidos, el horizonte de uso, la ventana restante y la finalización exigida a su sucesor.
Una determinación emitida a las 10:30 con efecto declarado desde las 09:00 no era una observación disponible para una política que decidió a las 09:00. Conservar ambos tiempos permite revisar la decisión original y usar la nueva base desde su recepción cualificada.
La continuidad se demuestra mediante el margen del certificado y un sucesor terminado dentro de la ventana; un sello reciente o una fecha retroactiva no sustituyen ese cálculo. El anexo de autor suministra el diseño del registro, mientras A4-R1–R4 suministran las condiciones matemáticas de conservación y renovación.
```

Razón: Dividir el párrafo en unidades de argumento y consecuencia, conservando literalmente todas sus palabras, signos, cifras y referencias. Impacto Medio; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.

### READ-P4-VERSION

Ubicación: párrafo fuente 2, índices nativos 90–171; fuente v0.11.

Texto antes — viejo literal completo:

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.11
```

Texto después — propuesto completo:

```text
Contrato operativo, conservación de certificados y protocolo prospectivo — v0.12
```

Razón: Identificar la nueva edición de lectura; conservar la fecha de origen y las referencias históricas. Impacto Bajo; riesgo Bajo. Dependencia: conservar la misma formulación matemática, los supuestos, los datos y la procedencia; verificar texto completo y objetos al exportar.



### Ajuste de paginación y tipografía detectado al renderizar

La revisión visual identifica separadores que permiten dejar un encabezado al pie de página y un estilo de título heredado en un párrafo de cierre de R1. Se corrige sólo formato, sin cambiar un carácter de contenido. Fuente exacta: edición sucesora v0.12, revisión nativa AHj4eMRSVG1QPuSCkncfdjf6vMP8bshf-wBVszUjPYay7yXf7FfYD--3fY9vXUu4mKYyDBD8-ODXepi0xhqYBOZ104yN9ITdBv4oYvF0OzU. Estos ajustes forman parte de la misma edición de lectura.

#### READ-P4-PAGE-1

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

#### READ-P4-PAGE-2

Encabezado asociado: 2. Un vocabulario común con D4 y QAVA

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.

#### READ-P4-PAGE-3

Encabezado asociado: 4.1. Reutilización con defecto verificado: una cota para cambios fuera de la cobertura anterior

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.

#### READ-P4-PAGE-4

Encabezado asociado: 4.2. Vida útil del certificado y momento de iniciar su renovación

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.

#### READ-P4-PAGE-5

Encabezado asociado: 4.3. Renovaciones simultáneas y capacidad cualificada

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.

#### READ-P4-PAGE-6

Encabezado asociado: 7. Tres pruebas de cambio y dos controles positivos

Texto antes (completo):

```text


```

Texto después (mismo contenido completo):

```text


```

Formato antes: `{"keepWithNext":false}`.

Formato después: `{"keepWithNext":true}`.

Razón: Mantener el encabezado unido al primer párrafo de contenido aunque haya un separador vacío. Prioridad Primera; impacto Medio; riesgo Bajo; esfuerzo Bajo. Decisión: edición de legibilidad autorizada por Iván.
