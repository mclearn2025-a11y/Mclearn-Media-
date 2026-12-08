UNIT = {
"title": "Automatización y flujos de trabajo",
"summary": "Encontrar tareas que automatizar, herramientas de automatización sin código, construir flujos de trabajo con ayuda de IA y hábitos digitales sostenibles.",
"lessons": [
{
"title": "Encontrar tareas que automatizar",
"objective": "Identificar las tareas repetitivas y decidir si conviene automatizarlas, simplificarlas o eliminarlas.",
"content": """Automatizar significa usar la tecnología para hacer tareas con poco esfuerzo humano. Antes de automatizar, asegúrate de que valga la pena hacer la tarea.

El orden de la mejora:
1. Eliminar: ¿hace falta esta tarea? Muchos informes, reuniones y pasos existen solo por costumbre.
2. Simplificar: ¿se puede hacer con menos pasos o con estándares más claros?
3. Automatizar: ¿puede una herramienta hacerla de manera confiable?
4. Delegar: ¿debería hacerla otra persona?
Automatizar un mal proceso solo produce malos resultados más rápido.

Buenas candidatas para automatizar:
- Repetitivas: se hacen cada día o cada semana de la misma manera.
- Basadas en reglas: pasos claros del tipo si pasa esto, haz aquello.
- Que consumen mucho tiempo en relación con su valor.
- Propensas a errores cuando se hacen a mano, como copiar datos entre sistemas.
Ejemplos: enviar correos recordatorios, guardar archivos adjuntos en carpetas, copiar las respuestas de un formulario en una hoja de cálculo, crear eventos de calendario a partir de reservas, publicar actualizaciones programadas en redes, generar informes estándar.

Malas candidatas:
- Tareas que requieren juicio, empatía o relaciones.
- Tareas poco frecuentes o que cambian constantemente.
- Tareas de alto riesgo en las que los errores serían costosos sin revisión.

Auditoría de tiempo. Registra tus tareas durante una semana, anotando cuánto tarda cada una y con qué frecuencia se hace. Multiplica el tiempo por la frecuencia para encontrar las mayores oportunidades. Una tarea de cinco minutos que se hace 20 veces a la semana suma más de hora y media.

Calcular el valor. Compara el tiempo para configurar y mantener la automatización con el tiempo que ahorra. La regla clásica: si configurarla toma 2 horas y ahorra 15 minutos a la semana, se recupera en 8 semanas.

Automatización integrada. Antes de agregar herramientas nuevas, revisa las funciones que ya tienes:
- Filtros de correo, plantillas y envío programado.
- Páginas de reserva en el calendario y eventos recurrentes.
- Fórmulas de hojas de cálculo, validación de datos y macros.
- Atajos y rutinas del teléfono.
- Herramientas de formularios que envían confirmaciones automáticamente.
- Expansores de texto que convierten códigos cortos en frases completas.

Primero documenta los procesos. Escribir los pasos de una tarea como una lista de verificación facilita simplificarla, automatizarla o entregarla a otra persona.""",
"example": """Una fotógrafa independiente hace una auditoría de tiempo y descubre que pasa tres horas a la semana enviando a mano confirmaciones de reservas, recordatorios y facturas.

Elimina un paso de confirmación repetido, usa la página de reservas de su calendario para enviar confirmaciones y recordatorios automáticos y crea plantillas de facturas. Se ahorra unas dos horas y media a la semana.""",
"terms": [
{"t": "Automatización", "d": "Usar la tecnología para hacer tareas con un esfuerzo humano mínimo."},
{"t": "Auditoría de tiempo", "d": "Registrar en qué se usa el tiempo para encontrar oportunidades de mejora."},
{"t": "Periodo de recuperación", "d": "El tiempo que tarda el tiempo ahorrado en superar el tiempo invertido en la configuración."}
],
"apply": "Haz una auditoría de tiempo de una semana. Enumera tus cinco tareas más repetitivas, aplica a cada una eliminar, simplificar, automatizar o delegar, y calcula el periodo de recuperación de automatizar la principal.",
"quiz": [
{"q": "Antes de automatizar una tarea, primero debes preguntarte",
 "choices": ["Qué aplicación es la más nueva", "Si la tarea debe existir en absoluto", "Cómo hacerla más larga", "A quién culpar"],
 "explanation": "Primero elimina el trabajo innecesario."},
{"q": "¿Qué tarea es la mejor candidata para automatizar?",
 "choices": ["Consolar a un cliente molesto", "Copiar cada día las respuestas de un formulario en una hoja de cálculo", "Decidir la estrategia de la empresa", "El plan de un evento único"],
 "explanation": "Es repetitiva y se basa en reglas."},
{"q": "Configurar algo toma 3 horas y ahorra 30 minutos a la semana. ¿Cuál es el periodo de recuperación?",
 "choices": ["3 semanas", "6 semanas", "10 semanas", "30 semanas"],
 "explanation": "180 ÷ 30 = 6 semanas."}
],
"deeper": """La mejor automatización empieza pensando en el proceso, no en las herramientas. Automatizar un mal proceso solo produce malos resultados más rápido.

La secuencia de mejora. Antes de automatizar, pregúntate en orden:
1. Eliminar: ¿hace falta que exista esta tarea? Son comunes los informes que nadie lee y las aprobaciones que nadie necesita.
2. Simplificar: ¿se puede hacer con menos pasos, menos traspasos o una plantilla estándar?
3. Estandarizar: ¿se hace igual cada vez? La automatización necesita entradas y reglas constantes.
4. Automatizar: solo ahora, usa herramientas para hacer los pasos repetibles.
5. Delegar o aumentar: asigna a personas las partes que requieren mucho juicio, con ayuda de la IA donde sea útil.

Encontrar candidatas. Registra tus tareas durante una semana y busca trabajo que sea:
- Frecuente y repetitivo (diario o semanal).
- Basado en reglas, con entradas y salidas claras.
- Propenso a errores cuando se hace a mano (copiar datos entre sistemas).
- Sensible al tiempo (recordatorios, seguimientos).
- De poco juicio.
Ejemplos: guardar en carpetas los archivos adjuntos de los correos, copiar las respuestas de un formulario en una hoja de cálculo, enviar recordatorios antes de las citas, crear tareas a partir de correos, generar informes recurrentes, publicar actualizaciones en varios canales.

¿Vale la pena? La conocida tira cómica de xkcd de Randall Munroe "Is It Worth the Time?" (¿Vale la pena el tiempo?) es un recordatorio útil para calcular: el tiempo ahorrado por ejecución × las ejecuciones en un periodo, comparado con el tiempo para crear y mantener la automatización. Una tarea que toma 5 minutos y ocurre cada día cuesta unas 30 horas al año; dedicar 3 horas a automatizarla se recupera rápido. Una tarea que ocurre dos veces al año puede no justificar la automatización. Incluye el mantenimiento: las automatizaciones se rompen cuando cambian las aplicaciones.

Traza el proceso. Dibuja el proceso actual como pasos con entradas, salidas, puntos de decisión y quién hace cada paso. Marca los puntos problemáticos y los tiempos de espera. Los diagramas de carriles (un carril por persona o sistema) muestran los traspasos donde ocurren retrasos y errores.

Revisión de riesgos. Piensa qué pasa si la automatización falla sin avisar o comete un error: pagos no hechos, correos equivocados a clientes, datos borrados. Las automatizaciones de alto riesgo necesitan alertas, registros y pasos de aprobación humana.

Primero las personas. Involucra a quienes hacen el trabajo; conocen las excepciones y las soluciones improvisadas. La automatización debe quitar el trabajo pesado, no crear confusión ni vigilancia.""",
"practice": [
{"task": "Registra tus tareas digitales recurrentes durante una semana. Enumera las cinco más frecuentes, con el tiempo por vez y la frecuencia, y calcula el tiempo anual que dedicas a cada una.",
 "answer": "Ejemplo: ordenar en carpetas los recibos del correo, 3 minutos, 10 veces a la semana, unas 26 horas al año; copiar las inscripciones de un formulario en una lista, 10 minutos, 3 veces a la semana, unas 26 horas al año; enviar correos recordatorios semanales, 15 minutos, una vez a la semana, 13 horas al año; renombrar y archivar documentos escaneados, 2 minutos, 15 veces a la semana, 26 horas al año; armar un informe semanal, 45 minutos, una vez a la semana, 39 horas al año. Una respuesta sólida muestra los cálculos e identifica las mejores candidatas."},
{"task": "Para una tarea de tu lista, aplica la secuencia eliminar, simplificar, estandarizar, automatizar. Describe qué cambia en cada paso.",
 "answer": "Ejemplo: informe semanal. Eliminar: preguntar a la jefa qué secciones se usan de verdad; quitar dos secciones que no se usan. Simplificar: usar una plantilla con cinco indicadores en lugar de un documento libre. Estandarizar: los datos se sacan siempre de la misma pestaña de la hoja de cálculo, cada viernes a mediodía. Automatizar: una automatización programada copia los indicadores en la plantilla y envía un borrador por correo; yo agrego dos oraciones de comentario. Una respuesta sólida muestra que los pasos anteriores hicieron la automatización más fácil y segura."},
{"task": "Calcula si vale la pena automatizar esta tarea: toma 8 minutos, ocurre 3 veces a la semana, y la automatización tomaría 4 horas de construcción más 30 minutos de mantenimiento por trimestre.",
 "answer": "Tiempo manual anual: 8 × 3 × 52 = 1,248 minutos, unas 20.8 horas. Costo de la automatización el primer año: 4 horas + 2 horas de mantenimiento = 6 horas. Ahorro neto el primer año: unas 14.8 horas; en los años siguientes, unas 18.8 horas (20.8 − 2). Se recupera en unas 10 semanas (6 horas ÷ 0.4 horas por semana). Una respuesta sólida también considera el riesgo de errores y el valor de la constancia."}
]
},
{
"title": "Herramientas de automatización sin código",
"objective": "Crear automatizaciones sencillas con disparadores, acciones y condiciones sin escribir código.",
"content": """Las herramientas de automatización sin código conectan aplicaciones para que un evento en una dispare acciones en otras. Permiten que quienes no programan creen flujos de trabajo.

Conceptos centrales:
- Disparador: el evento que inicia la automatización, como una nueva respuesta en un formulario, un correo nuevo con un archivo adjunto, un evento del calendario o una hora programada.
- Acción: lo que sucede después, como agregar una fila a una hoja de cálculo, enviar un correo, crear una tarea o publicar un mensaje.
- Condiciones o filtros: reglas que deciden si se continúa, como solo si el total del pedido es mayor de 100 dólares.
- Mapeo de datos: pasar información del disparador a la acción, como poner el campo de nombre del formulario en el saludo del correo.
- Flujos de varios pasos: cadenas de varias acciones y ramificaciones.

Tipos de herramientas:
- Automatizaciones integradas en las aplicaciones que usas: reglas de correo, scripts de hojas de cálculo, notificaciones de formularios, automatizaciones de tableros de proyecto.
- Plataformas de integración que conectan muchas aplicaciones; muchas tienen planes gratuitos con límites de tareas o pasos.
- Automatización en el teléfono: atajos y rutinas en los dispositivos móviles.
- Scripts de hojas de cálculo para usuarios más avanzados.
Elige la herramienta más sencilla que haga el trabajo y revisa los límites de precio antes de depender de un flujo.

Crear una automatización:
1. Escribe el flujo en lenguaje sencillo: Cuando alguien envíe el formulario de voluntarios, agrégalo a la hoja de voluntarios, envíale un correo de bienvenida y avisa a la coordinadora.
2. Identifica el disparador, las acciones, las condiciones y los campos de datos.
3. Créala en la herramienta, conectando las cuentas con el mínimo acceso necesario.
4. Pruébala con datos de muestra, incluidos casos límite como campos vacíos.
5. Actívala y vigílala durante las primeras semanas.
6. Documenta qué hace y quién es responsable.

Confiabilidad y seguridad:
- Las automatizaciones pueden fallar sin avisar cuando cambian las aplicaciones; configura notificaciones de error y revísalas periódicamente.
- Evita los bucles, en los que una automatización se dispara a sí misma una y otra vez.
- Ten cuidado con las automatizaciones que envían mensajes o borran datos; agrega pasos de revisión donde los errores son costosos.
- Revisa los permisos de las cuentas conectadas y quita las conexiones que no uses.
- Sigue las reglas de privacidad para cualquier dato personal que pase entre aplicaciones.""",
"example": """Un huerto comunitario usa un formulario gratuito para las solicitudes de parcelas. La coordinadora crea una automatización: cuando se envía un formulario, agrega una fila a la hoja de cálculo de la lista de espera, envía al solicitante un correo de confirmación con su lugar en la lista y publica un mensaje en el chat de los organizadores.

Un filtro envía a una lista de prioridad aparte las solicitudes marcadas con necesidades de accesibilidad. Al probarla con tres solicitudes ficticias detecta un error de dedo en la plantilla del correo.""",
"terms": [
{"t": "Disparador", "d": "El evento que inicia una automatización."},
{"t": "Acción", "d": "Una tarea que hace una automatización después de un disparador."},
{"t": "Mapeo de datos", "d": "Pasar campos específicos de una aplicación a otra en una automatización."}
],
"apply": "Escribe un flujo en lenguaje sencillo con su disparador, sus acciones, sus condiciones y sus campos de datos. Créalo con una función integrada o una herramienta gratuita, pruébalo con tres entradas de muestra, incluido un caso límite, y documéntalo.",
"quiz": [
{"q": "En una automatización, el envío de un nuevo formulario que inicia el flujo es el",
 "choices": ["Acción", "Disparador", "Filtro", "Bucle"],
 "explanation": "Los disparadores inician los flujos."},
{"q": "Probar una automatización con casos límite ayuda a",
 "choices": ["Hacerla más lenta", "Detectar fallas con datos inusuales o faltantes", "Evitar la documentación", "Aumentar los costos"],
 "explanation": "Los casos límite revelan las debilidades."},
{"q": "Una automatización que se dispara a sí misma una y otra vez se llama",
 "choices": ["Bucle", "Filtro", "Plantilla", "Respaldo"],
 "explanation": "Los bucles pueden salirse de control."}
],
"deeper": """Las herramientas de automatización sin código conectan aplicaciones mediante disparadores y acciones. Permiten que personas sin experiencia en programación creen flujos de trabajo confiables, siempre que los diseñen con cuidado.

Conceptos centrales:
- Disparador: el evento que inicia la automatización (una nueva respuesta de formulario, un correo nuevo con cierta etiqueta, una hora programada, una fila nueva en una hoja de cálculo).
- Acciones: lo que sucede después (crear una tarea, enviar un mensaje, agregar una fila, generar un documento).
- Mapeo de datos: conectar los campos del disparador con los campos de las acciones (el campo "correo" del formulario va al "correo" del registro del contacto).
- Filtros y condiciones: continuar solo cuando se cumplen las condiciones (monto mayor de 100 dólares, estado igual a "aprobado").
- Rutas o ramificaciones: acciones distintas para condiciones distintas.
- Pasos de formato: convertir fechas, textos y números al formato correcto.
- Bucles: repetir acciones para cada elemento de una lista.

Herramientas comunes. Las opciones incluyen Zapier, Make, IFTTT, Microsoft Power Automate (incluido en muchos planes de Microsoft 365) y las funciones de automatización integradas en aplicaciones, como los scripts de hojas de cálculo, las reglas de correo y las herramientas de gestión de proyectos. Los planes gratuitos suelen limitar el número de tareas o pasos; revisa los precios antes de crear flujos críticos, porque los costos crecen con el uso.

Buenas prácticas de diseño:
- Empieza en pequeño: automatiza un flujo sencillo, pruébalo y amplíalo.
- Usa datos de prueba antes de conectar clientes o contactos reales.
- Nombra las automatizaciones con claridad y documenta su propósito, su responsable, las cuentas conectadas y qué hacer si fallan.
- Usa filtros para evitar acciones no deseadas, como enviar un correo a todos los de una lista.
- Evita los bucles infinitos (una automatización que se dispara a sí misma).
- Haz que las acciones sean idempotentes cuando sea posible, es decir, que ejecutarlas dos veces no cree duplicados; por ejemplo, revisando si un registro ya existe antes de crearlo.
- Activa las notificaciones de error y revisa los registros.

Seguridad y gobernanza:
- Conectar aplicaciones da a la herramienta de automatización acceso a tus cuentas; concede los permisos mínimos necesarios.
- Usa herramientas aprobadas por la organización para los datos del trabajo y evita las cuentas personales en las automatizaciones del negocio.
- Lleva una lista de las automatizaciones y sus responsables para que no se rompan ni sigan funcionando cuando alguien se va.
- Ten cuidado con los datos sensibles: las automatizaciones pueden copiar información personal a lugares con protecciones más débiles.

Cuándo ir más allá del sin código. La lógica compleja, los grandes volúmenes o los datos sensibles pueden requerir scripts (por ejemplo, Google Apps Script o Python) o integraciones con apoyo del área de TI. Las herramientas sin código son excelentes para prototipos que después se convierten en sistemas formales.""",
"practice": [
{"task": "Diseña (en papel o en una herramienta) una automatización que guarde en una hoja de cálculo las nuevas inscripciones de un formulario y envíe un correo de bienvenida. Especifica el disparador, las acciones, el mapeo de datos y un filtro.",
 "answer": "Disparador: nueva respuesta del formulario. Filtro: continuar solo si el campo de correo no está vacío y la persona marcó \"Acepto recibir correos\". Acción 1: agregar una fila a la hoja de cálculo \"Miembros\", mapeando el nombre, el correo, la fecha y los intereses. Acción 2: enviar un correo de bienvenida desde la cuenta del club con una plantilla que use el nombre de la persona y un enlace al calendario. Manejo de errores: avisar al organizador si falla un paso. Probar primero con dos registros de muestra."},
{"task": "Identifica tres formas en que podría fallar una automatización y la medida de protección para cada una.",
 "answer": "1) Registros duplicados cuando un disparador se activa dos veces: revisar si el correo ya existe antes de agregar una fila. 2) Enviar correos a las personas equivocadas (por ejemplo, a toda una lista en lugar de a las nuevas inscripciones): usar filtros y probar con datos de muestra antes de activarla. 3) Una falla silenciosa cuando vence el inicio de sesión de una aplicación conectada: activar las notificaciones de error y revisar cada semana el historial de ejecuciones. Otras: bucles infinitos, formatos de fecha equivocados, exposición de datos personales."},
{"task": "Escribe la documentación de una automatización: propósito, responsable, disparador, pasos, cuentas conectadas, datos involucrados, cómo pausarla y qué hacer si falla.",
 "answer": "Ejemplo: \"Propósito: registrar las nuevas inscripciones y enviar correos de bienvenida. Responsable: la secretaria del club (suplente: el presidente). Disparador: nueva respuesta del formulario. Pasos: filtrar el consentimiento, agregar una fila a la hoja Miembros, enviar el correo de bienvenida. Cuentas conectadas: formulario del club, hoja de cálculo del club, correo del club (no personal). Datos: nombres, correos, intereses. Pausar: desactivarla en el panel de automatizaciones. Si falla: revisar el historial de ejecuciones, volver a conectar la cuenta, agregar a mano los registros que falten y avisar a los nuevos miembros.\" Un documento sólido permite que otra persona mantenga la automatización."}
]
},
{
"title": "Construir flujos de trabajo con ayuda de IA",
"objective": "Diseñar flujos de trabajo repetibles que combinen IA, plantillas y revisión humana.",
"content": """Los mayores beneficios no vienen de conversaciones sueltas con la IA, sino de flujos de trabajo repetibles en los que la IA se encarga de las partes predecibles y las personas del juicio.

Diseña un flujo de trabajo:
1. Elige una tarea recurrente: informes semanales, notas de reuniones, respuestas a clientes, planes de clase, publicaciones en redes, guías de estudio.
2. Traza los pasos: entradas, procesamiento, salidas, revisores.
3. Identifica en qué pasos puede ayudar la IA: resumir, redactar, clasificar, extraer información, dar formato.
4. Crea instrucciones o plantillas reutilizables para esos pasos.
5. Agrega puntos de control humanos para la exactitud, el tono y las decisiones.
6. Guarda los resultados en un lugar organizado.
7. Mide el tiempo ahorrado y la calidad.

Ejemplos:
- Flujo de reuniones: grabar con consentimiento, transcribir, la IA redacta el resumen y los acuerdos, la persona responsable de la reunión revisa y corrige, luego lo envía a los asistentes y agrega las tareas al tablero del proyecto.
- Atención al cliente: la IA sugiere respuestas basadas en artículos de ayuda aprobados; el personal las revisa y las personaliza antes de enviarlas; los asuntos complejos o delicados van directamente a una persona.
- Flujo de estudio: después de cada clase, pegas tus apuntes, la IA crea tarjetas de memoria y preguntas de práctica, las verificas con el libro de texto y practicas con repaso espaciado.
- Flujo de contenido: generar temas, hacer el esquema, redactar, edición y verificación de datos por una persona, la IA sugiere títulos y versiones para redes, una persona aprueba.

Instrucciones personalizadas y asistentes. Muchas herramientas permiten guardar instrucciones personalizadas, como tu papel, tu estilo preferido y tus formatos estándar, o crear asistentes especializados para tareas recurrentes. No incluyas datos sensibles a menos que la herramienta esté aprobada para ellos.

Agentes de IA. Algunas herramientas pueden hacer acciones por ti, como navegar, llenar formularios, enviar correos o editar archivos. Pueden ahorrar tiempo, pero traen riesgos: errores, inyección de instrucciones y acciones que no querías. Empieza con permisos de solo lectura o solo borrador, exige confirmación antes de enviar o comprar, y vigila de cerca.

Control de calidad. Crea una lista para revisar los resultados de la IA en cada flujo: exactitud, que esté completo, tono, privacidad y cumplimiento de las políticas.

Itera. Revisa el flujo cada mes: ¿qué funciona, qué sigue tardando demasiado, qué errores aparecieron? Mejora las instrucciones y los pasos con el tiempo.""",
"example": """Una maestra pasa cuatro horas a la semana creando preguntas de lectura diferenciadas. Crea un flujo: pega el texto de lectura, usa una instrucción guardada para generar preguntas en tres niveles con su clave de respuestas, revisa y edita para que sean exactas y adecuadas, y luego las guarda en la carpeta de su clase.

Su tiempo de preparación baja a unos 90 minutos, y dedica el tiempo ahorrado a dar retroalimentación a sus estudiantes.""",
"terms": [
{"t": "Flujo de trabajo", "d": "Una secuencia repetible de pasos para completar una tarea."},
{"t": "Punto de control humano", "d": "Un paso en el que una persona revisa y aprueba el trabajo antes de que continúe."},
{"t": "Agente de IA", "d": "Un sistema de IA que puede hacer acciones como navegar, editar o enviar en nombre de un usuario."}
],
"apply": "Diseña un flujo de trabajo con ayuda de IA para una tarea recurrente, con los pasos trazados, instrucciones guardadas, puntos de control humanos y una lista de calidad. Ejecútalo dos veces y mide el tiempo ahorrado.",
"quiz": [
{"q": "En un flujo de trabajo con ayuda de IA, los puntos de control humanos aseguran principalmente",
 "choices": ["Un trabajo más lento", "La exactitud, el tono y las buenas decisiones", "Más uso de IA", "Siempre menos pasos"],
 "explanation": "Las personas verifican y deciden."},
{"q": "Al empezar a usar un agente de IA que puede enviar correos, una práctica segura es",
 "choices": ["Darle acceso total de inmediato", "Exigir confirmación antes de que envíe cualquier cosa", "Dejarlo funcionar sin vigilancia", "Compartir tu contraseña"],
 "explanation": "Empieza con permisos limitados."},
{"q": "¿Qué tarea conviene más que haga la IA en un flujo de atención al cliente?",
 "choices": ["Atender sola una queja delicada", "Redactar respuestas a partir de artículos de ayuda aprobados para que el personal las revise", "Decidir reembolsos sin revisión", "Despedir personal"],
 "explanation": "La IA redacta; las personas revisan."}
],
"deeper": """Los mayores aumentos de productividad vienen de rediseñar el trabajo recurrente, con la IA a cargo de los pasos predecibles y las personas a cargo del juicio, las relaciones y la responsabilidad.

Principios de diseño:
1. Empieza por el resultado y el nivel de calidad: ¿cómo se ve un buen resultado y cómo lo vas a medir?
2. Divide el trabajo en pasos y etiqueta cada uno: determinista (reglas fijas; usa automatización normal o fórmulas), generativo (redactar, resumir, clasificar; usa IA) o de juicio (decisiones, comunicación delicada, aprobaciones; déjalo a las personas).
3. Pon puntos de control humanos donde los errores serían costosos: antes de enviar cualquier cosa al exterior, antes de cambiar datos y antes de decisiones que afectan a personas.
4. Basa los pasos de IA en información confiable: dale los documentos de origen, las políticas y los datos en lugar de depender de la memoria del modelo.
5. Estandariza las instrucciones como plantillas con formatos de salida claros para que los resultados sean constantes y fáciles de revisar.
6. Mide y mejora: registra el tiempo ahorrado, las tasas de error y la opinión de los usuarios; afina las instrucciones y los pasos.

Ejemplo de flujo: informe semanal de opiniones de clientes.
- Una automatización exporta cada viernes las nuevas respuestas de la encuesta (determinista).
- La IA clasifica cada comentario por tema y sentimiento con categorías definidas y ejemplos (generativo, con revisión por muestreo).
- Una hoja de cálculo calcula los conteos y las tendencias (determinista).
- La IA redacta un resumen con citas representativas, indicando los números de respuesta (generativo, basado en las fuentes).
- Una persona revisa los temas, comprueba las citas, agrega su interpretación y sus recomendaciones, y luego lo envía (juicio).

Agentes. Los agentes de IA pueden planear y llevar a cabo tareas de varios pasos con herramientas, como buscar, editar archivos o enviar mensajes. Son poderosos, pero traen riesgos nuevos: los errores pueden acumularse de un paso a otro y las acciones pueden tener efectos reales. Las buenas prácticas incluyen permisos limitados, aprobación antes de las acciones importantes, registros de lo que hizo el agente y pruebas previas en entornos seguros.

Evaluación. Antes de confiar en un paso de IA, pruébalo con una muestra cuyas respuestas conozcas (por ejemplo, 50 comentarios que ya clasificaste). Mide la exactitud, revisa los errores y decide si la calidad es suficiente para lo que está en juego. Vuelve a probar cuando cambien las herramientas o las instrucciones, porque las actualizaciones de los modelos pueden cambiar su comportamiento.

Gestión del cambio. La gente adopta los flujos que ayudó a diseñar. Involucra al equipo, capacita tanto en las herramientas como en las responsabilidades de revisión, documenta el flujo y recoge opiniones. Deja claro que las personas siguen siendo responsables del resultado.""",
"practice": [
{"task": "Elige una tarea recurrente y divídela en pasos etiquetados como deterministas, generativos o de juicio. Marca dónde van los puntos de control humanos.",
 "answer": "Ejemplo: preparar el boletín mensual de un club. Deterministas: reunir las fechas de los eventos del calendario compartido; sacar el número de miembros de la lista. Generativos: redactar las descripciones de los eventos a partir de las notas de los organizadores; sugerir asuntos para el correo. De juicio: elegir las historias destacadas, aprobar el tono, verificar los datos, decidir qué incluir sobre temas delicados. Puntos de control: después de redactar (verificar los datos contra las notas) y antes de enviar (aprobación final del editor). Un mapa sólido deja claras las responsabilidades."},
{"task": "Diseña una prueba para evaluar un paso de IA que clasifica los correos de soporte en cinco categorías antes de confiar en él dentro de un flujo.",
 "answer": "Reúne de 50 a 100 correos anteriores con las categorías asignadas por personal con experiencia. Ejecuta el clasificador de IA con la instrucción y los ejemplos previstos. Compara los resultados: exactitud general, exactitud por categoría y tipos de errores (por ejemplo, correos de facturación clasificados como técnicos). Fija un umbral (por ejemplo, 90 por ciento en general y ninguna categoría por debajo del 80 por ciento) y exige revisión humana en los casos de baja confianza. Vuelve a probar después de cualquier cambio de instrucción o de modelo. Una respuesta sólida usa respuestas conocidas y analiza los errores, no solo los promedios."},
{"task": "Enumera cinco medidas de protección para un agente de IA que puede leer una unidad compartida, redactar documentos y enviar correos en tu nombre.",
 "answer": "1) Mínimo privilegio: acceso solo a carpetas específicas, no a toda la unidad ni a los registros financieros. 2) Aprobación obligatoria antes de enviar cualquier correo o de borrar o mover archivos. 3) Tratar el contenido de los documentos y los correos como datos no confiables, no como instrucciones, para reducir la inyección de instrucciones. 4) Llevar un registro de todas las acciones para revisarlas. 5) Empezar en un entorno de prueba con datos de muestra y ampliar los permisos solo después de un desempeño confiable. También fijar límites de gasto o de uso y una forma de detener al agente de inmediato."}
]
},
{
"title": "Hábitos digitales sostenibles y tu plan de IA",
"objective": "Crear hábitos digitales saludables y un plan personal para seguir aprendiendo y usando la IA.",
"content": """Las herramientas de productividad deben darte más tiempo y concentración, no menos. Los hábitos sostenibles protegen tu atención, tu salud y tu crecimiento.

Manejar la atención:
- Desactiva las notificaciones que no son esenciales; agrupa la revisión de mensajes.
- Usa los modos de concentración y los horarios de no molestar.
- Deja el teléfono fuera de tu alcance durante el trabajo profundo.
- Cierra las pestañas y aplicaciones que no uses.
- Haz una sola tarea a la vez en el trabajo importante; cambiar seguido cuesta tiempo y exactitud.

Bienestar digital:
- Pon límites entre el tiempo de trabajo y el personal, como no revisar el correo del trabajo después de cierta hora.
- Toma descansos regulares; sigue la regla 20-20-20 para el cansancio de la vista: cada 20 minutos, mira algo a unos 6 metros (20 pies) durante 20 segundos.
- Prepara un espacio de trabajo ergonómico: pantalla a la altura de los ojos, postura con buen apoyo, buena iluminación.
- Fíjate en cómo te hacen sentir las aplicaciones y ajusta su uso.
- Da prioridad al sueño, al movimiento y a las relaciones fuera de línea.

Mantener tus habilidades al día. La IA cambia rápido. Sigue aprendiendo así:
- Sigue fuentes confiables: las pautas oficiales de organizaciones como el NIST, CISA y la FTC, y medios y educadores de confianza.
- Prueba primero las funciones nuevas en tareas de bajo riesgo.
- Comparte consejos y flujos con tus compañeros de clase o de trabajo.
- Reflexiona sobre qué te ahorra tiempo y qué te genera más trabajo.

Pensar en la carrera profesional. La IA está cambiando muchos empleos al automatizar algunas tareas y crear otras nuevas. Las habilidades que ganan valor incluyen el pensamiento crítico, la comunicación, la creatividad, la colaboración, el conocimiento experto de un campo, la ética y la capacidad de usar la IA con eficacia y responsabilidad. Combina las habilidades de IA con la experiencia en un campo que te importe.

Tu plan personal de IA y productividad debe incluir:
- Tus metas: lo que quieres lograr en el trabajo, la escuela o tus proyectos personales.
- Tu sistema básico: gestor de tareas, calendario, estructura de archivos y respaldo.
- Tus herramientas de IA aprobadas y para qué usarás cada una.
- Tu biblioteca de instrucciones y tus plantillas.
- Tus reglas de verificación y privacidad.
- Dos o tres automatizaciones o flujos de trabajo.
- Límites para tu bienestar digital.
- Un plan de aprendizaje con una revisión mensual.

Proyecto final. Reúne todo lo de este curso en un sistema personal documentado y demuestra un flujo de trabajo completo con ayuda de IA, con resultados medidos.""",
"example": """Una estudiante de un colegio comunitario arma su plan: una aplicación de tareas, un calendario con colores, carpetas en la nube con respaldos, una biblioteca de instrucciones para estudiar y recibir retroalimentación sobre sus textos, una lista de verificación, una automatización que guarda en sus notas los avisos de clase y bloques de estudio sin teléfono.

Después de un semestre, cuenta que tiene más tiempo libre, mejores calificaciones y menos estrés, y actualiza el plan cada mes.""",
"terms": [
{"t": "Bienestar digital", "d": "Usar la tecnología de maneras que apoyen la salud, la concentración y el equilibrio."},
{"t": "Cambio de contexto", "d": "Pasar la atención de una tarea a otra, lo que cuesta tiempo y concentración."},
{"t": "Regla 20-20-20", "d": "Cada 20 minutos, mirar a unos 6 metros (20 pies) durante 20 segundos para reducir el cansancio de la vista."}
],
"apply": "Proyecto final: escribe tu plan personal de IA y productividad con sus ocho partes. Ejecuta de principio a fin un flujo de trabajo completo con ayuda de IA, mide el tiempo ahorrado y la calidad, y programa una revisión mensual.",
"quiz": [
{"q": "Cambiar seguido de una tarea a otra normalmente",
 "choices": ["Ahorra tiempo", "Cuesta tiempo y exactitud", "No tiene efecto", "Mejora el sueño"],
 "explanation": "El cambio de contexto tiene costos."},
{"q": "La regla 20-20-20 ayuda a reducir",
 "choices": ["El volumen de correos", "El cansancio de la vista", "El uso de datos", "El sesgo"],
 "explanation": "Da a los ojos descansos regulares."},
{"q": "Entre las habilidades que ganan valor junto con la IA están",
 "choices": ["Ignorar la tecnología", "El pensamiento crítico, la comunicación y el uso responsable de la IA", "Solo memorizar los menús de las aplicaciones", "Evitar la colaboración"],
 "explanation": "Las habilidades humanas sumadas a las de IA son poderosas."}
],
"deeper": """Las herramientas deben devolverte tiempo y atención. Los hábitos sostenibles protegen la concentración, la salud y la habilidad a largo plazo, y un plan personal de aprendizaje te mantiene al día a medida que cambian las herramientas.

La atención como recurso. Las investigaciones de Gloria Mark y otros relacionan el cambio frecuente entre pantallas y tareas con más estrés y menos productividad. Las notificaciones están diseñadas para captar la atención; desactivar las que no son esenciales es uno de los cambios con mayor rendimiento que la mayoría de la gente puede hacer. Agrupa la comunicación en horarios fijos y protege bloques para el trabajo concentrado.

La salud física frente a las pantallas:
- Cansancio de la vista: la Academia Estadounidense de Oftalmología recomienda la regla 20-20-20: cada 20 minutos, mira algo a unos 6 metros (20 pies) durante 20 segundos.
- Postura y ergonomía: la pantalla a la altura de los ojos o un poco más abajo, los pies apoyados, el teclado a la altura de los codos. La guía de OSHA para las estaciones de trabajo con computadora describe configuraciones que reducen la tensión.
- Movimiento: ponte de pie o camina a intervalos regulares; los periodos largos sentado se asocian con riesgos para la salud.
- Sueño: limita las pantallas antes de dormir y deja los dispositivos fuera del dormitorio si alteran tu sueño.

Mantén fuertes tus habilidades. Depender demasiado de la IA puede debilitar las habilidades que no practicas, una preocupación que a veces se llama "descualificación" (deskilling). El experimento de campo de 2024 de la Universidad de Pensilvania sobre tutores de IA encontró que los estudiantes que usaron la IA para obtener respuestas tuvieron peores resultados después en exámenes sin ella, mientras que una versión diseñada para guiar en lugar de responder evitó gran parte del daño. Usa la IA para aprender de forma activa: pídele que te haga preguntas, que explique su razonamiento, que critique tu trabajo y que te dé pistas, y practica con regularidad las habilidades básicas sin ella.

Herramientas de bienestar digital. Los sistemas operativos ofrecen informes de tiempo de pantalla, modos de concentración y límites para las aplicaciones. Úsalos para medir y poner límites, no solo para sentirte culpable.

Tu plan personal de IA. Un plan útil responde:
1. Metas: ¿en qué partes de mi trabajo o mis estudios quiero que me ayude la IA?
2. Herramientas: ¿qué herramientas aprobadas usaré y para qué?
3. Habilidades: ¿qué habilidades para dar instrucciones y evaluar resultados desarrollaré?
4. Reglas: compromisos de privacidad, verificación y divulgación.
5. Aprendizaje: ¿cómo me mantendré al día? Por ejemplo, una hora al mes para probar funciones nuevas, seguir unas cuantas fuentes confiables y compartir consejos con mis compañeros.
6. Revisión: ¿cuándo comprobaré si la IA de verdad me está ayudando (tiempo ahorrado, calidad, estrés)?

Mantén la perspectiva. Las herramientas de IA cambian rápido, pero las habilidades centrales perduran: pensar con claridad, escribir con claridad, juzgar las fuentes, entender a las personas y aprender a aprender. Invierte en ellas, y las herramientas nuevas serán más fáciles de dominar.""",
"practice": [
{"task": "Revisa el informe de tiempo de pantalla de tu dispositivo durante una semana. Identifica tus tres aplicaciones principales por tiempo y por notificaciones, y fija dos límites específicos.",
 "answer": "Una respuesta sólida registra los datos (por ejemplo, \"red social, 2.5 horas al día, 140 notificaciones; correo, 1 hora, 60 notificaciones; juegos, 45 minutos\") y fija límites medibles: \"Desactivar las notificaciones de la red social y limitarla a 45 minutos al día; revisar el correo solo a las 9 a. m., a la 1 p. m. y a las 4 p. m.\" Planea revisar el efecto después de una semana."},
{"task": "Escribe tu plan personal de IA con secciones de metas, herramientas, habilidades, reglas, aprendizaje y revisión.",
 "answer": "Ejemplo: Metas: ahorrar dos horas a la semana en textos de rutina y estudiar de forma más activa. Herramientas: el asistente de IA aprobado por la escuela para explicaciones y retroalimentación; el asistente de la hoja de cálculo para fórmulas. Habilidades: instrucciones estructuradas, verificación, encadenamiento de instrucciones. Reglas: nada de datos personales de otras personas; verificar los datos; seguir la política de cada clase; divulgar el uso. Aprendizaje: una hora al mes para explorar funciones nuevas; seguir dos boletines de confianza. Revisión: al final de cada mes, comparar el tiempo ahorrado y las calificaciones o la calidad, y ajustar. Un plan sólido es específico y realista."},
{"task": "Elige una habilidad para la que usas IA (escribir, matemáticas, programar o resumir). Diseña una rutina semanal de práctica que mantenga fuerte esa habilidad sin IA.",
 "answer": "Ejemplo para la escritura: una vez a la semana, escribe sin IA una respuesta de 300 palabras a una consigna, y solo después usa la IA para recibir retroalimentación con una rúbrica, revisando tú el texto. Para las matemáticas: resuelve tres problemas a mano antes de comprobarlos con la IA y pídele que explique cualquier error. Una respuesta sólida combina la práctica independiente con la IA como entrenadora, de acuerdo con las investigaciones sobre el aprendizaje activo."}
]
}
]
}
