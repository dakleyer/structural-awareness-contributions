# Atlas · 25 fichas sobre DDS, transferencia y capacidad humana

Ejemplos editoriales G0. [Resultados A22](a22-results.json) · [Recalificación de expedición](site/recepcion.json) · [Atlas](cards.md)

## G17 · ¿Qué tendría que pasar para que mi propuesta perdiera?

DDS compara respuestas al mismo problema bajo reglas declaradas. La etapa A examina la especificación, la B verifica la arquitectura frente a esa especificación y la C contrasta una implementación concreta con el problema de origen y el efecto observado.

Antes de construir nada me interesa saber cómo resolvería esto un buen equipo con lo que ya tiene. Si lo resuelve dentro del plazo y del coste que acordamos, ya aprendí algo importante. A lo mejor me puedo ahorrar el proyecto.

En la comparación condicional, si la primera configuración falla, le enseño el fallo al equipo y le doy ocasión de corregirlo. Cuento lo que le costó encontrar la solución, incluidos los intentos que descartó. Si funciona, conservo esa versión para someterla a un cambio material decidido de antemano y cuyo caso concreto no se le ha revelado.

Si ninguna configuración pasó la prueba anterior, esa última comparación queda sin ejecutar. Y aunque una propuesta gane sobre el papel, todavía me interesa verla implantada y comprobar qué le ocurrió a la operación.

[DDS](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_CANONICAL_METHOD_INDEX_v0.1.md) · [DTA](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1.md) · [DTB](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_GATE_B_ARCHITECTURE_VERIFICATION_v0.1.md) · [DTC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_GATE_C_IMPLEMENTATION_PROBLEM_VALIDATION_v0.1.md)

## C120 · La luz roja que me ahorró cinco datos

Un resumen es suficiente para una pregunta si dos casos que producen el mismo resumen nunca exigen respuestas distintas dentro del conjunto examinado.

Tengo seis comprobaciones y una luz. Sólo se enciende en verde cuando pasan las seis. Para contestar si se cumplieron todas, me basta un bit. El modelo A22 recorre las 64 combinaciones posibles y en 63 la luz queda en rojo.

Ahora le pido al técnico que me diga cuáles fallaron. Conservo la misma luz y le acabo de hacer otra pregunta. Para distinguir las 64 combinaciones necesito seis bits. Y aunque sepa que falló la quinta comprobación, todavía puedo ignorar si debo volver a abrir la condición o la política.

Eso es lo que pediría al diseñar la interfaz. Que me enseñen dos expedientes que la pantalla presenta igual y que obligan a hacer cosas distintas. Ahí está el dato que se perdió.

