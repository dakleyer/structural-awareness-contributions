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


## Edición de fluidez y comprensión incorporada — QEA-T083

Se sigue la secuencia cambio–garantía–conservación–renovación. El ejemplo de las probabilidades, las tres vías de reutilización, la capacidad compartida y la contabilidad se explican con transiciones explícitas.

Edición vigente: [v0.12](https://docs.google.com/document/d/1guI7_C5b4xHFWKJh3pCqZgml8tPh9ujaXRbqYI7L1ng/edit). Predecesor íntegro: [v0.11](https://docs.google.com/document/d/1Z4T86Vi_Ah3LWP5TrGqCS7lTc7ArxqeTPJz5Co3nwm8/edit). Los 19 pasajes de lectura, el identificador de edición y los ajustes de formato quedan aplicados. Los textos antes/después completos y el formato antes/después se conservan en el [historial de incorporación](REVISION_HISTORY.md#edición-de-fluidez-y-comprensión-incorporada--qea-t083).

Prioridad Primera; impacto Alto en comprensión; riesgo Bajo, revisado contra las condiciones, cifras y atribuciones; esfuerzo Alto por lectura y verificación de las ediciones completas. Se mantienen los resultados y la fuerza del argumento. No queda un par de esta tanda en la cola pendiente.

AGENT-IVAN-CODEX-QEA-READABILITY-20261206. QEA-T083. Iván Abril Palma. SYNC-20261206-QEA-READABILITY. Planes preparados en 07b84358bd9b7ae2997d482f7992ab29da5c348c y 26f3c105ad243fb60a8410d1452320035c5f714e; incorporados tras cotejo literal y visual.


## Pasada narrativa incorporada — QEA-T084

La precisión puede sobrevivir a la pertinencia. El ejemplo de las marginales conduce a la pregunta conjunta y al trabajo de conservar o renovar la garantía con sus mismas condiciones.

Edición vigente: [v0.13](https://docs.google.com/document/d/1D_QmWBTr2kCEc86LyGxScOH57UfAM55pUyjGx3km7Ho/edit). Predecesor auténtico íntegro: [v0.12](https://docs.google.com/document/d/1guI7_C5b4xHFWKJh3pCqZgml8tPh9ujaXRbqYI7L1ng/edit). Los ocho pasajes y el identificador de edición quedan aplicados.

**Contraste de fidelidad:** La conservación de garantía sigue condicionada a la aplicabilidad demostrada. Se preservan exactamente marginales,independencia justificada,cota y umbral del ejemplo.

Los textos antes/aplicado completos y la reubicación exacta se conservan en el [historial de incorporación](REVISION_HISTORY.md#pasada-narrativa-incorporada--qea-t084). La cola activa no contiene pares pendientes de esta tanda. Prioridad Primera; impacto esperado Alto en interés y continuidad de lectura; riesgo Bajo de contenido,con cotejo completo y verificación de fuentes y objetos; esfuerzo Medio de redacción y Alto de validación/exportación. No se altera el resultado científico.

AGENT-IVAN-CODEX-QEA-NARRATIVE-20261206. QEA-T084. Iván Abril Palma. SYNC-20261206-QEA-NARRATIVE.


## Fidelidad y acabado editorial incorporados — QEA-T085

La conservación de garantías sigue vinculada a restricciones, transporte, defecto verificado y renovación ejecutable dentro de plazo. El mensaje de apertura conserva tesis, aportación específica e idea que debe retener el lector.

Edición vigente: [v0.14](https://docs.google.com/document/d/1om8FufjG2prvQ11SEXOxoO9vYko8TrgSEshdj4UjSPY/edit). Predecesor íntegro: [v0.13](https://docs.google.com/document/d/1D_QmWBTr2kCEc86LyGxScOH57UfAM55pUyjGx3km7Ho/edit), conservado en old. Se han aplicado los 2 pares de texto de este documento, su jerarquía editorial y el pie de identificación. Los pares completos y el formato antes/después están en el [historial acumulativo](REVISION_HISTORY.md#fidelidad-y-acabado-editorial-incorporados--qea-t085). No quedan pares T085 pendientes en esta VNext.

El cuerpo coincide con las sustituciones previstas; figuras, tablas, notas, subíndices y destinos de enlace se conservan. La edición forma parte del cotejo de 176 páginas, con lectura visual de todas las páginas y apertura ampliada. Prioridad Primera; impacto Alto en claridad y presentación; riesgo Bajo de contenido y Medio de paginación, verificado; esfuerzo Alto de validación. Los preparados anteriores siguen visibles en los commits e0566cc4a208633b732bdfb174a17cad56638ddf, 5640aacb1960211bf24f13f1ec750c5a7c26485c y b8331ed89358dd82c184a8eb0ccc2db69f68049e.

AGENT-IVAN-CODEX-QEA-EDITORIAL-PREMIUM-20261206. QEA-T085. Iván Abril Palma. SYNC-20261206-QEA-PREMIUM. Revisión serial de fidelidad y edición.


## Composición premium aplicada — QEA-T087

6 de diciembre de 2026. Edición v0.15: [PDF completo](P4_Adaptive_Quantum_Assessment_Requalification_v0.15.pdf), [DOCX editable](P4_Adaptive_Quantum_Assessment_Requalification_v0.15.docx), [fuente nativa actual](https://docs.google.com/document/d/1au9JpzdEeKDO02W6N5jiqNS5gv_ceQ04n1B5QuDpxtU/edit). Se conserva el [predecessor auténtico v0.14](https://docs.google.com/document/d/1om8FufjG2prvQ11SEXOxoO9vYko8TrgSEshdj4UjSPY/edit) con su identidad original.

La tesis y la aportación existentes quedan reunidas en un recuadro de apertura. Los resultados seleccionados se distinguen con una regla lateral discreta; las tablas usan cabecera oscura, filas alternas y cabecera repetida; las figuras mantienen su relación con las leyendas. Se revisó el PDF completo y se comprobó la igualdad del cuerpo científico, tablas, figuras, notas, subíndices y destinos de enlaces. Los únicos reemplazos de texto identifican la nueva edición en la apertura y el pie.

Los pares literales y los estilos anteriores/posteriores aplicados pasan al [historial acumulativo](REVISION_HISTORY.md#premium-composition--qea-t087). Esta tanda está aplicada y verificada; no queda en la cola pendiente. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Autor/revisor de esta pasada: AGENT-IVAN-CODEX-QEA-PREMIUM-LAYOUT-20261206 (misma revisión serial, no auditor independiente). Iván Abril Palma. QEA-T087. SYNC-20261206-QEA-PREMIUM-LAYOUT.


## Ayudas visuales científicas aplicadas — QEA-T088

6 de diciembre de 2026. Edición v0.16: [PDF completo](P4_Adaptive_Quantum_Assessment_Requalification_v0.16.pdf), [DOCX editable](P4_Adaptive_Quantum_Assessment_Requalification_v0.16.docx), [fuente nativa actual](https://docs.google.com/document/d/15b2SuK8nZfBK4rRDqzxVhsuEv_X34TWidKDNlizGybs/edit). El [predecessor auténtico v0.15](https://docs.google.com/document/d/1au9JpzdEeKDO02W6N5jiqNS5gv_ceQ04n1B5QuDpxtU/edit) conserva su identidad y contenido.

Siete figuras de transporte, conservación, cota y renovación. 7 figuras en 16 páginas. Los rótulos científicos originales se conservan. Se publican [maestros SVG y PNG](reproduction/visual-edition/figure-manifest.json), especificaciones y generación reproducible.

Cuerpo científico exacto respecto al predecessor salvo el identificador de edición; tablas, notas, expresiones y destinos de enlaces conservados. Se revisó visualmente el PDF completo. Google exporta las imágenes a 2048 píxeles de ancho: se comprobó su contenido tras ese remuestreo; los maestros PNG conservan 2400 píxeles y los SVG son vectoriales.

El plan literal antes/después, el inventario y su comprobación pasan al [historial acumulativo](REVISION_HISTORY.md#scientific-visual-edition--qea-t088). Tanda aplicada y verificada; no queda como propuesta pendiente. Las demás auditorías y propuestas permanecen. Autor/revisor: AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206, revisión serial del mismo agente. Iván Abril Palma. QEA-T088. SYNC-20261206-QEA-SCIENTIFIC-VISUALS.


## Calidad de lectura y ejemplos ejecutables aplicados — QEA-T090

6 de diciembre de 2026. **Aplicado y verificado en v0.17.** [PDF completo](P4_Adaptive_Quantum_Assessment_Requalification_v0.17.pdf) · [DOCX editable](P4_Adaptive_Quantum_Assessment_Requalification_v0.17.docx) · [fuente nativa actual](https://docs.google.com/document/d/1Xw5lPtPXpYvLvTThjgkcvoeP0IgAI_d-r_nSXnrJXZ4/edit?usp=drivesdk). Se conserva el [predecessor auténtico v0.16](https://docs.google.com/document/d/15b2SuK8nZfBK4rRDqzxVhsuEv_X34TWidKDNlizGybs/edit) íntegro y con su identidad original.

Aclara la representación del transporte y QAE; calcula con fracciones el último inicio certificado de renovación: 9,362406 minutos.

Revisión completa de 17 páginas y 7 figuras. El código incluido en el artículo se extrajo del DOCX y se ejecutó de nuevo; coincide literalmente con su [programa publicado](reproduction/reader-lab/p4.py) y reproduce el resultado esperado. El bloque completo queda en una sola página. Tablas, notas, fórmulas, subíndices y destinos de enlaces previos conservados; el cuerpo coincide exactamente con los reemplazos y adiciones documentados. Se revisó visualmente la paginación final y se corrigieron los detalles de tamaño o flujo indicados en el plan.

Los pares completos de texto, código y formato aplicados están en el [historial acumulativo](REVISION_HISTORY.md#reader-quality-and-executable-examples--qea-t090); los resultados comunes y las comprobaciones están en el [informe reproducible](reproduction/reader-lab/execution_report.json). Las propuestas de esta tanda han salido de la cola pendiente: no queda una aplicación T090 por realizar. Las auditorías y propuestas anteriores ajenas a esta tanda permanecen visibles. Prioridad Primera; impacto Alto en comprensión y reproducibilidad; riesgo Bajo de contenido y Medio de paginación, comprobado; esfuerzo Alto de validación.

Iván Abril Palma. AGENT-IVAN-CODEX-QEA-SCIENTIFIC-VISUALS-20261206. Revisión serial del mismo agente. QEA-T090. SYNC-20261206-QEA-FIGURE-READABILITY.


## Acabado de producción editorial — QEA-T091 — preparado

6 de diciembre de 2026. Edición v0.17; fuente actual [documento nativo](https://docs.google.com/document/d/1Xw5lPtPXpYvLvTThjgkcvoeP0IgAI_d-r_nSXnrJXZ4/edit), revisión AHj4eMTc5keza2O23wxFFwGXqrDXWWT9qQe1kmn70XlLyggM6N7sXrbZUjjIlMCo_Ur2AlJkoAgudv84npaPPsBMigihe1Bblv9s0OVqq0w. Instrucción de Iván: acabado hiper premium, legible y profesional. Cambios sólo de presentación; la edición y todos los cuerpos científicos conservan su texto. Prioridad Primera; impacto Alto en orientación y lectura; riesgo Bajo de contenido y Medio de composición, con comprobación PDF/DOCX; esfuerzo Medio de validación. Publicación e incorporación autorizadas. El commit 32a5052f1c0929db519ae3e7520f40624cbfd130 preserva exactamente los PDF/DOCX y esta VNext anteriores. Se trabaja en las mismas identidades y nombres, sin nuevas versiones ni copias de artículos.

### Cabecera breve

**Antes:** no hay cabecera predeterminada. El cuerpo y el pie existentes no se sustituyen.

**Después — texto completo añadido a la cabecera:**

```text
Artículo 4: Continuidad y recalificación
```

Formato: 8,5 pt, color gris azulado, una regla inferior fina. Margen de cabecera 24 pt; márgenes de cuerpo intactos. Es orientación de lectura, sin marca de revista o credencial añadida.

### Código: mismo texto, nueva presentación

**Texto antes — completo**

```python
"""Certificate renewal: exact arithmetic includes completion latency."""
from fractions import Fraction as Q
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

survival, horizon = Q(199, 200), 10
threshold, latency = Q(3, 50), Q(2)
beta = 1 - survival**horizon
drift = Q(1, 10000)*sum(survival**j for j in range(horizon))
expiry = (threshold - beta)/drift
latest_start = expiry - latency
valid = lambda start: beta + drift*(Q(start) + latency) <= threshold
assert valid(9) and not valid(10)
assert latest_start < expiry and drift > 0
print(json.dumps({"last_certified_start_minutes":
                  format(float(latest_start), ".6f"),
                  "start_at_9": valid(9), "start_at_10": valid(10)}))
```

**Texto después — completo, idéntico**

```python
"""Certificate renewal: exact arithmetic includes completion latency."""
from fractions import Fraction as Q
import json

if not __debug__:
    raise RuntimeError("Run Python without -O or PYTHONOPTIMIZE.")

survival, horizon = Q(199, 200), 10
threshold, latency = Q(3, 50), Q(2)
beta = 1 - survival**horizon
drift = Q(1, 10000)*sum(survival**j for j in range(horizon))
expiry = (threshold - beta)/drift
latest_start = expiry - latency
valid = lambda start: beta + drift*(Q(start) + latency) <= threshold
assert valid(9) and not valid(10)
assert latest_start < expiry and drift > 0
print(json.dumps({"last_certified_start_minutes":
                  format(float(latest_start), ".6f"),
                  "start_at_9": valid(9), "start_at_10": valid(10)}))
```

Formato posterior: fondo claro, regla lateral de 1,5 pt y colores discretos para palabras reservadas, cadenas, comentarios y números; Consolas 9 pt, espacios e interlineado actuales intactos. Los rangos se calculan con el tokenizador de Python y posiciones UTF-16.

### Referencias y notas: sangría de continuidad

Se alinean las continuaciones de 18 párrafos bibliográficos manuales y 0 párrafos de notas; las listas nativas ya sangradas mantienen su formato. Autores, títulos, años, DOI, vínculos y números permanecen literalmente iguales.

**Antes y después completos de cada pasaje y formato (el campo text es idéntico en ambos):**

```json
{
  "header": {
    "before": null,
    "after": "Artículo 4: Continuidad y recalificación",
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
      "start": 38550,
      "end": 38600,
      "text": "[1] D4 v0.4, §§6.3–6.5 y RQ6–RQ10. Texto completo\n",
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
      "start": 38600,
      "end": 38644,
      "text": "[2] D3 v1.0, D3-S1/C1/C2/R1. Texto completo\n",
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
      "start": 38644,
      "end": 38745,
      "text": "[3] Artículo 3 v0.5, §§2–7/10, selección de consultas y ramas de búsqueda/reparación. Texto completo\n",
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
      "start": 38745,
      "end": 38803,
      "text": "[4] Principio R2 reparada/freeze/R3, v0.2. Texto completo\n",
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
      "start": 38803,
      "end": 39023,
      "text": "[5] QAVA, Hilbert-Space Foundations and Quantum-Assisted Certification of Cascading Risk in Agentic AI, discussion draft, 1 diciembre 2026, proposición 1 y teorema 1. Fuente propuesta sujeta a aprobación. Texto completo\n",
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
      "start": 39023,
      "end": 39142,
      "text": "[6] SA-V1/V6, Value of an Unresolved Frontier and Two-Phase Contextual Requalification, contenido v0.3. Texto completo\n",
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
      "start": 39142,
      "end": 39232,
      "text": "[7] SA-O2/O4/O5, Operational Residual and Online Context Plasticity, v0.1. Texto completo\n",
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
      "start": 39232,
      "end": 39320,
      "text": "[8] 00M, A/B/C/D Semantics and Mathematical Plausibility, v0.8, §§1/4/6. Texto completo\n",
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
      "start": 39320,
      "end": 39423,
      "text": "[9] Egger, Mareček y Woerner (2021), Warm-starting quantum optimization, Quantum 5,479. Texto completo\n",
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
      "start": 39423,
      "end": 39501,
      "text": "[10] Montanaro (2015), Quantum speedup of Monte Carlo methods. Texto completo\n",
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
      "start": 39501,
      "end": 39613,
      "text": "[11] Grinko et al. (2021), Iterative Quantum Amplitude Estimation, npj Quantum Information 7,52. Texto completo\n",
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
      "start": 39613,
      "end": 39710,
      "text": "[12] SA-U5, Mathematical Utility of Metasyntactic Operations, contenido v0.5, §8. Texto completo\n",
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
      "start": 39758,
      "end": 39921,
      "text": "[13] GIUV QAVA / Joaquín Vila Antúnez, Fundamentos cuánticos de la confianza en sistemas de agentes de IA, v0.4, protocolo y transferencia. Fuente: Texto completo\n",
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
      "start": 39921,
      "end": 40001,
      "text": "[14] Anexo UC21 de Artículo 4, v0.3, §§3–5 y Apéndice A. Fuente: Texto completo\n",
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
      "start": 40001,
      "end": 40160,
      "text": "[15] Reconstrucción exacta de ampliaciones del corpus a artículos, QEA-T074: ejemplo absorbente y holguras de operadores no conmutativos. Código y resultados.\n",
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
      "start": 40160,
      "end": 40601,
      "text": "[16] Tegrity.AI, Cuatro mecanismos para aumentar el poder explicativo y reutilizable del corpus, DG2: vida útil de observación y renovación calculada. Borrador PR58, corte 1a26d862. https://github.com/dakleyer/structural-awareness-contributions/blob/1a26d862b48616a803c577e184132a5714b43fbc/research/ecosystem-awareness/baseline/01I-artifacts/acc-auxiliary-model-v0.1/review/incremental-audit-2026-10-26/GENERATIVE_DEVELOPMENT_2026-10-28.md\n",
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
      "start": 40601,
      "end": 40842,
      "text": "[17] Tabuada, P. Event-Triggered Real-Time Scheduling of Stabilizing Control Tasks. Borrador de autor, §§2–4: disparo por estado/error, ejecución y planificación. Fuente primaria: https://www.seas.ucla.edu/~tabuada/Papers/EventTriggered.pdf\n",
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
      "start": 40842,
      "end": 41098,
      "text": "[18] Reconstrucción exacta QEA-T076: ventanas de certificado, latencia y ejemplo absorbente. https://github.com/dakleyer/structural-awareness-contributions/blob/main/research/structural-awareness/publications/reproduction/second-pass/verify_second_pass.py\n",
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
      "start": 36444,
      "end": 36517,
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
      "start": 36517,
      "end": 36553,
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
      "start": 36553,
      "end": 36565,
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
      "start": 36565,
      "end": 36566,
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
      "start": 36566,
      "end": 36584,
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
      "start": 36584,
      "end": 36651,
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
      "start": 36651,
      "end": 36652,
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
      "start": 36652,
      "end": 36688,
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
      "start": 36688,
      "end": 36724,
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
      "start": 36724,
      "end": 36753,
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
      "start": 36753,
      "end": 36814,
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
      "start": 36814,
      "end": 36848,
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
      "start": 36848,
      "end": 36880,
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
      "start": 36880,
      "end": 36949,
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
      "start": 36949,
      "end": 36983,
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
      "start": 36983,
      "end": 37026,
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
      "start": 37026,
      "end": 37076,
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
      "start": 37076,
      "end": 37130,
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
      "start": 37130,
      "end": 37200,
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
      "start": 36444,
      "end": 36517,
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
      "start": 36517,
      "end": 36553,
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
      "start": 36553,
      "end": 36565,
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
      "start": 36565,
      "end": 36566,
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
      "start": 36566,
      "end": 36584,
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
      "start": 36584,
      "end": 36651,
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
      "start": 36651,
      "end": 36652,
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
      "start": 36652,
      "end": 36688,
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
      "start": 36688,
      "end": 36724,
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
      "start": 36724,
      "end": 36753,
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
      "start": 36753,
      "end": 36814,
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
      "start": 36814,
      "end": 36848,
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
      "start": 36848,
      "end": 36880,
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
      "start": 36880,
      "end": 36949,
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
      "start": 36949,
      "end": 36983,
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
      "start": 36983,
      "end": 37026,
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
      "start": 37026,
      "end": 37076,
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
      "start": 37076,
      "end": 37130,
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
      "start": 37130,
      "end": 37200,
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
      "end": 72,
      "kind": "string"
    },
    {
      "start": 73,
      "end": 77,
      "kind": "keyword"
    },
    {
      "start": 88,
      "end": 94,
      "kind": "keyword"
    },
    {
      "start": 104,
      "end": 106,
      "kind": "keyword"
    },
    {
      "start": 109,
      "end": 115,
      "kind": "keyword"
    },
    {
      "start": 122,
      "end": 124,
      "kind": "keyword"
    },
    {
      "start": 125,
      "end": 128,
      "kind": "keyword"
    },
    {
      "start": 144,
      "end": 149,
      "kind": "keyword"
    },
    {
      "start": 163,
      "end": 205,
      "kind": "string"
    },
    {
      "start": 230,
      "end": 233,
      "kind": "number"
    },
    {
      "start": 235,
      "end": 238,
      "kind": "number"
    },
    {
      "start": 241,
      "end": 243,
      "kind": "number"
    },
    {
      "start": 267,
      "end": 268,
      "kind": "number"
    },
    {
      "start": 270,
      "end": 272,
      "kind": "number"
    },
    {
      "start": 277,
      "end": 278,
      "kind": "number"
    },
    {
      "start": 287,
      "end": 288,
      "kind": "number"
    },
    {
      "start": 319,
      "end": 320,
      "kind": "number"
    },
    {
      "start": 322,
      "end": 327,
      "kind": "number"
    },
    {
      "start": 345,
      "end": 348,
      "kind": "keyword"
    },
    {
      "start": 351,
      "end": 353,
      "kind": "keyword"
    },
    {
      "start": 444,
      "end": 450,
      "kind": "keyword"
    },
    {
      "start": 505,
      "end": 511,
      "kind": "keyword"
    },
    {
      "start": 518,
      "end": 519,
      "kind": "number"
    },
    {
      "start": 521,
      "end": 524,
      "kind": "keyword"
    },
    {
      "start": 525,
      "end": 528,
      "kind": "keyword"
    },
    {
      "start": 535,
      "end": 537,
      "kind": "number"
    },
    {
      "start": 539,
      "end": 545,
      "kind": "keyword"
    },
    {
      "start": 568,
      "end": 571,
      "kind": "keyword"
    },
    {
      "start": 580,
      "end": 581,
      "kind": "number"
    },
    {
      "start": 600,
      "end": 630,
      "kind": "string"
    },
    {
      "start": 678,
      "end": 683,
      "kind": "string"
    },
    {
      "start": 704,
      "end": 716,
      "kind": "string"
    },
    {
      "start": 724,
      "end": 725,
      "kind": "number"
    },
    {
      "start": 728,
      "end": 741,
      "kind": "string"
    },
    {
      "start": 749,
      "end": 751,
      "kind": "number"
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
