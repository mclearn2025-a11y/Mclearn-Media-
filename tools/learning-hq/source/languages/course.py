# World Languages: course titles and the ten units shared by every language. See langs.py for the format.
# Spanish taught here is Latin American Spanish as used across the Americas and in the U.S. (ustedes for "you all");
# English is American English. Levels follow CEFR A1-A2 as a reference only (no certification).
COURSES = {
    "es": {
        "title": {"en": "Spanish: Speak from Day One"},
        "tagline": {"en": "Ten units of real, everyday Spanish, built around listening and speaking out loud."},
        "about": {"en": """This is a complete beginner course in Latin American Spanish, the Spanish used across Mexico, Central and South America, the Caribbean and the United States. It takes you from your first words to everyday conversations: introducing yourself, numbers and time, family, daily life, food, getting around, health, shopping and services, work and school, and talking about the past and the future.

Every lesson has four steps:
- Words: hear each word or phrase at normal speed and slowly, then say it yourself.
- Grammar and tips: one short, clear explanation of how the language works.
- Conversation: a real-life dialogue. Listen, then play one of the parts out loud.
- Practice: 10 questions. Score 80% to finish the lesson. Words you miss go into Review my words.

Where Spain's Spanish is different (for example *vosotros* for "you all"), the notes say so, so you will understand speakers from anywhere.

The units follow the CEFR scale (levels A1 to A2) as a reference to show what you can do. This course does not award a CEFR level, a language certificate or school credit."""},
    },
    "en": {
        "title": {"es": "Inglés: habla desde el primer día"},
        "tagline": {"es": "Diez unidades de inglés real y cotidiano, centradas en escuchar y hablar en voz alta."},
        "about": {"es": """Este es un curso completo de inglés para principiantes que hablan español. Usa el inglés de Estados Unidos y te lleva de tus primeras palabras a conversaciones de todos los días: presentarte, números y horas, la familia, la vida diaria, la comida, moverte por la ciudad, la salud, las compras y los servicios, el trabajo y la escuela, y hablar del pasado y del futuro.

Cada lección tiene cuatro pasos:
- Palabras: escucha cada palabra o frase a velocidad normal y despacio, y luego dila tú.
- Gramática y consejos: una explicación corta y clara de cómo funciona el idioma.
- Conversación: un diálogo de la vida real. Escúchalo y luego actúa uno de los papeles en voz alta.
- Práctica: 10 preguntas. Saca 80% para terminar la lección. Las palabras que fallas van a Repasar mis palabras.

Las notas explican en español los puntos que más cuestan a quienes hablan español: la pronunciación, el orden de las palabras, el uso de *do* y *does*, y los falsos amigos.

Las unidades siguen la escala MCER (niveles A1 a A2) como referencia de lo que puedes hacer. Este curso no otorga un nivel MCER, un certificado de idioma ni créditos escolares."""},
    },
}

UNITS = [
    {"id": "u1", "cefr": "A1", "title": {"en": "First words", "es": "Primeras palabras"},
     "summary": {"en": "Greet people, introduce yourself, say how you feel and use the polite phrases that get you through any conversation.",
                 "es": "Saluda, preséntate, di cómo te sientes y usa las frases de cortesía que te sacan de apuros en cualquier conversación."}},
    {"id": "u2", "cefr": "A1", "title": {"en": "Numbers and time", "es": "Números y tiempo"},
     "summary": {"en": "Count, give phone numbers and prices, tell the time and talk about days, months and dates.",
                 "es": "Cuenta, da números de teléfono y precios, di la hora y habla de días, meses y fechas."}},
    {"id": "u3", "cefr": "A1", "title": {"en": "People", "es": "Las personas"},
     "summary": {"en": "Talk about your family, describe people, say where you are from and what you do for work.",
                 "es": "Habla de tu familia, describe a las personas, di de dónde eres y en qué trabajas."}},
    {"id": "u4", "cefr": "A1", "title": {"en": "Everyday life", "es": "La vida diaria"},
     "summary": {"en": "Describe your day, your home, the weather and what you like to do.",
                 "es": "Describe tu día, tu casa, el clima y lo que te gusta hacer."}},
    {"id": "u5", "cefr": "A1", "title": {"en": "Food and drink", "es": "Comida y bebida"},
     "summary": {"en": "Name foods, order at a restaurant, shop at the market and talk about meals.",
                 "es": "Nombra alimentos, pide en un restaurante, compra en el mercado y habla de las comidas."}},
    {"id": "u6", "cefr": "A1", "title": {"en": "Getting around", "es": "Cómo moverse"},
     "summary": {"en": "Find places in town, ask for and give directions, use transportation and check into a hotel.",
                 "es": "Encuentra lugares en la ciudad, pide y da direcciones, usa el transporte y regístrate en un hotel."}},
    {"id": "u7", "cefr": "A2", "title": {"en": "Health and help", "es": "Salud y ayuda"},
     "summary": {"en": "Say what hurts, talk to a doctor or pharmacist, get help in an emergency and make an appointment.",
                 "es": "Di qué te duele, habla con un médico o farmacéutico, pide ayuda en una emergencia y haz una cita."}},
    {"id": "u8", "cefr": "A2", "title": {"en": "Shopping and services", "es": "Compras y servicios"},
     "summary": {"en": "Shop for clothes, pay, use the bank and the post office, and solve problems with a purchase.",
                 "es": "Compra ropa, paga, usa el banco y el correo, y resuelve problemas con una compra."}},
    {"id": "u9", "cefr": "A2", "title": {"en": "Work and school", "es": "Trabajo y escuela"},
     "summary": {"en": "Talk about school and work, answer job interview questions and leave messages.",
                 "es": "Habla de la escuela y el trabajo, responde preguntas de una entrevista y deja mensajes."}},
    {"id": "u10", "cefr": "A2", "title": {"en": "Past, plans and real conversations", "es": "El pasado, los planes y conversaciones reales"},
     "summary": {"en": "Say what you did, tell a short story, talk about plans and hold a friendly conversation.",
                 "es": "Di lo que hiciste, cuenta una historia corta, habla de tus planes y mantén una conversación amistosa."}},
]
