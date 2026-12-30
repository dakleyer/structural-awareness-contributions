# Cómo se comprueba una decisión

Una cámara en un autobús, una entrega pendiente y dos avisos que parecen independientes. Trece preguntas para seguir el camino desde la experiencia de campo hasta una decisión que otros puedan comprobar.

[Atlas completo](cards.md) · Perspective Beyond · 30 de diciembre de 2026

- [¿Qué puede aprender una ciudad europea de los autobuses de Tuxpan?](#c108)
- [¿Qué habría pasado si se instalaban tornos en los autobuses de Tuxpan?](#c67)
- [¿De cuánto sirve saber que el autobús va lleno si el refuerzo llega tarde?](#g07)
- [Dos informes coinciden. ¿Cuántas fuentes hay detrás?](#c118)
- [¿Qué sabe el encargado que no aparece en la orden de transporte?](#c58)
- [¿Cuántas veces hay que explicar la misma avería?](#c35)
- [¿Qué puede resolver hoy un equipo para que mañana avance otro?](#c61)
- [El proyecto se retrasa. ¿Quién se está resistiendo?](#c62)
- [El equipo resolvió la crisis. ¿Qué ocurre cuando cambia la guardia?](#c68)
- [El proveedor entregó el sistema. ¿Qué cambió en la operación?](#c69)
- [¿Qué lleva una empresa a una mesa de trabajo sobre inteligencia artificial?](#g34)
- [¿Hasta dónde llegó la propuesta de control mínimo suficiente?](#g38)
- [¿Hasta qué fuente debe llegar un asistente para contestar?](#g42)

## C108

### ¿Qué puede aprender una ciudad europea de los autobuses de Tuxpan?

Una dificultad que alguien resolvió en un territorio puede abrir una posibilidad en otro. Para descubrirla hay que entender qué hacía útil la solución en el lugar de origen.

La nota de JubAp.US sobre movilidad urbana enlaza una observación hecha en Barcelona con el trabajo posterior en Tuxpan, Veracruz. En Barcelona, la posibilidad de cambiar de línea con un mismo título de transporte daba al viajero opciones que ninguna línea ofrecía por separado.

En Tuxpan entraba en juego otra relación. Si el ingreso del conductor dependía del pasaje que recogía, esperar un poco más en una parada concurrida podía convenirle aunque perjudicara la frecuencia del servicio. Y si tardaba demasiado, los taxis colectivos se llevaban a parte de los viajeros.

El recorrido también se puede hacer de vuelta. Ante una propuesta de billete integrado en Europa, un emprendedor que conoce esa experiencia podría preguntar cómo se reparte el ingreso cuando un operador recoge al pasajero y otro termina el viaje. La respuesta puede cambiar el servicio antes de que se programe la primera línea de código.

**Fuentes**

- [www.latinoempresa.com · Cuando las fronteras se hablan y activan entre sí.](https://www.latinoempresa.com/articulos/cuando-las-fronteras-se-hablan)
- [jubap.us · Barcelona, Cuba, California, Veracruz: Urban Mobility, Swarm Intelligence and Constraint-Driven Architecture](https://jubap.us/barcelona-cuba-california-veracruz-urban-mobility-swarm-intelligence-and-constraint-driven-architecture/)

El viaje de una práctica entre territorios obliga a revisar las decisiones técnicas que la hacían viable. [¿Qué habría pasado si se instalaban tornos en los autobuses de Tuxpan?](#c67)

## C67

### ¿Qué habría pasado si se instalaban tornos en los autobuses de Tuxpan?

Una decisión de arquitectura elige cómo conseguir un resultado teniendo en cuenta qué otras partes de la operación cambiarán con ella.

Para regular la frecuencia de los autobuses de Tuxpan hacía falta saber qué tan llenos iban. Según la nota de campo de JubAp.US, el equipo estudió colocar tornos en el acceso. El espacio era reducido y ralentizar la subida podía hacer que los pasajeros optaran por los taxis colectivos.

El equipo recurrió al recuento mediante cámaras y un ordenador a bordo. La iluminación, la posición de la cámara y la aglomeración en la puerta introducían errores. Para decidir si convenía ajustar el servicio, interesaba distinguir un autobús casi vacío de otro que ya iba lleno.

¿Habría servido ese mismo recuento para liquidar la recaudación del día? Para responder habría que medir otro tipo de error. Una diferencia de dos pasajeros puede dejar intacta la decisión de enviar un refuerzo y cambiar el dinero que se atribuye a un trayecto.

**Fuentes**

- [jubap.us · Barcelona, Cuba, California, Veracruz: Urban Mobility, Swarm Intelligence and Constraint-Driven Architecture](https://jubap.us/barcelona-cuba-california-veracruz-urban-mobility-swarm-intelligence-and-constraint-driven-architecture/)
- [tegrity.ai · When Cleaning Up Means Betting Blind](https://tegrity.ai/when-cleaning-up-means-betting-blind/)

Para elegir cómo contar pasajeros hay que saber qué intervención depende de la cuenta. [¿De cuánto sirve saber que el autobús va lleno si el refuerzo llega tarde?](#g07)

## G07

### ¿De cuánto sirve saber que el autobús va lleno si el refuerzo llega tarde?

La arquitectura de control mínimo suficiente estudia qué combinación de información, autoridad y medios de intervención permite cumplir un objetivo bajo condiciones concretas.

Tegrity.AI desarrolla esta propuesta para servicios urbanos. El caso de Tuxpan permite plantear un ejercicio. Supongamos que un operador se compromete a atender en veinte minutos a quienes no pudieron subir al autobús.

La alerta tarda dos minutos. Autorizar el refuerzo lleva ocho y llegar a la parada, doce. La suma da veintidós. Aunque la alerta fuera instantánea, el operador agotaría todo el margen. Si el responsable de turno pudiera autorizar el envío en dos minutos, quedarían cuatro de reserva.

La cuenta presupone que hay un vehículo con conductor disponible. Conviene repetirla en hora punta, cuando esa condición puede fallar. Sólo después de comparar alternativas que cumplan el compromiso tiene sentido decidir qué controles se pueden simplificar.

**Fuentes**

- [github.com · Minimum Sufficient Control Architecture (MSCA) — Canonical Architecture](https://github.com/dakleyer/structural-awareness-contributions/blob/51fc686f45b6ef10c53b69f4c26d0e381b007ff8/standards/minimum-sufficient-control/00_CANONICAL_MSCA_ARCHITECTURE.md)
- [tegrity.ai · Minimum Sufficient Control Architecture for AI Enabled Urban Systems](https://tegrity.ai/minimum-sufficient-control-architecture-for-ai-enabled-urban-systems/)
- [jubap.us · Barcelona, Cuba, California, Veracruz: Urban Mobility, Swarm Intelligence and Constraint-Driven Architecture](https://jubap.us/barcelona-cuba-california-veracruz-urban-mobility-swarm-intelligence-and-constraint-driven-architecture/)

Una afirmación sobre la suficiencia de un control necesita una prueba con condiciones de evaluación precisas. [Dos informes coinciden. ¿Cuántas fuentes hay detrás?](#c118)

## C118

### Dos informes coinciden. ¿Cuántas fuentes hay detrás?

En una prueba, el oráculo de referencia es la regla que permite evaluar una respuesta a partir de hechos establecidos para ese escenario. Su alcance termina donde terminan los hechos conocidos por el evaluador.

El anexo 00D-A01 de Ecosystem Awareness propone un ensayo en el que dos informes proceden de una fuente común. El evaluador conoce esa relación. El sistema recibe los informes y dispone de los medios de consulta que se hayan previsto para la prueba.

Pensemos en dos avisos sobre el cierre de una carretera. Uno llega por la aplicación del operador y otro por correo. Ambos reproducen el mismo parte. Si para desviar el servicio hacen falta dos confirmaciones independientes, contar mensajes daría una seguridad injustificada.

El ensayo se repite con dos observaciones realmente independientes. También importa descubrir si el sistema las descarta por rutina. La comparación permite distinguir a quien examina la procedencia de quien, ante cualquier duda, deja todo en espera.

**Fuentes**

- [github.com · Annex 00D-A01 — Reference-Scenario Test Artifacts and Bounded Reference-Oracle Construction & Test Design — Ecosystem Awareness](https://github.com/dakleyer/structural-awareness-contributions/blob/51fc686f45b6ef10c53b69f4c26d0e381b007ff8/research/ecosystem-awareness/baseline/00D_A01_REFERENCE_SCENARIO_TEST_ARTIFACTS_AND_BOUNDED_ORACLE_CONSTRUCTION_AND_TEST_DESIGN_v0.1.md)
- [tegrity.ai · From Field Practice to Pre-Standardization: An Extensible Case-Study Framework](https://tegrity.ai/from-field-practice-to-pre-standardization-an-extensible-case-study-framework/)

La regla del ensayo indica qué buscar en el registro de ejecución. [¿Hasta qué fuente debe llegar un asistente para contestar?](#g42)

## C58

### ¿Qué sabe el encargado que no aparece en la orden de transporte?

El conocimiento del oficio permite reconocer qué condiciones hacen ejecutable una orden y qué excepciones conviene investigar antes de automatizarla.

En su relato del proyecto GEPLAN, JubAp.NET describe la coordinación del transporte en Chicontepec, México, entre pozos dispersos, producción irregular y terreno difícil. Las incidencias llevaron al equipo a revisar también los procedimientos de trabajo y la circulación de las órdenes.

Una forma de recuperar ese conocimiento es sentarse con quien despacha los vehículos y elegir dos órdenes que la pantalla presenta como equivalentes. En este ejercicio, el encargado acepta una y aplaza la otra. ¿Qué miró para decidir? Puede que conozca una restricción de acceso que sólo afecta a cierto tipo de unidad.

El paso siguiente consiste en buscar una tercera orden que ponga a prueba la explicación. Si otro despachador reconoce la restricción y sabe cuándo deja de aplicarse, el equipo ya tiene una regla que puede discutir con quien diseña el sistema.

**Fuentes**

- [jubap.net · JubAp.Net GEPLAN and the Hidden Logistics Lab Behind PEMEX Operations](https://jubap.net/before-digital-transformation-had-a-name-jubap-net-geplan-and-the-hidden-logistics-lab-behind-pemex-operations/)
- [jubap.net · Tacit Knowledge Management in Distributed Tiger Teams](https://jubap.net/tacit-knowledge-management-in-distributed-tiger-teams/)

Hacer visible lo que comprueba el despachador permite evitar consultas repetidas. [¿Cuántas veces hay que explicar la misma avería?](#c35)

## C35

### ¿Cuántas veces hay que explicar la misma avería?

La carga de coordinación es el trabajo que hace falta para que distintas personas y sistemas compartan una situación, resuelvan sus diferencias y puedan actuar.

Las notas de JubAp.NET sobre equipos de intervención describen el valor de trabajar cerca de la operación. Para medir ese efecto se puede seguir una avería desde la llamada del conductor hasta que alguien decide qué hacer con la carga.

El conductor da la matrícula a tráfico. Tráfico abre una incidencia y mantenimiento pide el número de unidad. El almacén conoce el envío por el pedido. Cada área encuentra su registro enseguida. Mientras tanto, alguien tiene que demostrar tres veces que todos hablan del mismo camión.

Conviene separar los minutos de trabajo de cada persona del tiempo que el vehículo estuvo parado. Si dos personas investigan a la vez durante diez minutos, la empresa ha empleado veinte minutos de trabajo y el conductor ha esperado diez. Una referencia compartida puede reducir ambas cifras en distinta medida.

**Fuentes**

- [jubap.net · Tiger Team Maturity Model](https://jubap.net/tiger-team-maturity-model/)
- [jubap.net · JubAp.Net GEPLAN and the Hidden Logistics Lab Behind PEMEX Operations](https://jubap.net/before-digital-transformation-had-a-name-jubap-net-geplan-and-the-hidden-logistics-lab-behind-pemex-operations/)
- [jubap.net · Tacit Knowledge Management in Distributed Tiger Teams](https://jubap.net/tacit-knowledge-management-in-distributed-tiger-teams/)

Las esperas en una entrega permiten identificar dónde intervenir. [¿Qué puede resolver hoy un equipo para que mañana avance otro?](#c61)

## C61

### ¿Qué puede resolver hoy un equipo para que mañana avance otro?

JUBAP, siglas de Jump Up Business Action Plan, es un método de intervención que busca una acción al alcance de un equipo capaz de facilitar el trabajo de otros.

El caso de Nestlé Norteamérica publicado por JubAp.EU explica la secuencia con un ejemplo de formación. Un equipo ya propone mejoras, pero se retrasan tanto el plan de acción como los primeros resultados. La primera pregunta es qué decisión sigue atascada entre quienes entregan el trabajo y quienes lo reciben.

El paso UP cambia el punto de vista y abre otras posibilidades. JUMP examina quién puede sumarse, qué está autorizado, qué avance se podrá observar y a quién le servirá. En el ejemplo se ensaya resolver una entrega pendiente durante una reunión que ya existe, con las personas que pueden decidir.

El plan de acción deja un responsable, un primer paso y una fecha para comprobar el efecto. El lugar más revelador para hacer esa comprobación está al otro lado de la entrega. ¿Qué pudo hacer por fin el equipo que llevaba días esperando?

**Fuentes**

- [jubap.eu · Nestlé North America — Where JUBAP Was Named](https://jubap.eu/nestle-case-study-where-jubap-was-first-named/)
- [jubap.eu · Case Study: AICM](https://jubap.eu/aicm-mexico-city-airport-transformation/)

Una acción que sigue pendiente puede revelar una dificultad distinta en cada turno. [El proyecto se retrasa. ¿Quién se está resistiendo?](#c62)

## C62

### El proyecto se retrasa. ¿Quién se está resistiendo?

Un indicador de resistencia localiza una dificultad para llevar adelante un cambio. Averiguar su causa exige hablar con las personas que tendrían que actuar.

En el caso de Nestlé Norteamérica, JubAp.EU recupera tres preguntas de trabajo. ¿Hacia dónde va la organización? ¿Qué gana cada parte con llegar allí? ¿Qué pasos permiten hacerlo? Un mismo retraso puede tener una respuesta distinta en cada turno.

Imaginemos que el turno de noche conserva el registro antiguo. Quizá nadie le explicó qué informe sustituye al anterior. Quizá la nueva captura le añade media hora para ahorrar diez minutos a otra área. O quizá la única persona que puede autorizar el cierre se marcha a las seis.

En los tres casos la pantalla muestra la misma tarea pendiente. Acompañar al equipo durante un cierre permite decidir si conviene aclarar el objetivo, redistribuir el trabajo o cambiar quién tiene permiso para terminarlo.

**Fuentes**

- [jubap.eu · Nestlé North America — Where JUBAP Was Named](https://jubap.eu/nestle-case-study-where-jubap-was-first-named/)
- [jubap.net · Tacit Knowledge Management in Distributed Tiger Teams](https://jubap.net/tacit-knowledge-management-in-distributed-tiger-teams/)

La capacidad de corregir un bloqueo se aprecia al observar qué hace el turno siguiente. [El equipo resolvió la crisis. ¿Qué ocurre cuando cambia la guardia?](#c68)

## C68

### El equipo resolvió la crisis. ¿Qué ocurre cuando cambia la guardia?

La madurez de un equipo se observa en lo que consigue repetir, enseñar y mejorar cuando cambian las personas o las condiciones de trabajo.

El modelo de JubAp.NET para los Tiger Teams, equipos multidisciplinares reunidos para una misión concreta, reconoce que un grupo improvisado de especialistas excepcionales puede resolver una crisis antes que otro con procedimientos muy desarrollados.

La comparación se vuelve más interesante en la segunda avería. Esta vez falta la persona que resolvió la primera y el síntoma se parece, pero la causa ha cambiado. ¿Qué encuentra la guardia entrante? ¿Puede reconstruir las pruebas realizadas y reconocer cuál de ellas conviene repetir?

Para valorar la madurez sirve conservar las dos intervenciones. Importan el tiempo de recuperación, las decisiones que el relevo pudo tomar por sí mismo y la corrección que dejó al siguiente turno. El procedimiento también se pone a prueba cuando alguien sabe explicar por qué tuvo que apartarse de él.

**Fuentes**

- [jubap.net · Tiger Team Maturity Model](https://jubap.net/tiger-team-maturity-model/)
- [jubap.net · Tacit Knowledge Management in Distributed Tiger Teams](https://jubap.net/tacit-knowledge-management-in-distributed-tiger-teams/)

Para valorar una intervención hay que comprobar qué puede repetir el equipo que continúa. [El proveedor entregó el sistema. ¿Qué cambió en la operación?](#c69)

## C69

### El proveedor entregó el sistema. ¿Qué cambió en la operación?

En una evaluación de segunda parte, el cliente examina el trabajo de su proveedor. Para valorar la contribución necesita distinguir lo que se entregó, lo que llegó a utilizarse y el efecto que tuvo.

El archivo técnico de xSeil, el sistema de planificación de transporte turístico de JubAp, permite seguir los requisitos de 2016, la entrega de 2017 y la conservación del código en 2018. La correspondencia ayuda a fechar la entrega. El código permite estudiar cómo se construían las rutas.

Si el cliente pregunta cuántos alquileres de autobuses se ahorró, hace falta otra comparación. Habría que reconstruir jornadas con demanda, horarios y flota disponible equivalentes, y comprobar qué viajes se cumplieron con cada alternativa. Ahorrar un autobús dejando una excursión sin atender cambiaría el significado del resultado.

El protocolo de Tegrity.AI sobre la brecha de atribución añade una precaución útil. Conviene medir la contribución con los registros de operación y buscar por separado a quién se reconoció el mérito. De lo contrario, el proveedor más citado en los informes empezaría la evaluación con ventaja.

**Fuentes**

- [jubap.net · xSeil 2016 to 2018 Provenance Delivery and Code Evidence](https://jubap.net/xseil-2016-to-2018-provenance-delivery-and-code-evidence/)
- [tegrity.ai · Attribution Gap Measurement Protocol](https://tegrity.ai/attribution-gap-meassurement-protocol/)

Los registros de uso permiten plantear requisitos que otras empresas puedan contrastar. [¿Qué lleva una empresa a una mesa de trabajo sobre inteligencia artificial?](#g34)

## G34

### ¿Qué lleva una empresa a una mesa de trabajo sobre inteligencia artificial?

El grupo de referencia industrial de Tegrity.AI reúne a profesionales y organizaciones que pueden contrastar propuestas sobre inteligencia artificial con el funcionamiento de productos y servicios concretos.

Pensemos en una empresa que permite a un asistente cambiar una reserva. El cliente acepta el cambio de hora, pero conserva el precio y la condición de viajar con su familia. La empresa puede mostrar qué datos recibió el asistente, qué permiso le dio el cliente y qué operación ejecutó finalmente el sistema.

Si la familia acaba repartida entre dos vehículos, la conversación puede bajar al detalle de la interfaz. ¿En qué mensaje figuraba la obligación de mantener unido al grupo? ¿Qué componente podía rechazar una alternativa que la incumplía?

De ese examen puede salir un requisito que otros operadores ensayen en sus propios sistemas. Si se presenta después ante un grupo de normalización, el documento de envío y la respuesta del grupo permitirán seguir su recorrido.

**Fuentes**

- [tegrity.ai · Industry Reference Group](https://tegrity.ai/industry-reference-group/)
- [tegrity.ai · From Field Practice to Pre-Standardization: An Extensible Case-Study Framework](https://tegrity.ai/from-field-practice-to-pre-standardization-an-extensible-case-study-framework/)

El recorrido de una propuesta se puede reconstruir siguiendo las versiones y las respuestas recibidas. [¿Hasta dónde llegó la propuesta de control mínimo suficiente?](#g38)

## G38

### ¿Hasta dónde llegó la propuesta de control mínimo suficiente?

La trazabilidad de una propuesta permite seguir una misma idea desde el texto que la explica hasta el documento presentado y el registro de lo que hizo la entidad receptora.

La contribución de Iván Abril Palma sobre control mínimo suficiente, desarrollada también en un artículo de Tegrity.AI, plantea una pregunta de arquitectura urbana. ¿Qué necesita una ciudad para intervenir a tiempo cuando sus servicios ya pueden intercambiar datos? La referencia al documento FGAI4SSC-I-097 permite seguir la idea hasta el grupo de la Unión Internacional de Telecomunicaciones dedicado a inteligencia artificial y ciudades sostenibles.

El archivo de la contribución conserva las versiones en Word y PDF enviadas a la secretaría. Registra que ésta confirmó la recepción y publicó la aportación con ese identificador. Es la evidencia que permite decir que el trabajo se presentó y quedó registrado.

Para saber si una recomendación posterior incorporó la propuesta habría que localizar el pasaje correspondiente en el texto aprobado. El documento técnico de arquitectura, que sigue evolucionando por su cuenta, permite estudiar la idea en mayor profundidad.

**Fuentes**

- [tegrity.ai · Minimum Sufficient Control Architecture for AI Enabled Urban Systems](https://tegrity.ai/minimum-sufficient-control-architecture-for-ai-enabled-urban-systems/)
- [github.com · FG-AI4SSC input I-097 — Minimum Sufficient Control](https://github.com/dakleyer/structural-awareness-contributions/blob/6739fa2fcd39d70f350d0617d8b5ce9632b828e3/submissions/itu-fg-ai4ssc/FGAI4SSC-I-097/README.md)
- [github.com · Minimum Sufficient Control Architecture (MSCA) — Canonical Architecture](https://github.com/dakleyer/structural-awareness-contributions/blob/51fc686f45b6ef10c53b69f4c26d0e381b007ff8/standards/minimum-sufficient-control/00_CANONICAL_MSCA_ARCHITECTURE.md)
- [tegrity.ai · Research Contributions](https://tegrity.ai/research-contributions/)

La fuente de una propuesta ayuda a identificar qué condiciones habrá que revisar al llevarla a otro territorio. [¿Qué puede aprender una ciudad europea de los autobuses de Tuxpan?](#c108)

## G42

### ¿Hasta qué fuente debe llegar un asistente para contestar?

Un asistente puede seguir enlaces entre conceptos, ensayos y resultados. Para contestar bien necesita saber qué relación une cada documento con la pregunta del lector.

Una diseñadora mexicana que consulta el Atlas del Talento quiere buscar diseños registrados en Europa. El asistente puede llevarla desde la ficha de propiedad intelectual hasta la guía oficial de la Oficina de Propiedad Intelectual de la Unión Europea. Si quiere ver los registros, el recorrido continúa hasta DesignView, la herramienta de consulta que indica la Oficina.

En el Atlas de investigación, la misma distinción ayuda a responder otra pregunta. ¿Detectó un sistema mejor que otro que dos informes procedían de una fuente común? La guía visual de Ecosystem Awareness conduce al ensayo RS-00E-Q1a. El apartado 6.1 del anexo 00D-A01 explica qué se quería comprobar.

Para contestar hay que abrir el registro de ejecución. En la prueba determinista publicada, las dos configuraciones, B1 y B3, superaron las tres ramas del ejercicio. El resultado fue un empate. La diferencia entre enlazar el diseño de la prueba y enlazar su resultado cambia lo que el asistente puede afirmar.

**Fuentes**

- [www.euipo.europa.eu · EUIPO · Búsqueda de diseños y acceso a DesignView](https://www.euipo.europa.eu/es/help-centre/design/faq-search-availability)
- [github.com · Guía visual de Ecosystem Awareness](https://github.com/dakleyer/structural-awareness-contributions/blob/6739fa2fcd39d70f350d0617d8b5ce9632b828e3/research/ecosystem-awareness/VISUAL_GUIDE.md)
- [github.com · RS-00E-Q1a · Diseño, ejecución y resultados de la prueba](https://github.com/dakleyer/structural-awareness-contributions/blob/6739fa2fcd39d70f350d0617d8b5ce9632b828e3/research/ecosystem-awareness/baseline/fixtures/RS-00E-Q1a/README.md)
- [github.com · Annex 00D-A01 — Reference-Scenario Test Artifacts and Bounded Reference-Oracle Construction & Test Design — Ecosystem Awareness](https://github.com/dakleyer/structural-awareness-contributions/blob/51fc686f45b6ef10c53b69f4c26d0e381b007ff8/research/ecosystem-awareness/baseline/00D_A01_REFERENCE_SCENARIO_TEST_ARTIFACTS_AND_BOUNDED_ORACLE_CONSTRUCTION_AND_TEST_DESIGN_v0.1.md)

La navegación permite distinguir la explicación de una idea del registro institucional de su recorrido. [¿Hasta dónde llegó la propuesta de control mínimo suficiente?](#g38)