# Why-not rationales generated from bank5.py.
WHY = {
'If 7x − 4 = 3x + 20, what is the value of x?': {
  '4': 'Check: 7(4) - 4 = 24, but 3(4) + 20 = 32.',
  '8': 'Check: 52 vs 44.',
  '24': 'Forgets to divide 24 by 4.',
},
'If 2(3x − 1) = 4x + 10, what is x?': {
  '4': 'Check: 2(11) = 22, but 4(4) + 10 = 26.',
  '8': 'Check: 46 vs 42.',
  '12': 'Forgets to divide 12 by 2.',
},
'If 5x + 15 = 40, what is the value of x + 3?': {
  '5': 'That is x.',
  '11': 'x = 5, so x + 3 = 8.',
  '25': 'That is 5x.',
},
'If 3a − 2b = 12, what is the value of 6a − 4b?': {
  '6': 'Halves instead of doubling.',
  '36': 'Triples it.',
  '48': 'Quadruples it.',
},
'For what value of k does 3(x + k) = 3x + 12 have infinitely many solutions?': {
  '3': '3k must equal 12.',
  '9': '3k must equal 12.',
  '12': 'That is 3k, not k.',
},
'How many solutions does 4(x + 2) = 4x + 7 have?': {
  'Exactly one': 'The x terms cancel and 8 ≠ 7.',
  'Exactly two': 'A linear equation cannot have exactly two.',
  'Infinitely many': 'The constants differ.',
},
'A phone plan costs $25 per month plus $0.10 per text. Which expression gives the monthly cost for t texts?': {
  '25t + 0.10': 'Swaps the fixed fee and the per-text rate.',
  '0.10(25 + t)': 'Multiplies the fee by 0.10.',
  '25.10t': 'Not the right form.',
},
'A tank holds 500 liters and drains at 20 liters per minute. Which function gives the volume after m minutes?': {
  'V(m) = 20m − 500': 'Signs reversed.',
  'V(m) = 500m − 20': 'Swaps the starting amount and the rate.',
  'V(m) = 500 + 20m': 'The tank drains, so subtract.',
},
'In the linear function f(x) = −3x + 8, what does the 8 represent on a graph?': {
  'The slope': '-3 is the slope.',
  'The x-intercept': 'The x-intercept is 8/3.',
  'The maximum': 'A line has no maximum.',
},
'A line passes through (0, 4) and (2, 10). What is its equation?': {
  'y = 4x + 3': 'Swaps slope and intercept.',
  'y = 6x + 4': 'Uses the rise only; slope is 6/2 = 3.',
  'y = 3x + 10': "Uses the second point's y as the intercept.",
},
'Line ℓ has equation y = (2/3)x − 5. Which line is parallel to ℓ?': {
  'y = −(3/2)x + 1': 'That is perpendicular.',
  'y = (3/2)x − 5': 'Reciprocal slope, not parallel.',
  'y = −(2/3)x − 5': 'Opposite slope.',
},
'What is the x-intercept of 4x − 3y = 24?': {
  '(0, −8)': 'That is the y-intercept.',
  '(8, 0)': '4x = 24 gives x = 6.',
  '(−6, 0)': 'Sign error.',
},
'A taxi charges $3 plus $2 per mile. A ride cost $19. How many miles was it?': {
  '6': '6 miles costs $15.',
  '9.5': 'Ignores the $3 fee.',
  '11': '11 miles costs $25.',
},
'Solve the system: y = 2x + 1 and y = −x + 7.': {
  '(3, 4)': 'y = 7 on the first line, not 4.',
  '(1, 3)': 'y = 6 on the second line, not 3.',
  '(4, 3)': 'y = 9 on the first line, not 3.',
},
'Solve the system: 3x + 2y = 16 and x − 2y = 0.': {
  '(2, 4)': '2 - 8 ≠ 0.',
  '(6, −1)': '6 + 2 = 8, not 0.',
  '(3, 1.5)': '9 + 3 = 12, not 16.',
},
'The system 2x + 3y = 6 and 4x + 6y = c has no solution when c is': {
  '12': 'c = 12 makes the same line (infinitely many).',
  '0 only': 'Other values also give no solution.',
  '6 only': 'Other values also give no solution.',
},
'The system ax + 2y = 8 and 3x + 6y = 24 has infinitely many solutions. What is a?': {
  '2': '2/3 ≠ 2/6.',
  '3': '3/3 ≠ 2/6.',
  '6': '6/3 ≠ 2/6.',
},
'Adult tickets cost $12 and child tickets $8. A family bought 7 tickets for $72. How many adult tickets?': {
  '3': '3 adult + 4 child = $68.',
  '5': '5 adult + 2 child = $76.',
  '2': '2 adult + 5 child = $64.',
},
'Which ordered pair satisfies y > 2x − 3?': {
  '(2, 1)': '1 > 1 is false.',
  '(3, 2)': '2 > 3 is false.',
  '(4, 4)': '4 > 5 is false.',
},
'A student needs at least 270 points over 3 tests. She scored 85 and 92. Which inequality gives the third score s she needs?': {
  's ≤ 93': 'Wrong direction.',
  's ≥ 90': '90 is the average, not the needed total.',
  's > 270': '270 is the total of all three.',
},
'If −2 < 3x + 1 < 10, which is a possible value of x?': {
  '−2': '-2 gives 3(-2) + 1 = -5, below -2.',
  '4': '4 gives 13, above 10.',
  '3': '3 gives 10, not less than 10.',
},
'A gym charges $40 to join and $15 per month. Another charges no fee and $20 per month. After how many months is the cost equal?': {
  '6': 'At 6 months: $130 vs $120.',
  '10': 'At 10: $190 vs $200.',
  '4': 'At 4: $100 vs $80.',
},
'If f(x) = 4x − 9, for what value of x is f(x) = 11?': {
  '35': 'That is f(11).',
  '2.5': '4(2.5) - 9 = 1.',
  '−5': '4(-5) - 9 = -29.',
},
'If f(x) = x² − 3x and f(a) = 10, which is a possible value of a?': {
  '2': 'f(2) = -2.',
  '−5': 'f(-5) = 40.',
  '10': 'f(10) = 70.',
},
'What are the solutions to x² − 7x + 12 = 0?': {
  '−3 and −4': 'Signs reversed.',
  '2 and 6': 'Product 12, but sum 8.',
  '1 and 12': 'Product 12, but sum 13.',
},
'What are the solutions to x² = 5x?': {
  '5 only': 'Dividing by x loses x = 0.',
  '−5 and 5': 'That solves x² = 25.',
  '0 only': 'Misses x = 5.',
},
'What are the solutions to 3x² − 12 = 0?': {
  '4 and −4': 'Forgets the square root.',
  '√12 only': 'Not simplified, and misses the negative.',
  '3 and −3': '3² = 9, not 4.',
},
'Using the quadratic formula, the solutions of x² − 4x − 1 = 0 are': {
  '4 ± √5': 'Forgets to divide 4 by 2.',
  '2 ± √3': 'The discriminant is 20, so √20 = 2√5.',
  '−2 ± √5': 'Sign error.',
},
'How many real solutions does 2x² − 4x + 2 = 0 have?': {
  'Zero': 'The discriminant is 0.',
  'Two': 'The discriminant is 0.',
  'Infinitely many': 'A quadratic has at most 2.',
},
'For what value of c does x² + 6x + c = 0 have exactly one real solution?': {
  '6': 'That is the coefficient.',
  '36': 'That is b².',
  '3': 'Half of 6, not squared.',
},
'The function f(x) = (x − 2)(x + 6) has a minimum at x =': {
  '2': 'That is a zero.',
  '−6': 'That is a zero.',
  '4': 'The vertex is midway between 2 and -6.',
},
'What is the minimum value of f(x) = (x − 2)(x + 6)?': {
  '−12': 'That is f(0).',
  '−2': 'That is the x-value of the vertex.',
  '0': 'That is the value at the zeros.',
},
'The graph of y = −2(x + 1)² + 5 has a maximum at': {
  '(1, 5)': 'Sign of h.',
  '(−1, −5)': 'Sign of k.',
  '(5, −1)': 'Coordinates swapped.',
},
'Which equation has a graph that opens downward with vertex (3, −2)?': {
  'y = (x − 3)² − 2': 'Opens upward.',
  'y = −(x + 3)² − 2': 'Vertex at x = -3.',
  'y = −(x − 3)² + 2': 'Vertex at y = 2.',
},
"A ball's height is h(t) = −16t² + 64t. When does it hit the ground?": {
  't = 2': 'That is when it peaks.',
  't = 8': 'Not a zero of h.',
  't = 16': 'Not a zero of h.',
},
"A ball's height is h(t) = −16t² + 64t. What is its maximum height?": {
  '32 feet': 'h(2) = -64 + 128 = 64.',
  '128 feet': 'Doubles 64.',
  '48 feet': 'That is h(1).',
},
'Expand (2x − 3)².': {
  '4x² − 9': 'Missing the -12x term.',
  '4x² + 9': 'Missing the middle term.',
  '4x² − 6x + 9': 'Middle term is 2(2x)(-3).',
},
'Simplify (3x² + 2x − 5) − (x² − 4x + 1).': {
  '2x² − 2x − 4': 'Sign error when subtracting -4x.',
  '4x² + 6x − 6': 'Adds the x² terms instead of subtracting.',
  '2x² + 6x − 4': '-5 - 1 = -6.',
},
'What is the product (x + 4)(x² − 2x + 3)?': {
  'x³ − 2x² + 3x + 4': 'Leaves out the 4(x² - 2x + 3) part.',
  'x³ + 2x² + 11x + 12': 'Wrong x term.',
  'x³ + 6x² − 5x + 12': 'Wrong x² term.',
},
'Factor 2x² + 7x + 3.': {
  '(2x + 3)(x + 1)': 'Expands to 2x² + 5x + 3.',
  '(2x − 1)(x − 3)': 'Expands to 2x² - 7x + 3.',
  '(x + 7)(2x + 3)': 'Leading term would be 2x².',
},
'Which is a factor of x³ − 4x?': {
  'x − 4': 'x³ - 4x = x(x - 2)(x + 2).',
  'x + 4': 'Not a factor.',
  'x² + 4': 'Not a factor.',
},
'If p(x) is a polynomial and p(3) = 0, which must be a factor of p(x)?': {
  'x + 3': 'Would mean p(-3) = 0.',
  '3x': 'Not implied.',
  'x − 1/3': 'Would mean p(1/3) = 0.',
},
'When p(x) = x³ − 2x + 5 is divided by x − 2, the remainder is': {
  '5': 'That is the constant term.',
  '1': 'p(2) = 8 - 4 + 5 = 9.',
  '13': 'p(2) = 8 - 4 + 5 = 9.',
},
'Simplify (x² − 9)/(x − 3) for x ≠ 3.': {
  'x − 3': 'Cancels the wrong factor.',
  'x² − 3': 'Not a factoring result.',
  'x + 9': 'Not a factoring result.',
},
'Solve 2/x + 3 = 5.': {
  '2': '2/2 + 3 = 4.',
  '−1': '-2 + 3 = 1.',
  '1/2': '4 + 3 = 7.',
},
'Solve √(x + 5) = 4.': {
  '21': 'Adds 5 instead of subtracting.',
  '−1': 'Subtracts 5 from 4, not 16.',
  '16': 'Forgets to subtract 5.',
},
'Solve √(2x − 1) = x − 2.': {
  '1': 'Extraneous: √1 = 1, but 1 - 2 = -1.',
  '1 and 5': 'x = 1 is extraneous.',
  'No solution': 'x = 5 works.',
},
'Which is equivalent to x^(2/3)?': {
  '√(x³)': 'That is x^(3/2).',
  'x²/3': 'Not a radical form.',
  '2∛x/3': 'Not equivalent.',
},
'Which is equivalent to (x⁻² y³)/(x y⁻¹)?': {
  'y²/x': 'Exponents: x^(-2-1), y^(3+1).',
  'x³y⁴': 'x has a negative exponent, so it goes below.',
  'y⁴/x': 'Exponent of x is -3.',
},
'A population of 500 bacteria doubles every 3 hours. Which function gives the population after t hours?': {
  'P(t) = 500 · 2^(3t)': 'Grows far too fast.',
  'P(t) = 500 + 2t': 'Linear.',
  'P(t) = 500 · 3^(t/2)': 'Wrong base.',
},
'A car worth $20,000 loses 15% of its value each year. Which expression gives its value after n years?': {
  '20,000(1.15)^n': 'That is growth.',
  '20,000 − 0.15n': 'Linear, not percent decay.',
  '20,000(0.15)^n': 'Keeps only the lost 15%.',
},
'The function f(t) = 1,200(1.04)^t models a savings balance. What does 1.04 indicate?': {
  'The balance grows by $4 per year': 'Percent, not dollars.',
  'The balance shrinks 4% per year': '1.04 > 1 means growth.',
  'The initial balance': 'That is 1,200.',
},
'Which function is exponential decay?': {
  'f(x) = 0.7(3)^x': 'Base 3 > 1 means growth.',
  'f(x) = 3x + 0.7': 'Linear.',
  'f(x) = x^0.7': 'A power function.',
},
'A substance has a half-life of 5 years. Starting with 80 g, how much remains after 15 years?': {
  '20 g': 'Two half-lives.',
  '40 g': 'One half-life.',
  '5 g': 'Four half-lives.',
},
'If f(x) = 2^x, what is f(5) − f(3)?': {
  '4': '2^(5-3), not a difference.',
  '16': '2^4, not 32 - 8.',
  '8': 'That is f(3).',
},
'Which expression is equivalent to 9^x?': {
  '3^(x + 2)': 'Equals 9 · 3^x.',
  '(3^x)/2': 'Not equivalent.',
  '2·3^x': 'Not equivalent.',
},
'If 4^(x + 1) = 64, what is x?': {
  '3': 'That is x + 1.',
  '4': '4^5 is too large.',
  '15': 'Not a power rule.',
},
'If f(x) = x² + 1 and g(x) = 3x − 2, what is f(g(1))?': {
  '1': 'That is g(1).',
  '4': 'That is g(f(1)).',
  '10': 'g(1) = 1, so f(1) = 2.',
},
'The function f is defined by f(x) = |x − 4|. What is f(1)?': {
  '−3': 'Absolute values are not negative.',
  '5': 'That is |1 + 4|.',
  '1': 'That is |1|.',
},
'Which value of x is NOT in the domain of f(x) = 5/(x + 2)?': {
  '2': 'Defined.',
  '0': 'Defined.',
  '5': 'Defined.',
},
'The graph of y = f(x) is shifted 3 units right. Which equation describes the new graph?': {
  'y = f(x + 3)': 'Shifts left.',
  'y = f(x) + 3': 'Shifts up.',
  'y = f(x) − 3': 'Shifts down.',
},
'The graph of y = x² is reflected across the x-axis and moved up 4. Its equation is': {
  'y = −(x + 4)²': 'Shifts left.',
  'y = x² − 4': 'No reflection.',
  'y = −x² − 4': 'Moves down.',
},
'If x + 1/x = 5, what is x² + 1/x²?': {
  '25': 'Forgets the middle 2.',
  '27': 'Adds 2 instead of subtracting.',
  '21': 'Subtracts 4.',
},
'If x² − y² = 40 and x − y = 4, what is x + y?': {
  '36': 'Subtracts.',
  '44': 'Adds.',
  '160': 'Multiplies.',
},
'The expression (x + 5)² − (x − 5)² equals': {
  '50': 'The x² and 25 terms cancel, leaving 20x.',
  '0': 'They do not cancel completely.',
  '10x': 'The middle terms are 10x and -10x, so 20x.',
},
'For the equation ax² + 8x + 2 = 0 to have two real solutions, a must be': {
  'Greater than 8': 'Then 64 - 8a < 0.',
  'Exactly 8': 'Then the discriminant is 0.',
  'Any value': 'a = 0 is not quadratic.',
},
'What is the sum of the solutions of x² − 10x + 21 = 0?': {
  '21': 'That is the product.',
  '−10': 'Sign error.',
  '7': 'That is one root.',
},
'What is the product of the solutions of 2x² − 6x − 8 = 0?': {
  '3': 'That is the sum.',
  '−8': 'Forgets to divide by 2.',
  '4': 'Sign error.',
},
'If y = kx and y = 18 when x = 6, what is y when x = 10?': {
  '60': 'Multiplies 6 x 10.',
  '22': 'Adds 4.',
  '3': 'That is k.',
},
'The equation 0.5(4x − 6) = 2x − 3 has': {
  'No solution': 'Both sides are 2x - 3.',
  'One solution': 'They are equal for all x.',
  'Two solutions': 'A linear identity.',
},
'Which equation represents a line with slope −4 passing through (2, 1)?': {
  'y = −4x + 1': 'At x = 2 gives -7.',
  'y = 4x − 7': 'Wrong slope sign.',
  'y = −4x − 7': 'At x = 2 gives -15.',
},
'A rental costs $50 plus $0.25 per mile. Which inequality gives the miles m that keep the cost at most $80?': {
  '50m + 0.25 ≤ 80': 'Swaps fee and rate.',
  '0.25m ≥ 80': 'Leaves out the fee.',
  '50 + 0.25m ≥ 80': 'Wrong direction.',
},
'If (x − 2)/3 = (x + 4)/5, what is x?': {
  '13': '11/3 ≠ 17/5.',
  '7': '5/3 ≠ 11/5.',
  '1': '-1/3 ≠ 1.',
},
'Which expression is equivalent to 4(x + 3) − 2(x − 1)?': {
  '2x + 10': '-2(-1) is +2.',
  '6x + 14': 'Adds 4x and 2x.',
  '2x + 11': '12 + 2 = 14.',
},
'If 3^a · 3^b = 3⁷ and a − b = 1, what is a?': {
  '3': 'That is b.',
  '7': 'That is a + b.',
  '8': 'Too large.',
},
'The function g(x) = 2x² − 8 has zeros at': {
  'x = 4 and x = −4': 'Forgets the square root.',
  'x = 8 only': 'Not a zero.',
  'x = 0': 'g(0) = -8.',
},
"A rectangle's length is 3 more than its width, and its area is 40. What is the width?": {
  '8': 'That is the length.',
  '4': '4 x 7 = 28.',
  '10': '10 x 13 = 130.',
},
'Which value makes 1/(x − 1) + 1 = x/(x − 1) true for all x ≠ 1?': {
  'x = 0 only': 'It holds for every x ≠ 1.',
  'x = 2 only': 'It holds for every x ≠ 1.',
  'No value': 'It holds for every x ≠ 1.',
},
'Line p passes through (−1, 3) and (3, −5). What is its slope?': {
  '2': 'Sign error.',
  '−1/2': 'Reciprocal.',
  '−8': 'That is the rise only.',
},
'Which line is perpendicular to 2x + 5y = 10?': {
  'y = −(2/5)x + 3': 'That is parallel.',
  'y = (2/5)x': 'Not perpendicular.',
  'y = −(5/2)x': 'Not the opposite sign.',
},
'If f(x) = (x + 3)/(x − 1), what is f(5)?': {
  '4': '8/4 = 2.',
  '1/2': 'Inverted.',
  '8': 'That is the numerator.',
},
}
