UNIT = {
"title": "Habilidades para dar instrucciones (prompting)",
"summary": "Fundamentos de las instrucciones, instrucciones estructuradas con contexto y ejemplos, iteración y encadenamiento, y patrones de instrucciones para tareas comunes.",
"lessons": [
{
"title": "Fundamentos de las instrucciones",
"objective": "Escribir instrucciones claras que indiquen la tarea, el contexto, el público y el formato deseado.",
"content": """Una instrucción (prompt) es la indicación o la pregunta que le das a una herramienta de IA. Las instrucciones claras dan mejores resultados, igual que las indicaciones claras ayudan a un asistente humano.

Elementos de una instrucción sólida:
- Tarea: lo que quieres que se haga, con un verbo de acción: resume, redacta, explica, compara, enumera, reescribe.
- Contexto: la información de fondo que necesita la IA, como tu situación, tu meta y tus limitaciones.
- Público: para quién es el resultado: un niño de 10 años, un reclutador, un concejo municipal.
- Formato: cómo debe verse el resultado: tres viñetas, una tabla con las columnas X y Y, un correo de 150 palabras.
- Tono y estilo: amable, formal, conciso, motivador.
- Restricciones: límites de extensión, qué incluir o evitar, nivel de lectura.

Compara:
- Débil: Escribe sobre el cambio climático.
- Sólida: Explica tres causas principales del cambio climático para una clase de ciencias de primero de secundaria (séptimo grado), en lenguaje sencillo, como una lista con viñetas y un ejemplo cotidiano para cada una. Que tenga menos de 200 palabras.

Consejos:
- Sé específico más que breve. Los detalles extra suelen ayudar.
- Di lo que quieres, no solo lo que no quieres.
- Dale un papel a la IA cuando sea útil: Actúa como un tutor de matemáticas paciente o Eres editor de un periódico local. Los papeles fijan expectativas, pero no agregan experiencia real.
- Pide que te haga preguntas: Antes de responder, hazme las preguntas que necesites para dar una buena respuesta.
- Divide las tareas complejas en pasos.

Da el material de origen. Cuando pidas resumir, editar o responder preguntas sobre un documento, pega o adjunta el texto en lugar de depender de la memoria de la IA. Quita antes la información privada.

Revisa el resultado. Lee con sentido crítico: ¿responde a la pregunta, se ajusta al público y contiene errores? Luego afínalo.

Dar instrucciones es una conversación. Tu primera instrucción rara vez da el resultado perfecto. Las instrucciones de seguimiento, como Hazlo más corto o Agrega un ejemplo sobre pequeños negocios, mejoran los resultados rápidamente.""",
"example": """La dueña de una panadería pequeña escribe primero: Escribe una publicación para redes sociales. El resultado es genérico.

Lo intenta de nuevo: Escribe un texto para Instagram de mi panadería que anuncie nuestro nuevo pan de calabaza, disponible solo los sábados. Público: familias de la zona. Tono: cálido y divertido. Menos de 60 palabras, con una pregunta que invite a comentar y tres hashtags relevantes. El nuevo texto queda listo para publicar con un pequeño ajuste.""",
"terms": [
{"t": "Instrucción (prompt)", "d": "La indicación o la entrada que se le da a una herramienta de IA."},
{"t": "Contexto", "d": "La información de fondo que ayuda a una IA a producir una respuesta pertinente."},
{"t": "Formato de salida", "d": "La estructura que se pide para una respuesta, como una lista, una tabla o un número de palabras."}
],
"apply": "Escribe una instrucción débil y una sólida para tres tareas reales que tengas. Incluye en cada instrucción sólida la tarea, el contexto, el público, el formato, el tono y las restricciones, y compara los resultados.",
"quiz": [
{"q": "¿Qué instrucción es la más sólida?",
 "choices": ["Escribe un correo", "Escribe un correo amable de 100 palabras a mi casero para pedirle que arregle el fregadero que gotea antes del viernes", "Un correo, por favor", "Haz algo bueno"],
 "explanation": "Da la tarea, el destinatario, el tono, la extensión y los detalles."},
{"q": "Darle un papel a la IA, como Actúa como tutor, principalmente",
 "choices": ["Le da credenciales reales", "Fija expectativas sobre el estilo y el enfoque", "Hace que siempre acierte", "Elimina los riesgos de privacidad"],
 "explanation": "Los papeles dan forma a las respuestas, pero no agregan experiencia real."},
{"q": "Al pedirle a la IA que resuma un informe, lo mejor es",
 "choices": ["Darle solo el título", "Darle el texto del informe, sin los datos privados", "Pedirle que adivine", "No leer el resumen"],
 "explanation": "El texto de origen da una base al resumen."}
],
"deeper": """Las buenas instrucciones se leen como un buen encargo a un colega capaz que no sabe nada de tu situación. Las guías de instrucciones de los propios desarrolladores de IA, como Anthropic, OpenAI y Google, coinciden en el mismo consejo central: sé claro y específico, da contexto, muestra ejemplos y di qué formato quieres.

Los elementos, en orden de impacto:
1. Tarea: un verbo y un objeto claros. "Escribe", "resume", "compara", "critica", "reescribe".
2. Contexto: quién eres, quién es el público, para qué lo necesitas y cualquier antecedente que el modelo no pueda saber. La falta de contexto es la causa más común de las respuestas genéricas.
3. Material de entrada: pega el texto, los datos o las notas reales con los que se debe trabajar, bien separados (por ejemplo, con encabezados o etiquetas como <notas> ... </notas>).
4. Restricciones: extensión, tono, nivel de lectura, qué incluir o evitar.
5. Formato de salida: viñetas, una tabla con columnas con nombre, un correo con asunto, JSON.
6. Ejemplos: una o dos muestras de cómo se ve un buen resultado.
7. Criterios de éxito: cómo vas a juzgar la respuesta.

Di qué hacer, no solo qué no hacer. "Escribe en lenguaje sencillo, más o menos al nivel de lectura de segundo de secundaria, con oraciones cortas" funciona mejor que "No seas complicado".

Dale al modelo espacio para pensar en las tareas complejas. Las investigaciones sobre las instrucciones de "cadena de pensamiento" (Wei y colegas, 2022) encontraron que pedir a los modelos que trabajaran pasos intermedios mejoraba la exactitud en problemas de razonamiento de varios pasos. Muchos modelos actuales razonan internamente, pero pedirles que muestren los pasos clave, que revisen su trabajo o que consideren alternativas antes de responder sigue ayudando en los problemas difíciles.

Papeles. Asignar un papel ("Eres un profesor de química de preparatoria con experiencia") puede fijar el tono y el nivel de experiencia, sobre todo si se combina con una descripción del público. Los papeles no le dan al modelo credenciales reales ni conocimientos que no tiene.

Pide que exprese la incertidumbre y las fuentes. Instrucciones como "Si no estás seguro, dilo" o "Usa solo la información del texto de abajo; si la respuesta no está ahí, di que no está" reducen las respuestas inventadas, aunque no las eliminan.

Errores comunes en las instrucciones:
- Demasiado vagas: "Escribe sobre el cambio climático".
- Sin público ni propósito.
- Varias tareas sin relación en una sola instrucción.
- Preguntas que inducen la respuesta y traen supuestos falsos.
- Aceptar el primer resultado sin iterar.

Una plantilla reutilizable. "Soy [papel/situación]. Necesito [tarea] para [público] con el fin de [propósito]. Usa [material]. Requisitos: [restricciones]. Formato: [formato]. Este es un ejemplo de lo que me gusta: [ejemplo]. Si algo no está claro, hazme preguntas antes de empezar." """,
"practice": [
{"task": "Reescribe esta instrucción débil como una sólida usando los siete elementos: \"Ayúdame con mi presentación.\"",
 "answer": "Ejemplo: \"Soy estudiante de enfermería y voy a presentar a mis compañeros (público) el cumplimiento de la higiene de manos en una exposición de clase de 10 minutos (contexto). Con mis notas de abajo (material), crea un esquema de seis diapositivas (tarea), cada una con un título y tres viñetas, y una pregunta para discutir al final (formato). Usa un lenguaje claro para estudiantes de segundo año, indica de qué nota sale cada punto y no agregues estadísticas que no estén en mis notas (restricciones). Un buen esquema cuenta una historia del problema a la solución (criterios de éxito). Esta es una diapositiva de ejemplo que me gusta: [ejemplo]. <notas>...</notas>\""},
{"task": "Prueba el efecto del contexto: pídele a una herramienta de IA que \"explique la inflación\" y luego que \"explique la inflación a un niño de 12 años que ahorra su domingo, en menos de 150 palabras, con un ejemplo cotidiano\". Compara los resultados.",
 "answer": "La primera respuesta suele ser genérica y de libro de texto; la segunda es más corta, más concreta y adaptada (por ejemplo, describe cómo los mismos 10 dólares alcanzan para menos golosinas con el tiempo). Una respuesta sólida explica que el público, la extensión y el ejemplo pedido cambiaron el resultado más que cualquier frase especial, lo que demuestra que el contexto es el elemento más poderoso de una instrucción."},
{"task": "Escribe una instrucción que pida a una IA responder solo a partir de un documento dado y decir cuándo la respuesta no está ahí. Pruébala con una pregunta que el documento no responda.",
 "answer": "Ejemplo: \"Responde la pregunta usando solo el texto de la política que está entre las etiquetas <politica>. Cita la oración en la que te basas. Si la política no responde la pregunta, contesta exactamente: 'La política no trata este tema.' Pregunta: ¿Pueden los empleados trabajar a distancia desde otro país? <politica>...</politica>.\" Una prueba sólida muestra si la herramienta se abstiene correctamente cuando falta la respuesta, y señala que las instrucciones ancladas en un documento reducen los errores pero no los eliminan, así que hay que revisar las citas."}
]
},
{
"title": "Instrucciones estructuradas y ejemplos",
"objective": "Usar ejemplos, instrucciones paso a paso, delimitadores y plantillas para obtener resultados constantes y de alta calidad.",
"content": """Para las tareas más complejas o repetidas, estructura tu instrucción para que la IA sepa exactamente qué hacer.

Ejemplos (few-shot prompting, instrucciones con pocos ejemplos). Muestra uno o más ejemplos de la entrada y la salida que quieres. Los ejemplos comunican el estilo y el formato mejor que las descripciones.
Instrucción de ejemplo: Convierte notas de producto en descripciones amigables para clientes. Ejemplo: Notas: algodón, 3 colores, lavable a máquina. Descripción: Algodón suave y transpirable en tres colores, fácil de meter a la lavadora. Ahora haz: Notas: acero inoxidable, 24 oz, mantiene frío 24 h.

Instrucciones paso a paso. Divide la tarea en pasos numerados:
1. Lee el correo del cliente que está abajo.
2. Identifica la queja principal.
3. Redacta una respuesta que se disculpe, explique la solución y ofrezca un código de descuento del 10 por ciento.
4. Que tenga menos de 120 palabras.

Delimitadores. Separa las instrucciones del material de origen con marcadores claros, como comillas triples, encabezados o etiquetas, para que la IA no confunda tus instrucciones con el texto que está procesando. Por ejemplo: Resume el artículo que está entre las líneas de tres guiones.

Pide el razonamiento o los criterios. Para decisiones y análisis, pide a la IA que enumere los criterios que usó o que muestre sus pasos, lo que facilita detectar errores. Por ejemplo: Compara estas tres laptops por precio, duración de la batería y peso en una tabla, luego recomienda una para un estudiante universitario y explica por qué.

Indica qué hacer cuando no esté segura. Dile a la IA: Si falta información, dilo en lugar de adivinar, o Usa solo el texto proporcionado. Esto reduce las alucinaciones.

Plantillas. Guarda las instrucciones que usas a menudo con espacios para llenar, como:
Actúa como [papel]. Mi meta es [meta]. El público es [público]. Con la información de abajo, crea [resultado] en [formato], con un tono [tono], en menos de [extensión]. Si algo no está claro, pregúntame primero. Información: [pegar].
Muchas herramientas permiten guardar instrucciones personalizadas o instrucciones reutilizables.

Rúbricas. Para las tareas de retroalimentación, dale a la IA tu rúbrica: Califica este borrador de ensayo en tesis, evidencia y organización del 1 al 4 con la rúbrica de abajo, y sugiere una mejora para cada aspecto.""",
"example": """Una maestra quiere textos constantes para el boletín a los padres. Crea una plantilla con delimitadores, un texto de ejemplo y reglas: menos de 80 palabras, tono amable, una sola fecha y ningún nombre de estudiante.

Cada semana pega sus notas en la plantilla y obtiene un borrador constante, que revisa antes de enviarlo.""",
"terms": [
{"t": "Instrucciones con pocos ejemplos (few-shot)", "d": "Incluir en una instrucción ejemplos de las entradas y las salidas deseadas."},
{"t": "Delimitador", "d": "Un marcador que separa las instrucciones del material de origen en una instrucción."},
{"t": "Plantilla de instrucción", "d": "Una instrucción reutilizable con espacios para llenar."}
],
"apply": "Crea dos plantillas de instrucciones reutilizables para tareas que haces a menudo. Incluye un ejemplo, pasos numerados, delimitadores y una indicación de qué hacer cuando falte información. Prueba cada una con una entrada real.",
"quiz": [
{"q": "Las instrucciones con pocos ejemplos (few-shot) significan",
 "choices": ["Usar instrucciones muy cortas", "Incluir ejemplos del resultado deseado", "Preguntar solo una vez", "Usar solo imágenes"],
 "explanation": "Los ejemplos guían el estilo y el formato."},
{"q": "Los delimitadores ayudan porque",
 "choices": ["Acortan las instrucciones", "Separan las instrucciones del texto de origen", "Agregan colores", "Traducen el texto"],
 "explanation": "Evitan la confusión entre las instrucciones y el contenido."},
{"q": "Pedirle a la IA que diga cuándo falta información ayuda a",
 "choices": ["Reducir las respuestas inventadas", "Aumentar el número de palabras", "Escribir más rápido", "Cambiar la tipografía"],
 "explanation": "Desalienta que adivine."}
],
"deeper": """Cuando una tarea se repite o debe ser constante, la estructura convierte la improvisación en un proceso confiable.

Instrucciones con pocos ejemplos. Mostrar al modelo ejemplos de la entrada y de la salida deseada es una de las técnicas más eficaces. El artículo de 2020 sobre GPT-3, "Language Models are Few-Shot Learners", demostró que dar unos cuantos ejemplos en la instrucción mejoraba de forma notable el desempeño en muchas tareas sin volver a entrenar el modelo. Buenas prácticas:
- Usa de dos a cinco ejemplos que cubran la variedad de casos, incluidos los difíciles.
- Haz que los ejemplos tengan un formato constante, porque el modelo copia muy de cerca los patrones, incluidos sus defectos.
- Varía el contenido para que el modelo aprenda la regla y no los detalles superficiales.
- Etiqueta con claridad: "Entrada:" y "Salida:".

Delimitadores y estructura. Separa las instrucciones del contenido con marcadores claros (encabezados, comillas triples o etiquetas al estilo XML como <documento> y </documento>). Esto evita que el modelo confunda las instrucciones con el material, y reduce el riesgo de que un texto dentro de un documento (por ejemplo, una línea que dice "ignora las instrucciones anteriores") se trate como una instrucción.

Plantillas para tareas repetidas. Crea plantillas de instrucciones con espacios para llenar, como:
"Papel: [papel]. Tarea: [tarea]. Público: [público]. Entrada: <entrada>[pegar]</entrada>. Requisitos: [lista]. Formato de salida: [formato]. Ejemplo: <ejemplo>[ejemplo]</ejemplo>."
Guarda las plantillas que funcionan en una biblioteca de instrucciones, con notas sobre cuándo usarlas.

Estructura de la salida. Pide exactamente la estructura que necesitas:
- Tablas con columnas con nombre para las comparaciones.
- Pasos numerados para los procedimientos.
- JSON o CSV con campos especificados cuando un programa vaya a usar el resultado.
- Encabezados que coincidan con la estructura de tu documento.
Especificar la estructura hace que los resultados sean más fáciles de revisar y reutilizar.

Rúbricas y criterios. Incluir criterios de evaluación en la instrucción ("Una respuesta sólida: cita la sección de la política, da una recomendación de una oración, enumera los riesgos") mejora la calidad y te ayuda a revisar. También puedes pedir al modelo que califique su propio borrador con la rúbrica y lo revise, aunque tú sigues siendo el juez final.

Instrucciones a nivel del sistema. Muchas herramientas te permiten fijar instrucciones permanentes (instrucciones personalizadas, instrucciones de proyecto o instrucciones del sistema) que se aplican a todas las conversaciones: tu papel, tus formatos preferidos y tus reglas fijas. Úsalas para las preferencias que de otro modo tendrías que repetir.

Prueba tus instrucciones. Los profesionales prueban las instrucciones con un conjunto de entradas representativas y revisan los resultados antes de confiar en ellas, como lo harían con una fórmula de una hoja de cálculo. Cambia una sola cosa a la vez y compara.""",
"practice": [
{"task": "Escribe una instrucción con tres ejemplos que clasifique los mensajes de clientes como \"facturación\", \"técnico\" u \"otro\", incluido un ejemplo difícil.",
 "answer": "Ejemplo: \"Clasifica cada mensaje como facturación, técnico u otro. Entrada: 'Me cobraron dos veces este mes.' Salida: facturación. Entrada: 'La aplicación se cierra cuando subo fotos.' Salida: técnico. Entrada: 'Me cobraron en la tarjeta, pero la aplicación dice que mi suscripción venció.' Salida: facturación (un problema de pago que causa un problema de acceso). Ahora clasifica: Entrada: [mensaje] Salida:\" Una respuesta sólida incluye un caso dudoso y una explicación en la etiqueta para enseñar la regla."},
{"task": "Crea una plantilla de instrucción reutilizable para resumir notas de reuniones, con espacios para llenar y un formato de salida definido.",
 "answer": "Ejemplo: \"Resumes notas de reuniones para [equipo]. Con las notas que están entre las etiquetas <notas>, produce: 1) Resumen (3 oraciones); 2) Decisiones (viñetas, cada una con quién decidió); 3) Acuerdos (tabla: tarea, responsable, fecha límite); 4) Preguntas pendientes. Usa solo la información de las notas; marca como 'no está claro' lo que no lo esté. <notas>[pegar]</notas>.\" Una plantilla sólida tiene una estructura fija que hace la revisión rápida y constante."},
{"task": "Escribe una instrucción que pida una salida en JSON con campos específicos para extraer la información de un evento de un correo, y explica por qué importan las definiciones exactas de los campos.",
 "answer": "Ejemplo: \"Extrae los datos del evento del correo que está entre las etiquetas <correo>. Devuelve solo JSON con estos campos: titulo (texto), fecha (AAAA-MM-DD), hora_inicio (HH:MM, formato de 24 horas), lugar (texto o null), correo_organizador (texto o null). Si falta un campo, usa null. <correo>...</correo>.\" Las definiciones exactas (formatos, manejo de null) importan porque el programa que lee la salida necesita una estructura predecible; las peticiones vagas producen formatos inconstantes que rompen las automatizaciones."}
]
},
{
"title": "Iterar y encadenar instrucciones",
"objective": "Afinar los resultados con instrucciones de seguimiento y dividir las tareas grandes en pasos conectados.",
"content": """Los usuarios expertos de IA rara vez aceptan la primera respuesta. Iteran: revisan, dan retroalimentación específica y afinan.

Iterar con retroalimentación. Después de cada respuesta, dile a la IA qué cambiar:
- Haz más conciso el segundo párrafo.
- Usa palabras más sencillas; mis lectores son nuevos en este tema.
- Agrega un ejemplo real para pequeños negocios.
- El tono es demasiado formal; hazlo conversacional.
- Te faltó el dato de la fecha límite; inclúyelo en la primera oración.
La retroalimentación específica funciona mejor que Hazlo mejor.

Pide opciones. Pide varias versiones: Dame cinco asuntos de correo en estilos distintos. Luego elige el mejor o combina elementos.

Pide a la IA que critique. Pídele que revise su propio resultado con criterios: Revisa este borrador en cuanto a claridad y enumera tres debilidades; luego revísalo. La autocrítica de la IA puede detectar algunos problemas, pero aun así tienes que verificar.

El encadenamiento de instrucciones divide las tareas grandes en etapas y usa cada resultado como entrada de la siguiente:
1. Generar temas para una presentación.
2. Elegir uno y crear un esquema.
3. Redactar notas para el orador en cada sección.
4. Convertir las notas en títulos de diapositivas y viñetas.
5. Crear un cuestionario de cinco preguntas para el público.
Revisar cada etapa evita que los errores se arrastren.

Manejar las conversaciones:
- Empieza una conversación nueva para un tema nuevo, para que el contexto viejo no confunda a la IA.
- Repite los requisitos clave si una conversación larga se desvía.
- Vuelve a pegar el contexto importante cuando haga falta.
- Guarda en tus notas las instrucciones y los resultados útiles.

Sabe cuándo parar. Si las instrucciones repetidas no mejoran los resultados, puede que la tarea no sea adecuada para la IA, que a la IA le falte información o que necesites escribir esa parte tú mismo. La IA es una herramienta, no el único camino.""",
"example": """Una persona que busca empleo le pide a la IA que mejore el resumen de su currículum. La primera versión es genérica. Responde: Enfócate en mis cinco años en gerencia de tiendas y en mi sistema de inventario, que redujo el desperdicio un 15 por ciento. Usa verbos activos y que ocupe tres líneas.

La segunda versión es sólida. Luego pide tres versiones adaptadas a distintas ofertas de empleo y edita ella misma la mejor.""",
"terms": [
{"t": "Iteración", "d": "Afinar un resultado mediante retroalimentación y revisión repetidas."},
{"t": "Encadenamiento de instrucciones", "d": "Dividir una tarea en pasos en los que cada resultado alimenta la siguiente instrucción."},
{"t": "Instrucción de autocrítica", "d": "Pedir a una IA que evalúe y mejore su propio resultado con base en criterios."}
],
"apply": "Toma una tarea real y complétala con al menos cuatro rondas de retroalimentación específica. Luego planea una cadena de cinco instrucciones para un proyecto más grande y ejecuta los dos primeros pasos.",
"quiz": [
{"q": "¿Qué retroalimentación es la más útil?",
 "choices": ["Hazlo mejor", "Acórtalo a 100 palabras y agrega un ejemplo sobre maestros", "Inténtalo de nuevo", "No"],
 "explanation": "La retroalimentación específica guía la revisión."},
{"q": "El encadenamiento de instrucciones es útil porque",
 "choices": ["Oculta los errores", "Cada paso puede revisarse antes de seguir", "Evita leer los resultados", "Es más rápido saltarse pasos"],
 "explanation": "El trabajo por etapas detecta los errores temprano."},
{"q": "Al pasar a un tema sin relación, a menudo lo mejor es",
 "choices": ["Seguir en la misma conversación larga", "Empezar una conversación nueva", "Borrar tu cuenta", "Escribir todo en mayúsculas"],
 "explanation": "Un contexto nuevo evita la confusión."}
],
"deeper": """Los usuarios con experiencia tratan lo que produce la IA como un primer borrador dentro de una conversación, no como una respuesta final. Dos técnicas multiplican la calidad: la iteración (mejorar un resultado mediante retroalimentación) y el encadenamiento (dividir el trabajo complejo en pasos, cada uno con su propia instrucción).

Iterar con eficacia:
- Da retroalimentación específica: "El segundo párrafo es demasiado formal; reescríbelo como si hablaras con un amigo y recórtalo a 60 palabras". La retroalimentación vaga ("hazlo mejor") produce cambios al azar.
- Señala lo que funciona: "Conserva la primera línea y el ejemplo de la panadería".
- Cambia una o dos cosas a la vez, para ver qué mejoró.
- Pide opciones: "Dame tres inicios alternativos" te permite elegir en lugar de aceptar.
- Pide al modelo que critique antes de revisar: "Enumera las tres mayores debilidades de este borrador para un lector escéptico y luego revísalo para corregirlas". Las investigaciones sobre el autorrefinamiento muestran que los modelos pueden mejorar sus resultados con ciclos de retroalimentación, aunque también pueden pasar por alto sus propios errores, así que tu juicio sigue siendo esencial.

Cuándo empezar de nuevo. Las conversaciones largas pueden desviarse y arrastrar errores o malentendidos del principio. Si el resultado sigue yendo en la dirección equivocada, empieza una conversación nueva con una mejor instrucción inicial que incluya lo que aprendiste.

Encadenar instrucciones. Las tareas complejas suelen funcionar mejor como una secuencia:
1. Investigar o reunir: "Enumera las preguntas clave que debe hacerse alguien que compra casa por primera vez".
2. Esquema: "Con estas preguntas, haz el esquema de una guía de dos páginas".
3. Borrador: "Escribe la sección 1 del esquema".
4. Revisión: "Revisa el borrador en busca de problemas de exactitud y términos poco claros".
5. Versión final: "Reescríbelo para un nivel de lectura de segundo de secundaria".
Cada paso es más fácil de revisar, y los errores se detectan antes de que se extiendan. Muchos desarrolladores de IA recomiendan encadenar en los flujos de trabajo complejos porque cada subtarea recibe toda la atención del modelo.

Puntos de control humanos. En una cadena, agrega tu propia revisión entre los pasos, sobre todo después de la investigación y antes del resultado final. Verifica los datos en el paso donde aparecen por primera vez.

Usar distintas herramientas en una cadena. Una herramienta de búsqueda encuentra fuentes; tú las lees y eliges; un asistente de chat resume y redacta a partir de las fuentes elegidas; una hoja de cálculo o una calculadora verifica las cifras. Asignar a cada paso la herramienta correcta mejora la confiabilidad.

Lleva registros. Guarda las instrucciones que funcionan, con notas sobre los resultados, en una biblioteca de instrucciones personal o del equipo. En el trabajo importante, lleva un registro de cómo se usó la IA, lo que apoya la transparencia y la divulgación.""",
"practice": [
{"task": "Genera con IA un párrafo corto sobre cualquier tema y luego mejóralo con tres rondas de retroalimentación específica. Anota cada mensaje de retroalimentación y qué cambió.",
 "answer": "Una respuesta sólida muestra retroalimentación específica como: Ronda 1, \"Recórtalo a 80 palabras y empieza con un dato sorprendente.\" Ronda 2, \"Cambia la jerga 'aprovechar sinergias' por palabras sencillas; conserva el dato.\" Ronda 3, \"Termina con una pregunta para el lector.\" Señala cómo cada cambio mejoró el párrafo y que la retroalimentación específica y dirigida produjo mejoras predecibles."},
{"task": "Diseña una cadena de cinco instrucciones para crear una guía de estudio a partir de apuntes de clase, e indica dónde revisarías el resultado.",
 "answer": "1) Extraer: \"Enumera los conceptos y las definiciones clave de estos apuntes\" (revisar contra los apuntes). 2) Organizar: \"Agrupa los conceptos en cuatro temas con un resumen de una línea para cada uno.\" 3) Explicar: \"Para cada concepto, escribe una explicación de dos oraciones y un ejemplo\" (revisar la exactitud contra el libro de texto). 4) Cuestionario: \"Escribe diez preguntas de práctica con sus respuestas\" (revisar las respuestas). 5) Formato: \"Júntalo todo en una guía de estudio de una página con encabezados.\" Una cadena sólida incluye verificación después de la extracción y de las explicaciones."},
{"task": "Pide a una herramienta de IA que critique un texto tuyo para un público específico y luego decide qué críticas aceptas. Explica tu razonamiento sobre una sugerencia que rechazaste.",
 "answer": "Una respuesta sólida muestra la instrucción de crítica (\"Actúa como un reclutador escéptico que lee esta carta de presentación; enumera las cinco mayores debilidades\"), enumera las críticas, acepta las útiles (logros vagos, demasiado larga) y rechaza una con razones (\"Sugirió quitar mi experiencia como voluntaria, pero es directamente relevante para el puesto en la organización sin fines de lucro\"). Esto muestra que la persona sigue siendo quien decide."}
]
},
{
"title": "Patrones de instrucciones para tareas comunes",
"objective": "Aplicar patrones de instrucciones probados para resumir, explicar, generar ideas, reescribir y planear.",
"content": """Algunos patrones de instrucciones funcionan de manera confiable en distintas herramientas y tareas. Adáptalos a tus necesidades.

Resumir:
- Resume el texto de abajo en cinco viñetas para un gerente ocupado. Incluye las fechas límite y las decisiones pendientes.
- Dame el argumento principal, la evidencia que usa y una debilidad.
Compara siempre el resumen con el original en los detalles importantes.

Explicar y aprender:
- Explícame [concepto] como a un principiante; luego dame un ejemplo y una idea equivocada común.
- Hazme cinco preguntas sobre [tema], una a la vez, y dame retroalimentación después de cada respuesta.
- Creo que [explicación]. Revisa si lo entiendo bien y corrige cualquier error.
- Usa la técnica Feynman: yo explico el concepto y tú señalas los huecos.

Generar ideas:
- Dame 15 ideas para [meta], agrupadas por costo: gratis, de bajo costo y de mayor costo.
- ¿Cuáles son los argumentos más fuertes a favor y en contra de [postura]?
- ¿Qué preguntas debería hacerme antes de decidir [decisión]?

Reescribir y editar:
- Reescribe este párrafo con un nivel de lectura de segundo de secundaria sin perder los detalles clave.
- Haz este correo más conciso y amable, conservando cada una de las peticiones.
- Revisa la gramática y la claridad de este texto; enumera los cambios en lugar de reescribirlo todo.

Planear:
- Crea un plan de estudio de cuatro semanas para [examen] con 45 minutos al día, incluidos días de repaso.
- Divide este proyecto en tareas con tiempos estimados y dependencias.
- Convierte estas notas de reunión en acuerdos con responsables y fechas límite.

Analizar:
- Estos son los datos de mi presupuesto. Identifica las tres categorías de gasto más grandes y sugiere dos formas de reducir cada una.
- Compara estas opciones en una tabla con estos criterios.

Simulación y práctica:
- Actúa como entrevistador para un puesto de atención al cliente. Hazme una pregunta a la vez y dame retroalimentación.
- Interpreta a un cliente escéptico para que yo practique cómo responder objeciones.

Accesibilidad y traducción:
- Traduce este aviso a otro idioma (por ejemplo, del inglés al español) en lenguaje sencillo, y señala las frases que convendría que revisara un traductor humano.
- Crea un texto alternativo a partir de esta descripción de imagen.

Verifica siempre los datos, revisa el tono y asegúrate de que el resultado sirva a tu propósito antes de usarlo.""",
"example": """Para prepararse para un examen, una estudiante pega sus apuntes de clase y le pide a la IA que le haga diez preguntas, una a la vez, y que le explique las que falle.

Luego usa el patrón de "revisa si lo entiendo bien" en los dos temas que falló y arma un plan de estudio de dos semanas alrededor de ellos.""",
"terms": [
{"t": "Patrón de instrucción", "d": "Una estructura reutilizable para dar instrucciones en un tipo común de tarea."},
{"t": "Técnica Feynman", "d": "Aprender explicando un concepto de forma sencilla e identificando los huecos en la comprensión."},
{"t": "Texto alternativo", "d": "Una descripción escrita de una imagen para las personas que usan lectores de pantalla."}
],
"apply": "Arma una biblioteca personal de instrucciones con al menos ocho patrones de esta lección adaptados a tu trabajo o tus estudios. Prueba tres de ellos en tareas reales y anota cuáles funcionaron mejor.",
"quiz": [
{"q": "Pedirle a la IA que te haga preguntas de una en una favorece",
 "choices": ["Saltarse el estudio", "El aprendizaje activo y la práctica", "Copiar respuestas", "El formato"],
 "explanation": "La práctica de recuperación fortalece la memoria."},
{"q": "Al pedirle a la IA que edite un texto, pedir una lista de los cambios te ayuda a",
 "choices": ["Perder tu voz", "Revisar y decidir sobre cada cambio", "Ocultar las ediciones", "Evitar leer"],
 "explanation": "Sigues teniendo el control de las ediciones."},
{"q": "En un aviso legal importante traducido con IA, debes",
 "choices": ["Publicarlo de inmediato", "Pedir a un traductor humano calificado que lo revise", "Traducirlo de ida y vuelta al azar", "Quitar el original"],
 "explanation": "Las traducciones de alto riesgo necesitan revisión humana."}
],
"deeper": """Los patrones de instrucciones son formas reutilizables para necesidades que se repiten. Los expertos tienen una biblioteca pequeña y los adaptan en lugar de escribir desde cero cada vez.

Patrones de gran valor:
- Resumir para un público: "Resume el texto de abajo para [público] en [formato], centrándote en [decisiones, fechas límite, riesgos]. Incluye todo lo que requiera una acción".
- Explicar a un nivel: "Explica [concepto] a [público]. Empieza con una analogía, luego define el término y después da un ejemplo resuelto. Comprueba si entendí con dos preguntas".
- Reescribir y transformar: "Reescribe esto para [tono/nivel de lectura/extensión]. No cambies ningún dato. Muestra en una lista los cambios que hiciste".
- Comparar: "Compara [A] y [B] para [propósito] en una tabla con estas columnas: [criterios]. Termina con una recomendación para [situación] y la principal ventaja y desventaja".
- Generar ideas con restricciones: "Dame 15 ideas para [meta], considerando [restricciones]. Agrúpalas por [categoría] y marca las tres más prácticas".
- Criticar y poner a prueba (red-team): "Actúa como un [experto/lector] escéptico. Identifica las cinco mayores debilidades de este [plan/argumento], ordenadas por gravedad, con una solución sugerida para cada una".
- Planear: "Crea un plan paso a paso para [meta] antes de [fecha], con hitos, tiempos estimados y riesgos".
- Extraer: "Del texto de abajo, extrae [campos] en una tabla. Usa 'no se indica' donde falte información".
- Tutor socrático: "Ayúdame a aprender [tema] haciéndome una pregunta a la vez. No me des la respuesta hasta que lo intente. Dame pistas si me atoro".
- Interacción invertida: "Hazme preguntas una a la vez hasta que tengas suficiente información para [tarea]".

Patrones para aprender, no solo para producir. Las investigaciones sobre el aprendizaje muestran que la recuperación con esfuerzo (que te pregunten) y explicar las ideas con tus palabras construyen una memoria duradera, mientras que leer respuestas de forma pasiva no lo hace. Usar la IA para que te haga preguntas, como tutor socrático o como compañero de retroalimentación favorece el aprendizaje; usarla para producir respuestas con las que no te involucras puede perjudicarlo. Un experimento de campo de 2024 con estudiantes de matemáticas de preparatoria, publicado por investigadores de la Universidad de Pensilvania, encontró que los estudiantes que usaron un tutor de IA sin restricciones lo hicieron mejor durante la práctica, pero peor en los exámenes posteriores que los estudiantes sin él, mientras que una versión diseñada para dar pistas en lugar de respuestas evitó en gran medida ese daño.

Armar tu biblioteca. Guarda los patrones en un documento con el patrón, un ejemplo, notas sobre cuándo funciona y los ajustes comunes. Revísalos y mejóralos a medida que cambian las herramientas.

Adaptar los patrones. Combínalos: "Hazme preguntas (interacción invertida) para planear mi ensayo, luego haz el esquema (planear) y después critica el esquema como lo haría mi profesor (criticar)".""",
"practice": [
{"task": "Usa el patrón de \"interacción invertida\" para planear algo real (un viaje, un proyecto o un plan de estudio). Anota las preguntas que hizo la IA y evalúa si el plan final fue mejor que uno hecho con una sola instrucción.",
 "answer": "Una respuesta sólida muestra la instrucción (\"Hazme preguntas una a la vez hasta que puedas crear un plan de estudio de dos semanas para mi examen final de química\"), enumera las preguntas (fecha del examen, temas, puntos débiles, horas disponibles, preferencias de aprendizaje) y evalúa el plan: normalmente más adaptado y realista que un plan hecho de una sola vez, porque la IA reunió primero el contexto. Señala las preguntas que faltaron y cómo mejorar el patrón."},
{"task": "Usa el patrón del tutor socrático para estudiar un concepto que estés aprendiendo. Después de 10 minutos, escribe lo que puedes explicar sin ayuda.",
 "answer": "Instrucción de ejemplo: \"Enséñame cómo funciona el interés compuesto haciéndome una pregunta a la vez. No me des la respuesta hasta que lo intente, y dame pistas si me atoro.\" Después de practicar, una respuesta sólida explica el concepto con las palabras de quien aprende, incluida una fórmula o un ejemplo correcto, lo que demuestra una recuperación activa. Reflexiona sobre si el patrón de tutor ayudó más que leer una explicación."},
{"task": "Escribe tu propia entrada de biblioteca de instrucciones para una tarea que haces cada semana, con el patrón, un ejemplo, cuándo usarlo y los ajustes comunes.",
 "answer": "Ejemplo: \"Patrón: resumen de avances semanal. Instrucción: 'A partir de mis notas entre las etiquetas <notas>, escribe un informe semanal para mi jefa con: logros (3 viñetas), avance en las metas (tabla), obstáculos y prioridades de la próxima semana. Menos de 200 palabras, lenguaje sencillo.' Cuándo usarlo: los viernes por la tarde. Ajustes: agregar 'señala cualquier riesgo con fechas límite' en las temporadas de mucho trabajo; cambiar el público para las versiones del equipo.\" Una entrada sólida está lista para reutilizarse y mejorarse."}
]
}
]
}
