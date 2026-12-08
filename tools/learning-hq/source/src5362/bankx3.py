# Added 2026-12-08 (bank growth to 1,000): listening items and scenario items in the Praxis English to Speakers of
# Other Languages (5362) categories. Original McLearn Media items, not ETS questions.
L = "Foundations of Linguistics"
G = "Foundations of Language Learning"
P = "Planning and Implementing Instruction"
A = "Assessment and Evaluation"
C = "Culture"
PR = "Professionalism and Advocacy"

LISTEN = [
(L, "Student: I like the yellow jello. Teacher: You like the yellow... Student: No, the jello, not yellow. The dessert!",
 "Listen to the student talk about a dessert. Which sounds is the student working to separate?",
 ["/j/ as in 'yellow' and /dʒ/ as in 'jello'", "/p/ and /b/", "/θ/ and /ð/", "/æ/ and /ɛ/"], 0,
 "Some learners merge the glide /j/ and the affricate /dʒ/."),
(L, "Student: Please, I want a hot dog with a ketchup. Teacher: With ketchup.",
 "Listen to the student order food. What does the teacher's response model?",
 ["Omitting the article before a noncount noun", "Adding a plural", "Changing the verb tense", "Changing word stress"], 0,
 "'Ketchup' is noncount here, so no 'a' is used."),
(L, "Student: My father is doctor and my mother is teacher.",
 "Listen to the student describe her parents. Which feature is missing?",
 ["The indefinite article before singular count nouns for jobs", "Plural -s", "Past tense", "The verb 'to be'"], 0,
 "English uses 'a doctor', 'a teacher'; many languages omit articles here."),
(L, "Teacher: Let's say these words: 'photograph', 'photography', 'photographic'. Notice how the stressed syllable moves.",
 "Listen to the teacher's word list. What feature is the teacher highlighting?",
 ["Stress shifts in related words with different suffixes", "Silent letters", "Plural endings", "Rhyming patterns"], 0,
 "PHO-to-graph, pho-TOG-ra-phy, pho-to-GRAPH-ic."),
(G, "Teacher: How was your weekend? Student: Was good! I visited my aunt. We cooked together and watched movie.",
 "Listen to the student talk about a weekend. Which statement best describes the speech?",
 ["Fluent and meaningful with minor errors such as a dropped subject and article", "Preproduction", "No meaningful content", "A language disorder"], 0,
 "The message is clear; small grammatical errors remain."),
(G, "Student: When the teacher talks fast I lose everything. When she writes the key words on the board, I can follow.",
 "Listen to the student. Which support is the student describing?",
 ["Visual reinforcement of key vocabulary", "Faster speech", "Grammar drills", "Translation of every word"], 0,
 "Written key words make spoken input more comprehensible."),
(G, "Student: I don't want to speak in class. When I make mistakes everybody laughs.",
 "Listen to the student. Which concept best explains the student's reluctance?",
 ["A high affective filter caused by anxiety", "Fossilization", "Language transfer", "Overgeneralization"], 0,
 "Anxiety raises the affective filter and reduces participation."),
(P, "Teacher: Before we start the lab, let's look at the tools. This is a beaker. Hold up your beaker. This is a funnel. Hold up your funnel.",
 "Listen to the teacher before a lab. Which strategy is being used?",
 ["Pre-teaching vocabulary with real objects and actions", "Testing vocabulary first", "Assigning a reading", "Lecturing without visuals"], 0,
 "Realia plus action make new words memorable."),
(P, "Teacher: Today you'll interview a partner about their favorite holiday. Use the question cards. Then tell the class one thing you learned.",
 "Listen to the teacher's directions. What makes this an effective speaking task?",
 ["A real purpose, structured supports and a chance to report", "It requires no speaking", "It tests spelling", "It is graded only on accuracy"], 0,
 "Purposeful interaction with supports builds speaking."),
(P, "Teacher: Let's read this paragraph together. Now, with your group, write a one-sentence summary using the word 'because'.",
 "Listen to the teacher. What is the lesson's language focus?",
 ["Summarizing with a cause-and-effect connector", "Spelling", "Pronunciation", "Handwriting"], 0,
 "The task targets summarizing with 'because'."),
(A, "Teacher: Describe the water cycle. Student: Water... go up, sky, cloud. Then rain come down. Then again.",
 "Listen to the student's explanation. What can the teacher conclude?",
 ["The student understands the cycle but needs academic vocabulary and grammar support", "The student does not understand the cycle", "The student is fully proficient", "The student needs special education"], 0,
 "Content understanding is present; language is developing."),
(A, "Student reads: 'She was happy.' Student says: 'She was hoppy.'",
 "Listen to the student read aloud. What does the error most likely show?",
 ["A vowel pronunciation difference that may not affect comprehension", "A comprehension failure", "A skipped word", "A grammar error"], 0,
 "Check comprehension before treating accent features as decoding errors."),
(C, "Student: In my country, students stand when the teacher enters. Here nobody stands. Teacher: Classroom customs differ. Here, a greeting is enough.",
 "Listen to the exchange. What is the teacher doing?",
 ["Explaining new cultural expectations respectfully", "Criticizing the student's culture", "Ignoring the question", "Telling the student to stand"], 0,
 "Explicitly explaining norms supports acculturation."),
(PR, "Teacher 1: She's been in the US for two years and still isn't fluent; maybe she has a disability. ESL teacher: Academic language often takes five years or more. Let's look at her progress data and first-language history first.",
 "Listen to two teachers discuss a student's progress. What is the ESL teacher doing?",
 ["Preventing a premature disability referral by citing language development research", "Agreeing to refer immediately", "Refusing to discuss the student", "Recommending retention"], 0,
 "Language acquisition timelines must be considered before referral."),
]

