# Why-not rationales generated from bank2.py.
WHY = {
'If 4x − 7 = 2x + 9, what is the value of x?': {
  '4': 'Check: 4(4) - 7 = 9, but 2(4) + 9 = 17.',
  '6': 'Check: 17 vs 21.',
  '16': 'Check: 57 vs 41.',
},
'If 3(x + 4) = 5x − 2, what is x?': {
  '5': 'Check: 3(9) = 27, but 5(5) - 2 = 23.',
  '9': 'Check: 39 vs 43.',
  '14': 'Forgets to divide 14 by 2.',
},
'If 8x + 12 = 44, what is the value of 2x + 3?': {
  '4': 'That is x, not 2x + 3.',
  '8': 'That is 2x.',
  '16': 'x = 4, so 2x + 3 = 11.',
},
'For what value of a does ax + 6 = 4x + 6 have infinitely many solutions?': {
  '0': 'The x terms must match.',
  '6': 'That is the constant.',
  '10': 'Adds 4 and 6.',
},
'How many solutions does 5(x − 1) = 5x + 3 have?': {
  'One': 'One solution needs different x coefficients.',
  'Two': 'A linear equation cannot have exactly two.',
  'Infinitely many': 'The constants differ (-5 vs 3), so it never holds.',
},
'A gym charges a $40 sign-up fee and $25 per month. Which function gives the total cost C after m months?': {
  'C = 40m + 25': 'Swaps the fee and the monthly rate.',
  'C = 65m': 'Charges the fee every month.',
  'C = 25m − 40': 'The fee is added, not subtracted.',
},
'The line through (1, 4) and (5, 12) has what slope?': {
  '1/2': 'Run over rise.',
  '4': 'That is the run.',
  '8': 'That is the rise.',
},
'Which equation represents a line parallel to y = 3x − 5 through (0, 2)?': {
  'y = −3x + 2': 'Different slope.',
  'y = (1/3)x + 2': 'Different slope.',
  'y = 2x + 3': 'Swaps slope and intercept.',
},
"In the model W = 180 − 1.5t, a person's weight in pounds after t weeks on a plan, what does 1.5 represent?": {
  'Starting weight': 'That is 180.',
  'Total pounds lost': 'Total loss depends on t.',
  'Number of weeks': 'That is t.',
},
'What is the x-intercept of 2x − 3y = 12?': {
  '−4': 'That is the y-intercept.',
  '4': '2x = 12 gives 6.',
  '12': 'Forgets to divide by 2.',
},
'If x + 2y = 10 and 3x − 2y = 6, what is x?': {
  '2': 'Check: then y = 4, and 3(2) - 8 ≠ 6.',
  '6': 'Check: y = 2, and 18 - 4 ≠ 6.',
  '8': 'Check: y = 1, and 24 - 2 ≠ 6.',
},
'If 2x + 3y = 13 and x − y = −1, what is y?': {
  '2': 'Then x = 1, and 2 + 6 ≠ 13.',
  '4': 'Then x = 3, and 6 + 12 ≠ 13.',
  '5': 'Then x = 4, and 8 + 15 ≠ 13.',
},
'A store sells pens for $2 and notebooks for $5. Maya buys 10 items for $32. How many notebooks did she buy?': {
  '2': '8 pens + 2 notebooks = $26.',
  '6': '4 pens + 6 notebooks = $38.',
  '8': '2 pens + 8 notebooks = $44.',
},
'For what value of k does the system 3x + ky = 7 and 6x + 8y = 5 have no solution?': {
  '2': '3/6 ≠ 2/8; the lines would cross.',
  '6': '3/6 ≠ 6/8.',
  '8': '3/6 ≠ 8/8.',
},
'Which ordered pair satisfies y > 2x − 3 and y < −x + 6?': {
  '(4, 1)': '1 > 2(4) - 3 = 5 is false.',
  '(0, 7)': '7 < 6 is false.',
  '(5, 8)': '8 < -5 + 6 is false.',
},
'Solve 9 − 3x ≤ 21.': {
  'x ≤ −4': 'Forgets to flip when dividing by -3.',
  'x ≤ 4': 'Sign error.',
  'x ≥ 4': 'Sign error.',
},
'A truck can carry at most 2,000 pounds. Each crate weighs 75 pounds. What is the greatest number of crates it can carry?': {
  '25': 'Fits, but not the greatest.',
  '27': '27 x 75 = 2,025, over 2,000.',
  '28': 'Over the limit.',
},
'Which is equivalent to (2x − 3)(x + 5)?': {
  '2x² − 7x − 15': 'Sign of the x term.',
  '2x² + 13x − 15': 'Adds 10x and 3x.',
  '2x² + 7x + 15': 'The constant is 2 x 5 with a minus, so -15.',
},
'Which is equivalent to 9x² − 16?': {
  '(3x − 4)²': 'That expands to 9x² - 24x + 16.',
  '(9x − 4)(x + 4)': 'That expands to 9x² + 32x - 16.',
  '(3x − 8)(3x + 2)': 'That expands to 9x² - 18x - 16.',
},
'Which is equivalent to (x⁵)(x⁻²)?': {
  'x⁷': 'Ignores the negative sign.',
  'x⁻¹⁰': 'Multiplies exponents.',
  'x^(5/2)': 'Divides exponents.',
},
'Which is equivalent to x^(3/2)?': {
  '∛(x²)': 'That is x^(2/3).',
  'x³/2': 'Not a power form.',
  '3x/2': 'Not a power form.',
},
'If (ax + 2)(x − 3) = 5x² + bx − 6 for all x, what is b?': {
  '−15': 'Forgets the +2x term.',
  '13': 'Sign error.',
  '17': 'a = 5, so b = -15 + 2 = -13.',
},
'What are the solutions of x² − 3x − 28 = 0?': {
  '4 and −7': 'Signs reversed.',
  '−4 and −7': 'Product would be +28.',
  '2 and 14': 'Product would be +28.',
},
'For what value of c does x² + 8x + c = 0 have exactly one real solution?': {
  '4': 'Half of 8; c must be (8/2)² = 16.',
  '8': 'That is the coefficient.',
  '64': 'That is b².',
},
'What is the vertex of y = −2(x − 3)² + 7?': {
  '(−3, 7)': '(x - 3) means h = 3.',
  '(3, −7)': 'The +7 means k = 7.',
  '(7, 3)': 'Coordinates swapped.',
},
"The function h(t) = −16t² + 48t + 4 gives a ball's height in feet after t seconds. What is the maximum height?": {
  '36 feet': 'Forgets the +4.',
  '48 feet': 'That is a coefficient.',
  '52 feet': 'Adds 48 + 4.',
},
'What is the sum of the solutions of 3x² − 12x + 5 = 0?': {
  '−4': 'Sign error; the sum is -b/a.',
  '5/3': 'That is the product, c/a.',
  '12': 'Forgets to divide by 3.',
},
'If f(x) = x² − 2x + 1, what is f(4)?': {
  '7': 'Sign error on the 1.',
  '17': 'Sign error on -2x.',
  '25': 'That is (4 + 1)².',
},
'If g(x) = 3x − 1 and h(x) = x², what is h(g(2))?': {
  '11': 'That is g(h(2)), the reverse order.',
  '35': 'g(2) = 5, so h(5) = 25.',
  '49': 'g(2) = 5, so h(5) = 25.',
},
'A car valued at $30,000 loses 15% of its value each year. Which function gives its value after t years?': {
  '30000(0.15)^t': 'Keeps only the lost 15%.',
  '30000 − 0.15t': 'That is linear, not percent decay.',
  '30000(1.15)^t': 'That is growth.',
},
'A population of 1,200 doubles every 5 years. What is it after 15 years?': {
  '3,600': 'Triples instead of doubling three times.',
  '4,800': 'Only two doublings.',
  '7,200': '1,200 x 2³ = 9,600.',
},
'In P(t) = 500(1.04)^t, by what percent does P increase each year?': {
  '0.04%': 'Decimal misread.',
  '40%': 'Ten times too large.',
  '104%': 'That is the growth factor, not the rate.',
},
'What is the solution to √(x + 7) = 4?': {
  '3': '√10 ≠ 4.',
  '16': 'Forgets to subtract 7.',
  '23': 'Adds 7 instead.',
},
'A recipe needs 2 cups of rice for 6 servings. How many cups for 15 servings?': {
  '4': '2/6 x 15 = 5.',
  '6': '2/6 x 15 = 5.',
  '7.5': '2/6 x 15 = 5.',
},
'A jacket costs $68 after a 15% discount. What was the original price?': {
  '$78.20': 'Adds 15% to $68.',
  '$83': 'Adds $15.',
  '$85': '0.85 x 80 = 68.',
},
'A price rises from $50 to $62. What is the percent increase?': {
  '12%': 'That is the dollar increase.',
  '19%': 'Divides by the new price.',
  '62%': 'That is the new price.',
},
'A cyclist travels 18 kilometers in 45 minutes. What is the speed in kilometers per hour?': {
  '13.5': 'Multiplies by 0.75 hours.',
  '20': '18 ÷ 0.75 = 24.',
  '40': '18 ÷ 0.75 = 24.',
},
'In a class, 60% of students play an instrument, and 25% of those play the violin. What percent of the class plays the violin?': {
  '25%': 'That is the violin share of players only.',
  '35%': 'Subtracts.',
  '85%': 'Adds.',
},
'Data set: 4, 6, 6, 8, 11. Adding the value 30 will': {
  'Increase the median more than the mean': 'The median shifts little; the mean jumps.',
  'Not change the mean': 'The mean rises.',
  'Decrease the median': 'The median rises slightly.',
},
"The scores of two classes have the same mean. Class A's scores range from 70 to 90; Class B's from 50 to 100. Which is likely true?": {
  'Class A has a greater standard deviation': 'A is narrower.',
  'They have the same standard deviation': 'The ranges differ.',
  'Neither has a standard deviation': 'Every data set has one.',
},
'A line of best fit is y = 2.5x + 40, where x is hours of practice and y is a test score. What is the predicted score for 8 hours?': {
  '48': 'Adds 8 to 40.',
  '50': '2.5(8) + 40 = 60.',
  '80': '2.5(8) + 40 = 60.',
},
'A two-way table shows 80 students: 30 of 50 juniors and 18 of 30 seniors take art. What is the probability that a randomly chosen senior takes art?': {
  '18/80': 'Divides by all 80 students.',
  '18/48': 'Divides by all art students.',
  '30/50': 'That is juniors.',
},
'Researchers randomly selected 300 adults in a county and found that those who walked daily reported lower stress. Which conclusion is best supported?': {
  'Walking causes lower stress for everyone': 'An observational study does not show cause.',
  'Stress causes walking': 'The direction is not shown.',
  'No conclusion can be drawn about the county': 'Random sampling supports a county-level conclusion.',
},
'What is the area of a triangle with base 14 and height 9?': {
  '72': 'Uses 8 x 9.',
  '126': 'Forgets the 1/2.',
  '23': 'Adds.',
},
'A cylinder has radius 4 and height 6. What is its volume?': {
  '24π': 'Forgets to square.',
  '48π': 'Halves it.',
  '192π': 'Doubles it.',
},
'A right triangle has legs 8 and 15. What is the hypotenuse?': {
  '19': '√(64 + 225) = 17.',
  '23': 'Adds the legs.',
  '289': 'That is 17².',
},
'In right triangle ABC with right angle C, sin A = 12/13. What is cos B?': {
  '5/13': 'That is cos A.',
  '5/12': 'Not cos B; cos B = sin A.',
  '13/12': 'Cosine cannot exceed 1.',
},
'What is the center of the circle x² + y² − 4x + 6y − 3 = 0?': {
  '(−2, 3)': 'Signs flipped.',
  '(4, −6)': 'Coefficients not halved.',
  '(2, 3)': 'y sign wrong.',
},
'A circle has radius 10. What is the length of an arc with central angle 72°?': {
  '2π': '72/360 of 20π = 4π.',
  '10π': 'That is half the circumference.',
  '20π': 'That is the whole circumference.',
},
'Two angles of a triangle measure 3x and 2x, and the third measures 80°. What is x?': {
  '16': '5x = 100 gives 20.',
  '25': '5x = 100 gives 20.',
  '33': 'Divides 100 by 3.',
},
}
