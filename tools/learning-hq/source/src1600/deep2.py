"""Expert depth for Digital SAT units 4-5 (Conventions and Expression of Ideas, Algebra).
Keys must match lesson titles exactly. Independent prep, not affiliated with or endorsed by the College Board.
Edit freely; merge.py checks every key, exercise and link when you rebuild."""

DEEP = {

"Boundaries: joining and separating clauses": {
"deeper": """Boundaries questions are the most common Standard English Conventions questions on the digital SAT. They test punctuation between and within sentences. Learn a small set of rules and these become fast, reliable points.

Identify clause types first:
- Independent clause (IC): subject + verb, complete thought.
- Dependent clause: begins with a subordinator (because, although, when, which, who) and can't stand alone.
- Phrase: no subject-verb pair (prepositional, participial, appositive).

Joining two independent clauses correctly:
- Period: IC. IC.
- Semicolon: IC; IC.
- Comma + FANBOYS: IC, and IC.
- Colon (when the second explains or elaborates the first): IC: IC.
- Dash (similar to colon in function): IC—IC.
Incorrect: IC, IC (comma splice) or IC IC (run-on).

Transitional adverbs (however, therefore, moreover, consequently, thus, nevertheless, for example, in addition) need a semicolon or period before them when they begin a second independent clause: "The data were incomplete; however, the trend was clear." They take commas when they interrupt a single clause: "The trend, however, was clear."

Colons: what precedes a colon must be an independent clause. Use colons to introduce lists, explanations or examples. Not after "such as," "including" or a verb: "The kit includes: a map" is wrong.

Commas with nonessential elements: pairs of commas (or dashes or parentheses) around nonessential elements; match the pair. No commas around essential elements.

No punctuation:
- Between subject and verb, even long subjects.
- Between verb and object.
- Between a noun and an essential modifier.
- Before or after a preposition when no other rule applies.
The SAT frequently tests "no punctuation" as the correct answer. If no rule requires punctuation, choose none.

Titles and names: "the biologist Rachel Carson" (no commas, essential) vs "Rachel Carson, a biologist, wrote..." (nonessential appositive).

Introductory elements: comma after introductory dependent clauses and long phrases.

Supplements: semicolons can separate list items that contain internal commas.

Approach: on every boundaries question, find the subject and verb on each side of the blank; decide whether each side is independent; then pick the punctuation that matches.""",
"practice": [
{"task": """Choose: "In 1928, Alexander Fleming noticed mold killing bacteria in a petri dish ____ this observation led to the development of penicillin." A) dish, B) dish; C) dish D) dish, and,""",
"answer": """B. Two independent clauses need a semicolon (or period, or comma + FANBOYS). A is a comma splice, C a run-on, D has an extra comma after "and." """},
{"task": """Choose: "The novel's protagonist ____ a young woman navigating 1920s Harlem ____ was inspired by the author's own experiences." A) , ... , B) ... , C) , ... (none) D) (none) ... (none)""",
"answer": """A: "The novel's protagonist, a young woman navigating 1920s Harlem, was inspired..." The appositive is nonessential, so it needs a matching pair of commas. D would be wrong because there would be no separation; B and C mismatch."""},
{"task": """Fix: "Researchers studied three species: including tigers, leopards and jaguars." """,
"answer": """"Researchers studied three species, including tigers, leopards and jaguars." or "Researchers studied three species: tigers, leopards and jaguars." Don't use a colon before "including." """}
],
"sources": [
["College Board: How the SAT is structured (Standard English Conventions)", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["UNC Writing Center: Commas and semicolons", "https://writingcenter.unc.edu/tips-and-tools/commas/"],
["Purdue OWL: Punctuation", "https://owl.purdue.edu/"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"]
]
},

"Form, structure and sense": {
"deeper": """Form, Structure and Sense questions test grammar inside sentences: agreement, verb forms, pronouns, modifiers, plurals and possessives.

Subject-verb agreement:
- Find the true subject; ignore prepositional phrases and interrupting clauses. "The collection of essays [is] ..."
- Compound subjects with "and" are plural; with "or/nor" agree with the nearer subject.
- Indefinite pronouns: each, every, either, neither, everyone are singular.
- Collective nouns (team, committee, group) usually singular.
- Inverted sentences: "Among the findings [were] two surprises."

Pronoun-antecedent agreement:
- "The company announced its earnings," not "their."
- Pronoun case: "between you and me"; "She and I."
- Clear antecedents.

Verb tense and form:
- Consistency with surrounding sentences (watch for time markers like "in 1850," "currently," "has since").
- Perfect tenses for sequence.
- Correct forms: "had begun," not "had began."
- Finite verbs: a sentence needs a main verb. The SAT often tests choices like "being," "to be" or "having been" where a main verb ("was") is required. If the sentence lacks a main verb, choose the conjugated form.

Possessives and plurals:
- Singular possessive: scientist's. Plural possessive: scientists'. Irregular: children's.
- Its (possessive) vs it's (it is); their vs they're.
- The SAT often pairs plural/possessive choices: "the researchers' findings" (findings belonging to multiple researchers).

Modifiers:
- An introductory phrase must be followed by the noun it modifies: "Born in 1867, Marie Curie..." not "Born in 1867, the Nobel Prize was awarded..."
- Dangling modifier questions show up often: choose the answer that puts the correct subject right after the comma.

Method: identify the subject (or antecedent) and the grammatical role of the blank; check number, tense and form; plug in your answer.""",
"practice": [
{"task": """Choose: "Each of the newly discovered exoplanets ____ an orbit shorter than Mercury's." A) have B) has C) are having D) having""",
"answer": """B. "Each" is singular, so "has." D (having) isn't a finite verb, leaving the sentence without a main verb."""},
{"task": """Choose: "Having studied the migration patterns for a decade, ____." A) the data revealed a surprising trend B) a surprising trend was revealed by the data C) biologist Ana Torres revealed a surprising trend D) a surprising trend emerged""",
"answer": """C. The introductory phrase "Having studied..." must modify the person who studied (Ana Torres). The others create dangling modifiers."""},
{"task": """Choose: "The two ____ findings contradicted earlier studies." A) researcher's B) researchers' C) researchers D) researcher""",
"answer": """B. "Two researchers" is plural, and the findings belong to them, so the plural possessive "researchers'." """}
],
"sources": [
["College Board: How the SAT is structured", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["Purdue OWL: Grammar", "https://owl.purdue.edu/"],
["UNC Writing Center: Tips and tools", "https://writingcenter.unc.edu/tips-and-tools/"],
["Khan Academy: Grammar", "https://www.khanacademy.org/humanities/grammar"]
]
},

"Transitions": {
"deeper": """Transitions questions ask which transition most logically completes the text. They're part of Expression of Ideas and are among the most learnable SAT question types.

The method:
1. Read the sentence before the blank and the sentence containing it (sometimes the whole passage).
2. Determine the relationship between the ideas before choosing.
3. Choose the transition expressing that relationship.

Relationships and transitions:
- Contrast: however, nevertheless, nonetheless, by contrast, on the other hand, conversely, still, yet, even so, instead.
- Addition/continuation: moreover, furthermore, additionally, in addition, also, likewise, similarly.
- Cause and effect / result: therefore, thus, consequently, as a result, accordingly, hence.
- Example: for example, for instance, specifically.
- Emphasis/clarification: in fact, indeed, that is, in other words.
- Sequence/time: then, subsequently, afterward, meanwhile, finally, previously, later.
- Concession: granted, admittedly, of course.
- Conclusion/summary: in sum, ultimately, overall.

Subtle distinctions the SAT tests:
- "Instead" replaces one thing with another (not general contrast).
- "Similarly" requires parallel situations.
- "Specifically" narrows a general statement to a particular detail.
- "In fact" strengthens or corrects with stronger information.
- "Meanwhile" signals simultaneous events (or a shift to a different situation at the same time).
- "Still/nevertheless" means despite what was said.
- "For example" requires an instance of a general claim.

Elimination trick: if two choices mean the same thing (for instance, "therefore" and "consequently"), they can't both be right on a single-answer question. Look at the remaining relationship.

Sentence-level check: transitions like "however" need correct punctuation when joining clauses, but on SAT Transitions questions the punctuation is usually fixed; focus on logic.""",
"practice": [
{"task": """"Early models predicted that the glacier would retreat slowly. ____, satellite data from 2020 showed it had lost twice as much ice as expected." A) Similarly B) However C) For example D) Therefore""",
"answer": """B. The data contradicts the prediction (contrast)."""},
{"task": """"The city invested in protected bike lanes. ____, bicycle commuting rose 40 percent over the next five years." A) Nevertheless B) For instance C) Subsequently D) In contrast""",
"answer": """C, Subsequently (sequence in time, implying a result). "As a result" would also fit if offered. "Nevertheless" implies contrast, which doesn't fit."""},
{"task": """"Many desert plants store water in their tissues. ____, the saguaro cactus can hold hundreds of gallons after a heavy rain." Choose and explain.""",
"answer": """"For example." The second sentence gives a specific instance of the general claim about desert plants storing water."""}
],
"sources": [
["College Board: How the SAT is structured (Expression of Ideas)", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["UNC Writing Center: Transitions", "https://writingcenter.unc.edu/tips-and-tools/transitions/"],
["Purdue OWL: Transitional devices", "https://owl.purdue.edu/"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"]
]
},

"Rhetorical synthesis": {
"deeper": """Rhetorical synthesis questions give a bulleted list of notes and a goal: "The student wants to emphasize a similarity between the two studies. Which choice most effectively uses relevant information from the notes to accomplish this goal?"

The key insight: these questions are about the goal, not the notes. Every answer choice is usually accurate according to the notes. Only one accomplishes the stated goal.

Method:
1. Read the question's goal first and underline its key words (emphasize a difference, introduce the research to an unfamiliar audience, present the study's findings, explain a term, specify the year, compare two things).
2. Skim the notes for context.
3. Evaluate each choice only against the goal. Eliminate choices that don't do what's asked, even if they're accurate and well-written.

Common goals and what they require:
- "Emphasize a similarity" requires both items and what they share (e.g., "Both X and Y...").
- "Emphasize a difference" requires both items and a contrast ("While X..., Y...").
- "Introduce [a person or work] to an audience unfamiliar with it" requires identifying information (who/what it is): "Chimamanda Ngozi Adichie, a Nigerian novelist, ..."
- "Present the study's methodology" requires how the study was done, not results.
- "Make a generalization about [topic]" requires a broad statement, not a specific example.
- "Specify a date/location" requires that detail.

Traps:
- Choices that include the right topic but not the goal's focus (e.g., describing only one of two items when comparison is required).
- Choices that include more detail but miss the goal.
- Choices that assume the audience knows things when the goal says "unfamiliar audience."

Speed: these can be among the fastest questions once you read the goal first; you often don't need to study all the notes.""",
"practice": [
{"task": """Notes: Frida Kahlo (1907-1954) was a Mexican painter. She painted many self-portraits. Diego Rivera (1886-1957) was a Mexican muralist. He painted large public murals. Goal: emphasize a difference in the artists' work. Write the best sentence.""",
"answer": """"While Frida Kahlo is known for her many self-portraits, Diego Rivera painted large public murals." It includes both artists and contrasts their work. A sentence like "Kahlo and Rivera were both Mexican artists" emphasizes a similarity."""},
{"task": """Goal: "introduce the novel Things Fall Apart to an audience unfamiliar with it." Which is best? A) Things Fall Apart portrays Okonkwo's downfall. B) Chinua Achebe's 1958 novel Things Fall Apart depicts life in an Igbo village during British colonization. C) Okonkwo is the protagonist. D) The book was widely read.""",
"answer": """B. It identifies the author, date, genre and subject, introducing the work to someone unfamiliar. A and C assume familiarity with the characters; D is vague."""},
{"task": """Why can choices in rhetorical synthesis questions be accurate but wrong?""",
"answer": """All choices may use true information from the notes, but the question asks which one accomplishes a specific goal. Accuracy is necessary but not sufficient: the right choice must do exactly what the goal requires (compare, introduce, emphasize, specify)."""}
],
"sources": [
["College Board: How the SAT is structured (Expression of Ideas)", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"],
["UNC Writing Center: Audience", "https://writingcenter.unc.edu/tips-and-tools/audience/"],
["Khan Academy: SAT prep", "https://www.khanacademy.org/test-prep"]
]
},

"Conventions and expression: putting it together": {
"deeper": """Expert test takers recognize question types instantly and apply the right rule. Here's a synthesis of the Conventions and Expression of Ideas domains.

Fast question-type recognition:
- Choices differ in punctuation only: Boundaries. Find independent clauses; check pairs; remember "no punctuation" can be correct.
- Choices differ in verb form or pronoun: Form, Structure and Sense. Find subject or antecedent; check tense and finite verbs.
- Choices differ in possessive/plural: possessives rule.
- Choices are transition words: Transitions. Decide the relationship.
- Question gives notes and a goal: Rhetorical synthesis. Read the goal first.

Order on the test: within each Reading and Writing module, questions are grouped roughly by type, with Conventions near the end (after Craft and Structure and Information and Ideas) and Expression of Ideas questions following. Many students answer Conventions questions quickly to bank time.

Accuracy habits:
- Read the full sentence, including after the blank.
- Check both ends of nonessential elements.
- Don't choose by ear; apply rules.
- If two choices are grammatically equivalent, they're probably both wrong.
- After choosing, reread the sentence with your answer.

Common combined traps:
- A choice fixes punctuation but uses a non-finite verb ("being").
- Colons after incomplete clauses.
- Commas separating subject and verb in long sentences.
- "Its/it's" and "their/there/they're."

Building automaticity: practice short timed sets (10 Conventions questions in 6 minutes), log rules missed and drill those rules. Aim for near-perfect accuracy on Conventions, since they're rule-based and predictable.""",
"practice": [
{"task": """Identify the type and answer: "The Great Barrier Reef, the world's largest coral reef system ____ is visible from space." A) system B) system, C) system; D) system—""",
"answer": """Boundaries (nonessential appositive). B: the opening comma after "Reef" must be matched by a closing comma after "system." D's dash mismatches the comma."""},
{"task": """Identify and answer: "Ancient Egyptians ____ papyrus to make paper, boats and sandals." A) using B) to use C) used D) having used""",
"answer": """Form, Structure and Sense (finite verb). C, "used." The others leave the sentence without a main verb."""},
{"task": """Create a 2-week drill plan for Conventions.""",
"answer": """Days 1-3: Boundaries (sentence joining, semicolons, colons, nonessential elements) with 15 questions per day. Days 4-6: agreement and verb forms. Days 7-8: possessives and pronouns, modifiers. Days 9-10: Transitions and Rhetorical synthesis. Days 11-12: mixed timed sets. Days 13-14: error-log review and retry missed questions."""}
],
"sources": [
["College Board: How the SAT is structured", "https://satsuite.collegeboard.org/sat/whats-on-the-test/structure"],
["College Board: SAT Suite Question Bank", "https://satsuitequestionbank.collegeboard.org/"],
["Purdue OWL: Grammar and punctuation", "https://owl.purdue.edu/"],
["Khan Academy: SAT prep", "https://www.khanacademy.org/test-prep"]
]
},

"Linear equations in one variable": {
"deeper": """Algebra is about 35 percent of SAT Math (13-15 questions). Linear equations in one variable are the foundation.

Solving: isolate the variable using inverse operations; distribute carefully; combine like terms; clear fractions by multiplying both sides by the least common denominator.

Number of solutions (a frequent SAT question):
- One solution: coefficients of x differ on each side after simplifying (3x + 2 = x + 8).
- No solution: same x coefficient, different constants (2x + 5 = 2x + 7).
- Infinitely many solutions: identical sides (2(x + 3) = 2x + 6).
Example: "For what value of a does 3(x - 2) + ax = 5x + 4 have no solution?" Expand: (3 + a)x - 6 = 5x + 4; no solution requires 3 + a = 5 (same coefficient) with -6 not equal to 4, so a = 2.

Solve for an expression, not just x: "If 3x + 6 = 15, what is x + 2?" Divide by 3: x + 2 = 5 directly.

Literal equations: rearrange formulas for a specific variable: solve F = (9/5)C + 32 for C: C = (5/9)(F - 32).

Word problems:
- Define the variable.
- Translate: "is" (=), "of" (multiply), "more than" (+), "less than" (subtract, careful with order: "5 less than x" is x - 5).
- Solve and check that the answer makes sense.

Desmos check: graph y = left side and y = right side; the x-coordinate of the intersection is the solution; parallel lines mean no solution; overlapping lines mean infinitely many.

Student-produced responses frequently use linear equations. Fractions are fine to enter.""",
"practice": [
{"task": """Solve: (2x - 3)/4 + x/2 = 5.""",
"answer": """Multiply by 4: 2x - 3 + 2x = 20; 4x = 23; x = 23/4 = 5.75."""},
{"task": """For what value of k does 4(x + k) = 4x + 12 have infinitely many solutions?""",
"answer": """4x + 4k = 4x + 12 requires 4k = 12, so k = 3."""},
{"task": """A gym charges a $40 sign-up fee plus $25 per month. Lena paid $265. How many months did she pay for?""",
"answer": """40 + 25m = 265; 25m = 225; m = 9 months."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Algebra 1", "https://www.khanacademy.org/math/algebra"],
["OpenStax: Elementary Algebra 2e", "https://openstax.org/details/books/elementary-algebra-2e"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"]
]
},

"Linear functions and their graphs": {
"deeper": """Linear functions model constant rates of change. The SAT tests writing, graphing and interpreting them.

Forms:
- Slope-intercept: y = mx + b (slope m, y-intercept b).
- Point-slope: y - y1 = m(x - x1).
- Standard: Ax + By = C (slope -A/B; x-intercept C/A; y-intercept C/B).
- Function notation: f(x) = mx + b; f(0) = b.

Slope: m = (y2 - y1)/(x2 - x1). Positive slopes rise, negative fall. Parallel lines: equal slopes. Perpendicular: product of slopes = -1.

From tables: constant differences in y for equal steps in x indicate linear functions; the slope is change in y over change in x.

Interpreting in context (SAT favorite):
- Slope = rate of change with units ("the cost increases $12 per hour").
- Y-intercept = initial value when x = 0 ("a $30 fixed fee").
- X-intercept = when the quantity reaches zero ("the tank is empty after 8 hours").
- Example: in V(t) = 1,200 - 75t, where V is the value of a laptop in dollars and t is years after purchase, 1,200 is the purchase price and the laptop loses $75 of value per year.

Transformations: f(x) + k shifts up; f(x - h) shifts right; changing m changes steepness.

Desmos: enter tables and fit a line; type equations to check intercepts; use sliders to explore parameter effects.

Watch units and scale on graphs: axes may not start at zero or may use different scales.""",
"practice": [
{"task": """A function f has f(2) = 7 and f(6) = 19. Find f(x) and f(10).""",
"answer": """Slope = (19 - 7)/(6 - 2) = 3. f(x) = 3x + b; 7 = 6 + b, b = 1. f(x) = 3x + 1; f(10) = 31."""},
{"task": """A plant's height is modeled by h(t) = 2.5t + 14, with h in cm and t in weeks. Interpret 2.5 and 14.""",
"answer": """2.5: the plant grows 2.5 cm per week. 14: the plant's height was 14 cm at the start (t = 0)."""},
{"task": """Line k has equation 3x - 4y = 12. Find its slope and the equation of the line perpendicular to k through (0, 5).""",
"answer": """Slope of k = -A/B = -3/(-4) = 3/4. Perpendicular slope = -4/3. Equation: y = -(4/3)x + 5."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Linear equations and graphs", "https://www.khanacademy.org/math/algebra"],
["OpenStax: College Algebra 2e (linear functions)", "https://openstax.org/details/books/college-algebra-2e"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"]
]
},

"Systems of linear equations": {
"deeper": """Systems of two linear equations appear in several forms on the SAT, including word problems and questions about the number of solutions.

Solution methods:
- Substitution: solve one equation for a variable; substitute.
- Elimination: multiply equations to align coefficients; add or subtract.
- Graphing (Desmos): the intersection point is the solution.
Choose the method based on the form: elimination when coefficients align nicely, substitution when one variable is isolated, Desmos for messy numbers.

Number of solutions:
- One solution: different slopes.
- No solution: same slope, different intercepts (parallel).
- Infinitely many: same line (equations are multiples of each other).
For ax + by = c and dx + ey = f: no solution if a/d = b/e but not equal to c/f; infinitely many if a/d = b/e = c/f.

Shortcuts: if asked for x + y or x - y, adding or subtracting the equations may give it directly. Example: 3x + 2y = 20 and x + 2y = 8; subtracting gives 2x = 12, x = 6.

Word problems: define two variables, write two equations from two pieces of information (total count and total value is classic):
- Tickets: adult a, child c; a + c = 200; 12a + 7c = 1,900.
- Mixtures, coins, rates, and comparisons.

Interpreting solutions: the solution (x, y) satisfies both conditions; in context, verify it makes sense (nonnegative counts, integer values when needed).""",
"practice": [
{"task": """Solve: 2x + 3y = 13 and 5x - 3y = 1.""",
"answer": """Add: 7x = 14, x = 2. Then 4 + 3y = 13, y = 3. Solution (2, 3)."""},
{"task": """A theater sold 200 tickets: adult $12, child $7, total $1,900. How many adult tickets?""",
"answer": """a + c = 200; 12a + 7c = 1,900. Substitute c = 200 - a: 12a + 1,400 - 7a = 1,900; 5a = 500; a = 100 adult tickets (and 100 child tickets)."""},
{"task": """For what value of c does the system 6x - 9y = c and 2x - 3y = 4 have infinitely many solutions?""",
"answer": """Multiply the second equation by 3: 6x - 9y = 12. For identical lines, c = 12."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Systems of equations", "https://www.khanacademy.org/math/algebra"],
["OpenStax: Elementary Algebra 2e (systems)", "https://openstax.org/details/books/elementary-algebra-2e"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"]
]
},

"Linear inequalities": {
"deeper": """Linear inequalities and systems of inequalities test reasoning about constraints, often in context.

Solving: like equations, but flip the inequality when multiplying or dividing by a negative. -3x + 5 <= 11 gives -3x <= 6, so x >= -2.

Graphing:
- On a number line: open circle for < or >, closed for <= or >=.
- In the coordinate plane: graph the boundary line (dashed for < or >, solid for <= or >=) and shade the side satisfying the inequality (test a point such as (0, 0)).
- Systems of inequalities: the solution region is the overlap of shaded regions.

Checking points: substitute a point into each inequality. A point is a solution to a system only if it satisfies all inequalities.

Context: constraints like budgets ("at most," "no more than": <=), minimums ("at least," "no fewer than": >=). Example: a student needs at least 30 volunteer hours; she has 12 and volunteers 3 hours a week: 12 + 3w >= 30, w >= 6.

Translating language:
- "At least" means >=. "At most" / "no more than" means <=. "More than" means >. "Fewer than" means <.
- "Between 5 and 10 inclusive": 5 <= x <= 10.

Integer solutions: when variables represent counts, only whole numbers make sense: "maximum number of items" means the greatest integer satisfying the inequality (round down).

Desmos can graph inequalities directly (y <= 2x + 3) and show overlapping regions.""",
"practice": [
{"task": """Solve and graph: 5 - 2x > 11.""",
"answer": """-2x > 6, so x < -3 (flip the sign). Number line: open circle at -3, shade left."""},
{"task": """A van can carry at most 1,500 pounds. The driver weighs 180 pounds, and each box weighs 55 pounds. What's the maximum number of boxes?""",
"answer": """180 + 55b <= 1,500; 55b <= 1,320; b <= 24. Maximum 24 boxes."""},
{"task": """Is (2, 3) a solution to the system y > x + 1 and y <= -x + 6?""",
"answer": """First: 3 > 3? No (3 is not greater than 3). So (2, 3) is not a solution, even though it satisfies the second (3 <= 4). The point lies on the dashed boundary of the first inequality."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Inequalities", "https://www.khanacademy.org/math/algebra"],
["OpenStax: Elementary Algebra 2e (inequalities)", "https://openstax.org/details/books/elementary-algebra-2e"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"]
]
},

"Modeling with linear relationships": {
"deeper": """Modeling questions ask you to build, interpret or use linear models in real contexts. They test understanding of what equations mean.

Building a model:
1. Identify the variables and units.
2. Find the rate of change (slope) and the starting value (intercept).
3. Write the equation.
4. Check with given data.

Interpreting models: in y = 0.08x + 15, explain 0.08 and 15 in context, including units. On the SAT, interpretation answers often take the form "The estimated increase in y for each increase of 1 in x."

Linear vs exponential: linear models change by a constant amount (add 50 per year); exponential by a constant percent (grow 5 percent per year). The SAT tests the distinction.

Lines of best fit (scatterplots):
- The slope of a line of best fit gives the predicted change in y per one-unit increase in x.
- Predictions within the data range (interpolation) are more reliable than outside (extrapolation).
- Residual = actual - predicted. Positive residual means the point is above the line.
- Correlation doesn't imply causation.

Unit rates and conversions within models: a model may use minutes when the question asks about hours.

Comparing models: two linear models with different slopes and intercepts; find when they're equal (solve the system) or which is greater for given x.

Desmos: regression with y1 ~ mx1 + b gives slope and intercept from data tables.""",
"practice": [
{"task": """A phone plan costs $20 per month plus $0.10 per text. Another costs $35 per month with unlimited texts. For how many texts is the second plan cheaper?""",
"answer": """20 + 0.10t > 35 gives 0.10t > 15, t > 150. The second plan is cheaper for more than 150 texts per month."""},
{"task": """A scatterplot's line of best fit is y = 1.8x + 32, where x is hours of study and y is test score. Interpret 1.8. A student studied 10 hours and scored 55; find the residual.""",
"answer": """1.8: the predicted increase in test score for each additional hour of study. Predicted at x = 10: 1.8(10) + 32 = 50. Residual = 55 - 50 = 5 (the score was 5 points above predicted)."""},
{"task": """Which is linear and which is exponential? (a) a savings account gains $200 per year; (b) a population grows 3 percent per year; (c) a candle burns 0.5 cm per hour.""",
"answer": """(a) Linear (constant amount). (b) Exponential (constant percent). (c) Linear (constant decrease)."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Modeling with linear equations", "https://www.khanacademy.org/math/algebra"],
["OpenStax: Introductory Statistics 2e (regression)", "https://openstax.org/details/books/introductory-statistics-2e"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"]
]
},

}