CAT = L
Q = [
("Which word begins with a voiceless stop?", ["top", "dog", "bag", "go"], 0, "/t/ is a voiceless stop."),
("Which word ends with a voiced fricative?", ["buzz", "bus", "bush", "bath"], 0, "/z/ is a voiced fricative."),
("The plural ending in 'buses' is pronounced", ["/ɪz/", "/s/", "/z/", "/es/"], 0, "After sibilants, -es is /ɪz/."),
("The past tense ending in 'played' is pronounced", ["/d/", "/t/", "/ɪd/", "/ed/"], 0, "After a voiced vowel sound, -ed is /d/."),
("Which word has an affix that changes a verb into a noun?", ["development", "redo", "walked", "faster"], 0, "-ment forms nouns from verbs."),
("Which sentence contains an adverb clause?", ["We left early because it was raining.", "We left early.", "The rain was heavy.", "Raining hard."], 0, "'Because it was raining' modifies the verb."),
("Which word is an example of a clipping?", ["phone (from telephone)", "brunch", "NASA", "laptop"], 0, "Clipping shortens a longer word."),
("Which word is a blend?", ["smog", "phone", "ad", "UNICEF"], 0, "smoke + fog = smog."),
("Which word is an acronym pronounced as a word?", ["NASA", "FBI", "TV", "USA"], 0, "Acronyms like NASA are said as words; initialisms are spelled out."),
("Which word has two syllables?", ["table", "cat", "beautiful", "elephant"], 0, "ta-ble."),
("Which word contains an r-controlled vowel?", ["car", "cat", "cap", "can"], 0, "'ar' changes the vowel sound."),
("The sentence 'Colorless green ideas sleep furiously' shows that a sentence can be", ["grammatical but meaningless", "meaningful but ungrammatical", "neither", "a question"], 0, "Chomsky's example separates syntax from semantics."),
("Which is an example of a speech act?", ["Making a promise by saying 'I promise'", "Spelling a word", "Pronouncing a vowel", "Counting syllables"], 0, "Speech acts perform actions through language."),
]

