UNIT = {
"title": "Math: Geometry and Trigonometry, and test day",
"summary": "Area and volume, lines, angles and triangles, right triangle trigonometry, circles, then test-day planning and final review.",
"lessons": [
{
"title": "Area, perimeter and volume",
"objective": "Calculate area, perimeter, surface area and volume, including composite figures and scaled shapes.",
"content": """The SAT provides a reference sheet with many formulas, but knowing them saves time.

Area. Rectangle lw; triangle (1/2)bh; parallelogram bh; trapezoid (1/2)(b₁ + b₂)h; circle πr². Composite figures: add or subtract simpler areas. A rectangle 10 by 6 with a semicircle of diameter 6 attached has area 60 + (1/2)π(3²) = 60 + 4.5π.

Perimeter and circumference. Add side lengths. Circumference = 2πr.

Volume. Rectangular prism lwh; cylinder πr²h; cone (1/3)πr²h; sphere (4/3)πr³; pyramid (1/3)Bh, where B is the base area.

Surface area. Add the areas of all faces. A rectangular prism: 2(lw + lh + wh). A cylinder: 2πr² + 2πrh.

Scaling. If every length is multiplied by k, perimeter is multiplied by k, area by k² and volume by k³. Doubling a cube's side multiplies its volume by 8.

Solving for a dimension. Given volume, solve for a missing length: a cylinder with volume 72π and radius 3 has height 72π/(9π) = 8.

Units. Area in square units, volume in cubic units. Convert carefully: 1 foot = 12 inches, so 1 cubic foot = 1,728 cubic inches.

Context questions often involve filling, painting or covering. Filling uses volume; painting or covering uses surface area or area. Read which is asked.""",
"example": """A cylindrical tank has radius 2 m and height 5 m. It is filled to 80% of capacity. How much water is in it?

Volume = π(2²)(5) = 20π ≈ 62.8 cubic meters. At 80%: 16π ≈ 50.3 cubic meters.""",
"terms": [
{"t": "Composite figure", "d": "A shape made of simpler shapes whose areas or volumes are added or subtracted."},
{"t": "Scale factor", "d": "The ratio by which lengths change; areas change by its square and volumes by its cube."},
{"t": "Surface area", "d": "The total area of all faces or surfaces of a solid."}
],
"apply": "Measure a box and a can at home. Calculate each one's volume and surface area, then predict both values if every dimension were doubled.",
"quiz": [
{"q": "A cone has radius 3 and height 4. What is its volume?", "choices": ["12π", "36π", "4π", "48π"], "answer": 0, "explanation": "(1/3)π(9)(4) = 12π."},
{"q": "If a square's side is tripled, its area is multiplied by", "choices": ["3", "6", "9", "27"], "answer": 2, "explanation": "Area scales by k² = 9."},
{"q": "A rectangular prism has volume 120 and base 4 by 5. What is its height?", "choices": ["4", "5", "6", "8"], "answer": 2, "explanation": "120 / 20 = 6."}
]
},
{
"title": "Lines, angles and triangles",
"objective": "Apply angle relationships, triangle properties, similarity and congruence.",
"content": """Angles. Angles on a line sum to 180°; around a point to 360°. Vertical angles are equal. Parallel lines cut by a transversal create equal corresponding angles and equal alternate interior angles; same-side interior angles sum to 180°.

Triangles. Interior angles sum to 180°. An exterior angle equals the sum of the two nonadjacent interior angles. In an isosceles triangle, angles opposite equal sides are equal. In an equilateral triangle, all angles are 60°. The triangle inequality: each side is less than the sum of the other two.

Polygons. Interior angle sum = (n − 2) × 180°. Each exterior angle of a regular n-gon is 360°/n.

Congruence. Triangles are congruent if they match by SSS, SAS, ASA or AAS. Congruent triangles have all corresponding sides and angles equal.

Similarity. Triangles are similar if two pairs of angles are equal, AA. Corresponding sides are proportional. A common SAT setup: a line parallel to one side of a triangle creates a smaller similar triangle inside it. If the small triangle's side is 4 and the corresponding large side is 10, the scale factor is 2.5.

Similar triangles in context: shadows. A 6-foot person casts a 4-foot shadow while a tree casts a 30-foot shadow at the same time; the tree is 6/4 × 30 = 45 feet tall.

Coordinate geometry. Slope, midpoint and distance formulas apply. Parallel lines have equal slopes; perpendicular lines have negative reciprocal slopes.

Strategy. Mark the diagram with every angle and length you can find. Look for parallel lines, isosceles triangles and similar triangles. Figures may not be drawn to scale unless stated.""",
"example": """In triangle ABC, DE is parallel to BC, with D on AB and E on AC. AD = 3, DB = 6 and DE = 4. What is BC?

Triangle ADE is similar to triangle ABC. AB = 9, so the scale factor is 9/3 = 3, and BC = 4 × 3 = 12.""",
"terms": [
{"t": "Vertical angles", "d": "Opposite angles formed by two intersecting lines; they are equal."},
{"t": "Similar triangles", "d": "Triangles with equal angles and proportional sides."},
{"t": "Exterior angle theorem", "d": "An exterior angle equals the sum of the two remote interior angles."}
],
"apply": "Measure the shadow of a tall object and your own shadow at the same time. Use similar triangles to estimate the object's height.",
"quiz": [
{"q": "Two angles of a triangle measure 52° and 71°. What is the third?", "choices": ["47°", "57°", "67°", "123°"], "answer": 1, "explanation": "180 − 52 − 71 = 57."},
{"q": "Two similar triangles have corresponding sides 5 and 15. If the smaller has a side of 7, the corresponding larger side is", "choices": ["17", "21", "35", "105"], "answer": 1, "explanation": "Scale factor 3: 7 × 3 = 21."},
{"q": "Parallel lines are cut by a transversal. One angle is 115°. Its same-side interior angle is", "choices": ["65°", "115°", "75°", "245°"], "answer": 0, "explanation": "Same-side interior angles sum to 180°."}
]
},
{
"title": "Right triangles and trigonometry",
"objective": "Use the Pythagorean theorem, special right triangles and sine, cosine and tangent.",
"content": """Pythagorean theorem. a² + b² = c². Common triples: 3-4-5, 5-12-13, 8-15-17, 7-24-25 and multiples.

Special right triangles, both on the reference sheet:
- 45-45-90: sides x, x, x√2.
- 30-60-90: sides x, x√3, 2x.

Trigonometric ratios, SOH-CAH-TOA, for an acute angle θ:
- sin θ = opposite/hypotenuse.
- cos θ = adjacent/hypotenuse.
- tan θ = opposite/adjacent.

Complementary angles. In a right triangle, the two acute angles sum to 90°, and sin x° = cos(90° − x°). The SAT frequently asks: If sin x° = 0.6, what is cos(90° − x)°? The answer is 0.6.

Finding sides. A ladder 15 feet long makes a 70° angle with the ground; its height up the wall is 15 sin 70°.

Finding ratios from sides. If a right triangle has legs 7 and 24, the hypotenuse is 25, and for the angle opposite 7, sin = 7/25, cos = 24/25, tan = 7/24.

Similar triangles share trig ratios, since ratios depend only on angles.

Radians appear in circle questions: 180° = π radians, so 60° = π/3.

Unit circle basics: sin 30° = 1/2, cos 60° = 1/2, sin 45° = cos 45° = √2/2, tan 45° = 1, sin 60° = cos 30° = √3/2.

Desmos can compute trig values in degree mode; check the setting.""",
"example": """In right triangle PQR, angle R is 90° and cos P = 5/13. What is sin Q?

Q is the complement of P, so sin Q = cos P = 5/13.""",
"terms": [
{"t": "Complementary angle identity", "d": "sin x = cos(90° − x) for complementary angles."},
{"t": "Pythagorean triple", "d": "Three whole numbers that satisfy a² + b² = c², such as 5, 12, 13."},
{"t": "45-45-90 triangle", "d": "An isosceles right triangle with sides x, x and x√2."}
],
"apply": "Make a table of sin, cos and tan for 30°, 45° and 60° from the special triangles. Then verify each with Desmos in degree mode.",
"quiz": [
{"q": "If cos x° = 0.8, what is sin(90° − x)°?", "choices": ["0.2", "0.6", "0.8", "1.25"], "answer": 2, "explanation": "sin(90° − x) = cos x."},
{"q": "A right triangle has legs 10 and 24. What is the hypotenuse?", "choices": ["26", "28", "30", "34"], "answer": 0, "explanation": "A 5-12-13 multiple: 10-24-26."},
{"q": "In a 30-60-90 triangle, the shortest side is 4. What is the hypotenuse?", "choices": ["4√2", "4√3", "8", "12"], "answer": 2, "explanation": "The hypotenuse is twice the shortest side."}
]
},
{
"title": "Circles",
"objective": "Solve problems with circle equations, arcs, sectors, central and inscribed angles, and radians.",
"content": """Basic formulas. Circumference 2πr; area πr².

Arcs and sectors. A central angle of θ degrees cuts off an arc of length (θ/360) · 2πr and a sector of area (θ/360) · πr². In radians, arc length s = rθ and sector area = (1/2)r²θ.

Radians. A full circle is 2π radians. Convert degrees to radians by multiplying by π/180. A central angle that cuts off an arc equal in length to the radius measures 1 radian.

Angles in circles:
- A central angle equals its intercepted arc.
- An inscribed angle is half its intercepted arc.
- An angle inscribed in a semicircle is a right angle.
- A tangent is perpendicular to the radius at the point of tangency, which often creates a right triangle.

Equation of a circle. (x − h)² + (y − k)² = r² has center (h, k) and radius r. The SAT often gives the equation in expanded form and asks for the center or radius, which requires completing the square:
x² + y² − 6x + 4y − 12 = 0 → (x² − 6x + 9) + (y² + 4y + 4) = 12 + 9 + 4 → (x − 3)² + (y + 2)² = 25. Center (3, −2), radius 5.

Completing the square: take half the coefficient of x, square it, and add it to both sides; do the same for y.

Points on, inside or outside a circle: substitute the point into the left side and compare with r².

Desmos graphs circle equations directly, which is a fast check for center and radius.""",
"example": """A circle has radius 9. A sector has central angle 2π/3 radians. What is its arc length?

s = rθ = 9 × 2π/3 = 6π.""",
"terms": [
{"t": "Arc length", "d": "The portion of the circumference cut off by a central angle: (θ/360)·2πr, or rθ in radians."},
{"t": "Inscribed angle", "d": "An angle with its vertex on the circle, equal to half its intercepted arc."},
{"t": "Completing the square", "d": "Rewriting x² + bx as (x + b/2)² − (b/2)² to find a circle's center and radius."}
],
"apply": "Write the equation x² + y² + 8x − 2y + 8 = 0. Complete the square to find the center and radius, then check by graphing in Desmos.",
"quiz": [
{"q": "What is the radius of the circle x² + y² − 10x + 16 = 0?", "choices": ["3", "4", "5", "9"], "answer": 0, "explanation": "(x − 5)² + y² = 9, so r = 3."},
{"q": "A central angle of 60° in a circle of radius 12 cuts off an arc of length", "choices": ["2π", "4π", "6π", "12π"], "answer": 1, "explanation": "(60/360)(24π) = 4π."},
{"q": "An inscribed angle intercepts an arc of 110°. The inscribed angle measures", "choices": ["55°", "110°", "220°", "70°"], "answer": 0, "explanation": "Half the intercepted arc."}
]
},
{
"title": "Registration, accommodations and test day",
"objective": "Register, request accommodations if needed, and prepare your device and yourself for test day.",
"content": """Registration. Register on the College Board's SAT site before the deadline. Many states and districts also offer the SAT free during the school day. Fee waivers are available to eligible students and cover registration and score sends. Check current dates, fees and policies on the official site.

Accommodations. Students with documented disabilities can request accommodations such as extended time, extra or longer breaks, a reader, assistive technology or a paper test. Requests usually go through the school's SSD coordinator using the College Board's Services for Students with Disabilities process, and must be approved before test day, so start early. English learners may be eligible for supports such as extended time and approved word-to-word glossaries on some administrations. Approved accommodations appear in Bluebook.

Devices. You take the SAT in Bluebook on a laptop or tablet: your own, or one borrowed from your school or the College Board. Before test day:
- Install Bluebook and complete exam setup to get your admission ticket.
- Fully charge your device and bring a charger.
- Make sure the device meets requirements and that you have admin access if needed for updates.
If your device fails during the test, Bluebook saves your progress, and staff can help you resume.

What to bring:
- A fully charged, approved device with Bluebook installed and exam setup complete.
- Your admission ticket, available after exam setup.
- Acceptable photo ID.
- Pencils or pens for scratch paper, which is provided.
- An approved calculator if you want one in addition to Desmos.
- A snack and water for the break.
Phones must be turned off and stored as instructed; using one can lead to dismissal and score cancellation.

The week before. Take a final full Bluebook practice test early in the week. Review your error log lightly, keep a steady sleep schedule, and confirm your test center and start time.

During the test. Follow your pacing plan, flag and return, answer every question, and use the 10-minute break to eat and reset. If a module feels hard, remember that a harder second module is a good sign.

After the test. Scores typically arrive within days. Use the score report's skill breakdown to plan any retake.""",
"example": """The night before, Imani opens Bluebook, confirms exam setup is complete and charges her laptop. She packs her admission ticket, ID, charger, approved calculator and a granola bar.

At the test, her laptop's battery warning appears during Math module 2. She plugs into the outlet staff pointed out at check-in and continues without losing any work.""",
"terms": [
{"t": "Exam setup", "d": "The Bluebook step before test day that checks your device and creates your admission ticket."},
{"t": "SSD", "d": "College Board's Services for Students with Disabilities, which approves accommodations."},
{"t": "Admission ticket", "d": "The document generated after exam setup that you bring to the test."}
],
"apply": "Make a test-day checklist covering your device, charger, admission ticket, ID, calculator, snack, arrival time and pacing plan for each module.",
"quiz": [
{"q": "Before test day you must complete exam setup in", "choices": ["Desmos", "Bluebook", "Khan Academy", "Your email"], "answer": 1, "explanation": "Bluebook exam setup prepares your device and admission ticket."},
{"q": "Accommodations on the SAT must be", "choices": ["Requested on test day", "Approved through the College Board before the test", "Provided by the test center without approval", "Unavailable for digital tests"], "answer": 1, "explanation": "Requests go through SSD in advance."},
{"q": "If your device loses power briefly during the test", "choices": ["Your answers are lost", "Bluebook saves progress so you can resume", "You must retake the test immediately", "The section is canceled"], "answer": 1, "explanation": "Bluebook is designed to save progress."}
]
},
{
"title": "Final review, score goals and retakes",
"objective": "Use practice data to plan your last weeks, set score goals and decide on retakes.",
"content": """Use your data. After several practice tests, your score reports and error log show:
- Which section has more room to grow. Each 10 points in a section adds 10 to the total.
- Which domains and skills cost the most points.
- Whether errors come from content gaps, traps, carelessness or time.

The last two weeks:
- Week 1: Focus on your three weakest skills with targeted practice from the College Board question bank, and do timed modules every other day. Take a full Bluebook practice test.
- Week 2: Lighter review of your error log rules, vocabulary and formulas, with short timed sets. Rest the last two days.

Module 1 focus. Because module 1 determines the module 2 path, practice working accurately on module 1: slow down on easy and medium questions, and avoid careless errors.

Set goals. Compare your practice scores with your colleges' middle 50 percent ranges. A score at or above the 75th percentile is a strength. Set section goals that add up to your total goal.

Retakes. Many students take the SAT two or three times, often improving on later attempts. With superscoring, focus a retake on one section. Consider whether your practice data show room to grow and whether you have time to prepare. Check each college's score-use policy.

Test-optional decisions. If a college is test-optional, compare your score with its admitted students' ranges. Submitting a score in or above the range helps; below it, you may choose not to submit.

Keep going. Use the full-length timed exam on this course page to track readiness. The readiness estimate shows your accuracy by section, and the study plan checklist shows which units you have covered.

This course is independent study preparation. It is not affiliated with or endorsed by the College Board, and practice scores here are not official scores. The practice exam here keeps the real module timing but is not adaptive.""",
"example": """Noah's practice totals are 1180, 1210 and 1230, with Reading and Writing at 620 and Math stuck near 600. His error log shows most Math errors in quadratics and circles, and several careless errors in module 1.

He spends his final two weeks on those topics and on checking module 1 answers. He scores 1290, with Math at 660, and plans to retake once more to push Reading and Writing higher, since his top college superscores.""",
"terms": [
{"t": "Superscore", "d": "Combining your highest section scores from different test dates."},
{"t": "Score-use policy", "d": "A college's rules for which SAT scores it requires or considers."},
{"t": "Module 1 accuracy", "d": "Careful work in the first module, which determines the second module's difficulty."}
],
"apply": "Take the timed full-length practice exam on this course page. Use the results and your error log to set section goals and write your final two-week plan.",
"quiz": [
{"q": "Raising your Math score by 50 points with Reading and Writing unchanged raises your total by", "choices": ["25 points", "50 points", "100 points", "0 points"], "answer": 1, "explanation": "The total is the sum of the two sections."},
{"q": "Why should you work especially carefully on module 1?", "choices": ["It has the most questions", "It determines whether module 2 is easier or harder", "It is not timed", "It is unscored"], "answer": 1, "explanation": "Module 1 performance sets the path."},
{"q": "The night before the SAT, you should", "choices": ["Take a full practice test", "Rest and review lightly", "Learn new topics", "Stay up late"], "answer": 1, "explanation": "Sleep matters more than cramming."}
]
}
]
}
