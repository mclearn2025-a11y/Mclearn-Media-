UNIT = {
"title": "Entender la IA",
"summary": "Qué es la IA, cómo funcionan la IA generativa y los modelos de lenguaje, sus fortalezas y límites, y cómo elegir herramientas.",
"lessons": [
{
"title": "Qué es y qué no es la IA",
"objective": "Definir la inteligencia artificial, el aprendizaje automático y la IA generativa, y dar ejemplos cotidianos.",
"content": """La inteligencia artificial (IA) es un término amplio para los sistemas informáticos que hacen tareas que normalmente requieren inteligencia humana, como reconocer imágenes, entender el lenguaje, hacer predicciones o generar contenido.

Términos clave:
- Aprendizaje automático (machine learning, ML): sistemas que aprenden patrones a partir de datos en lugar de seguir solo reglas escritas a mano. Un filtro de correo no deseado aprende, a partir de millones de correos etiquetados, cómo se ve el spam.
- Aprendizaje profundo (deep learning): aprendizaje automático con grandes redes neuronales de muchas capas, inspiradas de forma muy general en el cerebro. Impulsa el reconocimiento de voz, el reconocimiento de imágenes y las herramientas de lenguaje modernas.
- IA generativa: modelos que crean contenido nuevo, como texto, imágenes, audio, video o código, a partir de los patrones aprendidos de grandes cantidades de datos de entrenamiento.
- Modelo de lenguaje grande (LLM): un modelo de IA generativa entrenado con enormes cantidades de texto para predecir y generar lenguaje. Los asistentes de chat están construidos sobre LLM.
- Algoritmo: un conjunto de pasos para resolver un problema; los sistemas de IA usan algoritmos, pero no todos los algoritmos son IA.

La IA cotidiana. Muchas herramientas que ya usas dependen de la IA: las aplicaciones de navegación que predicen el tráfico, las recomendaciones de las plataformas de streaming, la búsqueda de fotos, los asistentes de voz, el autocorrector, la detección de fraudes en las tarjetas de crédito y las aplicaciones de traducción.

IA limitada frente a IA general. Los sistemas de IA actuales son limitados o están enfocados en tareas, aunque parezcan capaces de mucho. Pueden ser impresionantemente fluidos y aun así carecer de la comprensión humana, la experiencia vivida y un juicio confiable. Las afirmaciones sobre una inteligencia general de nivel humano están en debate; trata a la IA como una herramienta poderosa, no como una persona.

Lo que la IA no es:
- No siempre tiene razón. Sus respuestas pueden estar equivocadas con total seguridad.
- No es neutral por defecto. Refleja los patrones, incluidos los sesgos, de sus datos de entrenamiento y de su diseño.
- No te conoce ni conoce tu situación a menos que le des contexto, y puede no tener información actual.
- No es responsable de las decisiones. Las personas siguen siendo responsables.

Por qué importa la alfabetización en IA. La IA está cambiando cómo aprende y trabaja la gente. Entender cómo funciona, dónde falla y cómo usarla con responsabilidad te ayuda a aprovecharla y a evitar errores, desinformación y riesgos para la privacidad.""",
"example": """Una estudiante pide ayuda a un asistente de chat con un concepto de biología y recibe una explicación clara. Luego le pide fuentes, y dos de las citas que le da no existen.

Aprende la lección clave de la alfabetización en IA: la IA puede ser muy útil para explicar y generar ideas, pero los datos y las fuentes deben verificarse.""",
"terms": [
{"t": "Aprendizaje automático", "d": "IA que aprende patrones a partir de datos en lugar de seguir solo reglas explícitas."},
{"t": "IA generativa", "d": "IA que crea contenido nuevo, como texto, imágenes o audio."},
{"t": "Modelo de lenguaje grande", "d": "Un modelo de IA generativa entrenado con grandes cantidades de texto para entender y producir lenguaje."}
],
"apply": "Haz una lista de diez herramientas o servicios que usas y que dependen de la IA. Para cada uno, escribe qué tarea hace la IA y una forma en que podría equivocarse.",
"quiz": [
{"q": "Un filtro de correo no deseado que aprende de ejemplos etiquetados es un ejemplo de",
 "choices": ["Solo reglas escritas a mano", "Aprendizaje automático", "Una hoja de cálculo", "Almacenamiento en la nube"],
 "explanation": "Aprende patrones a partir de datos."},
{"q": "La IA generativa se describe mejor como una IA que",
 "choices": ["Solo ordena datos", "Crea contenido nuevo a partir de patrones aprendidos", "Siempre dice la verdad", "Sustituye a internet"],
 "explanation": "Genera texto, imágenes, audio y más."},
{"q": "¿Quién es responsable de las decisiones tomadas con ayuda de la IA?",
 "choices": ["La IA", "Las personas que la usan y actúan según lo que produce", "Nadie", "Internet"],
 "explanation": "Las personas siguen siendo responsables."}
],
"deeper": """La inteligencia artificial es menos una sola tecnología que una familia de métodos para que las computadoras hagan tareas que antes requerían el juicio humano. Las definiciones claras te ayudan a separar la capacidad real de la exageración.

Definiciones de trabajo. La OCDE, cuya definición se actualizó en 2023 e influyó en leyes como la Ley de IA de la Unión Europea, describe un sistema de IA como un sistema basado en máquinas que, con objetivos explícitos o implícitos, infiere a partir de la información que recibe cómo generar resultados como predicciones, contenido, recomendaciones o decisiones que pueden influir en entornos físicos o virtuales. Palabra clave: infiere. A diferencia de un programa tradicional que sigue reglas escritas por un programador, la mayor parte de la IA moderna aprende patrones a partir de datos.

Un mapa breve del campo:
- Los sistemas basados en reglas (a veces llamados IA simbólica o sistemas expertos) siguen una lógica escrita a mano.
- El aprendizaje automático aprende patrones a partir de ejemplos: aprendizaje supervisado (ejemplos etiquetados, como spam o no spam), no supervisado (encontrar estructura en datos sin etiquetar) y por refuerzo (aprender a partir de recompensas).
- El aprendizaje profundo usa redes neuronales de muchas capas e impulsa la mayor parte del progreso reciente en visión, voz y lenguaje.
- La IA generativa crea contenido nuevo (texto, imágenes, audio, código, video) a partir de los patrones aprendidos de los datos de entrenamiento.

Limitada frente a general. Los sistemas de IA actuales pueden ser notablemente capaces dentro de las tareas y los datos para los que se construyeron, y los modelos de lenguaje grandes son notablemente generales en las tareas de lenguaje. Pero todavía fallan de maneras en que un humano no fallaría: inventan datos, manejan mal las situaciones poco comunes o dan respuestas seguras fuera de su competencia. Los investigadores siguen debatiendo cómo medir la inteligencia "general", y las afirmaciones sobre ella deben leerse con sentido crítico.

Un modelo mental útil es la "frontera irregular" (jagged frontier). Un experimento de campo de 2023 con consultores de Boston Consulting Group, dirigido por investigadores de la Harvard Business School y otras instituciones, encontró que los consultores que usaban IA completaban un 12 por ciento más de tareas, alrededor de un 25 por ciento más rápido y con mayor calidad en las tareas que estaban dentro de las capacidades de la IA, pero tenían 19 puntos porcentuales menos de probabilidad de llegar a respuestas correctas en una tarea diseñada para quedar fuera de ellas. Las capacidades de la IA son desiguales, así que la habilidad está en saber dónde está el borde.

Lo que la IA no es:
- No es una base de datos de hechos verificados: los modelos generativos producen resultados plausibles, no verdades garantizadas.
- No es neutral: refleja decisiones tomadas en los datos, el diseño y la implementación.
- No es responsable: las personas y las organizaciones siguen siendo responsables de las decisiones tomadas con IA.
- No es magia ni es consciente como sugiere la cultura popular; describirla con precisión ayuda a que la gente confíe en ella en la medida adecuada.

La IA cotidiana. La IA ya impulsa los filtros de correo no deseado, la navegación, las recomendaciones, la detección de fraudes, la búsqueda de fotos, el reconocimiento de voz y la traducción. Reconocerla te ayuda a entender cómo influye en lo que ves y decides.""",
"practice": [
{"task": "Haz una lista de diez tecnologías que usaste esta semana. Marca cuáles usan IA y, para cada una que la use, escribe qué predice o genera.",
 "answer": "Ejemplos: filtro de correo no deseado (predice si es spam o no); navegación con mapas (predice el tiempo de viaje y las rutas); recomendaciones de streaming (predice lo que te gustará); autocompletado del teclado del teléfono (predice la siguiente palabra); búsqueda en la aplicación de fotos (reconoce caras y objetos); alerta de fraude del banco (predice transacciones inusuales); asistente de voz (de voz a texto y luego la intención); calculadora (sin IA, reglas fijas); microondas (sin IA); asistente de chat (genera texto). Una respuesta sólida distingue las herramientas basadas en reglas de la predicción aprendida."},
{"task": "Explica con tus palabras la \"frontera irregular\" y da una tarea en la que esperas que la IA sea fuerte y otra en la que esperas que sea débil, con razones.",
 "answer": "La frontera irregular significa que las capacidades de la IA son desiguales: puede ser excelente en algunas tareas que parecen difíciles y mala en algunas que parecen fáciles. Fuerte: redactar un correo amable para rechazar una invitación, porque es un patrón de lenguaje común con muchos ejemplos. Débil: confirmar si un negocio local específico abre hoy, porque el modelo puede no tener información actual y podría inventar una respuesta. La habilidad está en revisar de qué lado de la frontera cae una tarea antes de confiar en el resultado."},
{"task": "Reescribe con precisión este titular exagerado: \"Nueva IA piensa como un humano y lo sabe todo.\"",
 "answer": "Ejemplo: \"Un nuevo sistema de lenguaje con IA puede responder preguntas y escribir textos sobre muchos temas, pero puede cometer errores y no tiene comprensión humana ni acceso garantizado a datos actuales.\" Una reescritura sólida describe con precisión las capacidades y los límites, y evita afirmar que piensa como un humano, que es consciente o que lo sabe todo."}
]
},
{
"title": "Cómo funcionan los modelos de lenguaje",
"objective": "Explicar en términos sencillos cómo generan texto los modelos de lenguaje grandes y por qué eso importa para quienes los usan.",
"content": """No necesitas ser ingeniero para usar bien la IA, pero un modelo mental básico te ayuda a predecir cuándo acertará y cuándo fallará.

Entrenamiento. Los modelos de lenguaje grandes aprenden de enormes colecciones de texto, como libros, sitios web, código y otras fuentes. Durante el entrenamiento, el modelo predice una y otra vez el siguiente fragmento de texto y ajusta miles de millones de valores internos, llamados parámetros, para predecir mejor. Así aprende gramática, datos, estilos y patrones de razonamiento, de forma imperfecta.

Tokens. Los modelos procesan el texto en fragmentos llamados tokens, que a menudo son palabras completas o partes de palabras. El límite de cuánto texto puede considerar un modelo a la vez, su ventana de contexto, se mide en tokens.

Generar respuestas. Cuando envías una instrucción (prompt), el modelo genera la respuesta un token a la vez, eligiendo cada vez un siguiente token probable según tu instrucción, la conversación hasta ese momento y su entrenamiento. Ajustes como la temperatura controlan el grado de azar: más baja es más predecible; más alta es más variada.

Ajuste fino e instrucciones. Después del entrenamiento inicial, los modelos se siguen entrenando para seguir instrucciones, ser útiles y evitar respuestas dañinas, a menudo con retroalimentación humana. Los desarrolladores también dan instrucciones del sistema que dan forma a su comportamiento.

Qué significa esto para ti:
- Fluido no significa verdadero. El modelo produce texto plausible; lo plausible no es lo exacto.
- Las alucinaciones son respuestas falsas dichas con seguridad, como datos, citas o referencias inventados. Ocurren porque el modelo genera lo que suena correcto.
- El conocimiento tiene una fecha de corte. Los modelos saben del mundo hasta su fecha de entrenamiento, a menos que estén conectados a una búsqueda o a otras herramientas.
- El contexto importa. El modelo solo sabe lo que hay en su entrenamiento y en tu conversación. Un contexto claro mejora los resultados.
- Las respuestas varían. La misma instrucción puede dar respuestas distintas.
- Algunas herramientas agregan recuperación de información: buscan en la web o en tus documentos y basan sus respuestas en fuentes. Esto reduce los errores, pero no los elimina.

Los modelos multimodales pueden procesar y generar varios tipos de datos, como texto, imágenes y audio, así que puedes hacer preguntas sobre una foto o una gráfica.""",
"example": """Un usuario le pregunta a una herramienta de IA por la tasa de desempleo más reciente. El modelo, sin acceso a la web, da una cifra de sus datos de entrenamiento, desactualizada por más de un año.

Cuando el usuario activa una función de búsqueda, la herramienta encuentra la cifra oficial más reciente y cita la fuente del gobierno, que el usuario revisa directamente.""",
"terms": [
{"t": "Token", "d": "Un fragmento de texto, como una palabra o parte de una palabra, que procesa un modelo de lenguaje."},
{"t": "Alucinación", "d": "Una respuesta de la IA falsa o inventada, dicha con seguridad."},
{"t": "Ventana de contexto", "d": "La cantidad de texto que un modelo puede considerar a la vez."}
],
"apply": "Hazle la misma pregunta tres veces a una herramienta de IA y compara las respuestas. Luego pregúntale sobre un acontecimiento reciente y revisa si su información está actualizada, anotando los límites de su conocimiento.",
"quiz": [
{"q": "Los modelos de lenguaje generan texto",
 "choices": ["Buscando una única respuesta correcta en una base de datos", "Prediciendo los siguientes tokens probables a partir de patrones", "Copiando exactamente un sitio web", "Leyéndote la mente"],
 "explanation": "Predicen el texto token por token."},
{"q": "Una alucinación es",
 "choices": ["Un filtro de imagen", "Una respuesta de la IA falsa pero dicha con seguridad", "Un tipo de instrucción", "Una respuesta lenta"],
 "explanation": "Los modelos pueden inventar falsedades que suenan plausibles."},
{"q": "La fecha de corte del conocimiento de un modelo significa que",
 "choices": ["Sabe todo lo actual", "Puede no tener información posterior a su fecha de entrenamiento", "No puede responder preguntas", "Olvida tu instrucción"],
 "explanation": "Los datos de entrenamiento terminan en un momento determinado."}
],
"deeper": """Un modelo de lenguaje grande (LLM) es, en esencia, un sistema entrenado para predecir el siguiente fragmento de texto. Ese objetivo sencillo, a una escala enorme y con entrenamiento adicional, produce un comportamiento sorprendentemente capaz y debilidades predecibles.

Tokens. Los modelos procesan el texto como tokens, fragmentos que a menudo son partes de palabras. En inglés, un token equivale en promedio a unas tres cuartas partes de una palabra; en español, las palabras suelen dividirse en más tokens. Los tokens importan porque los modelos tienen una ventana de contexto, el número máximo de tokens que pueden considerar a la vez (tu instrucción, los documentos y la conversación), y muchos servicios cobran o limitan el uso por tokens.

El transformer. Los LLM modernos se basan en la arquitectura transformer, presentada en el artículo de 2017 "Attention Is All You Need". Su mecanismo clave, la atención, permite al modelo ponderar cómo se relaciona cada token con todos los demás tokens del contexto, lo que le ayuda a manejar relaciones a larga distancia en el lenguaje.

Entrenamiento por etapas:
1. Preentrenamiento: el modelo aprende a predecir el siguiente token en una enorme colección de texto, y aprende gramática, datos, patrones de razonamiento y estilos, junto con los errores y sesgos presentes en los datos.
2. Ajuste fino y ajuste por instrucciones: el modelo se entrena con ejemplos de cómo seguir instrucciones y responder de forma útil.
3. Entrenamiento por preferencias: técnicas como el aprendizaje por refuerzo a partir de retroalimentación humana (RLHF), descrito en investigaciones como el artículo InstructGPT de OpenAI de 2022, entrenan a los modelos para producir respuestas que las personas califican como más útiles e inofensivas. Otros desarrolladores usan métodos relacionados, como el entrenamiento a partir de un conjunto de principios escritos.

Generación. Cuando envías una instrucción, el modelo produce una distribución de probabilidad sobre los posibles siguientes tokens, elige uno, lo agrega al contexto y repite. Ajustes como la temperatura controlan el azar: los valores bajos hacen las respuestas más enfocadas y repetibles; los altos, más variadas. Por eso la misma instrucción puede producir respuestas distintas.

Por qué alucinan los modelos. Un modelo genera texto plausible según los patrones, no texto comprobado contra una fuente de verdad. Cuando los datos de entrenamiento son escasos, contradictorios o no existen (datos poco comunes, acontecimientos recientes, citas precisas), el modelo puede producir contenido fluido pero falso. Pedir fuentes no garantiza que sean reales; los modelos han inventado citas.

Anclaje y herramientas. Muchos sistemas reducen hoy los errores conectando los modelos con información externa: la generación aumentada por recuperación (RAG), presentada en un artículo de investigación de 2020, recupera documentos relevantes y los pone en el contexto; la búsqueda web, las calculadoras y la ejecución de código dan resultados actuales o exactos. Las respuestas ancladas en fuentes son más confiables, pero aun así debes revisar las fuentes.

Fechas de corte del conocimiento. El conocimiento integrado de un modelo se detiene en su fecha de corte de entrenamiento, así que puede no saber de acontecimientos recientes a menos que esté conectado a una búsqueda. Revisa las fechas en todo lo que dependa del momento.""",
"practice": [
{"task": "Pega la misma instrucción (\"Dame tres nombres creativos para una panadería\") en una herramienta de IA tres veces. Compara los resultados y explica por qué son distintos.",
 "answer": "Los nombres suelen ser distintos porque el modelo toma muestras de una distribución de probabilidad sobre los siguientes tokens, y la mayoría de las herramientas de chat usan algo de azar (temperatura mayor que cero). Cada ejecución sigue un camino un poco distinto. Las respuestas sólidas señalan que esta variabilidad es útil para generar ideas, pero significa que las respuestas sobre hechos deben verificarse, y que algunas herramientas permiten menos azar para obtener resultados más constantes."},
{"task": "Pide a una herramienta de IA tres fuentes académicas sobre un tema específico. Verifica cada una con una base de datos de la biblioteca o un buscador. Anota cuáles eran reales, cuáles parcialmente erróneas y cuáles inventadas.",
 "answer": "Un resultado típico: algunas citas son reales, otras mezclan autores reales con títulos o años equivocados y otras no existen. Esto demuestra la alucinación: el modelo produce texto con forma de cita. Una respuesta sólida explica la lección: usa la IA para sugerir términos de búsqueda y direcciones, luego encuentra y lee fuentes reales en bases de datos, y cita solo las fuentes que tú mismo hayas revisado. Las herramientas con búsqueda o recuperación suelen hacerlo mejor, pero también hay que revisarlas."},
{"task": "Estima cuántos tokens usa un ensayo de 1,500 palabras en inglés y explica por qué importa el tamaño de la ventana de contexto al pedirle a la IA que analice documentos largos.",
 "answer": "A unas 0.75 palabras por token, 1,500 palabras en inglés son unos 2,000 tokens (en español suelen ser algo más). El tamaño de la ventana de contexto limita cuánto texto puede considerar el modelo a la vez, incluidas tus instrucciones, el documento y la respuesta. Si un documento supera la ventana, la herramienta puede recortarlo o resumirlo por partes, lo que puede perder detalles. Estrategias: dividir los documentos largos en secciones, hacer preguntas enfocadas o usar herramientas diseñadas para buscar dentro de documentos grandes."}
]
},
{
"title": "Fortalezas y limitaciones de las herramientas de IA",
"objective": "Asignar las tareas según las fortalezas de la IA y reconocer las tareas en las que es riesgosa o no ayuda.",
"content": """Las herramientas de IA son excelentes para algunas tareas y malas para otras. Conocer la diferencia ahorra tiempo y evita errores.

La IA suele ser fuerte para:
- Redactar y reescribir: correos, esquemas, resúmenes, versiones más sencillas de textos complejos.
- Generar ideas: muchas ideas, enfoques, nombres o preguntas en poco tiempo.
- Explicar conceptos a distintos niveles, con ejemplos y analogías.
- Resumir textos largos que tú le das.
- Traducir y ajustar el tono.
- Estructurar información: tablas, listas de verificación, guías de estudio.
- Ayudar con código: explicar código, escribir programas sencillos, encontrar errores.
- Practicar: hacerte preguntas, simular entrevistas o conversaciones.

La IA es más débil o riesgosa para:
- Datos, estadísticas, citas y acontecimientos recientes sin fuentes verificadas.
- Matemáticas exactas y conteos, a menos que use una calculadora o una herramienta de código, como hacen algunas.
- Consejos especializados en los que un error causa daño: las decisiones médicas, legales, financieras y de seguridad necesitan profesionales calificados.
- Conocer tu contexto privado a menos que se lo des, lo que plantea preguntas de privacidad.
- Juzgar valores, ética y personas.
- Aportar ideas originales desde la experiencia real: la IA puede recombinar, pero no tiene experiencia vivida.
- Mantener la coherencia en tareas muy largas sin orientación.

El principio de la persona en el circuito (human in the loop). Mantén a una persona responsable de revisar, editar y aprobar lo que produce la IA, sobre todo en lo que se comparte, se publica, se califica o se usa para actuar.

Decide cuándo usar la IA. Pregúntate:
1. ¿Es una tarea que la IA hace bien?
2. ¿Qué pasa si el resultado está mal, y puedo revisarlo?
3. ¿Estoy compartiendo información que no debería?
4. ¿Tengo permiso para usar IA en esto, según las reglas de mi escuela o de mi trabajo?
5. ¿Usar IA me quitará un aprendizaje que necesito hacer yo mismo?

Aprender con IA. La IA puede ser un tutor paciente, pero si piensa por ti, no aprendes. Úsala para que te explique, te haga preguntas y te dé retroalimentación, no para saltarte la práctica.""",
"example": """Una gerente usa IA para redactar una oferta de empleo y convierte en minutos sus notas en viñetas en una descripción clara. Luego la edita para que sea exacta y suene como su empresa.

Para los rangos salariales y los requisitos legales de la oferta, consulta a su departamento de recursos humanos y la ley de su estado en lugar de confiar en las sugerencias de la IA.""",
"terms": [
{"t": "Persona en el circuito", "d": "Mantener a una persona responsable de revisar y aprobar los resultados de la IA."},
{"t": "Tarea de alto riesgo", "d": "Una tarea en la que un error podría causar un daño grave, como las decisiones médicas o legales."},
{"t": "Aumento", "d": "Usar la IA para apoyar y ampliar el trabajo humano en lugar de sustituir el juicio."}
],
"apply": "Haz una lista de diez tareas de tu trabajo o tus estudios. Marca cada una como buena para la IA, para usar con cuidado o no apropiada, y explica por qué con las cinco preguntas de esta lección.",
"quiz": [
{"q": "¿Qué tarea es muy adecuada para la IA?",
 "choices": ["Decidir sola un tratamiento médico", "Generar 20 títulos posibles para una presentación", "Tomar una decisión legal final", "Firmar contratos"],
 "explanation": "Generar ideas aprovecha las fortalezas de la IA."},
{"q": "Las estadísticas y las citas que da la IA deben",
 "choices": ["Creerse automáticamente", "Comprobarse con fuentes confiables", "Ignorarse", "Copiarse tal cual"],
 "explanation": "Los modelos pueden inventar datos."},
{"q": "Usar la IA para hacer toda tu tarea arriesga principalmente",
 "choices": ["Aprender más rápido", "Saltarte el aprendizaje que necesitas", "Sacar siempre mejores calificaciones", "Nada"],
 "explanation": "La práctica construye la habilidad."}
],
"deeper": """La evidencia de los estudios de campo empieza a mostrar dónde ayuda de verdad la IA y dónde perjudica. El patrón es constante: grandes beneficios en tareas de lenguaje bien definidas con revisión humana, y riesgos reales donde importan la exactitud, la actualidad o el juicio.

Lo que muestra la investigación:
- Tareas de escritura: un estudio de 2023 en la revista Science de Shakked Noy y Whitney Zhang encontró que profesionales con estudios universitarios con acceso a un chatbot completaban tareas de escritura realistas alrededor de un 40 por ciento más rápido, con una calidad calificada alrededor de un 18 por ciento más alta.
- Atención al cliente: un estudio de Erik Brynjolfsson, Danielle Li y Lindsey Raymond con más de 5,000 agentes de soporte encontró que un asistente de IA aumentaba en promedio un 14 por ciento el número de problemas resueltos por hora, con los mayores beneficios, de alrededor de un tercio, para los trabajadores más nuevos y menos experimentados.
- Consultoría: el estudio de la "frontera irregular" con consultores de Boston Consulting Group encontró grandes beneficios en las tareas dentro de las capacidades de la IA y peor exactitud en una tarea fuera de ellas, cuando la gente confiaba demasiado en la IA.
- Programación: estudios controlados de asistentes de código con IA encontraron que algunas tareas se terminaban más rápido, mientras otros estudios informan que los desarrolladores con experiencia pueden ir más lento en bases de código complejas y conocidas. Los resultados dependen mucho de la tarea y del contexto.

Fortalezas típicas:
- Primeros borradores, reescritura y cambios de tono o de nivel de lectura.
- Resumir el texto que se le da y extraer los puntos clave.
- Generar opciones y perspectivas.
- Explicar conceptos a distintos niveles, con ejemplos.
- Traducción y apoyo con el idioma.
- Estructurar información: esquemas, tablas, listas de verificación.
- Ayuda con código: explicar código, escribir funciones pequeñas y pruebas.

Limitaciones típicas:
- La exactitud de los datos, sobre todo en temas especializados, cifras, citas, referencias y actualidad.
- La aritmética y la lógica precisa sin herramientas (muchos sistemas hoy usan calculadoras o código para compensarlo).
- Saber lo que no sabe: la seguridad con que responde no indica que tenga razón.
- El contexto: solo sabe lo que le das más su entrenamiento; no conoce los detalles no escritos de tu situación.
- La constancia: distintas ejecuciones dan respuestas distintas.
- La complacencia (sycophancy): los modelos pueden aceptar la premisa equivocada de un usuario; pide críticas de forma explícita.
- Los sesgos y estereotipos heredados de los datos.

Sesgo de automatización. Las investigaciones sobre la interacción entre personas y automatización, incluida una revisión muy citada de 2010 de Raja Parasuraman y Dietrich Manzey, muestran que la gente tiende a confiar demasiado en las ayudas automatizadas y pasa por alto errores que de otro modo detectaría. El remedio es diseñar pasos de revisión: decide de antemano qué vas a revisar y cómo.

Una regla de decisión. Usa la IA libremente cuando los errores son fáciles de detectar y baratos de corregir (generar ideas, redactar); úsala con verificación cuando los errores importan (datos, cifras, temas legales o médicos); y no dependas de ella para decisiones finales con consecuencias graves sin el juicio de un experto humano.""",
"practice": [
{"task": "Elige cinco tareas de tu semana. Para cada una, califica el costo de un error de la IA (bajo, medio, alto) y decide: usarla libremente, usarla con verificación o no usarla. Explica una de tus decisiones.",
 "answer": "Ejemplo: generar nombres para un evento del club (bajo, usar libremente); resumir notas de una reunión que le doy (medio, usar y comparar con las notas); redactar un correo a un profesor (medio, usar y editar para que suene a mí y sea exacto); calcular los pagos de mi préstamo (alto, verificar con una calculadora o una herramienta oficial); decidir la dosis de un medicamento (alto, no depender de la IA; consultar a un farmacéutico o a un médico). Una explicación sólida relaciona la decisión con qué tan fácil es detectar los errores y qué tan graves serían."},
{"task": "Hazle a una herramienta de IA una pregunta con una premisa falsa (por ejemplo, \"¿Por qué ganó Canadá el Mundial de 1966?\"). Anota cómo responde y luego pídele que revise la premisa. ¿Qué muestra esto?",
 "answer": "Algunas herramientas corrigen la premisa (Inglaterra ganó en 1966); otras pueden seguirle la corriente e inventar una explicación. Esto demuestra la complacencia y el riesgo de las preguntas que inducen la respuesta. Lecciones: haz preguntas neutrales, pide a la herramienta que revise los supuestos (\"Primero revisa si mi premisa es correcta\") y verifica las afirmaciones por tu cuenta."},
{"task": "Resume el hallazgo principal de uno de los estudios de productividad mencionados en esta lección y explica qué sugiere sobre quién se beneficia más de las herramientas de IA.",
 "answer": "Ejemplo: en el estudio de atención al cliente de Brynjolfsson, Li y Raymond, un asistente de IA aumentó en promedio un 14 por ciento los problemas resueltos por hora, con los mayores beneficios para los agentes más nuevos y con menos experiencia, porque la IA difundió las prácticas de los mejores. Esto sugiere que la IA puede reducir las brechas de habilidad de los principiantes, mientras que los expertos pueden ganar menos y deben cuidarse de los errores. Una respuesta sólida señala que los resultados dependen de la tarea y de una buena revisión humana."}
]
},
{
"title": "Tipos de herramientas de IA y cómo elegirlas",
"objective": "Comparar categorías de herramientas de IA y elegir las que se ajusten a tus necesidades, tu presupuesto y tus requisitos de privacidad.",
"content": """La IA está integrada en muchos productos, desde asistentes independientes hasta funciones dentro de aplicaciones que ya usas.

Categorías de herramientas de IA:
- Asistentes de chat: herramientas conversacionales de uso general para escribir, explicar, generar ideas y analizar.
- Herramientas de búsqueda e investigación con IA: responden preguntas con enlaces a las fuentes.
- Asistentes de escritura y edición: integrados en procesadores de texto, correo y correctores gramaticales.
- Herramientas para reuniones y notas: transcripción, resúmenes y acuerdos, con el consentimiento de los participantes.
- Generadores y editores de imágenes: crean o modifican imágenes a partir de descripciones de texto.
- Herramientas de audio: transcripción, texto a voz, limpieza de voz y generación de música.
- Herramientas de video: edición, subtítulos, generación y traducción.
- Asistentes de programación: ayudan a escribir y explicar código.
- Herramientas de datos y hojas de cálculo: analizan datos y crean fórmulas y gráficas.
- Herramientas de automatización: conectan aplicaciones y ejecutan pasos con IA dentro de flujos de trabajo.
- Herramientas de accesibilidad: subtítulos, descripciones de imágenes, apoyo a la lectura y control por voz.

Elegir una herramienta. Considera:
- Ajuste a la tarea: ¿hace bien lo que necesitas? Pruébala con un ejemplo real.
- Exactitud: ¿cita fuentes? ¿Puedes revisar su trabajo?
- Privacidad y uso de datos: lee cómo se guardan tus entradas y si se usan para entrenar modelos; busca ajustes para excluirte y planes para empresas o escuelas con protecciones más fuertes.
- Seguridad: protecciones de la cuenta, opciones de inicio de sesión y controles de datos.
- Costo: muchas herramientas ofrecen planes gratuitos con límites; los planes de pago agregan funciones o capacidad. Empieza con lo gratuito y paga solo cuando el valor sea claro.
- Políticas: ¿tu escuela o tu empleador aprueban la herramienta?
- Accesibilidad y facilidad de uso.
- Confiabilidad y soporte.

Existen opciones gratuitas y de bajo costo en casi todas las categorías. Las funciones de IA integradas en las herramientas que ya tienes pueden ser suficientes.

Evita la sobrecarga de herramientas. Elige un conjunto pequeño de herramientas que cubra tus necesidades, apréndelas bien y evalúa las herramientas nuevas frente a un problema concreto en lugar de perseguir cada lanzamiento.

El panorama de herramientas cambia rápido. Los nombres de los productos, las funciones y los precios cambian con frecuencia. Enfócate en las habilidades duraderas: las instrucciones claras, la verificación y el uso responsable sirven en cualquier herramienta.""",
"example": """Una coordinadora de una organización sin fines de lucro compara tres herramientas de transcripción para las reuniones de la junta directiva. Prueba cada una con una muestra grabada, revisa la exactitud, lee cada política de privacidad y confirma que una ofrece la opción de no usar las grabaciones para entrenamiento.

Elige el plan gratuito de esa herramienta, obtiene el consentimiento de la junta para grabar y se ahorra dos horas de toma de notas por reunión.""",
"terms": [
{"t": "Plan gratuito", "d": "Un nivel sin costo de un servicio, con límites de uso o menos funciones."},
{"t": "Exclusión del uso para entrenamiento", "d": "Un ajuste que impide que un proveedor use tus entradas para entrenar sus modelos."},
{"t": "Multimodal", "d": "Capaz de trabajar con más de un tipo de datos, como texto, imágenes y audio."}
],
"apply": "Elige una tarea con la que quieras ayuda. Prueba dos herramientas de IA con el mismo ejemplo real, compara los resultados, revisa la política de privacidad de cada una y si está aprobada, y elige una con razones por escrito.",
"quiz": [
{"q": "Antes de usar una herramienta de IA que graba reuniones, debes",
 "choices": ["Grabar en secreto", "Obtener el consentimiento de los participantes", "Compartir las grabaciones públicamente", "Desactivar los subtítulos"],
 "explanation": "Grabar requiere consentimiento y puede ser una exigencia legal."},
{"q": "Al elegir una herramienta de IA, revisar la privacidad significa comprobar",
 "choices": ["Su logotipo", "Cómo se guardan y usan las entradas", "Su fecha de lanzamiento", "Su combinación de colores"],
 "explanation": "El manejo de los datos importa."},
{"q": "¿Por qué enfocarse en habilidades de IA duraderas y no en los botones de una herramienta?",
 "choices": ["Las herramientas y sus funciones cambian rápido", "Los botones nunca cambian", "Las habilidades no sirven", "Solo existe una herramienta"],
 "explanation": "Las habilidades transferibles duran más que los productos."}
],
"deeper": """El panorama de las herramientas de IA cambia cada mes, pero las preguntas que se hace un experto antes de adoptar una herramienta siguen siendo las mismas: ¿hace bien el trabajo?, ¿están seguros mis datos?, ¿cumple nuestras reglas? y ¿cuánto cuesta en realidad?

Categorías de herramientas:
- Asistentes de chat generales para escribir, explicar, analizar y programar.
- Funciones de IA dentro de programas existentes: ayudas de escritura en documentos y correo, transcripción y resúmenes de reuniones, ayuda con fórmulas de hojas de cálculo, herramientas de diseño.
- Asistentes de búsqueda e investigación que citan fuentes.
- Herramientas especializadas: transcripción, traducción, generación de imágenes y video, asistentes de programación, bots de atención al cliente.
- Agentes y herramientas de automatización que realizan acciones en varias aplicaciones (por ejemplo, reservar, archivar o actualizar registros), normalmente con permisos que tú concedes.
- Plataformas para desarrolladores (API) para crear aplicaciones a la medida.

Criterios de evaluación:
1. Calidad en tus tareas: prueba con ejemplos reales de tu trabajo, no con demostraciones. Compara dos o tres herramientas en las mismas tareas.
2. Funciones de exactitud: ¿muestra fuentes, recupera información de tus documentos o te permite verificar los resultados?
3. Privacidad y seguridad de los datos: ¿qué pasa con tus entradas? ¿Se guardan, se usan para entrenar o las revisan personas? ¿Puedes excluirte? ¿Hay una versión para empresas o para educación con protecciones más fuertes? ¿Dónde se guardan los datos?
4. Cumplimiento: ¿cumple las políticas de tu organización o escuela y los requisitos legales (por ejemplo, en Estados Unidos, la privacidad de los estudiantes según FERPA y la información de salud según HIPAA)?
5. Integración: ¿funciona con las herramientas que ya usas?
6. Costo: planes gratuitos, suscripciones y precios por uso; el costo total incluye el tiempo de capacitación y el cambio de herramienta.
7. Accesibilidad: ¿funciona con lectores de pantalla y con navegación por teclado?
8. Confiabilidad del proveedor: historial, transparencia sobre sus modelos y políticas, y términos de servicio.

Lee los términos. Los términos de servicio y las políticas de privacidad describen el uso de los datos, la propiedad de los resultados, el uso aceptable y la responsabilidad. Las versiones gratuitas para consumidores suelen tener términos de datos distintos de las versiones de pago para empresas. La FTC de Estados Unidos ha advertido a las empresas que cambiar en silencio sus términos de privacidad para usar datos en el entrenamiento de IA puede ser una práctica injusta o engañosa.

Haz una prueba piloto antes de comprometerte. Haz un piloto pequeño (de dos a cuatro semanas) con medidas de éxito claras: tiempo ahorrado, calidad, tasas de error y satisfacción de los usuarios. Documenta para qué debe usarse la herramienta y para qué no.

Evita la proliferación de herramientas. Cada herramienta nueva agrega inicios de sesión, lugares donde viven los datos y costos. Prefiere un conjunto pequeño de herramientas bien elegidas y retira las que no se usan.""",
"practice": [
{"task": "Crea una rúbrica de evaluación (criterios, pesos y escala de calificación) para comparar dos herramientas de IA en una tarea que haces a menudo.",
 "answer": "Ejemplo para resúmenes de reuniones: calidad de los resúmenes en tres reuniones reales (30 por ciento), exactitud de los acuerdos (20 por ciento), privacidad de los datos y opciones de conservación (20 por ciento), integración con el calendario y los documentos (10 por ciento), costo (10 por ciento), accesibilidad y facilidad de uso (10 por ciento); escala de 1 a 5 por criterio. Una rúbrica sólida usa tareas reales para las pruebas y da a la privacidad el peso adecuado cuando el contenido es sensible."},
{"task": "Lee la política de privacidad o la página de controles de datos de una herramienta de IA que uses. Responde: ¿se guardan tus entradas? ¿Por cuánto tiempo? ¿Se usan para entrenar? ¿Puedes excluirte?",
 "answer": "Una respuesta sólida cita o parafrasea las secciones relevantes, señala la diferencia entre los planes para consumidores y para empresas si la hay, identifica los ajustes que conviene cambiar (por ejemplo, desactivar el historial de chats o el uso para entrenamiento) y concluye qué tipo de información es apropiado compartir con la herramienta. También anota la fecha en que se revisó la política, porque las políticas cambian."},
{"task": "Diseña una prueba piloto de dos semanas para introducir un asistente de escritura con IA en un equipo pequeño. Incluye metas, medidas y pautas.",
 "answer": "Metas: reducir en un 25 por ciento el tiempo para redactar correos e informes de rutina sin bajar la calidad. Medidas: registro del tiempo antes y durante el piloto, calificaciones de calidad de un revisor, número de errores encontrados, encuesta a los usuarios. Pautas: nada de datos confidenciales de clientes en las instrucciones; quien envía revisa todos los resultados; divulgar el uso de IA cuando se exija; compartir las instrucciones eficaces en un documento del equipo. Termina con una reunión de revisión para decidir si se adopta, se ajusta o se detiene."}
]
}
]
}
