UNIT = {
"title": "Mezcla y masterización",
"summary": "Niveles y paneo, ecualización y compresión, efectos y espacio, y masterización para el lanzamiento.",
"lessons": [
{
"title": "Estructura de ganancia, balance y paneo",
"objective": "Fijar niveles sanos y construir una mezcla estática con balance y ubicación estéreo.",
"content": """Mezclar es combinar todas las pistas en una canción estéreo en la que cada parte se oye con claridad y la emoción de la canción llega a quien escucha. Empieza por lo básico: el nivel y el paneo hacen la mayor parte del trabajo.

La estructura de ganancia (gain staging) consiste en mantener niveles de señal sanos en cada etapa de la cadena. En una DAW:
- Mantén los picos de cada pista muy por debajo de 0 dBFS, con un promedio de alrededor de −18 a −10 dBFS, para que los plugins se comporten como fueron diseñados y el bus de mezcla tenga margen.
- Usa la ganancia de clip o un plugin de trim para fijar los niveles antes de los efectos.
- Deja el bus máster con picos de alrededor de −6 a −3 dBFS antes de masterizar.
- Nunca satures el máster.

Prepara la sesión:
- Organiza las pistas y asígnales colores; agrupa en buses la batería, las voces y los instrumentos.
- Quita el ruido, los silencios y las tomas que no uses.
- Importa una o dos pistas de referencia de tu género, igualadas en volumen con tu mezcla, para comparar.

La mezcla estática. Solo con faders y paneo, sin efectos, equilibra la canción:
1. Empieza con los elementos más importantes, por lo general la voz o el bombo y el bajo.
2. Agrega las demás partes una por una, ajustando cada una para que apoye la canción.
3. Escucha a volumen bajo; los problemas de balance se oyen mejor en voz baja.
Una buena mezcla estática puede sonar terminada al 80 por ciento.

El paneo ubica los sonidos en el campo estéreo, de izquierda a derecha:
- Normalmente al centro: bombo, caja, bajo y voz principal, que llevan la energía de la canción y mantienen la compatibilidad mono.
- Repartidos: guitarras, teclados, coros, percusión y efectos estéreo. Las guitarras dobladas, paneadas totalmente a la izquierda y a la derecha, suenan amplias.
- Piensa en un escenario: ¿dónde estaría cada músico?

Compatibilidad mono. Revisa tu mezcla en mono, porque muchos teléfonos y sistemas de sonido de los lugares de eventos reproducen en mono. Si algunas partes desaparecen o se adelgazan, puede haber problemas de fase por efectos estéreo o por varios micrófonos.

Monitoreo. Mezcla a niveles moderados, alrededor del volumen de una conversación normal, para evitar la fatiga auditiva y el daño al oído. Toma descansos. Revisa las mezclas en varios sistemas: monitores, audífonos, un teléfono, audífonos de botón y un coche.""",
"example": """La mezcla preliminar de una productora suena fuerte y áspera porque todas las pistas están empujadas cerca de 0 dBFS y el máster satura. Baja todos los faders, ajusta la ganancia de clip de cada pista para que los picos queden alrededor de −10 dBFS y reconstruye el balance empezando por la voz y el bombo.

Panear las guitarras dobladas a la izquierda y a la derecha abre espacio al centro para la voz, y ahora el máster tiene picos de −5 dBFS.""",
"terms": [
{"t": "Estructura de ganancia", "d": "Manejar los niveles de señal en cada etapa para evitar la saturación y conservar margen."},
{"t": "Mezcla estática", "d": "Un balance construido solo con volumen y paneo antes de agregar efectos."},
{"t": "Compatibilidad mono", "d": "Qué tan bien se sostiene una mezcla estéreo cuando se reproduce en mono."}
],
"apply": "Ajusta la estructura de ganancia de cada pista de tu canción, construye una mezcla estática usando solo faders y paneo, revísala en mono y compárala con una pista de referencia igualada en volumen.",
"quiz": [
{"q": "¿Qué elementos se suelen panear al centro?",
 "choices": ["Las guitarras dobladas", "El bombo, la caja, el bajo y la voz principal", "Las armonías de los coros", "Los pads estéreo"],
 "explanation": "Los elementos centrales anclan el centro."},
{"q": "¿Por qué mezclar a volumen moderado?",
 "choices": ["Para ahorrar energía", "Para evitar la fatiga auditiva y juzgar el balance con precisión", "Lo exige la ley", "Para aumentar los graves"],
 "explanation": "Los niveles altos cansan el oído y distorsionan el juicio."},
{"q": "Una mezcla estática usa",
 "choices": ["Solo ecualización", "Solo los faders de volumen y el paneo", "Solo reverberación", "Plugins de masterización"],
 "explanation": "Se construye con nivel y paneo."}
],
"deeper": """Los mezcladores profesionales suelen decir que el 80 por ciento de una mezcla es nivel y paneo. Antes de cualquier plugin, un buen balance estático ya debería sonar como un disco.

La estructura de ganancia en un mundo digital. Las DAW modernas usan procesamiento de coma flotante, así que los canales internos rara vez saturan. Aun así, la estructura de ganancia importa por tres razones: muchos plugins (sobre todo las emulaciones analógicas) están diseñados para responder mejor alrededor de un nivel nominal, por lo común unos −18 dBFS de promedio, que sus diseñadores calibran como 0 VU; los niveles sensatos dejan margen en el bus máster, y los niveles constantes hacen que los faders sean más fáciles de usar. Usa la ganancia de clip o un plugin de trim al principio de cada canal para llevar las pistas crudas a niveles parecidos antes de mezclar.

La mezcla estática. Empieza con todos los faders abajo, sube el elemento más importante (a menudo la voz principal, o el bombo y el bajo en la música de baile) y construye la mezcla a su alrededor. Algunos ingenieros empiezan desde la batería; otros empiezan con la voz. La meta es un balance en el que cada elemento se oiga en su papel y la emoción de la canción llegue a quien escucha. Toma descansos, porque el oído se adapta rápido y pierde perspectiva.

Nivel de escucha. El oído humano es menos sensible a los graves y los agudos a volúmenes bajos, como describen las curvas de igual sonoridad (originalmente de Fletcher y Munson, hoy normalizadas como ISO 226). Mezcla a un nivel moderado y constante, más o menos el volumen de una conversación cómoda, y revisa brevemente a niveles más altos y más bajos. Protege tu oído: el Instituto Nacional para la Seguridad y Salud Ocupacional de Estados Unidos (NIOSH) recomienda limitar la exposición a 85 dBA en promedio durante 8 horas, y el tiempo permitido se reduce a la mitad por cada aumento de 3 dB.

Estrategia de paneo:
- Mantén el núcleo al centro: el bombo, la caja, el bajo y la voz principal suelen ir en medio, lo que mantiene equilibrada la energía de los graves.
- Reparte las partes de apoyo: guitarras dobladas, teclados, coros y percusión a la izquierda y a la derecha para dar amplitud.
- El paneo LCR (solo izquierda, centro y derecha) crea imágenes estéreo fuertes y claras, y algunos ingenieros lo prefieren.
- Panea la batería desde la perspectiva del baterista o desde la del público, pero sé constante.
- Ley de paneo: las DAW ajustan el nivel cuando se panea una señal para que el volumen percibido se mantenga parecido; conoce el ajuste de tu DAW.

Compatibilidad mono. Mucha gente oye música en bocinas mono (teléfonos, bocinas inteligentes, algunos lugares de eventos). Revisa tu mezcla en mono: si hay elementos que desaparecen o suenan huecos, hay problemas de fase, a menudo por ensanchadores estéreo o micrófonos mal alineados.

Pistas de referencia. Importa canciones mezcladas profesionalmente en un estilo parecido, iguala su volumen con tu mezcla (para que la más fuerte no parezca "mejor" solo por ser más fuerte) y compara con regularidad el balance, el tono y la amplitud.""",
"practice": [
{"task": "Construye en 20 minutos una mezcla estática de una canción solo con faders y paneo, sin plugins. Anota tu elemento inicial, el orden en que agregaste las pistas y tus decisiones de paneo.",
 "answer": "Una respuesta sólida explica el proceso: por ejemplo, empezar con la voz principal a un nivel razonable, luego el bombo y el bajo por debajo, después la caja, luego los instrumentos armónicos y al final los extras. Paneo: bombo, caja, bajo y voz al centro; guitarras dobladas totalmente a la izquierda y a la derecha; teclados a un 30 por ciento a la izquierda; percusión a un 50 por ciento a la derecha; coros repartidos. La respuesta debería señalar que el resultado ya tiene que transmitir la emoción de la canción antes del procesamiento."},
{"task": "Tu mezcla suena bien en los monitores de estudio, pero el bajo desaparece en la bocina de un teléfono y las guitarras del coro se esfuman en mono. Diagnostica y corrige.",
 "answer": "El bajo en los teléfonos: las bocinas pequeñas no pueden reproducir los subgraves, así que un bajo con energía solo por debajo de unos 80 Hz desaparece. Agrega contenido armónico en el rango de 100 a 1,000 Hz con saturación o una capa de medios para que se perciba el bajo. Las guitarras que se esfuman en mono: probablemente una cancelación de fase por un ensanchador estéreo, un retardo corto usado para dar amplitud o micrófonos fuera de fase. Revisa la correlación, reduce el ensanchador, usa partes realmente dobladas o ajusta el tiempo y la polaridad. Revisa siempre en mono y en bocinas pequeñas."},
{"task": "Calcula, según la guía del NIOSH, cuánto tiempo puedes escuchar con seguridad a 91 dBA y a 94 dBA.",
 "answer": "La guía permite 8 horas a 85 dBA y reduce el tiempo a la mitad por cada aumento de 3 dB. 88 dBA: 4 horas; 91 dBA: 2 horas; 94 dBA: 1 hora. Por eso los ingenieros mezclan a niveles moderados y toman descansos. Un zumbido persistente en los oídos es señal de sobreexposición."}
]
},
{
"title": "Ecualización y compresión",
"objective": "Usar la ecualización para darle a cada parte su propio espacio y la compresión para controlar la dinámica.",
"content": """La ecualización (EQ) ajusta el equilibrio de las frecuencias de un sonido. El oído humano abarca aproximadamente de 20 Hz a 20 kHz.

Guía de frecuencias (aproximada):
- Subgraves, de 20 a 60 Hz: se sienten más de lo que se oyen; los 808 y las fundamentales del bombo.
- Graves, de 60 a 250 Hz: calidez y peso.
- Medios graves, de 250 a 500 Hz: cuerpo, pero en exceso suenan turbios o encajonados.
- Medios, de 500 Hz a 2 kHz: presencia y tono de la mayoría de los instrumentos.
- Medios agudos, de 2 a 5 kHz: claridad, ataque e inteligibilidad; ásperos si se exagera.
- Agudos, de 5 a 20 kHz: brillo, aire y sibilancia.

Herramientas de ecualización:
- Filtro pasa altos: quita las frecuencias graves. Úsalo en pistas que no necesitan graves, como voces, guitarras y hi-hats, para limpiar la turbiedad. No exageres.
- Filtro pasa bajos: quita las frecuencias agudas.
- Ecualizador de campana o de pico: realza o recorta un rango.
- Ecualizador de estante (shelf): realza o recorta todo lo que queda por encima o por debajo de un punto.

Enfoque de ecualización:
- Recorta antes de realzar: quitar las frecuencias problemáticas suele sonar más natural.
- Barre para encontrar problemas: realza una banda estrecha, bárrela para encontrar una resonancia fea y luego recórtala.
- Haz espacio: si el bombo y el bajo chocan, decide cuál se queda con las frecuencias más graves y recorta un poco el otro.
- Ecualiza en el contexto de toda la mezcla, no en solo.

La compresión reduce el rango dinámico, la diferencia entre las partes fuertes y las suaves, para que las interpretaciones se asienten de forma estable en la mezcla y ganen pegada o sostenido.
Controles:
- Umbral (threshold): el nivel a partir del cual empieza la compresión.
- Relación (ratio): cuánto se reduce la señal por encima del umbral; 4:1 significa que una señal 4 dB por encima del umbral sale 1 dB por encima.
- Ataque: qué tan rápido empieza la compresión. Un ataque lento deja pasar los transitorios, los golpes iniciales, para dar pegada; un ataque rápido doma los picos.
- Liberación (release): qué tan rápido deja de comprimir.
- Ganancia de compensación (makeup gain): sube la salida para compensar el nivel reducido.
Empieza con suavidad: de 2:1 a 4:1 con 3 a 6 dB de reducción de ganancia para las voces.

Otras herramientas de dinámica: limitadores (relación muy alta, detienen los picos), de-essers (reducen los sonidos S ásperos), compuertas o gates (silencian el ruido por debajo de un umbral) y compresión con sidechain, en la que una señal, a menudo el bombo, hace bajar otra, como el bajo o los pads, para lograr un efecto de bombeo y claridad.

Cuidado: la sobrecompresión le quita la vida y la dinámica a la música. Compara con el bypass a volumen igualado.""",
"example": """Una voz suena turbia y salta de volumen. El ingeniero le aplica un pasa altos en 100 Hz, recorta 3 dB en 300 Hz, agrega un realce suave de estante por encima de 10 kHz para dar aire y comprime a 3:1 con un ataque medio para obtener 4 dB de reducción de ganancia. Un de-esser doma los sonidos S ásperos.

Ahora la voz se asienta de forma estable delante de la música.""",
"terms": [
{"t": "Filtro pasa altos", "d": "Un ecualizador que quita las frecuencias por debajo de un punto fijado."},
{"t": "Relación de compresión", "d": "Cuánto reduce un compresor una señal que supera el umbral."},
{"t": "Compresión con sidechain", "d": "Compresión activada por otra señal, como el bombo que hace bajar el bajo."}
],
"apply": "En tu voz y en tu bajo o 808, aplica un filtro pasa altos donde sea útil, encuentra y recorta una frecuencia problemática y ajusta la compresión con 3 a 6 dB de reducción de ganancia. Compara el antes y el después a volumen igualado.",
"quiz": [
{"q": "La turbiedad suele encontrarse alrededor de",
 "choices": ["20 Hz", "250 a 500 Hz", "10 kHz", "18 kHz"],
 "explanation": "Los medios graves causan turbiedad."},
{"q": "Con una relación de 4:1, una señal que está 8 dB por encima del umbral sale",
 "choices": ["8 dB por encima", "2 dB por encima", "4 dB por encima", "0 dB por encima"],
 "explanation": "8 ÷ 4 = 2 dB."},
{"q": "Un tiempo de ataque lento en el compresor",
 "choices": ["Quita los transitorios", "Deja pasar los transitorios para dar pegada", "Agrega reverberación", "Cambia la afinación"],
 "explanation": "El ataque lento conserva los golpes iniciales."}
],
"deeper": """La ecualización da forma al tono a través de las frecuencias; la compresión da forma a la dinámica a lo largo del tiempo. Los mezcladores expertos usan ambas para resolver problemas específicos o para crear un carácter, y siempre comparan la versión procesada con la original al mismo volumen, porque lo más fuerte casi siempre suena "mejor" al principio.

Herramientas de ecualización y cómo usarlas:
- Los filtros pasa altos (corte de graves) quitan las frecuencias graves innecesarias de los instrumentos que no son graves (voces, guitarras, hi-hats) y despejan espacio para el bombo y el bajo. Ajústalos de oído; filtrar de más deja la mezcla delgada.
- Los filtros de campana (de pico) realzan o recortan una banda; la Q fija el ancho. Los recortes estrechos quitan resonancias; los realces anchos agregan tono.
- Los filtros de estante suben o bajan todo lo que queda por encima o por debajo de un punto, útiles para el "aire" o la calidez.
- Recorta antes de realzar. Quitar lo que enmascara suele funcionar mejor que realzar lo que falta.
- Enmascaramiento: cuando dos instrumentos comparten las mismas frecuencias, uno oculta al otro. Haz movimientos complementarios: si la pegada del bombo está alrededor de 60 Hz, recorta un poco ahí en el bajo, y viceversa con el cuerpo del bajo.
- El ecualizador dinámico recorta una frecuencia solo cuando se vuelve demasiado fuerte, útil para la aspereza o las notas retumbantes.

Los compresores y sus controles:
- Umbral: el nivel a partir del cual empieza la compresión.
- Relación: cuánto se reduce la señal por encima del umbral (4:1 significa que por cada 4 dB por encima del umbral sale 1 dB).
- Ataque: qué tan rápido reacciona el compresor. Un ataque más lento deja pasar los transitorios (el golpe inicial) y conserva la pegada; un ataque rápido doma los picos.
- Liberación: qué tan rápido deja de comprimir. Ajústala para que respire con el tempo.
- Rodilla (knee): un inicio suave o duro de la compresión.
- Ganancia de compensación: recupera el nivel después de la compresión.
Los medidores de reducción de ganancia muestran cuánta compresión ocurre; unos 3 a 6 dB en una voz son un punto de partida común.

Tipos de compresión. Los distintos diseños tienen caracteres distintos: VCA (preciso y con pegada, a menudo en baterías y buses), FET (rápido y agresivo, clásico en voces y baterías), óptico (suave y musical, clásico en voces y bajo) y de mu variable (un "pegamento" suave, a menudo en el bus de mezcla).

Técnicas avanzadas:
- Compresión en paralelo: mezcla una copia muy comprimida con la original, lo que agrega densidad y conserva los transitorios. Común en baterías y voces.
- Compresión en serie: dos compresores que hacen cada uno un poco de trabajo, a menudo más suave que uno solo haciendo mucho.
- Compresión con sidechain: un compresor en una pista activado por otra. Bajar un poco el bajo con el bombo despeja los graves; el sidechain extremo crea el efecto de "bombeo" de la música de baile.
- La compresión multibanda controla la dinámica en rangos de frecuencia separados.""",
"practice": [
{"task": "Escribe un plan de ecualización para una mezcla turbia en la que el bombo, el bajo, las guitarras y las voces compiten en los medios graves (de 200 a 500 Hz).",
 "answer": "Un plan sólido: pasa altos en las guitarras alrededor de 80 a 120 Hz y en las voces alrededor de 80 a 100 Hz (de oído); recortar unos dB en el rango de 250 a 400 Hz en guitarras y teclados con una campana ancha; hacer una pequeña caída complementaria en el bajo donde está la pegada del bombo (y viceversa); reducir lo encajonado del bombo alrededor de 300 a 500 Hz; revisar el cuerpo de la voz alrededor de 150 a 250 Hz, pero evitar realces fuertes. Compara a volumen igualado y usa el solo solo para encontrar problemas, no para juzgar el resultado."},
{"task": "Configura un compresor para una voz: los picos de la voz están 12 dB por encima de sus partes suaves. Elige el umbral, la relación, el ataque y la liberación, y explica tus decisiones.",
 "answer": "Ejemplo: relación de 3:1 a 4:1; umbral ajustado para que las frases más fuertes muestren de 3 a 6 dB de reducción de ganancia; ataque medio-rápido (alrededor de 10 a 20 ms) para controlar los picos y conservar algo de definición en las consonantes; liberación de unos 50 a 150 ms, ajustada para que el compresor se recupere entre frases, y luego ganancia de compensación para igualar el volumen del bypass. A menudo un segundo compresor más rápido o un limitador atrapa los picos restantes, y la ganancia de clip o la automatización de volumen manejan primero los saltos grandes. Las respuestas sólidas explican el propósito de cada ajuste."},
{"task": "Explica la compresión en paralelo en la batería y por qué conserva la pegada mejor que una compresión fuerte en la pista original.",
 "answer": "Envía la batería a un bus auxiliar con compresión fuerte (relación alta, ataque rápido, mucha reducción de ganancia) y luego mezcla ese bus en voz baja por debajo del original. El original conserva los transitorios naturales (la pegada), mientras que la copia comprimida sube los detalles más suaves y el sostenido, lo que hace que la batería suene más llena y con más energía. Una compresión fuerte solo en el original aplastaría los transitorios y reduciría la pegada."}
]
},
{
"title": "Efectos, espacio y automatización",
"objective": "Usar reverberación, retardo, modulación y automatización para crear profundidad y movimiento.",
"content": """Los efectos agregan espacio, profundidad, carácter y movimiento. Usados con intención, hacen que una mezcla se sienta tridimensional.

La reverberación simula un espacio. Los tipos incluyen sala (pequeña y natural), salón (hall; grande y exuberante), placa (brillante y suave, clásica en las voces), resorte y cámara. Ajustes clave:
- Decaimiento o tiempo de reverberación: cuánto dura la reverberación.
- Pre-delay: un pequeño hueco antes de que empiece la reverberación, que mantiene el sonido seco claro y al frente.
- Mezcla wet/dry (húmedo/seco).
- Ecualiza la reverberación: aplicarle un pasa altos, y a veces un pasa bajos, evita que enturbie la mezcla.

El retardo (delay) repite el sonido. Los ajustes incluyen el tiempo (a menudo sincronizado con el tempo, como negras o corcheas), la retroalimentación (feedback; el número de repeticiones) y el filtrado. Un retardo slapback (una sola repetición corta) es clásico en las voces del rockabilly; un retardo ping-pong rebota de izquierda a derecha.

Envío y retorno. En lugar de poner reverberación en cada pista, crea una reverberación en un bus auxiliar (aux) y envía distintas cantidades desde cada pista. Así ahorras potencia de procesamiento y haces que las partes suenen como si compartieran un mismo espacio.

Profundidad. Los sonidos más fuertes, más brillantes y más secos se sienten más cerca; los más suaves, más oscuros y más húmedos se sienten más lejos. Usa esto para ubicar las partes de adelante hacia atrás.

Efectos de modulación: chorus (engrosa), flanger y phaser (texturas que barren), trémolo (pulsación del volumen) y vibrato (oscilación de la afinación).

La saturación y la distorsión agregan armónicos y calidez. Una saturación sutil ayuda a que los elementos se oigan en bocinas pequeñas.

La automatización registra cambios a lo largo del tiempo: ajustes de volumen, movimientos de paneo, envíos a efectos y parámetros de los plugins. Usos:
- Ajustar el nivel de la voz para que cada palabra se oiga clara.
- Subir un poco el coro para que impacte.
- Agregar un lanzamiento de retardo (delay throw) en la última palabra de un verso.
- Filtrar una sección y luego abrirla para un drop.
La automatización hace que una mezcla se sienta viva e intencional.

Moderación. Demasiados efectos emborronan la mezcla. Usa el solo y el bypass con frecuencia para comprobar que cada efecto ayuda a la canción.""",
"example": """Una productora prepara dos buses auxiliares: una reverberación de placa corta con 30 ms de pre-delay y un retardo de corcheas, ambos con un pasa altos en 200 Hz. Envía un poco de la voz principal a los dos, la caja a la placa y los pads con mucha cantidad a la reverberación para mandarlos atrás.

Automatiza un lanzamiento de retardo en la última palabra de cada coro y sube la voz 1 dB en el último coro.""",
"terms": [
{"t": "Pre-delay", "d": "El tiempo que pasa antes de que empiece la reverberación después del sonido seco."},
{"t": "Envío auxiliar", "d": "Enrutar parte de la señal de una pista a un bus de efectos compartido."},
{"t": "Automatización", "d": "Cambios registrados en los ajustes de la mezcla a lo largo del tiempo."}
],
"apply": "Crea un bus auxiliar de reverberación y uno de retardo, envía al menos cuatro pistas a ellos en cantidades distintas para crear profundidad y escribe tres movimientos de automatización que apoyen la estructura de la canción.",
"quiz": [
{"q": "Agregar pre-delay a la reverberación de una voz ayuda a que",
 "choices": ["La voz se mantenga clara y al frente", "Aumente la distorsión", "Baje la tonalidad", "Se quiten los graves"],
 "explanation": "Separa el sonido seco de la reverberación."},
{"q": "Los sonidos que se sienten más lejanos suelen ser",
 "choices": ["Más fuertes, más brillantes y más secos", "Más suaves, más oscuros y más húmedos", "Paneados al centro", "Más comprimidos"],
 "explanation": "La distancia reduce el nivel y los agudos, y agrega reverberación."},
{"q": "Usar una sola reverberación en un bus auxiliar para muchas pistas",
 "choices": ["Desperdicia procesamiento", "Ahorra procesamiento y crea un espacio compartido", "Es imposible", "Elimina la necesidad de ecualizar"],
 "explanation": "Los envíos comparten un mismo efecto."}
],
"deeper": """Los efectos ubican los sonidos en un espacio imaginario y crean movimiento a lo largo del tiempo. La pregunta del experto siempre es: ¿qué hace este efecto por la canción?

Construir profundidad. Piensa en una mezcla en tres dimensiones: de izquierda a derecha (paneo), de adelante hacia atrás (profundidad) y de grave a agudo (frecuencia). Los sonidos se sienten más cerca cuando son más fuertes, más brillantes, más secos y tienen más detalle en los transitorios. Se sienten más lejos cuando son más suaves, más oscuros, más reverberantes y con un ataque más suave. Mantén cerca la voz principal y pon las partes de apoyo un poco detrás.

La reverberación en detalle:
- Tipos: sala (natural, corta), placa (suave, densa, clásica en voces y caja), salón (grande, exuberante), cámara (rica, viva) y resorte (con un tañido metálico, usada en los amplificadores de guitarra).
- Pre-delay: el hueco antes de que empiece la reverberación. Un pre-delay de unos 20 a 60 milisegundos separa la señal seca de la reverberación y mantiene las voces claras sin dejar de agregar espacio.
- Tiempo de decaimiento (RT60): cuánto dura la reverberación. Los decaimientos más cortos mantienen claras las canciones rápidas; los más largos van bien con las baladas.
- Usa la reverberación en buses de envío (auxiliares) para que varias pistas compartan el mismo espacio, lo que da cohesión a la mezcla. Ecualiza el retorno de la reverberación, a menudo recortando los graves y algo de agudos, para evitar turbiedad y aspereza.

El tiempo del retardo. Los retardos sincronizados con el tempo de la canción se sienten musicales. Una negra dura 60,000 ÷ BPM milisegundos; una corchea dura la mitad. A 120 BPM, una negra son 500 ms y una corchea, 250 ms. Los retardos de corchea con puntillo (375 ms a 120 BPM) crean ecos rítmicos asociados con muchos sonidos de guitarra. Los retardos muy cortos (de menos de unos 30 a 40 ms) no se oyen como ecos; por el efecto de precedencia (efecto Haas), se funden con el original y pueden crear amplitud, pero pueden causar problemas de fase en mono.

Efectos de modulación y de carácter. El chorus, el flanger y el phaser crean movimiento modulando retardos o la fase. La saturación y la distorsión agregan armónicos, hacen que los sonidos se sientan más cálidos, más fuertes o más agresivos, y ayudan a que se oigan en bocinas pequeñas.

La automatización da vida a las mezclas. Automatiza el volumen para mantener las voces a un nivel constante en contexto (a menudo más natural que una compresión fuerte), sube elementos al entrar a los coros, silencia partes entre frases, agrega lanzamientos de retardo en la última palabra de un verso, abre filtros durante las subidas y aumenta poco a poco la reverberación o la amplitud en el último coro. Muchas mezclas profesionales llevan mucha automatización de volumen en la voz principal.

Menos suele ser más. Demasiados efectos mandan los sonidos hacia atrás y emborronan la mezcla. Prueba a silenciar cada efecto y pregúntate si la mezcla suena mejor con él. Los efectos deben apoyar la emoción y la claridad.""",
"practice": [
{"task": "Calcula los tiempos de retardo de negra, de corchea y de corchea con puntillo para una canción a 96 BPM y a 140 BPM.",
 "answer": "A 96 BPM: negra = 60,000 ÷ 96 = 625 ms; corchea = 312.5 ms; corchea con puntillo = 1.5 × 312.5 = 468.75 ms. A 140 BPM: negra ≈ 428.6 ms; corchea ≈ 214.3 ms; corchea con puntillo ≈ 321.4 ms. La mayoría de las DAW sincronizan los retardos automáticamente, pero conocer las cuentas ayuda con los ajustes manuales y con la elección del pre-delay."},
{"task": "Diseña una configuración de reverberación y retardo para una voz pop que debe sonar cercana y clara en la estrofa, pero más grande en el coro.",
 "answer": "Crea dos buses de envío: una placa corta (de unos 1.2 a 1.6 segundos de decaimiento, 30 a 50 ms de pre-delay y un pasa altos alrededor de 200 a 300 Hz) y un retardo de corchea o de negra sincronizado con el tempo y filtrado para que suene más oscuro. En la estrofa, mantén bajos los envíos y la voz seca y presente. En el coro, automatiza envíos más altos, quizá agrega un salón más largo a bajo nivel y usa lanzamientos de retardo al final de los versos. Usa ducking (compresión con sidechain en los efectos) para que los efectos crezcan entre frases sin nublar las palabras."},
{"task": "Enumera seis movimientos de automatización que le darían más emoción al último coro de una canción.",
 "answer": "1) Subir de 1 a 2 dB el nivel general de la batería y los coros. 2) Abrir un filtro pasa bajos en los pads durante la subida del precoro. 3) Agregar un lanzamiento de retardo en la última palabra antes del coro. 4) Aumentar la amplitud estéreo de los elementos de apoyo. 5) Meter una capa extra de percusión o de sintetizador. 6) Automatizar un platillo al revés o un riser que llegue al primer tiempo, y silenciar todo brevemente antes del drop para que impacte. Las respuestas sólidas explican cómo contrasta cada movimiento con las secciones anteriores."}
]
},
{
"title": "Masterización y preparación para el lanzamiento",
"objective": "Preparar un máster final que se traduzca bien en todos los sistemas y cumpla las especificaciones del streaming.",
"content": """La masterización es el último paso antes del lanzamiento: pulir la mezcla estéreo para que suene lo mejor posible, encaje con las demás canciones de un lanzamiento y cumpla las especificaciones de entrega.

Antes de masterizar:
- Corrige los problemas en la mezcla, no en el máster. La masterización no puede arreglar una voz enterrada.
- Deja margen: exporta la mezcla con picos de alrededor de −6 a −3 dBFS, sin un limitador en el bus máster a menos que lo hayas usado a propósito.
- Exporta a la frecuencia de muestreo de la sesión, por lo general en WAV de 24 bits.

Pasos comunes de la masterización:
1. Ecualización correctiva: ajustes suaves y amplios del equilibrio tonal, comparando con las referencias.
2. Compresión: una compresión ligera de "pegamento", a menudo de solo 1 a 2 dB de reducción de ganancia.
3. Imagen estéreo: ajustes sutiles de amplitud, manteniendo centradas las frecuencias graves.
4. Saturación: calidez opcional.
5. Limitación: subir el volumen general e impedir que los picos superen un techo.

Volumen y streaming. Los servicios de streaming normalizan el volumen de reproducción para que las canciones suenen a niveles parecidos. Spotify, YouTube y muchos otros apuntan a aproximadamente −14 LUFS integrados; Apple Music usa unos −16 LUFS. Los másteres más fuertes que el objetivo se bajan, así que un volumen extremo no da ninguna ventaja y a menudo daña la dinámica. Muchos ingenieros masterizan entre unos −14 y −9 LUFS según el género, con un techo de pico real de alrededor de −1 dBTP para evitar la distorsión tras la conversión a formatos con pérdida como AAC y MP3.

Medición. Usa un medidor de volumen que muestre los LUFS integrados, el volumen a corto plazo y el pico real. Compara tu máster con las referencias a volumen igualado.

La masterización de un álbum o EP incluye un volumen y un tono constantes entre canciones, el orden de las pistas y los silencios entre ellas.

Entregables:
- Máster WAV de alta resolución, de 24 bits, para las distribuidoras que lo acepten, o WAV de 16 bits y 44.1 kHz, el estándar del CD y un requisito común de las distribuidoras.
- Versiones instrumental y limpia para licencias de sincronización y radio.
- Stems para remezclas y sincronización.
- Metadatos: título de la canción, artistas, autores, códigos ISRC (que se ven en la unidad de lanzamiento) y la letra.

Hacerlo tú o contratar a un profesional. Muchos músicos independientes masterizan su propia música con plugins incluidos y referencias; los ingenieros de masterización profesionales aportan un oído entrenado y una sala tratada. Los servicios de masterización automática en línea son una opción intermedia. Elijas lo que elijas, compara con cuidado en varios sistemas.""",
"example": """Una artista masteriza su sencillo agregando una caída suave de ecualización en 250 Hz, 1.5 dB de compresión de bus y un limitador con un techo de −1 dBTP. El medidor marca −10 LUFS integrados, parecido a sus pistas de referencia después de la normalización.

Exporta un máster WAV de 24 bits, un WAV de 16 bits, una versión instrumental y una versión limpia.""",
"terms": [
{"t": "Masterización", "d": "El proceso final de preparar una mezcla para su lanzamiento y para una reproducción constante."},
{"t": "LUFS", "d": "Unidades de volumen relativas a la escala completa (Loudness Units relative to Full Scale), una medida del volumen percibido."},
{"t": "Pico real", "d": "El nivel máximo de la señal después de la conversión, medido en dBTP."}
],
"apply": "Masteriza tu canción con ecualización, compresión ligera y un limitador. Mide los LUFS integrados y el pico real, compara con dos referencias a volumen igualado y exporta un máster WAV, una versión instrumental y una versión limpia si hace falta.",
"quiz": [
{"q": "Si tu máster es mucho más fuerte que el objetivo de una plataforma de streaming, la plataforma normalmente",
 "choices": ["Lo rechaza", "Lo baja hasta el nivel objetivo", "Lo sube", "Borra las voces"],
 "explanation": "La normalización reduce las pistas más fuertes."},
{"q": "Un techo de pico real común para los másteres de streaming es de alrededor de",
 "choices": ["+3 dBTP", "−1 dBTP", "−30 dBTP", "0 LUFS"],
 "explanation": "Unos −1 dBTP evitan la saturación en la conversión."},
{"q": "Una voz enterrada debe corregirse",
 "choices": ["En la masterización", "En la mezcla", "En la distribución", "Por los servicios de streaming"],
 "explanation": "La masterización no puede reequilibrar pistas individuales."}
],
"deeper": """La masterización es control de calidad y traducción: hacer que una mezcla suene lo mejor posible en cada sistema de reproducción y prepararla según los requisitos técnicos de cada formato.

El volumen bien medido. La medición moderna del volumen usa LUFS (unidades de volumen relativas a la escala completa), definidas en la norma ITU-R BS.1770, que pondera las frecuencias más o menos como las oye la gente. Los LUFS integrados miden toda la canción; los valores a corto plazo y momentáneos muestran las secciones. El pico real (dBTP) estima los picos entre muestras digitales, que pueden saturar tras la conversión a formatos como AAC o MP3.

La normalización de las plataformas. Los servicios de streaming ajustan el volumen de reproducción hacia un nivel de referencia. Spotify y YouTube usan una referencia de unos −14 LUFS; Apple Music usa unos −16 LUFS. Un máster más fuerte que la referencia se baja, así que el volumen extremo no gana nada en estas plataformas y puede sonar más plano que un máster más dinámico. La guía de Spotify sugiere mantener los picos reales por debajo de −1 dBTP, o de unos −2 dBTP en los másteres más fuertes que −14 LUFS. Muchos géneros todavía se masterizan más fuerte (de −9 a −6 LUFS en algo de EDM, hip-hop y rock) por las expectativas del género, la reproducción en clubes o el sonido de la limitación; la decisión debe ser deliberada.

La cadena de masterización suele incluir una ecualización correctiva sutil, compresión o compresión multibanda para dar cohesión, saturación para dar color, ajustes estéreo y un limitador para controlar los picos y fijar el volumen. Los ingenieros de masterización con experiencia hacen cambios pequeños, a menudo de fracciones de decibel. Los problemas de la mezcla (una voz áspera, un bajo retumbante) se corrigen mejor en la mezcla.

Masterizar un álbum. En un EP o un álbum, la masterización fija un tono constante y un volumen relativo entre las canciones, las ordena y define los silencios o los fundidos cruzados. Las baladas deben sentirse más suaves que las pistas rápidas, como pasaría en un concierto.

Dither. Al reducir la profundidad de bits, por ejemplo de una sesión de 32 bits de coma flotante a un máster de CD de 16 bits, aplica dither una sola vez, como último paso, para reducir la distorsión de cuantización. No apliques dither más de una vez.

Entregables:
- Máster WAV de alta resolución (24 bits, a la frecuencia de muestreo de la sesión, a menudo 44.1 o 48 kHz).
- WAV de 16 bits y 44.1 kHz para CD y algunas distribuidoras, o una imagen DDP para la replicación de CD.
- Versiones instrumental, limpia (editada para quitar las letras explícitas), a cappella y TV mix (la música sin la voz principal) para sincronización y presentaciones.
- Metadatos incrustados o entregados aparte: el ISRC de cada grabación, los títulos de las pistas, los nombres de los artistas y los créditos.
Algunas plataformas ofrecen distintivos de calidad para los másteres entregados en alta resolución y según sus especificaciones, como Apple Digital Masters; revisa los requisitos vigentes.

Escucha en varios sistemas. Antes de aprobar un máster, escúchalo en monitores de estudio, audífonos, audífonos de botón, un coche y un teléfono. Compara con las referencias a volumen igualado, presta atención a clics o distorsión y revisa el inicio y el final del archivo.""",
"practice": [
{"task": "Tu máster mide −7 LUFS integrados con un pico real de +0.4 dBTP. Explica qué pasará en Spotify y en Apple Music, y qué cambiarías.",
 "answer": "Spotify lo bajará unos 7 dB hacia −14 LUFS y Apple Music unos 9 dB hacia −16 LUFS, así que su ventaja de volumen desaparece, mientras que la limitación fuerte puede hacer que suene más plano que los másteres dinámicos. El pico real positivo corre el riesgo de saturar tras la codificación con pérdida. Correcciones: bajar el techo del limitador a alrededor de −1 dBTP (o −2 dBTP a este volumen) y considerar limitar menos para recuperar dinámica, a menos que el género exija ese sonido denso. Compara a volumen igualado con las referencias."},
{"task": "Enumera los archivos y los metadatos que entregarías a una distribuidora y a una biblioteca de sincronización para una canción.",
 "answer": "Distribuidora: máster WAV de 24 bits (o de 16 bits y 44.1 kHz si lo exigen), versión limpia si hace falta, portada del tamaño requerido, ISRC, título de la pista, nombres de los artistas, autores, productores, indicador de contenido explícito, género, fecha de lanzamiento, nombre del sello y líneas de derechos de autor (las líneas ℗ y ©). Biblioteca de sincronización: máster, instrumental, limpia, a cappella y TV mix, stems si los piden, ISRC e ISWC, el reparto entre autores y editoriales con sus sociedades de gestión, tempo, tonalidad y etiquetas de ambiente. Una respuesta sólida separa los metadatos de la composición y los del máster."},
{"task": "Explícale a un principiante por qué el dither se aplica una sola vez, al final.",
 "answer": "El dither agrega una cantidad mínima de ruido para enmascarar la distorsión que se crea al reducir la profundidad de bits (por ejemplo, de 24 o 32 bits a 16 bits). Cada vez que aplicas dither, agregas ruido. Aplicarlo una sola vez como último paso, después de todo el procesamiento y en la profundidad de bits final, da el resultado más limpio. Si la exportación se queda en 24 bits o en 32 bits de coma flotante, el dither suele ser innecesario u opcional."}
]
}
]
}
