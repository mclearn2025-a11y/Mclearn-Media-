UNIT = {
"title": "Sonido y producción",
"summary": "Grabar diálogos limpios, dirigir un set eficiente, la continuidad y el manejo de los datos.",
"lessons": [
{
"title": "Grabar el sonido de producción",
"objective": "Grabar diálogos limpios y un tono de sala útil con los micrófonos y los ajustes adecuados.",
"content": """El público perdona las imágenes imperfectas, pero un mal sonido hace que una película se sienta de aficionados. El sonido de producción se enfoca en captar un diálogo limpio y claro.

Micrófonos:
- Micrófono de cañón en una pértiga (boom): el estándar para el diálogo en cine. Capta el sonido sobre todo desde la dirección a la que apunta. El microfonista lo sostiene justo fuera de cuadro, normalmente por encima de los actores y apuntando a su boca.
- Micrófonos de solapa (lavalier): micrófonos pequeños que se prenden en la ropa o se esconden en ella, a menudo inalámbricos. Útiles en los planos generales, con actores en movimiento y en lugares ruidosos. Escóndelos con cuidado para evitar el roce de la ropa.
- Micrófonos montados en la cámara: prácticos, pero por lo general demasiado lejos de los actores para un buen diálogo; úsalos sobre todo como sonido de referencia.
- Los teléfonos pueden ser buenas grabadoras de respaldo cuando se colocan cerca de los actores con un micrófono de solapa conectado.

Colocación del micrófono. Entre más cerca esté el micrófono de la fuente, mejor es la relación entre el diálogo y el ruido de fondo. Apunta el micrófono a la boca. Mantenlo fuera del cuadro y cuida las sombras de la pértiga.

Ajustes de grabación:
- Graba en una grabadora de audio aparte siempre que sea posible, lo que se llama sonido de doble sistema. Usa archivos WAV de 48 kHz y 24 bits, el estándar del cine.
- Ajusta los niveles para que los picos del diálogo queden entre −12 y −6 dBFS. Nunca dejes que lleguen a 0 dBFS, porque se produce saturación (clipping), una distorsión que no se puede reparar.
- Monitorea siempre con audífonos cerrados.
- Muchas grabadoras ofrecen una pista de seguridad grabada a un nivel más bajo.

Sincronización. Usa una claqueta al inicio de cada toma: el golpe visual y el pico de sonido se alinean en la edición. Muchos programas de edición también pueden sincronizar automáticamente usando las formas de onda del audio.

Controlar el ruido. Antes de grabar:
- Apaga refrigeradores, ventiladores, aire acondicionado y teléfonos (pero deja una nota en el refrigerador para volver a encenderlo).
- Cierra las ventanas; organiza el rodaje en torno al tráfico y los aviones.
- Suaviza las habitaciones con eco con cobijas, tapetes y muebles.
- Pide silencio en el set; anuncia que se está grabando y espera un momento antes de la acción.

Tono de sala (room tone). Graba de 30 a 60 segundos de silencio en cada locación con todos quietos. Los editores lo usan para llenar huecos y suavizar los cortes entre tomas.

Líneas sueltas (wild lines) y efectos de sonido. Si el ruido arruina una línea, grábala otra vez en el set como línea suelta, sin cámara. Graba también sonidos útiles, como las puertas y los pasos en la locación.""",
"example": """En una escena en un café, la máquina de espresso ruge entre tomas. La sonidista le pide al dueño que la apague durante las tomas, pone micrófonos de solapa a los dos actores y usa la pértiga desde arriba.

Los niveles tienen picos de alrededor de −10 dBFS. Después de la última toma, graba 60 segundos de tono de sala y luego la máquina de espresso sola, para agregarla de forma sutil en la mezcla.""",
"terms": [
{"t": "Micrófono de cañón", "d": "Un micrófono direccional, por lo general en una pértiga, que capta el sonido sobre todo desde donde apunta."},
{"t": "Saturación (clipping)", "d": "La distorsión que se produce cuando los niveles de audio superan el máximo, y que no se puede reparar."},
{"t": "Tono de sala", "d": "Una grabación del sonido de fondo natural de una locación, sin diálogo."}
],
"apply": "Graba las mismas líneas de tres maneras: con el micrófono de la cámara, con un micrófono de solapa y con un micrófono de cañón en pértiga o un teléfono sostenido cerca y fuera de cuadro. Compáralas y luego graba el tono de sala de cada una de tus locaciones.",
"quiz": [
{"q": "Un audio con picos en 0 dBFS",
 "choices": ["Sonará ideal", "Se saturará y distorsionará", "Quedará en silencio", "Se sincronizará automáticamente"],
 "explanation": "0 dBFS es el máximo; por encima se produce la saturación."},
{"q": "El tono de sala se usa para",
 "choices": ["Reemplazar el diálogo", "Llenar huecos y suavizar los cortes", "Agregar música", "Sincronizar la cámara"],
 "explanation": "Los editores usan el tono de sala para llenar el silencio."},
{"q": "La frecuencia de muestreo estándar para el audio de cine es",
 "choices": ["22 kHz", "44.1 kHz", "48 kHz", "96 MHz"],
 "explanation": "48 kHz es el estándar de cine y video."}
],
"deeper": """La meta del sonidista de producción es un diálogo limpio y constante con el que el equipo de posproducción pueda trabajar. La mayor parte del oficio consiste en la distancia, la dirección y el control del entorno.

La distancia lo es todo. La ley del inverso del cuadrado se aplica al sonido: reducir a la mitad la distancia entre el micrófono y la boca casi cuadruplica la intensidad del sonido en relación con la habitación, lo que mejora la relación entre la voz y el ruido de fondo y la reverberación. Por eso una pértiga justo fuera del cuadro siempre le gana a un micrófono montado en la cámara.

Elección de micrófonos:
- Los micrófonos de cañón (con patrones supercardioide o hipercardioide) en una pértiga son el estándar de la industria para el diálogo en exteriores. En interiores, muchos sonidistas prefieren un hipercardioide o un cañón corto, porque los cañones largos pueden sonar huecos en las habitaciones con reflejos.
- Los micrófonos de solapa escondidos en los actores se usan cuando la pértiga no puede acercarse (planos generales, escenas caminando). La colocación importa: en el pecho cerca del esternón, bien sujetos para evitar el roce de la ropa.
- Los sistemas inalámbricos transmiten la señal de los micrófonos de solapa; revisa las reglas locales de frecuencias y busca interferencias.

Técnica de pértiga. Apunta el micrófono a la boca del actor desde arriba (o desde abajo cuando sea necesario), manteniéndolo justo fuera de la línea del cuadro. Sigue el diálogo de un actor a otro, anticipando quién habla después. Pide al camarógrafo la línea del cuadro antes de cada toma.

Niveles y formatos. Graba a 48 kHz, el estándar de cine y video, con una profundidad de 24 bits o de 32 bits de punto flotante. Muchas grabadoras de campo modernas usan 32 bits de punto flotante, lo que reduce mucho el riesgo de saturación digital, pero una buena ganancia y una buena colocación del micrófono siguen importando. En la grabación tradicional de 24 bits, una práctica común es mantener los picos del diálogo entre −12 y −6 dBFS, dejando margen para los momentos fuertes repentinos. Monitorea siempre con audífonos cerrados.

Controlar el entorno. Antes de grabar, apaga o desconecta los refrigeradores, el aire acondicionado y los ventiladores (deja una nota o las llaves del auto sobre el refrigerador como recordatorio para volver a encenderlo), cierra las ventanas y pide silencio. Agrega cobijas de sonido para reducir el eco en las habitaciones vacías. Espera a que pasen los aviones y los camiones.

Sincronización y metadatos. Usa una claqueta al inicio de cada toma (o código de tiempo, cuando lo haya) para que la imagen y el sonido coincidan en la posproducción. Registra los números de escena, plano y toma, y agrega notas sobre los problemas ("avión al final de la toma 3").

Tono de sala y líneas sueltas. Graba de 30 a 60 segundos de silencio en cada locación con todos quietos, para que los editores puedan llenar huecos sin que se note. Si el ruido arruinó una línea, grábala otra vez "suelta" (sin cámara) de inmediato, mientras la actuación del actor y la habitación son las mismas.""",
"practice": [
{"task": "Vas a grabar diálogo en una cocina con un refrigerador que zumba, un aire acondicionado y una calle concurrida afuera. Enumera cada paso que darías antes de grabar.",
 "answer": "Desconectar el refrigerador (con un recordatorio para volver a conectarlo), apagar el aire acondicionado durante las tomas, cerrar ventanas y puertas, colgar cobijas de sonido o de mudanza en las superficies duras para cortar el eco, colocar la pértiga lo más cerca que permita el cuadro, elegir un hipercardioide en interiores, revisar los niveles durante el ensayo, esperar los huecos del tráfico y pedir silencio en el set. Grabar el tono de sala después de la escena, y líneas sueltas si hace falta."},
{"task": "Explícale a un director por qué el micrófono integrado de la cámara no es suficiente, usando la ley del inverso del cuadrado.",
 "answer": "La cámara suele estar a varios pies de los actores, mientras que una pértiga puede estar a cerca de un pie de su boca. Como la intensidad del sonido disminuye con el cuadrado de la distancia, la voz del actor en el micrófono de la cámara es mucho más débil en relación con el ruido y el eco de la habitación. A tres veces la distancia, el sonido directo tiene cerca de una novena parte de la intensidad, así que el fondo se nota mucho más. La posproducción no puede eliminar eso por completo, así que el micrófono debe estar cerca."},
{"task": "Escribe una entrada breve de un reporte de sonido para tres tomas de una escena, con notas que le sirvan al equipo de posproducción.",
 "answer": "Ejemplo: \"Escena 12, plano B, toma 1: pértiga y solapa A; avión al final, inutilizable desde 0:45. Toma 2: buena, marcada. Toma 3: roce de ropa en la solapa A en 0:20; pértiga limpia, usar la pértiga. Tono de sala grabado, 60 segundos, después de la toma 3. Línea suelta: 'Nunca me lo dijiste', 3 veces, después de la toma 3.\" Un reporte sólido indica la escena, el plano, la toma, las pistas, los problemas con su momento y qué tomas son las mejores."}
]
},
{
"title": "Dirigir el set",
"objective": "Usar los procedimientos y los puestos estándar del set para trabajar de forma eficiente y tranquila en un día de rodaje.",
"content": """Un set bien dirigido ahorra tiempo, mantiene segura a la gente y deja energía para el trabajo creativo.

El día de rodaje:
1. Llamado del equipo: el equipo llega, descarga y monta. Reunión de seguridad.
2. Ensayo de blocking: el director y los actores recorren la escena; el director de fotografía y el equipo observan.
3. Iluminación y montaje: los actores van a peinado, maquillaje y vestuario mientras el equipo ilumina, usando dobles de luces (stand-ins) si es posible.
4. Ensayo con cámara.
5. Filmación de las tomas.
6. Paso al siguiente emplazamiento, la siguiente posición de cámara.
Una producción pequeña típica puede filmar de 15 a 30 emplazamientos por día.

Las voces estándar del set, que dirige el asistente de dirección:
- Silencio en el set / Cierren todo.
- Graba sonido (Roll sound), que se responde con Grabando (Speeding).
- Graba cámara (Roll camera), que se responde con Rodando (Rolling).
- Claqueta o Marca (Slate o Marker), el golpe.
- Acción, del director.
- Corte.
- Seguimos (Moving on), Revisar la ventanilla (Checking the gate) o A primera posición (Back to one, volver a la posición de inicio).
Las voces consistentes evitan la confusión.

Claquetas y registros. La claqueta muestra la producción, la escena, el plano, la toma, la fecha y el rollo de cámara. Por ejemplo, escena 12, plano B, toma 3: 12B-3. Los equipos de cámara y de sonido anotan las tomas buenas, y el script registra cada toma con notas sobre la actuación y la continuidad.

Continuidad. El script lleva el control de:
- La utilería y su posición.
- El vestuario y el peinado.
- Los movimientos de los actores y con qué mano hicieron qué.
- La dirección en pantalla y las líneas de mirada.
- Las líneas tal como se dijeron frente a como están escritas.
Las fotos de cada emplazamiento ayudan a igualar planos filmados con horas o días de diferencia.

Manejo del tiempo:
- Filma primero el material más importante.
- Distingue los planos indispensables de los deseables, y elimina los deseables cuando el día se alarga.
- Cumple el día (make your day): termina las escenas programadas. Si te atrasas, simplifica la cobertura con tomas más largas o planos combinados.
- No sigas grabando tomas interminables; si una toma no mejora, cambia algo.

El ánimo. Alimenta bien a la gente, haz las pausas a tiempo, agradece al equipo y evita que el estrés se contagie. La calma del director marca el tono.

Cierre (wrap). Desmonta el equipo, devuelve las locaciones a su estado original, busca objetos perdidos, respalda el material y confirma el llamado del día siguiente.""",
"example": """Con retraso después de un montaje de iluminación lento, el AD y la directora se reúnen. Eliminan un plano con dolly que tenían planeado y cubren el resto de la escena con un solo máster en movimiento con gimbal, más dos primeros planos.

Terminan a tiempo y conservan la buena disposición del equipo para la difícil escena nocturna del día siguiente.""",
"terms": [
{"t": "Emplazamiento (setup)", "d": "Una posición de cámara y un arreglo de iluminación para un grupo de planos."},
{"t": "Script", "d": "El miembro del equipo que lleva el control de la continuidad y registra cada toma."},
{"t": "Cumplir el día", "d": "Terminar todas las escenas programadas para un día de rodaje."}
],
"apply": "Escribe una hoja de procedimientos del set para tu equipo con las voces del set, el formato de la claqueta y los puestos. Marca en tu lista de tomas los planos indispensables y los deseables.",
"quiz": [
{"q": "En un set estándar, después de Graba sonido (Roll sound) el sonidista responde",
 "choices": ["Acción", "Grabando (Speeding)", "Corte", "Marca"],
 "explanation": "Grabando significa que el sonido está grabando."},
{"q": "¿Quién suele decir Acción?",
 "choices": ["El productor", "El director", "El encargado del catering", "El actor"],
 "explanation": "El director dice acción."},
{"q": "Si te atrasas en el plan de rodaje, un buen enfoque es",
 "choices": ["Seguir filmando los planos deseables", "Simplificar la cobertura y concentrarte en los planos indispensables", "Mandar a todos a casa", "Saltarte la claqueta"],
 "explanation": "Prioriza los planos esenciales."}
],
"deeper": """Un set profesional funciona con puestos claros, un ritmo predecible y una comunicación tranquila. El primer asistente de dirección (1er AD) es dueño del plan de rodaje y del set, lo que libera al director para concentrarse en la actuación y las imágenes.

Los puestos que mantienen el set en movimiento:
- El 1er AD dirige el día: da las voces para grabar, controla el tiempo, planea el siguiente emplazamiento y dirige las reuniones de seguridad.
- El 2do AD prepara las hojas de llamado y maneja las llegadas del reparto, los tiempos de peinado y maquillaje y los trámites.
- El script lleva el control de la continuidad, registra qué tomas se marcaron y anota cómo coincide cada toma con el guion.
- Los jefes de departamento (cámara, sonido, arte, grip y eléctricos) dirigen a sus equipos.

La secuencia estándar de voces, usada en la mayoría de los sets para que todos sepan qué está pasando:
1. "Imagen lista" o "Últimos retoques" (Last looks): los retoques finales de maquillaje y peinado.
2. "Silencio en el set" / "Cierren todo".
3. "Graba sonido". Sonido responde "Velocidad" (Speed, está grabando).
4. "Graba cámara". Cámara responde "Rodando".
5. El asistente de cámara lee y golpea la claqueta: "Escena 12, plano B, toma 3", y luego la golpea.
6. "Acción de fondo" (empiezan los extras) y luego el director dice "Acción".
7. El director dice "Corte" y normalmente indica si se repite o "Revisen la ventanilla"/"Seguimos".

Ritmo de trabajo. Los profesionales planean el día por emplazamiento: hacer el blocking de la escena con los actores, mostrar el blocking a los jefes de departamento ("ensayo de marcas"), iluminar mientras los actores se preparan, ensayar con cámara y luego filmar. Ensayar antes de iluminar ahorra tiempo, porque el equipo ilumina exactamente lo que harán los actores.

Comunicación y cultura. Usa radios y disciplina de canales en los sets más grandes. Haz que las notas del director vayan a los actores, que las notas técnicas pasen por los jefes de departamento y que el set se mantenga tranquilo. El respeto a todos, de los actores a los asistentes de producción, hace que los sets sean más seguros y rápidos. Muchas producciones publican hoy políticas claras contra el acoso y nombran a una persona ante la cual se pueden reportar los problemas.

Tiempo y ritmo. Compara el avance con el plan de rodaje durante todo el día; si te atrasas, decide pronto qué simplificar en lugar de apresurarlo todo al final. Tradiciones del equipo como el "Abby Singer" (el penúltimo plano del día) y el "plano martini" (el último) ayudan a todos a planear el cierre.

Cierre. Al final del día, devuelve las locaciones a su estado original, respalda todo el material, completa los trámites (reportes de sonido, reportes de cámara, notas del script), confirma la hoja de llamado del día siguiente y comprueba que todos puedan llegar a casa a salvo. La fatiga es un peligro serio después de jornadas largas, sobre todo para quienes manejan.""",
"practice": [
{"task": "Escribe la secuencia completa de voces para la toma 4 de la escena 23, plano C, indicando quién dice cada línea.",
 "answer": "1er AD: \"Últimos retoques\". Luego: \"Silencio en el set, vamos a grabar\". 1er AD: \"Graba sonido\". Sonidista: \"Velocidad\". 1er AD: \"Graba cámara\". Camarógrafo o 1er asistente de cámara: \"Rodando\". 2do asistente de cámara: \"Escena 23, Charlie, toma 4\" (golpe) \"Marca\". 1er AD: \"Acción de fondo\". Director: \"Acción\". Director: \"Corte\". Una respuesta sólida pone el orden correcto y asigna cada voz a la persona correcta."},
{"task": "Vas dos horas atrasado con tres emplazamientos pendientes. Describe cómo decidirían tú y el 1er AD qué hacer.",
 "answer": "Un plan sólido: identificar qué planos necesita sin falta la historia y cuáles son deseables; combinar emplazamientos (un máster en movimiento que cubra dos planos, o dos cámaras a la vez si las hay); eliminar o simplificar un plano que requiera voltear la iluminación; pasar un plano no esencial a otro día o a una lista de tomas pendientes; consultar con el productor el costo de las horas extra y las reglas de descanso; y comunicar el nuevo plan con claridad al reparto y al equipo. Decidir pronto en lugar de apresurar la última hora."},
{"task": "Describe el flujo de trabajo \"ensayar y luego iluminar\" y explica por qué ahorra tiempo.",
 "answer": "El director hace el blocking de la escena con los actores y luego hace un ensayo de marcas para los jefes de departamento, que ven exactamente dónde se mueven y se paran los actores. Después cámara, grip y eléctricos iluminan y preparan los planos mientras los actores van a peinado, maquillaje y vestuario. Un ensayo final con cámara revisa el foco y los tiempos antes de filmar. Ahorra tiempo porque el equipo ilumina solo lo que realmente va a pasar y evita volver a iluminar cuando cambia el blocking."}
]
},
{
"title": "Diseño de producción y detalles de continuidad",
"objective": "Usar los sets, la utilería, el vestuario y el maquillaje para apoyar la historia, y mantener constante la continuidad visual.",
"content": """El diseño de producción crea el mundo visual de la película: sets, locaciones, utilería, color, vestuario, peinado y maquillaje. Cada elemento debe decirle algo al público sobre la historia y los personajes.

Lookbook y paleta de color. Antes del rodaje, reúne imágenes de referencia que muestren el ambiente, los colores, las texturas y la luz que buscas. Elige una paleta, un conjunto de colores dominantes, que apoye la historia: azules y grises apagados para la soledad, rojos y amarillos cálidos para el consuelo o la pasión. Los colores contrastantes pueden separar personajes o mundos.

Sets y locaciones. Ambientar una locación significa agregar y quitar objetos para que se vea como el mundo del personaje. La habitación de un estudiante universitario y el estudio de un juez jubilado deben verse muy distintos. Quita los objetos que distraigan, los logotipos y todo lo que tenga problemas de derechos de autor o de marcas.

Utilería. La utilería principal (hero props) son los objetos importantes que aparecen en primer plano y deben verse bien. Ten duplicados de la utilería que se romperá, se comerá o se gastará en varias tomas, como la comida, los vasos y las cartas.

Vestuario. El vestuario muestra el personaje, la posición social, la época y el cambio. El vestuario de un personaje puede evolucionar junto con su arco. Evita los estampados pequeños y recargados que pueden causar moiré, un efecto de parpadeo en cámara, y evita los logotipos llamativos. Ten duplicados si la ropa puede ensuciarse o mojarse.

Peinado y maquillaje. Incluso los aspectos naturales necesitan atención bajo las luces para controlar el brillo. El maquillaje de efectos especiales, como heridas, envejecimiento o moretones, debe mantenerse consistente en escenas que se filman fuera de orden.

Continuidad. Como las escenas se filman fuera de orden, muchos detalles deben coincidir:
- Registra el aspecto de cada personaje por escena en una biblia de continuidad con fotos.
- Lleva un desglose de días de la historia: en qué día de la historia ocurre cada escena, para que coincidan el vestuario y las heridas.
- Anota el nivel de las bebidas, los cigarros y la comida, y la posición de la utilería al inicio de cada toma.
- Fotografía los sets antes de desmontarlos por si hay que volver a filmar.

Diseño con poco presupuesto. Las tiendas de segunda mano, las casas de amigos, los objetos prestados y un encuadre cuidadoso rinden mucho. La pintura, las telas y la iluminación pueden transformar habitaciones sencillas. Encuadra cerrado para ocultar lo que no puedes pagar para ambientar.""",
"example": """En una película sobre una familia que se va distanciando, la diseñadora empieza con habitaciones cálidas y llenas de cosas, con muchas fotos familiares. Conforme avanza la historia, las fotos desaparecen, las habitaciones se vacían y los colores se enfrían.

El público percibe el cambio sin que nadie lo diga. Las fotos de continuidad aseguran que en cada escena cuelgue de la pared el número correcto de marcos.""",
"terms": [
{"t": "Paleta de color", "d": "El conjunto de colores dominantes elegidos para crear el aspecto y el ambiente de una película."},
{"t": "Utilería principal (hero prop)", "d": "Un objeto importante que aparece en primer plano y debe verse exactamente bien."},
{"t": "Día de la historia", "d": "El día dentro de la cronología de la historia en que ocurre una escena; se usa para la continuidad."}
],
"apply": "Crea un lookbook de una página con una paleta de color e imágenes de referencia. Haz un desglose de días de la historia y una lista de vestuario y utilería por personaje, anotando los duplicados que necesitarás.",
"quiz": [
{"q": "¿Por qué tener duplicados de un objeto que se rompe en la escena?",
 "choices": ["Como decoración", "Para poder filmar varias tomas", "Para venderlos después", "Para el tráiler"],
 "explanation": "En cada toma se puede romper uno."},
{"q": "Los estampados pequeños y recargados en la ropa pueden causar",
 "choices": ["Moiré en cámara", "Un mejor sonido", "Presupuestos más bajos", "Una edición más rápida"],
 "explanation": "Los patrones finos pueden parpadear en los sensores digitales."},
{"q": "Un desglose de días de la historia ayuda a",
 "choices": ["Solo con el presupuesto", "Igualar el vestuario y la continuidad entre escenas", "Grabar el sonido", "La corrección de color"],
 "explanation": "Registra en qué día de la historia ocurre cada escena."}
],
"deeper": """El diseño de producción crea un mundo que cuenta la historia antes de que alguien hable. Cada superficie, color y objeto responde preguntas sobre quién vive ahí, cuánto dinero tiene, qué valora y qué le ha pasado.

Diseña a partir del personaje y el tema. Un diseñador de producción empieza con la investigación y un concepto visual, a menudo resumidos en un lookbook con imágenes de referencia, una paleta de color y texturas. Los expertos diseñan el espacio de un personaje de adentro hacia afuera: ¿qué guardaría, exhibiría, escondería o descuidaría esta persona? Un departamento impecable con un cajón cerrado con llave cuenta una historia.

El color como significado. Los diseñadores y los directores de fotografía a menudo asignan colores a personajes, lugares o ideas, y los cambian conforme se desarrolla la historia. Una paleta limitada se ve intencional y cinematográfica; una mezcla descontrolada de colores brillantes puede verse barata. Coordina la paleta entre los sets, la utilería, el vestuario y la corrección de color final.

Las capas del cuadro:
- Ambientación: los muebles, los cuadros en la pared, las cortinas, los objetos que llenan un espacio.
- Utilería de mano: los objetos que manejan los actores, que necesitan duplicados si se dañan o se consumen en una escena.
- Vestuario: expresa la personalidad, la posición social y el cambio con el tiempo. Los diseñadores de vestuario suelen seguir el arco de un personaje mediante el color y el corte.
- Peinado y maquillaje: continuidad, envejecimiento, heridas y fidelidad a la época.

Continuidad. El script lleva el control de la continuidad entre tomas y planos, porque las escenas se filman fuera de orden y la edición debe verse sin costuras. Registra:
- Las acciones y los tiempos: qué mano sostuvo la taza y cuándo se levantó.
- La utilería: el nivel de las bebidas, la posición de los objetos, los cigarros encendidos o apagados.
- El vestuario y el peinado: botones, mangas, joyería, cabello mojado o seco.
- La dirección en pantalla y las líneas de mirada: hacia dónde miran y se mueven los personajes.
- La continuidad del día de la historia: en qué día de la historia ocurre cada escena, para que el vestuario y las heridas cambien correctamente.
Los departamentos toman fotos de referencia después de cada emplazamiento. El script también anota qué tomas son buenas y cualquier cambio en las líneas.

Los editores perdonan muchos errores de continuidad si la actuación es fuerte; el público sigue la emoción más que los detalles. Pero algunos errores rompen la ilusión: una herida en el lado equivocado, un personaje con el vestuario equivocado o un cambio en la luz del día entre ángulos del mismo momento.

Diseño con poco presupuesto. Elige locaciones que ya tengan carácter y cambia solo algunos elementos del cuadro. Quita el desorden y todo lo que tenga logotipos, agrega unos cuantos objetos reveladores y controla el color con telas, pintura e iluminación. Las tiendas de segunda mano y los objetos prestados estiran los presupuestos de arte diminutos.""",
"practice": [
{"task": "Describe cómo ambientarías la habitación de una chica de 17 años que en secreto quiere ser astronauta, pero cuya familia espera que se haga cargo de la panadería familiar. Enumera ocho detalles.",
 "answer": "Ejemplo: 1) Una taza de la NASA usada como portalápices. 2) Estrellas fosforescentes en el techo, algunas despegadas. 3) Un delantal enharinado colgado en la puerta. 4) Libros de física escondidos bajo formularios de pedidos de la panadería. 5) Un telescopio junto a la ventana, apuntando al cielo. 6) Un calendario con los turnos de la panadería encerrados en rojo. 7) Una impresión del lanzamiento de un cohete clavada detrás de una foto familiar. 8) Una habitación ordenada pero pequeña, con colores apagados salvo una zona de pared azul profundo alrededor del telescopio. Las respuestas sólidas muestran el conflicto mediante los objetos."},
{"task": "Escribe un registro de continuidad para una escena de cena filmada en tres ángulos, anotando lo que debe coincidir.",
 "answer": "Ejemplo: copa de vino: medio llena al inicio, bebida hasta un cuarto en la línea 14; el personaje A levanta la copa con la mano derecha en \"¿Lo sabías?\"; pan partido a la mitad en la línea 9; servilleta en el regazo de A, la servilleta de B sobre la mesa; velas encendidas a unos dos tercios de su altura (reemplazarlas entre emplazamientos); la manga izquierda de B arremangada; los aretes de A, broquelitos plateados. Incluye fotos de referencia y anota qué día de la historia es. Un registro sólido vincula las acciones con líneas específicas para que el editor pueda igualar los ángulos."},
{"task": "Crea una paleta de tres colores para una película sobre una familia que se reconcilia después de un largo pleito, y describe cómo podría cambiar la paleta del principio al final.",
 "answer": "Ejemplo: empieza con azules y grises fríos para la familia distanciada, con un solo acento ámbar cálido (una foto familiar o la colcha de una abuela) que representa lo que perdieron. Conforme crece la reconciliación, introduce más ámbares cálidos y verdes suaves en los sets, el vestuario y la iluminación. En la escena final dominan los tonos cálidos, y el azul aparece solo como un pequeño recordatorio. Una respuesta sólida conecta el cambio de color con el arco emocional de la historia."}
]
},
{
"title": "Manejo del material y copias de seguridad",
"objective": "Proteger el material filmado con un flujo de datos confiable desde la tarjeta de la cámara hasta la edición.",
"content": """Perder material puede significar perder la película. Un flujo de datos sencillo y constante, llamado manejo de datos (data wrangling) o trabajo de DIT en los sets más grandes, protege todo lo que filmas.

La regla de respaldo 3-2-1. Ten al menos tres copias de tu material, en dos tipos distintos de almacenamiento o dispositivos, con una copia en otro lugar (fuera del sitio o en la nube). Nunca formatees una tarjeta de cámara hasta que el material esté copiado de forma segura en al menos dos lugares y verificado.

Descarga del material:
1. Etiqueta las tarjetas y mantén las usadas separadas de las vacías, por ejemplo con cinta o un estuche para tarjetas.
2. Copia toda la estructura de carpetas de la tarjeta, no solo los archivos de video, para que los metadatos queden intactos.
3. Usa un software que verifique las copias con sumas de verificación (checksums) cuando sea posible; algunas herramientas gratuitas lo hacen. Si no, compara el tamaño de los archivos y revisa la reproducción de algunos.
4. Copia a dos discos.
5. Registra lo que se copió: fecha, tarjeta, escenas y cualquier problema.
6. Solo entonces devuelve la tarjeta al equipo de cámara para formatearla.

Estructura de carpetas. Organízate desde el principio:
- Nombre del proyecto / Material / Día 01 / Cámara A / Tarjeta 01.
- Carpetas separadas para el audio, por día y por grabadora.
- Usa nombres consistentes y nunca cambies el nombre de los archivos originales de la cámara.

Almacenamiento. El video ocupa mucho espacio. Calcula según el códec y la tasa de bits: algunas cámaras graban más de 100 GB por hora. Compra suficientes discos para el rodaje y la edición. Los SSD son rápidos; los discos duros mecánicos son más baratos para archivar.

Proxies. El material de alta resolución puede ser lento de editar en computadoras modestas. El software de edición puede crear archivos proxy, versiones más pequeñas para editar con fluidez, y volver a vincular los originales para la salida final.

Códecs y formatos. Un códec comprime el video. Los códecs de cámara comunes incluyen H.264 y H.265 (archivos pequeños, más difíciles de editar), ProRes y DNxHR (más grandes, más fáciles de editar y corregir) y los formatos RAW (los más grandes y flexibles). Graba con la mayor calidad que puedas almacenar y editar.

Metadatos y notas. Los reportes de sonido, los reportes de cámara y las notas del script ayudan al editor a encontrar rápido las mejores tomas.""",
"example": """Al cierre de cada día, el productor descarga todas las tarjetas a dos discos separados con un software de verificación, registra cada tarjeta en una hoja de cálculo y sube el audio del día a un almacenamiento en la nube.

Cuando uno de los discos falla durante la edición, el segundo disco lo tiene todo y no se pierde nada.""",
"terms": [
{"t": "Regla de respaldo 3-2-1", "d": "Tres copias, en dos tipos de almacenamiento, con una copia fuera del sitio."},
{"t": "Suma de verificación (checksum)", "d": "Un valor que se usa para verificar que un archivo copiado es idéntico al original."},
{"t": "Proxy", "d": "Una copia más pequeña y de menor resolución del material que se usa para editar con fluidez."}
],
"apply": "Prepara la estructura de carpetas de tu proyecto, una plantilla de registro de tarjetas y un plan de respaldo que cumpla la regla 3-2-1. Calcula cuánto almacenamiento necesitas a partir de la tasa de bits de tu cámara y de las horas de rodaje planeadas.",
"quiz": [
{"q": "¿Cuándo se puede formatear con seguridad una tarjeta de cámara?",
 "choices": ["En cuanto se llena", "Después de copiar el material en al menos dos lugares y verificarlo", "Antes del rodaje", "Nunca"],
 "explanation": "Solo después de que existan respaldos verificados."},
{"q": "La regla 3-2-1 exige",
 "choices": ["Tres cámaras, dos micrófonos, una luz", "Tres copias, dos tipos de almacenamiento, una fuera del sitio", "Tres tomas por plano", "Tres días de rodaje"],
 "explanation": "Es una regla de respaldo."},
{"q": "Los archivos proxy se usan para",
 "choices": ["Reemplazar para siempre los originales", "Editar con fluidez en computadoras más lentas", "Grabar audio", "Guardar guiones"],
 "explanation": "Los proxies agilizan la edición."}
],
"deeper": """En un set digital, el material existe solo como datos hasta que se ha copiado y verificado de forma segura. Los profesionales arman un flujo de trabajo en el que ningún error aislado ni ningún disco que falle pueda destruir el trabajo de un día.

La regla 3-2-1, recomendada por la CISA para los datos importantes en general: ten al menos tres copias, en dos tipos distintos de medios, con una copia fuera del sitio. En un set de cine, esto suele significar la tarjeta de la cámara, un disco de trabajo y un disco de respaldo, con un disco que se lleva a casa o se envía a otro lugar al cierre, o que se copia a un almacenamiento seguro en la nube.

Verificación con sumas de verificación. Copiar archivos arrastrándolos en un explorador de archivos no prueba que se copiaron correctamente. El software de manejo de datos (desde herramientas gratuitas hasta aplicaciones profesionales de descarga) calcula una suma de verificación como MD5 o xxHash para cada archivo en el origen y en el destino, y las compara. Una suma de verificación que coincide significa que la copia es idéntica bit por bit. Muchas herramientas de descarga también generan reportes que prueban que cada archivo se verificó.

Disciplina con las tarjetas:
- Nunca formatees una tarjeta hasta que su contenido se haya copiado y verificado en al menos dos discos separados.
- Usa un sistema claro para mostrar el estado de cada tarjeta, como cinta de colores: un color significa "llena, hay que descargarla", otro significa "descargada y verificada, se puede formatear".
- Formatea las tarjetas en la cámara, no en la computadora, para evitar errores de compatibilidad.
- Etiqueta cada tarjeta y rollo con un nombre único (por ejemplo A001, A002 para la cámara A).

Estructura de carpetas y nombres. Usa una estructura consistente como Proyecto / Día / Cámara / Rollo, y separa el audio, los reportes de cámara y las notas. No cambies el nombre de los archivos originales de la cámara; el software de edición y de conformado depende de los nombres y los metadatos originales.

Discos. Usa discos confiables lo bastante grandes para todo el proyecto, con espacio de sobra. Calcula las necesidades de datos a partir del códec y la resolución de la cámara: algunas cámaras graban más de 1 terabyte por hora en formatos RAW de alta calidad, mientras que los códecs comprimidos usan mucho menos. Guarda los discos en un lugar seguro, lejos de imanes, del calor y de los líquidos, y prepárate para que un disco falle, porque tarde o temprano todos fallan.

Proxies y dailies. Los editores suelen trabajar con archivos proxy más pequeños (copias de menor resolución) para editar con fluidez, y luego vuelven a vincular los archivos originales de la cámara para el color y la exportación final. Revisar los dailies (el material del día) cada noche permite detectar problemas de foco, exposición o sonido mientras todavía se puede volver a filmar.

El encargado de datos o técnico de imagen digital (DIT) se ocupa de estas tareas en los rodajes más grandes; en las producciones pequeñas, asigna a una persona de confianza y protege su tiempo.""",
"practice": [
{"task": "Diseña un flujo de trabajo del material para un rodaje de tres días con una cámara y una grabadora de sonido, que incluya las etiquetas de las tarjetas, la estructura de carpetas y los respaldos.",
 "answer": "Ejemplo: tarjetas etiquetadas A001, A002 y así sucesivamente; tarjetas de sonido S001, etcétera. Estructura de carpetas: NombreDelProyecto / Dia01 / CAM_A / A001, además de Dia01 / SONIDO / S001 y Dia01 / REPORTES. Descargar cada tarjeta con un software verificado por sumas de verificación a dos discos (Trabajo y Respaldo); cinta de colores: roja para \"llena\", verde para \"verificada dos veces, se puede formatear\". Al cierre, el disco de respaldo se va a casa con el productor y el de trabajo con el editor; opcionalmente, subir el sonido y la selección de tomas a la nube. Nunca formatear las tarjetas hasta que ambas copias estén verificadas."},
{"task": "Calcula el almacenamiento: tu cámara graba unos 2 gigabytes por minuto y esperas filmar 90 minutos de material al día durante 4 días. ¿Cuánto almacenamiento necesitas para tres copias?",
 "answer": "Por día: 90 × 2 = 180 GB. Cuatro días: 720 GB. Tres copias: 2,160 GB, cerca de 2.2 terabytes, sin contar los proxies ni los archivos del proyecto. Con un margen del 25 por ciento o más, planea dos discos de 2 TB (trabajo y respaldo), más una copia fuera del sitio (otro disco o la nube), y espacio para los proxies y las exportaciones."},
{"task": "Explícale a un asistente de producción nuevo por qué nunca debe \"solo arrastrar la tarjeta a la laptop y formatearla\".",
 "answer": "Arrastrar archivos no verifica que cada byte se haya copiado correctamente; una copia puede quedar dañada o incompleta sin ningún aviso. Si después se formatea la tarjeta y la copia está mal, el material se pierde para siempre. Usa solo el software de descarga aprobado con verificación por sumas de verificación, copia a al menos dos discos, etiqueta el estado de la tarjeta y deja que el encargado de datos decida cuándo se puede formatear una tarjeta."}
]
}
]
}
