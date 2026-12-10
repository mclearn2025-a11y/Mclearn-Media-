UNIT = {
"title": "Mathematics II: Geometry, data, statistics and probability",
"summary": "Angles, triangles and the coordinate plane; perimeter, area and volume; reading data displays; measures of center and spread; probability and counting; and a Math test-day plan.",
"lessons": [
{
"title": "Geometry: angles, triangles, the Pythagorean theorem and the coordinate plane",
"objective": "Solve problems with angle relationships, triangle properties, the Pythagorean theorem, similar figures and coordinates.",
"content": """Angles. A right angle is 90°, a straight angle 180°. Complementary angles sum to 90°; supplementary to 180°. Vertical angles (opposite each other where two lines cross) are equal. When parallel lines are cut by a transversal, corresponding angles and alternate interior angles are equal, and same-side interior angles are supplementary.

Triangles. The angles of a triangle sum to 180°. In an isosceles triangle two sides and their opposite angles are equal; in an equilateral triangle all sides are equal and each angle is 60°. The longest side is opposite the largest angle. Triangle inequality: any two sides together must be longer than the third (sides 3, 4, 8 can't form a triangle).

Polygons. The sum of interior angles of an n-sided polygon is (n − 2) × 180°. A quadrilateral: 360°. A regular hexagon: 720° total, 120° each.

Pythagorean theorem. In a right triangle with legs a and b and hypotenuse c: a² + b² = c². A ladder 13 ft long reaches 12 ft up a wall: the base is √(169 − 144) = 5 ft from the wall. Common triples: 3-4-5, 5-12-13, 8-15-17 and their multiples (6-8-10).

Similar figures have the same shape: corresponding angles equal and sides proportional. If two similar triangles have sides 4 and 10, the scale factor is 2.5. Areas scale by the square of the factor (6.25), volumes by the cube.

Congruent figures are identical in shape and size.

The coordinate plane. Points are (x, y). Quadrant I (+, +), II (−, +), III (−, −), IV (+, −). Distance between points uses the Pythagorean theorem: from (1, 2) to (4, 6), horizontal 3, vertical 4, distance 5. Midpoint: average the coordinates: ((1 + 4)/2, (2 + 6)/2) = (2.5, 4).

Transformations. Translation (slide), reflection (flip over a line), rotation (turn about a point) and dilation (resize by a scale factor). Reflecting (3, 2) over the x-axis gives (3, −2); over the y-axis gives (−3, 2). Translations, reflections and rotations preserve size and shape; dilations preserve shape only.

Symmetry. A figure has line symmetry if it can be folded onto itself; a square has 4 lines of symmetry.

Classify triangles by sides (scalene, isosceles, equilateral) and by angles (acute, right, obtuse), and angles as acute, right, obtuse or straight. Quadrilaterals nest inside one another: every square is a rectangle and a rhombus, every rectangle and rhombus is a parallelogram, and a trapezoid has at least one pair of parallel sides (some textbooks say exactly one). Congruent figures have the same shape and size; similar figures have the same shape, with equal angles and proportional sides, so you can find a missing side with a proportion.""",
"example": """Two angles are supplementary, and one is 40° more than the other. x + (x + 40) = 180 → 2x = 140 → x = 70. The angles are 70° and 110°.""",
"terms": [
{"t": "Supplementary angles", "d": "Two angles whose measures add to 180°."},
{"t": "Hypotenuse", "d": "The side opposite the right angle in a right triangle, and its longest side."},
{"t": "Similar figures", "d": "Figures with equal corresponding angles and proportional corresponding sides."},
],
"apply": "Measure the height of a tree or building using its shadow, your own height and your shadow (similar triangles).",
"quiz": [
{"q": "Two angles of a triangle are 48° and 67°. What is the third?", "choices": ["55°", "65°", "75°", "115°"], "answer": 1, "explanation": "180 − 48 − 67 = 65."},
{"q": "A right triangle has legs 9 and 12. What is the hypotenuse?", "choices": ["15", "21", "13", "17"], "answer": 0, "explanation": "√(81 + 144) = √225 = 15."},
{"q": "Reflect (−4, 5) across the y-axis.", "choices": ["(4, 5)", "(−4, −5)", "(4, −5)", "(5, −4)"], "answer": 0, "explanation": "Reflection across the y-axis changes the sign of x."},
],
"deeper": """Van Hiele levels. Pierre and Dina van Hiele described levels of geometric thinking: visualization, analysis (properties), informal deduction (relationships among properties), formal deduction and rigor. Many adults reason at the analysis level; test items on relationships between properties (all squares are rectangles) require the next level.

Scaling area and volume. Doubling every dimension of a box multiplies its surface area by 4 and its volume by 8, which explains why large animals have proportionally thicker bones and why heat loss differs by size, a classic application.

Formula sheet. The Praxis Core Math test provides a reference sheet with key formulas, but knowing them saves time. Check the Study Companion for the current sheet.""",
"practice": [
{"task": "Find the sum of interior angles of an octagon.", "answer": "(8 − 2) × 180 = 1,080°."},
{"task": "Find the distance between (−2, 1) and (4, 9).", "answer": "Horizontal 6, vertical 8, distance √(36 + 64) = 10."},
{"task": "A 5-ft person casts a 4-ft shadow when a tree casts a 28-ft shadow. How tall is the tree?", "answer": "5/4 = h/28 → h = 35 ft."},
],
"sources": [
["Khan Academy: geometry", "https://www.khanacademy.org/math/geometry"],
["OpenStax: Prealgebra 2e (geometry chapter)", "https://openstax.org/details/books/prealgebra-2e"],
["ETS: Praxis Core Mathematics (5733) test page", "https://praxis.ets.org/test/5733.html"],
],
},
{
"title": "Perimeter, area, surface area and volume",
"objective": "Calculate perimeter, circumference, area, surface area and volume of common figures and solve applied measurement problems.",
"content": """Perimeter is the distance around a figure: add the side lengths. Rectangle: P = 2l + 2w.

Circles. Radius r, diameter d = 2r. Circumference C = 2πr = πd. Area A = πr². Use π ≈ 3.14 or the π key; answers may be left in terms of π (for example, 25π).

Area formulas:
- Rectangle: A = lw. Square: A = s².
- Triangle: A = ½bh (the height must be perpendicular to the base).
- Parallelogram: A = bh.
- Trapezoid: A = ½(b₁ + b₂)h.
- Circle: A = πr².

Composite figures. Break them into familiar shapes, or subtract: a 10 × 8 rectangle with a 2 × 3 rectangular notch removed has area 80 − 6 = 74. A running track shape (rectangle with semicircles on each end) = rectangle + one full circle.

Volume (cubic units):
- Rectangular prism: V = lwh.
- Cube: V = s³.
- Cylinder: V = πr²h.
- Cone: V = ⅓πr²h.
- Pyramid: V = ⅓Bh (B = base area).
- Sphere: V = (4/3)πr³.

Surface area (square units): the total area of all faces. Rectangular prism: SA = 2lw + 2lh + 2wh. Cube: 6s². Cylinder: 2πr² + 2πrh.

Units. Perimeter uses linear units (ft), area square units (ft²) and volume cubic units (ft³). Converting area: 1 yd² = 9 ft² (3 × 3), not 3. Converting volume: 1 yd³ = 27 ft³.

Applied problems. Flooring needs area; fencing needs perimeter; filling a pool needs volume. Read carefully: 'How many 2-ft by 2-ft tiles cover a 10-ft by 12-ft floor?' Area 120 ÷ 4 = 30 tiles.

Effects of changing dimensions. Doubling a rectangle's length and width quadruples its area. Doubling a cylinder's radius quadruples its volume; doubling its height doubles it.""",
"example": """A cylindrical tank has radius 3 m and height 5 m. Volume = π(3²)(5) = 45π ≈ 141.4 m³.""",
"terms": [
{"t": "Circumference", "d": "The distance around a circle: C = 2πr."},
{"t": "Surface area", "d": "The total area of all the faces or surfaces of a solid."},
{"t": "Volume", "d": "The amount of space a solid occupies, measured in cubic units."},
],
"apply": "Measure a room and compute how much paint (wall area minus doors and windows) and flooring (floor area) it would need.",
"quiz": [
{"q": "A circle has diameter 10 cm. What is its area?", "choices": ["10π cm²", "25π cm²", "100π cm²", "20π cm²"], "answer": 1, "explanation": "r = 5; A = 25π."},
{"q": "A box measures 4 in × 5 in × 6 in. What is its volume?", "choices": ["15 in³", "74 in³", "120 in³", "148 in³"], "answer": 2, "explanation": "4 × 5 × 6 = 120."},
{"q": "A triangle has base 12 and height 7. What is its area?", "choices": ["84", "42", "19", "38"], "answer": 1, "explanation": "½ × 12 × 7 = 42."},
],
"deeper": """Measurement misconceptions. Research on area and volume learning (e.g., Battista) shows many students apply formulas without understanding area as covering with unit squares or volume as filling with unit cubes. This leads to errors such as using linear conversion factors for area.

Why ⅓ for cones and pyramids. A cone holds exactly one third of the cylinder with the same base and height; this can be shown with water-filling demonstrations or with calculus. Cavalieri's principle explains why oblique and right prisms with equal base and height have equal volume.

Precision. Rounding π too early compounds error. Keep π symbolic until the last step when possible.""",
"practice": [
{"task": "A garden is a 20 m × 12 m rectangle with a semicircular end of diameter 12 m. Find its area.", "answer": "Rectangle 240 m² + semicircle ½π(6²) = 18π ≈ 56.5 m²; total ≈ 296.5 m²."},
{"task": "How many cubic feet are in 2 cubic yards?", "answer": "2 × 27 = 54 ft³."},
{"task": "Find the surface area of a cube with edge 4 cm.", "answer": "6 × 16 = 96 cm²."},
],
"sources": [
["Khan Academy: area, perimeter and volume", "https://www.khanacademy.org/math/basic-geo"],
["OpenStax: Prealgebra 2e", "https://openstax.org/details/books/prealgebra-2e"],
["NCTM: classroom resources", "https://www.nctm.org/classroomresources/"],
],
},
{
"title": "Reading and interpreting data displays",
"objective": "Read and interpret tables, bar graphs, line graphs, circle graphs, histograms, dot plots, box plots and scatterplots.",
"content": """The Data category asks you to read displays accurately, compare data, and choose the display or conclusion that fits.

Displays and what they show:
- Tables: exact values; look for row and column totals.
- Bar graphs: compare categories. Double bar graphs compare two groups.
- Line graphs: change over time; steeper segments mean faster change.
- Circle (pie) graphs: parts of a whole; each sector's percent × total = amount; central angle = percent × 360°.
- Pictographs: each symbol stands for a number given in the key.
- Dot plots (line plots): each dot is one data value; useful for small data sets and seeing shape.
- Stem-and-leaf plots: stems are leading digits, leaves the last digit (4 | 2 5 7 = 42, 45, 47).
- Histograms: bars show frequencies of intervals (bins) of numerical data, with no gaps between bars.
- Box plots (box-and-whisker): show minimum, first quartile (Q1), median, third quartile (Q3) and maximum. The box holds the middle 50% of the data; IQR = Q3 − Q1.
- Scatterplots: relationship between two numerical variables. A positive association rises; negative falls; no association shows no pattern. A line of best fit can be used to estimate values.

Choosing a display. Categories: bar graph. Change over time: line graph. Parts of a whole: circle graph. Distribution of numerical data: histogram, dot plot or box plot. Relationship between two variables: scatterplot.

Common pitfalls. Read scales carefully (each gridline may be 5 or 20). Check whether data are counts or percents. For a box plot, remember each section (whisker or half-box) contains about 25% of the data, regardless of its length. A longer section means more spread, not more data.

Correlation in scatterplots shows association, not causation. Outliers are points far from the pattern.""",
"example": """Box plot of quiz scores: min 52, Q1 68, median 75, Q3 84, max 98. About 50% of students scored between 68 and 84; about 25% scored above 84; the IQR is 16; the range is 46.""",
"terms": [
{"t": "Histogram", "d": "A bar graph of numerical data grouped into intervals, showing frequency."},
{"t": "Interquartile range (IQR)", "d": "Q3 − Q1: the spread of the middle 50% of the data."},
{"t": "Scatterplot", "d": "A graph of paired numerical data showing the relationship between two variables."},
],
"apply": "Collect a small data set (for example, minutes spent reading each day for two weeks) and display it two ways. Which display shows the pattern better?",
"quiz": [
{"q": "Which display best shows how a city's population changed from 1950 to 2020?", "choices": ["Circle graph", "Line graph", "Pictograph of one year", "Venn diagram"], "answer": 1, "explanation": "Line graphs show change over time."},
{"q": "In a circle graph, a sector is 25% of the circle. What is its central angle?", "choices": ["25°", "45°", "90°", "180°"], "answer": 2, "explanation": "0.25 × 360 = 90."},
{"q": "In a box plot, what fraction of the data lies between Q1 and Q3?", "choices": ["25%", "50%", "75%", "100%"], "answer": 1, "explanation": "The box holds the middle half."},
],
"deeper": """Statistical literacy. The GAISE II report (American Statistical Association, 2020) frames statistics as a problem-solving process: formulate questions, collect data, analyze and interpret. Reading displays critically, including asking who collected the data and how, is part of that process.

Bin width. A histogram's appearance depends on bin width; very wide bins hide detail and very narrow bins create noise. Comparing distributions requires the same bins.

Association versus causation. Even a strong correlation (r close to 1 or −1) can arise from a lurking variable. Only well-designed experiments support causal claims.""",
"practice": [
{"task": "Stem-and-leaf: 3 | 1 4 8; 4 | 0 2 2 9; 5 | 3. List the data and find the median.", "answer": "31, 34, 38, 40, 42, 42, 49, 53; median = (40 + 42)/2 = 41."},
{"task": "A circle graph shows 30% of a $2,400 budget for rent. How much is rent?", "answer": "0.30 × 2,400 = $720."},
{"task": "A scatterplot of hours studied versus test score rises from left to right. Describe the association and one caution.", "answer": "Positive association: more study hours go with higher scores. Caution: it doesn't prove that studying alone causes higher scores; other factors may contribute."},
],
"sources": [
["Khan Academy: statistics and probability", "https://www.khanacademy.org/math/statistics-probability"],
["American Statistical Association: statistics education (GAISE reports)", "https://www.amstat.org/education"],
["OpenStax: Introductory Statistics 2e (free textbook)", "https://openstax.org/details/books/introductory-statistics-2e"],
],
},
{
"title": "Statistics: center, spread and distributions",
"objective": "Calculate and interpret mean, median, mode, range and other measures, and describe how changes to data affect them.",
"content": """Measures of center:
- Mean (average): sum ÷ number of values. Mean of 4, 8, 9, 11 = 32 ÷ 4 = 8.
- Median: the middle value when ordered; for an even count, the average of the two middle values.
- Mode: the most frequent value (there can be none or several).

Measures of spread:
- Range: maximum − minimum.
- Interquartile range: Q3 − Q1.
- Standard deviation: the typical distance of values from the mean (you need to interpret it, not compute it by hand: a larger SD means more spread).

Effects of outliers. An outlier pulls the mean toward it but barely affects the median. For skewed data (such as incomes or house prices), the median better represents a typical value.

Changing data:
- Adding the same number to every value raises mean, median and mode by that number but doesn't change the range or SD.
- Multiplying every value by a number multiplies the mean, median, range and SD by that number.
- Adding a value equal to the mean leaves the mean unchanged.

Working backward with means. If the mean of 5 tests is 82, their total is 410. To raise the mean of 6 tests to 85, the total must be 510, so the sixth score must be 100. Weighted means: if 20 students average 80 and 30 students average 90, the combined mean is (1,600 + 2,700) ÷ 50 = 86.

Distribution shape. Symmetric (mean ≈ median), skewed right (a long tail of high values; mean > median), skewed left (long tail of low values; mean < median).

Samples and surveys. A sample should be random and representative to support conclusions about a population. Biased samples (only volunteers, only one school) limit conclusions. Larger random samples give more reliable estimates.

A random sample lets you draw inferences about a whole population: if 12 of 60 randomly chosen students walk to school, about 20 percent of all students probably do. The sample must be random and large enough; a sample of volunteers or of one class may be biased. When a scatterplot shows a linear pattern, a line of best fit (a linear model) can be used to predict values, best within the range of the data. A positive relationship slopes up and a negative one slopes down. A strong correlation still does not prove that one variable causes the other.""",
"example": """Data: 2, 3, 3, 5, 7, 40. Mean = 60 ÷ 6 = 10. Median = (3 + 5)/2 = 4. Mode = 3. The outlier 40 pulls the mean far above the median, so the median better describes a typical value.""",
"terms": [
{"t": "Mean", "d": "The sum of the values divided by the number of values."},
{"t": "Outlier", "d": "A value far from the others in a data set."},
{"t": "Skewed distribution", "d": "A distribution with a longer tail on one side, which pulls the mean toward the tail."},
],
"apply": "Track your daily step count or study time for a week. Compute the mean, median and range, and decide which center best describes a typical day.",
"quiz": [
{"q": "What is the median of 12, 7, 3, 15, 9?", "choices": ["7", "9", "12", "9.2"], "answer": 1, "explanation": "Ordered: 3, 7, 9, 12, 15; middle is 9."},
{"q": "A student's mean on 4 tests is 85. What score on a 5th test gives a mean of 87?", "choices": ["89", "91", "95", "87"], "answer": 2, "explanation": "Need total 435; 435 − 340 = 95."},
{"q": "Every value in a data set increases by 5. What happens to the range?", "choices": ["Increases by 5", "Stays the same", "Doubles", "Decreases by 5"], "answer": 1, "explanation": "Shifting all values doesn't change their spread."},
],
"deeper": """Choosing measures. The mean uses every value and is best for symmetric data without outliers; the median resists outliers. Government statistics on income report medians for this reason (for example, U.S. Census median household income).

Sampling variability. Different random samples give different results; margin of error describes how much. A poll with a ±3 point margin of error reporting 52% versus 48% may not show a real difference.

Simpson's paradox. A trend can reverse when groups are combined, which shows why aggregated data need careful interpretation, a classic example being university admissions data.""",
"practice": [
{"task": "Find mean, median, mode and range: 6, 9, 9, 10, 16.", "answer": "Mean 10; median 9; mode 9; range 10."},
{"task": "Class A (25 students) averaged 78; class B (15 students) averaged 86. Find the combined mean.", "answer": "(1,950 + 1,290) ÷ 40 = 3,240 ÷ 40 = 81."},
{"task": "Home prices in a town are skewed right. Which is larger, mean or median, and which better describes a typical home?", "answer": "The mean is larger; the median better describes a typical home."},
],
"sources": [
["Khan Academy: summarizing quantitative data", "https://www.khanacademy.org/math/statistics-probability/summarizing-quantitative-data"],
["OpenStax: Introductory Statistics 2e", "https://openstax.org/details/books/introductory-statistics-2e"],
["U.S. Census Bureau: Statistics in Schools", "https://www.census.gov/programs-surveys/sis.html"],
],
},
{
"title": "Probability, counting and a Math test-day plan",
"objective": "Find probabilities of simple and compound events, count outcomes, and use an efficient plan for the Math test.",
"content": """Probability of an event = (number of favorable outcomes) ÷ (total equally likely outcomes). It ranges from 0 (impossible) to 1 (certain). Probability of rolling a 4 on a fair die: 1/6. Probability of not rolling a 4: 1 − 1/6 = 5/6 (complement).

Experimental versus theoretical probability. Theoretical is based on equally likely outcomes; experimental is based on results: if a coin lands heads 46 times in 100 flips, the experimental probability is 0.46. With more trials, experimental probability tends toward theoretical (law of large numbers).

Compound events.
- Independent events (one doesn't affect the other): multiply. P(heads and rolling a 6) = 1/2 × 1/6 = 1/12.
- Dependent events (without replacement): adjust after each draw. A bag has 3 red and 2 blue marbles; P(two reds without replacement) = 3/5 × 2/4 = 6/20 = 3/10.
- 'Or' for mutually exclusive events: add. P(rolling a 1 or 2) = 2/6 = 1/3. If events overlap, subtract the overlap: P(A or B) = P(A) + P(B) − P(A and B).

Counting.
- Fundamental counting principle: if there are 3 shirts and 4 pants, there are 3 × 4 = 12 outfits.
- Tree diagrams and organized lists show all outcomes.
- Permutations (order matters): arranging 3 of 5 books in a row: 5 × 4 × 3 = 60.
- Combinations (order doesn't matter): choosing 2 of 4 students for a committee: (4 × 3)/2 = 6.

Using probability to predict. If the probability of rain is 0.3 on each of 30 days, expect about 9 rainy days.

Math test-day plan.
1. 90 minutes for 56 questions: aim to finish a first pass in about 75 minutes, leaving 15 to revisit flagged items.
2. Answer every question; there's no penalty for guessing.
3. Use scratch paper to set up problems, label units and draw diagrams.
4. Use the on-screen calculator for arithmetic, after setting up the problem.
5. For numeric entry, check the requested form (fraction, decimal, rounding) and that the answer is reasonable.
6. For 'select all that apply,' evaluate each option independently.
7. Check the formula reference sheet if one is provided.""",
"example": """A class has 12 girls and 8 boys. Two students are chosen at random to be leaders. P(both girls) = 12/20 × 11/19 = 132/380 = 33/95 ≈ 0.35.""",
"terms": [
{"t": "Complement", "d": "The event that a given event does not happen; P(not A) = 1 − P(A)."},
{"t": "Independent events", "d": "Events where the outcome of one doesn't affect the other."},
{"t": "Combination", "d": "A selection of items where order does not matter."},
],
"apply": "Flip a coin 50 times and record results. Compare your experimental probability of heads with the theoretical 0.5.",
"quiz": [
{"q": "A bag holds 4 red, 5 green and 1 yellow marble. What is P(green)?", "choices": ["1/5", "1/2", "5/9", "4/10"], "answer": 1, "explanation": "5 of 10 marbles are green."},
{"q": "How many different 3-digit codes can be made from digits 0-9 if digits may repeat?", "choices": ["30", "720", "1,000", "100"], "answer": 2, "explanation": "10 × 10 × 10."},
{"q": "A spinner has P(blue) = 0.25. In 200 spins, about how many blues are expected?", "choices": ["25", "50", "75", "100"], "answer": 1, "explanation": "0.25 × 200 = 50."},
],
"deeper": """Common probability misconceptions. The gambler's fallacy (believing a coin is 'due' for heads after several tails) and the equiprobability bias (assuming all outcomes are equally likely, for example, that sums of two dice are equally likely) are well documented. The sum of 7 is most likely with two dice (6/36).

Combinations formula. C(n, r) = n! / (r!(n − r)!). Choosing 3 of 10: 120. Permutations P(n, r) = n!/(n − r)!.

Pacing evidence. ETS notes there is no penalty for wrong answers on Praxis tests, so leaving questions blank only lowers your raw score. Flagging and returning makes better use of time than getting stuck.""",
"practice": [
{"task": "Two dice are rolled. What is the probability the sum is 7?", "answer": "6 favorable outcomes of 36: 1/6."},
{"task": "How many ways can 4 students line up?", "answer": "4 × 3 × 2 × 1 = 24."},
{"task": "Draw two cards from 5 cards numbered 1-5 without replacement. What is P(both even)?", "answer": "2/5 × 1/4 = 2/20 = 1/10."},
],
"sources": [
["Khan Academy: probability", "https://www.khanacademy.org/math/statistics-probability/probability-library"],
["OpenStax: Introductory Statistics 2e (probability topics)", "https://openstax.org/details/books/introductory-statistics-2e"],
["ETS: Praxis Core Mathematics (5733) test page", "https://praxis.ets.org/test/5733.html"],
],
},
],
}
