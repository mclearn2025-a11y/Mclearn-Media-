UNIT = {
"title": "Math: Algebra",
"summary": "Linear equations in one and two variables, linear functions, systems of equations and linear inequalities, and modeling real situations.",
"lessons": [
{
"title": "Linear equations in one variable",
"objective": "Solve linear equations in one variable, including those with fractions, and recognize equations with no solution or infinitely many.",
"content": """Linear equations in one variable are the foundation of the Algebra domain.

Solving. Use inverse operations to isolate the variable, doing the same to both sides:
- Distribute and combine like terms: 3(2x − 5) + 4 = 19 → 6x − 15 + 4 = 19 → 6x − 11 = 19 → 6x = 30 → x = 5.
- Clear fractions by multiplying both sides by the least common denominator: x/4 + x/6 = 5 → multiply by 12: 3x + 2x = 60 → x = 12.
- Move variable terms to one side: 7x − 4 = 3x + 12 → 4x = 16 → x = 4.

Number of solutions. When you simplify:
- If you get x = a number, there is exactly one solution.
- If the variables cancel and you get a false statement such as 0 = 5, there is no solution.
- If the variables cancel and you get a true statement such as 0 = 0, there are infinitely many solutions.
The SAT often asks for a constant that makes an equation have no solution: in ax + 3 = 5x + b, there is no solution when a = 5 and b ≠ 3, since the x terms cancel and the constants differ. There are infinitely many solutions when a = 5 and b = 3.

Solve for an expression. Sometimes you need not find x: If 4x + 6 = 22, what is 2x + 3? Divide both sides by 2: 2x + 3 = 11.

Literal equations. Solve a formula for one variable: from P = 2l + 2w, w = (P − 2l)/2.

Word problems. Translate carefully: is, was and equals mean =; of often means multiply; more than means add; less than reverses order: 5 less than x is x − 5. Define the variable and check that your answer answers the question.

Desmos. You can type both sides of an equation as y = left side and y = right side and find the intersection's x-coordinate, a quick check.""",
"example": """For what value of k does 3(x + 2) = 3x + k have infinitely many solutions?

Distribute: 3x + 6 = 3x + k. The x terms cancel, leaving 6 = k. If k = 6, the statement is always true, so there are infinitely many solutions. For any other k, there would be no solution.""",
"terms": [
{"t": "No solution", "d": "Variables cancel and a false statement remains, such as 0 = 4."},
{"t": "Infinitely many solutions", "d": "Variables cancel and a true statement remains, such as 0 = 0."},
{"t": "Literal equation", "d": "A formula solved for one of its variables."}
],
"apply": "Write three equations: one with one solution, one with none and one with infinitely many. Solve each and explain how you can tell which type it is.",
"quiz": [
{"q": "Solve 5(x − 2) = 3x + 4.", "choices": ["3", "5", "7", "9"], "answer": 2, "explanation": "5x − 10 = 3x + 4, 2x = 14, x = 7."},
{"q": "How many solutions does 2(x + 3) = 2x + 5 have?", "choices": ["None", "One", "Two", "Infinitely many"], "answer": 0, "explanation": "2x + 6 = 2x + 5 gives 6 = 5, false."},
{"q": "If 6x − 9 = 21, what is 2x − 3?", "choices": ["5", "7", "10", "12"], "answer": 1, "explanation": "Divide both sides by 3: 2x − 3 = 7."}
]
},
{
"title": "Linear functions and their graphs",
"objective": "Write, interpret and graph linear functions, including slope and intercepts in context.",
"content": """A linear function has a constant rate of change and can be written f(x) = mx + b, where m is the slope and b is the y-intercept, the value of f(0).

Slope as a rate. Slope = change in y / change in x. In context, it is a rate: dollars per hour, miles per gallon, degrees per minute. The y-intercept is the starting value when x = 0.

Interpreting models. The SAT often gives a model and asks what a number means. If C(h) = 45h + 120 gives the cost of a repair taking h hours, then 45 is the cost per hour and 120 is a fixed fee. If a question asks what C(3) represents, it is the total cost of a 3-hour repair.

Writing a linear function:
- From slope and intercept: directly as y = mx + b.
- From two points: find m, then substitute a point to find b. Through (2, 7) and (5, 16): m = 9/3 = 3; 7 = 3(2) + b, b = 1; y = 3x + 1.
- From a table: check that y changes by a constant amount for equal steps in x.
- From a word problem: identify the rate and the starting amount.

Graphs. Positive slope rises left to right; negative falls; zero is horizontal. The x-intercept is where y = 0. Parallel lines have equal slopes; perpendicular lines have slopes whose product is −1.

Standard form. Ax + By = C. The slope is −A/B, the x-intercept C/A and the y-intercept C/B. Standard form often appears in budget problems: 3x + 5y = 60 could describe buying x items at $3 and y at $5 with $60.

Linear versus exponential. A linear function adds the same amount each step; an exponential function multiplies by the same factor. A tree growing 2 feet per year is linear; a population growing 2 percent per year is exponential.""",
"example": """A phone plan's monthly cost is modeled by C(g) = 12g + 30, where g is gigabytes of data. What does 12 represent?

12 is the coefficient of g, so it is the additional cost per gigabyte. The 30 is the base monthly charge with no data. C(5) = 90 means the cost for 5 gigabytes is $90.""",
"terms": [
{"t": "Slope", "d": "The constant rate of change of a linear function, rise over run."},
{"t": "y-intercept", "d": "The value of the function when x = 0, often a starting amount."},
{"t": "Standard form", "d": "Ax + By = C, with slope −A/B."}
],
"apply": "Write a linear model for a real situation from your life, such as saving money each week. Explain what the slope and intercept mean, and use it to predict a future value.",
"quiz": [
{"q": "What is the equation of the line through (0, −2) and (4, 6)?", "choices": ["y = 2x − 2", "y = 4x − 2", "y = 2x + 6", "y = −2x + 2"], "answer": 0, "explanation": "Slope 8/4 = 2, intercept −2."},
{"q": "In T(m) = 72 − 3m, the temperature of a drink after m minutes in a fridge, what does 3 represent?", "choices": ["Starting temperature", "Degrees lost per minute", "Final temperature", "Minutes until cold"], "answer": 1, "explanation": "The slope −3 means 3 degrees lost each minute."},
{"q": "What is the slope of 2x + 5y = 10?", "choices": ["2/5", "−2/5", "5/2", "−5/2"], "answer": 1, "explanation": "Slope = −A/B = −2/5."}
]
},
{
"title": "Systems of linear equations",
"objective": "Solve systems of two linear equations by substitution, elimination and graphing, and determine the number of solutions.",
"content": """A system of linear equations is two or more equations with the same variables. Its solution is the point where all are true, where the lines intersect.

Substitution. Solve one equation for a variable and substitute into the other. y = 2x − 1 and 3x + y = 14: 3x + 2x − 1 = 14 → 5x = 15 → x = 3, y = 5.

Elimination. Add or subtract equations, after multiplying if needed, so one variable cancels. 2x + 3y = 12 and 4x − 3y = 6: add to get 6x = 18, x = 3, then y = 2.

Graphing with Desmos. Type both equations and click the intersection. This is often the fastest method on the SAT and a good check.

Number of solutions:
- One solution: different slopes, lines intersect once.
- No solution: same slope, different intercepts, parallel lines.
- Infinitely many: the same line, one equation a multiple of the other.
For ax + 4y = 8 and 3x + 2y = 5 to have no solution, the slopes must match: −a/4 = −3/2, so a = 6, and then check the intercepts differ: 2 versus 2.5, so they do.

Word problems. Systems model two unknowns with two relationships. A theater sells adult tickets for $12 and student tickets for $7. It sold 200 tickets for $1,900. Let a and s be the numbers sold: a + s = 200 and 12a + 7s = 1900. Substituting s = 200 − a: 12a + 1400 − 7a = 1900 → 5a = 500 → a = 100, s = 100.

Asking for a combination. Sometimes the SAT asks for x + y or x − y, which may come directly from adding or subtracting the equations without solving for each variable.""",
"example": """If 3x + 2y = 17 and x + 2y = 11, what is x?

Subtract the second equation from the first: 2x = 6, so x = 3. There is no need to find y unless asked; y = 4.""",
"terms": [
{"t": "System of equations", "d": "Two or more equations solved together; the solution satisfies all of them."},
{"t": "Elimination", "d": "Adding or subtracting equations to cancel a variable."},
{"t": "Parallel lines", "d": "Lines with the same slope and different intercepts, giving no solution."}
],
"apply": "Write a word problem about buying two kinds of items with a total count and a total cost. Solve it by substitution, by elimination and with Desmos.",
"quiz": [
{"q": "Solve: x + y = 9 and x − y = 3. What is y?", "choices": ["3", "6", "9", "12"], "answer": 0, "explanation": "Adding gives x = 6, so y = 3."},
{"q": "For what value of k does 2x + ky = 4 and 4x + 6y = 9 have no solution?", "choices": ["2", "3", "4", "6"], "answer": 1, "explanation": "Slopes match when k = 3; the intercepts 4/3 and 3/2 differ."},
{"q": "If 2x + y = 10 and x + 2y = 8, what is x + y?", "choices": ["4", "6", "9", "18"], "answer": 1, "explanation": "Adding gives 3x + 3y = 18, so x + y = 6."}
]
},
{
"title": "Linear inequalities",
"objective": "Solve and graph linear inequalities and systems of inequalities, and interpret them in context.",
"content": """Linear inequalities use <, >, ≤ or ≥ instead of =. They describe ranges of values.

Solving one-variable inequalities works like equations, with one key rule: multiplying or dividing both sides by a negative number reverses the inequality. −4x + 3 ≤ 15 → −4x ≤ 12 → x ≥ −3.

Compound inequalities. −2 < 3x + 1 ≤ 10 → −3 < 3x ≤ 9 → −1 < x ≤ 3.

Two-variable inequalities. y > 2x − 1 describes all points above the line y = 2x − 1, with the line dashed because points on it are not included. y ≤ 2x − 1 includes the line, drawn solid, and points below it. To test whether a point is a solution, substitute it.

Systems of inequalities. The solution region is where the shaded regions overlap. A question may ask which point lies in the solution region: test each choice in all inequalities. Desmos shades regions automatically; type each inequality and look for the overlap.

Inequalities in context. Constraints such as at least, at most, no more than, a minimum of and must not exceed translate to inequalities:
- At least means ≥.
- At most and no more than mean ≤.
- More than means >; less than means <.
Example: A student has $50 to spend on notebooks at $3 and pens at $2 and must buy at least 5 notebooks. Constraints: 3n + 2p ≤ 50 and n ≥ 5.

Questions may ask for the maximum or minimum whole number that satisfies a context: If each box holds at most 12 books, how many boxes are needed for 100 books? 100/12 ≈ 8.33, so 9 boxes, rounding up because a partial box is still needed.""",
"example": """A delivery van can carry at most 1,500 pounds. The driver weighs 180 pounds, and each package weighs 40 pounds. What is the maximum number of packages?

180 + 40p ≤ 1500 → 40p ≤ 1320 → p ≤ 33. The maximum is 33 packages.""",
"terms": [
{"t": "Inequality reversal", "d": "Flipping the inequality sign when multiplying or dividing by a negative."},
{"t": "Solution region", "d": "The area of the graph where all inequalities in a system are true."},
{"t": "At least / at most", "d": "Phrases that translate to ≥ and ≤."}
],
"apply": "Write a budget problem with two constraints. Graph the system in Desmos, shade the solution region and identify three points that satisfy both constraints.",
"quiz": [
{"q": "Solve 7 − 2x > 15.", "choices": ["x > −4", "x < −4", "x > 4", "x < 4"], "answer": 1, "explanation": "−2x > 8; dividing by −2 reverses: x < −4."},
{"q": "Which point satisfies y < x + 2 and y > −x?", "choices": ["(0, 3)", "(1, 1)", "(−2, 1)", "(0, −1)"], "answer": 1, "explanation": "1 < 3 and 1 > −1, so (1, 1) works."},
{"q": "A club needs at least $600. It has $150 and earns $25 per car washed. What inequality gives the number of cars c?", "choices": ["150 + 25c ≤ 600", "150 + 25c ≥ 600", "25c ≥ 150", "150c + 25 ≥ 600"], "answer": 1, "explanation": "At least means ≥."}
]
},
{
"title": "Modeling with linear relationships",
"objective": "Build and interpret linear models from words, tables and graphs, and answer multi-step questions in context.",
"content": """Many Algebra questions are word problems that require building a linear model, then using it.

Building a model. Identify:
- The variables and what they represent, with units.
- The rate of change: the amount that changes per unit.
- The starting value: the amount when the input is zero.
Then write y = (rate)x + (start).

Example: A pool contains 800 gallons and is drained at 25 gallons per minute. V(t) = 800 − 25t. When is it empty? 0 = 800 − 25t, t = 32 minutes.

From a table. Check for a constant difference. Hours 0, 2, 4, 6 and earnings 15, 45, 75, 105: earnings rise 30 every 2 hours, so 15 per hour, starting at 15. E(h) = 15h + 15.

From a graph. Read the y-intercept and find the slope from two clear points. Watch the scale on each axis.

Interpreting. Questions ask:
- What does the slope mean in context? The amount the output changes for each one-unit increase in the input.
- What does the intercept mean? The output when the input is zero.
- What does a particular value mean? For example, the solution of V(t) = 0 is when the pool is empty.
- How much does the output change if the input increases by some amount? Multiply the slope by that amount.

Unit rates and conversions often appear together: A car uses 1 gallon per 28 miles; how many gallons for 350 miles? 350/28 = 12.5 gallons.

Two-model comparisons. Plan A costs $20 plus $0.05 per minute; Plan B costs $0.12 per minute with no fee. When do they cost the same? 20 + 0.05m = 0.12m → 20 = 0.07m → m ≈ 286 minutes. For fewer minutes, B is cheaper; for more, A is cheaper.

Reasonableness. Check your answer makes sense: time can't be negative; a count of people must be a whole number.""",
"example": """A candle is 24 cm tall and burns 1.5 cm per hour. Write a model and find when it will be 9 cm tall.

h(t) = 24 − 1.5t. Set 9 = 24 − 1.5t → 1.5t = 15 → t = 10 hours. The slope −1.5 means it loses 1.5 cm each hour.""",
"terms": [
{"t": "Rate of change", "d": "The amount the output changes per unit of input."},
{"t": "Starting value", "d": "The output when the input equals zero."},
{"t": "Break-even point", "d": "The input at which two models give the same output."}
],
"apply": "Compare two real pricing plans, such as two phone or streaming plans. Write a linear model for each, find when they cost the same and decide which is better for your use.",
"quiz": [
{"q": "A tank holds 500 liters and loses 20 liters per hour. After how many hours is it empty?", "choices": ["20", "25", "30", "480"], "answer": 1, "explanation": "500/20 = 25 hours."},
{"q": "In P(n) = 8n − 200, the profit from selling n shirts, what does −200 represent?", "choices": ["Profit per shirt", "Fixed costs before any sales", "Number of shirts", "Selling price"], "answer": 1, "explanation": "With zero shirts sold, the profit is −200, a fixed cost."},
{"q": "Plan A costs $10 plus $2 per ride; Plan B costs $4 per ride. At how many rides are they equal?", "choices": ["3", "4", "5", "10"], "answer": 2, "explanation": "10 + 2r = 4r gives r = 5."}
]
}
]
}
