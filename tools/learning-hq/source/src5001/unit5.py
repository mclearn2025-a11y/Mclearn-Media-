UNIT = {
"title": "Mathematics: algebraic thinking, geometry, measurement and data",
"summary": "Expressions, equations and inequalities, patterns and the coordinate plane, geometric figures, measurement and area and volume, and data, statistics and probability.",
"lessons": [
{
"title": "Expressions, equations and formulas",
"objective": "Differentiate expressions from equations, use mathematical vocabulary for parts of expressions, translate words into algebra, simplify and evaluate expressions, and use formulas with independent and dependent variables.",
"content": """An algebraic expression is a combination of numbers, variables and operations with no equals sign: 3x + 5. An equation states that two expressions are equal: 3x + 5 = 20. You simplify or evaluate an expression; you solve an equation. "x is increased by 6" is the expression x + 6; "x increased by 6 is 10" is the equation x + 6 = 10.

Vocabulary for parts of expressions, using 4x² − 7x + 2:
- Terms: the parts separated by + or −: 4x², −7x and 2.
- Coefficient: the number multiplying a variable: 4 and −7.
- Leading coefficient: the coefficient of the term with the highest power: 4.
- Constant term: a term with no variable: 2.
- Factor: something multiplied: in 3(x + 2), the factors are 3 and (x + 2).
- Like terms have the same variable raised to the same power: 5y and −2y are like terms; 5y and 5y² are not.

Translating words into algebra. Key phrases: "more than" or "increased by" (+), "less than" (−, with order reversed: "5 less than n" is n − 5), "times," "twice" or "of" (×), "quotient" or "per" (÷). "The number of cookies Joe has is twice the number Sue has" is j = 2s. A common error is writing 2j = s; testing with numbers (if Sue has 3, Joe has 6) catches it.

Combining like terms and adding or subtracting linear expressions:
(4x + 5y) + (3x − 2y) = 7x + 3y.
(4x + 5y) − (3x − 2y) = 4x + 5y − 3x + 2y = x + 7y. Subtracting an expression in parentheses changes the sign of every term inside.

Distributive property for equivalent expressions: 3(2x − 4) = 6x − 12; −2(x + 5) = −2x − 10; and factoring in reverse, 8x + 12 = 4(2x + 3).

Evaluating: substitute values and follow the order of operations. If x = 3, then 2x² − 5 = 2(9) − 5 = 13 (square first, then multiply).

Formulas are equations that relate quantities: A = lw (area of a rectangle), P = 2l + 2w, d = rt (distance = rate × time), C = 2πr. Given all but one quantity, substitute and solve: if a rectangle's area is 48 square feet and its length is 8 feet, then 48 = 8w and w = 6 feet. A car going 30 miles per hour travels 3 miles in t = d ÷ r = 3 ÷ 30 = 0.1 hour, or 6 minutes.

Independent and dependent variables. In a relationship, the independent variable is the input you choose or that changes on its own; the dependent variable is the output that depends on it. In c = 2b, where c is the cost of b bottles at $2 each, b is independent and c is dependent, because the cost depends on how many bottles you buy. On a graph, the independent variable usually goes on the horizontal (x) axis.

Teaching connections: algebra tiles model combining like terms and distributing; "think of a number" puzzles and balance scales give meaning to equations.""",
"example": """Students are asked to simplify 5(x + 2) − 3x. One writes 5x + 2 − 3x = 2x + 2. The error is distributing 5 only to x. The teacher uses an area model: a rectangle 5 tall with width x + 2 has area 5x + 10. Then 5x + 10 − 3x = 2x + 10. Testing with x = 1: 5(3) − 3 = 12 and 2(1) + 10 = 12, which confirms it.""",
"terms": [
{"t": "Expression", "d": "Numbers, variables and operations with no equals sign, such as 2x + 7."},
{"t": "Coefficient", "d": "The number multiplied by a variable in a term; in 5y, the coefficient is 5."},
{"t": "Dependent variable", "d": "The quantity whose value depends on another (the independent) variable."},
],
"apply": "Write a real-world formula with an independent and a dependent variable (for example, the cost of movie tickets). Make a table of four values and explain which variable depends on which.",
"quiz": [
{"q": "Which is an equation?", "choices": ["2y − 1 = 9", "2y − 1", "y + y + y", "5(y − 2)"], "answer": 0, "explanation": "Only 2y − 1 = 9 has an equals sign."},
{"q": "Simplify (6a − 2b) − (a − 5b).", "choices": ["5a + 3b", "5a − 7b", "7a + 3b", "5a − 3b"], "answer": 0, "explanation": "6a − 2b − a + 5b = 5a + 3b."},
{"q": "'Seven less than three times a number n' is", "choices": ["3n − 7", "7 − 3n", "3(n − 7)", "3 + n − 7"], "answer": 0, "explanation": "Three times n, then subtract seven: 3n − 7."},
],
"deeper": """Expressions as structures. Standards ask students to see expressions as objects: 2(8 + 7) is 'twice the sum of 8 and 7,' recognizable without computing. Seeing structure supports later algebra such as factoring.

The equals sign. Many elementary students read '=' as 'the answer comes next' and say 8 + 4 = __ + 5 is 12. Open number sentences and true/false equations (is 7 = 7 true?) build the relational meaning of equality, which is essential for solving equations.

Variables. Variables can be unknowns (x + 3 = 8), quantities that vary (c = 2b) or general numbers in a property (a + b = b + a). Students benefit from seeing all three uses.""",
"practice": [
{"task": "In 3m² + m − 8, name the terms, the coefficients and the constant.", "answer": "Terms: 3m², m, −8. Coefficients: 3 and 1. Constant: −8. Leading coefficient: 3."},
{"task": "Evaluate 4(a − 2) + a² when a = 5.", "answer": "4(3) + 25 = 12 + 25 = 37."},
{"task": "Use P = 2l + 2w to find the width of a rectangle with perimeter 30 cm and length 9 cm.", "answer": "30 = 18 + 2w, 2w = 12, w = 6 cm."},
],
"sources": [
["Common Core State Standards: Expressions and Equations (grade 6)", "https://www.corestandards.org/Math/Content/6/EE/"],
["Khan Academy: algebraic expressions", "https://www.khanacademy.org/math/algebra-basics"],
["NCTM: algebraic thinking resources", "https://www.nctm.org/"],
],
},
{
"title": "Solving linear equations and inequalities and linear relationships",
"objective": "Solve multistep one-variable linear equations and inequalities, graph and interpret solutions, and use equations, tables and graphs of linear relationships to solve problems.",
"content": """Solving an equation means finding the value that makes it true. The key idea is balance: do the same thing to both sides.

Steps for multistep equations:
1. Distribute to clear parentheses.
2. Combine like terms on each side.
3. Move variable terms to one side and constants to the other, using inverse operations.
4. Divide by the coefficient.
5. Check by substituting.

Example: 8x − 17 = 3x + 13. Subtract 3x: 5x − 17 = 13. Add 17: 5x = 30. Divide by 5: x = 6. Check: 8(6) − 17 = 31 and 3(6) + 13 = 31.

Example with distribution: 2(5y + 8) − 6y = 36 → 10y + 16 − 6y = 36 → 4y + 16 = 36 → 4y = 20 → y = 5.

Inequalities use <, >, ≤ (at most, no more than) and ≥ (at least, no less than). They are solved like equations, with one rule: multiplying or dividing both sides by a negative number reverses the inequality sign. −3x > 12 gives x < −4. Check with a test value: x = −5 gives −3(−5) = 15 > 12, true.

Graphing on a number line:
- x > 2: open circle at 2, shading to the right (2 is not included).
- x ≥ 2: closed (filled) circle at 2, shading right (2 is included).
- x < 2: open circle, shading left; x ≤ 2: closed circle, shading left.

Interpreting solutions in context. "Maria has $50 and spends $6 per ticket. How many tickets can she buy?" 6t ≤ 50 gives t ≤ 8.33, but tickets are whole numbers, so she can buy at most 8. Constraints such as whole numbers or nonnegative values limit which solutions make sense.

Linear relationships in three forms. "A plumber charges a $40 visit fee plus $25 per hour":
- Equation: C = 25h + 40.
- Table: h = 0, 1, 2, 3 gives C = 40, 65, 90, 115. Each hour adds $25, a constant rate of change.
- Graph: a straight line starting at (0, 40) and rising 25 for every 1 to the right.
The constant rate of change (slope) is 25 dollars per hour; the starting value (y-intercept) is 40. In a table, a linear relationship has equal differences in y for equal steps in x. A relationship through the origin with a constant rate (C = 25h) is proportional; adding a starting value (40) makes it linear but not proportional.

Using the forms to solve problems: How many hours for a $190 bill? From the equation, 25h + 40 = 190 → h = 6. From the graph, find 190 on the vertical axis and read across. Comparing two plans (Plan A: $40 + $25/h; Plan B: $60 + $20/h) means finding where they are equal: 25h + 40 = 20h + 60 → h = 4. Below 4 hours Plan A is cheaper; above 4 hours Plan B is.""",
"example": """A class is saving for a field trip. They have $120 and raise $35 a week. The teacher asks when they will reach at least $400. Students write 120 + 35w ≥ 400 → 35w ≥ 280 → w ≥ 8. On a number line, they draw a closed circle at 8 and shade right, then explain: in 8 weeks or more they will have enough.""",
"terms": [
{"t": "Inverse operations", "d": "Operations that undo each other, used to isolate a variable."},
{"t": "Rate of change", "d": "How much the dependent variable changes for each one-unit change in the independent variable."},
{"t": "Closed circle", "d": "On a number line, shows the endpoint is included in the solution (≤ or ≥)."},
],
"apply": "Write a real-world inequality about saving or spending money. Solve it, graph it on a number line, and explain which solutions make sense in the situation.",
"quiz": [
{"q": "Solve 4(x − 3) = 2x + 6.", "choices": ["x = 9", "x = 3", "x = 4.5", "x = 1.5"], "answer": 0, "explanation": "4x − 12 = 2x + 6 → 2x = 18 → x = 9."},
{"q": "Solve −2x + 5 ≥ 11.", "choices": ["x ≤ −3", "x ≥ −3", "x ≤ 3", "x ≥ 8"], "answer": 0, "explanation": "−2x ≥ 6; dividing by −2 reverses the sign: x ≤ −3."},
{"q": "A table shows x = 1, 2, 3, 4 and y = 7, 10, 13, 16. Which equation fits?", "choices": ["y = 3x + 4", "y = 7x", "y = x + 6", "y = 4x + 3"], "answer": 0, "explanation": "y increases by 3 each step and is 7 when x = 1, so y = 3x + 4."},
],
"deeper": """Balance models. Pan-balance pictures and algebra tiles help students see why the same operation on both sides keeps an equation true, and why combining like terms is allowed.

Why the sign flips. If 3 > 2, then multiplying by −1 gives −3 and −2, and −3 < −2. Multiplying by a negative reverses order on the number line. Showing a numerical example beats memorizing the rule.

Multiple representations. Research and standards stress moving among words, tables, graphs and equations. Each representation reveals something: the table shows the constant difference, the graph shows the starting point and steepness, the equation allows exact answers.""",
"practice": [
{"task": "Solve 3(2n + 1) − 4 = 5n + 9.", "answer": "6n + 3 − 4 = 5n + 9 → 6n − 1 = 5n + 9 → n = 10."},
{"task": "A gym charges $25 to join and $15 a month. Write the cost equation and find the cost for 12 months.", "answer": "C = 15m + 25. For m = 12: 180 + 25 = $205."},
{"task": "Phone plan A: $30 plus $0.10 per text. Plan B: $45 flat. For how many texts is A cheaper?", "answer": "30 + 0.10t < 45 → 0.10t < 15 → t < 150. Plan A is cheaper for fewer than 150 texts."},
],
"sources": [
["Common Core State Standards: Expressions and Equations (grades 6-8)", "https://www.corestandards.org/Math/Content/6/EE/"],
["Khan Academy: linear equations and inequalities", "https://www.khanacademy.org/math/algebra"],
["Desmos: free graphing calculator", "https://www.desmos.com/calculator"],
],
},
{
"title": "Patterns, sequences and the coordinate plane",
"objective": "Extend and describe number and shape patterns, find rules for function tables and arithmetic sequences, and plot points and polygons in the four quadrants of the coordinate plane.",
"content": """Patterns are the foundation of algebraic thinking. Students identify, extend, describe and create them, then make predictions and generalizations.

Repeating patterns have a core that repeats (red, blue, blue, red, blue, blue ...; core of 3). To find the 50th element, divide by the core length: 50 ÷ 3 = 16 R2, so the 50th is the 2nd element of the core, blue.

Growing patterns change by a rule. An arithmetic sequence adds the same amount (the common difference) each time: 5, 9, 13, 17 ... has difference 4. The nth term is a₁ + (n − 1)d. Here a₁ = 5 and d = 4, so the nth term = 5 + 4(n − 1) = 4n + 1. The 20th term is 4(20) + 1 = 81. A geometric sequence multiplies by the same amount (3, 6, 12, 24 ..., ratio 2); recognize it, but the test focuses on arithmetic sequences.

Shape patterns: if figure 1 has 4 squares, figure 2 has 7 and figure 3 has 10, each figure adds 3 squares, so figure n has 3n + 1. Students should connect the rule to the picture ("3 squares added each step, plus 1 starting square").

Function tables (input-output tables). Find the rule relating each input to its output, not just the pattern down the output column. Inputs 1, 2, 3, 4 and outputs 5, 8, 11, 14 change by 3 each, so try 3x, then adjust: 3(1) + 2 = 5, so the rule is y = 3x + 2.

Relationships between two numerical patterns. Grade 5 standards ask students to generate two patterns from rules and compare them: "Start at 0, add 3" gives 0, 3, 6, 9; "Start at 0, add 6" gives 0, 6, 12, 18. Each term in the second is twice the corresponding term in the first. Ordered pairs from the two patterns, (3, 6), (6, 12), can be graphed.

The coordinate plane:
- The x-axis is horizontal; the y-axis is vertical; they meet at the origin (0, 0).
- An ordered pair (x, y) gives the horizontal distance first, then vertical: (3, −2) is 3 right, 2 down.
- Four quadrants, numbered counterclockwise from the upper right: Quadrant I (+, +), II (−, +), III (−, −), IV (+, −). Points on an axis are in no quadrant.

Solving problems on the plane:
- Distance between points with the same x or same y is the difference of the other coordinates, or the sum of absolute values across an axis: from (2, 5) to (2, −3) is 5 − (−3) = 8 units.
- Drawing polygons: plot vertices in order and connect. A rectangle with vertices (−3, 2), (4, 2), (4, −1), (−3, −1) has length 7 and width 3, so area 21 square units and perimeter 20 units.
- Reflections: reflecting (3, 4) across the x-axis gives (3, −4); across the y-axis gives (−3, 4).""",
"example": """A fourth grade class builds "tables" from square tiles: 1 table seats 4 people, 2 tables pushed together seat 6, 3 tables seat 8. Students notice each table adds 2 seats. They write seats = 2t + 2 and explain that each table contributes a top and bottom seat while the two ends add 2. They predict 20 tables seat 42 people and check by building.""",
"terms": [
{"t": "Arithmetic sequence", "d": "A sequence in which the same number is added each time (the common difference)."},
{"t": "Ordered pair", "d": "A pair (x, y) giving a point's horizontal and vertical position on the coordinate plane."},
{"t": "Quadrant", "d": "One of the four regions of the coordinate plane formed by the axes."},
],
"apply": "Create a growing shape pattern, draw the first three figures, write the rule for figure n, and explain how the rule matches the picture.",
"quiz": [
{"q": "What is the 15th term of 2, 7, 12, 17, ...?", "choices": ["72", "75", "77", "70"], "answer": 0, "explanation": "2 + 5(15 − 1) = 2 + 70 = 72."},
{"q": "In which quadrant is (−4, 6)?", "choices": ["II", "I", "III", "IV"], "answer": 0, "explanation": "Negative x and positive y is Quadrant II."},
{"q": "Inputs 2, 4, 6 give outputs 5, 9, 13. What is the rule?", "choices": ["y = 2x + 1", "y = x + 3", "y = 4x − 3", "y = 3x − 1"], "answer": 0, "explanation": "2(2) + 1 = 5, 2(4) + 1 = 9, 2(6) + 1 = 13."},
],
"deeper": """Recursive and explicit rules. 'Add 4 each time' is recursive: it tells how to get the next term from the last. '4n + 1' is explicit: it gives any term directly. Students move from recursive to explicit thinking in the upper elementary and middle grades.

Generalization as a habit. Asking 'Will this always work? How do you know?' about patterns builds the reasoning behind proof. NCTM's process standards (reasoning and proof, representation) highlight this.

Coordinate grids in grade 5. Elementary standards begin with the first quadrant only, graphing real-world data; all four quadrants appear in grade 6. Teachers should know the full plane.""",
"practice": [
{"task": "Find the 100th element of the repeating pattern A, B, C, D, A, B, C, D, ...", "answer": "100 ÷ 4 = 25 R0, so the 100th element is the last in the core: D."},
{"task": "Write an explicit rule for 11, 8, 5, 2, ...", "answer": "Common difference −3. nth term = 11 − 3(n − 1) = 14 − 3n."},
{"task": "Plot a triangle with vertices (0, 0), (6, 0), (6, 4) and find its area.", "answer": "A right triangle with base 6 and height 4: area = 1/2 × 6 × 4 = 12 square units."},
],
"sources": [
["Common Core State Standards: Operations and Algebraic Thinking, grade 5 patterns", "https://www.corestandards.org/Math/Content/5/OA/"],
["Common Core State Standards: Geometry, grade 6 coordinate plane", "https://www.corestandards.org/Math/Content/6/NS/"],
["Khan Academy: patterns and the coordinate plane", "https://www.khanacademy.org/math/cc-fifth-grade-math"],
],
},
{
"title": "Geometry: lines, angles, shapes and solids",
"objective": "Use definitions to identify lines, rays, segments, parallel and perpendicular lines, classify angles, polygons and solids, compose and decompose shapes, and use nets.",
"content": """Basic figures:
- Point: an exact location.
- Line: a straight path extending forever in both directions (arrows on both ends).
- Ray: part of a line with one endpoint, extending forever in one direction.
- Line segment: part of a line with two endpoints.
- Parallel lines: lines in the same plane that never meet; they stay the same distance apart.
- Perpendicular lines: lines that meet at right angles.
- Intersecting lines: lines that cross at one point.

Angles are classified by measure:
- Acute: less than 90°.
- Right: exactly 90°.
- Obtuse: more than 90° and less than 180°.
- Straight: exactly 180°.
- Reflex: more than 180° (less common in elementary).
Angles on a straight line add to 180° (supplementary); angles that make a right angle add to 90° (complementary). Angles around a point add to 360°. The angles of any triangle add to 180°; of any quadrilateral, 360°.

Triangles by sides: equilateral (3 equal sides), isosceles (at least 2 equal sides), scalene (no equal sides). By angles: acute, right, obtuse.

Quadrilaterals and their hierarchy:
- Trapezoid: at least one pair of parallel sides (the inclusive definition used in many standards; some texts say exactly one pair).
- Parallelogram: two pairs of parallel sides.
- Rectangle: a parallelogram with four right angles.
- Rhombus: a parallelogram with four equal sides.
- Square: a rectangle and a rhombus: four right angles and four equal sides.
- Kite: two pairs of adjacent equal sides.
So every square is a rectangle and a rhombus, but not every rectangle is a square.

Polygons are closed figures of straight sides: triangle (3), quadrilateral (4), pentagon (5), hexagon (6), heptagon (7), octagon (8), decagon (10). A regular polygon has all sides and angles equal. Circles are not polygons.

Three-dimensional figures (solids):
- Prisms: two congruent parallel bases joined by rectangular faces (rectangular prism, triangular prism, cube).
- Pyramids: one base and triangular faces meeting at a vertex (square pyramid).
- Cylinders, cones, spheres have curved surfaces.
Vocabulary: faces (flat surfaces), edges (where faces meet), vertices (corners). A cube has 6 faces, 12 edges, 8 vertices. A square pyramid has 5 faces, 8 edges, 5 vertices. For polyhedra, faces + vertices − edges = 2 (Euler's formula).

Composing and decomposing shapes. Two congruent right triangles compose a rectangle; a hexagon can be decomposed into six equilateral triangles; an L-shaped figure decomposes into two rectangles to find its area. Solids can be composed of cubes or decomposed into layers.

Nets are two-dimensional patterns that fold into solids. A cube has 11 different nets of six squares. A net for a triangular prism has two triangles and three rectangles. Nets are used to find surface area (next lesson).

Attributes: students classify shapes by defining attributes (number of sides, angles, parallel sides) rather than non-defining ones (color, size, orientation). A square tilted on its corner is still a square, a common misconception for young children.""",
"example": """A second grader insists a tilted square is a "diamond, not a square." The teacher has the student measure the sides and check the corners with an index card: four equal sides and four square corners. Turning the shape back shows the same figure. The class lists defining attributes of a square and notes that orientation is not one of them.""",
"terms": [
{"t": "Ray", "d": "Part of a line that has one endpoint and extends forever in one direction."},
{"t": "Parallelogram", "d": "A quadrilateral with two pairs of parallel sides."},
{"t": "Net", "d": "A two-dimensional pattern that can be folded to form a three-dimensional figure."},
],
"apply": "Draw a quadrilateral family tree from 'quadrilateral' down to 'square,' labeling the defining attribute added at each step. Then sketch two different nets of a cube.",
"quiz": [
{"q": "An angle that measures 135° is", "choices": ["Obtuse", "Acute", "Right", "Straight"], "answer": 0, "explanation": "Between 90° and 180° is obtuse."},
{"q": "Which statement is always true?", "choices": ["Every square is a rhombus.", "Every rhombus is a square.", "Every rectangle is a square.", "Every trapezoid is a parallelogram."], "answer": 0, "explanation": "A square has four equal sides, so it is a rhombus; the others are not always true."},
{"q": "How many edges does a triangular prism have?", "choices": ["9", "6", "5", "12"], "answer": 0, "explanation": "Two triangles have 3 edges each (6), plus 3 connecting edges: 9."},
],
"deeper": """Van Hiele levels. Pierre and Dina van Hiele described levels of geometric thinking: visualization (recognizing shapes by appearance), analysis (by properties), informal deduction (relationships among properties, such as hierarchies), deduction and rigor. Most elementary students move from level 0 to level 2, and instruction should move them by exploring properties, not just naming shapes.

Inclusive definitions. Standards such as the Common Core use inclusive definitions so that categories nest (a square is a rectangle). Students who learned 'a rectangle has two long and two short sides' need to revise that idea.

Dynamic geometry. Tools such as GeoGebra let students drag vertices and see which properties stay the same, which supports the analysis level.""",
"practice": [
{"task": "Two angles of a triangle measure 48° and 67°. Find the third and classify the triangle by angles.", "answer": "180 − 48 − 67 = 65°. All angles are less than 90°, so it is acute."},
{"task": "Count faces, edges and vertices of a square pyramid and check Euler's formula.", "answer": "Faces 5, vertices 5, edges 8. 5 + 5 − 8 = 2."},
{"task": "Name all the categories a square belongs to.", "answer": "Polygon, quadrilateral, trapezoid (inclusive definition), parallelogram, rectangle, rhombus, kite, regular polygon."},
],
"sources": [
["Common Core State Standards: Geometry (grades K-5)", "https://www.corestandards.org/Math/Content/4/G/"],
["Khan Academy: geometry basics", "https://www.khanacademy.org/math/basic-geo"],
["GeoGebra: free dynamic geometry tools", "https://www.geogebra.org/"],
],
},
{
"title": "Measurement: units, perimeter, area, surface area and volume",
"objective": "Solve measurement problems with time, money, length, volume and mass, convert units within customary and metric systems, and find perimeter, area, surface area and volume, including how scaling changes them.",
"content": """Measuring and estimating. Students measure lengths with rulers, yardsticks and meter sticks, starting at zero and reading to the nearest marked unit. They should know reasonable sizes: a two-story building is about 20 feet tall; a paper clip is about 1 gram; a large glass holds about 250 milliliters; a doorway is about 2 meters tall.

Customary units:
- Length: 12 inches = 1 foot; 3 feet = 1 yard; 5,280 feet = 1 mile.
- Capacity: 8 fluid ounces = 1 cup; 2 cups = 1 pint; 2 pints = 1 quart; 4 quarts = 1 gallon.
- Weight: 16 ounces = 1 pound; 2,000 pounds = 1 ton.
Metric units (powers of 10): kilo- (1,000), centi- (1/100), milli- (1/1,000).
- 10 mm = 1 cm; 100 cm = 1 m; 1,000 m = 1 km.
- 1,000 mL = 1 L.
- 1,000 mg = 1 g; 1,000 g = 1 kg.
To convert to a smaller unit, multiply (3 yards = 9 feet); to a larger unit, divide (48 ounces = 3 pounds). Converting between customary and metric is not required.

Time and money. Elapsed time: from 9:45 a.m. to 1:20 p.m. is 15 minutes to 10:00, 3 hours to 1:00, and 20 more minutes: 3 hours 35 minutes. A number line or T-chart helps. Money problems combine decimals and operations.

Perimeter is the distance around a figure: add side lengths (P = 2l + 2w for a rectangle). Area is the number of square units covering a surface:
- Rectangle: A = lw. Square: A = s².
- Parallelogram: A = bh (height perpendicular to the base).
- Triangle: A = ½bh.
- Trapezoid: A = ½(b₁ + b₂)h.
- Composite figures: decompose into rectangles and triangles, or subtract a missing piece.
Fractional sides work the same way: a rectangle 2½ by 1⅓ feet has area 5/2 × 4/3 = 20/6 = 3⅓ square feet.
Circles (useful in science and later grades): C = 2πr, A = πr².

Volume is the number of cubic units filling a solid. Right rectangular prism: V = lwh, or V = Bh where B is the area of the base. A box 4 by 3 by 2½ inches holds 30 cubic inches. Students first find volume by packing unit cubes and counting layers.

Surface area is the total area of all faces. Use a net: a rectangular prism 5 by 3 by 2 has faces 5×3 (two), 5×2 (two) and 3×2 (two): 2(15 + 10 + 6) = 62 square units. For a triangular prism, add the two triangles and three rectangles.

How changes in dimensions change measurements. If every length is multiplied by k:
- Perimeter is multiplied by k.
- Area (and surface area) is multiplied by k².
- Volume is multiplied by k³.
Doubling the length and width of a rectangle doubles the perimeter and multiplies the area by 4. Doubling length, width and height of a prism multiplies surface area by 4 and volume by 8. Doubling only one dimension doubles area or volume.

Units matter: perimeter in units, area in square units, volume in cubic units. Many test distractors use the wrong unit or confuse area and perimeter.""",
"example": """A class designs a garden bed 6 feet by 4 feet. Perimeter (for the fence) = 20 feet; area (for soil coverage) = 24 square feet. A student asks what happens if they double both sides. The class builds a 12 by 8 model: perimeter 40 feet (doubled), area 96 square feet (four times as much). They realize they would need four times the seeds but only twice the fencing.""",
"terms": [
{"t": "Area", "d": "The number of square units that cover a two-dimensional surface."},
{"t": "Volume", "d": "The number of cubic units that fill a three-dimensional figure."},
{"t": "Surface area", "d": "The total area of all the faces or surfaces of a solid."},
],
"apply": "Find a box at home. Measure it, then compute its volume and surface area. Predict and then compute what happens to each if every dimension were tripled.",
"quiz": [
{"q": "How many cups are in 3 quarts?", "choices": ["12", "6", "24", "9"], "answer": 0, "explanation": "1 quart = 2 pints = 4 cups, so 3 quarts = 12 cups."},
{"q": "A triangle has base 10 cm and height 7 cm. What is its area?", "choices": ["35 cm²", "70 cm²", "17 cm²", "34 cm²"], "answer": 0, "explanation": "½ × 10 × 7 = 35 square centimeters."},
{"q": "Each edge of a cube is tripled. Its volume is multiplied by", "choices": ["27", "3", "9", "6"], "answer": 0, "explanation": "Volume scales by k³ = 3³ = 27."},
],
"deeper": """Measurement concepts. Children must understand that units must be equal and laid end to end without gaps or overlaps, and that smaller units give larger counts (a desk is more paper clips long than pencils long). Using nonstandard units first builds these ideas.

Area misconceptions. Students often confuse area and perimeter or think figures with the same perimeter have the same area. Exploring all rectangles with perimeter 24 (from 1 × 11, area 11, to 6 × 6, area 36) corrects this.

Why area formulas work. A parallelogram can be cut and rearranged into a rectangle with the same base and height; two copies of a triangle form a parallelogram, so a triangle's area is half. Teachers should be able to show these derivations.""",
"practice": [
{"task": "Convert 3.2 kilometers to meters and 54 inches to feet.", "answer": "3.2 × 1,000 = 3,200 m. 54 ÷ 12 = 4.5 feet."},
{"task": "Find the area of an L-shaped figure made of a 10 × 4 rectangle with a 3 × 4 rectangle attached below one end.", "answer": "40 + 12 = 52 square units."},
{"task": "A movie starts at 7:50 p.m. and lasts 2 hours 25 minutes. When does it end?", "answer": "7:50 + 2 hours = 9:50; + 25 minutes = 10:15 p.m."},
],
"sources": [
["Common Core State Standards: Measurement and Data", "https://www.corestandards.org/Math/Content/MD/"],
["NIST: SI units and the metric system", "https://www.nist.gov/pml/owm/metric-si/si-units"],
["Khan Academy: area, perimeter, volume and surface area", "https://www.khanacademy.org/math/basic-geo"],
],
},
{
"title": "Data, statistics and probability",
"objective": "Identify statistical questions, compute and interpret measures of center and range, read and choose data displays, describe data sets, and interpret probabilities.",
"content": """A statistical question anticipates variability in the answers. "How old am I?" is not statistical (one answer); "How old are the students in my school?" is (many different answers). Students collect data to answer statistical questions.

Measures of center and spread:
- Mean (average): sum ÷ number of values. Data 4, 6, 7, 7, 11: sum 35 ÷ 5 = 7.
- Median: the middle value when ordered; for an even count, the mean of the two middle values. Median of 3, 5, 8, 10 is (5 + 8) ÷ 2 = 6.5.
- Mode: the most frequent value (there can be none, one or several).
- Range: maximum − minimum, a simple measure of spread.

Choosing a measure of center: the median better describes data with outliers or skew. Home prices of $150,000, $160,000, $170,000, $180,000 and $1,200,000 have a mean of $372,000 but a median of $170,000, which is more typical. The mean is best for roughly symmetric data without outliers. The mode suits categorical data (favorite color).

How changes in data affect measures:
- Adding a value greater than the mean raises the mean; a high outlier pulls the mean up much more than the median.
- Adding the same number to every value raises the mean, median and mode by that number but leaves the range unchanged.
- Removing the maximum lowers the mean and the range, and may lower the median.
- If you know the mean and the count, you know the total: four tests average 85, so the total is 340. To average 87 on five tests (total 435), the fifth score must be 95.

Describing a data set: overall shape (symmetric, skewed left or right, clusters, gaps), center, spread and outliers (values far from the rest).

Data displays and when to use them:
- Bar graph: compare categories; double bar graphs compare two groups.
- Line graph: show change over time; double line graphs compare two trends.
- Circle (pie) graph: show parts of a whole; percentages total 100%.
- Line plot (dot plot): show the frequency of each value for a small numerical data set, including fractional measurements.
- Histogram: show frequency of numerical data in equal intervals (bars touch).
- Box plot (box-and-whisker): show the five-number summary (minimum, first quartile, median, third quartile, maximum); the box holds the middle 50%. Good for comparing distributions.
- Scatterplot: show the relationship between two numerical variables. A positive association rises left to right; negative falls; no association shows no pattern; patterns can be linear or nonlinear. Association does not prove causation.
- Stem-and-leaf plot, pictograph and tally chart appear in earlier grades.
Misleading graphs often start the vertical axis above zero or use uneven intervals.

Probability measures how likely an event is, from 0 (impossible) to 1 (certain); 1/2 is equally likely. Theoretical probability = favorable outcomes ÷ total equally likely outcomes. Rolling a number greater than 4 on a fair die: 2/6 = 1/3. Experimental probability = times it happened ÷ trials; with many trials it tends to approach the theoretical probability. Compound events can be listed with tree diagrams or tables: flipping two coins gives HH, HT, TH, TT, so P(two heads) = 1/4. The probability of an event not happening is 1 − P(event).""",
"example": """A class records the minutes each student read last night: 0, 10, 15, 15, 20, 20, 20, 25, 30, 120. Mean = 275 ÷ 10 = 27.5 minutes. Median = 20 minutes. Mode = 20. Range = 120. The class discusses why the median better describes a typical student: the one student who read 120 minutes pulls the mean above what 8 of 10 students read. A box plot shows the outlier clearly.""",
"terms": [
{"t": "Median", "d": "The middle value of an ordered data set, or the mean of the two middle values."},
{"t": "Outlier", "d": "A data value that is much greater or smaller than the rest."},
{"t": "Theoretical probability", "d": "Favorable outcomes divided by the total number of equally likely outcomes."},
],
"apply": "Ask a statistical question of 10 people, record the data, find the mean, median, mode and range, choose the best display and explain your choice.",
"quiz": [
{"q": "Which display best shows how a city's temperature changed over a year?", "choices": ["Line graph", "Circle graph", "Pictograph of categories", "Venn diagram"], "answer": 0, "explanation": "Line graphs show change over time."},
{"q": "A bag has 3 red, 5 blue and 2 green marbles. What is P(not blue)?", "choices": ["1/2", "1/5", "3/10", "2/5"], "answer": 0, "explanation": "5 of 10 marbles are not blue: 5/10 = 1/2."},
{"q": "Every score on a quiz is raised by 5 points. What happens to the range?", "choices": ["It stays the same", "It increases by 5", "It doubles", "It increases by 10"], "answer": 0, "explanation": "Max and min both rise by 5, so their difference is unchanged."},
],
"deeper": """Statistical thinking. The GAISE II framework (American Statistical Association) describes a four-step process: formulate a statistical question, collect data, analyze data, interpret results. Elementary students can do all four with class data.

Mean as fair share. A good model for the mean is leveling: five stacks of cubes evened out into equal stacks. This explains why the total stays the same and why an outlier pulls the mean.

Probability misconceptions. Students often believe a coin that landed heads several times is 'due' for tails (gambler's fallacy). Simulations with many trials help show that each flip is independent.""",
"practice": [
{"task": "Find the mean, median, mode and range of 12, 15, 15, 18, 22, 26.", "answer": "Mean = 108 ÷ 6 = 18. Median = (15 + 18) ÷ 2 = 16.5. Mode = 15. Range = 14."},
{"task": "Two number cubes are rolled. What is the probability the sum is 7?", "answer": "6 of 36 equally likely outcomes give 7 (1+6, 2+5, 3+4, 4+3, 5+2, 6+1): 6/36 = 1/6."},
{"task": "A scatterplot shows that students who sleep more tend to score higher. Can you conclude that sleep causes higher scores?", "answer": "No. It shows a positive association, not causation; other factors could explain both."},
],
"sources": [
["Common Core State Standards: Statistics and Probability (grades 6-7)", "https://www.corestandards.org/Math/Content/6/SP/"],
["American Statistical Association: GAISE II report", "https://www.amstat.org/education"],
["Khan Academy: data and statistics", "https://www.khanacademy.org/math/statistics-probability"],
],
},
]}
