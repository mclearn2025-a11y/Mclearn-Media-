/* ===================== Languages (i18n.js) =====================
   The app interface in Spanish (Español). Course content (lessons, questions, explanations) stays in
   English unless the course has a Spanish overlay (ES_COURSES below), and is marked with its language so
   screen readers and read-aloud pronounce it correctly. Overlays: learn/courses/<id>.es.json, built by
   es_build.py from src<TAG>/es/. The overlay holds text only; answer keys always come from the English course.

   How it works: after each screen is drawn, every piece of interface text that exactly matches an entry
   in ES (or a pattern in ES_PATTERNS) is replaced. Anything not listed stays in English, so a missing
   entry never breaks the app. To translate a new button or heading, add its exact English text here.
   To add another language later, add a dictionary like ES and an entry to LANGS. */
const LANGS = [['en', 'English'], ['es', 'Español']];
const ES = {
  'Page not found':'Página no encontrada', "We couldn't find the page":'No encontramos la página', '. The link may have a typo, or the page may have moved.':'. Puede que el enlace tenga un error o que la página se haya movido.', 'Did you mean':'¿Quisiste decir', 'Go to Home':'Ir al inicio', 'Browse all courses':'Ver todos los cursos',
  'Translation (Spanish wording)':'Traducción (redacción en español)',
  // Navigation, header, footer
  'Home':'Inicio', 'Explore':'Explorar', 'Academic & exam prep':'Académico y preparación de exámenes', 'McLearn originals':'Originales de McLearn',
  'My learning':'Mi aprendizaje', 'Practice lab':'Laboratorio de práctica', 'My pathway':'Mi ruta', 'My portfolio':'Mi portafolio', 'Settings':'Configuración',
  'Today':'Hoy', 'Practice':'Práctica', 'Portfolio':'Portafolio', 'Pathway':'Ruta', 'Help':'Ayuda', 'Request a class':'Pedir una clase',
  'Terms of Use':'Términos de uso', 'Privacy':'Privacidad', 'Virtual professor':'Profesor virtual', 'Get help':'Obtener ayuda', 'Course counselor':'Consejero de cursos',
  'AI tutor':'Tutor de IA', 'Daily review':'Repaso diario', 'Insights':'Análisis', 'Test-day toolkit':'Kit para el día del examen',
  'Groups and classes':'Grupos y clases', 'School and district':'Escuela y distrito', 'Study packs':'Paquetes de estudio', 'Help and how-to':'Ayuda y guía', 'Account and sync':'Cuenta y sincronización', 'Study coach':'Entrenador de estudio',
  'Skip to content':'Saltar al contenido', 'Learning Headquarters':'Centro de Aprendizaje', 'Learning center':'Centro de aprendizaje', 'Learn':'Aprender', 'My account':'Mi cuenta', 'Instructor workspace':'Espacio del instructor', 'For teachers, tutors and course authors':'Para docentes, tutores y autores de cursos', 'Study':'Estudiar',
  'Streaks and badges':'Rachas e insignias', 'Help and info':'Ayuda e información', 'Video studio':'Estudio de video',
  'Learn something. Build something. Move forward.':'Aprende algo. Construye algo. Sigue adelante.', 'Offline':'Sin conexión', 'Learner':'Estudiante',
  'Main navigation':'Navegación principal', 'Open navigation':'Abrir navegación', 'Switch light or dark appearance':'Cambiar entre modo claro y oscuro',
  'Quick navigation':'Navegación rápida', 'Learner: profile and settings':'Estudiante: perfil y configuración',
  'McLearn Media. Learning for knowledge, growth and opportunity.':'McLearn Media. Aprender para el conocimiento, el crecimiento y la oportunidad.',
  'Educational content is for learning and preparation. Exam programs are independent study materials, not affiliated with or endorsed by ETS, Pearson, ACT or College Board. Praxis is a registered trademark of ETS, ACT of ACT Education Corp. and SAT of College Board; all trademarks belong to their owners. Requirements and standards change; confirm them with the official organization. Course Completion Records are personal records, not accredited, and are not certifications, licenses or academic credit. No score or pass is guaranteed.':
    'El contenido educativo es para aprender y prepararse. Los programas de exámenes son materiales de estudio independientes, sin afiliación ni respaldo de ETS, Pearson, ACT o College Board. Praxis es marca registrada de ETS, ACT de ACT Education Corp. y SAT de College Board; todas las marcas pertenecen a sus dueños. Los requisitos y estándares cambian; confírmalos con la organización oficial. Los Registros de Finalización de Curso son registros personales, no acreditados, y no son certificaciones, licencias ni créditos académicos. No se garantiza ningún puntaje ni aprobación.',
  // Home and explore
  'Done for today':'Terminé por hoy', 'Signed out. Your progress stays on this device.':'Cerraste sesión. Tu progreso sigue en este dispositivo.',
  'Welcome to your learning headquarters.':'Te damos la bienvenida a tu centro de aprendizaje.', 'Your first name':'Tu nombre', 'Save':'Guardar', 'A good place to start':'Un buen lugar para empezar',
  'Start':'Empezar', 'See my pathway':'Ver mi ruta', 'Original':'Original', 'Academic':'Académico', 'Estimated study time':'Tiempo de estudio estimado', 'Start a streak today':'Empieza una racha hoy',
  'None answered yet':'Aún no hay respuestas', 'completed':'completados', 'Get started in three steps':'Empieza en tres pasos', 'Tell us your name':'Dinos tu nombre',
  'Use the box at the top of this page.':'Usa el cuadro en la parte superior de esta página.', 'Choose what you want to do':'Elige lo que quieres hacer',
  "We'll match courses and a pathway.":'Te sugerimos cursos y una ruta.', 'Choose interests':'Elegir intereses', 'Pick a pathway or a first course':'Elige una ruta o un primer curso',
  'You can change it any time.':'Puedes cambiarlo cuando quieras.', 'See pathways':'Ver rutas', 'Recommended for you':'Recomendado para ti',
  'Tell us your interests on the Explore page for better picks.':'Cuéntanos tus intereses en la página Explorar para mejores sugerencias.', 'Full catalog':'Catálogo completo',
  'Two learning divisions':'Dos divisiones de aprendizaje', 'One headquarters, two ways to grow.':'Un centro, dos maneras de crecer.', 'Three learning divisions':'Tres divisiones de aprendizaje', 'One headquarters, three ways to grow.':'Un centro, tres maneras de crecer.', 'Financial literacy':'Educación financiera', 'Financial Literacy':'Educación financiera', 'My goals':'Mis metas', 'All goals':'Todas las metas',
  'Open':'Abrir', 'Recent activity':'Actividad reciente', 'Your activity will appear here.':'Tu actividad aparecerá aquí.', 'What should we call you?':'¿Cómo te llamamos?',
  'Explore learning':'Explorar el aprendizaje', 'What do you want to do?':'¿Qué quieres hacer?', 'Advance my teaching career':'Avanzar en mi carrera docente',
  'Prepare for college entrance tests':'Prepararme para exámenes de admisión universitaria', 'Start or grow a business':'Iniciar o hacer crecer un negocio', 'Make films':'Hacer películas',
  'Make and release music':'Crear y publicar música', 'Write and publish a book':'Escribir y publicar un libro', 'Use AI and digital tools':'Usar IA y herramientas digitales',
  'Lead people and communicate':'Liderar personas y comunicar', 'Search courses':'Buscar cursos', 'Division':'División', 'All divisions':'Todas las divisiones', 'Category':'Categoría',
  'All categories':'Todas las categorías', 'Sort':'Ordenar', 'Default order':'Orden predeterminado', 'Best match for me':'Lo mejor para mí', 'My progress':'Mi progreso', 'A to Z':'De la A a la Z',
  'Your interests':'Tus intereses', 'Search courses, subjects or skills':'Busca cursos, materias o habilidades', 'View course':'Ver curso', 'Complete course':'Curso completo',
  'Next step:':'Siguiente paso:', 'McLearn original':'Original de McLearn', 'Educator preparation':'Preparación docente', 'Explore courses':'Explorar cursos', 'Exam preparation':'Preparación de exámenes',
  'Continue':'Continuar', 'Business':'Negocios', 'Film and media':'Cine y medios', 'Writing and publishing':'Escritura y publicación', 'Technology':'Tecnología', 'Personal development':'Desarrollo personal',
  'Music production':'Producción musical', 'Beginner':'Principiante', 'Intermediate':'Intermedio', 'Advanced':'Avanzado', 'Beginner to advanced':'De principiante a avanzado', 'Take the quick tour':'Hacer el recorrido rápido',
  // My learning, practice, pathway, portfolio
  'Study time':'Tiempo de estudio', 'Courses started':'Cursos iniciados', 'Lessons completed':'Lecciones completadas', 'credited at reading time':'según el tiempo de lectura', 'Practice accuracy':'Precisión en la práctica',
  'This week':'Esta semana', 'Learning actions per day':'Acciones de aprendizaje por día', 'Log study time':'Registrar tiempo de estudio', 'Add':'Agregar', 'Minutes':'Minutos', 'Course progress':'Progreso del curso',
  'You have not started a course yet.':'Aún no has empezado un curso.', 'Notes you write in lessons collect here.':'Las notas que escribes en las lecciones se reúnen aquí.', 'Practice history':'Historial de práctica',
  'No practice sets yet.':'Aún no hay prácticas.', 'Activity':'Actividad', 'No activity yet.':'Aún no hay actividad.', 'My notes':'Mis notas', 'Mixed review':'Repaso mixto', 'Course':'Curso', 'Questions':'Preguntas',
  'Best':'Mejor', 'To retry':'Para repetir', '10 questions':'10 preguntas', '20 questions':'20 preguntas', '40 questions':'40 preguntas', 'Choose a pathway':'Elige una ruta', 'Follow this pathway':'Seguir esta ruta',
  'Current pathway':'Ruta actual', 'Leave pathway':'Dejar la ruta', 'Switch pathway':'Cambiar de ruta', 'Next step':'Siguiente paso', 'Review':'Repasar', 'Learning goals':'Metas de aprendizaje',
  'No goals yet. A goal with a date is easier to keep.':'Aún no hay metas. Una meta con fecha es más fácil de cumplir.', 'New learning goal':'Nueva meta de aprendizaje', 'Target date':'Fecha objetivo', 'Add goal':'Agregar meta',
  'Add a learning goal, such as: finish ESOL lessons by March':'Agrega una meta, por ejemplo: terminar las lecciones de ESOL para marzo', 'Credential and admissions planner':'Planificador de credenciales y admisiones',
  'Planning for':'Planeando para', 'U.S. state or territory license':'Licencia de un estado o territorio de EE. UU.', 'Country or ministry requirement':'Requisito de un país o ministerio',
  'College or university admission':'Admisión a college o universidad', 'Career skill growth':'Desarrollo de habilidades profesionales', 'State, country or institution':'Estado, país o institución',
  'Target credential or goal':'Credencial o meta', 'Official target score (from the authority)':'Puntaje oficial requerido (según la autoridad)', 'Save plan':'Guardar plan', 'Courses in my plan':'Cursos en mi plan',
  'Official verification checklist':'Lista de verificación oficial', 'Optional':'Opcional', 'My learning portfolio':'Mi portafolio de aprendizaje', 'Copy summary':'Copiar resumen', 'Course records':'Registros de cursos',
  'Projects':'Proyectos', 'applied work':'trabajo aplicado', 'questions answered':'preguntas respondidas', 'Course completion records':'Registros de cursos completados',
  'Finish every lesson in a course to add a record here.':'Termina todas las lecciones de un curso para agregar un registro aquí.', 'Projects and applied work':'Proyectos y trabajo aplicado',
  'Add an independent project':'Agregar un proyecto independiente', 'Title':'Título', 'Related course':'Curso relacionado', 'None':'Ninguno', 'Description':'Descripción', 'Add project':'Agregar proyecto',
  'Goals achieved':'Metas logradas', 'Completed goals will appear here.':'Las metas cumplidas aparecerán aquí.', 'Practice summary':'Resumen de práctica', 'Complete a practice set to see results.':'Completa una práctica para ver resultados.',
  // Settings
  'Settings and backup':'Configuración y copia de seguridad', 'Profile and appearance':'Perfil y apariencia', 'Your name':'Tu nombre', 'Save name':'Guardar nombre', 'Appearance':'Apariencia', 'Light':'Claro', 'Dark':'Oscuro',
  'Match my device':'Igual que mi dispositivo', 'This device':'Este dispositivo', 'Text size':'Tamaño del texto', 'Larger':'Más grande', 'Largest':'El más grande',
  "Your device's text size and zoom always apply too.":'El tamaño de texto y el zoom de tu dispositivo también se aplican siempre.', 'Read-aloud voice':'Voz de lectura en voz alta', 'My device default':'La predeterminada de mi dispositivo',
  'Read-aloud speed':'Velocidad de lectura en voz alta', 'Slower':'Más lento', 'Normal':'Normal', 'Fast':'Rápido', 'Faster':'Más rápido', 'Fastest':'Lo más rápido', 'Test the voice':'Probar la voz',
  'Keep the screen on during timed exams and while listening':'Mantener la pantalla encendida durante exámenes cronometrados y al escuchar', 'Install as an app':'Instalar como aplicación', 'Install app':'Instalar la aplicación', 'Install':'Instalar',
  'Add to Home screen':'Agregar a la pantalla de inicio', 'Accessibility':'Accesibilidad', 'Extra time on timed exams':'Tiempo adicional en exámenes cronometrados', 'Standard time':'Tiempo estándar',
  'Time and a quarter (1.25×)':'Tiempo y cuarto (1.25×)', 'Time and a half (1.5×)':'Tiempo y medio (1.5×)', 'Double time (2×)':'Doble tiempo (2×)', 'Extra text spacing':'Espaciado de texto adicional',
  'Underline all links':'Subrayar todos los enlaces', 'Makes links easy to spot without relying on color.':'Hace que los enlaces se vean fácilmente sin depender del color.',
  'More space between lines, words and letters. Helpful for dyslexia and low vision.':'Más espacio entre líneas, palabras y letras. Útil para la dislexia y la baja visión.',
  'These settings stay on this device. The app also follows your device\'s own settings for text size, dark mode, reduced motion, high contrast and screen readers.':'Esta configuración se guarda en este dispositivo. La aplicación también sigue la configuración de tu dispositivo para el tamaño del texto, el modo oscuro, el movimiento reducido, el alto contraste y los lectores de pantalla.',
  'Use this if you have, or plan to request, testing accommodations. The real test gives extra time only when the testing company approves it, so practice at the time you will actually get.':'Úsalo si tienes, o piensas pedir, adaptaciones para el examen. El examen real da tiempo adicional solo si la empresa evaluadora lo aprueba, así que practica con el tiempo que de verdad tendrás.',
  'Language':'Idioma', 'Tell us':'Cuéntanos', 'or use Report a problem.':'o usa Informar un problema.', 'Account and cloud sync':'Cuenta y sincronización en la nube', 'Sign in or create an account':'Inicia sesión o crea una cuenta',
  'Back up your progress':'Haz una copia de tu progreso', 'Last backup: never':'Última copia: nunca', 'Download backup file':'Descargar archivo de copia', 'Copy backup text':'Copiar texto de la copia',
  'Restore from a backup':'Restaurar desde una copia', 'Choose a backup file':'Elegir un archivo de copia', 'Or paste backup text':'O pega el texto de la copia', 'Restore pasted backup':'Restaurar la copia pegada',
  'Course content file':'Archivo de contenido de cursos', 'Download course content':'Descargar contenido de cursos', 'Copy course content':'Copiar contenido de cursos', 'Start over':'Empezar de nuevo', 'Erase everything':'Borrar todo', 'About':'Acerca de',
  'Erase all progress, goals, notes and projects in this browser.':'Borra todo el progreso, las metas, las notas y los proyectos de este navegador.',
  // Course page
  'You will be able to':'Podrás', 'Quick 5':'5 rápidas', 'Progress':'Progreso', 'Lessons':'Lecciones', 'Reading time':'Tiempo de lectura', 'Practice questions':'Preguntas de práctica', 'Best practice score':'Mejor puntaje de práctica',
  'Not yet':'Todavía no', 'Level':'Nivel', 'Last checked':'Última revisión', 'Teach me':'Enséñame', 'Show me':'Muéstrame', 'Let me practice':'Déjame practicar', 'Apply it':'Aplícalo', 'Course outline':'Temario del curso',
  'Apply it: projects':'Aplícalo: proyectos', 'About this course':'Acerca de este curso', 'What completion means':'Qué significa completar', 'Content status':'Estado del contenido',
  'Last checked against official sources:':'Última revisión con fuentes oficiales:', 'Sources and official information':'Fuentes e información oficial', 'How this course maps to the test':'Cómo se relaciona este curso con el examen',
  'Official content category':'Categoría oficial del contenido', 'Share of the test':'Parte del examen', 'Units here':'Unidades aquí', 'Study tools for this course':'Herramientas de estudio para este curso',
  'Learn it deeper':'Apréndelo a fondo', 'Printable study guide':'Guía de estudio imprimible', 'Unit quizzes':'Cuestionarios por unidad', 'Glossary A to Z':'Glosario de la A a la Z', 'Practice on paper':'Practicar en papel',
  'Study prep · not an official exam product':'Preparación de estudio · no es un producto oficial del examen', 'Flashcards':'Tarjetas de memoria', 'Diagnostic':'Diagnóstico', 'Find where to start':'Descubre dónde empezar',
  'Practice one category':'Practicar una categoría', 'Test date plan':'Plan para la fecha del examen', 'Set your test date':'Fija la fecha de tu examen', 'Ask the professor':'Preguntar al profesor', 'Ask the tutor':'Preguntar al tutor',
  'Voice quiz':'Cuestionario por voz', 'Final practice test':'Examen final de práctica', 'Course overview':'Resumen del curso',
  'The real exam, and whether you\'re ready for it':'El examen real y si estás listo para él', 'Sections':'Secciones', 'Scoring':'Puntuación', 'Timed practice exam':'Examen de práctica cronometrado',
  'Readiness estimate':'Estimación de preparación', 'No estimate yet':'Aún no hay estimación', 'Category on the real test':'Categoría en el examen real', 'Real-test questions':'Preguntas en el examen real',
  "You've answered":'Has respondido', 'Your accuracy':'Tu precisión', 'Readiness checklist':'Lista de preparación', 'Eight-week study plan':'Plan de estudio de ocho semanas',
  'Your state\'s passing score':'Puntaje de aprobación de tu estado', 'State or agency':'Estado o agencia', 'Choose…':'Elegir…', 'Passing scaled score':'Puntaje escalado de aprobación', 'Other or not sure':'Otro o no estoy seguro',
  // Lesson
  'Learning objective:':'Objetivo de aprendizaje:', '2-minute audio summary':'Resumen en audio de 2 minutos', 'Go deeper':'Profundiza', 'Key terms':'Términos clave', 'Practice exercises':'Ejercicios de práctica', 'Quick check':'Comprobación rápida',
  'Show the model answer':'Ver la respuesta modelo', 'My work for this task':'Mi trabajo para esta tarea', 'Save to my portfolio':'Guardar en mi portafolio', 'Sources and further reading':'Fuentes y lecturas adicionales',
  'Mark lesson complete':'Marcar la lección como completada', 'Notes for this lesson':'Notas de esta lección', 'Next lesson':'Siguiente lección', 'Previous lesson':'Lección anterior', 'Lesson navigation':'Navegación de lecciones',
  'Practice this course':'Practicar este curso', 'Listen to this lesson':'Escuchar esta lección', 'Reading speed':'Velocidad de lectura', 'Normal speed':'Velocidad normal', 'Ask AI about this lesson':'Preguntar a la IA sobre esta lección',
  'Go to the quick check':'Ir a la comprobación rápida', 'Lesson in 60 seconds':'La lección en 60 segundos', 'Explain it back':'Explícalo con tus palabras', 'Check against the main ideas':'Comparar con las ideas principales',
  'Think deeper':'Piensa más a fondo', 'Watch or listen':'Ver o escuchar', 'Write your work here. It saves on this device.':'Escribe tu trabajo aquí. Se guarda en este dispositivo.',
  'Write what you want to remember. Notes save automatically on this device.':'Escribe lo que quieres recordar. Las notas se guardan automáticamente en este dispositivo.',
  'Write what you remember, without looking back.':'Escribe lo que recuerdas, sin volver a mirar.', 'What I remember from this lesson':'Lo que recuerdo de esta lección',
  'Ask the tutor about this lesson':'Preguntar al tutor sobre esta lección', 'Your question about this lesson':'Tu pregunta sobre esta lección', 'Ask':'Preguntar', 'Explain it simply':'Explícalo de forma sencilla',
  'Another example':'Otro ejemplo', 'Quiz me on it':'Hazme preguntas', 'What part is unclear?':'¿Qué parte no está clara?', 'Report a problem with this lesson':'Informar un problema con esta lección',
  'Report a problem with this question':'Informar un problema con esta pregunta', 'How to solve it, step by step':'Cómo resolverlo, paso a paso', 'Why the other choices are wrong':'Por qué las otras opciones son incorrectas', 'Preview':'Versión preliminar', 'Reviewed':'Revisado', 'Verified Alignment':'Alineación verificada',
  'Answer to see the explanation. These count toward your practice total.':'Responde para ver la explicación. Estas cuentan para tu total de práctica.',
  // Practice and exams
  'Tip: on a keyboard, press A, B, C or D to answer.':'Consejo: con un teclado, presiona A, B, C o D para responder.', 'Read question aloud':'Leer la pregunta en voz alta', 'Stop reading':'Dejar de leer',
  'Answer choices':'Opciones de respuesta', 'Correct.':'Correcto.', 'Not quite.':'No exactamente.', 'Next question':'Siguiente pregunta', 'See results':'Ver resultados', 'Practice set complete':'Práctica terminada',
  'Start a new set':'Empezar otra práctica', 'Done':'Listo', 'Review what you missed':'Repasa lo que fallaste', 'Answer:':'Respuesta:', 'Before you answer:':'Antes de responder:', 'I know this':'Lo sé',
  "I'd be guessing":'Estaría adivinando', 'Before you answer, how sure are you?':'Antes de responder, ¿qué tan seguro estás?', 'Flag for review':'Marcar para revisar', '⚑ Flagged':'⚑ Marcada',
  'Time left in this section':'Tiempo restante en esta sección', 'Start the clock':'Iniciar el reloj', 'Cancel':'Cancelar', 'Are you sure?':'¿Estás seguro?', 'Yes, continue':'Sí, continuar',
  'Informal practice result. Not an official exam score or a measure of professional qualification.':'Resultado de práctica informal. No es un puntaje oficial ni una medida de calificación profesional.',
  'Five minutes left in this section.':'Quedan cinco minutos en esta sección.', 'One minute left in this section.':'Queda un minuto en esta sección.',
  // Report a problem
  'What is wrong?':'¿Qué está mal?', 'Details (optional)':'Detalles (opcional)', 'Save and email report':'Guardar y enviar el informe por correo', 'Save report':'Guardar el informe',
  'The marked answer is wrong':'La respuesta marcada es incorrecta', 'Two answers could be right':'Dos respuestas podrían ser correctas', 'The explanation does not match the answer':'La explicación no coincide con la respuesta',
  'Typo, unclear wording or a missing word':'Error de escritura, redacción confusa o falta una palabra', 'A link does not work':'Un enlace no funciona',
  'Hard to use with my device, screen reader or keyboard':'Difícil de usar con mi dispositivo, lector de pantalla o teclado', 'Something else':'Otra cosa', 'Report saved. Thank you.':'Informe guardado. Gracias.',
  'My problem reports':'Mis informes de problemas', 'Email':'Correo', 'Copy':'Copiar', 'Delete':'Eliminar', 'Share':'Compartir',
  // Study tools
  'Print or save PDF':'Imprimir o guardar en PDF', 'Study guide':'Guía de estudio', 'Find a term':'Buscar un término', 'Glossary letters':'Letras del glosario', 'Number of questions':'Número de preguntas',
  'Answer key':'Clave de respuestas', 'My study coach':'Mi entrenador de estudio', 'Focus timer':'Temporizador de concentración', '25 minutes':'25 minutos', '45 minutes':'45 minutos', '60 minutes':'60 minutos',
  'Memory':'Memoria', 'Open daily review':'Abrir el repaso diario', 'Test dates and plans':'Fechas de examen y planes', 'Nothing is due right now':'No hay nada pendiente ahora', 'Back to my study coach':'Volver a mi entrenador de estudio',
  'Study rhythm':'Ritmo de estudio', 'Day streak':'Racha de días', 'days in a row':'días seguidos', 'Memory bank':'Banco de memoria', 'Accuracy':'Precisión', 'Confidence check':'Control de confianza',
  'Why I miss questions':'Por qué fallo preguntas', 'How McLearn helps you remember':'Cómo McLearn te ayuda a recordar', 'Pacing calculator':'Calculadora de ritmo', 'My test':'Mi examen', 'Per question':'Por pregunta',
  'Checkpoints':'Puntos de control', 'Question strategies':'Estrategias para preguntas', 'Calm under pressure':'Calma bajo presión', 'Test-week checklist':'Lista para la semana del examen',
  'Cards from':'Tarjetas de', 'Every unit':'Todas las unidades', 'Flip cards':'Voltear tarjetas', 'Quiz me':'Hazme preguntas', 'Turn the card':'Voltear la tarjeta', 'Mode':'Modo',
  'Diagnostic: where should you start?':'Diagnóstico: ¿por dónde empezar?', 'Start the diagnostic':'Empezar el diagnóstico', 'Not now':'Ahora no',
  // Help and request
  'Search help':'Buscar en la ayuda', 'How to use the app':'Cómo usar la aplicación', 'Questions and answers':'Preguntas y respuestas', 'Ask AI':'Preguntar a la IA', 'Your question':'Tu pregunta',
  'Search McLearn help':'Buscar en la ayuda de McLearn', 'Copy question':'Copiar la pregunta', 'Help sections':'Secciones de ayuda', 'What class or exam do you want?':'¿Qué clase o examen quieres?', 'Type':'Tipo',
  'Certification or exam prep':'Certificación o preparación de exámenes', 'School or college subject':'Materia escolar o universitaria', 'Creative skill':'Habilidad creativa', 'Career or business skill':'Habilidad profesional o de negocios',
  'Other':'Otro', 'Any level':'Cualquier nivel', 'Anything we should know? (optional)':'¿Algo que debamos saber? (opcional)', 'Your name (optional)':'Tu nombre (opcional)',
  'Email or phone for a reply (optional)':'Correo o teléfono para responderte (opcional)', 'Save and email my request':'Guardar y enviar mi solicitud por correo', 'privacy notice':'aviso de privacidad', 'My requests':'Mis solicitudes',
  'What is your goal?':'¿Cuál es tu meta?', 'Choose a goal':'Elige una meta', 'Where will you use it?':'¿Dónde lo usarás?', 'Choose a state or territory':'Elige un estado o territorio', 'Outside the U.S.':'Fuera de EE. UU.',
  'Target test or finish date (optional)':'Fecha del examen o de terminación (opcional)', 'Hours a week I can study':'Horas por semana que puedo estudiar', 'Get my recommendation':'Ver mi recomendación',
  'Privacy notice':'Aviso de privacidad', 'Sign in':'Iniciar sesión', 'Create a free account':'Crear una cuenta gratis', 'Username':'Nombre de usuario', 'Password':'Contraseña',
  'Sign in or create a free account':'Inicia sesión o crea una cuenta gratis', 'Wed':'mié', 'Thu':'jue', 'Fri':'vie', 'Sat':'sáb', 'Sun':'dom', 'Mon':'lun', 'Tue':'mar',
  'Choose your first course. Most learners start with the course closest to their next test or goal.':'Elige tu primer curso. La mayoría empieza con el curso más cercano a su próximo examen o meta.',
  'Start with Lesson 1. Each lesson takes about 15 to 25 minutes.':'Empieza con la lección 1. Cada lección toma entre 15 y 25 minutos.',
  'Read this lesson, answer the quick check, then press Mark lesson complete at the bottom.':'Lee esta lección, responde la comprobación rápida y luego presiona Marcar la lección como completada al final.',
  'Answer, then read the explanation, even when you are right.':'Responde y luego lee la explicación, incluso cuando aciertes.',
  'Discover what to learn, follow a clear path, practice with explanations and keep a record of what you build.':'Descubre qué aprender, sigue una ruta clara, practica con explicaciones y guarda un registro de lo que construyes.',
  'Not sure where to start? Choose what you want to do, and we\'ll point you to courses and a pathway.':'¿No sabes por dónde empezar? Elige lo que quieres hacer y te indicaremos cursos y una ruta.',
  'Your progress, practice and study time, saved on this device.':'Tu progreso, práctica y tiempo de estudio, guardados en este dispositivo.',
  'Add time you spent studying away from the app, such as reading or practice tests.':'Agrega el tiempo que estudiaste fuera de la aplicación, como lecturas o exámenes de práctica.',
  'Your work saves on this device and appears in your portfolio.':'Tu trabajo se guarda en este dispositivo y aparece en tu portafolio.',
  'Academic Learning & Exam Readiness':'Aprendizaje académico y preparación para exámenes', 'Original McLearn Media Learning':'Aprendizaje original de McLearn Media',
  'Spanish interface (beta). Lessons and questions are in English for now; Spanish course content is on the way.':'Interfaz en español (beta). Por ahora las lecciones y preguntas están en inglés; el contenido de los cursos en español está en camino.',
  /* Audit screens (December 2026): goal picker, account, age, recovery codes, verification status */
  'Start by choosing what you want to accomplish. We will match courses from every school.':'Empieza eligiendo lo que quieres lograr. Te sugeriremos cursos de todas las escuelas.',
  'Choose my goal':'Elegir mi meta',
  'Your next step: choose your goal':'Tu siguiente paso: elige tu meta',
  'Tell us what you want to accomplish below, and we\'ll point you to your first lesson.':'Dinos abajo lo que quieres lograr y te llevaremos a tu primera lección.',
  'What would you like to accomplish?':'¿Qué te gustaría lograr?',
  'Choose a destination and we\'ll match courses from every school. You can change it any time.':'Elige un destino y te sugeriremos cursos de todas las escuelas. Puedes cambiarlo cuando quieras.',
  'Academic success':'Éxito académico',
  'Career preparation':'Preparación profesional',
  'Business ownership':'Tener un negocio',
  'Creative development':'Desarrollo creativo',
  'Money skills':'Finanzas personales', 'Budgeting, credit, paying for college, investing and taxes':'Presupuesto, crédito, cómo pagar la universidad, inversión e impuestos', 'Manage my money':'Manejar mi dinero',
  'College entrance tests and teacher licensing exams':'Exámenes de admisión universitaria y de licencia docente',
  'College entrance tests, teacher licensing exams and high school history':'Exámenes de admisión universitaria, de licencia docente e historia de secundaria',
  'Workplace skills, AI tools and leading people':'Habilidades laborales, herramientas de IA y liderazgo de personas',
  'Start, run and grow a business':'Empezar, dirigir y hacer crecer un negocio',
  'Film, music, writing and publishing':'Cine, música, escritura y publicación',
  'Your goal:':'Tu meta:',
  'Change goal':'Cambiar meta',
  'School subjects, standardized test preparation, educator development and professional knowledge. Exam programs are independent study materials, not official exam products.':'Materias escolares, preparación para exámenes estandarizados, formación docente y conocimiento profesional. Los programas de examen son materiales de estudio independientes, no productos oficiales de los exámenes.',
  'Courses created and owned by McLearn Media: entrepreneurship, filmmaking, music, publishing, AI, leadership and Black history, built around real projects.':'Cursos creados por McLearn Media y de su propiedad: emprendimiento, cine, música, publicación, IA, liderazgo e historia afroamericana y africana, basados en proyectos reales.',
  'An account is optional. Create one only if you want to sync devices or join a group or class.':'La cuenta es opcional. Créala solo si quieres sincronizar dispositivos o unirte a un grupo o clase.',
  'An account is free and optional. Everything in the app works without one, offline. With an account your progress syncs across your phone, tablet and computer, and you can join study groups and classes, earn completion records you can share and publish a portfolio.':'La cuenta es gratuita y opcional. Todo en la aplicación funciona sin ella y sin conexión. Con una cuenta tu progreso se sincroniza entre tu teléfono, tableta y computadora, y puedes unirte a grupos de estudio y clases, obtener constancias de finalización para compartir y publicar un portafolio.',
  'Cloud accounts are not available on this copy of the app right now. Your progress keeps saving on this device.':'Las cuentas en la nube no están disponibles en esta copia de la aplicación por ahora. Tu progreso se sigue guardando en este dispositivo.',
  'You are offline. Connect to sign in. Your progress keeps saving on this device.':'No tienes conexión. Conéctate para iniciar sesión. Tu progreso se sigue guardando en este dispositivo.',
  'Forgot your password? Use a recovery code':'¿Olvidaste tu contraseña? Usa un código de recuperación',
  'What an account stores':'Qué guarda una cuenta',
  'Your username, display name, a scrambled (hashed) password and a copy of your learning data (progress, notes, projects and settings) so it can sync. No email, phone number, payment or advertising data. You can delete the account and everything in it at any time.':'Tu nombre de usuario, tu nombre visible, una contraseña cifrada (hash) y una copia de tus datos de aprendizaje (progreso, notas, proyectos y ajustes) para poder sincronizarlos. Ningún correo, teléfono, dato de pago ni de publicidad. Puedes borrar la cuenta y todo su contenido cuando quieras.',
  '3 to 24 letters, numbers, dots, dashes or underscores. Don\'t use your full name or email.':'De 3 a 24 letras, números, puntos, guiones o guiones bajos. No uses tu nombre completo ni tu correo.',
  'Age':'Edad',
  'I am 13 or older':'Tengo 13 años o más',
  'I am under 13, and a parent, guardian or teacher is setting this up with me with permission':'Tengo menos de 13 años, y una madre, padre, tutor o maestro la está creando conmigo con permiso',
  'Accounts for learners under 13 keep the cloud tutor and public portfolio switched off and cannot become teacher accounts.':'Las cuentas de menores de 13 años mantienen apagados el tutor en la nube y el portafolio público, y no pueden convertirse en cuentas de maestro.',
  'The age I chose is correct, and I agree to the':'La edad que elegí es correcta y acepto los',
  'Create my free account':'Crear mi cuenta gratuita',
  'Enter your username, one of the recovery codes you saved when you made the account, and a new password. Each code works once, and using one signs out your other devices.':'Escribe tu nombre de usuario, uno de los códigos de recuperación que guardaste al crear la cuenta y una contraseña nueva. Cada código sirve una sola vez, y usarlo cierra la sesión en tus otros dispositivos.',
  'Recovery code':'Código de recuperación',
  'Recovery codes':'Códigos de recuperación',
  'New password':'Contraseña nueva',
  'Current password':'Contraseña actual',
  'Reset my password':'Restablecer mi contraseña',
  'No recovery codes? Accounts have no email, so nobody can reset the password for you. Make a new account and restore a backup file from Settings; that is why regular backups matter.':'¿No tienes códigos de recuperación? Las cuentas no usan correo, así que nadie puede restablecer la contraseña por ti. Crea una cuenta nueva y restaura un archivo de respaldo desde Ajustes; por eso importan los respaldos frecuentes.',
  'Save your recovery codes now':'Guarda ahora tus códigos de recuperación',
  'If you ever forget your password, any one of these codes lets you set a new one. Each code works once.':'Si alguna vez olvidas tu contraseña, cualquiera de estos códigos te permite crear una nueva. Cada código sirve una sola vez.',
  'This is the only time they are shown.':'Esta es la única vez que se muestran.',
  'Print them, write them down, or save them in a password manager, and keep them private.':'Imprímelos, anótalos o guárdalos en un administrador de contraseñas, y mantenlos en privado.',
  'Copy codes':'Copiar códigos',
  'I saved them':'Ya los guardé',
  'Recovery codes let you reset a forgotten password without email.':'Los códigos de recuperación te permiten restablecer una contraseña olvidada sin correo.',
  'You have no recovery codes.':'No tienes códigos de recuperación.',
  'If you forget your password, you could lose this account. Make a new set now.':'Si olvidas tu contraseña, podrías perder esta cuenta. Crea un juego nuevo ahora.',
  'Make new recovery codes':'Crear códigos de recuperación nuevos',
  'Making a new set cancels the old codes.':'Crear un juego nuevo anula los códigos anteriores.',
  'New recovery codes made. Save them now.':'Códigos de recuperación nuevos creados. Guárdalos ahora.',
  'Recovery codes copied. Keep them somewhere safe.':'Códigos de recuperación copiados. Guárdalos en un lugar seguro.',
  'Verification status':'Estado de verificación',
  'Course status:':'Estado del curso:',
  'Aligned to:':'Alineado con:',
  'Expert review:':'Revisión de expertos:',
  'Next review:':'Próxima revisión:',
  'Not yet reviewed by an outside subject-matter expert.':'Aún no lo ha revisado un experto externo en la materia.',
  'Content is complete and checked by McLearn, but no documented outside review has been recorded yet.':'El contenido está completo y revisado por McLearn, pero aún no hay una revisión externa documentada.',
  'A dated, documented content review is on record.':'Hay una revisión de contenido documentada y fechada.',
  'Checked line by line against the official specification, reviewed by named, qualified subject-matter and assessment reviewers, with every official topic covered.':'Comparado línea por línea con la especificación oficial, revisado por revisores identificados y calificados en la materia y en evaluación, con todos los temas oficiales cubiertos.',
  'What this course still needs for the next level':'Lo que este curso aún necesita para el siguiente nivel',
  'What this course still needs for Verified Alignment':'Lo que este curso aún necesita para la alineación verificada',
  'A dated, documented content review that names the reviewer':'Una revisión de contenido documentada y fechada que nombre al revisor',
  'A subject-matter review by a named, qualified reviewer (name and credential)':'Una revisión de la materia por un revisor identificado y calificado (nombre y credencial)',
  'An assessment review of the question bank by a named, qualified reviewer':'Una revisión del banco de preguntas por un revisor de evaluación identificado y calificado',
  'The official specification compared line by line, with the date, document and who compared it':'La especificación oficial comparada línea por línea, con la fecha, el documento y quién la comparó',
  'Spot an error? Use Report a problem on any lesson or question. Corrections are made as reports come in.':'¿Ves un error? Usa Reportar un problema en cualquier lección o pregunta. Las correcciones se hacen a medida que llegan los reportes.',
  'Not sure yet':'Aún no lo sé', 'You have':'Tienes',
  'Did not pass':'No aprobé'
};
const ES_PATTERNS = [
  [/^Start the full-length exam \((\d+) questions, (.+)\)$/, (m, a, b) => `Empezar el examen completo (${a} preguntas, ${b})`],
  [/^Half-length practice \((\d+) questions, shorter than the real test\)$/, (m, a) => `Práctica de media duración (${a} preguntas, más corta que el examen real)`],
  [/^(.+) \(due now\), or within 30 days of any change to the official outline\.$/, (m, a) => `${a} (pendiente ahora), o dentro de los 30 días posteriores a cualquier cambio en el temario oficial.`],
  [/^, as of (.+)\.$/, (m, a) => `, a fecha de ${a}.`], [/^(.+), or within 30 days of any change to the official outline\.$/, (m, a) => `${a}, o dentro de los 30 días posteriores a cualquier cambio en el temario oficial.`],
  [/^(View course|Continue|Review course): (.+)$/, (m, a, b) => `${({'View course':'Ver curso', 'Continue':'Continuar', 'Review course':'Repasar curso'})[a]}: ${b}`],
  [/^Password reset\. (\d+) recovery codes? left\.$/, (m, a) => `Contraseña restablecida. Quedan ${a} códigos de recuperación.`],
  [/^unused recovery codes?\. Each one resets your password once\.$/, () => 'códigos de recuperación sin usar. Cada uno restablece tu contraseña una vez.'],
  [/^(\d+) lessons · (\d+) questions( · (\d+)% done)?$/, (m, a, b, c, d) => `${a} lecciones · ${b} preguntas${c ? ` · ${d}% hecho` : ''}`],
  [/^(\d+)% complete$/, (m, a) => `${a}% completado`], [/^Question (\d+) of (\d+)$/, (m, a, b) => `Pregunta ${a} de ${b}`], [/^(\d+) correct so far$/, (m, a) => `${a} correctas hasta ahora`],
  [/^Lesson (\d+) of (\d+)$/, (m, a, b) => `Lección ${a} de ${b}`], [/^Unit (\d+)$/, (m, a) => `Unidad ${a}`], [/^Unit (\d+): (.+)$/, (m, a, b) => `Unidad ${a}: ${b}`],
  [/^Practice all (\d+)$/, (m, a) => `Practicar las ${a}`], [/^(\d+) questions$/, (m, a) => `${a} preguntas`], [/^All (\d+) questions$/, (m, a) => `Las ${a} preguntas`], [/^about (\d+) min$/, (m, a) => `unos ${a} min`],
  [/^Browse (\d+) courses$/, (m, a) => `Ver ${a} cursos`], [/^(\d+) of (\d+) courses$/, (m, a, b) => `${a} de ${b} cursos`], [/^Week (\d+): (.+)$/, (m, a, b) => `Semana ${a}: ${b}`],
  [/^Start lesson 1$/, () => 'Empezar la lección 1'], [/^Continue with lesson (\d+)$/, (m, a) => `Continuar con la lección ${a}`], [/^Retry (\d+) missed$/, (m, a) => `Repetir ${a} falladas`],
  [/^Terms starting with (.+)$/, (m, a) => a === 'a number' ? 'Términos que empiezan con un número' : `Términos que empiezan con ${a}`], [/^(\d+) guided lessons$/, (m, a) => `${a} lecciones guiadas`],
  [/^(\d+) questions with explanations$/, (m, a) => `${a} preguntas con explicaciones`], [/^(\d+) applied tasks?$/, (m, a) => `${a} tareas aplicadas`], [/^(\d+) cards with spaced review$/, (m, a) => `${a} tarjetas con repaso espaciado`],
  [/^(\d+) answered$/, (m, a) => `${a} respondidas`], [/^(\d+) completed$/, (m, a) => `${a} completados`], [/^Exercise (\d+)$/, (m, a) => `Ejercicio ${a}`], [/^Card (\d+) of (\d+)$/, (m, a, b) => `Tarjeta ${a} de ${b}`],
  [/^(\d+) of (\d+)$/, (m, a, b) => `${a} de ${b}`], [/^\+(\d+) min$/, (m, a) => `+${a} min`], [/^Start the (\d+)-question practice test$/, (m, a) => `Empezar el examen de práctica de ${a} preguntas`],
  [/^Continue (.+): Lesson (\d+), (.+)\.$/, (m, a, b, c) => `Continúa ${a}: lección ${b}, ${c}.`], [/^Start (.+)$/, (m, a) => `Empezar ${a}`],
  [/^(.+): study guide$/, (m, a) => `${a}: guía de estudio`], [/^(.+): glossary$/, (m, a) => `${a}: glosario`], [/^(.+): practice on paper$/, (m, a) => `${a}: práctica en papel`]
];
const DICTS = {es:{words:ES, patterns:ES_PATTERNS}};
/* Courses with full Spanish content (draft translations, not yet reviewed by a bilingual educator).
   Add a course here once its overlay file is built. Catalog title and tagline show in Spanish. */