CAT2 = G
Q2 = [
("Which statement about first-language literacy is best supported?", ["Strong first-language literacy helps students learn to read in English", "It slows English reading", "It has no effect", "Students should stop reading in their first language"], 0, "Literacy skills transfer."),
("Which describes 'interlanguage pragmatics'?", ["How learners develop the ability to use language appropriately in context", "Phonics", "Spelling", "Handwriting"], 0, "Pragmatic competence develops over time."),
("Which describes integrative motivation?", ["Wanting to connect with speakers and the culture of a language", "Wanting a job only", "Wanting a grade", "No motivation"], 0, "Gardner's integrative motivation."),
("Which factor is part of the 'acculturation model' (Schumann)?", ["Social and psychological distance from the target-language group", "IQ", "Height", "Handedness"], 0, "Greater distance can slow acquisition."),
("A learner pauses often and restarts sentences while speaking. This most likely reflects", ["planning and monitoring speech in a developing language", "a hearing problem", "a learning disability", "fossilization"], 0, "Disfluency is normal during development."),
("Which describes 'the monitor' in Krashen's theory?", ["Conscious knowledge used to edit output when time allows", "A classroom helper", "A test", "A pronunciation tool"], 0, "The monitor edits using learned rules."),
("Which practice best supports learners' noticing of grammar?", ["Highlighting target forms in meaningful texts", "Ignoring grammar", "Only free conversation", "Only drills"], 0, "Input enhancement supports noticing."),
("Which statement about older English learners is accurate?", ["They can use cognitive skills and prior knowledge to learn academic English efficiently", "They cannot learn English", "They need only conversation", "They learn exactly like toddlers"], 0, "Older learners bring strengths."),
("Which describes a 'false beginner'?", ["A learner with some prior exposure who appears to be a beginner", "A native speaker", "A gifted learner", "A learner with no exposure"], 0, "False beginners progress quickly once activated."),
("Which practice best supports language development for students with interrupted schooling?", ["Building literacy and background knowledge alongside English", "Grade-level texts with no support", "Only grammar", "Waiting a year"], 0, "SLIFE need foundations plus language."),
("Which describes receptive skills?", ["Listening and reading", "Speaking and writing", "Spelling and grammar", "Pronunciation only"], 0, "Receptive skills take in language."),
("Which describes productive skills?", ["Speaking and writing", "Listening and reading", "Watching", "Memorizing"], 0, "Productive skills produce language."),
("Which typically develops first in second language learners?", ["Receptive skills", "Academic writing", "Formal speeches", "Literary analysis"], 0, "Comprehension usually precedes production."),
("Which classroom practice best lowers anxiety for new English learners?", ["Allowing nonverbal responses at first and pairing with supportive peers", "Requiring oral answers immediately", "Correcting errors publicly", "Timed speaking tests"], 0, "Low-pressure participation lowers anxiety."),
("Which describes 'language attrition'?", ["The loss of language skills over time from lack of use", "Learning a new language", "Code-switching", "Overgeneralization"], 0, "Unused languages can weaken."),
]

