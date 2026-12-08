"""Expert depth for ACT units 4-5 (Mathematics and Reading).
Keys must match lesson titles exactly. Independent prep, not affiliated with or endorsed by ACT, Inc.
Edit freely; merge.py checks every key, exercise and link when you rebuild."""

DEEP = {

"Numbers, ratios, percents and exponents": {
"deeper": """Number and quantity questions look easy, which is why careless errors cost so many points. Master the rules and the common traps.

Percents:
- Percent of: 30% of 80 = 0.30 x 80 = 24.
- Percent change = (new - old) / old x 100. From 50 to 65 is a 30% increase; from 65 to 50 is about a 23% decrease. The base is always the original value.
- Successive percents multiply: a 20% increase then 20% decrease gives 1.2 x 0.8 = 0.96, a 4% net decrease, not zero.
- Reverse percents: if a price after a 25% discount is $60, the original is 60 / 0.75 = $80, not 60 x 1.25.
- Percent points vs percent: an increase from 10% to 12% is 2 percentage points, but a 20% relative increase.

Ratios and proportions:
- A ratio of 3:5 means 3 parts to 5 parts, 8 parts total; the first quantity is 3/8 of the total.
- Set up proportions with consistent units: 3 cups / 4 servings = x cups / 10 servings, so x = 7.5.
- Rates: distance = rate x time; work rate problems add rates (one pipe fills in 3 hours, another in 6: combined rate 1/3 + 1/6 = 1/2, so 2 hours).
- Unit conversion: multiply by conversion factors so units cancel (dimensional analysis).

Exponents:
- a^m x a^n = a^(m+n); a^m / a^n = a^(m-n); (a^m)^n = a^(mn); (ab)^n = a^n b^n.
- a^0 = 1 (a not 0); a^(-n) = 1/a^n; a^(1/n) = nth root of a; a^(m/n) = (nth root of a)^m.
- Common trap: (a + b)^2 is not a^2 + b^2; it equals a^2 + 2ab + b^2.
- Scientific notation: 3.2 x 10^5 x 2 x 10^-2 = 6.4 x 10^3.

Number properties:
- Factors, multiples, primes (2 is the only even prime; 1 isn't prime), GCF and LCM (LCM of 12 and 18 = 36).
- Odd/even rules: odd x odd = odd; even + odd = odd.
- Absolute value: distance from zero; |x - 3| < 5 means -2 < x < 8.
- Number sets: integers, rationals, irrationals (square root of 2, pi), real and complex numbers (i^2 = -1; powers of i cycle i, -1, -i, 1).
- Matrices and vectors appear occasionally: add matrices element by element; matrix multiplication requires matching inner dimensions.

Strategy: estimate first to catch impossible answers, write each step, and check that the answer answers the question (percent vs amount, original vs new).""",
"practice": [
{"task": """A jacket's price increases 25%, then is discounted 20%. What is the net change from the original price?""",
"answer": """1.25 x 0.80 = 1.00. The final price equals the original price: a 0% net change. Successive percents multiply; they don't add (25 - 20 = 5 would be wrong)."""},
{"task": """Simplify: (a) (2x^3)^4; (b) x^5 / x^-2; (c) 27^(2/3); (d) (4 x 10^6)(3 x 10^-4).""",
"answer": """(a) 16x^12. (b) x^7. (c) cube root of 27 = 3, squared = 9. (d) 12 x 10^2 = 1.2 x 10^3."""},
{"task": """Pipe A fills a tank in 4 hours and Pipe B in 6 hours. How long do they take together?""",
"answer": """Rates: 1/4 + 1/6 = 3/12 + 2/12 = 5/12 tank per hour. Time = 12/5 = 2.4 hours (2 hours 24 minutes). Check: it must be less than 4 hours, the faster pipe's time alone."""}
],
"sources": [
["Khan Academy: Percents, ratios and exponents", "https://www.khanacademy.org/math"],
["ACT: Mathematics test description", "https://www.act.org/"],
["OpenStax: Prealgebra 2e (free textbook)", "https://openstax.org/details/books/prealgebra-2e"],
["OpenStax: College Algebra 2e (free textbook)", "https://openstax.org/details/books/college-algebra-2e"]
]
},

"Linear equations, inequalities and systems": {
"deeper": """Linear relationships are the backbone of ACT algebra. Fluency here saves minutes for harder questions.

Solving linear equations: undo operations in reverse order, keep the equation balanced and distribute carefully (especially negatives): -3(x - 4) = -3x + 12. Clear fractions by multiplying by the LCD.

Linear inequalities: solve like equations, but reverse the inequality sign when multiplying or dividing by a negative. -2x > 8 means x < -4. Compound inequalities: -3 < 2x + 1 <= 7 means -2 < x <= 3.

Slope and lines:
- Slope m = (y2 - y1) / (x2 - x1) = rise/run.
- Slope-intercept form: y = mx + b. Point-slope form: y - y1 = m(x - x1). Standard form: Ax + By = C, with slope -A/B.
- Parallel lines have equal slopes; perpendicular lines have slopes that are negative reciprocals (2 and -1/2).
- Horizontal lines (y = k) have slope 0; vertical lines (x = k) have undefined slope.
- Midpoint: ((x1+x2)/2, (y1+y2)/2). Distance: square root of ((x2-x1)^2 + (y2-y1)^2).

Systems of linear equations:
- Substitution: solve one equation for a variable and substitute.
- Elimination: add or subtract equations to eliminate a variable.
- Number of solutions: one (different slopes), none (parallel: same slope, different intercepts) or infinitely many (same line).
- Look for shortcuts: if the question asks for x + y, adding the equations may give it directly.

Interpreting linear models: in C = 25 + 0.15m, 25 is the fixed cost and 0.15 the cost per mile. The ACT tests interpreting slope and intercept in context.

Absolute value equations: |2x - 3| = 7 gives 2x - 3 = 7 or 2x - 3 = -7, so x = 5 or x = -2.

Strategies:
- Backsolving: plug answer choices in, starting with a middle value.
- Picking numbers: for variables in answer choices, choose simple values and test.
- Calculator: graphing calculators can find intersections, but algebra is often faster.""",
"practice": [
{"task": """Find the equation of the line through (2, 5) and (6, -3), and the equation of the line perpendicular to it through the origin.""",
"answer": """Slope = (-3 - 5)/(6 - 2) = -8/4 = -2. Using point-slope: y - 5 = -2(x - 2), so y = -2x + 9. Perpendicular slope = 1/2: y = (1/2)x."""},
{"task": """Solve the system: 3x + 2y = 16 and x - 2y = 0. Then find x + y.""",
"answer": """Add the equations: 4x = 16, x = 4. Then 4 - 2y = 0, y = 2. x + y = 6. Check: 3(4) + 2(2) = 16."""},
{"task": """For what value of k does the system 2x + 3y = 5 and 4x + ky = 7 have no solution?""",
"answer": """No solution means parallel lines: same slope, different intercepts. Multiply the first equation by 2: 4x + 6y = 10. For the left sides to match, k = 6; then 10 does not equal 7, so the lines are parallel and distinct. k = 6."""}
],
"sources": [
["Khan Academy: Linear equations and systems", "https://www.khanacademy.org/math/algebra"],
["OpenStax: Elementary Algebra 2e", "https://openstax.org/details/books/elementary-algebra-2e"],
["Desmos graphing calculator (free)", "https://www.desmos.com/calculator"],
["ACT: Mathematics test description", "https://www.act.org/"]
]
},

"Quadratics, polynomials and functions": {
"deeper": """Higher-level ACT math questions often involve functions and quadratics. Mastering these concepts separates scores in the mid-20s from scores above 30.

Functions:
- f(x) notation: f(3) means substitute 3. Composition: f(g(x)) means apply g first, then f.
- Domain (allowed inputs) and range (outputs). Exclude values making denominators zero or square roots of negatives.
- Transformations: f(x) + k shifts up; f(x - h) shifts right by h; -f(x) reflects over the x-axis; f(-x) reflects over the y-axis; a f(x) stretches vertically.
- Inverse functions: swap x and y and solve.
- Linear, quadratic, exponential, polynomial, rational, logarithmic and trigonometric functions all appear.

Quadratics:
- Standard form: y = ax^2 + bx + c. Vertex form: y = a(x - h)^2 + k, vertex (h, k). Factored form: y = a(x - r1)(x - r2), roots r1 and r2.
- Vertex x-coordinate: -b/(2a). Opens upward if a > 0.
- Solve by factoring, completing the square or the quadratic formula: x = (-b +/- square root of (b^2 - 4ac)) / 2a.
- Discriminant b^2 - 4ac: positive gives two real roots; zero one; negative two complex roots.
- Sum of roots = -b/a; product = c/a.
- Special products: difference of squares (a^2 - b^2 = (a - b)(a + b)), perfect squares.

Polynomials:
- Add, subtract and multiply by combining like terms and distributing.
- Remainder theorem: the remainder when p(x) is divided by (x - a) is p(a). Factor theorem: (x - a) is a factor if p(a) = 0.
- End behavior depends on leading term degree and sign.
- Zeros with multiplicity: even multiplicity touches the x-axis; odd crosses.

Rational expressions and equations: factor and cancel common factors; check for extraneous solutions that make denominators zero.

Exponential and logarithmic functions:
- Exponential growth y = a(1 + r)^t; decay y = a(1 - r)^t.
- log_b(x) = y means b^y = x. Properties: log(xy) = log x + log y; log(x/y) = log x - log y; log(x^n) = n log x.

Strategy: use graphing to check (with an approved calculator or mental sketch), and pick numbers for abstract function questions.""",
"practice": [
{"task": """For f(x) = x^2 - 6x + 5: find the vertex, roots and y-intercept.""",
"answer": """Vertex x = -(-6)/(2*1) = 3; f(3) = 9 - 18 + 5 = -4; vertex (3, -4). Roots: (x - 1)(x - 5) = 0, so x = 1, 5. Y-intercept: (0, 5)."""},
{"task": """If f(x) = 2x + 3 and g(x) = x^2 - 1, find f(g(2)) and g(f(2)).""",
"answer": """g(2) = 3, so f(g(2)) = f(3) = 9. f(2) = 7, so g(f(2)) = g(7) = 48. Composition order matters."""},
{"task": """What is the remainder when p(x) = x^3 - 4x^2 + 2x + 5 is divided by (x - 3)?""",
"answer": """By the remainder theorem, p(3) = 27 - 36 + 6 + 5 = 2. The remainder is 2, so (x - 3) is not a factor."""}
],
"sources": [
["Khan Academy: Algebra 2 (functions, polynomials, quadratics)", "https://www.khanacademy.org/math/algebra2"],
["OpenStax: Algebra and Trigonometry 2e", "https://openstax.org/details/books/algebra-and-trigonometry-2e"],
["Desmos graphing calculator (free)", "https://www.desmos.com/calculator"],
["Paul's Online Math Notes (Lamar University)", "https://tutorial.math.lamar.edu/"]
]
},

"Geometry: angles, triangles, polygons and circles": {
"deeper": """ACT geometry questions often give only some formulas, so know the essentials and practice drawing diagrams.

Angles and lines:
- Supplementary angles sum to 180 degrees; complementary to 90.
- Vertical angles are equal.
- Parallel lines cut by a transversal: corresponding and alternate interior angles are equal; same-side interior angles are supplementary.

Triangles:
- Interior angles sum to 180; an exterior angle equals the sum of the two remote interior angles.
- Triangle inequality: any side is less than the sum of the other two.
- Isosceles: equal sides opposite equal angles. Equilateral: all angles 60.
- Area = (1/2) base x height.
- Pythagorean theorem: a^2 + b^2 = c^2. Common triples: 3-4-5, 5-12-13, 8-15-17, 7-24-25 and multiples.
- Special right triangles: 45-45-90 (x, x, x root 2); 30-60-90 (x, x root 3, 2x).
- Similar triangles: corresponding sides in proportion; areas scale by the square of the ratio, volumes by the cube.
- Congruence criteria: SSS, SAS, ASA, AAS, HL.

Polygons:
- Interior angle sum = (n - 2) x 180. Each interior angle of a regular polygon = (n - 2) x 180 / n. Exterior angles sum to 360.
- Areas: rectangle lw; parallelogram bh; trapezoid (1/2)(b1 + b2)h; regular polygon (1/2) apothem x perimeter.

Circles:
- Circumference 2 pi r; area pi r^2.
- Arc length = (central angle / 360) x 2 pi r. Sector area = (central angle / 360) x pi r^2. Radians: arc length = r theta.
- An inscribed angle is half its intercepted arc; an angle inscribed in a semicircle is a right angle.
- A tangent is perpendicular to the radius at the point of tangency.
- Equation of a circle: (x - h)^2 + (y - k)^2 = r^2. Complete the square to find center and radius from expanded form.

Solids: rectangular prism V = lwh, surface area 2(lw + lh + wh); cylinder V = pi r^2 h; cone V = (1/3) pi r^2 h; sphere V = (4/3) pi r^3; pyramid V = (1/3) Bh.

Strategy: draw and label diagrams, mark equal sides and angles, look for hidden right triangles and similar triangles and don't trust that a figure is drawn to scale unless stated.""",
"practice": [
{"task": """A regular hexagon: find the sum of interior angles and each interior angle. If it has side 4, find its area.""",
"answer": """Sum = (6 - 2) x 180 = 720 degrees; each = 120. A regular hexagon is six equilateral triangles with side 4: each has area (root 3 / 4)(16) = 4 root 3; total = 24 root 3, about 41.6."""},
{"task": """Find the center and radius of x^2 + y^2 - 6x + 4y - 12 = 0.""",
"answer": """Complete the square: (x^2 - 6x + 9) + (y^2 + 4y + 4) = 12 + 9 + 4 = 25. So (x - 3)^2 + (y + 2)^2 = 25: center (3, -2), radius 5."""},
{"task": """Two similar triangles have corresponding sides 6 and 9. If the smaller has area 20, what's the larger area?""",
"answer": """Scale factor 9/6 = 1.5. Area scales by 1.5^2 = 2.25: 20 x 2.25 = 45."""}
],
"sources": [
["Khan Academy: High school geometry", "https://www.khanacademy.org/math/geometry"],
["OpenStax: Prealgebra and Algebra and Trigonometry (geometry chapters)", "https://openstax.org/subjects/math"],
["Math is Fun: Geometry", "https://www.mathsisfun.com/geometry/index.html"],
["GeoGebra (free geometry tools)", "https://www.geogebra.org/"]
]
},

"Trigonometry": {
"deeper": """Trigonometry appears on a handful of ACT questions, often among the harder ones. A few core ideas unlock most of them.

Right-triangle trigonometry (SOH CAH TOA):
- sin = opposite / hypotenuse; cos = adjacent / hypotenuse; tan = opposite / adjacent.
- Reciprocals: csc = 1/sin, sec = 1/cos, cot = 1/tan.
- Complementary relationship: sin(x) = cos(90 - x).
- Use trig to find missing sides: a ladder 10 feet long makes a 60-degree angle with the ground; its top reaches 10 sin 60 = 5 root 3, about 8.66 feet.
- Angles of elevation and depression.

Special angles: sin 30 = 1/2, cos 30 = root 3/2, sin 45 = cos 45 = root 2/2, sin 60 = root 3/2, cos 60 = 1/2, tan 45 = 1, tan 30 = root 3/3, tan 60 = root 3.

Unit circle and radians:
- 180 degrees = pi radians. Convert by multiplying by pi/180.
- On the unit circle, a point at angle theta has coordinates (cos theta, sin theta).
- Signs by quadrant: All positive in I, Sine positive in II, Tangent in III, Cosine in IV ("All Students Take Calculus").
- Reference angles find values in other quadrants.

Identities:
- sin^2 x + cos^2 x = 1 (the Pythagorean identity).
- tan x = sin x / cos x.
- Given sin x = 3/5 in quadrant I, cos x = 4/5 and tan x = 3/4 (3-4-5 triangle).

Graphs: y = A sin(Bx + C) + D has amplitude |A|, period 2 pi / |B|, phase shift and vertical shift D. Sine and cosine have period 2 pi; tangent has period pi.

Law of Sines and Law of Cosines (often given on the ACT when needed):
- a / sin A = b / sin B = c / sin C.
- c^2 = a^2 + b^2 - 2ab cos C.

Calculator tips: make sure your calculator is in degree or radian mode as required; the ACT often states this. Many trig questions can be solved with exact values faster than with the calculator.""",
"practice": [
{"task": """In right triangle ABC with right angle at C, AC = 8 and BC = 15. Find sin A, cos A and tan A.""",
"answer": """Hypotenuse AB = 17 (8-15-17 triple). Opposite A is BC = 15; adjacent is AC = 8. sin A = 15/17, cos A = 8/17, tan A = 15/8."""},
{"task": """If cos theta = -5/13 and theta is in Quadrant II, find sin theta and tan theta.""",
"answer": """sin^2 = 1 - 25/169 = 144/169, sin = 12/13 (positive in QII). tan = sin/cos = (12/13)/(-5/13) = -12/5."""},
{"task": """Find the amplitude and period of y = 3 sin(2x) - 1, and its maximum value.""",
"answer": """Amplitude 3; period 2 pi / 2 = pi; maximum = 3 - 1 = 2 (and minimum = -4)."""}
],
"sources": [
["Khan Academy: Trigonometry", "https://www.khanacademy.org/math/trigonometry"],
["OpenStax: Algebra and Trigonometry 2e", "https://openstax.org/details/books/algebra-and-trigonometry-2e"],
["Paul's Online Math Notes: Trig review", "https://tutorial.math.lamar.edu/"],
["Desmos graphing calculator (free)", "https://www.desmos.com/calculator"]
]
},

"Statistics and probability": {
"deeper": """Statistics and probability questions require careful reading and an understanding of what each measure means.

Measures of center:
- Mean: sum divided by count. Adding a value above the mean raises it. A weighted mean accounts for group sizes: class A (20 students, mean 80) and class B (30 students, mean 90) have a combined mean of (20 x 80 + 30 x 90) / 50 = 86, not 85.
- Median: middle value in ordered data (average of two middle values for an even count). Resistant to outliers.
- Mode: most frequent value.
- Missing value problems: if the mean of 5 numbers is 12, their sum is 60.

Measures of spread:
- Range: max - min.
- Standard deviation: typical distance from the mean. Adding a constant to all values doesn't change SD; multiplying by a constant multiplies SD.
- Interquartile range (IQR): Q3 - Q1; outliers are often defined as more than 1.5 x IQR beyond the quartiles.

Data displays: histograms, box plots (five-number summary), scatterplots with lines of best fit (interpret slope as the predicted change in y per unit x), stem-and-leaf plots and two-way tables.

Probability:
- P(event) = favorable outcomes / total equally likely outcomes.
- Complement: P(not A) = 1 - P(A). "At least one" problems often use the complement: P(at least one head in 3 flips) = 1 - (1/2)^3 = 7/8.
- Independent events: P(A and B) = P(A) x P(B).
- Mutually exclusive events: P(A or B) = P(A) + P(B); otherwise subtract the overlap: P(A or B) = P(A) + P(B) - P(A and B).
- Conditional probability from two-way tables: P(A given B) = P(A and B) / P(B), using the row or column total for the condition.
- Expected value: sum of each outcome times its probability.

Counting:
- Fundamental counting principle: multiply choices.
- Permutations (order matters): nPr = n! / (n - r)!.
- Combinations (order doesn't matter): nCr = n! / (r!(n - r)!). Choosing a committee of 3 from 10: 120.

Study design ideas: random sampling allows generalization to a population; random assignment allows cause-and-effect conclusions; correlation doesn't imply causation.""",
"practice": [
{"task": """The mean of 6 test scores is 84. After a seventh test, the mean is 85. What was the seventh score?""",
"answer": """Sum of 6 = 504. Sum of 7 = 595. Seventh score = 91."""},
{"task": """A bag has 4 red, 5 blue and 3 green marbles. Two are drawn without replacement. What's the probability both are blue?""",
"answer": """(5/12) x (4/11) = 20/132 = 5/33, about 0.15."""},
{"task": """In a survey of 200 students, 120 play a sport, 80 are in band and 40 do both. What's the probability a random student plays a sport given they're in band? How many do neither?""",
"answer": """P(sport given band) = 40/80 = 1/2. Either = 120 + 80 - 40 = 160, so neither = 200 - 160 = 40."""}
],
"sources": [
["Khan Academy: Statistics and probability", "https://www.khanacademy.org/math/statistics-probability"],
["OpenStax: Introductory Statistics 2e", "https://openstax.org/details/books/introductory-statistics-2e"],
["American Statistical Association: GAISE College Report", "https://www.amstat.org/"],
["Seeing Theory (Brown University): Visual probability and statistics", "https://seeing-theory.brown.edu/"]
]
},

"Active reading and the four passage types": {
"deeper": """ACT Reading rewards a specific kind of reading: fast enough to finish, careful enough to find evidence. Strong readers aren't faster readers so much as more strategic ones.

The four passage categories:
- Literary narrative (prose fiction or memoir): focus on characters, relationships, motivations, emotions and how the narrator's perspective shapes the story.
- Social science (history, economics, psychology, sociology, political science): focus on claims, evidence, causes and effects and perspectives.
- Humanities (art, music, literature, philosophy, architecture, often memoir-like or essays): focus on the author's perspective, arguments and tone.
- Natural science (biology, chemistry, physics, earth science): focus on concepts, processes, experiments and relationships between ideas.
At least one set includes paired passages, two shorter passages on a related topic.

Active reading techniques:
- Read the introductory blurb: it gives the source, author, date and sometimes context.
- Read for the main idea and structure, not every detail. Ask after each paragraph: what's its function? (introduces, gives example, contrasts, concludes).
- Make brief margin notes or mental summaries (on the online test, use the highlighter tool).
- Notice shifts: words like "however," "but," "yet" and "in contrast" often signal key ideas.
- Notice tone words and the author's attitude.
- For fiction, track who's who and how characters feel about each other.

Reading approaches. Students use different strategies:
1. Read the passage first, then answer (most common and reliable for most students).
2. Skim the passage quickly, then answer, returning for details.
3. Read the questions first (or line references), then read.
Experiment with timed practice and track which yields the best accuracy and timing for you.

Order of passages. Many students do passage types they find easiest first. On the online test, you can navigate freely within the section.

Background knowledge matters: research shows that background knowledge strongly affects comprehension (for example, the Recht and Leslie 1988 "baseball study," in which poor readers with baseball knowledge comprehended a baseball passage better than good readers without that knowledge). Broad reading in science, history and the arts builds the knowledge that makes passages easier.

Answer questions with evidence: the right answer is always supported by the text. When stuck, return to the passage rather than relying on memory.""",
"practice": [
{"task": """Write a one-sentence function summary for each paragraph type: (a) a paragraph presenting a scientist's hypothesis; (b) a paragraph describing an experiment; (c) a paragraph with "However, other researchers disagree..." """,
"answer": """(a) "Introduces the hypothesis being examined." (b) "Describes the method used to test the hypothesis." (c) "Presents a counterargument or alternative view." Function summaries help locate answers and answer structure questions."""},
{"task": """Explain the significance of the Recht and Leslie (1988) baseball study for ACT preparation.""",
"answer": """It showed that background knowledge about a topic (baseball) helped students comprehend and remember a passage more than general reading ability. For ACT prep, this means building broad knowledge by reading widely in science, history, art and literature improves reading performance, alongside strategy practice."""},
{"task": """Create a reading plan for a 40-minute section with 4 passage sets.""",
"answer": """About 10 minutes per set: 3-4 minutes reading actively (noting main idea and paragraph functions) and 6 minutes answering questions with evidence. Check timing at 20 minutes (should be starting passage 3). If behind, skim the last passage and answer line-reference and detail questions first. Fill in every answer."""}
],
"sources": [
["ACT: Reading test description", "https://www.act.org/"],
["Recht and Leslie, Effect of prior knowledge on good and poor readers' memory of text (Journal of Educational Psychology, 1988)", "https://doi.org/10.1037/0022-0663.80.1.16"],
["Reading Rockets: Comprehension strategies", "https://www.readingrockets.org/"],
["CommonLit: Free reading passages", "https://www.commonlit.org/"]
]
},

"Main idea and detail questions": {
"deeper": """Main idea and detail questions make up a large share of ACT Reading. They require different reading moves: zooming out for the main idea, zooming in for details.

Main idea questions ask about the passage as a whole or a paragraph ("The main purpose of the passage is to..."; "The central idea of the third paragraph is...").
- The correct answer is broad enough to cover the whole passage (or paragraph) but specific enough to reflect its focus.
- Wrong answers are often too narrow (only one detail), too broad (a general topic the passage doesn't fully address), distorted (changes the claim) or off-topic.
- Main ideas are often stated near the beginning or end of passages and paragraphs, or emerge from repeated ideas.
- For fiction, main idea questions often concern a character's change, a relationship or the significance of an event.

Detail questions ask about specific information ("According to the passage, the researchers found..."; "The narrator states that...").
- Locate the relevant text using keywords and line references.
- Read a few lines before and after the cited lines.
- Match the answer to the text's meaning, not its exact words. Correct answers often paraphrase; wrong answers often use exact words from the passage in a distorted way.
- Watch for answer choices that are true in the real world but not stated in the passage.

Sequence and relationship questions: cause-effect, comparisons and chronology. Track signal words (because, as a result, before, after, unlike).

"Function" questions about a detail: "The author mentions X primarily to..." Ask why the author included it: as an example, a contrast, evidence for a claim or background.

Wrong-answer types to recognize:
1. Extreme language (always, never, completely, only) not supported by the text.
2. Half right, half wrong: part of the answer matches the passage, but another part doesn't.
3. Right detail, wrong question: accurate but doesn't answer what's asked.
4. Reversed relationships: cause and effect switched.

Evidence habit: for every answer, be able to point to the line that supports it.""",
"practice": [
{"task": """A passage describes the history of public libraries in the U.S., focusing on Andrew Carnegie's funding, its effect on small towns, and debates about it. Which is the best main idea? A) Carnegie was a wealthy steel magnate. B) Public libraries were important. C) Carnegie's library funding transformed access to books in American towns and raised debates. D) Libraries have always been free.""",
"answer": """C. A is a detail (too narrow), B is too vague, D is extreme and unsupported. C covers the passage's focus (Carnegie funding, effect and debate)."""},
{"task": """Identify the wrong-answer type: The passage says rising temperatures "may contribute to" coral bleaching. Answer: "Rising temperatures are the only cause of coral bleaching." """,
"answer": """Extreme language and distortion: the passage says "may contribute," a tentative claim about one factor, while the answer claims a sole and certain cause."""},
{"task": """Explain how to answer "The author mentions the 1906 earthquake mainly to..." """,
"answer": """Find the mention, read the surrounding sentences and ask what role the example plays: does it illustrate a general claim, provide evidence, introduce a turning point or contrast with something? Choose the answer describing that function, not just a fact about the earthquake."""}
],
"sources": [
["ACT: Reading test description", "https://www.act.org/"],
["Reading Rockets: Main idea and summarizing", "https://www.readingrockets.org/"],
["Khan Academy: Reading and vocabulary", "https://www.khanacademy.org/ela"],
["Purdue OWL: Reading strategies", "https://owl.purdue.edu/"]
]
},

"Inference and vocabulary in context": {
"deeper": """Inference questions ask what the passage suggests or implies. Vocabulary-in-context questions ask what a word or phrase means in a specific sentence. Both require evidence, not imagination.

Inference:
- An ACT inference is a small, well-supported step beyond what's stated, not a creative leap. The correct answer must be strongly supported by text.
- Phrases: "It can reasonably be inferred," "The passage suggests," "The narrator most likely believes."
- Method: find relevant text, identify what it strongly implies, and pick the answer requiring the least assumption.
- In fiction, infer characters' feelings and motivations from actions, dialogue, description and the narrator's choices ("She folded the letter and set it face down" might imply she's upset or avoiding it; look for supporting clues).
- Wrong answers go too far, rely on outside knowledge or contradict the text.

Vocabulary in context:
- The tested word often has multiple meanings, and the common meaning is often wrong. ("The critic's reservations about the film" means doubts, not bookings.)
- Method: cover the word, read the sentence and surrounding sentences, predict a replacement word, then match to the choices. Substitute each choice into the sentence and check that it keeps the meaning.
- Use context clues: definitions, synonyms, antonyms (contrast words), examples and general sense.
- Connotation matters: "frugal" vs "cheap."

Figurative language questions ask what a phrase or metaphor means. Translate it literally: "The city was a pressure cooker" means tense, about to explode.

Tone and attitude inferences: identify word choice that reveals attitude (critical, admiring, nostalgic, skeptical, ambivalent).

Building vocabulary: wide reading is the best long-term strategy; learning roots and affixes and studying words in context (not lists alone) help. Research on vocabulary instruction (Beck, McKeown and Kucan's Bringing Words to Life) shows that rich, repeated encounters with words in context build deep knowledge.""",
"practice": [
{"task": """"The senator's arguments, though eloquent, were ultimately hollow; they collapsed under the first pointed question." In context, "hollow" most nearly means: A) empty inside B) lacking substance C) echoing D) sunken.""",
"answer": """B. The context ("collapsed under the first pointed question") shows the arguments lacked substance. "Empty inside" is the literal meaning, which doesn't fit arguments."""},
{"task": """A narrator says: "Every Sunday, Dad drove past the old factory without looking at it, his jaw tight." What can reasonably be inferred? A) Dad hates driving. B) The factory has a significant, likely painful, meaning for Dad. C) Dad worked at the factory for 30 years. D) The factory was demolished.""",
"answer": """B. The behavior (not looking, jaw tight) suggests emotional significance, probably painful. C goes too far (specific facts not given), A and D aren't supported."""},
{"task": """Explain why "reasonable inference" answers on the ACT are often less exciting than wrong answers.""",
"answer": """The correct inference is the one most directly supported by the text, requiring minimal assumption. Wrong answers often make bold or dramatic claims beyond the evidence, or draw on outside knowledge. Choosing the most modest, well-supported conclusion reflects the evidence standard the ACT uses."""}
],
"sources": [
["Beck, McKeown and Kucan, Bringing Words to Life (Guilford Press)", "https://www.guilford.com/"],
["Reading Rockets: Vocabulary and inference", "https://www.readingrockets.org/"],
["Merriam-Webster dictionary", "https://www.merriam-webster.com/"],
["ACT: Reading test description", "https://www.act.org/"]
]
},

"Author's craft, argument and point of view": {
"deeper": """Craft and structure questions ask how the author writes, not just what the passage says. These questions reward thinking like a writer.

Author's purpose: why did the author write the passage, or a part of it? Common purposes: to inform, explain, argue, persuade, describe, narrate, compare, criticize, celebrate, reflect. Paragraph and sentence purposes: introduce, illustrate, provide evidence, qualify a claim, concede a point, transition, conclude.

Point of view:
- First person (I, we), second (you), third (he, she, they); third-person limited (one character's thoughts) or omniscient (many characters' thoughts).
- In fiction, the narrator's perspective (for example, an adult looking back on childhood) shapes what the reader knows and how events are interpreted. Questions might ask about the difference between the narrator's view then and now.
- In nonfiction, the author's stance: supportive, critical, neutral, ambivalent.

Argument analysis:
- Claim: the author's main position.
- Evidence: data, examples, expert testimony, anecdotes.
- Reasoning: how the evidence supports the claim.
- Counterarguments and rebuttals.
- Qualifiers: words like "often," "may" and "some" limit claims.
Questions might ask which claim is supported by evidence, or how a detail functions in an argument.

Tone: the author's attitude, revealed by word choice. Common tone words: admiring, critical, skeptical, nostalgic, ironic, humorous, objective, earnest, wistful, ambivalent. ACT answers rarely involve extreme tones (furious, ecstatic) in nonfiction.

Structure: how the passage is organized: chronological, compare and contrast, problem and solution, cause and effect, claim and evidence, narrative with flashbacks. Questions may ask how the passage's focus shifts.

Rhetorical devices: metaphor, simile, irony, repetition, rhetorical questions, analogy. Ask what effect the device creates.

Method: when a question asks "why" or "how" (craft) rather than "what" (content), reread the relevant part and ask what job it's doing in the passage.""",
"practice": [
{"task": """An essay begins with a story about a child who couldn't read a bus schedule, then argues for adult literacy programs. What's the function of the opening?""",
"answer": """It's an anecdote that personalizes the problem and draws the reader in, illustrating the real consequences of low literacy before the author presents the argument for programs."""},
{"task": """A memoir narrator writes: "At ten, I thought my grandfather was the strictest man alive. Only years later did I understand that his rules were how he showed love." How does the point of view function?""",
"answer": """The narrator contrasts a childhood perspective with an adult understanding. The retrospective first-person point of view allows reflection: the passage shows growth in understanding, a common focus of ACT literary narrative questions."""},
{"task": """Identify the tone: "The plan, for all its ambition, rests on assumptions that its supporters seem curiously unwilling to examine." """,
"answer": """Skeptical or critical (with measured restraint). "For all its ambition" concedes a positive, while "curiously unwilling to examine" criticizes the supporters' reasoning. It's not hostile or furious, but clearly doubtful."""}
],
"sources": [
["ACT: Reading test description (Craft and Structure)", "https://www.act.org/"],
["UNC Writing Center: Argument", "https://writingcenter.unc.edu/tips-and-tools/argument/"],
["Purdue OWL: Rhetorical situation and literary terms", "https://owl.purdue.edu/"],
["Khan Academy: Reading", "https://www.khanacademy.org/ela"]
]
},

"Paired passages, visual information and Reading pacing": {
"deeper": """The enhanced ACT Reading section includes paired passages and may include visual information. Both require integrating information from more than one source.

Paired passages:
- One set typically contains two shorter passages on a related topic (Passage A and Passage B).
- Questions come in three groups: about Passage A, about Passage B and about both.
- Strategy: read Passage A and answer its questions, then read Passage B and answer its questions, then answer the comparison questions. This prevents confusing the two.
- Comparison questions ask about agreements, disagreements, differences in focus, tone or purpose and how one author would respond to the other.
- Before comparison questions, summarize each passage's main idea and the authors' attitudes.
- Common relationships: one passage provides general background while the other gives a specific example; one presents a theory and the other critiques it; both discuss the same topic from different perspectives.

Visual information: some passages may include charts, graphs or tables. Read the title, axes, labels and units; identify the main trend; connect data to claims in the text; questions may ask whether data supports a claim.

Pacing strategies:
- Budget about 10 minutes per passage set.
- Time-check after each passage.
- Answer line-reference and detail questions quickly; save broad or comparison questions for after you've answered specific ones (often by then you understand the passage better).
- Don't reread entire passages for a single question; use keywords to locate evidence.
- If running out of time on the last passage, skim it for main ideas and answer specific line-reference questions first.
- Guess on any remaining questions in the last seconds.

Improving Reading scores:
- Practice timed passage sets regularly.
- Log errors by question type (main idea, detail, inference, vocabulary, function, comparison) and by wrong-answer trap.
- Build knowledge and stamina by reading challenging texts regularly (quality journalism, science magazines, classic and contemporary literature).
- Research on reading comprehension shows that knowledge and vocabulary growth, along with strategy practice, produces sustained gains.""",
"practice": [
{"task": """Passage A argues that urban parks improve mental health, citing studies. Passage B, written by a city planner, notes that parks are unevenly distributed in cities. How do the passages relate?""",
"answer": """They're complementary: A establishes the benefits of parks; B raises an equity issue about who receives those benefits. The author of B would likely agree with A's claims but emphasize unequal access. A comparison question might ask how B extends A's discussion."""},
{"task": """A Reading passage includes a graph showing average sleep hours by age. The passage claims "teenagers need more sleep than adults but typically get less." What should you check in the graph?""",
"answer": """Check the title and axes (age groups, hours), units and whether the graph shows recommended or actual sleep (or both). Verify whether teenagers' actual average is lower than adults' and whether the data supports both parts of the claim. Data may support only part of the claim."""},
{"task": """You have 8 minutes left and a full passage with 9 questions remaining. What's your plan?""",
"answer": """Spend 2 minutes skimming for main ideas and structure, answer line-reference and specific detail questions first (fastest), then main idea questions. With 30 seconds left, fill in any remaining answers. Accept that some questions get less attention; the goal is to maximize points."""}
],
"sources": [
["ACT: Reading test description (Integration of Knowledge and Ideas)", "https://www.act.org/"],
["Reading Rockets: Comparing texts", "https://www.readingrockets.org/"],
["CommonLit: Paired texts", "https://www.commonlit.org/"],
["Khan Academy: Reading", "https://www.khanacademy.org/ela"]
]
},

}