const ES_COURSES = {
  small_biz_money:{title:"Dinero para peque\u00f1os negocios: empieza, fija precios, financia y protege", tagline:"Haz los n\u00fameros antes de abrir y mant\u00e9n tu negocio sano despu\u00e9s."},
  taxes101:{title:"Impuestos 101: entiende, declara y planifica tus impuestos", tagline:"Sabe a d\u00f3nde va tu dinero, reclama lo que te corresponde y declara con confianza."},
  investing_basics:{title:"Inversiones b\u00e1sicas: haz crecer tu dinero a largo plazo", tagline:"Entiende c\u00f3mo funciona invertir, mant\u00e9n los costos bajos y crea un plan que puedas seguir."},
  college_pay:{title:"C\u00f3mo pagar la universidad: ayuda financiera, becas y pr\u00e9stamos inteligentes", tagline:"Planifica el costo, busca primero el dinero gratis y pide prestado solo lo que puedas pagar."},
  credit_debt:{title:"Cr\u00e9dito y deudas: construye cr\u00e9dito, pide prestado con prudencia y sal de deudas", tagline:"Entiende tu cr\u00e9dito, pide prestado en tus t\u00e9rminos y sal de deudas para siempre."},
  financial_literacy:{title:"Educaci\u00f3n financiera: construye, administra y protege tu dinero", tagline:"Entiende tu dinero. Toma decisiones informadas. Construye un futuro financiero m\u00e1s s\u00f3lido."},
  money_basics:{title:"Lo b\u00e1sico del dinero: presupuesto y ahorro", tagline:"Toma el control de cada d\u00f3lar: presupuesta, usa el banco, ahorra y protege tu dinero."},
  entrepreneurship:{title:'Emprendimiento y pequeños negocios', tagline:'De la idea a un pequeño negocio que funciona y deja ganancias.'},
  filmmaking:{title:'Cine y escritura de guion', tagline:'Desarrolla, escribe, filma, edita y comparte tu propio cortometraje.'},
  music:{title:'Producción musical y negocio creativo', tagline:'Escribe, graba, mezcla, lanza y sé dueño de tu música.'},
  publishing:{title:'Escritura, publicación y narración', tagline:'Desarrolla tu libro desde la primera idea hasta la obra publicada.'},
  thinking:{title:'Habilidades de pensamiento', tagline:'Practica patrones, razonamiento, memoria, planificación y solución de problemas.'},
  prompting:{title:'La guía completa de los prompts', tagline:'Pídele a la IA lo que necesitas, para cualquier trabajo, clase o idea.'},
  ai:{title:'IA y productividad digital', tagline:'Usa la IA y las herramientas digitales bien, con seguridad y con responsabilidad.'},
  leadership:{title:'Liderazgo y comunicación', tagline:'Lidérate a ti mismo, comunícate con claridad y forma equipos sólidos.'},
  electrician:{title:'Formación de electricista: seguridad, teoría, código y preparación para la licencia', tagline:'Aprende el oficio eléctrico correctamente: seguridad, teoría, el NEC, práctica real y preparación para la licencia de tu estado.'},
  carpentry:{title:'Carpintería y construcción: herramientas, estructuras, acabados y preparación profesional', tagline:'Aprende el oficio de carpintero: herramientas y seguridad, matemáticas de construcción, cimientos, estructuras de pisos, paredes y techos, escaleras, envolvente, acabados y remodelación, y planifica tu camino hacia un programa de aprendizaje, credenciales o tu propio negocio.'},
  jobsite_safety:{title:'Seguridad en la obra: preparación para OSHA 10 y 30 de construcción', tagline:'Aprende a reconocer y controlar los peligros que lesionan a los trabajadores de la construcción: caídas, golpes, atrapamientos, electricidad, peligros para la salud, herramientas, incendios y emergencias, y cómo liderar la seguridad como supervisor.'},
  hvac:{title:'Formación en climatización: calefacción, aire acondicionado, refrigeración y preparación para EPA 608', tagline:'Aprende calefacción y aire acondicionado correctamente: seguridad, el ciclo de refrigeración, las reglas de la EPA 608, controles eléctricos, calderas y bombas de calor, flujo de aire, instalación y trabajo de servicio.'},
  plumbing:{title:'Formación de plomería: seguridad, sistemas, código y preparación para la licencia', tagline:'Aprende el oficio de plomería correctamente: seguridad, suministro de agua, drenaje y ventilación, aparatos y gas, trabajo de servicio y cómo prepararte para la licencia de tu estado.'},
  management:{title:'Acelerador de gestión avanzada', tagline:'Dirige todo el negocio: finanzas, operaciones, personas, cambio y coaching para gerentes con experiencia.'},
  civil_service:{title:'Preparación para exámenes de servicio civil: empleos federales, estatales y locales', tagline:'Prepárate para los exámenes de empleos de gobierno en todos los niveles y conoce las licencias que piden.'},
  medterm:{title:'Terminología médica y el cuerpo humano', tagline:'Lee, forma y pronuncia palabras médicas, y conoce los sistemas del cuerpo que describen.'},
  cna:{title:'Asistente de enfermería (CNA): examen y carrera', tagline:'Prepárate para el examen estatal de asistente de enfermería y para tu primer trabajo en salud.'},
  citizenship:{title:'Preparación para la ciudadanía y la residencia permanente de EE. UU.: civismo, inglés, el N-400 y la tarjeta verde', tagline:'Prepárate para hacerte ciudadano de EE. UU.: revisa si cumples los requisitos, entiende el formulario N-400 y las vías a la tarjeta verde, aprende el civismo y el inglés del examen de naturalización, ensaya la entrevista y planifica el día del juramento.'},
  ministry:{title:'Ministerio y predicación: fundamentos para el servicio pastoral', tagline:'Prepárate para el ministerio correctamente: discernir tu llamado, leer bien las Escrituras, preparar y predicar sermones, cuidar a las personas en crisis, dirigir la adoración y la iglesia, y servir con integridad.'},
  mental_wellness:{title:'Salud mental y bienestar', tagline:'Comprende la salud mental, afronta los días difíciles y encuentra ayuda (en inglés).'},
  substance_recovery:{title:'Uso de sustancias, adicción y recuperación', tagline:'Señales, sobredosis, tratamiento y cómo ayudar (en inglés).'},
  autism:{title:'Comprender y vivir con autismo', tagline:'Qué es el autismo, lo que la mayoría no sabe y cómo apoyar a las personas autistas en cada etapa.'},
  black_history:{title:'Historia negra: Antes de Adán, más allá de las cadenas', tagline:'La historia de los pueblos africanos y de la diáspora, desde los orígenes humanos hasta hoy.'},
};
const uiLang = () => (LANGS.some(l => l[0] === S.lang) ? S.lang : ((navigator.language || 'en').toLowerCase().startsWith('es') ? 'es' : 'en'));
/* Where course content lives: these stay in English (marked lang="en") until the courses are translated. */
const CONTENT_SEL = 'article.reading p, article.reading li, article.reading .objective, article.reading h1, article.reading h3, .qtext, .opts, .fb p, .card h3, .card p, .gloss, .pset, .pkey, .steps-sol ol, .lessons a, .lessons small, .chead h1, .chead p, .chead ul, .guide h3, .guide ul, details summary + p, .psgtext';
function withLang(c, d){
  if (uiLang() !== 'es' || !ES_COURSES[c.id]) return d;
  return fetch('courses/' + c.id + '.es.json').then(r => r.ok ? r.json() : null).then(o => o ? mergeEs(d, o) : d, () => d);
}
function mergeEs(d, o){
  const put = (t, s, keys) => keys.forEach(k => { if (s && s[k] != null && String(s[k]).trim() && t[k] != null) t[k] = s[k]; });
  const cov = d.translationCoverage?.es;
  if (!Array.isArray(o.units) || (o.units.length !== d.units.length && !(cov && o.units.length === cov.units && o.units.flatMap(u=>u.lessons).length===cov.lessons && o.bank?.length === cov.bank && cov.units < d.units.length))) return d;
  d.units.forEach((u, i) => { const ou = o.units[i]; if (!ou || ou.lessons.length !== u.lessons.length) return; put(u, ou, ['title', 'summary']); if (u.aids && ou.aids && ou.aids.table && ou.aids.table.rows.length === u.aids.table.rows.length) u.aids = ou.aids;
    u.lessons.forEach((l, k) => { const ol = ou.lessons[k]; put(l, ol, ['title', 'objective', 'content', 'example', 'apply', 'deeper', 'legal']);
      ['quiz', 'practice', 'terms'].forEach(key => (l[key] || []).forEach((x, j) => { const y = (ol[key] || [])[j]; if (!y) return;
        if (key === 'quiz') { if (y.choices && y.choices.length === x.choices.length) Object.assign(x, {q:y.q, choices:y.choices, explanation:y.explanation}); }
        else Object.assign(x, key === 'practice' ? {task:y.task, answer:y.answer} : {t:y.t, d:y.d}); }));
      l.lang = 'es'; }); });
  d.questions.forEach((q, i) => { const y = (o.bank || [])[i]; if (y && y.choices.length === q.choices.length) Object.assign(q, {q:y.q, choices:y.choices, explanation:y.explanation, lang:'es'}); });
  put(d, o, ['tagline', 'description', 'reviewStatus']); if (Array.isArray(o.objectives) && o.objectives.length) d.objectives = o.objectives;
  if (d.finalTest && o.finalNote && !cov) d.finalTest = {...d.finalTest, note:o.finalNote};
  if (o.cats) Object.keys(o.cats).forEach(k => { if (!ES[k] && o.cats[k]) ES[k] = o.cats[k]; });
  d.lang = 'es'; return d;
}
if (uiLang() === 'es') courses.forEach(c => { const e = ES_COURSES[c.id]; if (e) Object.assign(c, {title:e.title, tagline:e.tagline, lang:'es'}); });
const esCourse = c => !!(c && ES_COURSES[c.id] && uiLang() === 'es');
const routeCourse = () => { const r = courseRoute(decodeURIComponent(location.hash.slice(1))); return r ? bySlug(r) : null; };
function trText(s, d){
  const t = s.trim(); if (!t) return null;
  if (Object.prototype.hasOwnProperty.call(d.words, t)) return s.replace(t, d.words[t]);
  for (const [re, fn] of d.patterns) { const m = t.match(re); if (m) return s.replace(t, fn(...m)); }
  return null;
}
function translateTree(root){
  const lang = uiLang(), d = DICTS[lang];
  document.documentElement.lang = lang;
  if (!d || !root) return;
  const rc = routeCourse(), match = location.hash.match(/^#lesson-(.+)-(\d+)$/);
  const activeQuestion = typeof P !== 'undefined' && P && !P.done && P.list && P.list[P.i] ? byId(P.list[P.i].c)?.questions?.[P.list[P.i].qi] : null;
  const here = match && rc?.full ? (rc.lessons[+match[2]]?.lang || 'en') : /^#practice-/.test(location.hash) && activeQuestion ? (activeQuestion.lang || 'en') : esCourse(rc) && rc.full ? 'es' : 'en';
  root.querySelectorAll(CONTENT_SEL).forEach(el => { const card = el.closest('.card'), a = card && card.querySelector('a[href^="#course-"]');
    const lg = card ? (a && esCourse(bySlug(a.getAttribute('href').slice(8))) ? 'es' : 'en') : here; el.setAttribute('lang', lg); el.setAttribute('data-ct', ''); });
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n; const todo = [];
  while ((n = w.nextNode())) { const p = n.parentElement; if (!p || p.closest('script,style,textarea,[lang="en"],[data-ct]')) continue; const r = trText(n.nodeValue, d); if (r !== null && r !== n.nodeValue) todo.push([n, r]); }
  todo.forEach(([node, r]) => node.nodeValue = r);
  root.querySelectorAll('[placeholder],[aria-label],[title]').forEach(el => ['placeholder', 'aria-label', 'title'].forEach(a => { const v = el.getAttribute(a); if (!v) return; const r = trText(v, d); if (r !== null) el.setAttribute(a, r); }));
}
let i18nBusy = false;
function i18nAfterRender(){
  i18nBusy = true;
  try {
    translateTree(document.body);
    if (uiLang() === 'es') {
      const main = $('#main');
      const rc = routeCourse();
      if (main && !document.getElementById('esnote') && esCourse(rc) && rc.full) main.insertAdjacentHTML('afterbegin', `<p class="note small" id="esnote" lang="es">Traducción al español (borrador): ${rc.translationCoverage?.es ? 'Las primeras '+rc.translationCoverage.es.lessons+' lecciones están traducidas; las nuevas lecciones y preguntas siguen en inglés.' : 'Este curso está en español.'} La traducción aún no ha sido revisada por un educador bilingüe. Si algo no se entiende, usa «Reportar un problema» y elige «Traducción (redacción en español)». <button class="link" data-act="toggleLang" lang="en">Read in English</button></p>`);
      else if (main && !document.getElementById('esnote') && !/^#(practice-|lesson-|glossary-|printset-|guide-)/.test(location.hash)) main.insertAdjacentHTML('afterbegin', `<p class="note small" id="esnote" lang="es">${Object.keys(ES_COURSES).length ? 'Interfaz en español (beta). Los cursos originales marcados en español tienen contenido traducido; las ampliaciones y los demás cursos pueden seguir en inglés.' : ES['Spanish interface (beta). Lessons and questions are in English for now; Spanish course content is on the way.']}</p>`);
      if (!document.getElementById('langlink')) document.querySelector('.foot').insertAdjacentHTML('beforeend', ' · <button class="link" id="langlink" data-act="toggleLang" lang="en">English</button>');
      document.title = document.title.replace(/· McLearn Media Learning Headquarters$/, '· McLearn Media Centro de Aprendizaje');
    }
    else if (!document.getElementById('langlink')) document.querySelector('.foot').insertAdjacentHTML('beforeend', ' · <button class="link" id="langlink" data-act="toggleLang" lang="es">Español</button>');
  } finally { i18nBusy = false; }
}
/* Toasts and dialogs appear after a screen is drawn: translate them as they arrive. */
if (window.MutationObserver) new MutationObserver(ms => { if (i18nBusy || uiLang() === 'en') return; i18nBusy = true;
  try { ms.forEach(m => m.addedNodes.forEach(nd => { if (nd.nodeType === 1 && (nd.classList.contains('toast') || nd.classList.contains('modal'))) translateTree(nd); })); } finally { i18nBusy = false; } })
  .observe(document.body, {childList:true});
A.toggleLang = () => { S.lang = uiLang() === 'es' ? 'en' : 'es'; save(); location.reload(); };
A.setLang = t => { S.lang = t.value; save(); location.reload(); };
const langSetting = () => `<div class="form" style="margin-bottom:10px"><div><label for="uilang">Language</label><select id="uilang" data-act="setLang" lang="">${LANGS.map(([v, t]) => `<option value="${v}" lang="${v}" ${uiLang() === v ? 'selected' : ''}>${t}</option>`).join('')}</select></div></div>`;