CAT3 = P
Q3 = [
("Which is the best first step when planning a unit for English learners?", ["Identify content and language demands of the unit's tasks and texts", "Choose a test", "Pick a video", "Assign homework"], 0, "Analyzing demands guides supports."),
("Which activity best builds speaking for advanced English learners?", ["Structured debates with evidence and academic language", "Choral repetition of words", "Copying dialogues", "Silent reading"], 0, "Debate pushes complex academic speech."),
("Which practice best supports reading for beginning English learners?", ["Picture-supported texts and shared reading", "Grade-level novels alone", "No reading", "Long chapter books"], 0, "Supported texts build early reading."),
("Which practice best supports English learners in social studies?", ["Timelines, maps and visuals with key vocabulary", "Long lectures", "Textbook reading only", "No supports"], 0, "Visual organizers support content."),
("Which describes a 'cloze' activity?", ["Filling in missing words in a text", "Answering true/false", "Drawing a picture", "Writing an essay"], 0, "Cloze builds vocabulary and grammar awareness."),
("Which describes a 'dictogloss'?", ["Students listen to a short text, take notes and reconstruct it together", "A dictionary game", "A spelling test", "A reading log"], 0, "Dictogloss integrates listening, writing and grammar."),
("Which practice best supports ELs in following multi-step directions?", ["Giving directions in writing and orally, step by step, with a model", "Saying them once quickly", "Only writing them", "Skipping directions"], 0, "Multimodal, stepwise directions help."),
("Which practice best builds background knowledge before a text about rainforests?", ["A short video and discussion of images", "A vocabulary test", "Reading the text cold", "Skipping prereading"], 0, "Background builds comprehension."),
("Which practice best helps ELs with idioms?", ["Teaching common idioms explicitly with meanings and contexts", "Avoiding idioms entirely", "Using idioms with no explanation", "Testing idioms only"], 0, "Explicit teaching demystifies idioms."),
("Which describes 'language experience' writing?", ["Students dictate an experience that becomes a class text", "Students copy textbooks", "Students write alone silently", "Students translate"], 0, "Their own words become reading material."),
("Which practice best supports ELs in mathematics discussions?", ["Providing math talk frames such as 'I agree because...'", "Requiring answers only", "No discussion", "Speed drills"], 0, "Frames support reasoning talk."),
("Which practice best supports ELs' use of technology for learning?", ["Teaching how to use tools such as audio and translation features effectively", "Banning technology", "Using technology without guidance", "Only games"], 0, "Guidance makes tools useful."),
("Which practice best develops ELs' writing fluency?", ["Daily low-stakes writing such as journals", "Only graded essays", "No writing", "Copying"], 0, "Frequent, low-stakes writing builds fluency."),
("Which describes 'reciprocal teaching'?", ["Students take turns predicting, questioning, clarifying and summarizing", "Teachers lecture", "Students read alone", "Students take tests"], 0, "Palincsar and Brown's strategy."),
("Which practice best supports ELs with long texts?", ["Providing a guide with questions for each section", "Assigning the whole text with no support", "Reading aloud only", "Skipping it"], 0, "Guides chunk the reading."),
("Which practice best supports ELs in science vocabulary?", ["Word walls with diagrams and student-friendly definitions", "Lists to memorize", "No vocabulary instruction", "Dictionary copying"], 0, "Visual, accessible definitions help."),
("Which practice best supports ELs during whole-class discussion?", ["Structured turn-taking and sentence starters", "Cold calling without support", "Letting the fastest speakers dominate", "No discussion"], 0, "Structure ensures participation."),
("Which practice best supports ELs' listening in lectures?", ["Guided notes with key terms", "No notes", "Long unstructured lectures", "Speaking faster"], 0, "Guided notes focus listening."),
]

CAT4 = A
Q4 = [
("Which practice best gauges ELs' understanding during a lesson?", ["Quick checks such as whiteboard responses or gestures", "Waiting for the test", "Asking 'Do you understand?' only", "No checks"], 0, "Active checks reveal understanding."),
("Which describes a holistic rubric?", ["One overall score for the whole performance", "Separate criteria scores", "A checklist", "A test key"], 0, "Holistic rubrics give one score."),
("Which accommodation is appropriate on a reading test for ELs?", ["Extended time", "Reading the passages aloud when reading is the skill tested", "Giving answers", "Removing questions"], 0, "Extended time does not change the construct."),
("Which data best show ELs' progress toward exit criteria?", ["Annual ELP test results and classroom evidence", "Attendance", "Behavior logs", "Lunch participation"], 0, "Exit uses proficiency and academic evidence."),
("Which practice best avoids bias in oral assessment?", ["Rating against clear criteria rather than accent", "Lower scores for accents", "Rating personality", "No criteria"], 0, "Accent alone should not lower scores."),
("Which assessment best checks vocabulary depth?", ["Asking students to use words in new sentences and explain meanings", "Matching words to definitions only", "Spelling tests", "Copying"], 0, "Depth shows in use."),
("Which describes 'dynamic assessment' for ELs?", ["Assessing how a student responds to teaching during the assessment", "A single timed test", "A standardized test only", "A behavior checklist"], 0, "It reveals learning potential."),
("Which data should a team review before referring an EL for special education?", ["Language proficiency, schooling history, interventions and progress", "Only English test scores", "Only teacher opinion", "Only behavior"], 0, "A full picture prevents misidentification."),
("Which describes 'reliability' in assessment?", ["Consistency of scores", "Accuracy of interpretation", "Test length", "Test difficulty"], 0, "Reliability is consistency."),
("Which describes 'validity' in assessment?", ["Whether score interpretations are supported for the intended use", "Consistency only", "Test length", "Speed"], 0, "Validity concerns meaning and use."),
]

