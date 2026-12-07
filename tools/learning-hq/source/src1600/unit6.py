UNIT = {
"title": "Math: Advanced Math and Problem-Solving and Data Analysis",
"summary": "Equivalent expressions, quadratics, exponential and other nonlinear functions, ratios and percents, and statistics, probability and data.",
"lessons": [
{
"title": "Equivalent expressions and polynomials",
"objective": "Rewrite polynomial, rational and exponential expressions in equivalent forms.",
"content": """Advanced Math questions often ask which expression is equivalent to a given one. The skills are expanding, factoring, combining and simplifying.

Expanding. Distribute every term: (2x + 3)(x − 4) = 2x² − 8x + 3x − 12 = 2x² − 5x − 12. Special products: (a + b)² = a² + 2ab + b²; (a − b)² = a² − 2ab + b²; (a + b)(a − b) = a² − b².

Factoring:
- Greatest common factor: 6x³ − 9x² = 3x²(2x − 3).
- Trinomials: x² + x − 20 = (x + 5)(x − 4).
- Leading coefficient not 1: 2x² + 7x + 3 = (2x + 1)(x + 3).
- Difference of squares: 9x² − 25 = (3x + 5)(3x − 5).

Combining like terms. (4x² − 3x + 2) − (x² + 5x − 7) = 3x² − 8x + 9. Distribute the minus sign to every term.

Exponent rules. x^a · x^b = x^(a+b); x^a / x^b = x^(a−b); (x^a)^b = x^(ab); x^(−a) = 1/x^a; x^(1/n) = ⁿ√x; x^(m/n) = (ⁿ√x)^m. Example: (x^(1/2))^6 = x³.

Rational expressions. Factor and cancel common factors: (x² − 4)/(x² + 4x + 4) = (x − 2)(x + 2)/(x + 2)² = (x − 2)/(x + 2), for x ≠ −2. Add fractions with common denominators: 1/x + 1/(x + 1) = (2x + 1)/(x(x + 1)).

Matching coefficients. If (ax + 3)(x − 2) = 4x² + bx − 6 for all x, expand: ax² + (3 − 2a)x − 6. Match: a = 4 and b = 3 − 8 = −5.

Desmos check. To test whether two expressions are equivalent, graph both. If the graphs coincide everywhere, they are equivalent. You can also substitute a test value, such as x = 2, into the original and each choice.

Polynomial facts. If p(a) = 0, then (x − a) is a factor of p(x). The remainder when p(x) is divided by (x − a) is p(a).""",
"example": """Which is equivalent to (3x − 2)² − (x + 1)²?

Expand: 9x² − 12x + 4 − (x² + 2x + 1) = 8x² − 14x + 3. A quick check with x = 1: the original gives 1 − 4 = −3; 8 − 14 + 3 = −3. ✓""",
"terms": [
{"t": "Equivalent expressions", "d": "Expressions equal for every value of the variable."},
{"t": "Difference of squares", "d": "a² − b² = (a + b)(a − b)."},
{"t": "Factor theorem", "d": "If p(a) = 0, then (x − a) is a factor of p(x)."}
],
"apply": "Pick five expressions from this lesson. For each, write an equivalent form, then check by substituting x = 3 into both.",
"quiz": [
{"q": "Which is equivalent to (x + 5)(x − 3)?", "choices": ["x² + 2x − 15", "x² − 2x − 15", "x² + 8x − 15", "x² − 15"], "answer": 0, "explanation": "x² − 3x + 5x − 15."},
{"q": "Factor 4x² − 49.", "choices": ["(2x − 7)²", "(2x + 7)(2x − 7)", "(4x − 7)(x + 7)", "(2x − 49)(2x + 1)"], "answer": 1, "explanation": "Difference of squares."},
{"q": "If p(3) = 0 for a polynomial p, which must be a factor of p(x)?", "choices": ["x + 3", "x − 3", "3x", "x² + 3"], "answer": 1, "explanation": "The factor theorem."}
]
},
{
"title": "Quadratic equations and functions",
"objective": "Solve quadratic equations and interpret the forms and graphs of quadratic functions.",
"content": """Quadratics are central to Advanced Math.

Solving ax² + bx + c = 0:
- Factoring: x² − 5x − 14 = 0 → (x − 7)(x + 2) = 0 → x = 7 or −2.
- Square roots: (x − 3)² = 16 → x − 3 = ±4 → x = 7 or −1.
- Quadratic formula: x = [−b ± √(b² − 4ac)]/(2a).
- Desmos: graph y = ax² + bx + c and read the x-intercepts.

The discriminant b² − 4ac: positive gives two real solutions, zero gives exactly one, negative gives none. The SAT often asks for a constant that makes an equation have exactly one solution: x² + 6x + c = 0 has one solution when 36 − 4c = 0, c = 9.

Sum and product of roots: sum = −b/a, product = c/a. For 2x² − 8x + 3 = 0, the sum is 4.

Three forms of a quadratic function:
- Standard: f(x) = ax² + bx + c. The y-intercept is c. The vertex's x-coordinate is −b/(2a).
- Vertex: f(x) = a(x − h)² + k. The vertex is (h, k), the maximum if a < 0 or minimum if a > 0.
- Factored: f(x) = a(x − r)(x − s). The x-intercepts are r and s; the vertex's x-coordinate is their average.
Choose the form that displays what a question asks for. If asked for the minimum value, vertex form shows it directly.

Graph features. A parabola opens up if a > 0 and down if a < 0; larger |a| makes it narrower. The axis of symmetry is x = h.

Context. Projectile models h(t) = −16t² + v₀t + h₀ give height over time, in feet with time in seconds. The vertex gives the maximum height and when it occurs; the positive zero gives when it hits the ground. In revenue models, the vertex gives maximum revenue.

Systems with a line and a parabola. Set them equal and solve the quadratic; the number of real solutions tells the number of intersection points.""",
"example": """A ball's height is h(t) = −16t² + 64t + 5. What is its maximum height?

Vertex at t = −64/(2·−16) = 2 seconds. h(2) = −64 + 128 + 5 = 69 feet. In Desmos, graph it and click the maximum point to confirm (2, 69).""",
"terms": [
{"t": "Discriminant", "d": "b² − 4ac, which shows how many real solutions a quadratic has."},
{"t": "Vertex form", "d": "a(x − h)² + k, showing the vertex (h, k)."},
{"t": "Factored form", "d": "a(x − r)(x − s), showing the zeros r and s."}
],
"apply": "Take y = x² − 6x + 5. Rewrite it in vertex form and factored form, then label the vertex, zeros and y-intercept on a sketch, and check in Desmos.",
"quiz": [
{"q": "For what value of c does x² − 10x + c = 0 have exactly one solution?", "choices": ["5", "10", "25", "100"], "answer": 2, "explanation": "100 − 4c = 0 gives c = 25."},
{"q": "What is the minimum value of f(x) = (x + 4)² − 7?", "choices": ["−7", "−4", "4", "7"], "answer": 0, "explanation": "Vertex (−4, −7); a > 0, so the minimum is −7."},
{"q": "What are the x-intercepts of y = 2(x − 1)(x + 5)?", "choices": ["1 and −5", "−1 and 5", "2 and −5", "1 and 5"], "answer": 0, "explanation": "Set each factor equal to zero."}
]
},
{
"title": "Exponential and other nonlinear functions",
"objective": "Model with exponential functions and interpret nonlinear function notation and graphs.",
"content": """Exponential functions. f(x) = a · b^x, with a the initial value and b the growth or decay factor.
- Growth: b > 1. Growth by r percent per period: b = 1 + r. A population of 2,000 growing 5% a year: P(t) = 2000(1.05)^t.
- Decay: 0 < b < 1. Decay by r percent: b = 1 − r. A car worth $25,000 losing 12% a year: V(t) = 25000(0.88)^t.
- Doubling or halving: N(t) = N₀ · 2^(t/d), where d is the doubling time. Half-life: N(t) = N₀(1/2)^(t/h).

Interpreting. In f(t) = 300(0.9)^t, 300 is the starting amount and 0.9 means 10% decrease per period. If the exponent is t/4, the change happens every 4 units of time. If a question asks for a quarterly rate from an annual one, rewrite: (1.08)^t = ((1.08)^(1/4))^(4t).

Linear versus exponential. Linear changes by a constant amount; exponential by a constant percent. A table with equal differences is linear; with equal ratios, exponential. Eventually, exponential growth exceeds any linear growth.

Function notation. f(x) is the output for input x. f(a) = b means the point (a, b) is on the graph. Composition: f(g(x)), evaluate the inside first. Transformations: f(x) + k shifts up; f(x − h) shifts right; −f(x) reflects over the x-axis.

Other nonlinear functions:
- Absolute value graphs form a V.
- Radical equations: isolate the radical and square both sides, then check for extraneous solutions. √(x + 3) = x − 3 → x + 3 = x² − 6x + 9 → x² − 7x + 6 = 0 → x = 1 or 6. Check: x = 1 gives 2 = −2, false; x = 6 gives 3 = 3. Only x = 6.
- Rational equations: multiply by the common denominator and check that solutions don't make a denominator zero.

Reading graphs. Find f(a) by reading the y-value; zeros where the graph meets the x-axis; maximums and minimums; and intervals of increase and decrease.""",
"example": """A culture of 400 bacteria triples every 6 hours. Write a model and find the number after 18 hours.

N(t) = 400 · 3^(t/6). At t = 18: 400 · 3³ = 400 · 27 = 10,800 bacteria.""",
"terms": [
{"t": "Growth factor", "d": "The base b in a · b^x; for r percent growth, b = 1 + r."},
{"t": "Half-life", "d": "The time for a quantity to decay to half its amount."},
{"t": "Extraneous solution", "d": "A solution introduced by squaring or clearing denominators that does not satisfy the original equation."}
],
"apply": "Find a real example of exponential growth or decay, such as compound interest or a medication's half-life. Write a model, explain its parts and predict a value five periods out.",
"quiz": [
{"q": "A town of 10,000 people grows 3% per year. Which models its population after t years?", "choices": ["10000(0.03)^t", "10000(1.03)^t", "10000 + 0.03t", "10000(3)^t"], "answer": 1, "explanation": "3% growth means a factor of 1.03."},
{"q": "In V(t) = 800(0.75)^t, the value decreases by what percent each period?", "choices": ["0.75%", "25%", "75%", "80%"], "answer": 1, "explanation": "1 − 0.75 = 0.25."},
{"q": "Solve √(2x + 1) = 5.", "choices": ["2", "12", "13", "24"], "answer": 1, "explanation": "2x + 1 = 25, x = 12."}
]
},
{
"title": "Ratios, rates, percents and units",
"objective": "Solve problems with ratios, proportions, rates, percents and unit conversions.",
"content": """Problem-Solving and Data Analysis questions often involve proportional reasoning.

Ratios and proportions. A ratio of 2:3 means 2 parts to 3 parts, so the first is 2/5 of the total. Solve proportions by cross-multiplying: 3/8 = x/56 → x = 21. Check that units match on both sides.

Unit rates. Price per item, miles per gallon, words per minute. Compare options by computing unit rates: 12 ounces for $3.00 costs $0.25 per ounce; 20 ounces for $4.40 costs $0.22 per ounce.

Unit conversions. Multiply by conversion factors that equal 1, so units cancel. 45 miles per hour in feet per second: 45 × 5280 / 3600 = 66 feet per second. Area and volume conversions square or cube the factor: 1 square yard = 9 square feet; 1 cubic meter = 1,000,000 cubic centimeters.

Density and other rates. Density = mass/volume; population density = people/area. Speed = distance/time.

Percents:
- Percent of a number: 18% of 250 = 45.
- What percent: 30 out of 120 = 25%.
- Percent change: (new − old)/old. From 80 to 92 is a 15% increase.
- Reverse percent: if a price after a 20% discount is $64, the original was 64/0.8 = $80.
- Successive changes multiply: up 10% then down 10% is 1.1 × 0.9 = 0.99, a 1% net decrease.
- Percent of a percent: 40% of students play a sport, and 25% of those play soccer, so 10% of all students play soccer.

Percentage points versus percent. Moving from 20% to 25% is an increase of 5 percentage points but a 25% relative increase.

Scale. Maps and models: a scale of 1 inch to 50 miles means 3.5 inches is 175 miles.""",
"example": """A store's price for a jacket is $72 after a 25% markup on its cost. What was the cost?

Price = cost × 1.25, so cost = 72 / 1.25 = $57.60. A common error is subtracting 25% of 72, which gives $54.""",
"terms": [
{"t": "Unit rate", "d": "A rate per one unit, such as dollars per ounce."},
{"t": "Reverse percent", "d": "Finding the original amount from an amount after a percent change, by dividing by the multiplier."},
{"t": "Percentage point", "d": "The simple difference between two percents, not a relative change."}
],
"apply": "Compare unit prices of three sizes of a product at a store or online, and calculate which is the best deal. Then compute the percent difference between the best and worst.",
"quiz": [
{"q": "A recipe uses 3 cups of flour for 24 cookies. How many cups for 40 cookies?", "choices": ["4", "4.5", "5", "6"], "answer": 2, "explanation": "3/24 = x/40, x = 5."},
{"q": "After a 15% discount, a bike costs $170. What was the original price?", "choices": ["$185", "$195.50", "$200", "$204"], "answer": 2, "explanation": "170 / 0.85 = 200."},
{"q": "A car travels at 30 meters per second. About how many kilometers per hour is this?", "choices": ["8.3", "50", "108", "1,800"], "answer": 2, "explanation": "30 × 3600 / 1000 = 108."}
]
},
{
"title": "Statistics and data displays",
"objective": "Interpret center, spread and data displays, including scatterplots and lines of best fit.",
"content": """Statistics questions test interpretation more than calculation.

Center. Mean is the average; median is the middle value; mode is the most frequent. Outliers pull the mean toward them but barely affect the median. Adding a very high value raises the mean more than the median. In a right-skewed distribution, with a long tail of high values, the mean is greater than the median.

Spread. Range = maximum − minimum. Standard deviation measures how far values typically are from the mean; a data set with values clustered near the mean has a smaller standard deviation. You will rarely compute it, but you may compare two data sets: which has a greater standard deviation? Look for the more spread out set. Interquartile range, Q3 − Q1, is the spread of the middle half and appears in box plots.

Effects of changes:
- Adding a constant to every value shifts the mean and median by that constant but doesn't change the range or standard deviation.
- Multiplying every value by a constant multiplies the mean, median, range and standard deviation by that constant.

Data displays: histograms, dot plots, box plots, bar graphs, line graphs, two-way tables and scatterplots. Read titles, labels, units and scales.

Scatterplots and lines of best fit. A line of best fit summarizes a linear trend. Its slope is the predicted change in y for each one-unit increase in x; its intercept is the predicted y when x = 0, which may not be meaningful in context. Use it to predict values. Residual = actual − predicted. Strong positive association means points cluster closely around an upward line. Correlation does not imply causation.

Exponential trends in scatterplots curve upward or downward rather than following a line.

Mean from a frequency table. Multiply each value by its frequency, sum, and divide by the total frequency.""",
"example": """A line of best fit for hours studied, x, and test score, y, is y = 4.5x + 62. What does 4.5 mean? The predicted test score increases by 4.5 points for each additional hour studied. A student who studied 6 hours is predicted to score 89; if she scored 92, the residual is 3.""",
"terms": [
{"t": "Standard deviation", "d": "A measure of how spread out data are around the mean."},
{"t": "Line of best fit", "d": "A line summarizing a linear trend in a scatterplot, used for prediction."},
{"t": "Residual", "d": "Actual value minus predicted value."}
],
"apply": "Collect two related measurements for at least ten people or days, such as hours of sleep and mood rating. Plot them in Desmos, add a line of best fit and interpret its slope.",
"quiz": [
{"q": "A data set has a large outlier added. Which measure changes most?", "choices": ["Median", "Mean", "Mode", "Number of values only"], "answer": 1, "explanation": "The mean is sensitive to outliers."},
{"q": "Every value in a data set is increased by 5. The standard deviation", "choices": ["Increases by 5", "Stays the same", "Doubles", "Decreases by 5"], "answer": 1, "explanation": "Shifting all values doesn't change spread."},
{"q": "A line of best fit predicts 50 and the actual value is 46. The residual is", "choices": ["4", "−4", "96", "0"], "answer": 1, "explanation": "Residual = actual − predicted = −4."}
]
},
{
"title": "Probability, sampling and study design",
"objective": "Calculate probabilities from tables, and evaluate conclusions based on sampling and study design.",
"content": """Probability. P(event) = favorable outcomes / total outcomes.

Two-way tables are the SAT's favorite probability format. Read the condition carefully. In a table of 200 students by grade and preferred lunch, the probability that a randomly selected 11th grader prefers pizza uses only 11th graders as the denominator. The probability that a randomly selected pizza-preferrer is an 11th grader uses only pizza-preferrers. These are different.

Other rules:
- P(not A) = 1 − P(A).
- Independent events: P(A and B) = P(A) · P(B).
- P(A or B) = P(A) + P(B) − P(A and B).

Sampling and inference. A sample is used to make conclusions about a population.
- Random sampling from the population of interest allows generalizing to that population.
- A biased sample, such as surveying only people at a gym about exercise habits, doesn't represent the population.
- Larger random samples give more precise estimates.
- Margin of error: a survey estimate of 42% with a margin of error of 3% suggests the true value is plausibly between 39% and 45%. Increasing sample size reduces the margin of error.
- Conclusions apply only to the population sampled.

Study design.
- In an experiment, the researcher assigns treatments. Random assignment to groups allows cause-and-effect conclusions.
- In an observational study, the researcher observes without assigning. It can show association but not causation.
Combine the two ideas: random sampling allows generalizing to the population; random assignment allows causal conclusions. A study with both supports a causal conclusion for the population.

Typical question: A researcher randomly selected 500 adults in a city and found that those who exercised more reported better sleep. Which conclusion is supported? There is an association between exercise and sleep among adults in that city. Not that exercise causes better sleep, and not for all adults everywhere.""",
"example": """A table shows 120 survey respondents: 45 of 70 adults and 30 of 50 teens prefer streaming. If a respondent who prefers streaming is chosen at random, what is the probability they are a teen?

Streaming preferrers total 45 + 30 = 75. Teens among them: 30. P = 30/75 = 0.4.""",
"terms": [
{"t": "Conditional probability", "d": "A probability given a condition, which restricts the denominator to that group."},
{"t": "Random assignment", "d": "Assigning subjects to treatments randomly, which allows causal conclusions."},
{"t": "Margin of error", "d": "The likely range of difference between a sample estimate and the true population value."}
],
"apply": "Design a survey about a school or community question. Describe how you would choose a random sample, what population your conclusions would apply to and what you could not conclude.",
"quiz": [
{"q": "A study randomly assigns volunteers to a new or old training program. Which conclusion is possible?", "choices": ["Association only", "Cause and effect for the volunteers", "Results apply to everyone in the world", "No conclusions"], "answer": 1, "explanation": "Random assignment supports causation among the participants."},
{"q": "A survey of people at a library finds most read daily. Why can't this be generalized to the whole town?", "choices": ["The sample is too large", "The sample is biased toward readers", "Libraries are closed", "Surveys never work"], "answer": 1, "explanation": "Library visitors are not representative."},
{"q": "Increasing the sample size of a random survey generally", "choices": ["Increases the margin of error", "Decreases the margin of error", "Has no effect", "Creates bias"], "answer": 1, "explanation": "Larger samples give more precise estimates."}
]
}
]
}
