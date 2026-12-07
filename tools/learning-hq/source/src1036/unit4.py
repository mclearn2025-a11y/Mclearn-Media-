UNIT = {
"title": "Mathematics",
"summary": "Number and quantity, algebra, functions, geometry, trigonometry, and statistics and probability, the content of the ACT Math section.",
"lessons": [
{
"title": "Numbers, ratios, percents and exponents",
"objective": "Solve problems with fractions, ratios, proportions, percents, exponents and radicals quickly and accurately.",
"content": """Number skills appear throughout the Math section, both as their own questions and inside algebra and geometry problems.

Fractions and decimals. To add or subtract fractions, use a common denominator: 1/3 + 1/4 = 4/12 + 3/12 = 7/12. To multiply, multiply straight across; to divide, multiply by the reciprocal: (2/3) ÷ (4/5) = (2/3)(5/4) = 10/12 = 5/6. Know common equivalents: 1/8 = 0.125, 1/5 = 0.2, 1/4 = 0.25, 1/3 ≈ 0.333, 3/8 = 0.375, 1/2 = 0.5.

Ratios and proportions. A ratio compares quantities: if the ratio of boys to girls is 3:5, then boys are 3/8 of the class. Set up proportions with matching units: if 4 pens cost $6, then 10 pens cost x: 4/6 = 10/x, so x = 15. Rates such as miles per hour follow distance = rate × time. Unit conversions multiply by fractions equal to 1: 90 minutes × (1 hour / 60 minutes) = 1.5 hours.

Percents. Percent means per hundred. Part = percent × whole. 30% of 80 is 0.3 × 80 = 24. To find what percent 18 is of 72: 18/72 = 0.25 = 25%. Percent change = (new − old) / old × 100%. A price rising from $40 to $50 is a 25% increase; falling from $50 to $40 is a 20% decrease. Successive percent changes multiply: a 20% increase followed by a 20% decrease gives 1.2 × 0.8 = 0.96, a net 4% decrease, not zero.

Exponents. Rules: a^m · a^n = a^(m+n); a^m / a^n = a^(m−n); (a^m)^n = a^(mn); (ab)^n = a^n b^n; a^0 = 1 for a ≠ 0; a^(−n) = 1/a^n; a^(1/n) = the nth root of a; a^(m/n) = (nth root of a)^m. Example: 8^(2/3) = (cube root of 8)^2 = 2^2 = 4.

Radicals. √(ab) = √a · √b. Simplify by factoring out perfect squares: √72 = √36 · √2 = 6√2. Add only like radicals: 3√2 + 5√2 = 8√2. Rationalize denominators: 1/√2 = √2/2.

Scientific notation: 3.2 × 10^5 = 320,000. Multiply by multiplying the coefficients and adding exponents.

Number properties. Integers include negatives and zero. Primes have exactly two factors; 2 is the only even prime, and 1 is not prime. Know divisibility, greatest common factor and least common multiple: the LCM of 6 and 8 is 24. Absolute value is distance from zero: |−7| = 7. Even × any integer is even; odd × odd is odd.

Complex numbers. i = √(−1), so i^2 = −1. Add by combining real and imaginary parts; multiply like binomials: (2 + i)(3 − i) = 6 − 2i + 3i − i^2 = 6 + i + 1 = 7 + i.

Matrices appear occasionally: add matching entries; multiply rows by columns.

Calculator use. A calculator helps with arithmetic, but many number questions are faster mentally. Use the calculator to check, not to think.""",
"example": """A jacket originally costs $80. It is marked down 25%, then a further 10% is taken off the sale price. What is the final price?

After the first discount: 80 × 0.75 = 60. After the second: 60 × 0.90 = 54. The final price is $54. A common trap is to add the discounts to 35% and get $52; successive discounts multiply rather than add.""",
"terms": [
{"t": "Percent change", "d": "(new − old) ÷ old × 100%."},
{"t": "Fractional exponent", "d": "a^(m/n) means the nth root of a, raised to the m power."},
{"t": "Imaginary unit", "d": "i, defined so that i squared equals −1."}
],
"apply": "Write and solve one problem of each type: a proportion, a percent increase, successive percent changes, a fractional exponent and a complex number product. Check each with a calculator.",
"quiz": [
{"q": "What is 16^(3/4)?", "choices": ["6", "8", "12", "64"], "answer": 1, "explanation": "The fourth root of 16 is 2, and 2 cubed is 8."},
{"q": "A population grows from 200 to 250. What is the percent increase?", "choices": ["20%", "25%", "50%", "80%"], "answer": 1, "explanation": "(250 − 200)/200 = 0.25."},
{"q": "Simplify √50.", "choices": ["25√2", "5√2", "10√5", "2√5"], "answer": 1, "explanation": "√50 = √25 · √2 = 5√2."}
]
},
{
"title": "Linear equations, inequalities and systems",
"objective": "Solve linear equations, inequalities and systems, and work with slope and lines in the coordinate plane.",
"content": """Algebra is the largest content area on ACT Math. Linear equations and lines appear on almost every test.

Solving linear equations. Undo operations in reverse order, doing the same to both sides. 3(x − 4) + 2 = 17 → 3x − 12 + 2 = 17 → 3x − 10 = 17 → 3x = 27 → x = 9. With fractions, multiply both sides by the common denominator to clear them.

Solving for a variable in a formula: from A = (1/2)bh, solve for h: h = 2A/b.

Inequalities work like equations, except multiplying or dividing by a negative number reverses the inequality: −2x > 6 → x < −3. Absolute value inequalities: |x − 3| < 5 means −5 < x − 3 < 5, so −2 < x < 8; |x − 3| > 5 means x − 3 > 5 or x − 3 < −5, so x > 8 or x < −2.

Slope measures steepness: m = (y₂ − y₁)/(x₂ − x₁). Through (1, 2) and (4, 11), m = 9/3 = 3. Positive slope rises to the right, negative falls, zero is horizontal, and a vertical line has undefined slope.

Forms of a line:
- Slope-intercept: y = mx + b, where b is the y-intercept.
- Point-slope: y − y₁ = m(x − x₁).
- Standard: Ax + By = C, with slope −A/B.
Parallel lines have equal slopes. Perpendicular lines have slopes that are negative reciprocals, such as 2 and −1/2.

Midpoint of (x₁, y₁) and (x₂, y₂): ((x₁ + x₂)/2, (y₁ + y₂)/2). Distance: √((x₂ − x₁)² + (y₂ − y₁)²), which is the Pythagorean theorem.

Systems of two linear equations:
- Substitution: solve one equation for a variable and substitute.
- Elimination: add or subtract multiples of the equations to cancel a variable. From x + y = 10 and x − y = 4, adding gives 2x = 14, so x = 7 and y = 3.
A system has one solution if the lines intersect, no solution if they are parallel, with the same slope but different intercepts, and infinitely many if they are the same line.

Word problems. Define a variable, translate words to symbols, and check that you answered the question asked. Is means equals; of often means multiply; more than means add. Example: A phone plan costs $25 a month plus $0.10 per text. If a bill is $37, how many texts? 25 + 0.10t = 37, t = 120.

Strategies:
- Backsolving: plug the answer choices into the equation, starting with a middle value.
- Picking numbers: when choices contain variables, choose simple values for the variables, compute the result, and test which choice gives the same result.
- Check reasonableness: a negative number of people or a speed of 900 miles per hour on a bicycle signals an error.""",
"example": """Line L passes through (2, 5) and is perpendicular to y = (2/3)x − 1. What is its equation?

The given slope is 2/3, so the perpendicular slope is −3/2. Using point-slope: y − 5 = −(3/2)(x − 2) → y = −(3/2)x + 3 + 5 → y = −(3/2)x + 8.""",
"terms": [
{"t": "Slope", "d": "Rise over run: (y₂ − y₁)/(x₂ − x₁)."},
{"t": "Perpendicular slopes", "d": "Negative reciprocals, whose product is −1."},
{"t": "Backsolving", "d": "Testing answer choices in the problem to find the one that works."}
],
"apply": "Write a real-life word problem that leads to a system of two linear equations, such as ticket sales at two prices. Solve it by substitution and by elimination.",
"quiz": [
{"q": "Solve 5 − 2x ≥ 11.", "choices": ["x ≥ −3", "x ≤ −3", "x ≥ 3", "x ≤ 3"], "answer": 1, "explanation": "−2x ≥ 6, and dividing by −2 reverses the sign: x ≤ −3."},
{"q": "What is the slope of the line 4x − 2y = 8?", "choices": ["−2", "2", "4", "−1/2"], "answer": 1, "explanation": "y = 2x − 4, so the slope is 2."},
{"q": "If x + y = 12 and x − y = 2, what is x?", "choices": ["5", "6", "7", "10"], "answer": 2, "explanation": "Adding gives 2x = 14, so x = 7."}
]
},
{
"title": "Quadratics, polynomials and functions",
"objective": "Factor and solve quadratics, work with polynomials, and interpret function notation, graphs and transformations.",
"content": """Quadratics. A quadratic has the form ax² + bx + c. Key factoring patterns:
- Common factor: 3x² + 6x = 3x(x + 2).
- Trinomials: x² + 5x + 6 = (x + 2)(x + 3), since 2 and 3 multiply to 6 and add to 5.
- Difference of squares: a² − b² = (a + b)(a − b).
- Perfect squares: (a + b)² = a² + 2ab + b²; (a − b)² = a² − 2ab + b².

Solving quadratics: set equal to zero and factor, then use the zero product property: x² − x − 12 = 0 → (x − 4)(x + 3) = 0 → x = 4 or x = −3. When factoring fails, use the quadratic formula: x = [−b ± √(b² − 4ac)] / (2a). The discriminant, b² − 4ac, tells the number of real solutions: positive, two; zero, one; negative, none real, two complex. The sum of the roots is −b/a and the product is c/a.

The graph of y = ax² + bx + c is a parabola, opening up if a > 0 and down if a < 0. The vertex has x-coordinate −b/(2a). Vertex form y = a(x − h)² + k has vertex (h, k). The x-intercepts are the roots.

Polynomials. Add by combining like terms; multiply by distributing. The degree is the highest exponent. If p(a) = 0, then (x − a) is a factor. Rational expressions are simplified by factoring and canceling common factors: (x² − 9)/(x − 3) = x + 3 for x ≠ 3.

Functions. A function assigns each input exactly one output. Notation: f(x) = 2x + 1 means f(3) = 7. Composite functions: f(g(x)) means apply g first, then f. If f(x) = x² and g(x) = x + 1, f(g(2)) = f(3) = 9. Domain is the set of allowed inputs; watch for division by zero and square roots of negatives. Range is the set of outputs.

Reading graphs: f(a) is the y-value at x = a; the zeros are where the graph crosses the x-axis; increasing and decreasing intervals describe slope direction.

Transformations of y = f(x):
- f(x) + k shifts up k; f(x) − k shifts down.
- f(x − h) shifts right h; f(x + h) shifts left.
- −f(x) reflects over the x-axis; f(−x) reflects over the y-axis.
- a·f(x) stretches vertically if |a| > 1.

Exponential functions: y = a·b^x grows if b > 1 and decays if 0 < b < 1. Growth by r percent per period: A = P(1 + r)^t. Compound interest: A = P(1 + r/n)^(nt).

Logarithms: log_b(x) = y means b^y = x. log₂ 8 = 3. Rules: log(ab) = log a + log b; log(a/b) = log a − log b; log(a^n) = n log a.

Sequences: arithmetic sequences add a constant difference, aₙ = a₁ + (n − 1)d; geometric sequences multiply by a constant ratio, aₙ = a₁ · r^(n−1).""",
"example": """f(x) = x² − 4x + 1. What is the minimum value of f?

The parabola opens up, so the minimum is at the vertex. x = −(−4)/(2·1) = 2. f(2) = 4 − 8 + 1 = −3. The minimum value is −3.""",
"terms": [
{"t": "Discriminant", "d": "b² − 4ac, which tells how many real solutions a quadratic has."},
{"t": "Vertex form", "d": "y = a(x − h)² + k, with vertex (h, k)."},
{"t": "Composite function", "d": "f(g(x)), applying g first and then f."}
],
"apply": "Choose three quadratics: one that factors, one that needs the quadratic formula and one with no real roots. Solve each and sketch its parabola, marking the vertex and intercepts.",
"quiz": [
{"q": "What are the solutions of x² − 9x + 20 = 0?", "choices": ["4 and 5", "−4 and −5", "2 and 10", "−2 and 10"], "answer": 0, "explanation": "(x − 4)(x − 5) = 0."},
{"q": "If f(x) = 3x − 2 and g(x) = x², what is f(g(3))?", "choices": ["25", "49", "7", "27"], "answer": 0, "explanation": "g(3) = 9, f(9) = 27 − 2 = 25."},
{"q": "The graph of y = (x − 2)² + 5 has its vertex at", "choices": ["(2, 5)", "(−2, 5)", "(2, −5)", "(5, 2)"], "answer": 0, "explanation": "Vertex form a(x − h)² + k has vertex (h, k)."}
]
},
{
"title": "Geometry: angles, triangles, polygons and circles",
"objective": "Apply angle relationships, triangle properties, area and volume formulas, and circle relationships.",
"content": """The ACT gives few formulas, so memorize these.

Angles. A straight line measures 180°; angles around a point sum to 360°. Vertical angles are equal. When parallel lines are cut by a transversal, corresponding angles and alternate interior angles are equal, and same-side interior angles sum to 180°.

Triangles. Interior angles sum to 180°. An exterior angle equals the sum of the two remote interior angles. The longest side is opposite the largest angle. The triangle inequality: any side is less than the sum of the other two. Isosceles triangles have two equal sides and two equal base angles; equilateral triangles have all sides equal and all angles 60°.

Area of a triangle = (1/2)bh, where h is perpendicular to b.

Right triangles. The Pythagorean theorem: a² + b² = c². Common triples: 3-4-5, 5-12-13, 8-15-17, 7-24-25, and their multiples, such as 6-8-10. Special right triangles: in a 45-45-90 triangle, sides are x, x, x√2; in a 30-60-90 triangle, sides are x, x√3, 2x, with x opposite 30° and 2x the hypotenuse.

Similar triangles have equal angles and proportional sides. If the scale factor is k, areas scale by k² and volumes of similar solids by k³.

Polygons. The sum of interior angles of an n-sided polygon is (n − 2) × 180°. Each interior angle of a regular polygon is that sum divided by n. Exterior angles of any polygon sum to 360°.
- Rectangle area = lw; perimeter = 2l + 2w.
- Square area = s²; diagonal = s√2.
- Parallelogram area = bh.
- Trapezoid area = (1/2)(b₁ + b₂)h.

Circles. Radius r, diameter d = 2r. Circumference = 2πr = πd. Area = πr². An arc's length is (central angle/360) × 2πr; a sector's area is (central angle/360) × πr². An inscribed angle is half the central angle that intercepts the same arc. A tangent line is perpendicular to the radius at the point of tangency. Equation of a circle with center (h, k) and radius r: (x − h)² + (y − k)² = r².

Solids.
- Rectangular prism volume = lwh; surface area = 2(lw + lh + wh).
- Cube volume = s³.
- Cylinder volume = πr²h.
- Cone volume = (1/3)πr²h.
- Sphere volume = (4/3)πr³.
- Pyramid volume = (1/3) × base area × height.

Strategies. Draw and label figures. Mark equal sides and angles. Look for hidden right triangles, especially by dropping a perpendicular. If a figure is not drawn to scale, don't trust its appearance. For composite shapes, add or subtract simpler areas.""",
"example": """A ladder 13 feet long leans against a wall with its base 5 feet from the wall. How high up the wall does it reach?

The ladder, wall and ground form a right triangle with hypotenuse 13 and one leg 5. Recognizing the 5-12-13 triple, the height is 12 feet. Check: 5² + 12² = 25 + 144 = 169 = 13².""",
"terms": [
{"t": "Pythagorean theorem", "d": "In a right triangle, a² + b² = c², where c is the hypotenuse."},
{"t": "30-60-90 triangle", "d": "A right triangle with sides in the ratio x : x√3 : 2x."},
{"t": "Inscribed angle", "d": "An angle with its vertex on a circle, equal to half its intercepted central angle."}
],
"apply": "Make a one-page formula sheet from this lesson from memory, then check it. Repeat daily for a week until you can write it perfectly in five minutes.",
"quiz": [
{"q": "What is the sum of the interior angles of a hexagon?", "choices": ["540°", "720°", "900°", "1080°"], "answer": 1, "explanation": "(6 − 2) × 180° = 720°."},
{"q": "A circle has area 36π. What is its circumference?", "choices": ["6π", "12π", "18π", "36π"], "answer": 1, "explanation": "r² = 36, r = 6, circumference = 2π(6) = 12π."},
{"q": "In a 30-60-90 triangle, the hypotenuse is 10. How long is the side opposite 30°?", "choices": ["5", "5√3", "10√3", "20"], "answer": 0, "explanation": "The side opposite 30° is half the hypotenuse."}
]
},
{
"title": "Trigonometry",
"objective": "Use right-triangle trigonometry, the unit circle, radians and basic trigonometric graphs and identities.",
"content": """Trigonometry questions are a small but reliable part of ACT Math, and most use only a few ideas.

Right-triangle trigonometry. For an acute angle θ in a right triangle, SOH-CAH-TOA:
- sin θ = opposite / hypotenuse.
- cos θ = adjacent / hypotenuse.
- tan θ = opposite / adjacent.
The reciprocal functions are csc θ = 1/sin θ, sec θ = 1/cos θ and cot θ = 1/tan θ.

In a 3-4-5 right triangle, with θ opposite the side 3, sin θ = 3/5, cos θ = 4/5 and tan θ = 3/4.

Complementary angles: sin θ = cos(90° − θ).

Finding sides. If a ramp makes a 20° angle with the ground and is 10 feet long, its height is 10 sin 20°. The ACT often asks which expression gives a length rather than requiring a decimal.

Angles of elevation and depression are measured from the horizontal.

Key identities:
- sin²θ + cos²θ = 1.
- tan θ = sin θ / cos θ.
Example: if sin θ = 5/13 and θ is acute, cos θ = 12/13, since 1 − 25/169 = 144/169.

Radians. 180° = π radians. To convert degrees to radians multiply by π/180; radians to degrees multiply by 180/π. 90° = π/2, 60° = π/3, 45° = π/4, 30° = π/6.

The unit circle is a circle of radius 1 centered at the origin. For an angle θ measured from the positive x-axis, the point on the circle is (cos θ, sin θ). Key values:
- 0°: (1, 0). 90°: (0, 1). 180°: (−1, 0). 270°: (0, −1).
- 30°: (√3/2, 1/2). 45°: (√2/2, √2/2). 60°: (1/2, √3/2).
Signs by quadrant: all functions positive in quadrant I, sine positive in II, tangent positive in III, cosine positive in IV, remembered as All Students Take Calculus.

Graphs. y = a sin(bx) + d has amplitude |a|, period 2π/|b| and midline y = d. y = sin x has period 2π, amplitude 1 and ranges from −1 to 1.

Laws for non-right triangles. The ACT usually provides these if needed:
- Law of sines: a/sin A = b/sin B = c/sin C.
- Law of cosines: c² = a² + b² − 2ab cos C.
Know when to use each: law of sines with two angles and a side, or two sides and a non-included angle; law of cosines with two sides and the included angle, or three sides.

Strategy: draw the triangle, label the given angle and sides relative to it, and pick the ratio that connects the known side with the unknown.""",
"example": """From a point 50 feet from the base of a tree, the angle of elevation to the top is 35°. Which expression gives the tree's height?

The height is opposite the 35° angle, and 50 feet is adjacent. tan 35° = h/50, so h = 50 tan 35°.""",
"terms": [
{"t": "SOH-CAH-TOA", "d": "Sine = opposite/hypotenuse, cosine = adjacent/hypotenuse, tangent = opposite/adjacent."},
{"t": "Radian", "d": "An angle measure where 180° equals π radians."},
{"t": "Amplitude and period", "d": "For y = a sin(bx), amplitude |a| and period 2π/|b|."}
],
"apply": "Draw a unit circle and fill in the coordinates for 0°, 30°, 45°, 60°, 90° and their reflections in all four quadrants, in both degrees and radians.",
"quiz": [
{"q": "In a right triangle, the side opposite θ is 8 and the hypotenuse is 17. What is cos θ?", "choices": ["8/17", "15/17", "8/15", "17/15"], "answer": 1, "explanation": "The adjacent side is 15 (8-15-17 triple), so cos θ = 15/17."},
{"q": "How many radians are in 135°?", "choices": ["π/4", "2π/3", "3π/4", "5π/6"], "answer": 2, "explanation": "135 × π/180 = 3π/4."},
{"q": "What is the period of y = 3 sin(2x)?", "choices": ["π", "2π", "3", "6π"], "answer": 0, "explanation": "Period = 2π/2 = π."}
]
},
{
"title": "Statistics and probability",
"objective": "Calculate and interpret mean, median, mode, range and spread, read data displays, and compute probabilities and counts.",
"content": """Statistics and probability questions often involve tables and charts, and many require careful reading more than heavy calculation.

Measures of center:
- Mean, the average: sum ÷ number of values. If the mean of 5 numbers is 12, their sum is 60. Adding or changing a value: to raise the mean of four test scores averaging 80 to 82 with a fifth test, the five scores must total 410, so the fifth must be 410 − 320 = 90.
- Median: the middle value when ordered; for an even number of values, the mean of the two middle values.
- Mode: the most frequent value.
Outliers affect the mean much more than the median. In a skewed distribution, such as incomes, the median is often a better measure of a typical value.

Measures of spread:
- Range: maximum − minimum.
- Standard deviation: how spread out values are around the mean. You rarely calculate it, but you should know that data clustered tightly have a smaller standard deviation, and adding the same number to every value does not change it.
- Interquartile range: Q3 − Q1, shown in box plots.

Data displays: bar graphs, histograms, line graphs, scatterplots, box plots, stem-and-leaf plots, pie charts and two-way tables. Read titles, labels and units. In scatterplots, a line of best fit shows the trend; positive correlation slopes up, negative slopes down. Correlation does not prove causation.

Two-way tables. Be precise about which group a probability or percent refers to. In a table of students by grade and club membership, the probability that a randomly chosen tenth grader is in a club uses only tenth graders as the denominator.

Probability. P(event) = favorable outcomes ÷ total outcomes, between 0 and 1. P(not A) = 1 − P(A).
- Independent events: P(A and B) = P(A) × P(B). The probability of two heads in two coin flips is 1/2 × 1/2 = 1/4.
- Dependent events, such as drawing without replacement: adjust the second probability. From a bag of 3 red and 2 blue marbles, P(red then red without replacement) = 3/5 × 2/4 = 3/10.
- Mutually exclusive events: P(A or B) = P(A) + P(B). In general, P(A or B) = P(A) + P(B) − P(A and B).
- Expected value: the sum of each outcome times its probability.

Counting.
- Fundamental counting principle: multiply the number of choices at each step. With 3 shirts and 4 pants, 12 outfits.
- Permutations, where order matters: nPr = n!/(n − r)!. Ways to award gold, silver and bronze among 8 runners: 8 × 7 × 6 = 336.
- Combinations, where order does not matter: nCr = n!/(r!(n − r)!). Ways to choose a 3-person committee from 8: 56.

Sampling and studies. A random sample supports generalizing to the population; a biased sample does not. Experiments with random assignment can show cause and effect; observational studies can show association only.""",
"example": """A class of 30 students has 18 who play a sport. Of those, 10 also play an instrument. If a student who plays a sport is chosen at random, what is the probability the student also plays an instrument?

The condition is plays a sport, so the denominator is 18. The probability is 10/18 = 5/9. A common error is to use 30 as the denominator.""",
"terms": [
{"t": "Median", "d": "The middle value in ordered data; resistant to outliers."},
{"t": "Independent events", "d": "Events where one does not affect the other; multiply their probabilities."},
{"t": "Combination", "d": "A selection where order does not matter: nCr = n!/(r!(n − r)!)."}
],
"apply": "Collect a small data set of 10 values from your own life, such as minutes spent on homework each day. Find the mean, median, mode and range, then add an outlier and describe what changes.",
"quiz": [
{"q": "The mean of 4 numbers is 15. A fifth number makes the mean 17. What is the fifth number?", "choices": ["17", "21", "25", "32"], "answer": 2, "explanation": "Sum goes from 60 to 85, so the fifth number is 25."},
{"q": "A fair die is rolled twice. What is the probability of rolling two sixes?", "choices": ["1/6", "1/12", "1/36", "2/6"], "answer": 2, "explanation": "Independent: 1/6 × 1/6 = 1/36."},
{"q": "How many ways can a 2-person team be chosen from 6 people?", "choices": ["12", "15", "30", "36"], "answer": 1, "explanation": "6C2 = 6 × 5 / 2 = 15."}
]
}
]
}