CAT5 = C
Q5 = [
("Which practice best supports students who observe religious holidays not on the school calendar?", ["Allowing excused absences and make-up work", "Penalizing absences", "Ignoring the holiday", "Requiring attendance"], 0, "Respecting observance supports inclusion."),
("Which describes 'deep culture'?", ["Values, beliefs and norms such as views of time and authority", "Food and holidays", "Clothing", "Music only"], 0, "Deep culture shapes behavior."),
("Which practice best avoids stereotyping students?", ["Learning about each student individually", "Assuming all students from one country are the same", "Using generalizations", "Ignoring differences"], 0, "Individual knowledge avoids stereotypes."),
("Which practice best supports students' identity?", ["Inviting students to share their languages and experiences", "Requiring English names", "Ignoring backgrounds", "Discouraging home languages"], 0, "Affirming identity supports learning."),
("Which describes 'monochronic' time orientation?", ["Valuing schedules, punctuality and one task at a time", "Valuing flexible time and relationships over schedules", "Having no sense of time", "Working only at night"], 0, "Cultures vary in time orientation."),
("Which practice best supports families new to US schools?", ["Explaining school routines, grading and expectations in accessible ways", "Assuming they know the system", "No orientation", "English-only handbooks"], 0, "Orientation helps families participate."),
("Which practice best addresses cultural conflict in the classroom?", ["Facilitating respectful dialogue and teaching about differences", "Ignoring it", "Punishing both students", "Separating students"], 0, "Dialogue builds understanding."),
]

CAT6 = PR
Q6 = [
("Which action best supports ELs' access to advanced courses?", ["Reviewing placement criteria for language bias and providing supports", "Requiring English fluency first", "Excluding ELs", "Using only test scores"], 0, "Fair placement provides access."),
("Which describes Title VI of the Civil Rights Act of 1964 in relation to ELs?", ["It prohibits national origin discrimination, which includes failing to address language barriers", "It funds sports", "It requires English-only instruction", "It addresses only employment"], 0, "Title VI underlies EL rights."),
("Which professional action best supports new ESL teachers?", ["Mentoring and collaborative planning with experienced colleagues", "Isolation", "Evaluation only", "No support"], 0, "Mentoring builds skills."),
("Which action best ensures parents can participate in conferences?", ["Providing a qualified interpreter", "Using the child as interpreter", "English only", "Skipping the conference"], 0, "Qualified interpreters ensure participation."),
("Which practice best supports policy advocacy for ELs?", ["Sharing data and student stories with decision makers", "Complaining privately", "Avoiding meetings", "Waiting for change"], 0, "Data and stories persuade."),
("Which describes a professional learning community focused on ELs?", ["Teachers meet to analyze EL data and plan instruction together", "Teachers socialize", "Teachers grade together only", "Administrators lecture"], 0, "PLCs focus on student learning."),
("Which action best supports ELs in extracurricular activities?", ["Outreach in families' languages and removing barriers such as fees or transportation", "No outreach", "English-only flyers", "Requiring fluency"], 0, "Access includes activities."),
]
