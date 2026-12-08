"""Expert depth for Digital SAT units 6-7 (Advanced Math, Problem-Solving and Data Analysis, Geometry and Trigonometry, test day).
Keys must match lesson titles exactly. Independent prep, not affiliated with or endorsed by the College Board.
Edit freely; merge.py checks every key, exercise and link when you rebuild."""

DEEP = {

"Equivalent expressions and polynomials": {
"deeper": """Advanced Math is about 35 percent of SAT Math. Equivalent expressions questions test algebraic fluency: rewriting expressions in useful forms.

Core skills:
- Distribute and combine like terms: 3(2x - 5) - 2(x + 4) = 6x - 15 - 2x - 8 = 4x - 23.
- Factor: greatest common factor first; then patterns:
  - Difference of squares: a^2 - b^2 = (a - b)(a + b).
  - Perfect square trinomials: a^2 + 2ab + b^2 = (a + b)^2.
  - Trinomials: x^2 + bx + c = (x + p)(x + q) where p + q = b and pq = c.
  - ax^2 + bx + c with a not 1: AC method or trial.
- Multiply polynomials: FOIL for binomials; distribute each term for larger.
- Exponent rules apply to expressions: (x^3 y^2)^2 = x^6 y^4; x^(1/2) = square root of x; x^(-2) = 1/x^2.
- Rational expressions: factor numerator and denominator, cancel common factors, note restrictions.
- Radicals: simplify (square root of 50 = 5 root 2); rationalize denominators when needed.

Equivalent expression questions ("Which expression is equivalent to...?"):
- Expand or factor to match a choice.
- Desmos check: graph the original and each choice; equivalent expressions produce identical graphs. Or plug in a value such as x = 2 into the original and each choice.

Matching coefficients: if (ax + 3)(2x - 1) = 6x^2 + bx - 3 for all x, expand the left side: 2ax^2 + (6 - a)x - 3. Match coefficient by coefficient: 2a = 6 gives a = 3, and then b = 6 - a = 3. Check the constants match (-3 = -3). These questions reward careful expansion.

Polynomial facts:
- Zeros: if p(a) = 0, (x - a) is a factor.
- Remainder theorem: remainder of p(x) / (x - a) is p(a).
- Degree tells maximum number of zeros and turning points.""",
"practice": [
{"task": """Factor: (a) 4x^2 - 25; (b) x^2 - 7x + 12; (c) 2x^2 + 7x + 3; (d) 3x^3 - 12x.""",
"answer": """(a) (2x - 5)(2x + 5). (b) (x - 3)(x - 4). (c) (2x + 1)(x + 3). (d) 3x(x^2 - 4) = 3x(x - 2)(x + 2)."""},
{"task": """If (x + a)(x + 4) = x^2 + 9x + 20 for all x, find a.""",
"answer": """Expand: x^2 + (a + 4)x + 4a. Matching: a + 4 = 9 and 4a = 20, both giving a = 5."""},
{"task": """Simplify (x^2 - 9)/(x^2 + 5x + 6), and state restrictions.""",
"answer": """(x - 3)(x + 3) / ((x + 2)(x + 3)) = (x - 3)/(x + 2), with x not equal to -3 or -2."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite (Advanced Math)", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Algebra 2 polynomials", "https://www.khanacademy.org/math/algebra2"],
["OpenStax: Intermediate Algebra 2e", "https://openstax.org/details/books/intermediate-algebra-2e"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"]
]
},

"Quadratic equations and functions": {
"deeper": """Quadratics are among the most heavily tested Advanced Math topics. Know all three forms and what each reveals.

Forms:
- Standard: f(x) = ax^2 + bx + c. Y-intercept is c. Vertex x = -b/(2a).
- Vertex: f(x) = a(x - h)^2 + k. Vertex (h, k); maximum if a < 0, minimum if a > 0.
- Factored: f(x) = a(x - r)(x - s). Zeros r and s; vertex x-coordinate is (r + s)/2.

Solving quadratic equations:
- Factoring.
- Square roots: (x - 3)^2 = 16 gives x - 3 = +/-4, x = 7 or -1.
- Completing the square.
- Quadratic formula: x = (-b +/- root(b^2 - 4ac)) / (2a).
- Desmos: graph and click zeros.

Discriminant (b^2 - 4ac) tells the number of real solutions: positive two, zero one, negative none. SAT example: "For what value of c does x^2 - 6x + c = 0 have exactly one real solution?" 36 - 4c = 0, c = 9.

Sum and product of roots: sum = -b/a, product = c/a (useful shortcuts).

Systems with a line and a parabola: substitute; the resulting quadratic's discriminant tells the number of intersections.

Context: projectile motion h(t) = -16t^2 + v0 t + h0 (feet) or -4.9t^2 + v0 t + h0 (meters); the vertex gives maximum height and its time; zeros give when the object hits the ground. Area problems produce quadratics.

Graph features: axis of symmetry x = h; the parabola is symmetric, so points equidistant from the axis have equal y-values.""",
"practice": [
{"task": """Write f(x) = x^2 - 8x + 11 in vertex form and find the minimum.""",
"answer": """Complete the square: (x^2 - 8x + 16) - 16 + 11 = (x - 4)^2 - 5. Vertex (4, -5); minimum value -5."""},
{"task": """How many real solutions does 2x^2 + 3x + 5 = 0 have?""",
"answer": """Discriminant 9 - 40 = -31 < 0. No real solutions."""},
{"task": """A ball's height is h(t) = -4.9t^2 + 19.6t + 2 (meters). When does it reach maximum height, and what is it?""",
"answer": """t = -19.6/(2 x -4.9) = 2 seconds. h(2) = -19.6 + 39.2 + 2 = 21.6 meters."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite (Advanced Math)", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Quadratics", "https://www.khanacademy.org/math/algebra"],
["OpenStax: College Algebra 2e (quadratic functions)", "https://openstax.org/details/books/college-algebra-2e"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"]
]
},

"Exponential and other nonlinear functions": {
"deeper": """Exponential functions and other nonlinear functions (absolute value, radical, rational) appear in Advanced Math and in modeling.

Exponential functions: f(x) = a b^x, initial value a and growth factor b.
- Growth if b > 1 (b = 1 + r), decay if 0 < b < 1 (b = 1 - r).
- Percent rates: growth of 6 percent per year means b = 1.06; decay of 15 percent means b = 0.85.
- Time units: if growth is 5 percent per month and t is in years, f(t) = a(1.05)^(12t). If a quantity doubles every 3 years: f(t) = a 2^(t/3). Half-life of 10 days: f(t) = a (1/2)^(t/10).
- Interpreting: in P(t) = 800(0.92)^t, 800 is the initial value and the quantity decreases 8 percent per period.

Linear vs exponential recognition (SAT staple):
- Tables: constant differences mean linear; constant ratios mean exponential.
- Words: "increases by 50 each year" (linear) vs "increases by 5 percent each year" (exponential).

Compound interest: A = P(1 + r/n)^(nt).

Other nonlinear functions:
- Absolute value: f(x) = |x - h| + k, V shape with vertex (h, k).
- Radical: square root of x; domain restrictions.
- Rational: f(x) = 1/x; asymptotes; excluded values.
- Equations with radicals: isolate the radical, square both sides, check for extraneous solutions.
- Rational equations: multiply by the LCD; check for excluded values.

Function transformations and notation apply to all: f(x + 2), -f(x), f(2x).

Desmos: graph to find intersections, check extraneous solutions and compare growth.""",
"practice": [
{"task": """A car worth $28,000 loses 12 percent of its value each year. Write a model and find its value after 5 years.""",
"answer": """V(t) = 28,000(0.88)^t. V(5) = 28,000 x 0.88^5, about 28,000 x 0.5277 = about $14,775."""},
{"task": """Table: x = 0, 1, 2, 3; y = 5, 15, 45, 135. Linear or exponential? Write the function.""",
"answer": """Ratios are constant (x3), so exponential: y = 5(3)^x."""},
{"task": """Solve: square root of (x + 6) = x. Check for extraneous solutions.""",
"answer": """Square: x + 6 = x^2; x^2 - x - 6 = 0; (x - 3)(x + 2) = 0, x = 3 or -2. Check: x = 3 gives root 9 = 3 (valid); x = -2 gives root 4 = 2, not -2 (extraneous). Solution: x = 3."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite (Advanced Math)", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Exponential growth and decay", "https://www.khanacademy.org/math/algebra"],
["OpenStax: College Algebra 2e (exponential functions)", "https://openstax.org/details/books/college-algebra-2e"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"]
]
},

"Ratios, rates, percents and units": {
"deeper": """Problem-Solving and Data Analysis is about 15 percent of SAT Math (5-7 questions). Ratios, rates, percents and units are its core.

Ratios and proportions:
- A ratio a:b means a parts to b parts; the total is a + b parts. In a 3:5 boys-to-girls ratio with 40 students, boys = 3/8 x 40 = 15.
- Proportions: set up equal ratios with consistent units; cross-multiply.

Rates and unit rates: miles per hour, dollars per pound, words per minute. Comparing unit rates finds better values.

Percents:
- Percent of: part = percent x whole.
- Percent change = (new - old)/old.
- Multiplier method: increase of 15 percent means multiply by 1.15; decrease of 15 percent means multiply by 0.85.
- Successive changes multiply.
- Reverse percent: if 120 is 80 percent of x, x = 150.
- Percentage points vs percent change.

Units and conversion (dimensional analysis):
- Multiply by conversion factors so units cancel: 60 miles/hour x 5,280 feet/mile x 1 hour/3,600 seconds = 88 feet/second.
- Area and volume conversions square or cube the factor: 1 square yard = 9 square feet; 1 cubic yard = 27 cubic feet.
- Density = mass / volume; population density = people / area.

Common traps: wrong base for percent change; forgetting to square conversion factors for areas; mixing units.

Desmos isn't usually needed here; careful setup is the key. Write units at each step.""",
"practice": [
{"task": """A store increases prices by 20 percent, then offers 25 percent off. What's the net percent change?""",
"answer": """1.20 x 0.75 = 0.90. A net 10 percent decrease."""},
{"task": """Convert 72 kilometers per hour to meters per second.""",
"answer": """72 km/h x 1,000 m/km x 1 h/3,600 s = 72,000/3,600 = 20 m/s."""},
{"task": """A recipe uses flour and sugar in a 5:2 ratio. How much sugar is needed with 12.5 cups of flour?""",
"answer": """5/2 = 12.5/s, so 5s = 25, s = 5 cups of sugar."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite (Problem-Solving and Data Analysis)", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Ratios, rates and percentages", "https://www.khanacademy.org/math"],
["OpenStax: Prealgebra 2e", "https://openstax.org/details/books/prealgebra-2e"],
["NIST: SI units and conversion", "https://www.nist.gov/pml/owm/metric-si/si-units"]
]
},

"Statistics and data displays": {
"deeper": """SAT statistics questions test understanding of center, spread and data displays, often conceptually rather than computationally.

Center:
- Mean: affected by outliers. Median: resistant.
- Effects of changes: adding an outlier above the mean raises the mean more than the median; removing the maximum lowers the mean.
- Comparing mean and median: in right-skewed data (long tail to the right, like incomes), the mean is greater than the median.

Spread:
- Range (max - min), IQR (Q3 - Q1) and standard deviation (typical distance from the mean).
- SAT conceptual question: which data set has the larger standard deviation? The one with values more spread out from the mean.
- Adding a constant to every value doesn't change spread; multiplying by a constant multiplies spread.

Data displays:
- Histograms: shape (symmetric, skewed), center and spread. Bars show frequencies of intervals.
- Box plots: five-number summary (min, Q1, median, Q3, max).
- Dot plots: individual values.
- Scatterplots: association (positive, negative, none), strength and form (linear or nonlinear); lines of best fit and residuals.
- Two-way tables: joint and conditional relative frequencies.

Frequency tables: compute mean from a frequency table by multiplying values by frequencies and dividing by total frequency. Median: find the middle position.

Margins of error: a sample statistic with a margin of error gives a plausible interval for the population parameter (e.g., 42 percent plus or minus 3 percent means between 39 and 45 percent is plausible). Larger samples generally produce smaller margins of error.

Desmos functions: mean(), median(), stdev(), quartile().""",
"practice": [
{"task": """Data: 3, 5, 5, 6, 8, 9, 40. Find the mean and median. Which better represents the center?""",
"answer": """Mean = 76/7, about 10.9. Median = 6. The median better represents the center because 40 is an outlier that pulls the mean up."""},
{"task": """A frequency table: score 1 (2 students), 2 (5), 3 (8), 4 (5). Find the mean and median.""",
"answer": """Total students = 20; sum = 2 + 10 + 24 + 20 = 56; mean = 2.8. Median: average of 10th and 11th values; positions 8-15 are 3s, so median = 3."""},
{"task": """Set A: 10, 20, 30, 40, 50. Set B: 28, 29, 30, 31, 32. Compare means and standard deviations without calculating.""",
"answer": """Both means are 30. Set A has a much larger standard deviation because its values are farther from the mean."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite (Problem-Solving and Data Analysis)", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Statistics and probability", "https://www.khanacademy.org/math/statistics-probability"],
["OpenStax: Introductory Statistics 2e", "https://openstax.org/details/books/introductory-statistics-2e"],
["Seeing Theory (Brown University)", "https://seeing-theory.brown.edu/"]
]
},

"Probability, sampling and study design": {
"deeper": """These questions test statistical reasoning: what conclusions data can support.

Probability:
- P(A) = favorable / total.
- From two-way tables: P(A given B) = count of (A and B) / count of B. Read the condition carefully: "Of the students who play an instrument, what fraction are in grade 11?" uses the instrument total as denominator.
- Complement, independent events (multiply), mutually exclusive events (add).

Sampling:
- Population vs sample.
- Random sampling allows generalizing from sample to population.
- Bias: convenience samples, voluntary response samples (online polls) and undercoverage produce biased results.
- A sample can only generalize to the population it was drawn from (a survey of a high school's seniors can't generalize to all students in the state).
- Larger random samples reduce variability (and margin of error), but don't fix bias.

Study design:
- Observational study: researchers observe without assigning treatments. It can show association, not causation.
- Experiment: researchers assign treatments. Random assignment allows cause-and-effect conclusions.
- Conclusions summary:
  - Random sampling + random assignment: causal conclusions generalizable to the population.
  - Random assignment only: causal conclusions for the participants (or similar people).
  - Random sampling only: associations generalizable to the population.
  - Neither: associations only for the sample.

Margin of error: a 95 percent confidence interval estimate plus or minus margin of error gives plausible values for the population; it doesn't cover all individuals.

SAT answers about conclusions are cautious: "the results suggest that, for students at the school, ..." Choose the answer that matches the study's design limits.""",
"practice": [
{"task": """Researchers randomly selected 500 adults in a city and found those who exercise regularly report less stress. Can they conclude exercise reduces stress for adults in the city?""",
"answer": """No. Random sampling allows generalizing the association to adults in the city, but it's an observational study (no random assignment), so causation can't be concluded. People who exercise might differ in other ways (income, free time)."""},
{"task": """Two-way table: 60 students play sports (20 are in band); 40 don't play sports (25 are in band). What's P(sports given band)?""",
"answer": """Band total = 20 + 25 = 45. P(sports given band) = 20/45 = 4/9, about 0.44."""},
{"task": """A website poll asks visitors whether they support a new park; 80 percent say yes. What's the problem?""",
"answer": """It's a voluntary response sample: people with strong opinions are more likely to respond, and visitors may not represent the population. The result is likely biased and can't be generalized."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite (Problem-Solving and Data Analysis)", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Study design", "https://www.khanacademy.org/math/statistics-probability"],
["OpenStax: Introductory Statistics 2e (sampling and data)", "https://openstax.org/details/books/introductory-statistics-2e"],
["American Statistical Association", "https://www.amstat.org/"]
]
},

"Area, perimeter and volume": {
"deeper": """Geometry and Trigonometry is about 15 percent of SAT Math. The reference sheet in Bluebook includes key formulas: area of circle, rectangle, triangle; Pythagorean theorem; special right triangles; volumes of rectangular prism, cylinder, sphere, cone and pyramid; and facts such as the number of degrees in a circle (360), radians in a circle (2 pi) and degrees in a triangle (180). Still, memorize them to save time.

Area and perimeter:
- Rectangle A = lw; P = 2l + 2w. Triangle A = (1/2)bh. Circle A = pi r^2; C = 2 pi r. Trapezoid A = (1/2)(b1 + b2)h. Parallelogram A = bh.
- Composite figures: add or subtract simple shapes.
- Shaded regions: total area minus unshaded.

Volume and surface area:
- Rectangular prism V = lwh; SA = 2(lw + lh + wh).
- Cylinder V = pi r^2 h; SA = 2 pi r^2 + 2 pi r h.
- Cone V = (1/3) pi r^2 h. Sphere V = (4/3) pi r^3. Pyramid V = (1/3) lwh (base area x height / 3).

Scaling: if lengths scale by k, area scales by k^2 and volume by k^3. Doubling the radius of a sphere multiplies its volume by 8.

Word problems: identify the shape and dimensions; watch units (inches vs feet; square or cubic units); convert as needed.

Working backward: "A cylinder has volume 72 pi and height 8; find the radius": pi r^2 (8) = 72 pi, r^2 = 9, r = 3.

Student-produced responses often ask for areas or volumes; if the answer involves pi, read whether to give a decimal or a coefficient (e.g., "the volume is k pi; what is k?").""",
"practice": [
{"task": """A cone has volume 96 pi cubic cm and radius 6 cm. Find its height.""",
"answer": """(1/3) pi (36) h = 96 pi, so 12h = 96, h = 8 cm."""},
{"task": """A square of side 10 contains a circle inscribed in it. Find the area outside the circle but inside the square.""",
"answer": """Square area 100; circle radius 5, area 25 pi. Difference: 100 - 25 pi, about 21.46."""},
{"task": """If a cube's side length triples, by what factor do its surface area and volume change?""",
"answer": """Surface area by 3^2 = 9; volume by 3^3 = 27."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite (Geometry and Trigonometry)", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Geometry", "https://www.khanacademy.org/math/geometry"],
["OpenStax: Prealgebra 2e (geometry)", "https://openstax.org/details/books/prealgebra-2e"],
["GeoGebra (free geometry tools)", "https://www.geogebra.org/"]
]
},

"Lines, angles and triangles": {
"deeper": """SAT geometry often asks you to find angle measures and lengths using relationships among lines, angles and triangles.

Lines and angles:
- Vertical angles are equal; a linear pair sums to 180 degrees.
- Parallel lines cut by a transversal: corresponding, alternate interior and alternate exterior angles are equal; same-side interior angles sum to 180.
- Angles around a point sum to 360.

Triangles:
- Angles sum to 180; exterior angle equals the sum of the two remote interior angles.
- Isosceles: equal sides opposite equal angles.
- Triangle inequality: each side is less than the sum of the other two and greater than their difference.
- Larger angles are opposite longer sides.

Congruence and similarity:
- Congruent triangles (SSS, SAS, ASA, AAS, HL) have equal corresponding sides and angles.
- Similar triangles (AA, SAS similarity, SSS similarity) have proportional sides and equal angles.
- A line parallel to one side of a triangle creates a smaller similar triangle (the triangle proportionality theorem).
- In similar figures, ratio of areas is the square of the ratio of sides.

Polygons: interior angle sum (n - 2) x 180; regular polygon interior angle (n - 2)180/n; exterior angles sum to 360.

Strategy:
- Mark all known angles on a sketch.
- Look for parallel lines, isosceles triangles and similar triangles.
- Write equations from angle relationships (e.g., 3x + 15 and 2x + 40 are vertical angles, so 3x + 15 = 2x + 40, x = 25).
- Figures are drawn to scale unless stated otherwise on the digital SAT, but don't rely on measurement; reason from properties.""",
"practice": [
{"task": """Two parallel lines are cut by a transversal. One angle is (4x + 10) and its same-side interior angle is (2x + 50). Find x.""",
"answer": """Same-side interior angles are supplementary: 4x + 10 + 2x + 50 = 180; 6x = 120; x = 20."""},
{"task": """In triangle ABC, DE is parallel to BC with D on AB and E on AC. AD = 4, DB = 6, AE = 5. Find EC.""",
"answer": """Triangle proportionality: AD/DB = AE/EC; 4/6 = 5/EC; EC = 7.5."""},
{"task": """Can a triangle have sides 4, 7 and 12? Explain.""",
"answer": """No: 4 + 7 = 11 < 12, violating the triangle inequality."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite (Geometry and Trigonometry)", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: High school geometry", "https://www.khanacademy.org/math/geometry"],
["Math is Fun: Geometry", "https://www.mathsisfun.com/geometry/index.html"],
["GeoGebra", "https://www.geogebra.org/"]
]
},

"Right triangles and trigonometry": {
"deeper": """Right triangle trigonometry and the Pythagorean theorem appear in several SAT Math questions each test.

Pythagorean theorem: a^2 + b^2 = c^2. Know triples: 3-4-5, 5-12-13, 8-15-17, 7-24-25 and multiples (6-8-10, 9-12-15).

Special right triangles (on the reference sheet):
- 45-45-90: sides x, x, x root 2.
- 30-60-90: sides x, x root 3, 2x (short leg opposite 30, long leg opposite 60, hypotenuse 2x).

Trig ratios (SOH CAH TOA): sin = opposite/hypotenuse, cos = adjacent/hypotenuse, tan = opposite/adjacent.

Key SAT relationship: sin x = cos(90 - x). So if sin(a) = cos(b), then a + b = 90 (for acute angles). Example: if sin(2x + 10) = cos(3x - 20), then 2x + 10 + 3x - 20 = 90, x = 20.

Similar right triangles have equal trig ratios: trig ratios depend only on the angle, not the size.

Radians: 180 degrees = pi radians. Convert by multiplying by pi/180 or 180/pi. Common: 30 degrees = pi/6, 45 = pi/4, 60 = pi/3, 90 = pi/2.

Unit circle (occasionally): coordinates (cos theta, sin theta); signs by quadrant.

Applications: angles of elevation/depression, ramps, ladders, shadows. Draw a right triangle, label the known side and angle and choose the ratio.

Desmos: set degree or radian mode in settings; compute sin, cos and tan values.""",
"practice": [
{"task": """In right triangle XYZ with right angle at Z, sin X = 12/13. Find cos X and tan X, and sin Y.""",
"answer": """Sides: opposite X = 12, hypotenuse 13, adjacent = 5. cos X = 5/13; tan X = 12/5. sin Y = cos X = 5/13."""},
{"task": """An equilateral triangle has side 10. Find its height and area.""",
"answer": """The height splits it into two 30-60-90 triangles with short leg 5, so height = 5 root 3. Area = (1/2)(10)(5 root 3) = 25 root 3, about 43.3."""},
{"task": """Convert 150 degrees to radians and 5 pi/4 radians to degrees.""",
"answer": """150 x pi/180 = 5 pi/6. 5 pi/4 x 180/pi = 225 degrees."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite (Geometry and Trigonometry)", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Trigonometry", "https://www.khanacademy.org/math/trigonometry"],
["OpenStax: Algebra and Trigonometry 2e", "https://openstax.org/details/books/algebra-and-trigonometry-2e"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"]
]
},

"Circles": {
"deeper": """Circle questions on the SAT cover arc length, sector area, angle relationships and equations of circles.

Basic measures: circumference 2 pi r; area pi r^2; a full circle is 360 degrees or 2 pi radians.

Arcs and sectors:
- Arc length = (central angle / 360) x 2 pi r, or r theta with theta in radians.
- Sector area = (central angle / 360) x pi r^2, or (1/2) r^2 theta in radians.
- The fraction of the circle is the key idea: a 90-degree sector is 1/4 of the circle.

Angles:
- A central angle equals its intercepted arc's measure.
- An inscribed angle is half its intercepted arc.
- An angle inscribed in a semicircle is 90 degrees.
- A tangent line is perpendicular to the radius at the point of tangency.
- Two tangent segments from the same external point are equal.

Equation of a circle: (x - h)^2 + (y - k)^2 = r^2, center (h, k), radius r.
- From expanded form, complete the square for x and y: x^2 + y^2 + 6x - 4y - 3 = 0 becomes (x + 3)^2 + (y - 2)^2 = 16: center (-3, 2), radius 4.
- A point is inside, on or outside a circle depending on whether its distance from the center is less than, equal to or greater than r.

Desmos: graph circle equations directly to check center and radius; plot points to check location.""",
"practice": [
{"task": """A circle has radius 9. Find the arc length and sector area for a central angle of 40 degrees.""",
"answer": """Arc = (40/360) x 18 pi = 2 pi, about 6.28. Sector = (40/360) x 81 pi = 9 pi, about 28.27."""},
{"task": """Find the center and radius: x^2 + y^2 - 10x + 8y + 32 = 0.""",
"answer": """(x - 5)^2 + (y + 4)^2 = -32 + 25 + 16 = 9. Center (5, -4), radius 3."""},
{"task": """An inscribed angle intercepts an arc of 110 degrees. What's the inscribed angle? What's the central angle intercepting the same arc?""",
"answer": """Inscribed angle = 55 degrees; central angle = 110 degrees."""}
],
"sources": [
["College Board: Assessment Framework for the Digital SAT Suite (Geometry and Trigonometry)", "https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf"],
["Khan Academy: Circles", "https://www.khanacademy.org/math/geometry"],
["OpenStax: Algebra and Trigonometry 2e (circles and radians)", "https://openstax.org/details/books/algebra-and-trigonometry-2e"],
["Desmos graphing calculator", "https://www.desmos.com/calculator"]
]
},

"Registration, accommodations and test day": {
"deeper": """Smooth logistics protect your score. Always confirm current details on the College Board's SAT site, since dates, fees and policies change.

Registration:
- Register through your College Board account before the deadline (late registration costs extra and may not be available).
- Many states and districts give the SAT free during the school day (SAT School Day).
- Fee waivers for eligible students (ask your counselor) cover registration and include benefits such as free score sends and college application fee waivers at participating colleges.
- You can send scores to colleges for free for a limited time around testing; later reports cost extra. With Score Choice, you can choose which test dates to send, unless a college requires all scores.

Devices and Bluebook:
- Install Bluebook on a laptop or tablet (Windows, Mac, iPad or school-managed Chromebook) and complete exam setup before test day to get your admission ticket.
- Students who don't have an eligible device can request one from the College Board ahead of time.
- Bring your device fully charged and a charger; testing centers may not guarantee outlets.
- Take a full practice test in Bluebook on the same device.

Accommodations:
- Students with disabilities can request accommodations (extended time, extra breaks, assistive technology, large text, a reader) through the College Board's Services for Students with Disabilities (SSD), usually via the school's SSD coordinator. Approval takes several weeks, so apply early. Once approved, accommodations usually apply to all College Board tests.
- English learners can use supports such as approved word-to-word bilingual glossaries and extended time on SAT School Day in many states.

Test day checklist:
- Charged device with Bluebook updated, charger, admission ticket (printed or on phone, following current rules), acceptable photo ID.
- Pencils and pen for scratch work (scratch paper is provided).
- Optional approved calculator (Desmos is built in).
- Snack and water for the break; a watch without alarms.
- Arrive early (doors typically open by 7:45 a.m. for weekend tests; check your ticket).

During the test: follow the module pacing plan, use flag and return and answer every question. If a technical issue occurs, raise your hand; Bluebook saves progress.

After: scores are typically available in your College Board account within days to a couple of weeks; check the posted schedule.""",
"practice": [
{"task": """Create a 2-week logistics countdown before a weekend SAT.""",
"answer": """Two weeks out: confirm registration and testing center; install and update Bluebook; complete exam setup; take a full practice test on the same device. One week out: check ID; plan route; confirm approved calculator if using one. Night before: charge device, pack charger, ID, admission ticket, pencils, snack and water; sleep well. Morning: eat, arrive early."""},
{"task": """A student with dyslexia wants extended time. What steps should they take, and when?""",
"answer": """Work with the school's SSD coordinator to submit a request to College Board SSD with documentation (or school-based eligibility when the student has an IEP or 504 plan using the accommodation), at least several weeks to months before the test. Check approval status before registering; practice in Bluebook with the approved accommodation settings."""},
{"task": """Why should students take practice tests on the same device they'll use on test day?""",
"answer": """It builds familiarity with the screen, keyboard and tools (Desmos, annotation, flagging), reveals technical problems early (battery life, updates, compatibility) and reduces test-day stress."""}
],
"sources": [
["College Board: SAT registration and test day", "https://satsuite.collegeboard.org/sat"],
["College Board: Services for Students with Disabilities", "https://accommodations.collegeboard.org/"],
["College Board: Bluebook testing app", "https://bluebook.collegeboard.org/"],
["BigFuture: Fee waivers and college planning", "https://bigfuture.collegeboard.org/"]
]
},

"Final review, score goals and retakes": {
"deeper": """The final stretch is about consolidating skills, maximizing module 1 accuracy and making smart decisions about retakes.

Final two weeks:
- Take one or two full Bluebook practice tests at the same time of day as the real test.
- Review the error log and redo missed questions without looking at solutions.
- Drill high-frequency rules (boundaries, agreement, transitions, rhetorical synthesis) and high-frequency math (linear equations, systems, quadratics, percents, Desmos skills).
- Practice module 1 accuracy: slow down on easy and medium questions.
- Light review the final two days; prioritize sleep.

Interpreting scores:
- Compare your scores to your colleges' middle-50 ranges and scholarship requirements.
- Use the score report's domain-level performance to target practice.
- Percentiles show how you compare nationally.

Retake strategy:
- Many students take the SAT two or three times. Gains are more likely with targeted preparation between attempts.
- Retake when practice scores show improvement above your official score.
- Superscoring: many colleges combine your best R&W and Math scores across dates. Check each college's policy.
- Score Choice lets you choose which dates to send, unless a college requires all scores.

Test-optional landscape: many colleges remain test-optional, but several selective colleges reinstated testing requirements beginning in 2024-2025. Scores can also matter for merit scholarships, course placement and some state programs (for example, some state merit scholarships use SAT or ACT scores). Check each college's current policy.

Test anxiety: evidence-based strategies include reappraising arousal as excitement or energy (Jamieson and colleagues), brief expressive writing about worries before testing (Ramirez and Beilock, 2011), slow breathing and treating practice tests as rehearsal.

Perspective: your score is one part of your application. The skills built (careful reading, precise writing, quantitative reasoning) serve you in college regardless.""",
"practice": [
{"task": """A student scored 1250 (R&W 640, Math 610) in March and 1290 (R&W 620, Math 670) in June. What's the superscore? Should they retake?""",
"answer": """Superscore: best R&W 640 + best Math 670 = 1310. Retake if their colleges superscore, their practice tests show they can exceed these scores and they have time for targeted prep (for example, R&W conventions). If 1310 already exceeds target colleges' middle-50 ranges, a retake may not be needed."""},
{"task": """List five high-yield review topics for the final week.""",
"answer": """(1) Boundaries punctuation rules. (2) Transitions by relationship type. (3) Rhetorical synthesis: read the goal first. (4) Linear equations and systems, including number-of-solutions questions. (5) Quadratics in all three forms and Desmos techniques. (Also percents and data interpretation.)"""},
{"task": """Explain the research on reappraising test anxiety and how to apply it.""",
"answer": """Studies by Jeremy Jamieson and colleagues found that students told that physiological arousal (a racing heart) can help performance scored higher on GRE math questions than controls. Apply it: when you feel nervous, interpret it as your body preparing to perform ("This energy helps me focus"), then use slow breathing and your pacing plan."""}
],
"sources": [
["Ramirez and Beilock, Writing about testing worries boosts exam performance (Science, 2011)", "https://doi.org/10.1126/science.1199427"],
["Jamieson et al., Turning the knots in your stomach into bows (Journal of Experimental Social Psychology, 2010)", "https://doi.org/10.1016/j.jesp.2009.08.015"],
["College Board: How SAT scores are calculated", "https://satsuite.collegeboard.org/sat/scores/understanding-scores/how-scores-are-calculated"],
["BigFuture: College search and test policies", "https://bigfuture.collegeboard.org/"]
]
},

}
