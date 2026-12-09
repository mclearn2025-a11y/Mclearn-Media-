# Why-not rationales generated from bank2.py.
WHY = {
'What is 3/4 + 2/3?': {
  '5/7': 'Adds numerators and denominators; use a common denominator of 12.',
  '6/7': 'Not the sum; with denominator 12 it is 9/12 + 8/12.',
  '5/12': 'Right denominator, but the numerators 9 and 8 were not used.',
},
'What is 2/5 divided by 4/15?': {
  '8/75': 'Multiplied without flipping the second fraction.',
  '2/3': 'This is the reciprocal of the answer.',
  '6/5': '(2/5)(15/4) = 30/20 = 3/2, not 6/5.',
},
'If 5 notebooks cost $7.50, how much do 12 notebooks cost?': {
  '$15.00': 'That is the cost of 10 notebooks at $1.50 each.',
  '$16.50': 'That is 11 notebooks.',
  '$21.00': 'That is 14 notebooks.',
},
'What is 35% of 240?': {
  '72': 'That is 30% of 240.',
  '96': 'That is 40% of 240.',
  '68': '0.35 x 240 = 84, not 68.',
},
"A shirt's price drops from $40 to $30. What is the percent decrease?": {
  '10%': 'The $10 drop is not 10% of $40.',
  '33⅓%': 'Divides by the new price ($30), not the original.',
  '75%': 'That is the new price as a percent of the old.',
},
'A price increases 10% and then decreases 10%. Compared with the original, the final price is': {
  'The same': 'The 10% cut is taken from a larger amount.',
  '1% higher': 'The final price is 1.1 x 0.9 = 0.99 of the original.',
  '10% lower': 'The changes nearly cancel; 0.99 is 1% lower.',
},
'What is 27^(2/3)?': {
  '6': 'Multiplies the cube root 3 by 2 instead of squaring it.',
  '18': 'Multiplies 27 by 2/3.',
  '81': 'That is 27 to the 4/3 power.',
},
'Simplify (x³)(x⁴).': {
  'x¹²': 'Multiplies exponents; when multiplying powers, add them.',
  '2x⁷': 'No coefficient 2 appears.',
  'x': 'Subtracts exponents; that is for division.',
},
'Simplify √98.': {
  '2√7': 'That is the square root of 28.',
  '49√2': 'Takes no square root of 49.',
  '14': 'That is the square root of 196.',
},
'What is (3 + 2i)(1 − i), where i² = −1?': {
  '3 − 2i': 'Expand: 3 - 3i + 2i - 2i² = 5 - i.',
  '1 + i': 'Expand fully; -2i² adds 2 to the real part.',
  '3 + i': "Forgets that -2i² = +2 and gets the i term's sign wrong.",
},
'What is the least common multiple of 12 and 18?': {
  '6': 'That is the greatest common factor.',
  '72': 'A common multiple, but not the least.',
  '216': 'That is the product, 12 x 18.',
},
'Solve 4(x − 3) = 2x + 6.': {
  '3': 'Check: 4(0) = 0, but 2(3) + 6 = 12.',
  '6': 'Check: 4(3) = 12, but 2(6) + 6 = 18.',
  '12': 'Check: 4(9) = 36, but 2(12) + 6 = 30.',
},
'Solve for x: x/3 + 2 = 7.': {
  '3': 'Check: 3/3 + 2 = 3, not 7.',
  '9': 'Check: 9/3 + 2 = 5, not 7.',
  '27': 'Check: 27/3 + 2 = 11, not 7.',
},
'Solve −3x + 4 < 19.': {
  'x < −5': 'Forgets to flip the inequality when dividing by -3.',
  'x < 5': 'Sign error; -3x < 15 gives x > -5.',
  'x > 5': 'Sign error; the boundary is -5.',
},
'Which values satisfy |x − 2| ≤ 4?': {
  'x ≤ −2 or x ≥ 6': 'That solves |x - 2| ≥ 4.',
  '2 ≤ x ≤ 4': 'Not from the inequality; it is -4 ≤ x - 2 ≤ 4.',
  '−6 ≤ x ≤ 2': 'Shifts the wrong way; add 2 to each part.',
},
'What is the slope of the line through (−1, 3) and (3, 11)?': {
  '1/2': 'Run over rise; slope is rise over run.',
  '4': 'That is the run, 3 - (-1).',
  '8': 'That is the rise, 11 - 3.',
},
'What is the y-intercept of 3x + 2y = 12?': {
  '3': 'That is the x coefficient.',
  '4': 'That is the x-intercept.',
  '12': 'Forgets to divide by 2.',
},
'A line is perpendicular to y = −4x + 1. What is its slope?': {
  '4': 'Not a reciprocal; the product of slopes must be -1.',
  '−4': 'That is the same slope (parallel).',
  '−1/4': 'Takes the reciprocal but not the opposite sign.',
},
'What is the midpoint of (2, −3) and (8, 5)?': {
  '(3, 4)': 'Halves the differences, not the sums.',
  '(10, 2)': 'Adds coordinates but does not halve.',
  '(6, 8)': 'Uses the differences.',
},
'What is the distance between (1, 2) and (7, 10)?': {
  '8': 'That is only the vertical change.',
  '12': '√(36 + 64) = 10.',
  '14': 'Adds the changes 6 + 8 instead of using the Pythagorean theorem.',
},
'If 2x + y = 11 and x − y = 1, what is y?': {
  '2': 'Check: x would be 3, and 2(3) + 2 ≠ 11.',
  '4': 'That is x.',
  '5': 'Check: x would be 6, and 2(6) + 5 ≠ 11.',
},
'A system of two linear equations has lines with the same slope and different y-intercepts. How many solutions does it have?': {
  'One': 'One solution needs different slopes.',
  'Two': "Two lines can't cross exactly twice.",
  'Infinitely many': 'That needs the same line (same intercept too).',
},
'A taxi charges $3 plus $2.25 per mile. How many miles can you ride for $21?': {
  '6': '6 miles costs $16.50.',
  '7': '7 miles costs $18.75.',
  '9': '9 miles costs $23.25.',
},
'Factor x² − 7x + 12.': {
  '(x + 3)(x + 4)': 'Gives x² + 7x + 12.',
  '(x − 2)(x − 6)': 'Gives x² - 8x + 12.',
  '(x − 12)(x + 1)': 'Gives x² - 11x - 12.',
},
'What are the solutions of x² − 16 = 0?': {
  '4 only': 'Misses the negative root.',
  '8 and −8': 'Halves 16 instead of taking the square root.',
  '16 and −16': 'Takes no square root.',
},
'How many real solutions does x² + 2x + 5 = 0 have?': {
  '1': 'One root needs discriminant 0; here 4 - 20 = -16.',
  '2': 'Two roots need a positive discriminant.',
  'Infinitely many': 'A nonzero quadratic has at most 2 roots.',
},
'What is the x-coordinate of the vertex of y = 2x² − 12x + 7?': {
  '−3': 'Sign error; x = -b/2a = 12/4.',
  '6': 'Divides by 2 instead of 2a = 4.',
  '−6': 'Sign error and wrong denominator.',
},
'If f(x) = x² − 3x, what is f(−2)?': {
  '−2': 'Gets the sign of -3(-2) wrong.',
  '2': '(-2)² - 3(-2) = 4 + 6 = 10.',
  '−10': '(-2)² is +4, not -4.',
},
'If f(x) = 2x + 1 and g(x) = x − 4, what is g(f(5))?': {
  '11': 'That is f(5) only.',
  '3': 'That is f(g(5)), the reverse order.',
  '−3': 'g(f(5)) = 11 - 4 = 7.',
},
'The graph of y = f(x − 3) + 2 is the graph of y = f(x) shifted': {
  '3 left and 2 up': 'x - 3 shifts right, not left.',
  '3 right and 2 down': '+2 shifts up, not down.',
  '2 right and 3 up': 'Swaps the two shifts.',
},
'What is the domain of f(x) = √(x − 5)?': {
  'x > 5': 'x = 5 works: √0 = 0.',
  'x ≤ 5': 'Values below 5 make the radicand negative.',
  'All real numbers': 'Negatives under the root are not real.',
},
'What is log₃ 81?': {
  '3': 'That is the base.',
  '9': '9 is the square root of 81.',
  '27': '81 ÷ 3; 3^4 = 81.',
},
'A population of 500 doubles every 3 years. What is it after 9 years?': {
  '1,500': 'Triples instead of doubling three times.',
  '2,000': 'Only two doublings.',
  '4,500': '500 x 9; it is 500 x 2³.',
},
'What is the 10th term of the arithmetic sequence 4, 7, 10, ...?': {
  '28': 'That is the 9th term.',
  '34': 'That is the 11th term.',
  '40': '4 + 9(3) = 31.',
},
'Two angles are supplementary. One measures 65°. What does the other measure?': {
  '25°': 'That is the complement (sum 90°).',
  '125°': '180 - 65 = 115.',
  '295°': 'Subtracts from 360.',
},
'Two angles of a triangle measure 48° and 67°. What is the third?': {
  '55°': '180 - 48 - 67 = 65.',
  '75°': '180 - 115 = 65.',
  '115°': 'That is the sum of the two given angles.',
},
'A right triangle has legs 9 and 12. What is the hypotenuse?': {
  '13': '√(81 + 144) = √225 = 15.',
  '17': '√(81 + 144) = 15.',
  '21': 'Adds the legs.',
},
'In a 45-45-90 triangle, each leg is 6. What is the hypotenuse?': {
  '6': 'That is a leg.',
  '6√3': 'That ratio is for 30-60-90 triangles.',
  '12': 'Doubles the leg; multiply by √2.',
},
'What is the area of a trapezoid with bases 8 and 12 and height 5?': {
  '40': 'Uses only the short base.',
  '60': 'Uses only the long base.',
  '100': 'Forgets the 1/2.',
},
'What is the measure of each interior angle of a regular octagon?': {
  '120°': "That is a hexagon's angle.",
  '140°': "That is a nonagon's angle.",
  '1080°': 'That is the sum of the angles.',
},
'A circle has diameter 10. What is its area?': {
  '10π': 'That is the circumference.',
  '50π': 'Uses r² as 50.',
  '100π': 'Uses the diameter as the radius.',
},
"A sector has a central angle of 90° in a circle of radius 8. What is the sector's area?": {
  '4π': 'That is the arc length (1/4 of 16π).',
  '8π': 'Area is (1/4)(64π) = 16π.',
  '64π': 'That is the whole circle.',
},
'What is the volume of a cylinder with radius 3 and height 10?': {
  '30π': 'Forgets to square the radius.',
  '60π': 'That is the side area 2πrh.',
  '300π': 'V = π(3²)(10) = 90π.',
},
"Two similar triangles have a scale factor of 3. The smaller has area 10. What is the larger's area?": {
  '30': 'Area scales by 3², not 3.',
  '60': 'Area scales by 9, giving 90.',
  '270': 'That is 3³; volume scales by the cube.',
},
'What is the center of the circle (x − 2)² + (y + 5)² = 36?': {
  '(2, 5)': 'Sign on y; (y + 5) means k = -5.',
  '(−2, 5)': 'Both signs flipped.',
  '(−2, −5)': 'Sign on x; (x - 2) means h = 2.',
},
'In a right triangle, sin θ = 3/5. What is tan θ for the acute angle θ?': {
  '4/3': 'That is adjacent over opposite.',
  '4/5': 'That is cosine.',
  '5/3': 'That is hypotenuse over opposite.',
},
'A 20-foot ramp rises at an angle of 12° with the ground. Which expression gives its height?': {
  '20 cos 12°': 'Cosine gives the horizontal distance.',
  '20 tan 12°': 'The 20 is the hypotenuse, not a leg.',
  '20 / sin 12°': 'Divides when it should multiply.',
},
'What is 5π/6 radians in degrees?': {
  '120°': 'That is 2π/3.',
  '135°': 'That is 3π/4.',
  '300°': 'That is 5π/3.',
},
'What is the amplitude of y = 4 cos(3x)?': {
  '3': '3 affects the period, not the height.',
  '12': 'Multiplies the two numbers.',
  '2π/3': 'That is the period.',
},
'The data set is 3, 7, 7, 9, 14. What is the median?': {
  '8': 'That is the mean.',
  '9': 'Not the middle value.',
  '14': 'That is the maximum.',
},
'The mean of 6 numbers is 10. One number, 25, is removed. What is the mean of the remaining numbers?': {
  '5': 'Remaining sum is 60 - 25 = 35, and 35 ÷ 5 = 7.',
  '8': '35 ÷ 5 = 7.',
  '9': '35 ÷ 5 = 7.',
},
'A bag has 4 red and 6 blue marbles. Two are drawn without replacement. What is the probability both are red?': {
  '4/25': 'Assumes replacement (0.4 x 0.4).',
  '1/5': '(4/10)(3/9) = 2/15.',
  '4/45': '(4/10)(3/9) = 12/90 = 2/15.',
},
'How many 3-letter arrangements can be made from 5 different letters if letters are not repeated?': {
  '10': 'Counts groups, not arrangements.',
  '15': '5 x 4 x 3 = 60.',
  '125': 'Allows repeated letters.',
},
"A student's scores are 82, 90 and 88. What must she score on the fourth test to average 87?": {
  '86': 'Gives an 86.5 average.',
  '87': 'Gives an 86.75 average.',
  '90': 'Gives an 87.5 average.',
},
'A car travels 150 miles in 2.5 hours. At the same rate, how far does it travel in 4 hours?': {
  '200 miles': 'The rate is 60 mph; 60 x 4 = 240.',
  '220 miles': '60 x 4 = 240.',
  '260 miles': '60 x 4 = 240.',
},
}
