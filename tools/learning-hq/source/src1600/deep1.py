"""Expert depth for Digital SAT units 1-3 (how the test works, Information and Ideas, Craft and Structure).
Keys must match lesson titles exactly. Independent prep, not affiliated with or endorsed by the College Board.
Edit freely; merge.py checks every key, exercise and link when you rebuild."""

DEEP = {

"The digital SAT: modules, adaptivity and scores": {
"deeper": """This course is independent preparation. It is not affiliated with or endorsed by the College Board. Confirm current dates, fees and policies on the College Board's SAT Suite site.

How the adaptive design really works. The College Board describes the SAT as a multistage adaptive test (MST). Each section has two stages. Module 1 is a broad mix of easy, medium and hard questions. Your performance on module 1 routes you to a module 2 that is, on average, either harder or easier. The adaptation happens once per section, not question by question. That design keeps the test short (98 scored and pretest questions in about 2 hours 14 minutes) while measuring as precisely as the longer paper test.

How scores are calculated. The College Board scores the test with item response theory (IRT). Each question has statistical properties (difficulty, how well it distinguishes between students and the chance of guessing correctly). Your score is estimated from which questions you answered correctly, not just how many. Practical consequences:
- Two students with the same number correct can receive different scores.
- Students routed to the harder module 2 can reach the top of the scale; students on the easier module 2 face a lower ceiling.
- Each module includes two unscored pretest questions you can't identify, so treat every question as scored.
- There's no penalty for wrong answers: answer every question.

Score meaning. Each section is 200-800; total 400-1600. The College Board reports percentiles (the nationally representative sample percentile and the SAT user percentile) and benchmarks: the SAT College and Career Readiness Benchmarks (480 Reading and Writing, 530 Math) indicate a 75 percent likelihood of earning at least a C in a first-semester, credit-bearing college course in a related subject. Your score report also shows performance by content domain, which is valuable diagnostic information.

Strategic implications:
1. Module 1 accuracy matters most: careless errors there can cost access to the harder module.
2. Because both modules contain hard questions, getting stuck on one hard question can cost several easier ones; use flag-and-return.
3. Practice in Bluebook, the official app, because tools (annotation, flagging, answer eliminator, Desmos, reference sheet, countdown timer) are part of the test experience.
4. Use the PSAT/NMSQT or PSAT 10 scores (same scale design, 320-1520) as early diagnostics.""",
"practice": [
{"task": """Explain to a friend why two students who each got 40 Math questions right might receive different scores.""",
"answer": """The SAT uses item response theory: scores depend on which questions were answered correctly and their statistical properties (difficulty and discrimination), and on which module 2 the student took. A student routed to the harder module 2 who answers 40 correctly typically earns a higher score than a student who answers 40 correctly on the easier path. Also, pretest questions don't count."""},
{"task": """A student's practice scores: R&W 590, Math 540. Compare them with the College Board benchmarks and explain what they mean.""",
"answer": """Benchmarks are 480 R&W and 530 Math. The student meets both, indicating about a 75 percent chance of at least a C in related first-semester college courses. Math is just above the benchmark, so it is the larger growth area if the student's college targets are higher."""},
{"task": """Why does flag-and-return matter more on a multistage adaptive test?""",
"answer": """Each module has a fixed time and mixes difficulty levels, so time spent stuck on one hard question can cost several easier questions later in the module. Missing easy questions in module 1 can also route a student to the easier module 2, lowering the score ceiling. Flagging a hard question and returning protects both accuracy and routing."""}
],
"sources": [
["College Board: How SAT scores are calculated", "https://satsuite.collegeboard.org/sat/scores/understanding-scores/how-scores-are-calculated"],
["College Board: SAT Suite of Assessments", "https://satsuite.collegeboard.org/"],
["College Board: Bluebook testing app", "https://bluebook.collegeboard.org/"],
["College Board Research: SAT College and Career Readiness Benchmarks", "https://research.collegeboard.org/"]
]
},

"Bluebook, Desmos and question strategy": {
"deeper": """Bluebook is the College Board's testing app for the digital SAT. Knowing its tools well is free points.

Bluebook tools:
- Countdown timer (can be hidden; it reappears with five minutes left in a module).
- Flag for review ("Mark for Review") and a question navigator showing answered, unanswered and flagged questions.
- Answer eliminator (cross out choices).
- Annotation and highlighting tool (Reading and Writing).
- Built-in Desmos graphing calculator (Math), with a reference sheet of formulas.
- Full-length practice tests that score immediately and connect to the College Board's practice platform for review.
- If your device loses power or connection, Bluebook saves your work; you can resume when restored (tell the proctor).

Desmos power moves for SAT Math (the Desmos calculator is available for all Math questions):
- Solve equations by graphing each side: type y = left side and y = right side, then click the intersection.
- Solve systems: graph both equations; click the intersection.
- Find zeros, the vertex and maxima or minima of quadratics: click the graph's labeled points.
- Use sliders to find parameter values: "For what value of k does the system have no solution?" Graph with a slider for k and watch when lines become parallel.
- Regression: enter a table and type y1 ~ mx1 + b to fit a line, or y1 ~ a b^x1 for exponential models.
- Check algebraic equivalence by graphing two expressions to see whether they overlap.
- Compute statistics: mean([list]), median([list]), stdev([list]).
Algebra is still often faster for simple questions; Desmos shines for systems, quadratics, nonlinear equations and checking.

Question strategy:
- Reading and Writing: read the question first (the specific task), then the passage. Predict an answer before looking at choices. Use evidence from the passage.
- Math: identify what's asked, decide the fastest method (algebra, Desmos, backsolving or picking numbers) and check that the answer answers the question.
- Student-produced responses (Math): you can enter fractions or decimals; negative answers are allowed; if the answer is a long decimal, enter as many digits as fit (or a fraction); no symbols like % or $. Check College Board's current entry directions.

Practice in Bluebook. Take official practice tests in the app under timed conditions, then review explanations; use the College Board's free question bank for targeted practice.""",
"practice": [
{"task": """Use Desmos reasoning: how would you solve x^2 - 5x + 3 = 2x - 7 quickly?""",
"answer": """Graph y = x^2 - 5x + 3 and y = 2x - 7, and click the intersection points: x = 2 and x = 5. (Algebra check: x^2 - 7x + 10 = 0, (x - 2)(x - 5) = 0.)"""},
{"task": """A student-produced response asks for the value of a fraction that equals 2/3. How should you enter it?""",
"answer": """Enter 2/3 (fraction) or the decimal .6666 or .6667 (filling the available spaces). Don't enter 0.67 if the entry allows more digits; check the official directions for the accepted forms."""},
{"task": """Name three Bluebook tools and explain how each saves points.""",
"answer": """(1) Mark for Review: lets you skip a hard question and return, protecting time for easier questions. (2) Answer eliminator: crosses out wrong choices to reduce confusion when returning. (3) Desmos: solves systems, quadratics and regression quickly and checks algebra."""}
],
"sources": [
["College Board: Bluebook testing app", "https://bluebook.collegeboard.org/"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"],
["College Board: SAT Suite Question Bank (free)", "https://satsuitequestionbank.collegeboard.org/"],
["Desmos: Learn Desmos (help center)", "https://help.desmos.com/"]
]
},

"A study plan for the digital SAT": {
"deeper": """The digital SAT rewards targeted, spaced practice with official materials. Here's how to build a plan grounded in learning science.

Step 1: Diagnose. Take a full official practice test in Bluebook. Record section scores and domain-level performance. Analyze every miss: content gap, misread, careless or timing.

Step 2: Set a goal. Look up the middle-50 percent ranges for target colleges (on college websites, Common Data Sets or BigFuture). A goal at or above the 75th percentile of a target school's range makes the score an asset. Note scholarship cutoffs.

Step 3: Schedule. A typical plan: 8 to 12 weeks, 4 to 6 hours per week. Larger goals (150+ points) may need more time.

Weekly structure:
- 3 skill sessions (45-60 min each): learn or review a concept, then practice 10-20 questions from the College Board question bank at mixed difficulty.
- 1 timed module (32 min R&W or 35 min Math).
- 1 error-log review session.
- Every 2-3 weeks: full Bluebook practice test with thorough review.

Free official resources:
- Bluebook full-length practice tests.
- The SAT Suite Question Bank (filter by domain, skill and difficulty).
- Khan Academy's free SAT preparation, developed with the College Board.
- The College Board's practice materials and score reports, which show skill-level results.

Error log columns: date, section, domain/skill, question ID, why missed (content, misread, careless, timing), correct reasoning, rule to remember, date to redo.

Learning science to build in:
- Retrieval practice (testing yourself) beats rereading.
- Spacing: review topics on a schedule (for example, 1, 3, 7 and 14 days later).
- Interleaving: mix question types so you practice choosing strategies, as the real test requires.
- Feedback: always review explanations immediately after practice.
- Sleep: consolidation happens during sleep; avoid all-nighters.

Final two weeks: a full practice test about a week out, light review of the error log, pacing rehearsal and rest. Avoid learning many new topics in the last days.

Research perspective: College Board research found that students who practiced on Khan Academy for about 20 hours averaged larger score gains than those who didn't, and more practice was associated with bigger gains (an observational finding, so motivated students may differ in other ways). Consistent, targeted practice is the key variable.""",
"practice": [
{"task": """A student scores 1150 (R&W 600, Math 550) and wants 1300 in 10 weeks. Outline a plan.""",
"answer": """Weeks 1-4: Math focus (Advanced Math and Algebra domains with question bank practice 3x/week), 1 R&W skill session/week, 1 timed module/week. Week 5: full Bluebook test and review. Weeks 6-8: target error-log weaknesses in both sections, increase timed modules to 2/week. Week 9: full test and review. Week 10: light practice, error-log redo, rest."""},
{"task": """Explain why the College Board's question bank filter by difficulty is useful.""",
"answer": """It lets students practice at the right level: build accuracy on easy and medium questions first (crucial for module 1), then add hard questions to prepare for the harder module 2. It also enables targeted practice by skill based on the error log."""},
{"task": """How should a student interpret the College Board/Khan Academy finding on practice and score gains?""",
"answer": """It suggests that substantial, consistent practice is associated with higher gains, but it's correlational: students who practice more may differ (motivation, time). The actionable lesson is to practice regularly with official materials and feedback, not to rely on a specific number of hours."""}
],
"sources": [
["Khan Academy: Free SAT prep", "https://www.khanacademy.org/test-prep"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"],
["BigFuture (College Board): College search and score ranges", "https://bigfuture.collegeboard.org/"],
["Dunlosky et al., Improving students' learning with effective learning techniques (2013)", "https://doi.org/10.1177/1529100612453266"]
]
},

"Reading short passages efficiently": {
"deeper": """Every Reading and Writing question on the digital SAT has its own short passage (often 25 to 150 words) or a pair of short passages. This changes how expert readers approach the section.

The core routine:
1. Read the question stem first to know the task (main idea, evidence, inference, word choice, structure, grammar).
2. Read the passage actively with that task in mind.
3. Predict an answer in your own words before reading the choices.
4. Eliminate choices that are unsupported, too extreme, too narrow, off-topic or contradicted.
5. Choose the answer best supported by the text.

Reading short academic texts well:
- Identify the topic, the claim and the evidence. Passages come from literature, history/social studies, humanities and science.
- Look for signal words: however, although, but (contrast); because, therefore (cause); for example (illustration); in contrast (comparison).
- Notice claims about researchers: "Researcher X argues..." "Some scholars have suggested... but..."
- Literary passages (short excerpts of fiction, poetry or drama): focus on character, tone and imagery.
- Watch for qualifications: may, often, some, likely.

Time budget: about 71 seconds per question. Grammar questions often take 30-45 seconds, banking time for longer inference and evidence questions.

Annotation tools: use Bluebook's highlight and annotation feature sparingly to mark claims or contrast words.

Background knowledge: short passages can be dense, using academic vocabulary in science or history. Wide reading builds the knowledge that makes such passages easier (research by Recht and Leslie and later work shows knowledge drives comprehension).

Common traps:
- Answers that use passage words but distort the meaning.
- Answers that are true in the real world but not supported by the passage.
- Answers that go further than the passage (overgeneralization).

Practice: do 10-question sets from the question bank by domain, timing each set, then read every explanation, including for questions you got right.""",
"practice": [
{"task": """Passage: "Many ecologists assumed that urban coyotes relied on human garbage. However, a 2023 study analyzing scat samples found that most of their diet consisted of small mammals and fruit." What's the main point?""",
"answer": """A recent study challenged the assumption that urban coyotes rely mainly on human garbage, finding their diet is mostly small mammals and fruit. The "However" signals that the study's finding is the main point."""},
{"task": """Name three wrong-answer traps and give an example of each for the coyote passage.""",
"answer": """(1) Distortion: "Coyotes never eat garbage" (the study said "most" of the diet was other food). (2) Real-world true but unsupported: "Coyotes are common in many cities" (not stated). (3) Overgeneralization: "All wild animals in cities avoid human food." """},
{"task": """Explain why reading the question first helps on the digital SAT.""",
"answer": """Each passage has just one question, so knowing the task (main idea, evidence, grammar) focuses your reading on what matters. For grammar questions, you may need only the sentence with the blank; for main idea, you need the whole passage's structure."""}
],
"sources": [
["College Board: How the SAT is structured", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"],
["Khan Academy: SAT Reading and Writing", "https://www.khanacademy.org/test-prep"],
["Recht and Leslie, Effect of prior knowledge on good and poor readers' memory of text (1988)", "https://doi.org/10.1037/0022-0663.80.1.16"]
]
},

"Central ideas and details": {
"deeper": """Central ideas and details questions ask for the main point of a passage or what the passage says about a specific detail. They're part of the Information and Ideas domain.

Central idea questions ("Which choice best states the main idea of the text?"):
- The main idea must account for the whole passage, not just one sentence.
- Look for the claim, often after a contrast word ("however," "but") or at the end.
- In literary texts, the main idea often concerns a character's feelings, situation or change.
- Wrong answers: too narrow (one detail), too broad (beyond the text), distorted or contradicted.
- Prediction strategy: summarize the passage in one sentence before looking at choices.

Detail questions ("According to the text, what is true about...?"; "Based on the text, why did...?"):
- Find the specific sentence that answers the question.
- The right answer usually paraphrases the text.
- Be careful with answers that use the same words but change the relationship.

Pattern recognition:
- Science passages often present a hypothesis, a study and a finding. The main idea is usually the finding or what it shows.
- History and social science passages often present a historical development or a scholarly debate.
- Literary passages often reveal character through actions and descriptions.
- Poetry passages: identify the speaker's attitude or the image's significance.

Distinguish topic from main idea: the topic is what the passage is about (coral reefs); the main idea is what the passage says about it (a new technique helps restore coral reefs faster).""",
"practice": [
{"task": """Passage: "Historians long credited Samuel Morse alone with the telegraph. Recent archival research, however, highlights the contributions of Alfred Vail, whose mechanical innovations and code design were essential to the system's success." Best main idea?""",
"answer": """Recent research shows that Alfred Vail made essential contributions to the telegraph, challenging the view that Morse alone was responsible. (Not "Morse invented the telegraph," which is the old view, and not "Vail invented the telegraph alone," which overstates.)"""},
{"task": """Distinguish topic and main idea: "Octopuses can solve puzzles, use tools and recognize individual humans, suggesting a form of intelligence that evolved independently from vertebrates." """,
"answer": """Topic: octopus intelligence. Main idea: octopuses display complex abilities that suggest intelligence evolved independently from vertebrates."""},
{"task": """Literary passage: "Maya set her violin case down by the door, then picked it up again, then set it down. Through the window, the auditorium's lights glowed." What's the main idea?""",
"answer": """Maya is anxious or hesitant about an upcoming performance. Her repeated actions show indecision and the glowing auditorium suggests the performance ahead. A correct answer describes her nervousness, not a fact like "Maya plays the violin" (too narrow)."""}
],
"sources": [
["College Board: How the SAT is structured", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"],
["Reading Rockets: Main idea strategies", "https://www.readingrockets.org/"],
["Khan Academy: SAT prep", "https://www.khanacademy.org/test-prep"]
]
},

"Command of evidence: textual": {
"deeper": """Command of evidence (textual) questions ask which quotation or finding would best support, weaken or illustrate a claim. They test whether you can connect evidence precisely to claims.

Question formats:
- "Which quotation from the poem most effectively illustrates the claim?"
- "Which finding, if true, would most directly support the researchers' hypothesis?"
- "Which finding would most directly weaken the claim?"

Method:
1. Identify the exact claim to support or weaken. Put it in your own words, noting its specific parts. Example claim: "The narrator feels both affection and frustration toward her brother." Evidence must show both.
2. For each choice, ask: does it directly address the claim's specific content?
3. Eliminate choices that are related to the topic but don't address the claim, that support only part of a two-part claim or that support the opposite.
4. For hypotheses: the best supporting finding shows the predicted result specifically. If the hypothesis says "bees prefer blue flowers because of their UV patterns," a finding that bees visit blue flowers more when UV patterns are present (and not when absent) supports it more directly than a finding that bees visit blue flowers.

Strengthen and weaken logic:
- Strengthen: evidence that confirms the predicted outcome or rules out alternative explanations.
- Weaken: evidence that contradicts the prediction or shows an alternative explanation is better.
- "Most directly" means the evidence addresses the claim's specific mechanism or condition.

Quotation questions (literature): the quotation must match the claim's specific characteristics (tone, feeling, action). Read each quotation carefully; choose the one most clearly showing the claim.""",
"practice": [
{"task": """Claim: "The scientist's results suggest that sleep improves memory consolidation." Which finding most directly supports it? A) Participants slept 8 hours. B) Participants who slept after learning recalled more words the next day than those who stayed awake for the same period. C) Memory is important for learning. D) Participants enjoyed the study.""",
"answer": """B. It compares sleep vs no sleep over the same period with a memory measure, directly supporting the claim. A describes the method without results; C is general; D is irrelevant."""},
{"task": """Hypothesis: "Birds in noisy cities sing at higher pitches to be heard over low-frequency traffic noise." Which finding would most directly weaken it?""",
"answer": """A finding that birds in noisy cities sing at the same pitch as birds in quiet areas, or that birds' pitch doesn't change when traffic noise is reduced or increased. Evidence showing no relationship between noise and pitch weakens the hypothesis."""},
{"task": """Claim: "The speaker views the ocean with both awe and fear." Choose the best quotation type and explain.""",
"answer": """A quotation that contains both elements, such as "Its vast blue shimmered with a beauty that made me tremble." A quotation showing only beauty or only danger supports only half the claim."""}
],
"sources": [
["College Board: How the SAT is structured", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"],
["Understanding Science (UC Berkeley): Testing ideas with evidence", "https://undsci.berkeley.edu/"],
["Khan Academy: SAT prep", "https://www.khanacademy.org/test-prep"]
]
},

"Command of evidence: quantitative": {
"deeper": """Quantitative command of evidence questions pair a short passage with a table or graph and ask which choice uses the data to complete a claim or support a conclusion.

Method:
1. Read the passage's claim or the sentence to complete; identify exactly what the data must show.
2. Read the graphic: title, axes or column headings, units, legend and categories.
3. For each choice, check two things: is it accurate according to the data, and does it support the specific claim?
4. Many wrong answers are accurate according to the data but irrelevant to the claim. Others relevant but inaccurate.

Graph and table skills:
- Compare values across categories and over time.
- Identify trends (increase, decrease, peak).
- Note specific values and differences.
- Distinguish between absolute and relative changes (percent).
- Watch for multiple data series.

Example: claim: "The study found that the new fertilizer increased tomato yield more in sandy soil than in clay soil." Required data: yield difference (fertilizer vs no fertilizer) in sandy soil compared with the difference in clay soil. A choice stating only that sandy-soil yield was high doesn't address the comparison.

Common traps:
- Choosing a true statement about the data that doesn't address the claim.
- Misreading which series is which.
- Reversing comparisons.
- Ignoring units.""",
"practice": [
{"task": """Table: Library visits (thousands): 2019: 120; 2020: 45; 2021: 70; 2022: 105. Claim: "Library visits had not fully recovered to pre-pandemic levels by 2022." Which data supports it?""",
"answer": """"Visits in 2022 (105,000) remained below 2019 levels (120,000)." That compares the relevant years directly. A choice saying "visits rose from 2020 to 2022" is accurate but doesn't address recovery to pre-pandemic levels."""},
{"task": """A graph shows average test scores for two schools over 5 years. School A rose from 70 to 80; School B rose from 60 to 75. Claim: "School B improved more than School A." Which choice supports it?""",
"answer": """"School B's average increased by 15 points, while School A's increased by 10." It compares the size of improvements. "School A had higher scores every year" is true but doesn't address improvement."""},
{"task": """Explain the difference between "accurate" and "relevant" in quantitative evidence questions.""",
"answer": """Accurate means the statement correctly describes the data. Relevant means it addresses the specific claim being made. The correct answer must be both; many wrong answers are accurate but irrelevant, or relevant but inaccurate."""}
],
"sources": [
["College Board: How the SAT is structured", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"],
["Khan Academy: Reading and interpreting data", "https://www.khanacademy.org/math/statistics-probability"],
["OpenStax: Introductory Statistics 2e", "https://openstax.org/details/books/introductory-statistics-2e"]
]
},

"Inferences": {
"deeper": """Inference questions on the digital SAT usually ask you to complete a passage with the most logical conclusion ("Which choice most logically completes the text?"). They test reasoning: what follows from the evidence?

Method:
1. Read the whole passage and identify the logic: premises, evidence and where the argument is going.
2. Look at the blank's position (usually the end) and any signal words before it ("thus," "therefore," "suggesting that").
3. Predict the conclusion.
4. Choose the answer that follows necessarily or most strongly from the given information.

Logic patterns:
- Elimination: "Researchers ruled out A and B as causes" so the blank is likely "C is the cause" (if C is the remaining possibility mentioned).
- Contrast: "Previous studies found X. But the new study controlled for Y and found no effect," so "X may have been due to Y."
- Implications: "If the hypothesis were true, we'd expect Z. Researchers didn't find Z," so "the hypothesis may be incorrect" or "needs revision."
- Generalization limits: the conclusion shouldn't go beyond the sample or conditions.

Wrong-answer types:
- Too strong: claims certainty where the passage implies probability.
- Off-topic: introduces new ideas.
- Contradicts the passage.
- True but unrelated to the passage's logic.

Expert habit: think like a scientist or historian evaluating evidence. The best answer is the most cautious statement that follows from the given information.""",
"practice": [
{"task": """"Researchers noticed that a fish species in Lake A grew larger than the same species in Lake B. Lake A had more food, but it was also colder. In a lab, fish given equal food grew larger at colder temperatures. This suggests that ____." Complete it.""",
"answer": """"...the colder temperature of Lake A, not only its greater food supply, may help explain why the fish there grew larger." The lab experiment controlled food and isolated temperature."""},
{"task": """"Some historians argued that a medieval manuscript was written in the 1300s. However, the parchment was radiocarbon dated to around 1450, and the ink contains a pigment first used in the 1420s. Therefore, ____." """,
"answer": """"...the manuscript was likely produced no earlier than the 1420s, which contradicts the claim that it was written in the 1300s." Both pieces of evidence point to the 1400s."""},
{"task": """Why is "the hypothesis is proven true" often a wrong answer on inference questions?""",
"answer": """Single studies or limited evidence rarely prove a hypothesis; SAT passages typically support cautious conclusions such as "suggests," "supports" or "is consistent with." An answer claiming proof is too strong for the evidence."""}
],
"sources": [
["College Board: How the SAT is structured", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"],
["Understanding Science (UC Berkeley)", "https://undsci.berkeley.edu/"],
["Khan Academy: SAT prep", "https://www.khanacademy.org/test-prep"]
]
},

"Words in context": {
"deeper": """Words in context questions ask for the word or phrase that most logically and precisely completes a text, or what a word means as used. They belong to the Craft and Structure domain, which makes up about 28 percent of the Reading and Writing section.

Method:
1. Read the whole passage and identify what the blank must express: its meaning and connotation.
2. Use context clues: definitions, restatements, contrasts ("although," "unlike"), cause and effect and examples.
3. Predict your own word.
4. Match to the choices; substitute each and check meaning, logic and tone.

Precision matters. Choices may be related words with different nuances: "The scientist's findings were (refuted/questioned/ignored/overlooked) by later research." If the later research proved them wrong, "refuted" is precise; "questioned" is weaker.

Common challenges:
- Multiple-meaning words: "The novel's reception was cool" (unenthusiastic), "a sound argument" (logical).
- Academic vocabulary: words like "corroborate," "undermine," "ambivalent," "tentative," "pervasive," "mitigate," "precede," "substantiate."
- Connotation: positive, negative or neutral. "Thrifty" vs "miserly."
- Formal register: choose words fitting academic writing.

Building vocabulary for the long term:
- Read widely in science, history and literature.
- Learn morphology: roots (bene-, mal-, -cred-, -spec-), prefixes and suffixes.
- Study words in context with sample sentences, not isolated lists.
- Research by Isabel Beck and colleagues supports rich instruction: multiple, varied encounters with words and active use.""",
"practice": [
{"task": """"The museum's new exhibit was ____: although critics praised its design, many visitors found the arrangement confusing." A) acclaimed B) polarizing C) obscure D) unanimous. Which is most precise?""",
"answer": """B, polarizing. The colon introduces an explanation showing a split reaction (critics praised it; visitors were confused). "Acclaimed" captures only praise, "obscure" means little known and "unanimous" contradicts the split."""},
{"task": """Define using roots: (a) "benevolent"; (b) "incredulous"; (c) "circumspect." """,
"answer": """(a) bene (good) + vol (wish): well-meaning, kind. (b) in (not) + cred (believe): unwilling to believe, skeptical. (c) circum (around) + spect (look): looking around carefully, cautious."""},
{"task": """"The data ____ the researcher's earlier hypothesis, confirming her prediction that the species migrated north." Choose: A) undermined B) corroborated C) complicated D) predated.""",
"answer": """B, corroborated (confirmed). The phrase "confirming her prediction" signals support. A and C contradict that; D is about time."""}
],
"sources": [
["College Board: How the SAT is structured", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["Beck, McKeown and Kucan, Bringing Words to Life (Guilford Press)", "https://www.guilford.com/"],
["Merriam-Webster dictionary", "https://www.merriam-webster.com/"],
["Vocabulary.com", "https://www.vocabulary.com/"]
]
},

"Text structure and purpose": {
"deeper": """Text structure and purpose questions ask about the function of a sentence or the overall structure and purpose of a passage. They test whether you can describe what an author is doing, not just what they say.

Purpose questions ("Which choice best describes the function of the underlined sentence?" or "the main purpose of the text?"):
- Common functions: introduces a claim, provides an example, presents evidence, presents a counterargument, explains a cause, qualifies a claim, describes a method, offers a contrast, draws a conclusion.
- Method: identify the main claim of the passage; then decide how the sentence relates to it. Does it support, contrast, explain or illustrate?
- Purpose answers use verbs: "to explain," "to challenge," "to describe," "to illustrate," "to compare." Check that the verb matches the passage. "To criticize" requires criticism; "to describe" is neutral.

Structure questions ("Which choice best describes the overall structure?"):
- Common structures: presents a common view then challenges it; describes a problem then a solution; introduces a phenomenon then explains its cause; describes a study's method then its finding; presents a claim then supporting evidence; narrates events chronologically.
- Method: summarize each sentence's function in a word or two, then match the sequence.
- Choices must match every part of the structure in order.

Literary texts: purpose and structure questions may ask about how a passage builds a scene, reveals a character's feelings or shifts in mood.

Tip: describe the structure in your own words first, using abstract terms ("introduces a belief, then presents evidence against it") rather than topic-specific terms.""",
"practice": [
{"task": """Passage: (1) Many assume bumblebees can't fly in cold weather. (2) But researchers found that bumblebees shiver their flight muscles to warm up. (3) This allows them to forage at temperatures near freezing. Describe the structure.""",
"answer": """It presents a common assumption, then reports research that challenges it, then explains the consequence of the finding. Abstract version: "introduces a belief, presents evidence that contradicts it and explains an implication." """},
{"task": """What's the function of the sentence "For example, the city of Curitiba, Brazil, created bus lanes that reduced commuting times" in a passage arguing that dedicated bus lanes improve urban transit?""",
"answer": """It provides a specific example that supports the passage's claim that dedicated bus lanes improve transit."""},
{"task": """Why is "to criticize the researchers' methods" a wrong answer for a neutral passage describing a study's methods and findings?""",
"answer": """The verb "criticize" implies negative judgment, but the passage only describes the study. Purpose answers must match the author's actual attitude and action; neutral descriptions call for verbs like "describe," "explain" or "report." """}
],
"sources": [
["College Board: How the SAT is structured", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"],
["UNC Writing Center: Reading to write", "https://writingcenter.unc.edu/tips-and-tools/"],
["Khan Academy: SAT prep", "https://www.khanacademy.org/test-prep"]
]
},

"Cross-text connections": {
"deeper": """Cross-text connections questions present two short passages (Text 1 and Text 2) and ask how the author of one would respond to the other, or how they relate.

Typical question: "Based on the texts, how would the author of Text 2 most likely respond to the claim in Text 1?"

Method:
1. Read Text 1 and summarize its main claim in a few words.
2. Read Text 2 and summarize its main claim, noting how it relates to Text 1: agreement, disagreement, qualification, extension or a different focus.
3. Identify the specific point in Text 1 the question asks about.
4. Predict how Text 2's author would respond to that specific point.
5. Choose the answer that matches the relationship and the specifics.

Common relationships:
- Text 2 challenges Text 1's claim with new evidence.
- Text 2 qualifies Text 1: agrees in part but notes limits or exceptions.
- Text 2 offers an alternative explanation.
- Text 2 provides an example supporting Text 1.
- Both share an assumption but disagree on implications.

Traps:
- Answers that overstate disagreement ("would reject entirely") when Text 2 only qualifies.
- Answers that describe Text 2's view accurately but don't respond to the specific claim asked about.
- Answers that reverse which text says what.

Tip: frame the relationship as "Text 2 would say Text 1 is right/wrong/incomplete because..." """,
"practice": [
{"task": """Text 1: Social media use causes declines in teen mental health, as shown by rising depression rates since 2012. Text 2: Correlation studies show associations, but experimental evidence is mixed; other factors such as academic pressure may contribute. How would Text 2's author respond to Text 1?""",
"answer": """Text 2's author would likely say that Text 1's causal claim goes beyond the evidence: rising rates and correlations don't establish that social media causes declines, since experimental results are mixed and other factors may contribute. It's a qualification or challenge, not a denial that any relationship exists."""},
{"task": """Text 1 says a painter's late works were failures. Text 2 says those works anticipated later abstract movements and were misunderstood in their time. Describe the relationship.""",
"answer": """Text 2 challenges Text 1's assessment, offering a reinterpretation: the works were innovative and ahead of their time, not failures."""},
{"task": """Why is "Text 2's author would entirely reject Text 1's findings" often a trap?""",
"answer": """Many paired texts show partial disagreement (qualification). Extreme answers overstate the relationship. The correct answer typically matches the degree of disagreement: "would argue the findings are incomplete" rather than "entirely reject." """}
],
"sources": [
["College Board: How the SAT is structured", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"],
["CommonLit: Paired texts", "https://www.commonlit.org/"],
["Khan Academy: SAT prep", "https://www.khanacademy.org/test-prep"]
]
},

"Building academic vocabulary and reading range": {
"deeper": """The digital SAT's Reading and Writing passages come from science, history, social science, humanities and literature, and use academic vocabulary. Long-term reading habits often matter more than short-term tricks.

Why vocabulary and knowledge matter: reading comprehension research (including work summarized by the National Reading Panel and cognitive scientists such as Daniel Willingham) shows that comprehension depends heavily on vocabulary and background knowledge. Readers who know more about a topic understand and remember texts about it better.

Tier 2 words: Beck, McKeown and Kucan distinguish Tier 1 (everyday words), Tier 2 (high-utility academic words across subjects: analyze, significant, contradict, emphasize, plausible, inherent) and Tier 3 (domain-specific: photosynthesis, mitosis). The SAT focuses heavily on Tier 2 words.

Effective vocabulary methods:
- Learn words in context: read the sentence, infer the meaning, confirm with a dictionary.
- Use morphology: roots (spect = look; dict = say; ject = throw; chron = time), prefixes (un-, dis-, mis-, sub-, trans-) and suffixes (-ous, -ity, -ize).
- Make personal connections: write your own sentence.
- Use spaced retrieval: flashcards reviewed on an expanding schedule (apps like Anki implement spaced repetition).
- Study word families and nuances (approve, approbation, disapprove).

Reading range plan:
- Read quality nonfiction weekly: science magazines (Scientific American, Smithsonian, National Geographic), quality newspapers and long-form journalism.
- Read literature from varied periods, including poetry and drama excerpts.
- Read primary historical documents (founding documents, speeches).
- Summarize what you read in a sentence or two to practice main idea and structure analysis.

Reading volume: even 20-30 minutes a day of challenging reading builds vocabulary and knowledge over months.""",
"practice": [
{"task": """Classify these words as Tier 1, 2 or 3: (a) happy; (b) ambiguous; (c) chlorophyll; (d) undermine; (e) table; (f) mitochondria.""",
"answer": """(a) Tier 1. (b) Tier 2. (c) Tier 3. (d) Tier 2. (e) Tier 1 (though it has a Tier 2 meaning: to table a motion). (f) Tier 3."""},
{"task": """Create a 4-week reading plan for building SAT reading range.""",
"answer": """Week 1: two science articles (e.g., Smithsonian or Scientific American), one short story. Week 2: two history/primary source texts (e.g., a founding document excerpt or speech), one poem. Week 3: two social science articles (economics, psychology), one literary excerpt. Week 4: two humanities essays (art, philosophy), one drama scene. Each: 20-30 minutes, a one-sentence summary and 3-5 new words logged."""},
{"task": """Use morphology to infer meanings: (a) "retrospective"; (b) "malevolent"; (c) "transcribe." """,
"answer": """(a) retro (back) + spect (look): looking back on past events. (b) mal (bad) + vol (wish): wishing harm. (c) trans (across) + scribe (write): to write out or copy from one form to another."""}
],
"sources": [
["Beck, McKeown and Kucan, Bringing Words to Life (Guilford Press)", "https://www.guilford.com/"],
["Daniel Willingham: Reading and cognitive science", "https://www.danielwillingham.com/"],
["Reading Rockets: Vocabulary", "https://www.readingrockets.org/"],
["Anki: Free spaced repetition flashcards", "https://apps.ankiweb.net/"]
]
},

}
