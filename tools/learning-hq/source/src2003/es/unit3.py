UNIT = {
"title": "Estudio casero y grabación",
"summary": "Montaje del estudio y la estación de trabajo de audio digital (DAW), acústica de la habitación y micrófonos, grabación de voces e instrumentos, y producción con MIDI y beats.",
"lessons": [
{
"title": "Montar un estudio casero",
"objective": "Elegir una DAW, una interfaz de audio, monitores y audífonos que se ajusten a tu presupuesto y a tus metas.",
"content": """Se puede hacer música con sonido profesional en casa con un equipo modesto. La habilidad importa mucho más que el equipo caro.

La estación de trabajo de audio digital (DAW) es el programa donde grabas, arreglas, editas y mezclas. Hay opciones gratuitas como GarageBand (Mac e iOS), Cakewalk by BandLab (Windows), BandLab (navegador y móvil) y Audacity para edición de audio sencilla, además de DAW de pago como Logic Pro, FL Studio, Ableton Live, Pro Tools, Studio One y Reaper (de bajo costo). Elige una y apréndela a fondo; con todas se pueden lograr grandes resultados.

Equipo básico:
- Una computadora con suficiente memoria y almacenamiento para tus proyectos.
- Interfaz de audio: convierte las señales del micrófono y de los instrumentos a digital, y de vuelta. Fíjate en el número de entradas que necesitas, en la alimentación fantasma (48V) para micrófonos de condensador y en los controladores de baja latencia.
- Micrófono: un micrófono dinámico (resistente, rechaza el ruido de la habitación, ideal para fuentes fuertes y habitaciones sin tratar) o un micrófono de condensador de diafragma grande (detallado y sensible, común para voces en habitaciones tratadas). Los micrófonos USB son una opción sencilla para empezar.
- Audífonos: cerrados para grabar (sin fuga hacia el micrófono); los abiertos suelen preferirse para mezclar por comodidad y precisión.
- Monitores de estudio: bocinas diseñadas para un sonido plano y preciso. Colócalos formando un triángulo equilátero con tu cabeza, a la altura de los oídos.
- Controlador MIDI: un teclado o un controlador de pads para tocar instrumentos virtuales.
- Cables, pedestal de micrófono y filtro antipop.

Flujo de la señal. Fuente de sonido → micrófono → cable → preamplificador de la interfaz (ganancia) → convertidor → pista de la DAW → efectos → bus de mezcla → salidas de la interfaz → monitores o audífonos. Entender el flujo de la señal te ayuda a resolver problemas: si no hay sonido, revisa cada paso en orden.

La latencia es el retraso entre tocar y oírte a través de la computadora. Baja el tamaño del búfer al grabar para tener poca latencia, y súbelo al mezclar para tener más potencia de procesamiento. Muchas interfaces ofrecen monitoreo directo con latencia cero.

Frecuencia de muestreo y profundidad de bits. Los ajustes comunes son 44.1 o 48 kHz y 24 bits. Una mayor profundidad de bits da más margen (headroom) al grabar.

Organización. Nombra con claridad las pistas y los archivos, usa plantillas y respalda tus proyectos con la regla 3-2-1. Perder una sesión es desolador.""",
"example": """Una principiante con 400 dólares compra una interfaz USB de dos entradas, un micrófono dinámico para voz, unos audífonos cerrados y un pedestal de micrófono, y usa una DAW gratuita.

Graba en el clóset alfombrado de su recámara, lleno de ropa, que amortigua los reflejos, y sus primeros demos suenan lo bastante limpios para compartirlos con sus colaboradores.""",
"terms": [
{"t": "DAW", "d": "Estación de trabajo de audio digital; el programa para grabar, editar y mezclar música."},
{"t": "Interfaz de audio", "d": "Un dispositivo que convierte el audio analógico a digital para la computadora, y de vuelta."},
{"t": "Latencia", "d": "El retraso entre producir un sonido y oírlo de regreso a través del sistema."}
],
"apply": "Haz una lista de tu equipo actual y tu DAW, dibuja el flujo de tu señal desde la fuente hasta las bocinas y elige la mejora que más mejoraría tus grabaciones. Crea una plantilla de pistas en tu DAW.",
"quiz": [
{"q": "¿Qué micrófono suele funcionar mejor en una habitación sin tratar?",
 "choices": ["Uno de condensador de diafragma grande", "Uno dinámico", "Uno de cinta", "Uno de contacto"],
 "explanation": "Los micrófonos dinámicos rechazan más el sonido de la habitación."},
{"q": "Para reducir la latencia al grabar, debes",
 "choices": ["Aumentar el tamaño del búfer", "Bajar el tamaño del búfer", "Agregar más efectos", "Solo subir la frecuencia de muestreo"],
 "explanation": "Los búferes más pequeños reducen el retraso."},
{"q": "Los micrófonos de condensador generalmente necesitan",
 "choices": ["Solo baterías", "Alimentación fantasma", "Ninguna alimentación", "Solo un cable USB"],
 "explanation": "Los condensadores necesitan alimentación fantasma de 48V."}
],
"deeper": """Un estudio casero es una cadena de señal más una habitación. Gasta el dinero donde mejore lo que oyes y lo que capturas, en este orden: el monitoreo y el tratamiento de la habitación, luego un buen micrófono y una buena interfaz, y después todo lo demás.

Fundamentos del audio digital. Una interfaz de audio convierte las señales analógicas a digitales, y de vuelta. La frecuencia de muestreo determina cuántas muestras por segundo se graban; según el teorema de Nyquist, debe ser más del doble de la frecuencia más alta que quieres capturar. El oído humano llega a unos 20 kHz, así que tanto 44.1 kHz (el estándar del CD) como 48 kHz (el estándar del video) capturan todo el rango. Las frecuencias más altas sobre todo aumentan el tamaño de los archivos y la carga de procesamiento. La profundidad de bits fija el rango dinámico: grabar a 24 bits ofrece unos 144 dB de rango teórico, mucho más de lo necesario, lo que da bastante margen sin ruido. Muchas interfaces y grabadoras modernas también admiten 32 bits de coma flotante, lo que hace mucho menos probable la saturación digital al grabar.

Latencia y tamaño del búfer. La computadora procesa el audio en bloques; los búferes más grandes le dan más tiempo al procesador (menos clics y cortes), pero agregan retraso. Al grabar, usa un búfer pequeño (de unas 64 a 128 muestras) o el monitoreo directo de la interfaz, para que quien interpreta se oiga sin retraso. Al mezclar, aumenta el búfer para usar más plugins.

Monitoreo. Los monitores de estudio buscan un sonido preciso, no favorecedor. Colócalos formando un triángulo equilátero con tu cabeza, con los tweeters a la altura de los oídos y el escritorio centrado en el ancho de la habitación para que los reflejos sean simétricos. Muchos ingenieros empiezan con la posición de escucha a aproximadamente el 38 por ciento del largo de la habitación desde la pared frontal, una regla práctica común para evitar cancelaciones graves en los bajos. Usa almohadillas de desacople o pedestales, y revisa las mezclas en audífonos, audífonos de botón, el coche y las bocinas del teléfono.

Audífonos. Los audífonos cerrados evitan que el sonido se filtre a los micrófonos al grabar. Los abiertos suelen ser más naturales para mezclar. Un programa de corrección de sala puede ayudar con la respuesta de frecuencia de los audífonos y las bocinas, pero no puede corregir problemas de tiempo como el eco.

Ganancia y niveles. Ajusta la ganancia de entrada para que las partes más fuertes lleguen muy por debajo de 0 dBFS; con audio de 24 bits, unos niveles promedio de alrededor de −18 dBFS y picos de −10 a −6 dBFS son más que suficientes. Subir la ganancia no mejora la calidad en la grabación digital; solo aumenta el riesgo de saturar.

Hábitos de trabajo. Usa plantillas para las sesiones comunes, nombres de archivo constantes y respaldos (la regla 3-2-1: tres copias, en dos medios, una fuera del lugar). Mantén los cables etiquetados y el espacio cómodo, porque la creatividad sufre en un montaje frustrante.""",
"practice": [
{"task": "Planea un estudio casero con un presupuesto de unos 600 dólares. Enumera cada artículo, su propósito y un precio aproximado, y explica tus prioridades.",
 "answer": "Ejemplo: interfaz de audio de dos entradas (de 120 a 180 dólares); micrófono de condensador de diafragma grande o dinámico (de 100 a 150); audífonos cerrados (100); monitores de estudio pequeños (de 200 a 300 el par), u omitir los monitores al principio y usar buenos audífonos; pedestal, filtro antipop y cable (40); una DAW gratuita o incluida; paneles acústicos hechos en casa (de 50 a 100). Una respuesta sólida da prioridad al tratamiento de la habitación y al monitoreo, explica las elecciones (un micrófono dinámico en una habitación sin tratar capta menos reflejos) y evita gastar primero en plugins."},
{"task": "Un cantante oye un eco de su propia voz en los audífonos mientras graba. Explica la causa y dos soluciones.",
 "answer": "El retraso es latencia: la señal pasa por el búfer de procesamiento de la computadora y por los plugins antes de volver a los audífonos. Soluciones: bajar el tamaño del búfer (por ejemplo, a 64 o 128 muestras) mientras se graba, desactivar los plugins pesados en la pista de grabación o usar el monitoreo directo de la interfaz (oír la entrada antes de que pase por la computadora). Algunas DAW tienen modos de monitoreo de baja latencia. Vuelve a subir el búfer al mezclar."},
{"task": "Calcula cuánto almacenamiento necesita una canción estéreo de 4 minutos con 24 pistas a 48 kHz y 24 bits (pistas mono).",
 "answer": "Cada pista mono: 48,000 muestras por segundo × 3 bytes (24 bits) = 144,000 bytes por segundo, unos 8.64 MB por minuto. Cuatro minutos ≈ 34.6 MB por pista. Veinticuatro pistas ≈ 830 MB, antes de las tomas alternativas, que pueden multiplicar esa cifra. A 96 kHz, se duplica. Una respuesta sólida muestra el cálculo y señala que los respaldos duplican o triplican las necesidades de almacenamiento."}
]
},
{
"title": "Acústica y técnica de micrófono",
"objective": "Mejorar el sonido de la habitación y colocar los micrófonos para lograr grabaciones limpias y naturales.",
"content": """La habitación da forma a tu sonido tanto como tu equipo. Las superficies duras y paralelas causan reflejos, ecos y unos bajos desiguales que complican las grabaciones y las mezclas.

Problemas de la habitación:
- Reflejos y eco flotante (flutter echo): el sonido que rebota entre paredes desnudas.
- Ondas estacionarias y modos de la sala: ciertas frecuencias graves se acumulan o se cancelan en distintos puntos.
- Ruido exterior: tráfico, aire acondicionado y calefacción, vecinos.

Tratamiento frente a aislamiento. El tratamiento acústico controla el sonido dentro de la habitación: paneles de absorción, trampas de graves y difusores. El aislamiento impide que el sonido entre o salga y requiere masa y una construcción sellada; la espuma no aísla.

Tratamiento práctico:
- Coloca paneles de absorción en los puntos de primera reflexión, a los lados y por encima de tu posición de escucha, y detrás del micrófono.
- Las trampas de graves en las esquinas ayudan con los bajos.
- Ayudan los tapetes, las cortinas, los libreros, los sillones y los clósets llenos de ropa.
- Graba las voces de frente a un material absorbente, no a una pared desnuda, o usa una pantalla vocal portátil más unas cobijas.
- No te sientes exactamente en el centro de la habitación, donde los problemas de graves suelen ser peores.

Los patrones polares describen desde dónde capta el sonido un micrófono:
- Cardioide: capta sobre todo desde el frente; el más común para voces e instrumentos.
- Omnidireccional: capta desde todas las direcciones; natural, pero capta más la habitación.
- Figura 8: capta por delante y por detrás y rechaza los lados.

Técnica de micrófono:
- Distancia: más cerca da más sonido directo, más graves por el efecto de proximidad y menos habitación; más lejos da más habitación y un tono natural. Para las voces, unos 15 a 30 centímetros son un buen punto de partida.
- Usa un filtro antipop para frenar las plosivas, las ráfagas de aire de los sonidos P y B.
- Inclina un poco el micrófono fuera del eje para reducir la aspereza y la sibilancia (los sonidos S agudos).
- Experimenta: mueve el micrófono y escucha; los cambios pequeños hacen grandes diferencias.
- Instrumentos: para la guitarra acústica, empieza cerca de donde el mástil se une al cuerpo, a unos 15 a 30 centímetros, no directamente frente a la boca, que suena retumbante. Para los amplificadores de guitarra, pon un micrófono dinámico cerca del cono de la bocina; moverlo del centro hacia la orilla cambia el brillo.

Estructura de ganancia al grabar. Ajusta la ganancia del preamplificador para que los picos lleguen a unos −12 a −6 dBFS y quede margen. A 24 bits no hace falta grabar muy fuerte; la saturación no se puede deshacer.""",
"example": """Las grabaciones de un cantante suenan encajonadas y con eco en una recámara pequeña. Cuelga dos cobijas gruesas detrás de él y una detrás del micrófono, saca el micrófono del centro de la habitación, agrega un filtro antipop y canta a unos 20 centímetros, un poco fuera del eje.

Las nuevas voces suenan claras y secas, listas para agregarles reverberación después.""",
"terms": [
{"t": "Tratamiento acústico", "d": "Materiales que controlan los reflejos y las resonancias dentro de una habitación."},
{"t": "Cardioide", "d": "Un patrón de micrófono que capta sobre todo desde el frente."},
{"t": "Efecto de proximidad", "d": "El refuerzo de graves que se produce cuando un micrófono direccional está muy cerca de la fuente."}
],
"apply": "Graba la misma frase vocal o instrumental en tres puntos de tu habitación y a dos distancias. Compáralas, elige la mejor y mejora ese punto con cobijas, paneles o muebles.",
"quiz": [
{"q": "Los paneles de espuma en una pared principalmente",
 "choices": ["Aíslan la habitación", "Reducen los reflejos dentro de la habitación", "Aumentan los graves", "Bloquean por completo el ruido del tráfico"],
 "explanation": "El tratamiento controla los reflejos, no aísla."},
{"q": "Un filtro antipop reduce",
 "choices": ["Las plosivas", "La latencia", "La saturación", "El zumbido"],
 "explanation": "Frena las ráfagas de aire de los sonidos P y B."},
{"q": "Acercar mucho un micrófono cardioide a quien canta",
 "choices": ["Reduce los graves", "Aumenta los graves por el efecto de proximidad", "Elimina la voz", "Cambia la tonalidad"],
 "explanation": "El efecto de proximidad refuerza los graves."}
],
"deeper": """Una habitación agrega su propio sonido a todo lo que grabas y oyes. Entender cómo se comporta el sonido te permite tratar una habitación con eficacia y colocar los micrófonos para obtener el resultado que buscas.

El sonido en las habitaciones. El sonido viaja a unos 343 metros por segundo en el aire a temperatura ambiente. La longitud de onda es igual a la velocidad dividida entre la frecuencia: una onda de 100 Hz mide unos 3.4 metros, mientras que una de 10 kHz mide unos 3.4 centímetros. Por eso la espuma delgada absorbe las frecuencias agudas, pero casi no hace nada con las graves. Los absorbentes porosos funcionan mejor cuando tienen al menos alrededor de un cuarto de la longitud de onda de grosor (o están separados de la pared), así que tratar los graves requiere paneles gruesos y trampas de graves en las esquinas.

Problemas de la habitación:
- Las primeras reflexiones de las paredes cercanas, el escritorio y el techo llegan justo después del sonido directo y emborronan la imagen estéreo y el tono.
- Eco flotante: ecos rápidos que se repiten entre superficies duras y paralelas.
- Modos de la sala (ondas estacionarias): frecuencias graves que se acumulan o se cancelan en ciertos puntos, según las dimensiones de la habitación. Hacen que los graves suenen distinto en distintos lugares.
- Tiempo de reverberación (RT60): lo que tarda el sonido en decaer 60 dB. Las habitaciones caseras pequeñas suelen tener un decaimiento desigual, demasiado largo en los graves.

Prioridades del tratamiento:
1. Absorbe los puntos de primera reflexión en las paredes laterales y el techo, entre los monitores y quien escucha. Usa el truco del espejo: siéntate en la posición de escucha mientras alguien mueve un espejo a lo largo de la pared; donde veas una bocina, coloca un panel.
2. Trampas de graves en las esquinas, donde se acumula la presión de los graves.
3. Un panel detrás de la posición de escucha o difusión en la pared trasera.
4. Para grabar voces, rodea la zona de quien canta con absorción (un filtro de reflexión, cobijas o un clóset lleno de ropa).

Tipos de micrófono. Los micrófonos dinámicos son resistentes, aguantan fuentes fuertes y captan menos el sonido de la habitación a distancia. Los micrófonos de condensador son más sensibles y detallados, ideales en habitaciones tratadas. Los micrófonos de cinta ofrecen agudos suaves y un patrón en figura 8.

Patrones polares. El cardioide rechaza el sonido de atrás; el supercardioide y el hipercardioide son más cerrados, con un poco de captación trasera; el omnidireccional oye en todas las direcciones y capta el sonido de la habitación; la figura 8 capta por delante y por detrás y rechaza los lados.

Técnicas de colocación:
- Efecto de proximidad: los micrófonos direccionales refuerzan los graves a medida que la fuente se acerca. Úsalo para dar calidez, o aléjate para reducir el retumbe.
- La regla 3:1: al usar varios micrófonos, colócalos al menos tres veces más lejos entre sí que de sus fuentes para reducir los problemas de fase.
- Mueve el micrófono antes de recurrir al ecualizador. Los cambios pequeños de posición y de ángulo cambian el tono de forma drástica.
- Revisa la fase al combinar micrófonos sobre una misma fuente (como arriba y abajo de una caja, o dos micrófonos en un amplificador de guitarra); invertir la polaridad puede recuperar los graves perdidos.""",
"practice": [
{"task": "Calcula las longitudes de onda de 80 Hz, 1 kHz y 8 kHz en el aire, y explica lo que implican para el tratamiento de la habitación.",
 "answer": "Longitud de onda = 343 ÷ frecuencia. 80 Hz ≈ 4.3 m; 1 kHz ≈ 0.34 m; 8 kHz ≈ 4.3 cm. La espuma delgada (de 2 a 5 cm) puede absorber bien los 8 kHz y algo de 1 kHz, pero apenas afecta a los 80 Hz, donde un cuarto de longitud de onda mide más de un metro. Controlar las frecuencias graves requiere absorbentes gruesos, cámaras de aire y trampas de graves en las esquinas, además de una colocación que evite los picos y los huecos de los modos de la sala."},
{"task": "Usa el truco del espejo (o un diagrama) para identificar los puntos de primera reflexión en una habitación donde escuches música. Describe dónde colocarías cuatro paneles.",
 "answer": "Una respuesta sólida describe: un panel en cada pared lateral, en el punto donde el espejo muestra el monitor desde la posición de escucha (a menudo un poco delante de quien escucha); uno en el techo entre los monitores y quien escucha (una \"nube\"), y uno en la pared frontal detrás de los monitores o una trampa de graves en una esquina delantera. También menciona tratar la pared trasera con absorción o difusión si es posible, y centrar el montaje en el ancho de la habitación."},
{"task": "Grabas una guitarra acústica con un micrófono y suena retumbante. Enumera cuatro ajustes que probarías antes de usar el ecualizador.",
 "answer": "1) Mover el micrófono lejos de la boca de la guitarra, hacia donde el mástil se une al cuerpo (alrededor de los trastes 12 a 14). 2) Aumentar la distancia para reducir el efecto de proximidad. 3) Cambiar el ángulo para que el micrófono no apunte directamente a la boca. 4) Probar otro micrófono u otro patrón (por ejemplo, un condensador de diafragma pequeño o un patrón omnidireccional, que no tiene efecto de proximidad). También revisa la posición en la habitación: alejar a quien toca de las esquinas y las paredes puede reducir la acumulación de graves."}
]
},
{
"title": "Grabar voces e instrumentos",
"objective": "Hacer sesiones de grabación eficientes y capturar interpretaciones sólidas con comping y punch-ins.",
"content": """Una gran grabación captura una gran interpretación. La calidad técnica importa, pero la emoción y la energía importan más.

Preparar una sesión:
- Define la tonalidad, el tempo y el arreglo antes de grabar.
- Crea una pista guía o un demo preliminar.
- Prepara una mezcla de audífonos que le guste a quien interpreta: a menudo con más de su propia voz o instrumento y de los elementos que le ayudan a mantener el tiempo y la afinación.
- Calienta las voces y los instrumentos; afina los instrumentos antes de cada toma.
- Nombra las pistas y configura el clic y la cuenta de entrada.

Grabar voces:
- Haz que quien canta esté cómodo: iluminación, agua (a temperatura ambiente), descansos.
- Graba varias tomas completas y luego concéntrate en las secciones.
- Dirige con indicaciones específicas y positivas: Más aire en la estrofa, Empuja el último verso del coro.
- Después de la voz principal, graba los dobles (la misma parte cantada otra vez para dar cuerpo), las armonías y las improvisaciones (ad-libs).
- Pon atención a la afinación y al tiempo, pero da prioridad a la emoción; los pequeños defectos se pueden corregir o pueden aportar carácter.

Comping. Viene de compiling, compilar: elegir las mejores partes de varias tomas para construir una sola interpretación compuesta. La mayoría de las DAW admiten carriles de tomas para facilitar el comping. Haz fundidos cruzados entre las piezas para evitar clics.

Punch-in. Volver a grabar solo una sección de una toma, haciendo que la DAW grabe únicamente entre puntos definidos. Usa un pre-roll para que quien interpreta oiga la música antes del punch.

Grabar instrumentos:
- Batería: desde un solo micrófono aéreo en montajes sencillos hasta muchos micrófonos; pueden aparecer problemas de fase cuando varios micrófonos captan la misma fuente.
- Bajo y guitarra eléctrica: graba señales DI (entrada directa) en la entrada de instrumento de la interfaz y, si quieres, un micrófono en el amplificador. Una DI limpia te permite hacer reamping o usar simuladores de amplificador después.
- Instrumentos acústicos: experimenta con la colocación; un micrófono bien colocado a menudo supera a varios.

Edición. Limpia el ruido entre frases, ajusta el tiempo con suavidad con las herramientas de edición de tu DAW y usa la corrección de afinación de forma sutil o como efecto creativo. Conserva las tomas originales.

Orden en los archivos de sesión. Nombra con claridad las tomas y las listas de reproducción, anota las mejores tomas y exporta stems o una mezcla preliminar después de cada sesión.""",
"example": """Una cantante graba cinco pasadas de una estrofa. El productor hace el comping de los mejores versos de las tomas 2, 3 y 5, hace un punch-in de una sola palabra en el último verso y graba dos dobles y una armonía para el coro.

La voz terminada se siente pulida y natural a la vez.""",
"terms": [
{"t": "Comping", "d": "Combinar las mejores secciones de varias tomas en una sola interpretación."},
{"t": "Punch-in", "d": "Grabar encima solo de una sección seleccionada de una toma."},
{"t": "DI", "d": "Entrada directa; grabar la señal de un instrumento directamente, sin micrófono."}
],
"apply": "Graba la voz principal o el instrumento principal de tu canción con al menos tres tomas. Haz el comping de la mejor interpretación, haz un punch-in para una corrección y graba un doble o una armonía.",
"quiz": [
{"q": "Construir una interpretación con las mejores partes de varias tomas es",
 "choices": ["Masterizar", "Hacer comping", "Panear", "Mezclar"],
 "explanation": "Eso es el comping."},
{"q": "Grabar una señal DI limpia de guitarra te permite",
 "choices": ["Evitar afinar", "Cambiar el sonido del amplificador después", "Saltarte la mezcla", "Grabar voces"],
 "explanation": "Las pistas DI se pueden reamplificar."},
{"q": "Al dirigir a quien canta, lo mejor es",
 "choices": ["Criticar con dureza", "Dar indicaciones específicas y positivas", "No decir nada", "Corregirlo todo después"],
 "explanation": "El ánimo específico mejora las tomas."}
],
"deeper": """Las grandes grabaciones nacen de la preparación, de una persona cómoda al interpretar y de una captura limpia. El trabajo del ingeniero es hacer que la tecnología desaparezca para que el artista pueda interpretar.

Preparación:
- Fija primero la tonalidad, el tempo y el arreglo. Cambiarlos después de grabar desperdicia interpretaciones.
- Haz una pista provisional o guía y una pista de clic o un bucle de batería.
- Prepara hojas de letra con números de compás y un plan de sesión con las tomas que necesitas.
- Calienta la voz de quien canta con ejercicios antes de grabar, y ten agua a temperatura ambiente a la mano.
- Revisa la mezcla de audífonos: quienes interpretan cantan y tocan mejor cuando se oyen con claridad y con un poco de reverberación.

Técnica de grabación vocal:
- Distancia: de 15 a 30 centímetros de un micrófono de condensador es un punto de partida común; más cerca para intimidad y calidez, más lejos para cantantes potentes.
- Usa un filtro antipop para reducir las plosivas "p" y "b", y una suspensión antichoque para reducir el ruido del piso.
- Inclina un poco el micrófono fuera del eje si la sibilancia (los sonidos "s") es áspera.
- Pide a quien canta que se aleje en las notas fuertes o que use el cuerpo para manejar la dinámica, lo que ahorra compresión después.
- Mantén la ganancia conservadora: picos muy por debajo de 0 dBFS.

Instrumentos:
- Guitarra acústica: un micrófono cerca de los trastes 12 a 14, o un par estéreo.
- Amplificador de guitarra eléctrica: un micrófono dinámico cerca de la rejilla de la bocina, colocado entre el centro del cono (brillante) y la orilla (más oscuro). Graba también una señal DI (entrada directa) limpia, para poder hacer reamping o cambiar el tono después.
- Bajo: a menudo se graba por DI y con un micrófono en el amplificador, y se mezclan ambos.
- Batería: desde un par aéreo hasta muchos micrófonos cercanos; revisa la fase entre micrófonos.

Tomas y comping. Graba varias tomas completas y luego haz el "comping" (la compilación) de las mejores frases en una sola interpretación. Los punch-ins vuelven a grabar secciones pequeñas. Los productores toman notas durante las tomas (por ejemplo, "toma 3, verso 2, excelente") para agilizar el comping. No edites de más: una afinación y un tiempo perfectos pueden quitar la emoción que hace especial una interpretación.

Producir interpretaciones. Los productores con experiencia dirigen con comentarios específicos y alentadores: "Apóyate en la última palabra del verso", "Imagina que se lo cuentas a un amigo". Reconocen el cansancio y programan temprano las partes más exigentes. Grabar las primeras tomas, incluso los calentamientos, a menudo captura algo mágico.

Dobles y capas. Grabar dos veces la misma parte (double-tracking) y las armonías agregan amplitud y riqueza. Los dobles reales suenan más naturales que las copias de la misma toma, que producen un efecto de fase.""",
"practice": [
{"task": "Escribe un plan de sesión para grabar la voz principal, los dobles y las armonías de una canción de tres minutos en una sesión de tres horas.",
 "answer": "Ejemplo: de 0:00 a 0:20, montaje, prueba de sonido y mezcla de audífonos; de 0:20 a 0:35, calentamiento vocal; de 0:35 a 1:35, voz principal, de cuatro a seis tomas completas y luego punch-ins por secciones; de 1:35 a 1:50, descanso; de 1:50 a 2:20, dobles para los coros; de 2:20 a 2:45, armonías e improvisaciones; de 2:45 a 3:00, respaldo de archivos y notas sobre las mejores tomas. Una respuesta sólida pone el trabajo más exigente mientras la voz está fresca e incluye descansos y respaldos."},
{"task": "La voz de una cantante tiene sonidos \"s\" ásperos y golpes fuertes en la \"p\". Enumera tres correcciones de grabación y una de mezcla para cada problema.",
 "answer": "Sibilancia: inclinar un poco el micrófono fuera del eje; subir o bajar un poco el micrófono; probar un micrófono más oscuro. Corrección de mezcla: un de-esser. Plosivas: usar un filtro antipop; colocar el micrófono un poco a un lado de la boca; aumentar la distancia. Corrección de mezcla: un filtro pasa altos y ganancia de clip o edición para reducir cada golpe. Las buenas respuestas prefieren corregir en la fuente."},
{"task": "Graba o imagina tres tomas de un verso vocal. Explica cómo harías su comping y qué evitarías.",
 "answer": "Escucha cada frase en todas las tomas, marca la mejor versión de cada verso, primero por la emoción y después por la precisión técnica, y luego ármalas en una pista de comping con fundidos cruzados cortos en los puntos de edición, de preferencia en respiraciones o consonantes. Comprueba que el tono y la energía se mantengan entre frases. Evita elegir solo por la afinación correcta, quitar de más las respiraciones o unir palabras de tomas distintas en las que el tono cambia de forma notoria."}
]
},
{
"title": "MIDI, beats y sampleo",
"objective": "Programar baterías e instrumentos virtuales con MIDI y usar samples de forma legal.",
"content": """Gran parte de la música moderna se produce dentro de la computadora con MIDI, instrumentos virtuales y samples.

El MIDI (Musical Instrument Digital Interface) son datos, no sonido: registra qué notas se tocan, cuándo, con qué fuerza (velocidad) y durante cuánto tiempo. Un instrumento virtual convierte el MIDI en sonido, así que puedes cambiar el instrumento, las notas o el tiempo en cualquier momento.

El piano roll muestra las notas MIDI como barras en una cuadrícula: la altura en vertical y el tiempo en horizontal. Puedes dibujar las notas, tocarlas con un controlador y editarlas libremente.

Programar baterías:
- Empieza con el bombo, la caja o el aplauso, y los hi-hats.
- Varía la velocidad para que los golpes no sean todos idénticos; las notas fantasma son golpes suaves que agregan groove.
- Cuantiza, es decir, ajusta las notas a la cuadrícula, pero no siempre al 100 por ciento; una cuantización parcial o el swing mantienen una sensación humana.
- Usa redobles (fills) y variaciones para marcar los cambios de sección.
- Los 808: bombos afinados, populares en el hip-hop y el trap; afínalos a la tonalidad de la canción.

Instrumentos virtuales y diseño de sonido. Los sintetizadores crean sonidos a partir de osciladores, filtros, envolventes y LFO. Aprende bien un sintetizador. Una envolvente (ADSR: ataque, decaimiento, sostenimiento y liberación) da forma a cómo empieza y termina un sonido. Un filtro quita frecuencias; un barrido de filtro pasa bajos es un efecto clásico de subida.

Bucles y paquetes de samples. Los bucles libres de regalías y los sonidos sueltos (one-shots) de paquetes de samples confiables tienen licencia para usarse en tu música, por lo general sin más autorizaciones. Lee la licencia: algunas restringen usar los bucles como elemento principal de una pista que se venda como paquete de samples o biblioteca.

Samplear grabaciones. Usar parte de la grabación de otra persona, aunque sea un segundo, en general requiere liberar dos derechos: el de la grabación sonora (el máster), que suele pertenecer a un sello, y el de la composición, que pertenece a las editoriales y a los autores. La liberación puede tomar tiempo y dinero. Los samples sin liberar pueden causar retiros de las plataformas, pérdida de regalías y demandas.
Alternativas:
- Volver a tocar o interpolar: graba tú la parte de nuevo; esto evita la licencia del máster, pero sigue requiriendo el permiso de los dueños de la composición.
- Samples libres de regalías.
- Samplea composiciones de dominio público en tus propias grabaciones, o grabaciones que estén claramente en el dominio público o con licencia para reutilizarse.

Consejos creativos. Corta, cambia la afinación, invierte y vuelve a samplear tus propias grabaciones para crear texturas únicas. Guarda tus mejores sonidos como presets para ir armando tu biblioteca de sonidos personal.""",
"example": """Una productora quiere usar una línea de metales de un disco de soul de los años setenta. Liberar el máster es demasiado caro, así que contrata a un trompetista para volver a tocar la línea y contacta a la editorial para obtener una licencia de interpolación, y acuerda ceder una parte de la edición.

Sus baterías usan variaciones de velocidad y una cuantización con 60 por ciento de swing, lo que le da al beat una sensación humana.""",
"terms": [
{"t": "MIDI", "d": "Datos digitales que describen notas y controles musicales, no el audio en sí."},
{"t": "Cuantizar", "d": "Alinear las notas a una cuadrícula rítmica."},
{"t": "Interpolación", "d": "Volver a grabar parte de una composición existente en lugar de samplear la grabación original."}
],
"apply": "Programa un patrón de batería de 8 compases con variaciones de velocidad y swing, agrega una línea de bajo y acordes con instrumentos virtuales, y haz una lista de cada sample o bucle que usaste con su licencia.",
"quiz": [
{"q": "Los datos MIDI contienen",
 "choices": ["Ondas de sonido grabadas", "Información de notas, tiempo y velocidad", "Archivos MP3", "Solo letras"],
 "explanation": "El MIDI son datos de interpretación."},
{"q": "Samplear una grabación comercial normalmente requiere liberar",
 "choices": ["Nada si es corto", "Tanto la grabación máster como la composición", "Solo la letra", "Solo el arte del álbum"],
 "explanation": "Hay dos derechos en juego."},
{"q": "Volver a grabar la melodía de una canción existente en lugar de samplearla sigue requiriendo",
 "choices": ["Ningún permiso", "El permiso de los dueños de la composición", "Solo una licencia del máster", "Una marca registrada"],
 "explanation": "Las interpolaciones usan la composición."}
],
"deeper": """El MIDI y el sampleo están en el centro de la producción moderna, y ambos tienen aspectos técnicos y legales que todo productor debe entender.

El MIDI a fondo. El MIDI 1.0, presentado en 1983, envía datos de interpretación: números de nota, velocidad (qué tan fuerte, de 0 a 127), duración de la nota, pitch bend, modulación y cambios de control como el sostenido. Usa 16 canales por puerto. El MIDI 2.0, adoptado en 2020, agrega mayor resolución (datos de velocidad y de control mucho más finos), expresión por nota y comunicación en ambos sentidos entre dispositivos. El MPE (MIDI Polyphonic Expression) permite que los controladores envíen la expresión por separado para cada nota, y lo usan teclados y controladores expresivos.

Hacer que las partes programadas se sientan humanas:
- Variación de velocidad: los bateristas reales no golpean cada nota igual. Varía las velocidades del hi-hat y acentúa los tiempos fuertes.
- Tiempo: usa una intensidad de cuantización menor al 100 por ciento, swing o plantillas de groove extraídas de interpretaciones reales.
- Notas fantasma: las notas suaves entre los golpes principales agregan groove en la batería y el bajo.
- La duración y la articulación de las notas importan en los instrumentos virtuales, sobre todo en las cuerdas y los metales. Usa keyswitches para cambiar de articulación (legato, staccato) y la modulación para la dinámica.
- Escribe para el registro y la técnica reales del instrumento; un violín no puede tocar por debajo de su cuerda más grave.

Selección de sonidos. Elige sonidos que encajen en los rangos de frecuencia de la mezcla y en lo que espera el género. Un bajo 808 potente y un bombo marcado necesitan compartir los graves, a menudo afinando el 808 a la tonalidad de la canción y usando compresión con sidechain.

La ley del sampleo. Una grabación que sampleas tiene dos derechos de autor: el de la grabación máster (que suele pertenecer al sello) y el de la composición de fondo (que pertenece a las editoriales). Usar un sample requiere una licencia de ambos. Una interpolación (volver a grabar tú mismo parte de una canción) evita la licencia del máster, pero sigue requiriendo permiso para la composición. Los tribunales de Estados Unidos han discrepado sobre si los samples muy cortos necesitan licencia: la decisión de 2005 del Sexto Circuito en Bridgeport Music v. Dimension Films dijo "consigue una licencia o no samplees", mientras que el Noveno Circuito en 2016 (VMG Salsoul v. Ciccone) sostuvo que un sample diminuto e irreconocible podía ser de minimis (insignificante). Por esta incertidumbre, la práctica profesional es liberar los samples antes del lanzamiento. Los samples sin liberar pueden causar retiros, pérdida de regalías y demandas.

La liberación de samples en la práctica. Identifica a los dueños (el sello y las editoriales), pide permiso con los detalles del uso y negocia tarifas o una parte de la composición. La liberación puede tardar semanas o meses, así que empieza pronto.

Paquetes de samples y bucles libres de regalías. La mayoría de los paquetes te dan licencia para usar los sonidos en tu propia música, pero lee los términos: algunos prohíben usar los samples en otros paquetes de samples, y algunos bucles de ciertas fuentes han causado disputas cuando se usaron en canciones exitosas. Guarda registros de dónde viene cada sample.""",
"practice": [
{"task": "Programa un patrón de batería de cuatro compases y humanízalo: varía las velocidades, agrega notas fantasma y usa una intensidad de cuantización del 85 por ciento con un poco de swing. Compáralo con la versión robótica.",
 "answer": "Una respuesta sólida describe cambios concretos: hi-hats con velocidades alternadas (por ejemplo, 100, 70, 90, 65), tiempos fuertes acentuados, dos notas fantasma de caja a baja velocidad (alrededor de 30 a 40) antes del tiempo 2 o 4, un bombo con un tiempo ligeramente variado y 55 por ciento de swing en las semicorcheas. La versión humanizada debería sentirse más viva y con más groove, mientras que la robótica se siente rígida. Grabar ambas y compararlas es el aprendizaje clave."},
{"task": "Quieres usar en tu beat un riff de guitarra de dos segundos de un disco de soul de los años setenta. Enumera los pasos para liberarlo y una alternativa si la liberación fracasa.",
 "answer": "Pasos: 1) Identifica al dueño del máster (el sello) y a los dueños de la composición (las editoriales), usando las bases de datos de las sociedades de gestión y la información del sello. 2) Prepara una solicitud que describa tu uso, la duración y el plan de lanzamiento. 3) Solicita una licencia de uso del máster y una licencia de la composición (o una parte de la edición de la nueva canción). 4) Negocia tarifas o repartos y consigue acuerdos firmados antes del lanzamiento. Alternativas: volver a tocar tú el riff (interpolación, que sigue requiriendo el permiso de la composición), encargar un riff original parecido que no copie los elementos protegidos o usar un sample con licencia de una biblioteca."},
{"task": "Afina un bajo 808 a la tonalidad de tu canción. Si la canción está en A menor, ¿a qué nota afinarías la fundamental del 808 y por qué?",
 "answer": "Afina el 808 a A (a menudo A1, unos 55 Hz) para que su altura coincida con la tónica, y luego toca las demás notas siguiendo las fundamentales de los acordes o la línea de bajo. Afinarlo evita choques con la armonía y ayuda a que los graves suenen llenos y claros. Una respuesta sólida también menciona comprobar que el bombo y el 808 no se superpongan de forma destructiva, usando compresión con sidechain o el arreglo para que compartan las frecuencias graves."}
]
}
]
}
