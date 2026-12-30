# Del billete vendido al viaje realizado

En el Caribe mexicano, xSeil organizaba viajes que ya se habían vendido. Los ejemplos de Car Evolution trasladan el problema a otros entornos. Una tercera lectura, a partir de Phylons, pregunta qué podía saberse en el momento de decidir.

[Atlas completo](cards.md) · Perspective Beyond · 30 de diciembre de 2026

- [El viaje se vendió antes de saber qué autobús iba a hacerlo](#g27)
- [Lo que se puede calcular antes de vender la última plaza](#c01)
- [¿Cuándo se puede dejar de buscar por un camino?](#c07)
- [Quedan seis plazas para un grupo de seis. ¿En cuántos autobuses?](#c05)
- [Hay sitio para todos. Falta saber si todos pueden viajar](#c06)
- [El autobús queda libre a las seis. ¿Y el conductor?](#c02)
- [Nueve pasajeros y cuatro alternativas en Tarongers](#c03)
- [¿A quién más le cambiaron el viaje?](#c04)
- [¿Quién responde del viaje cuando participan varios operadores?](#g30)
- [Los pasajeros que el autobús nunca llegó a contar](#c18)
- [La reserva sigue siendo la misma aunque cambie el vehículo](#c14)
- [Dos salidas cuentan con el mismo autobús](#c44)
- [El autobús pasó por el hotel. ¿Subió el pasajero?](#c10)
- [El máximo de las diez se conoció más tarde](#g28)
- [¿Cuánto pasado hace falta para entender el presente?](#c17)
- [La misma gráfica, vista dos minutos antes](#c42)
- [Al corregir una lectura, ¿qué más hay que corregir?](#c13)

## G27

### El viaje se vendió antes de saber qué autobús iba a hacerlo

xSeil fue un sistema de planificación de transporte de pasajeros utilizado en el Caribe mexicano en 2016 y 2017. Su punto de partida era una promesa que la empresa ya había hecho al vender una excursión.

En su reconstrucción técnica de xSeil, Iván Abril Palma explica una dificultad que el pasajero apenas ve. Cuando compra el viaje, ya puede saber a qué hora van a recogerlo. La empresa todavía desconoce cuántas personas más viajarán ese día y qué vehículos tendrá disponibles.

Una ruta corta puede dejar aislado al último grupo que falta por recoger. Reservar un autobús grande para ese grupo puede obligar a alquilar otro vehículo más tarde. Cada asignación altera las opciones que quedan para los demás.

El equipo de operación podía comparar escenarios dando distinto peso a los trasbordos, la ocupación o el uso de vehículos adicionales. La pregunta que merece abrir la comparación es muy sencilla. ¿Qué promesa al pasajero se mantiene en todos los escenarios?

**Fuentes**

- [jubap.net · xSeil VRP](https://jubap.net/xseil-vrp/)
- [jubap.net · xSeil: Scenario-Based Planning and Human-Governed Computation](https://jubap.net/xseil-scenario-based-planning-human-governed-computation/)
- [jubap.net · JubAp.Net © xSeil Whitepaper](https://jubap.net/jubap-net-xseil-whitepaper/)

El horario de recogida obliga a adelantar las comprobaciones que pueden resolverse antes de conocer la demanda final. [Lo que se puede calcular antes de vender la última plaza](#c01)

## C01

### Lo que se puede calcular antes de vender la última plaza

El cálculo anticipado prepara combinaciones que respetan las reglas conocidas y deja para el momento de la decisión las comprobaciones que dependen de la operación real.

En la reconstrucción de xSeil, Iván Abril Palma describe cómo se preparaban secuencias de paradas antes del cierre de la planificación. Para añadir una parada había que conocer el tiempo de enlace, considerar el embarque y respetar los horarios y la duración máxima del trayecto.

Supongamos que dos hoteles están a veinte minutos y que el horario deja diez para pasar del primero al segundo. Si se mantienen esas condiciones, recibir la lista definitiva de pasajeros no va a acercar los hoteles. Esa comprobación se puede adelantar.

En cambio, para elegir entre dos recorridos posibles hace falta saber qué autobuses quedan libres. La biblioteca de recorridos ahorra tiempo precisamente cuando menos queda para cerrar el plan.

**Fuentes**

- [jubap.net · xSeil VRP](https://jubap.net/xseil-vrp/)
- [jubap.net · xSeil: Scenario-Based Planning and Human-Governed Computation](https://jubap.net/xseil-scenario-based-planning-human-governed-computation/)

Una biblioteca de rutas sólo puede omitir recorridos por razones que sigan siendo válidas cuando crezca el recorrido. [¿Cuándo se puede dejar de buscar por un camino?](#c07)

## C07

### ¿Cuándo se puede dejar de buscar por un camino?

Para descartar de una vez toda una familia de recorridos hace falta demostrar que ninguna ampliación permitida de ese recorrido puede corregir el incumplimiento.

El estudio técnico de xSeil describe una construcción por etapas. Se parte de recorridos cortos y se añade una parada cada vez. La decisión de dejar de ampliar uno de ellos merece tanto cuidado como la de seleccionarlo.

Si el recorrido ya supera la duración máxima y sólo se permite añadir tramos al final sin acortar los anteriores, ninguna ampliación lo arreglará. Se puede cerrar esa rama de la búsqueda.

Con la ocupación ocurre otra cosa. Un autobús medio vacío al salir del primer hotel puede llenarse en el segundo. Descartarlo por su ocupación inicial podría eliminar el viaje que más convenía. La diferencia está en lo que todavía puede cambiar.

**Fuentes**

- [jubap.net · xSeil VRP](https://jubap.net/xseil-vrp/)
- [jubap.net · xSeil: Scenario-Based Planning and Human-Governed Computation](https://jubap.net/xseil-scenario-based-planning-human-governed-computation/)

Descartar una ampliación imposible y retirar un grupo completo para buscarle otro vehículo son decisiones distintas. [Quedan seis plazas para un grupo de seis. ¿En cuántos autobuses?](#c05)

## C05

### Quedan seis plazas para un grupo de seis. ¿En cuántos autobuses?

Un compromiso indivisible obliga a asignar al grupo completo a una misma unidad en el tramo acordado.

El estudio de Iván Abril Palma sobre xSeil corrige un detalle de las primeras descripciones del sistema. Al ajustar la ocupación, el programa retiraba grupos completos de una propuesta. La unidad que cambiaba de vehículo era el grupo.

Un ejemplo muestra por qué importa la precisión. Quedan cuatro plazas en un autobús y dos en otro. Para seis viajeros con reservas independientes puede haber solución. Para una familia de seis que contrató viajar junta, sigue faltando un vehículo.

El recuento de plazas es idéntico. Para decidir qué se puede ofrecer hace falta conservar también la condición bajo la que se vendieron esas plazas.

**Fuentes**

- [jubap.net · xSeil VRP](https://jubap.net/xseil-vrp/)

Mantener unido al grupo es una de las condiciones que debe cumplir el viaje completo. [Hay sitio para todos. Falta saber si todos pueden viajar](#c06)

## C06

### Hay sitio para todos. Falta saber si todos pueden viajar

Un grupo puede utilizar un servicio cuando la combinación elegida cumple a la vez las condiciones de todos sus integrantes y de cada tramo del viaje.

En los casos simulados de Car Evolution en València, una reserva requiere plataforma para silla de ruedas. En la franja considerada ningún vehículo disponible para esa reserva dispone de ella. El plan deja visible la solicitud pendiente.

Imaginemos ahora que el grupo tiene que cambiar de autobús. El primero dispone de plataforma y llega a tiempo. El segundo también tiene plataforma, pero sale cinco minutos antes de que llegue el primero. Las dos fichas de vehículo son correctas y el viaje sigue sin poder hacerse.

La comprobación útil recorre el trayecto con el pasajero, desde la primera recogida hasta la llegada. Sólo entonces puede confirmarse qué servicio está disponible para el grupo.

**Fuentes**

- [jubap.net · xSeil VRP](https://jubap.net/xseil-vrp/)
- [jubap.eu · Car Evolution Mobility OS – Evidence Cases 01-02](https://jubap.eu/mobility/evidence/case-01-02-valencia/)

La compatibilidad del itinerario exige disponer de personal durante todo el servicio. [El autobús queda libre a las seis. ¿Y el conductor?](#c02)

## C02

### El autobús queda libre a las seis. ¿Y el conductor?

Una salida necesita un vehículo disponible y una persona que pueda conducirlo durante el servicio completo, con los relevos y descansos que correspondan.

El libro blanco de xSeil distingue las asignaciones de vehículos, conductores y guías. El caso 05 de Car Evolution ilustra un problema de integración. El sistema del operador permite consultar los vehículos y las reservas, pero su interfaz no entrega los datos de conductores.

Pensemos en una salida a las seis. El vehículo está de vuelta a las cinco y media. El turno del conductor termina a las seis y cuarto y el trayecto dura una hora. En la pantalla de flota todo está en verde.

Para confirmar la salida, el responsable necesita consultar el turno y obtener el relevo o asignar otro conductor. Si el operador conserva esa información, la coordinación debe incluir su respuesta antes de ofrecer el viaje.

**Fuentes**

- [jubap.net · JubAp.Net © xSeil Whitepaper](https://jubap.net/jubap-net-xseil-whitepaper/)
- [jubap.eu · Car Evolution Mobility OS – Evidence Cases 03-07](https://jubap.eu/mobility/evidence/case-03-07/)

Para reasignar una salida hay que comprobar también quién puede conducir el vehículo sustituto. [Nueve pasajeros y cuatro alternativas en Tarongers](#c03)

## C03

### Nueve pasajeros y cuatro alternativas en Tarongers

Una reparación acotada busca resolver la incidencia dentro de la parte afectada del plan y conserva los compromisos que siguen siendo válidos.

Los casos 01 y 02 de Car Evolution forman una demostración con datos simulados en València. El primero parte de 340 compromisos y organiza 47 viajes. En el segundo, un bloqueo en Tarongers deja a nueve pasajeros sin su trayecto previsto.

Se examinan cuatro alternativas. Dos tienen sólo seis y tres plazas libres. Una tercera ofrece trece, pero sale a las 08:31 y la recogida estaba prevista a las 08:22. La cuarta sale a las 08:16 con 27 pasajeros previstos y 38 plazas.

Al incorporar al grupo, esa cuarta salida lleva 36 personas. El ejemplo permite reconstruir la decisión completa, incluidos los motivos por los que se descartó el vehículo que tenía más sitio.

**Fuentes**

- [jubap.eu · Car Evolution Mobility OS – Evidence Cases 01-02](https://jubap.eu/mobility/evidence/case-01-02-valencia/)
- [jubap.net · xSeil: Scenario-Based Planning and Human-Governed Computation](https://jubap.net/xseil-scenario-based-planning-human-governed-computation/)

Una reasignación se evalúa siguiendo también a quienes ya ocupaban el vehículo. [¿A quién más le cambiaron el viaje?](#c04)

## C04

### ¿A quién más le cambiaron el viaje?

El cambio colateral es la alteración que una solución introduce en compromisos ajenos a la incidencia inicial.

La demostración de Car Evolution en València conserva dos vistas. Primero se ven los 47 viajes del plan de partida. Después de la incidencia que afecta a nueve pasajeros, la segunda vista señala 44 hojas de ruta que permanecen intactas.

Para interpretar esa cifra conviene cambiar de asiento. ¿Qué ocurrió con las 27 personas que ya iban a viajar en el vehículo que recibió al grupo? Que sigan en el mismo autobús no aclara si ahora llegan más tarde o pierden un enlace.

Una evaluación puede comparar la hora prometida y la nueva hora de llegada de cada reserva. El número de hojas intactas sirve para localizar dónde mirar. El efecto sobre las personas exige esa segunda comparación.

**Fuentes**

- [jubap.eu · Car Evolution Mobility OS – Evidence Cases 01-02](https://jubap.eu/mobility/evidence/case-01-02-valencia/)
- [jubap.net · xSeil VRP](https://jubap.net/xseil-vrp/)

Cuando intervienen varios operadores, el efecto de un cambio puede aparecer fuera del sistema que lo inició. [¿Quién responde del viaje cuando participan varios operadores?](#g30)

## G30

### ¿Quién responde del viaje cuando participan varios operadores?

Car Evolution propone una capa de coordinación entre los sistemas de transporte que reciben reservas, ofrecen vehículos y ejecutan los viajes.

JubAp.EU presenta el modelo a partir de la experiencia de planificación de xSeil. En las demostraciones europeas emplea mapas reales y datos de operación generados para examinar decisiones concretas, como reunir viajeros o responder al cierre de un corredor.

El caso 05 muestra el alcance de una integración. La capa de coordinación consulta vehículos, zonas geográficas, reservas y pasajeros transportados. En sentido inverso devuelve un dato a la reserva del operador, la unidad asignada.

Si el pasajero llama para cambiar su reserva, importa saber dónde se conserva el registro y qué asignación sigue en vigor. Una prueba útil consiste en hacer ese cambio mientras otro operador está proponiendo un vehículo y seguir la reserva hasta el embarque.

**Fuentes**

- [jubap.eu · Car Evolution Mobility OS](https://jubap.eu/mobility/)
- [jubap.eu · Car Evolution Mobility OS – Evidence Cases 01-02](https://jubap.eu/mobility/evidence/case-01-02-valencia/)
- [jubap.eu · Car Evolution Mobility OS – Evidence Cases 03-07](https://jubap.eu/mobility/evidence/case-03-07/)

Para decidir la oferta hay que incluir la demanda que otro operador pudo haber atendido. [Los pasajeros que el autobús nunca llegó a contar](#c18)

## C18

### Los pasajeros que el autobús nunca llegó a contar

Una señal de demanda recoge una parte de lo que necesitan los viajeros. Su significado depende de cuándo se observa y de las alternativas disponibles.

La nota de campo de JubAp.NET sobre Tuxpan, Veracruz, describe la relación entre autobuses urbanos y taxis colectivos. Cuando se retrasaba un autobús, se acumulaban pasajeros en la parada. Los taxis recogían a parte de quienes tenían más prisa.

Al llegar finalmente el autobús, el conductor encontraba menos personas de las que habían esperado el servicio. Una decisión de frecuencia basada sólo en los billetes vendidos podía interpretar aquella salida como una hora de poca demanda.

Para distinguir entre una parada vacía y una parada que ya atendió otro medio de transporte habría que observar el intervalo entre autobuses. ¿Cuántas personas llegaron, cuánto esperaron y cómo se fueron?

**Fuentes**

- [jubap.net · Tuxpan Urban Service Case Study](https://jubap.net/1843-2/)
- [jubap.eu · Car Evolution Mobility OS – Evidence Cases 03-07](https://jubap.eu/mobility/evidence/case-03-07/)

Un viajero que cambia de unidad puede figurar en dos listas sin representar dos reservas. [La reserva sigue siendo la misma aunque cambie el vehículo](#c14)

## C14

### La reserva sigue siendo la misma aunque cambie el vehículo

Una identidad estable permite seguir el mismo compromiso a través de cambios de vehículo, de horario y de sistema.

En el caso 05 de Car Evolution, la integración actualiza la unidad asignada en la reserva que conserva el operador. La distinción entre la reserva y el vehículo resulta decisiva cuando alguien cambia de autobús.

Supongamos que un vehículo se avería y su sustituto ya aparece en la aplicación del guía. El conductor del primero recupera la conexión y envía la lista que tenía guardada. Si cada lista se interpreta como una venta, el mismo pasajero aparecerá dos veces.

Para reconstruir el viaje conviene conservar la referencia del operador y la reserva, junto con las sucesivas asignaciones y su vigencia. Así se puede investigar qué lista vio cada conductor sin crear un segundo viaje para el pasajero.

**Fuentes**

- [jubap.net · JubAp.Net © xSeil Whitepaper](https://jubap.net/jubap-net-xseil-whitepaper/)
- [jubap.eu · Car Evolution Mobility OS – Evidence Cases 03-07](https://jubap.eu/mobility/evidence/case-03-07/)

Una reserva identificable todavía puede competir con otra por el mismo vehículo. [Dos salidas cuentan con el mismo autobús](#c44)

## C44

### Dos salidas cuentan con el mismo autobús

Cuando dos planes necesitan el mismo recurso al mismo tiempo, alguien debe resolver la incompatibilidad antes de confirmar ambos servicios.

En el análisis de escenarios de xSeil publicado por JubAp.NET, cada asignación obliga a reconsiderar las posibilidades restantes. Un vehículo tiene un valor distinto cuando quedan varios equivalentes y cuando es el único que puede realizar un servicio.

Pensemos en dos salidas simultáneas. Una admite cualquier autobús de cuarenta plazas. La otra necesita además una plataforma. Quedan dos autobuses, pero sólo uno lleva plataforma. Si el primer servicio elige ese vehículo por proximidad, el segundo se queda sin alternativa.

La coordinación puede reservar el vehículo equipado para la segunda salida y comprobar si el otro llega a tiempo a la primera. Si tampoco llega, la incompatibilidad debe resolverse antes de enviar las dos confirmaciones.

**Fuentes**

- [jubap.net · xSeil: Scenario-Based Planning and Human-Governed Computation](https://jubap.net/xseil-scenario-based-planning-human-governed-computation/)
- [jubap.net · xSeil VRP](https://jubap.net/xseil-vrp/)

El registro de la asignación y el del embarque permiten comparar lo que se decidió con lo que ocurrió. [El autobús pasó por el hotel. ¿Subió el pasajero?](#c10)

## C10

### El autobús pasó por el hotel. ¿Subió el pasajero?

La observabilidad de un proceso depende de qué hechos dejan rastro y de qué pregunta se intenta contestar con esos registros.

El libro blanco de xSeil describe dos fuentes de información. El seguimiento del vehículo registraba su posición y el paso por zonas delimitadas. En la aplicación móvil, el personal de campo podía registrar a los pasajeros que habían subido.

Si una familia reclama que el autobús pasó de largo, el registro de posición puede situarlo junto al hotel. Para saber quién subió conviene consultar la lista de embarque. Y si falta una anotación, habrá que averiguar si el dispositivo transmitió todos los registros.

Cada dato responde a una parte de la reclamación. Separar el paso del vehículo, la recogida y la recepción del mensaje permite formular una pregunta concreta al equipo de campo.

**Fuentes**

- [jubap.net · JubAp.Net © xSeil Whitepaper](https://jubap.net/jubap-net-xseil-whitepaper/)
- [jubap.eu · Car Evolution Mobility OS – Evidence Cases 03-07](https://jubap.eu/mobility/evidence/case-03-07/)

El tiempo en que ocurrió un hecho y el tiempo en que se supo de él también se distinguen en la reconstrucción de series. [El máximo de las diez se conoció más tarde](#g28)

## G28

### El máximo de las diez se conoció más tarde

Phylons es una línea de trabajo de JubAp sobre la interpretación de series temporales. Una distinción central separa el momento en que ocurre un hecho del momento en que ya se puede reconocer.

En su reconstrucción de dos versiones del software, Iván Abril Palma describe dos maneras de localizar extremos en una serie. Una examina los valores anteriores y posteriores a cada punto. La otra mantiene un candidato provisional y espera nuevas observaciones antes de confirmarlo.

Un ejemplo sencillo basta para ver la diferencia. A las 10:00 la lectura alcanza 12. A las 10:01 baja a 11 y a las 10:02 baja a 10. Si la regla exige dos descensos consecutivos, el máximo se sitúa a las 10:00 y queda confirmado a las 10:02.

En la gráfica final la marca aparece a las diez. Para evaluar una decisión tomada a las 10:01 hay que reconstruir la pantalla que podía ver entonces quien decidió. Todavía faltaba un dato.

**Fuentes**

- [jubap.net · Phylons relabeling cascades](https://jubap.net/phylons-relabeling-cascades/)
- [jubap.net · Phylons predictive factors cascade](https://jubap.net/phylons-predictive-factors-cascade/)

La lectura de un evento depende del tramo de historia disponible para interpretarlo. [¿Cuánto pasado hace falta para entender el presente?](#c17)

## C17

### ¿Cuánto pasado hace falta para entender el presente?

El horizonte de memoria es el tramo de historia que se conserva para interpretar una observación o tomar una decisión.

El estudio de Phylons sobre factores predictivos reconstruye cómo se combinaban datos de precio, volumen, movimientos anteriores y calendario. En una nota posterior de Tegrity.AI aparece una pregunta de investigación. ¿Qué parte del pasado sigue siendo comparable con el presente?

En transporte, por ejemplo, diez minutos de espera pueden indicar una incidencia puntual. Varias semanas permiten reconocer la salida habitual de un colegio. Pero si el colegio se traslada, añadir más meses de la antigua parada puede empeorar la previsión.

La comparación útil consiste en repetir la estimación con distintas fechas de inicio y comprobarla con observaciones posteriores. Interesa especialmente el periodo en que cambió la actividad que generaba los viajes.

**Fuentes**

- [jubap.net · Phylons predictive factors cascade](https://jubap.net/phylons-predictive-factors-cascade/)
- [tegrity.ai · Regime-Aware Semantic Windows: Proposal for Mathematical Assessment and Empirical Validation](https://tegrity.ai/regime-aware-semantic-windows-mathematical-validation/)

La fecha de corte y las reglas vigentes permiten repetir una lectura con la información de aquel momento. [La misma gráfica, vista dos minutos antes](#c42)

## C42

### La misma gráfica, vista dos minutos antes

Una versión de contexto identifica qué datos, reglas y correcciones estaban disponibles al interpretar un hecho.

La reconstrucción técnica de Phylons distingue los extremos provisionales de los confirmados. Un ejemplo permite ver por qué hace falta conservar ambos estados incluso cuando ya se conoce el desenlace.

A las 10:00 una lectura llega a 12 y a las 10:01 baja a 11. Con una regla que exige dos descensos seguidos, a las 10:01 todavía hay dos historias posibles. Si la siguiente lectura es 10, se confirma el máximo anterior. Si es 13, aparece un candidato nuevo.

El informe final sólo mostrará una de esas continuaciones. Para revisar la decisión de las 10:01 hay que recuperar los dos valores disponibles y la regla que estaba vigente. Así se evita atribuir al operador un conocimiento que sólo llegó después.

**Fuentes**

- [jubap.net · Phylons relabeling cascades](https://jubap.net/phylons-relabeling-cascades/)
- [jubap.net · Phylons predictive factors cascade](https://jubap.net/phylons-predictive-factors-cascade/)

Las versiones conservadas permiten distinguir qué resultados deben cambiar y cuáles siguen siendo válidos. [Al corregir una lectura, ¿qué más hay que corregir?](#c13)

## C13

### Al corregir una lectura, ¿qué más hay que corregir?

Una reconstrucción por dependencias identifica qué resultados utilizaron el dato corregido y revisa cómo cambia cada uno de ellos.

El trabajo de Iván Abril Palma sobre Phylons describe cómo una nueva observación puede cambiar la interpretación de un punto anterior y, a partir de ahí, modificar resultados derivados. El alcance depende de qué cálculos utilizaron ese punto.

Supongamos que las lecturas de tres minutos fueron 12, 11 y 10. Más tarde se corrige la tercera a 13. La etiqueta de máximo que exigía dos descensos deja de sostenerse. También hay que revisar el resumen que contaba esos máximos. La hora en que llegó el primer mensaje sigue siendo la misma.

Una revisión completa conserva la serie anterior y la corrección. De ese modo se puede responder tanto a qué muestra hoy la serie como a por qué se emitió ayer un aviso distinto.

**Fuentes**

- [jubap.net · Phylons relabeling cascades](https://jubap.net/phylons-relabeling-cascades/)
- [jubap.net · Phylons predictive factors cascade](https://jubap.net/phylons-predictive-factors-cascade/)

Las series de Phylons permiten estudiar cómo cambia una interpretación anterior sin borrar su historia. [El máximo de las diez se conoció más tarde](#g28)