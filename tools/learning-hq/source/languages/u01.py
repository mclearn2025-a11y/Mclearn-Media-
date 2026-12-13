# Unit 1: First words. Items: (English, Spanish[, extras]). Dialog: (speaker, English, Spanish).
LESSONS = [
{
"id": "u1l1", "unit": "u1",
"title": {"en": "Hello and goodbye", "es": "Hola y adiós"},
"goal": {"en": "Greet people at any time of day and say goodbye.", "es": "Saluda a cualquier hora del día y despídete."},
"scene": {"en": "Two neighbors meet in the morning.", "es": "Dos vecinos se encuentran por la mañana."},
"items": [
 ("Hello", "Hola"),
 ("Good morning", "Buenos días"),
 ("Good afternoon", "Buenas tardes"),
 ("Good evening", "Buenas noches", {"en_m": "Good evening / Good night", "es_m": "Buenas noches (al llegar)"}),
 ("Good night", "Buenas noches", {"only": "en", "es_m": "Buenas noches (al despedirse)"}),
 ("Goodbye", "Adiós"),
 ("Bye", "Chao", {"es_m": "Chao (informal)"}),
 ("See you later", "Hasta luego"),
 ("See you tomorrow", "Hasta mañana"),
 ("See you soon", "Hasta pronto"),
 ("Have a nice day", "Que tengas un buen día"),
 ("You too", "Igualmente"),
],
"dialog": [
 ("Ana", "Good morning, David!", "¡Buenos días, David!"),
 ("David", "Good morning, Ana! How are you?", "¡Buenos días, Ana! ¿Cómo estás?"),
 ("Ana", "Fine, thanks. And you?", "Bien, gracias. ¿Y tú?"),
 ("David", "Very well. Have a nice day!", "Muy bien. ¡Que tengas un buen día!"),
 ("Ana", "You too. See you later!", "Igualmente. ¡Hasta luego!"),
 ("David", "Bye!", "¡Chao!"),
],
"notes": {
 "es": {"en": """Spanish greetings change with the time of day:
| Spanish | When you use it |
| *Buenos días* | from morning until about noon or lunch |
| *Buenas tardes* | afternoon until dark |
| *Buenas noches* | after dark, both to say hello and good night |

*Hola* works any time. Many people say both: *Hola, buenos días.*

Pronunciation: the letter h is always silent in Spanish, so *hola* sounds like "OH-lah". *Adiós* is "ah-DYOHS": a written accent mark shows which syllable to stress.

Punctuation: questions and exclamations open with an upside-down mark: *¿Cómo estás?* and *¡Hola!*

*Chao* (also spelled *chau*) is a casual goodbye used across Latin America. *Hasta luego* literally means "until later" and is the most common everyday goodbye."""},
 "en": {"es": """En inglés los saludos también cambian según la hora:
| Inglés | Cuándo se usa |
| *Good morning* | por la mañana, hasta el mediodía |
| *Good afternoon* | por la tarde, de 12 a 6 más o menos |
| *Good evening* | al llegar, por la noche |
| *Good night* | solo para despedirse o ir a dormir |

Ojo: *Good night* NO es un saludo. Si llegas a una fiesta de noche, di *Good evening* o simplemente *Hi* o *Hello*.

*Hi* es más informal que *Hello* y se usa muchísimo. *Bye* es el adiós más común; *Goodbye* suena más formal o definitivo.

Pronunciación: la h de *hello* y *hi* SÍ suena, como una j suave: "jeló", "jai". *Morning* suena "MOR-ning", con la r suave."""},
},
},
{
"id": "u1l2", "unit": "u1",
"title": {"en": "What's your name?", "es": "¿Cómo te llamas?"},
"goal": {"en": "Ask someone's name, give yours and say you are pleased to meet them.", "es": "Pregunta el nombre de alguien, di el tuyo y di que es un gusto conocerle."},
"scene": {"en": "First day in a class.", "es": "Primer día de clase."},
"items": [
 ("What's your name?", "¿Cómo te llamas?"),
 ("My name is Ana.", "Me llamo Ana."),
 ("I'm David.", "Soy David."),
 ("And you?", "¿Y tú?"),
 ("Nice to meet you.", "Mucho gusto."),
 ("Nice to meet you too.", "El gusto es mío.", {"en_m": "The pleasure is mine. / Nice to meet you too."}),
 ("What's your name? (formal)", "¿Cómo se llama usted?", {"only": "es", "en_m": "What's your name? (formal)"}),
 ("This is my friend Sara.", "Esta es mi amiga Sara."),
 ("Mr.", "Señor"),
 ("Mrs.", "Señora"),
 ("Miss", "Señorita"),
 ("How do you spell it?", "¿Cómo se escribe?"),
 ("Welcome!", "¡Bienvenido! / ¡Bienvenida!"),
],
"dialog": [
 ("Sara", "Hi! What's your name?", "¡Hola! ¿Cómo te llamas?"),
 ("Daniel", "My name is Daniel. And you?", "Me llamo Daniel. ¿Y tú?"),
 ("Sara", "I'm Sara. Nice to meet you.", "Soy Sara. Mucho gusto."),
 ("Daniel", "Nice to meet you too. This is my friend Elena.", "Igualmente. Esta es mi amiga Elena."),
 ("Elena", "Hello, Sara. Welcome to the class!", "Hola, Sara. ¡Bienvenida a la clase!"),
 ("Sara", "Thank you!", "¡Gracias!"),
],
"notes": {
 "es": {"en": """*¿Cómo te llamas?* literally means "How do you call yourself?" The answer is *Me llamo...* ("I call myself..."). You can also simply say *Soy...* ("I am...").

Two kinds of "you":
- *tú*: for friends, family, children and people your age. *¿Cómo te llamas?*
- *usted*: polite, for older people, customers, officials and anyone you would call Mr. or Mrs. *¿Cómo se llama usted?*

When in doubt with an adult you don't know, use *usted*. In Spain, Latin American *ustedes* ("you all") is often *vosotros* among friends; in the Americas *ustedes* is used for everyone.

Words are masculine or feminine: *amigo* (male friend), *amiga* (female friend). You say *Bienvenido* to a man and *Bienvenida* to a woman: the ending matches the person you are talking about.

Pronunciation: ll in *llamo* sounds like the y in "yes" in most of Latin America (in Argentina and Uruguay it sounds more like "sh")."""},
 "en": {"es": """Para preguntar el nombre: *What's your name?* (*what's* = *what is*). Respuestas:
- *My name is Ana.* (Mi nombre es Ana.)
- *I'm Ana.* (Soy Ana.) Es lo más natural en una conversación.

En inglés NO hay *tú* y *usted*: *you* sirve para todos. La cortesía se muestra con el tono y con palabras como *please* y *Mr.* (señor) o *Mrs.* (señora casada) o *Ms.* (señora, sin indicar estado civil). Se usan con el apellido: *Mr. Lopez*, nunca con el nombre solo.

*Nice to meet you* se dice al conocer a alguien por primera vez. La respuesta típica es *Nice to meet you too* (también es un gusto conocerte).

Pronunciación: *name* suena "neim". *Meet* suena "miit", con la i larga. La palabra *I* (yo) se escribe SIEMPRE con mayúscula y suena "ai"."""},
},
},
{
"id": "u1l3", "unit": "u1",
"title": {"en": "How are you?", "es": "¿Cómo estás?"},
"goal": {"en": "Ask how someone is and say how you feel today.", "es": "Pregunta cómo está alguien y di cómo te sientes hoy."},
"scene": {"en": "Two coworkers talk during a break.", "es": "Dos compañeros hablan en un descanso."},
"items": [
 ("How are you?", "¿Cómo estás?"),
 ("How are you? (formal)", "¿Cómo está usted?", {"only": "es"}),
 ("I'm fine, thank you.", "Estoy bien, gracias."),
 ("Very well", "Muy bien"),
 ("So-so", "Más o menos"),
 ("Not very well", "No muy bien"),
 ("I'm tired.", "Estoy cansado. / Estoy cansada."),
 ("I'm happy.", "Estoy feliz."),
 ("I'm sad.", "Estoy triste."),
 ("I'm sick.", "Estoy enfermo. / Estoy enferma."),
 ("I'm busy.", "Estoy ocupado. / Estoy ocupada."),
 ("What's up?", "¿Qué tal?", {"en_m": "How's it going?", "es_m": "¿Qué tal? (informal)"}),
 ("What's wrong?", "¿Qué te pasa?"),
],
"dialog": [
 ("Marcos", "Hi, Elena. How's it going?", "Hola, Elena. ¿Qué tal?"),
 ("Elena", "So-so. I'm tired.", "Más o menos. Estoy cansada."),
 ("Marcos", "Oh, why?", "Ay, ¿por qué?"),
 ("Elena", "I'm very busy at work. And you, how are you?", "Estoy muy ocupada en el trabajo. ¿Y tú, cómo estás?"),
 ("Marcos", "I'm fine, thanks. I'm happy today.", "Estoy bien, gracias. Hoy estoy feliz."),
 ("Elena", "Good!", "¡Qué bien!"),
],
"notes": {
 "es": {"en": """Spanish has two verbs for "to be": *ser* and *estar*. For feelings and how you are right now, use *estar*:
| | estar (to be) |
| I am | *estoy* |
| you are (friend) | *estás* |
| you are (formal), he, she is | *está* |
| we are | *estamos* |
| you all, they are | *están* |

*Estoy cansado* = I am tired (right now). You will meet *ser* in the next unit for who and what you are.

Adjectives match the speaker: a man says *Estoy cansado*, a woman says *Estoy cansada*. Words ending in -e (*feliz*, *triste*) stay the same for both.

Spanish usually drops "I": *Estoy bien* is enough, because *estoy* already means "I am".

*¿Qué tal?* is a friendly "How's it going?" Answer with *Bien* or *Muy bien, ¿y tú?*"""},
 "en": {"es": """En inglés solo hay un verbo para *ser* y *estar*: **to be**.
| | to be |
| yo soy / estoy | *I am* (*I'm*) |
| tú eres / estás | *you are* (*you're*) |
| él / ella es, está | *he is / she is* (*he's / she's*) |
| nosotros | *we are* (*we're*) |
| ellos | *they are* (*they're*) |

Siempre hay que decir el sujeto: *I'm tired* (estoy cansado), nunca solo *Am tired*. Este es uno de los errores más comunes de los hispanohablantes.

Los adjetivos en inglés NO cambian por género ni número: *I'm tired* lo dice un hombre o una mujer; *they're tired* para varios.

Las contracciones (*I'm*, *you're*) son normales al hablar. Para preguntar, se invierte el orden: *You are tired* → *Are you tired?*

*How are you?* muchas veces es solo un saludo; la respuesta típica es *Fine, thanks. And you?* aunque no estés tan bien."""},
},
},
{
"id": "u1l4", "unit": "u1",
"title": {"en": "Please, thank you and help", "es": "Por favor, gracias y ayuda"},
"goal": {"en": "Be polite and keep a conversation going when you don't understand.", "es": "Sé cortés y sigue la conversación cuando no entiendes."},
"scene": {"en": "A student asks the teacher for help.", "es": "Un estudiante le pide ayuda a la maestra."},
"items": [
 ("Please", "Por favor"),
 ("Thank you", "Gracias"),
 ("Thank you very much", "Muchas gracias"),
 ("You're welcome", "De nada"),
 ("Excuse me", "Disculpe", {"en_m": "Excuse me (to get attention)", "es_m": "Disculpe (para llamar la atención)"}),
 ("Sorry", "Perdón", {"es_m": "Perdón / Lo siento"}),
 ("I don't understand.", "No entiendo."),
 ("Can you repeat, please?", "¿Puede repetir, por favor?"),
 ("More slowly, please.", "Más despacio, por favor."),
 ("How do you say 'book' in Spanish?", "¿Cómo se dice 'book' en español?", {"only": "es"}),
 ("How do you say 'libro' in English?", "¿Cómo se dice 'libro' en inglés?", {"only": "en"}),
 ("What does it mean?", "¿Qué significa?"),
 ("Do you speak English?", "¿Habla usted inglés?", {"only": "es"}),
 ("Do you speak Spanish?", "¿Hablas español?", {"only": "en"}),
 ("I speak a little Spanish.", "Hablo un poco de español.", {"only": "es"}),
 ("I speak a little English.", "Hablo un poco de inglés.", {"only": "en"}),
 ("Yes", "Sí"),
 ("No", "No"),
],
"dialog": [
 ("Luis", "Excuse me, teacher.", "Disculpe, maestra."),
 ("Teacher", "Yes, Luis?", "¿Sí, Luis?"),
 ("Luis", "I don't understand. Can you repeat, please?", "No entiendo. ¿Puede repetir, por favor?"),
 ("Teacher", "Of course. More slowly: page ten.", "Claro. Más despacio: página diez."),
 ("Luis", "Thank you very much.", "Muchas gracias."),
 ("Teacher", "You're welcome.", "De nada."),
],
"notes": {
 "es": {"en": """These phrases are your survival kit. With *No entiendo* and *Más despacio, por favor* you can keep any conversation going.

*Disculpe* gets someone's attention politely (Excuse me...). *Perdón* is for small accidents, like bumping into someone. *Lo siento* means "I'm sorry" when something is sad or your fault.

*¿Puede repetir?* uses *usted* (polite). With a friend: *¿Puedes repetir?*

Saying "no" in a sentence: put *no* before the verb. *Entiendo* (I understand) → *No entiendo* (I don't understand). There is no extra word like English "do".

Names of languages are not capitalized in Spanish: *español*, *inglés*. Pronunciation: *gracias* is "GRAH-syahs" in Latin America (in Spain the c sounds like th). The r in *por favor* is a quick tap of the tongue, like the tt in American "butter"."""},
 "en": {"es": """Estas frases te sacan de cualquier apuro. Con *I don't understand* y *More slowly, please* puedes seguir cualquier conversación.

*Excuse me* sirve para llamar la atención (disculpe) y para pasar entre personas. *Sorry* es para pequeños accidentes y para pedir perdón. *I'm sorry* también expresa pena.

Para negar en inglés se usa **don't** (do + not) delante del verbo: *I understand* → *I don't understand*. No basta con poner *no* delante: "I no understand" es un error muy común.

*Thank you* es más formal que *Thanks*. A *Thank you* se responde *You're welcome* (de nada). También se oye *No problem* o *Sure*.

Los idiomas se escriben con mayúscula en inglés: *English*, *Spanish*.

Pronunciación: la *th* de *thank you* se hace con la punta de la lengua entre los dientes, soplando suave. No es t ni s."""},
},
},
]
