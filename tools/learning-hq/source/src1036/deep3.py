"""Expert depth for ACT units 6-7 (Science and test day).
Keys must match lesson titles exactly. Independent prep, not affiliated with or endorsed by ACT, Inc.
Edit freely; merge.py checks every key, exercise and link when you rebuild."""

DEEP = {

"Reading tables and graphs": {
"deeper": """ACT Science is mostly a data-reasoning test. Students who learn to read figures quickly and precisely gain points fastest.

Read every figure in the same order:
1. Title: what is being measured or compared?
2. Axes or column headings: variables and units (watch for different units such as mL vs L, or degrees C vs K).
3. Scale: linear or logarithmic? Does an axis start at zero? Are increments uneven?
4. Legend or key: which line, bar or symbol represents what?
5. Trend: increases, decreases, peaks, levels off or no clear relationship.

Types of questions:
- Read a value directly (often the easiest points: find the exact row, column or point).
- Interpolation: estimate between known points (if 20 degrees gives 4 mL and 30 gives 6 mL, 25 degrees probably gives about 5 mL, assuming a steady trend).
- Extrapolation: extend a trend beyond the data (be careful: assume the trend continues only if the question implies it).
- Identify relationships: direct (both increase), inverse (one increases as the other decreases), no relationship or a relationship that changes (increases, then levels off).
- Compare data across figures: two tables may share a variable; connect them.
- Translate data into another form (which graph matches the table?).

Common traps:
- Reading the wrong line or column.
- Ignoring units or scale factors (e.g., "x 10^3").
- Assuming correlation means causation.
- Answering from outside knowledge when the data shows something else: on ACT Science, the data rules.

Speed habit: go to the figure the question names. Many questions can be answered from figures alone without reading the passage text in detail. A common efficient approach is to skim the passage briefly, then go straight to questions and look up what's needed.

Outside knowledge: a few questions per test may require basic science knowledge (for example, that water boils at 100 degrees C at sea level, basic cell biology, density, acids and bases), but most require only reasoning from the data.""",
"practice": [
{"task": """A table shows enzyme activity at pH 2 (5 units), 4 (20), 6 (45), 8 (30) and 10 (10). Describe the relationship and estimate activity at pH 7.""",
"answer": """Activity increases from pH 2 to about pH 6 (peak), then decreases: a non-linear relationship with an optimum near pH 6. Estimate at pH 7: between 45 and 30, about 37-38 units (assuming a roughly linear change between points)."""},
{"task": """A graph's y-axis is labeled "Population (x 1,000)" and a point is at 35. What's the population? What mistake do students commonly make here?""",
"answer": """35,000. Students often report 35 by ignoring the scale factor in the axis label."""},
{"task": """Figure 1 shows that plants with more light grew taller. A student concludes that light causes all plants to grow taller. Evaluate this conclusion.""",
"answer": """It overgeneralizes. The data show a relationship for the plants tested under those conditions; it doesn't show the relationship holds for all plants or all light levels (very intense light might harm plants). Without a controlled experiment, causation is also uncertain. A correct ACT answer stays within the data."""}
],
"sources": [
["ACT: Science test description", "https://www.act.org/"],
["Khan Academy: Reading and interpreting data", "https://www.khanacademy.org/math/statistics-probability"],
["Understanding Science (UC Berkeley Museum of Paleontology)", "https://undsci.berkeley.edu/"],
["OpenStax: Free science textbooks", "https://openstax.org/subjects/science"]
]
},

"Experiments: design, variables and controls": {
"deeper": """Research summary passages describe one or more experiments. Questions test whether you understand how experiments work.

Key vocabulary:
- Independent variable: what the experimenter deliberately changes (e.g., temperature).
- Dependent variable: what's measured in response (e.g., reaction rate).
- Controlled variables (constants): conditions kept the same to make the comparison fair (e.g., amount of reactant, container size).
- Control group: a group that doesn't receive the treatment, for comparison.
- Hypothesis: a testable prediction.
- Trials and replication: repeated measurements reduce the effect of random error.
- Sample size: larger samples give more reliable results.

Experimental design questions:
- "Which variable was held constant in Experiment 2?" Look for what stays the same across trials.
- "Why did the researchers include Trial 5?" Often a control.
- "How did Experiment 2 differ from Experiment 1?" Compare procedures; usually only one variable changes.
- "Which experiment would best test whether...?" Choose a design changing only the variable of interest while controlling others.
- "If the researchers had used X instead, what would happen?" Use the data trends to predict.
- "Which result would support the hypothesis?" Match the predicted direction.

Strategies:
- Read the procedure, then summarize each experiment in one line: "Exp 1: varied temperature, measured time to dissolve."
- Note what changed and what stayed the same.
- Connect experiments: experiments often build on each other.

Measurement and error:
- Precision vs accuracy: precise measurements are consistent; accurate ones are close to the true value.
- Systematic error (a miscalibrated scale) vs random error (natural variation).
- Data that conflict with a trend may indicate error or need more trials.

Scientific reasoning standards: conclusions should follow from data; correlation doesn't establish causation without controlled experiments; results should be reproducible.""",
"practice": [
{"task": """Students test how salt concentration affects the boiling point of water. They use 500 mL of water in identical pots and heat on the same burner, with 0, 10, 20 and 30 g of salt. Identify the independent, dependent and controlled variables and the control.""",
"answer": """Independent: amount of salt (0, 10, 20, 30 g). Dependent: boiling point. Controlled: water volume (500 mL), pot type, burner. Control: 0 g salt."""},
{"task": """A study finds plants given fertilizer A grew more than plants given fertilizer B. But plants with A were also placed near a sunny window. What's wrong, and how would you fix it?""",
"answer": """Sunlight is a confounding variable: the difference could be due to light, not fertilizer. Fix: place all plants in the same location and conditions (or randomize location), changing only the fertilizer type. Use multiple plants per group."""},
{"task": """Which design best tests whether caffeine affects heart rate? A) Measure heart rates of coffee drinkers and non-drinkers. B) Randomly assign people to drink caffeinated or decaffeinated coffee and measure heart rate before and after. C) Ask people how their heart feels after coffee. D) Measure one person's heart rate after coffee.""",
"answer": """B. Random assignment, a control (decaf), measurement before and after and objective data allow a causal conclusion. A is observational (confounded), C is subjective, D has a sample of one."""}
],
"sources": [
["Understanding Science (UC Berkeley): How science works", "https://undsci.berkeley.edu/"],
["Khan Academy: The scientific method and experimental design", "https://www.khanacademy.org/science/biology"],
["Science Buddies: Variables in your science fair project", "https://www.sciencebuddies.org/science-fair-projects/science-fair/variables"],
["ACT: Science test description", "https://www.act.org/"]
]
},

"Conflicting viewpoints": {
"deeper": """The conflicting viewpoints passage presents two or more scientists' or students' explanations of a phenomenon. It's the most reading-heavy science passage, and it tests your ability to compare hypotheses.

Structure: an introduction describing a phenomenon (for example, why dinosaurs went extinct, or how the Moon formed), then two to four viewpoints (Scientist 1, Scientist 2, Student 1, Hypothesis A, etc.), each with claims and supporting evidence.

Strategy:
1. Read the introduction to understand the phenomenon and any facts everyone agrees on.
2. Read Viewpoint 1 and summarize its main claim in a few words.
3. Read Viewpoint 2 and summarize; note how it differs from Viewpoint 1.
4. Repeat for additional viewpoints.
5. Create a quick comparison: points of agreement, points of disagreement.
6. Answer questions, returning to the relevant viewpoint.
Some students answer questions about one viewpoint immediately after reading it, then do comparison questions.

Question types:
- Main idea of a viewpoint: "Scientist 1's hypothesis is that..."
- Supporting or weakening evidence: "Which finding would most strengthen Scientist 2's view?" Pick evidence consistent with that viewpoint's claim and its specific mechanism.
- Agreement: "Both scientists would agree that..." Look for statements in the introduction or shared assumptions.
- Prediction: "Based on Student 3's explanation, what would happen if...?"
- Comparison: "How does Scientist 1's view differ from Scientist 2's?"

Important: you don't need to decide which viewpoint is correct, and your own knowledge doesn't matter. Answer according to each viewpoint's logic, even if the viewpoint is scientifically outdated.

Common traps: confusing viewpoints (keep notes), choosing an answer that supports the wrong scientist and choosing evidence that's true but irrelevant.

This passage type mirrors real science: competing hypotheses are tested against evidence, and scientific explanations change when new evidence emerges.""",
"practice": [
{"task": """Scientist 1: The Moon formed from debris after a Mars-sized body collided with early Earth. Scientist 2: The Moon formed elsewhere and was captured by Earth's gravity. Which finding would most support Scientist 1?""",
"answer": """A finding that Moon rocks have oxygen isotope ratios nearly identical to Earth's rocks. If the Moon formed from Earth's debris, compositions should be similar; if captured from elsewhere, they'd likely differ. (This is a real finding that supports the giant-impact hypothesis.)"""},
{"task": """Student 1 says a ball falls faster because it's heavier; Student 2 says all objects fall at the same rate without air resistance. Which observation weakens Student 1's view?""",
"answer": """A heavy and a light ball, dropped together in a vacuum (or with negligible air resistance), hit the ground at the same time. That directly contradicts the claim that heavier objects fall faster."""},
{"task": """Why should students not use their own scientific knowledge to answer conflicting viewpoints questions?""",
"answer": """Questions ask what each viewpoint claims, would predict or would be supported by, according to that viewpoint's logic. Even if a viewpoint is scientifically wrong, the question tests your ability to reason within it. Using outside knowledge can lead you to pick the "true" answer rather than the one that answers the question."""}
],
"sources": [
["ACT: Science test description", "https://www.act.org/"],
["Understanding Science (UC Berkeley): Testing ideas", "https://undsci.berkeley.edu/"],
["NASA Science: Earth's Moon formation", "https://science.nasa.gov/moon/"],
["Khan Academy: Science", "https://www.khanacademy.org/science"]
]
},

"Science reasoning and data relationships": {
"deeper": """The hardest ACT Science questions require combining information across figures, reasoning about patterns and applying scientific concepts.

Combining figures: when a question uses two figures, identify the shared variable that links them. Example: Figure 1 shows temperature vs depth in a lake; Figure 2 shows dissolved oxygen vs temperature. To find oxygen at 10 m depth, use Figure 1 to find temperature at 10 m, then Figure 2 for oxygen at that temperature.

Mathematical relationships:
- Direct proportion: y doubles when x doubles (y = kx), a straight line through the origin.
- Inverse proportion: y halves when x doubles (y = k/x).
- Exponential: constant ratio change (bacteria doubling).
- Linear with intercept: y = mx + b.
Recognizing these helps predict values.

Basic calculations: averages, percent change, rates (change in y / change in x) and ratios. The ACT Science section doesn't allow calculators, so keep calculations simple and estimate.

Science concepts that sometimes appear:
- Biology: cells, photosynthesis and respiration, genetics (Punnett squares), ecosystems, enzymes.
- Chemistry: states of matter, density (mass/volume), solutions and concentration, acids and bases (pH), reaction rates, the periodic table basics.
- Physics: speed, velocity and acceleration, forces, energy, waves, circuits (V = IR).
- Earth and space science: rock cycle, weather and climate, plate tectonics, the solar system.
A few minutes reviewing core concepts helps on the occasional knowledge question.

Hypothetical scenarios: "If a sixth trial were conducted at 60 degrees..." Use the trend in the data to predict.

Reasoning about evidence: does the data support, contradict or not address a claim? "Not address" is a common correct answer when the data doesn't include the relevant variable.

Graph translation: match a description of data to a graph shape (increasing linear, decreasing, curve leveling off). Pay attention to which variable is on which axis.""",
"practice": [
{"task": """Figure 1: altitude 0 km = 15 C, 2 km = 2 C, 4 km = -11 C. Figure 2: at 15 C, water vapor capacity is 13 g/kg; at 2 C, 4.5 g/kg; at -11 C, 1.6 g/kg. What's the capacity at 2 km?""",
"answer": """Use Figure 1: 2 km corresponds to 2 C. Use Figure 2: at 2 C capacity is 4.5 g/kg. The shared variable, temperature, links the two figures."""},
{"task": """Data: when mass doubles from 2 kg to 4 kg, acceleration (with the same force) falls from 6 m/s^2 to 3 m/s^2. What relationship is this, and what acceleration would 8 kg give?""",
"answer": """Inverse proportion (a = F/m, consistent with Newton's second law). Doubling mass halves acceleration: 8 kg gives 1.5 m/s^2."""},
{"task": """A study measured plant growth at different light levels but kept temperature constant at 22 C. Does the study support the claim "plants grow fastest at 30 C"?""",
"answer": """No: the study doesn't address temperature effects because temperature wasn't varied. The data neither supports nor contradicts the claim. Recognizing that data doesn't address a claim is an important reasoning skill."""}
],
"sources": [
["Khan Academy: Physics, chemistry and biology", "https://www.khanacademy.org/science"],
["OpenStax: Free science textbooks", "https://openstax.org/subjects/science"],
["PhET Interactive Simulations (University of Colorado Boulder)", "https://phet.colorado.edu/"],
["ACT: Science test description", "https://www.act.org/"]
]
},

"Science section strategy and pacing": {
"deeper": """The optional Science section has 40 questions in 40 minutes: one minute per question including reading. Strategy determines scores as much as knowledge.

Passage types and recommended approach:
- Data representation (figures and tables with short text): go straight to the questions; read figures as needed. Fastest passages.
- Research summaries (one or more experiments): skim the purpose and procedures, note what varies, then answer.
- Conflicting viewpoints: read more carefully; summarize each viewpoint. Many students do this passage last because it takes longest.

Pacing:
- Budget about 6 to 7 minutes per passage, with 1 to 2 minutes left for review.
- Since passages vary in difficulty, consider doing data-heavy passages first and the conflicting viewpoints passage last (on the online test you can navigate within the section; on paper you can skip and return).
- Don't over-read: you don't need to understand everything in a passage; you need what the questions ask.

Question-first habits:
- Look for the figure or experiment the question names.
- Underline key words (higher, lower, increased, Experiment 2, Table 1).
- Answer easy lookup questions immediately; flag and return to harder reasoning questions.

Elimination: wrong choices often contradict the data, reverse a trend or answer about the wrong variable. "Yes/no, because" questions: decide yes or no, then check the reason matches the data.

Stamina: Science comes after three other sections. Practice full-length tests with Science to build endurance; take the short break seriously (water, snack).

Improving scores: Science scores often rise quickly with practice because the test is about reasoning patterns. Use official practice tests, log errors by type (lookup, interpolation, experimental design, viewpoint comparison) and focus on the most frequent error type.""",
"practice": [
{"task": """A student scores 22 on Science and always runs out of time on the last two passages. Diagnose likely causes and propose fixes.""",
"answer": """Likely causes: reading passages fully before questions, spending too long on conflicting viewpoints early or getting stuck on hard questions. Fixes: go to questions first on data passages; skim experiments; do conflicting viewpoints last; 6.5-minute checkpoints per passage; flag hard questions; fill in every answer."""},
{"task": """Write a one-line summary for an experiment: researchers measured how fast sugar dissolves in water at 10, 30, 50 and 70 C, using 5 g sugar and 100 mL water each time.""",
"answer": """"Exp 1: varied water temp (10-70 C); measured dissolving time; kept sugar (5 g) and water (100 mL) constant." """},
{"task": """Why can a student who's not strong in science still score well on ACT Science?""",
"answer": """Most questions test reading data and reasoning about experiments rather than memorized facts. With strategies (go to the figure, identify variables, follow trends, compare viewpoints), students can answer most questions using only the information given. Only a few questions require outside knowledge."""}
],
"sources": [
["ACT: Science test description and practice", "https://www.act.org/content/act/en/students-and-parents/high-school-success/testing-advice-for-the-act.html"],
["Khan Academy: Science", "https://www.khanacademy.org/science"],
["Understanding Science (UC Berkeley)", "https://undsci.berkeley.edu/"],
["PhET Interactive Simulations", "https://phet.colorado.edu/"]
]
},

"Integrating essential skills and modeling": {
"deeper": """ACT Math reports Integrating Essential Skills (problems that combine foundational skills such as rates, percents, proportional reasoning, area and averages in multi-step contexts) and Modeling (questions that represent real situations mathematically, which ACT tags across content areas).

Integrating essential skills: these problems look like word problems from earlier grades but combine several steps. Example: "A store marks up wholesale cost by 40%, then sells at 15% off. If the wholesale cost is $50, what's the profit?" Steps: 50 x 1.4 = 70; 70 x 0.85 = 59.50; profit = 9.50.

The modeling cycle (from the Common Core and GAIMME report by COMAP and SIAM):
1. Identify the problem and variables.
2. Make assumptions and choose a mathematical representation (equation, function, graph, table).
3. Compute.
4. Interpret the results in context.
5. Validate: does the answer make sense?
6. Report.

Common modeling contexts:
- Linear models: constant rate of change (cost per item, speed).
- Exponential models: constant percent change (population growth, compound interest, depreciation, half-life).
- Quadratic models: projectile motion, area optimization.
- Geometric models: area and volume in real settings.
- Statistical models: lines of best fit for prediction.

Interpreting parameters: in P(t) = 2000(1.03)^t, 2000 is the initial value and 1.03 means 3% growth per period. In h(t) = -16t^2 + 64t + 5, 5 is the initial height in feet and the vertex gives the maximum height.

Reasonableness checks: a person's walking speed isn't 50 mph; a percentage greater than 100% may be impossible in context; time can't be negative.

Multi-step strategies:
- Write down the given information and what's asked.
- Draw a diagram or table.
- Break the problem into parts and label intermediate results with units.
- Check the units of the final answer.""",
"practice": [
{"task": """A car rental costs $35 per day plus $0.20 per mile. Write a model for a 3-day rental of m miles. If the budget is $150, what's the maximum mileage?""",
"answer": """C = 3(35) + 0.20m = 105 + 0.20m. 105 + 0.20m <= 150; 0.20m <= 45; m <= 225 miles."""},
{"task": """A town's population is 12,000 and grows 2.5% per year. Write the model and estimate the population in 10 years.""",
"answer": """P(t) = 12,000(1.025)^t. P(10) = 12,000 x 1.025^10, about 12,000 x 1.28 = about 15,360."""},
{"task": """A ball's height is h(t) = -16t^2 + 48t + 6 (feet, seconds). Find the max height and when it occurs. Interpret 6.""",
"answer": """t = -48/(2 x -16) = 1.5 s. h(1.5) = -36 + 72 + 6 = 42 feet. 6 is the initial height (feet) when the ball is released."""}
],
"sources": [
["COMAP and SIAM: GAIMME report on mathematical modeling", "https://www.siam.org/publications/reports/guidelines-for-assessment-and-instruction-in-mathematical-modeling-education/"],
["Common Core State Standards: Modeling (high school)", "https://www.thecorestandards.org/Math/Content/HSM/"],
["Khan Academy: Modeling with functions", "https://www.khanacademy.org/math/algebra2"],
["ACT: Mathematics test description", "https://www.act.org/"]
]
},

"Math traps, calculator use and pacing": {
"deeper": """Most points lost on ACT Math are lost to traps, not to lack of knowledge. Recognize them and build habits to avoid them.

Common traps:
- Answering the wrong question: solving for x when asked for 3x, the perimeter when asked for area or the original price when asked for the discount.
- Partial answers: answer choices include intermediate results.
- Sign errors with negatives, especially distributing and subtracting.
- Units: minutes vs hours, inches vs feet, square units vs units.
- Assumptions about figures: "not drawn to scale" means don't estimate from the picture.
- Percent bases: percent of what?
- Squaring sums: (a + b)^2 is not a^2 + b^2.
- "Which of the following must be true/could be true" questions: test multiple cases.

Habits that prevent traps:
1. Underline what the question asks for.
2. Write out steps; don't do multi-step work in your head.
3. After solving, reread the question.
4. Check for reasonableness (estimate).
5. Use the answer choices: they show the form and size of the answer.

Calculator use:
- An approved calculator is allowed on the Math section only. ACT prohibits calculators with computer algebra systems (CAS) such as the TI-89 and TI-Nspire CAS, among others; check ACT's current calculator policy before test day.
- Many questions are faster without a calculator. Use it for arithmetic, checking and graphing.
- Graphing calculators can find intersections, zeros and maxima, and evaluate functions quickly.
- Know your calculator: practice with the one you'll use. Check mode (degrees/radians) and fresh batteries.
- On the online test, check whether a built-in calculator is provided and practice with it.

Pacing:
- 45 questions in 50 minutes.
- Questions generally increase in difficulty, so move quickly through early questions (aim for about 20 minutes on questions 1-25) to save time for later ones.
- Use the two-pass strategy: answer what you can, flag time-consuming ones.
- Spend no more than about 2 minutes on any question on the first pass.

Alternative methods:
- Backsolving: test answer choices in the problem.
- Picking numbers: substitute simple values for variables.
- Estimation and elimination.""",
"practice": [
{"task": """If 4x - 7 = 21, what is 2x + 3? A student answers 7. What happened?""",
"answer": """4x = 28, x = 7. The question asks for 2x + 3 = 17. The student solved for x and stopped: a "wrong question" trap. Habit: underline what's asked."""},
{"task": """"If n is an integer, which must be odd? A) 2n B) n + 1 C) 2n + 1 D) n^2" Use picking numbers.""",
"answer": """Try n = 2: 2n = 4 (even), n + 1 = 3, 2n + 1 = 5, n^2 = 4 (even). Try n = 3: n + 1 = 4 (even). Only C is odd for both: 2n + 1 is always odd."""},
{"task": """List three questions where solving without a calculator is faster than with one.""",
"answer": """(1) Exponent rules (simplify x^3 x^5). (2) Exact trig values (sin 30). (3) Simple algebra or number properties (if 3x = 12, what's 6x?). Mental math and algebra are faster; calculators help with messy arithmetic and graphing."""}
],
"sources": [
["ACT: Testing advice (calculator policy summary)", "https://www.act.org/content/act/en/students-and-parents/high-school-success/testing-advice-for-the-act.html"],
["ACT: Mathematics test description", "https://www.act.org/"],
["Desmos graphing calculator (free practice)", "https://www.desmos.com/calculator"],
["Khan Academy: Math", "https://www.khanacademy.org/math"]
]
},

"The optional Writing test": {
"deeper": """The ACT Writing test is an optional 40-minute essay. Some colleges and scholarship programs recommend or require it; many don't. Check your colleges' policies.

The task: you read a short prompt about a contemporary issue followed by three perspectives. You write an essay that:
- States your own perspective on the issue (which may agree with one of the given perspectives, partly agree or be your own).
- Analyzes the relationship between your perspective and at least one other perspective.
- Develops and supports your ideas with reasoning and examples.
- Organizes ideas clearly and logically.
- Communicates effectively in standard written English.

Scoring: two trained readers score the essay from 1 to 6 in four domains: Ideas and Analysis, Development and Support, Organization, and Language Use and Conventions. Domain scores are combined into a Writing score from 2 to 12.

What high-scoring essays do:
- Thesis: a clear, nuanced position that engages the complexity of the issue (not just "Perspective One is right").
- Analysis: examine assumptions, implications and limitations of perspectives, and explain where they're strong or weak.
- Development: support claims with specific reasoning and examples (from history, current events, literature, personal experience); explain how each example supports the claim.
- Counterarguments: address a competing perspective and explain why your position holds.
- Organization: logical progression with clear transitions; introduction, body paragraphs (each with a clear focus) and conclusion.
- Language: varied sentence structure, precise word choice and few errors.

A time plan for 40 minutes:
- 5-8 minutes: read the prompt and perspectives, decide your position and outline (thesis, two or three body points with examples, counterargument).
- 25-30 minutes: write.
- 3-5 minutes: proofread.

A useful structure:
1. Introduction: context and thesis.
2. Body 1: your strongest reason with an example.
3. Body 2: a second reason, or analysis of another perspective.
4. Body 3: counterargument and rebuttal.
5. Conclusion: implications.

Practice: write timed essays on official ACT sample prompts, then score them against the official rubric.""",
"practice": [
{"task": """Given a prompt about whether schools should replace textbooks with digital devices, write a nuanced thesis.""",
"answer": """Example: "Digital devices can make learning more flexible and current, but replacing textbooks entirely would deepen inequities for students without reliable internet and could reduce focused reading; schools should adopt a blended approach that uses technology purposefully while protecting access and deep reading." This takes a position and engages complexity."""},
{"task": """List what each scoring domain evaluates.""",
"answer": """Ideas and Analysis: quality of your perspective and analysis of other perspectives. Development and Support: reasoning and examples that support claims. Organization: logical structure and transitions. Language Use and Conventions: clarity, word choice, sentence variety and grammar."""},
{"task": """Rewrite this weak example paragraph to strengthen it: "For example, technology is good. My friend uses an iPad. So schools should use them." """,
"answer": """"Consider how adaptive learning software adjusts problems to a student's level. When my school piloted a math program on tablets, students who had struggled received immediate feedback and targeted practice, and the class's quiz averages rose. This illustrates that technology's value lies not in the device itself but in how it personalizes instruction, which supports a purposeful, not wholesale, adoption." The revision adds specific detail and explains how the example supports the claim."""}
],
"sources": [
["ACT: Technical Manual (Writing test scoring)", "https://www.act.org/content/dam/act/unsecured/documents/ACT_Technical_Manual.pdf"],
["UNC Writing Center: Argument and thesis statements", "https://writingcenter.unc.edu/tips-and-tools/thesis-statements/"],
["Purdue OWL: Argumentative essays", "https://owl.purdue.edu/"],
["ACT: Free practice materials", "https://www.act.org/content/act/en/students-and-parents/high-school-success/testing-advice-for-the-act.html"]
]
},

"Registration, accommodations and test day": {
"deeper": """Logistics shouldn't cost you points. Plan them early. Always confirm current details at act.org, because dates, fees and policies change.

Registration:
- Create a MyACT account and register for a national test date before the regular deadline (typically about five weeks before the test); late registration costs more.
- Choose whether to add Science and Writing. Choose online or paper testing where available.
- Upload an acceptable photo; it's printed on your admission ticket.
- Choose up to four free score report recipients at registration (additional reports cost extra). Some students wait to send scores until they see them.
- Many states and districts offer the ACT free during the school day.

Fee waivers: available to eligible students (often based on eligibility for free or reduced-price lunch); ask your school counselor. A fee waiver can cover registration and offers additional benefits such as score reports.

Accommodations and supports:
- Students with documented disabilities can request accommodations such as extended time, large print, breaks, a reader or a separate room. Requests are typically submitted through the school with documentation, and approval takes time, so request early.
- English learners may be eligible for supports such as extended time, a word-to-word bilingual glossary, test directions in their native language or a separate setting.
- Students whose school administers the ACT should work with the school's test coordinator.

Test day checklist:
- Admission ticket and acceptable photo ID.
- Approved calculator with fresh batteries (and backup).
- Sharpened No. 2 pencils (no mechanical pencils) and an eraser for paper tests.
- Watch without alarms or internet (no smartwatches).
- Snack and water for the break.
- Arrive early (by the reporting time on your ticket, typically 7:45 a.m. for national paper tests).
- Phones and electronic devices must be turned off and stored; a device that makes noise can lead to dismissal and score cancellation.

The night before: lay out materials, review your error log lightly, sleep 8 or more hours. Research consistently links sleep to memory consolidation and attention.

During the test: follow your pacing plan, fill in every answer, use breaks to reset. If something goes wrong (illness, irregularity), tell the proctor immediately; ACT has procedures for test irregularities.

After the test: multiple-choice scores are typically posted online within a few weeks; Writing scores take longer. You can choose which test date scores to send.""",
"practice": [
{"task": """Create a 4-week countdown plan for logistics before an ACT date.""",
"answer": """Week 4 (or earlier): register before the deadline; request accommodations (ideally months before); check calculator approval; confirm ID. Week 3: decide on score recipients; take a full practice test. Week 2: practice at the same time of day as the test. Week 1: print admission ticket; plan route and arrival time; pack materials; sleep schedule."""},
{"task": """A student with ADHD and a 504 plan wants extended time. What should they do?""",
"answer": """Work with the school counselor or test coordinator to submit an accommodations request to ACT with documentation (diagnosis, history of accommodations used in school, impact on testing) well in advance of the test date. Check ACT's current documentation guidelines and deadlines. Practice with the approved accommodation if granted."""},
{"task": """List five items to bring and three to leave at home.""",
"answer": """Bring: admission ticket, photo ID, approved calculator with spare batteries, No. 2 pencils and eraser (for paper), simple watch, snack and water. Leave (or turn off and store): phone, smartwatch, prohibited calculator (CAS) and any notes or study materials during the test."""}
],
"sources": [
["ACT: User Handbook (registration and policies)", "https://www.act.org/content/dam/act/unsecured/documents/ACT-UserHandbook.pdf"],
["ACT: Technical Manual (accessibility supports and accommodations)", "https://www.act.org/content/dam/act/unsecured/documents/ACT_Technical_Manual.pdf"],
["ACT: Testing advice for test day", "https://www.act.org/content/act/en/students-and-parents/high-school-success/testing-advice-for-the-act.html"],
["National Sleep Foundation: Sleep and teens", "https://www.thensf.org/"]
]
},

"Final review, score goals and retakes": {
"deeper": """The final weeks before the test are about consolidation, not cramming. Then plan your next steps intelligently.

Final two weeks:
- Take one or two full-length timed practice tests at the time of day you'll test.
- Review the error log, retrying missed questions.
- Review high-yield rules (sentence boundaries, commas, agreement, transitions; key formulas; exact trig values; science reasoning steps).
- Reduce study load in the last two days. Light review only; sleep and routines matter more.

Interpreting scores:
- Compare each section to your goal and to your target colleges' middle-50 ranges.
- Use reporting categories to identify specific skills for improvement.
- A Composite in the upper half of a college's middle-50 range or above is generally a strength; below the 25th percentile, consider test-optional policies or a retake.

Retakes:
- Many students take the ACT two or three times. Score increases on retakes are common, particularly with targeted preparation between tests; ACT research has reported that many students who retest increase their Composite.
- Retake when your practice scores show improvement or you've done targeted work. Retaking without preparation tends to produce similar scores.
- Superscoring: since September 2025, ACT's superscore is the average of your highest English, Math and Reading scores across all your attempts, and many colleges consider it. Check each college's policy.
- Score choice: you choose which test dates to send in most cases, but some colleges require all scores.
- ACT has offered section retesting in some settings; check act.org for current availability.

Test-optional considerations: many colleges are test-optional, but some have reinstated testing requirements in recent years (several highly selective colleges announced returns to required testing in 2024 and 2025). Strong scores can also help with merit scholarships, course placement and some state scholarship programs. Check each college's current policy.

Beyond the test: ACT skills (clear writing, careful reading, mathematical reasoning, data interpretation) are college skills. The preparation habits you've built (spaced practice, retrieval, error analysis) will serve you in college courses.

Wellbeing: test anxiety is common. Strategies supported by research include reappraising anxiety as energy, brief expressive writing about worries before the test (Ramirez and Beilock, 2011) and slow breathing. Remember that one test doesn't define your future.""",
"practice": [
{"task": """A student scored English 24, Math 29, Reading 25, Science 27 in September and English 27, Math 27, Reading 26, Science 28 in December. Calculate each Composite and the superscore.""",
"answer": """September: (24 + 29 + 25) / 3 = 26. December: (27 + 27 + 26) / 3 = 26.67, Composite 27. Superscore: best English 27, Math 29, Reading 26: 82 / 3 = 27.33, superscore 27 (Science is not part of the enhanced Composite). Check how each college handles superscores for enhanced ACT scores."""},
{"task": """Should a student with practice scores flat for six weeks retake immediately? Advise.""",
"answer": """Not immediately. Flat practice scores suggest the current approach isn't working. Analyze the error log for patterns, change the study method (targeted rule learning, more timed practice, tutoring or official materials) and retake once practice scores show improvement. Consider whether the current score already meets the target colleges' ranges."""},
{"task": """Describe the Ramirez and Beilock (2011) expressive writing finding and how to apply it.""",
"answer": """Ramirez and Beilock found that students who spent 10 minutes writing about their worries before a high-stakes test performed better than those who didn't, especially highly anxious students, possibly by freeing working memory. Apply: before the test (for example, in the morning), spend a few minutes writing down worries, then set them aside."""}
],
"sources": [
["Ramirez and Beilock, Writing about testing worries boosts exam performance (Science, 2011)", "https://doi.org/10.1126/science.1199427"],
["ACT: User Handbook (superscoring and score reporting)", "https://www.act.org/content/dam/act/unsecured/documents/ACT-UserHandbook.pdf"],
["ACT: Research reports", "https://www.act.org/content/act/en/research.html"],
["Big Future (College Board): College search and admission policies", "https://bigfuture.collegeboard.org/"]
]
},

}