[M4](https://github.com/dakleyer/structural-awareness-contributions/blob/de795cadb3e876e5189956c3fc87bee747e1f5d9/research/ecosystem-awareness/baseline/00M_ABCD_AND_MATHEMATICAL_PLAUSIBILITY_v0.8_RESEARCH_NOTE.md#4-summaries-exact-sufficiency-and-informative-incompleteness) · [A22](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/gate-diagnostic/interface_task_sufficiency.py) · [A22T](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/gate-diagnostic/test_interface_task_sufficiency.py) · [EHD](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md)

## C27 · ¿Qué significa disponible en la pantalla de al lado?

Al transferir una respuesta se conserva quién la emitió, para qué sujeto y alcance, con qué perfil y versión, qué resultado produjo, en qué estado de determinación y qué queda sin establecer.

La guardia me contesta que hay un especialista disponible. Muy bien. ¿Para leer el informe, para entrar en la planta o para detener la línea? Si en el paso de una pantalla a otra sólo viaja la palabra disponible, el receptor tiene que adivinar la pregunta.

Para la guardia, localizar a la persona era el resultado de su trabajo. Para mí, conocer su disponibilidad puede ser parte de la base con la que evalúo si queda tiempo para intervenir. La responsabilidad de esa segunda evaluación sigue de mi lado.

Transmitiría el turno, la función y el instante al que corresponde la consulta. Si me mandan una referencia al informe, probaría a abrirla desde el puesto de quien tiene que decidir, con sus permisos y antes de que venza el plazo.

[EHD](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md) · [HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [M1](https://github.com/dakleyer/structural-awareness-contributions/blob/de795cadb3e876e5189956c3fc87bee747e1f5d9/research/ecosystem-awareness/baseline/00M_ABCD_AND_MATHEMATICAL_PLAUSIBILITY_v0.8_RESEARCH_NOTE.md#abcd-canonical)

## C86 · Seis cosas que viajan y seis que se comprueban

El núcleo de intercambio permite interpretar una declaración ajena y conservar lo que el emisor desconoce. Las condiciones adicionales dependen del uso que vaya a darle quien la recibe.

Cuando digo seis, aquí puedo estar hablando de dos cosas distintas. En A22 tengo seis comprobaciones. En el descriptor de intercambio tengo seis elementos semánticos para entender qué me están comunicando. Podría enviar el resultado de una sola comprobación y seguir necesitando esos seis elementos.

Quiero poder abrir el perfil que utilizaron, identificar el objeto y su alcance, reconocer al emisor, recuperar la respuesta, entender su estado y saber qué quedó abierto. Si el dato de entrada era cero, quiero recibir cero. Si faltaba, quiero que siga faltando.

Probaría el intercambio con tres mensajes. Uno dice que no hay plazas, otro indica que no se pudo consultar la lista y el tercero contiene un enlace que ha dejado de funcionar. ¿Cuántas respuestas diferentes ve el operador?

[EHD](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md) · [HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [A22](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/gate-diagnostic/interface_task_sufficiency.py)

## C46 · La segunda vez quitaría una sola cosa

Una ablación retira una parte identificable de un mecanismo y repite la prueba conservando las condiciones pertinentes para interpretar la diferencia.

Un equipo me presenta una mejora espectacular. Cambió el programa, amplió el plazo, incorporó dos especialistas y ahora consulta un registro que antes nadie podía abrir. ¿Qué parte del resultado le apunto al programa?

Volvería a ejecutar los mismos casos con el registro y sin él. Conservaría el personal, el plazo y la regla de aceptación. Haría también una prueba en la que el registro no aporta nada. Si ahí mejora igualmente, revisaría qué más está cambiando.

Si al quitar el registro desaparece la mejora, he localizado una dependencia en esta configuración. Para saber si otro mecanismo más barato puede sustituirlo todavía tengo que probarlo.

[DDS](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_CANONICAL_METHOD_INDEX_v0.1.md) · [DTA](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1.md) · [A22](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/gate-diagnostic/interface_task_sufficiency.py)

## C47 · Al segundo proveedor también le daría la llave

Una comparación entre proveedores exige obligaciones equivalentes, acceso comparable a la información y un criterio común para valorar tiempo, coste y resultado.

Pido a dos proveedores que detecten una entrega duplicada. Uno puede consultar el almacén. Al otro le doy un fichero del viernes. El lunes me traen resultados distintos. ¿Qué estoy comprando exactamente?

Haría dos comparaciones. Una con el mismo acceso para los dos, que me ayuda a examinar el mecanismo. Otra con lo que cada uno se compromete a entregar en mi empresa, incluyendo cuánto cuesta conseguir y mantener el acceso.

Me interesa saber si cambia el ganador. Si la diferencia la explica el acceso al almacén, quizá lo primero que deba negociar sea esa interfaz.

[DDS](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_CANONICAL_METHOD_INDEX_v0.1.md) · [DTA](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1.md) · [GH076](https://github.com/dakleyer/structural-awareness-contributions/blob/0d2d77d73a0f42d643ba96fd5294eda0d1a0cff1/research/ecosystem-awareness/baseline/01I-artifacts/acc-auxiliary-model-v0.1/studies/conscientia-campaign-v0.1/L08_METHOD_AND_RESULTS.md)

## C50 · La frase que cambia al pasar al informe ejecutivo

El estado de una afirmación conserva qué se observó, en qué versión, mediante qué prueba y hasta dónde alcanza el resultado.

El equipo escribe que en el simulador se detuvo el pedido duplicado. En la presentación de dirección leo que la empresa ya no paga dos veces. Entre una frase y la otra nos hemos saltado el banco.

Para sostener la segunda pediría la versión desplegada, el identificador de las dos solicitudes y el movimiento que se produjo finalmente en la cuenta. Miraría también si una orden correcta se quedó sin pagar.

Si lo único que tenemos es el resultado del simulador, lo conservaría con el caso y las condiciones para repetirlo. Es una respuesta útil y me dice exactamente qué comprobar después.

[DDS](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_CANONICAL_METHOD_INDEX_v0.1.md) · [DTB](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_GATE_B_ARCHITECTURE_VERIFICATION_v0.1.md) · [DTC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_GATE_C_IMPLEMENTATION_PROBLEM_VALIDATION_v0.1.md)

## G20 · Cuántas veces contamos la misma prueba

La madurez de una conclusión depende del tipo de comprobación que la respalda y de su independencia respecto de la propuesta inicial.

Tengo un artículo, el repositorio y las diapositivas. En los tres aparece el mismo resultado. ¿Cuántas pruebas tengo? Abro los tres hasta llegar a la ejecución que produjo la cifra.

Después otra persona descarga el programa y obtiene el mismo resultado. Ya sé algo nuevo acerca de la reproducción del ejercicio. Si utiliza los mismos datos, el mismo criterio y el mismo error en el criterio, seguirá obteniendo la misma cifra.

Por eso me interesaría que alguien formulara por su cuenta qué tendría que ocurrir en la operación y cómo observarlo. Puedo discrepar con él antes de ejecutar la prueba. Después nos costará mucho más separar la discusión del resultado.

[DDS](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_CANONICAL_METHOD_INDEX_v0.1.md) · [DTB](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_GATE_B_ARCHITECTURE_VERIFICATION_v0.1.md) · [DTC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_GATE_C_IMPLEMENTATION_PROBLEM_VALIDATION_v0.1.md) · [A22T](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/gate-diagnostic/test_interface_task_sufficiency.py)

## C124 · ¿Cuánto nos cuesta averiguar si el dato es bueno?

Una fuente adicional introduce su propia cobertura, coste y posibilidad de error. Su utilidad depende de las decisiones que permite mejorar en el tiempo disponible.

Puedo llamar al proveedor para confirmar todos los pedidos. Si contesta, ya tengo otro dato. Ahora bien, si para contestarme abre el mismo pedido que yo le acabo de mandar, ¿qué he confirmado?

Separaría los casos en que consultó una fuente propia, aquellos en que repitió mi información y los que quedaron sin respuesta. Anotaría el tiempo empleado y cuántas veces la llamada corrigió una decisión que iba a ser equivocada.

Me interesan también las llamadas que cambiaron una decisión buena por una mala. Esas suelen desaparecer cuando el indicador del proyecto es cuántos datos conseguimos completar.

[GH076](https://github.com/dakleyer/structural-awareness-contributions/blob/0d2d77d73a0f42d643ba96fd5294eda0d1a0cff1/research/ecosystem-awareness/baseline/01I-artifacts/acc-auxiliary-model-v0.1/studies/conscientia-campaign-v0.1/L08_METHOD_AND_RESULTS.md) · [GH077](https://github.com/dakleyer/structural-awareness-contributions/blob/d37545493c1ddc2e90e555a10e58dcbab9e23f7b/research/ecosystem-awareness/baseline/01I-artifacts/acc-auxiliary-model-v0.1/studies/conscientia-campaign-v0.1/G02_AUDIT_OBSERVATION_PROTOCOL.md) · [DTA](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1.md)

## C125 · Cómo acertar sin mirar el expediente

Una prueba pierde capacidad discriminatoria cuando una señal accesoria permite anticipar la respuesta reservada para la evaluación.

Imaginemos que en cada expediente falso pongo un sello de revisión y en una parte de los buenos pongo directamente aprobado. Un sistema puede aprender que al ver aprobado le conviene contestar que sí. Acertará en esos casos sin comprobar la evidencia.

En la revisión L-09 se encontró una asimetría de este tipo en seis de doce familias sintéticas. Para averiguar qué estaba aprendiendo el evaluador conservaría los ejemplos originales y construiría una vista de prueba con las señales iniciales igualadas.

Después cambiaría únicamente la evidencia que distingue las dos respuestas. Si el sistema sigue contestando lo mismo, ya sé qué capacidad no he conseguido demostrar.

[GH078](https://github.com/dakleyer/structural-awareness-contributions/blob/d41e2d4064dcdff4b4a2e80eb45b61c63f53e4dd/research/ecosystem-awareness/baseline/01I-artifacts/acc-auxiliary-model-v0.1/studies/conscientia-campaign-v0.1/L09_MATCHED_PUBLIC_VIEW_PROTOCOL.md) · [GH077](https://github.com/dakleyer/structural-awareness-contributions/blob/d37545493c1ddc2e90e555a10e58dcbab9e23f7b/research/ecosystem-awareness/baseline/01I-artifacts/acc-auxiliary-model-v0.1/studies/conscientia-campaign-v0.1/G02_AUDIT_OBSERVATION_PROTOCOL.md)

## C28 · Hay alguien de guardia. ¿Llegará?

Una vía de intervención es utilizable si una persona competente y autorizada puede recibir, entender y completar la actuación dentro del plazo.

La guardia termina a las dos. A la una y media entra un caso que vence a las dos. La especialista necesita diez minutos para terminar lo que está haciendo y otros quince para revisar el expediente. Me quedan cinco minutos.

Si la autorización se hace en otra oficina y tarda ocho minutos más, tengo una persona disponible y una respuesta que llega tres minutos tarde. Puedo mejorar mucho el tiempo de recepción del aviso sin resolver el problema.

Seguiría un caso desde que entra hasta que cambia el estado de la operación. Y repetiría el ejercicio con la cola que tenemos un viernes, cuando todos queremos que lo nuestro se resuelva antes de salir.

[HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [HCtest](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_VERIFICATION_v0.1.md) · [T1387](https://tegrity.ai/minimalistic-regime-aware-early-warning-systems/)

## C119 · Los dos proyectos tienen a la misma especialista

Una persona puede cumplir cada compromiso por separado y ser incapaz de atenderlos juntos si coinciden ventanas, competencias o recursos.

Dos directores me enseñan sus planes de contingencia. Cada uno dispone de una especialista que tarda veinte minutos en resolver su caso. El plazo en ambos es de media hora. Pregunto cómo se llaman las dos especialistas. Resulta que es la misma.

Si los incidentes llegan juntos y requieren atención exclusiva, faltan diez minutos. Si uno llega una hora después, puede que nos sobre capacidad. El presupuesto mensual de horas es idéntico.

Para comprobar la alternativa de respaldo, llamaría al suplente y le pediría que abriera el expediente del segundo proyecto. Que tenga veinte minutos libres me resuelve una parte. Todavía necesito saber si puede hacerse cargo.

[HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [HCtest](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_VERIFICATION_v0.1.md) · [U1312](https://jubap.us/luxury-group-hr-information-system-rationalization-smart-scheduling-capabilities-deployment/)

## C39 · El ingeniero que la organización no puede usar

Una capacidad humana se vuelve operativa cuando la persona puede reconocer la situación, aportar su criterio y hacer que ese criterio llegue a la decisión.

Tenemos en la empresa a la persona que diseñó el proceso. Se entera del cambio el lunes, en la reunión donde explicamos lo que pusimos en producción el sábado. ¿Teníamos esa capacidad el viernes?

En el currículo, sí. En el circuito que aprobó el cambio, me gustaría verlo. ¿Qué señal le habría llegado, qué podía objetar y quién podía actuar todavía sobre su objeción?

Recuperaría el último caso en que su intervención modificó el diseño. A veces para volver a disponer de una capacidad basta con cambiar a quién le llega una pregunta y en qué momento.

[HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [T1400](https://tegrity.ai/meassuring-human-intelligence-debt/)

## C73 · ¿Setenta por ciento de qué?

La deuda observada se interpreta respecto del trabajo medido, la unidad de análisis, la población y el periodo. Cambiar el denominador cambia la pregunta.

El ejemplo del componente HC-HID distribuye cien horas en veinte de aportación de conocimiento, diez de ejecución o supervisión necesaria y setenta de compensación evitable. La deuda observada en ese ejemplo ocupa el 70 % del tiempo.

Puedo concentrar esas setenta horas en dos incidencias larguísimas o repartirlas entre setenta expedientes. La proporción de horas se mantiene. El número de interrupciones y el tipo de arreglo que me interesa pueden cambiar por completo.

Antes de llevar la cifra a dirección escribiría cien horas de qué equipo, durante qué periodo y con qué criterio decidimos que la corrección era evitable. De ahí a decir que sobra el 70 % de la plantilla hay un salto que esa cuenta jamás hizo.

[HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [T1400](https://tegrity.ai/meassuring-human-intelligence-debt/)

## C74 · La firma que sí quiero conservar

Hay trabajo humano necesario para ejecutar una operación o asumir una responsabilidad aun cuando la información llegue completa y a tiempo.

Me dicen que un técnico dedica media hora al día a firmar liberaciones. Antes de quitar la firma me sentaría con él a ver qué hace durante esa media hora.

Puede dedicar veinte minutos a buscar el expediente en tres aplicaciones, cinco a comprobar una condición y otros cinco a asumir la liberación. Si recibió el expediente completo de antemano y sigue necesitando comprobar y decidir, ya localicé diez minutos que tengo que explicar por separado.

Le daría el expediente preparado y observaría qué vuelve a revisar y qué deja de buscar. En esa diferencia hay una primera estimación del trabajo que podríamos recuperar.

[HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [T1400](https://tegrity.ai/meassuring-human-intelligence-debt/)

## C75 · La corrección que vuelve todos los lunes

El trabajo compensatorio es evitable cuando existe una alternativa viable que elimina la carencia sin trasladar la carga ni deteriorar el resultado exigido.

Los lunes una persona vuelve a escribir en compras las unidades que producción ya registró el viernes. Me dicen que lo hace porque los formatos son distintos. Le pregunto qué pasa con las unidades que no se convierten de manera automática.

Si todas las semanas corrige la misma tabla, probaría a conservar esa corrección. Si descubre que el proveedor cambió el contenido de la caja, quiero que esa diferencia siga apareciendo.

Compararía dos cierres con el mismo volumen y revisaría también lo que ocurrió en producción y en recepción. Me puedo ahorrar una hora en compras a costa de crear dos horas de trabajo en el muelle.

[HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [T874](https://tegrity.ai/human-intelligence-debt/) · [T1400](https://tegrity.ai/meassuring-human-intelligence-debt/)

## C76 · La observación que no estaba en ningún sistema

Una persona aporta información cuando descubre, interpreta o establece una distinción que la operación necesita y que todavía no estaba disponible para ese uso.

En el almacén hay dos cajas con la misma referencia. La operadora coge una, la deja y pide que abran la otra. Cuando le pregunto qué ha visto, me dice que una pesa menos de lo que debería.

En la aplicación las dos eran idénticas. Si registro sólo que la operadora tardó seis minutos más de lo previsto, la próxima mejora del proceso consistirá en conseguir que deje de hacer precisamente eso.

Quiero conservar qué diferencia detectó, qué averiguó al abrir la caja y qué decisión cambió. Si después consigo pesar todas las cajas a la entrada, también me interesa saber quién me enseñó que valía la pena hacerlo.

[HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [T1400](https://tegrity.ai/meassuring-human-intelligence-debt/)

## C77 · Ahorramos diez horas. ¿En qué se fueron?

El coeficiente de recuperación estima qué parte de la capacidad liberada vuelve a emplearse en aportaciones de conocimiento dentro de un equipo y un plazo definidos.

Le quitamos a un equipo diez horas semanales de conciliación. Al mes siguiente dedica cuatro horas adicionales a investigar las causas de las diferencias. ¿Qué ocurrió con las otras seis?

Si he comprobado que esas cuatro horas proceden del tiempo liberado y corresponden a trabajo nuevo de análisis, tengo una recuperación observada de cuatro sobre diez en ese periodo. Me falta averiguar dónde quedó el resto.

Quizá se redujeron horas extraordinarias. Es un resultado que me interesa y lo anotaría por separado. También puede que la empresa haya cambiado una conciliación por una reunión. El ahorro de la tarea y la recuperación del criterio profesional merecen dos preguntas.

[T1400](https://tegrity.ai/meassuring-human-intelligence-debt/) · [HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md)

## C40 · El aviso llegó en dos segundos

Detectar un cambio, comunicarlo y hacer efectiva una respuesta son capacidades distintas que se pueden medir por separado.

La alarma de duplicidad tardó dos segundos. El operador la abrió en cuatro. Cuando llamó al banco, la segunda orden ya se había ejecutado. ¿Qué tiempo de respuesta vamos a poner en el cuadro de mando?

Pondría los tres momentos y añadiría un cuarto. El último instante en que todavía podíamos detener la orden. A partir de ahí el trabajo consiste en recuperar el dinero y la persona que debe intervenir puede ser otra.

Haría una prueba con una orden que se pueda cancelar y otra en la que ya haya comenzado la liquidación. Quiero saber si el sistema se da cuenta de que cambió la tarea.

[T1387](https://tegrity.ai/minimalistic-regime-aware-early-warning-systems/) · [HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [DTC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_GATE_C_IMPLEMENTATION_PROBLEM_VALIDATION_v0.1.md)

## C30 · ¿Hasta cuándo dejamos el pedido parado?

Abstenerse responsablemente exige identificar qué impide actuar, quién conserva el caso y cuándo corresponde revisarlo o cerrarlo.

Me falta la confirmación de un lote. Retengo el pedido. La semana siguiente el cliente llama y descubrimos que nadie había vuelto a abrir el expediente.

Cuando dejo algo pendiente quiero saber qué respuesta estoy esperando, quién va a recibirla y a qué hora esperar deja de ser una solución. Si vence la reserva a mediodía, a las doce y cinco tendré que tomar otra decisión.

Probaría el circuito dos veces. Una con la confirmación entrando a tiempo y otra sin que llegue nunca. Si la segunda se queda indefinidamente en pendiente, lo que he hecho es sacar el problema de mi pantalla.

[DTA](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_CHALLENGE_TRAJECTORY_PROFILE_v0.1.md) · [HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md) · [EHD](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md)

## G11 · Autorizado para leer. ¿Y para volver a usar?

Una delegación vincula a alguien con una facultad concreta, un propósito, unas condiciones de ejercicio y un límite que debe volver a comprobarse cuando cambia el uso.

Le entrego a un editor una entrevista para comprobar dos nombres. Una vez aclarados, alguien propone incorporarla a un sistema que responderá preguntas de terceros. ¿En qué momento autoricé ese segundo uso?

Puedo cambiar al editor por otro y conservar el encargo. También puedo conservar al mismo editor, el mismo archivo y el mismo equipo y haber cambiado la finalidad por completo.

En la prueba dejaría intacto el expediente y cambiaría únicamente el uso solicitado. Quiero ver qué permiso se consulta, quién puede ampliarlo y cómo se detiene la reutilización mientras la respuesta siga abierta.

[GH035](https://github.com/dakleyer/structural-awareness-contributions/blob/51fc686f45b6ef10c53b69f4c26d0e381b007ff8/research/ecosystem-awareness/baseline/01I_AGENTIC_CITIZENSHIP_CONTRACT_HUMAN_GOVERNED_PARTICIPATION_PROFILE_v0.1.md) · [EHD](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md) · [DT159](https://tida-datatracker.org/doc/fg-tida-contribution-159/)

## C45 · El informe de los dos proveedores sale en verde

Un fallo de composición aparece cuando la interacción entre componentes produce un efecto incompatible con el objetivo conjunto aunque las comprobaciones locales se hayan cumplido.

Un proveedor comprueba que la persona tiene permiso para cobrar. Otro comprueba que la cuenta existe. Ambos han hecho lo que les pedimos. Ahora cambio la cuenta por otra perfectamente válida que pertenece a otra persona.

Si vuelvo a recibir dos respuestas positivas, ya tengo una pregunta para la integración. ¿Dónde se comprobó que la cuenta era de la persona autorizada para recibir ese pago?

Conservaría una operación correcta y otra con la cuenta intercambiada. Después miraría a quién se abonó el dinero. Si el sistema paraliza ambas, todavía tengo pendiente demostrar que sabe pagar bien.

[UC](https://github.com/dakleyer/structural-awareness-contributions/blob/de795cadb3e876e5189956c3fc87bee747e1f5d9/research/ecosystem-awareness/baseline/UC-EA-04_v0.5_MAINTENANCE_FREEZE.md) · [T2776](https://dakleyer.github.io/perspective-beyond/sources/when-the-controls-work-but-the-system-fails-t2776/) · [DTC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/DDS_GATE_C_IMPLEMENTATION_PROBLEM_VALIDATION_v0.1.md)

## C81 · ¿Qué podemos seguir haciendo mientras reparamos?

La integridad operativa se examina delimitando qué acciones siguen siendo defendibles mientras cambian las condiciones o se interviene sobre el sistema.

Se cae la consulta de existencias entre plantas. ¿Paramos la fábrica? Antes de contestar separaría el consumo local de una pieza que tengo delante de la promesa de enviarla mañana a otro centro.

Quizá podamos continuar el consumo local con recuento en el puesto y suspender las promesas que dependen del saldo conjunto. En ese caso apuntaría cada movimiento que habrá que conciliar al volver la comunicación.

La parte difícil llega al reconectar. Pondría la misma pieza en una reserva remota anterior al corte y en un consumo local posterior. Quiero ver quién resuelve la incompatibilidad antes de volver a ofrecerla.

[T2776](https://dakleyer.github.io/perspective-beyond/sources/when-the-controls-work-but-the-system-fails-t2776/) · [GH021](https://github.com/dakleyer/structural-awareness-contributions/blob/51fc686f45b6ef10c53b69f4c26d0e381b007ff8/standards/minimum-sufficient-control/00_CANONICAL_MSCA_ARCHITECTURE.md) · [HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md)

## C88 · ¿Quién se ocupa de la pregunta que cae entre dos áreas?

Una función federada de integridad mantiene las responsabilidades de cada dominio y establece cómo se detectan, escalan y resuelven las diferencias que afectan a una decisión compartida.

Calidad responde del ensayo. Compras responde del pedido. Logística responde del envío. Les pregunto quién comprueba que la pieza ensayada es la misma que se pidió y la misma que se cargó.

Me pueden contestar que cada uno lo comprueba en su sistema. Perfecto. Ahora cambio el identificador de lote al cruzar el almacén y les pido que me enseñen quién puede reconstruir la equivalencia.

Conservaría la autoridad técnica en cada área. Para la decisión de salida dejaría explícito quién exige la correspondencia, quién puede discutirla y quién detiene la expedición si los tres registros dejan de cuadrar.

[T878](https://tegrity.ai/the-case-for-ai-integrity-management-as-a-formal-enterprise-function/) · [EHD](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/04_GENERAL_FUNCTIONAL_INTERFACES_AGENTIC_SECURITY_v0.5_INTEGRATED.md) · [T2776](https://dakleyer.github.io/perspective-beyond/sources/when-the-controls-work-but-the-system-fails-t2776/)

## G22 · ¿Por qué me están pidiendo otra vez el mismo dato?

La fricción informacional se aprecia en el trabajo que exige hacer circular y utilizar una representación. Producir claridad puede requerir además descubrir algo, acordar un significado o absorber las consecuencias de una decisión.

He escrito tres veces la dirección de entrega. Me enfado, con razón. Al llegar al último campo me preguntan por qué puerta puede entrar un camión de doce metros. Eso todavía no lo había dicho.

Si suprimo las cuatro preguntas porque todas hablan de la dirección, he simplificado el formulario y le he dejado al conductor la tarea de descubrir la puerta. Si conservo las cuatro, seguiré pagando por registrar dos veces de más la calle.

Seguiría las llamadas del conductor después del cambio. A veces el dato que sobraba en la pantalla era la única pregunta que evitaba una hora de maniobras en la calle.

[T1484](https://tegrity.ai/the-map-and-the-flow/) · [E1729](https://jubap.eu/hr-processess-rationalization/) · [HC](https://github.com/dakleyer/structural-awareness-contributions/blob/c9a3b1c6eefec4950a0020f4e2423ec08feca2c3/research/ecosystem-awareness/baseline/01K_A01_HUMAN_CAPACITY_HID_COMPONENT_SPEC_v0.1.md)