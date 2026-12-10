UNIT = {
"title": "Putting it together: modeling, writing and test day",
"summary": "Integrating math skills and modeling, math traps and calculator strategy, the optional Writing test, registration and test-day planning, and the final review.",
"lessons": [
{
"title": "Integrating essential skills and modeling",
"objective": "Solve multistep, real-world math problems that combine rates, percents, geometry and algebra.",
"content": """Many ACT Math questions do not test a single topic. They describe a real situation and ask you to combine skills: rates with units, percents with averages, geometry with algebra. ACT calls these integrating essential skills and modeling.

A process for multistep problems:
1. Read the whole question and underline what is asked. Many errors come from solving for the wrong quantity.
2. List the given information with units.
3. Plan the steps: what do you need to find first to get to the answer?
4. Translate words into math. Define variables clearly.
5. Compute, keeping track of units.
6. Check: does the answer make sense, and does it answer the question?

Rates and work. Distance = rate × time. Average speed for a whole trip = total distance ÷ total time, not the average of the speeds. If you drive 60 miles at 30 mph and 60 miles at 60 mph, total time is 2 + 1 = 3 hours for 120 miles, so the average is 40 mph. Combined work: if one pump fills a tank in 3 hours and another in 6, together they fill 1/3 + 1/6 = 1/2 tank per hour, so 2 hours.

Unit conversions and dimensional analysis. Multiply by conversion factors so units cancel. To convert 72 km/h to meters per second: 72 km/h × 1000 m/km × 1 h/3600 s = 20 m/s.

Area and volume in context. Painting a wall needs area; filling a tank needs volume. Read whether a question asks for square units or cubic units, and watch for conversions such as square feet to square yards: 9 square feet = 1 square yard.

Modeling with functions. A situation may be described by a linear model, constant change, or an exponential model, constant percent change. A savings account adding $50 a month is linear; one earning 3% interest a year is exponential. Questions may ask you to interpret the parts of a model: in C = 15 + 2.5m, the 15 is a fixed starting cost and 2.5 is the cost per unit m.

Interpreting results. Some questions ask what a number in an answer means: In the equation h = −16t² + 64t, what does the value of t when h = 0 represent? The time when the object hits the ground.

Mixtures and weighted averages. A class average with groups of different sizes is a weighted average: if 10 students average 80 and 20 average 90, the overall average is (800 + 1800)/30 ≈ 86.7.

Estimation. When choices are far apart, estimate. If the answer must be about 3 × 40 = 120, eliminate choices near 12 or 1,200.

These questions tend to appear more often in the second half of the section and take longer. Budget time for them by moving quickly through simpler questions.""",
"example": """A rectangular garden is 18 feet by 12 feet. Mulch costs $30 per cubic yard and must be spread 3 inches deep. How much will the mulch cost?

Volume in feet: 18 × 12 × 0.25 = 54 cubic feet. Convert: 54 ÷ 27 = 2 cubic yards. Cost: 2 × $30 = $60. The key steps were converting inches to feet and cubic feet to cubic yards, where 1 cubic yard = 27 cubic feet.""",
"terms": [
{"t": "Average speed", "d": "Total distance divided by total time, not the average of separate speeds."},
{"t": "Dimensional analysis", "d": "Using conversion factors so that units cancel correctly."},
{"t": "Weighted average", "d": "An average in which groups count in proportion to their size."}
],
"apply": "Write a multistep word problem from your own life, such as planning a road trip with fuel costs, and solve it step by step, listing units at each step.",
"quiz": [
{"q": "A cyclist rides 30 miles at 15 mph and returns 30 miles at 10 mph. What is the average speed for the round trip?", "choices": ["12 mph", "12.5 mph", "13 mph", "15 mph"], "answer": 0, "explanation": "60 miles ÷ (2 + 3) hours = 12 mph."},
{"q": "How many cubic feet are in one cubic yard?", "choices": ["3", "9", "12", "27"], "answer": 3, "explanation": "3 × 3 × 3 = 27."},
{"q": "In the model C = 40 + 12h for a repair bill, what does 12 represent?", "choices": ["The fixed fee", "The cost per hour", "The total cost", "The number of hours"], "answer": 1, "explanation": "The coefficient of h is the rate per hour."}
]
},
{
"title": "Math traps, calculator use and pacing",
"objective": "Avoid common ACT Math traps, use the calculator efficiently and pace the Math section for your target score.",
"content": """Many lost points in Math come not from lack of knowledge but from traps and timing. Recognizing them is one of the fastest ways to raise a score.

Common traps:
- Answering a different question than asked: finding x when the question asks for 2x + 1, or the radius when it asks for the diameter. Circle the final quantity in the question.
- Partial answers: multistep problems often include answer choices that match intermediate steps.
- Sign errors with negatives, especially when distributing a negative or squaring a negative number: (−3)² = 9, but −3² = −9.
- Percent traps: successive changes, percent of the wrong base, and confusing percent and percentage points.
- Units: answers in the wrong unit, such as inches instead of feet.
- Not drawn to scale: diagrams may be misleading.
- Assuming integers: unless stated, x could be a fraction or negative.
- Averages: averaging averages from groups of different sizes.

Calculator strategy. An approved calculator is allowed for the whole Math section. Use it to:
- Do messy arithmetic quickly and accurately.
- Check answers.
- Graph functions to find intersections, zeros or maxima, if your calculator graphs.
- Evaluate expressions by plugging in numbers when testing answer choices.
Do not use it for:
- Simple arithmetic you can do faster mentally.
- Problems that are about reasoning, where setting up correctly matters more than computing.
Know your calculator well before test day, and check ACT's calculator policy on act.org; some models, such as those with computer algebra systems, are not allowed.

Plugging in and backsolving.
- Pick numbers: if a question says x is an even integer and asks which expression must be odd, try x = 2 and test each choice.
- Backsolve: if choices are numbers and the question asks for a value satisfying a condition, test the choices, starting with a middle one so you know whether to go higher or lower.

Pacing for your target score. The early questions are generally easier, and later ones harder, though not strictly. Students aiming for a score in the low to mid 20s can often skip or guess on several of the hardest late questions and spend more time making sure the easier ones are correct. Students aiming above 30 need to move through the early questions quickly to leave time for the hardest ones.

A sample pacing plan for 50 minutes:
- Questions 1 to 15: about 12 minutes.
- Questions 16 to 30: about 16 minutes.
- Questions 31 to 45: about 18 minutes.
- Last 4 minutes: return to flagged questions and fill in all blanks.

Checking. If time remains, recheck flagged questions rather than rereading every question. Check by a different method when possible, such as plugging your answer back into the equation.""",
"example": """Question: If 3x − 7 = 11, what is the value of 6x + 2?

Many students solve x = 6 and choose 6, which appears as an answer choice. The question asks for 6x + 2. Faster: 3x = 18, so 6x = 36, and 6x + 2 = 38. Circling what is asked prevents the trap.""",
"terms": [
{"t": "Partial answer trap", "d": "An answer choice that matches an intermediate step rather than the final answer."},
{"t": "Picking numbers", "d": "Substituting simple values for variables to test answer choices."},
{"t": "Calculator policy", "d": "ACT's rules about which calculators are allowed, published on act.org."}
],
"apply": "Go through your error log from Math practice and label each error as content, trap, careless or time. Write a personal list of your three most common traps and how you will catch them.",
"quiz": [
{"q": "What is the value of −4²?", "choices": ["16", "−16", "8", "−8"], "answer": 1, "explanation": "The exponent applies before the negative: −(4²) = −16."},
{"q": "If 2x + 3 = 11, what is 4x + 6?", "choices": ["4", "8", "19", "22"], "answer": 3, "explanation": "4x + 6 = 2(2x + 3) = 22."},
{"q": "A strategy of testing answer choices in the problem is called", "choices": ["Backsolving", "Extrapolating", "Interpolating", "Factoring"], "answer": 0, "explanation": "Backsolving works from the choices back to the problem."}
]
},
{
"title": "The optional Writing test",
"objective": "Plan and write a well-organized argumentative essay that analyzes multiple perspectives under time pressure.",
"content": """The ACT Writing test is optional. It is a 40-minute essay taken after the multiple-choice sections. Few colleges require it now, but some recommend it, and it can show writing skill. Check your colleges' policies before deciding.

The task. You receive a prompt describing an issue and three perspectives on it. You must write an essay that:
- States your own perspective on the issue.
- Analyzes the relationship between your perspective and at least one other perspective.
- Develops and supports your ideas with reasoning and examples.
- Organizes ideas clearly and logically.
- Communicates effectively in standard written English.
Your perspective may agree fully with one given perspective, partially agree, or be your own.

Scoring. ACT reports five Writing scores: a Writing score from 2 to 12 and four domain scores from an analytic rubric, for Ideas and Analysis, Development and Support, Organization, and Language Use and Conventions. The Writing score is the rounded average of the four domain scores (ACT's 2026-2027 guide). The Writing score does not affect your multiple-choice scores or your Composite.

A 40-minute plan:
- Minutes 0 to 8: read the prompt and perspectives, decide your position, and outline. Note one strength and one weakness of each perspective.
- Minutes 8 to 35: write.
- Minutes 35 to 40: proofread.

A reliable structure:
1. Introduction: introduce the issue and state your thesis clearly. Preview how your view relates to the given perspectives.
2. Body paragraph 1: your main argument, with reasoning and a specific example.
3. Body paragraph 2: a second argument or deeper development, with another example.
4. Body paragraph 3: engage a different perspective. Explain its strengths fairly, then explain its limits or why your view is more convincing. This counterargument paragraph is essential for high Ideas and Analysis scores.
5. Conclusion: restate your position and its significance.

Strong essays:
- Have a precise thesis, not a vague one.
- Explain why, not just what: the reasoning connecting examples to claims.
- Use specific examples from history, current events, science, literature or personal experience, explained thoroughly.
- Acknowledge complexity: under what conditions is a perspective right or wrong?
- Use transitions to connect ideas.
- Vary sentence structure and use precise vocabulary, with few distracting errors.

Common weaknesses: restating the perspectives without analyzing them; listing examples without explaining them; no clear thesis; ignoring other perspectives; running out of time without a conclusion.

Practice. Write at least three timed essays using official prompts from ACT's free materials. Score them against ACT's published rubric, or ask a teacher to score them.""",
"example": """A prompt asks whether schools should replace traditional textbooks with digital devices. A student argues for a balanced approach: devices for access and updated content, with printed texts for deep reading.

Her third body paragraph engages the perspective that devices distract students, granting that the concern is real, then arguing that clear device policies and structured lessons address it better than banning devices. This analysis of another perspective lifts her Ideas and Analysis score.""",
"terms": [
{"t": "Perspective analysis", "d": "Explaining how your view relates to, agrees with or differs from at least one given perspective."},
{"t": "Writing domains", "d": "Ideas and Analysis, Development and Support, Organization, and Language Use and Conventions."},
{"t": "Domain scores", "d": "The four analytic Writing scores; their rounded average is the 2 to 12 Writing score."}
],
"apply": "Using a free official ACT Writing prompt, write a full essay in 40 minutes. Score it on each domain with the ACT rubric, and write one goal for your next essay.",
"quiz": [
{"q": "The ACT Writing score", "choices": ["Is part of the Composite", "Is reported separately from 2 to 12", "Replaces the English score", "Is scored from 1 to 36"], "answer": 1, "explanation": "Writing is scored separately on a 2 to 12 scale."},
{"q": "A high-scoring ACT essay must", "choices": ["Agree with one given perspective exactly", "Analyze the relationship between your perspective and at least one other", "Avoid examples", "Be at least five pages"], "answer": 1, "explanation": "Analyzing other perspectives is part of the task."},
{"q": "About how long should you plan before writing in the 40-minute essay?", "choices": ["No time", "About 5 to 8 minutes", "20 minutes", "30 minutes"], "answer": 1, "explanation": "A short plan improves organization without costing too much writing time."}
]
},
{
"title": "Registration, accommodations and test day",
"objective": "Register for the ACT, request accommodations if needed, and prepare for a calm, well-organized test day.",
"content": """Practical preparation matters. Students lose points, or even their scores, because of avoidable test-day problems.

Registration. Register on act.org before the deadline for your chosen date; late registration costs more and may have limited seats. Choose online or paper testing if offered at your location, and choose whether to add Science and Writing. Students in some states take the ACT free at school. Fee waivers are available for eligible students, often through school counselors, and can cover registration and score reports. Check current fees, dates and policies on act.org, since they change.

Score reports. You can choose colleges to receive scores. Some colleges accept self-reported scores during application and official scores later. Consider sending scores after you see them if you plan to retake.

Accommodations. Students with documented disabilities can request accommodations such as extended time, extra breaks, large print, a reader or a separate room. Requests usually go through the school, often by a counselor or test coordinator, using ACT's process, and must be approved before the test date, so start early. Typically, ACT considers documentation and the accommodations a student uses in school, such as an IEP or 504 plan. English learners may be eligible for supports such as extended time or approved word-to-word bilingual glossaries. Check act.org for current requirements.

The week before:
- Take a final full practice test early in the week, not the night before.
- Review your error log and formula sheet lightly.
- Sleep at a consistent time; sleep has a large effect on performance.
- Confirm your test center, start time and route.
- Check that your calculator is on ACT's approved list and has fresh batteries.

What to bring:
- Your admission ticket.
- Acceptable photo ID, as defined by ACT.
- Sharpened No. 2 pencils with erasers for paper testing; pens are not allowed for multiple-choice.
- An approved calculator.
- A watch without alarms or internet access, if allowed, to track time.
- A snack and water for breaks.
Leave phones and other devices as instructed; having a phone on can lead to dismissal and score cancellation.

On test day:
- Eat breakfast and arrive early.
- During breaks, eat, drink and stretch; don't discuss questions.
- Use your pacing plan and fill in every answer.
- If a section goes badly, let it go. Each section is scored separately, and dwelling on one hurts the next.

Managing test anxiety:
- Preparation is the best remedy; familiarity with the format reduces surprises.
- Use slow, deep breathing if you feel panic.
- Replace catastrophic thoughts with realistic ones: This is one test; I can retake it.
- Focus on one question at a time.

After the test. Scores are typically available within a few weeks. Review your score report's detailed categories; they guide your plan if you retake.""",
"example": """Two weeks before her test, Aisha realizes her graphing calculator model is not on ACT's permitted list. She borrows an approved model from her school and practices with it on two timed math sections.

On test day she brings her admission ticket, ID, pencils, the approved calculator and a snack. During the break she eats and stretches, and she finishes the Math section with time to review flagged questions.""",
"terms": [
{"t": "Admission ticket", "d": "The document from your ACT account that you must bring with photo ID."},
{"t": "Accommodations request", "d": "A request through ACT's process, usually via your school, for supports such as extended time."},
{"t": "Fee waiver", "d": "A waiver for eligible students that covers registration and some score reports."}
],
"apply": "Make a test-day checklist with everything you need to bring, your arrival time, your route, and your pacing plan for each section. Put it where you will see it the night before.",
"quiz": [
{"q": "When should you take your last full-length practice test?", "choices": ["The night before the test", "Early in the final week", "The morning of the test", "Never"], "answer": 1, "explanation": "A final practice test early in the week allows review without fatigue."},
{"q": "Accommodations on the ACT must be", "choices": ["Requested at the test center on test day", "Requested and approved before the test date", "Self-provided", "Unavailable"], "answer": 1, "explanation": "Requests go through ACT's process in advance."},
{"q": "What should you do after a section that went poorly?", "choices": ["Leave the test", "Let it go and focus on the next section", "Retake that section immediately", "Change earlier answers"], "answer": 1, "explanation": "Sections are scored separately; dwelling on one hurts the next."}
]
},
{
"title": "Final review, score goals and retakes",
"objective": "Use your practice data to plan the final weeks, set realistic score goals and decide whether and how to retake.",
"content": """The final phase of ACT preparation is about consolidation: reinforcing what you have learned, fixing remaining patterns of error, and arriving at test day confident.

Use your data. By now you should have several practice test scores and an error log. Look for:
- Section scores: which section has the most room to grow? Remember that the Composite averages English, Math and Reading, so a three-point gain in any one raises the Composite by about one point.
- Question types: which skills still cause errors? Punctuation, functions, inference, data reading?
- Error reasons: are they content gaps, traps, careless mistakes or timing? Each needs a different fix: learning, awareness, checking habits or pacing practice.

The last two weeks:
- Week 1: focused review of your top three weak skills, with mixed timed practice every other day. Take one full practice test, ideally under real conditions.
- Week 2: lighter review, re-reading your error log rules and formula sheet. Do short timed sets to keep your pacing sharp, then rest for the final two days.
Avoid cramming new content the night before; sleep matters more.

Setting a goal. Use the middle 50 percent ranges of your target colleges and scholarship requirements. A goal at or above the 75th percentile of a college's range makes your score a clear strength. Make goals specific by section: English 28, Math 26, Reading 29 gives a Composite of 28.

Retakes. Many students improve on a second or third attempt, because familiarity reduces anxiety and preparation continues. With superscoring, a retake can focus on raising one or two sections. Consider:
- Is there a realistic path to improvement, shown by your practice data?
- Do you have time to prepare before the next date?
- Do your colleges superscore?
ACT also offers section retesting in some contexts; check act.org for current availability and rules.

Scores in context. The ACT is one part of a college application. Grades, course rigor, essays, activities and recommendations also matter, and many colleges are test-optional. A strong score helps, but it is not the only path. Decide whether to submit scores to test-optional colleges by comparing your score with their admitted students' ranges.

After this course. Keep using the full-length timed exam on this course page to track your readiness, and use the study plan checklist to make sure you have covered every unit. The readiness estimate on the course page shows your average by section, so you can see where to focus.

This course is independent study preparation. It is not affiliated with or endorsed by ACT, Inc., and practice scores here are not official ACT scores.""",
"example": """After three practice tests, Malik's scores are English 25, Math 22, Reading 26. His error log shows most Math errors are in functions and geometry, and several are traps.

He spends his final two weeks on those topics, adopts the habit of circling what each question asks, and plans a retake if needed. On test day he scores English 26, Math 25, Reading 26, a Composite of 26, and his top choice superscores, so a later retake could raise it further.""",
"terms": [
{"t": "Middle 50 percent range", "d": "The range between the 25th and 75th percentile scores of admitted students at a college."},
{"t": "Consolidation", "d": "Reinforcing learned skills and fixing remaining error patterns before the test."},
{"t": "Test-optional", "d": "A college policy that lets applicants choose whether to submit test scores."}
],
"apply": "Take the timed full-length practice exam on this course page. Use the results and your error log to write your plan for the final two weeks and your section-by-section goal.",
"quiz": [
{"q": "Raising your Math score by three points, with English and Reading unchanged, raises your Composite by about", "choices": ["Three points", "One point", "Nine points", "Zero points"], "answer": 1, "explanation": "The Composite averages three sections."},
{"q": "The night before the ACT, it is best to", "choices": ["Learn new math topics", "Rest and sleep well, with only light review", "Take a full practice test", "Stay up late reviewing"], "answer": 1, "explanation": "Sleep and calm matter more than last-minute cramming."},
{"q": "Superscoring means a college", "choices": ["Adds points to your score", "Combines your best section scores from different test dates", "Only accepts your first score", "Ignores the Composite"], "answer": 1, "explanation": "Superscoring uses the highest section scores across attempts."}
]
}
]
}
