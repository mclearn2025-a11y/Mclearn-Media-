# Why-not rationales for bankx9.py.
WHY = {
'Vector u = ⟨3, −2⟩ and vector v = ⟨−1, 5⟩. What is u + v?': {
  '⟨4, −7⟩': 'This is u − v: 3 − (−1) = 4 and −2 − 5 = −7.',
  '⟨−3, −10⟩': 'This multiplies matching components instead of adding them.',
  '⟨2, 7⟩': 'This drops the negative sign on −2: 2 + 5 = 7.',
},
'What is the magnitude of the vector ⟨5, −12⟩?': {
  '7': '7 adds the components: 5 + (−12) = −7, then drops the sign. Magnitude uses the Pythagorean theorem.',
  '17': "17 adds the absolute values of the components; that is not the vector's length.",
  '√119': '√119 subtracts the squares (144 − 25) instead of adding them.',
},
'If w = ⟨2, −3⟩, what is −3w?': {
  '⟨−6, −9⟩': 'Only the first component got the sign change: −3 × (−3) is +9, not −9.',
  '⟨6, −9⟩': 'This multiplies by +3 instead of −3.',
  '⟨−1, −6⟩': 'This adds −3 to each component instead of multiplying.',
},
"A boat heads due east at 8 mph while a current pushes it due north at 6 mph. What is the boat's actual speed?": {
  '14 mph': '14 adds the speeds as if both pointed the same way.',
  '2 mph': '2 subtracts the speeds as if they pointed opposite ways.',
  '48 mph': '48 multiplies the speeds; perpendicular vectors combine by the Pythagorean theorem.',
},
'What is the sum of the matrices [[2, −1], [0, 4]] and [[3, 5], [−2, 1]]?': {
  '[[6, −5], [0, 4]]': 'This multiplies matching entries; matrix addition adds them.',
  '[[−1, −6], [2, 3]]': 'This subtracts the second matrix from the first.',
  '[[5, 4], [2, 5]]': 'This drops the negative sign on −2 in the bottom-left entry.',
},
'Matrix A is 2 × 3 and matrix B is 3 × 4. What are the dimensions of the product AB?': {
  '3 × 3': '3 × 3 uses the inner sizes, which only have to match.',
  '4 × 2': "4 × 2 reverses the order; AB has A's rows and B's columns.",
  'The product is not defined.': "The product is defined because A's 3 columns match B's 3 rows.",
},
'What is the product of the matrix [[1, 2], [3, 4]] and the column matrix [[2], [1]]?': {
  'A column with entries 5 and 8': '5 and 8 come from multiplying the columns of the first matrix by the column (1·2 + 3·1, 2·2 + 4·1); use rows.',
  'A column with entries 3 and 7': "3 and 7 just add each row's entries and ignore the column matrix.",
  'A 2 × 2 matrix with entries 2, 2, 6 and 4': 'This multiplies each column of the first matrix by one entry and keeps a 2 × 2 result; a 2 × 2 times a 2 × 1 gives a 2 × 1.',
},
'For x > 0, which expression is equivalent to x^(1/2) · x^(1/3)?': {
  'x^(1/6)': 'x^(1/6) multiplies the exponents; that rule is for a power raised to a power.',
  'x^(2/5)': '2/5 adds numerators and denominators separately, which is not how fractions add.',
  'x^(1/5)': '1/5 adds only the denominators.',
},
'What is the value of 27^(−2/3)?': {
  '−9': 'A negative exponent means a reciprocal, not a negative number.',
  '9': '9 ignores the negative exponent.',
  '−18': '−18 multiplies 27 by −2/3 instead of using it as an exponent.',
},
'What is (3 − 2i)(1 + 4i)? (Use i² = −1.)': {
  '−5 + 10i': 'This treats i² as +1, so it subtracts 8 instead of adding it.',
  '3 − 8i': 'This multiplies only the first terms and the last terms (3 and −8i), skipping the middle terms.',
  '11 + 14i': '14i adds 12i and 2i; the middle terms are 12i and −2i, which make 10i.',
},
'What is the solution set of √(x + 6) = x?': {
  '{−2, 3}': '−2 is extraneous: it came from squaring and fails the original equation.',
  '{−2}': '−2 fails the check (√4 = 2, not −2); 3 is the real solution.',
  '{6}': 'x = 6 gives √12 ≈ 3.46, not 6.',
},
'What value of x satisfies √(2x − 1) + 3 = 8?': {
  '3': '3 solves 2x − 1 = 5: it forgets to square 5.',
  '5': '5 is the value of the radical, not of x.',
  '28': '28 squares each term separately (2x − 1 + 9 = 64); isolate the radical before squaring.',
},
"A town's population is modeled by P(t) = 4,000(1.05)^t, where t is years after 2020. What does 1.05 tell you?": {
  'The population grows by 105% each year.': '105% growth would be a factor of 2.05.',
  'The population grows by 5 people each year.': 'Adding a fixed number of people is linear growth, not a percent factor.',
  'The population grows by 0.5% each year.': '0.5% growth would be a factor of 1.005.',
},
'Which matrix equation represents the system 2x + y = 7 and x − 3y = 0?': {
  '[[2, 1], [1, 3]] [x, y] = [7, 0]': 'The second equation has −3y, so the entry must be −3.',
  '[[2, 1], [1, −3]] [x, y] = [0, 7]': 'The constants are in the wrong order: the first equation equals 7.',
  '[[2, 1], [1, −3]] [7, 0] = [x, y]': 'This swaps the variables and the constants.',
},
'If p(x) = x³ − 4x² + x + 6 and p(2) = 0, which must be a factor of p(x)?': {
  'x + 2': 'x + 2 would be a factor if p(−2) = 0; the zero is +2.',
  'x − 6': '6 is the constant term, not a known zero.',
  'x − 4': '−4 is a coefficient; it does not tell you a factor.',
},
'What are all the solutions of x³ − 9x = 0?': {
  '3 and −3 only': 'Dividing both sides by x loses the solution x = 0.',
  '0 and 9 only': 'x² = 9 gives x = ±3, not 9.',
  '0 and 3 only': 'This forgets the negative square root, −3.',
},
'How many solutions does the system y = x² and y = 2x − 1 have?': {
  'Exactly two': 'The quadratic has a double root, so the graphs touch once.',
  'None': 'x = 1 works, so there is a solution.',
  'Infinitely many': 'A line and a parabola cannot share infinitely many points.',
},
'If 2^(x + 1) = 32, what is x?': {
  '5': '5 is x + 1; subtract 1.',
  '16': '16 divides 32 by 2; the variable is in the exponent.',
  '15': '15 computes 32 ÷ 2 − 1; work with exponents, not the base.',
},
'What is the solution of 3^x = 81?': {
  '27': '27 divides 81 by 3.',
  '3': '3^3 = 27, not 81.',
  '78': '78 subtracts 3 from 81.',
},
'A function is defined by f(x) = 2x + 1 for x < 0 and f(x) = x² for x ≥ 0. What is f(−3) + f(3)?': {
  '2': '2 uses 2x + 1 for both inputs: −5 + 7.',
  '18': '18 uses x² for both inputs: 9 + 9.',
  '16': '16 swaps the rules: (−3)² = 9 and 2(3) + 1 = 7.',
},
'A function g is defined by g(x) = 5 when x ≤ 2 and g(x) = x + 4 when x > 2. What is g(2)?': {
  '6': '6 uses x + 4, but that rule is only for x greater than 2.',
  '2': '2 is the input, not the output.',
  '11': '11 adds both rules; only one rule applies to each input.',
},
'What is the value of log₄ 64?': {
  '16': '16 divides 64 by 4.',
  '60': '60 subtracts 4 from 64.',
  '256': '256 multiplies 64 by 4.',
},
'Which point lies on the graph of y = log₅ x?': {
  '(2, 25)': '(2, 25) is on y = 5^x, the inverse function.',
  '(5, 0)': 'log₅ 5 = 1, so the point at x = 5 is (5, 1).',
  '(0, 1)': 'log₅ x is undefined at x = 0; (0, 1) belongs to y = 5^x.',
},
'What is the domain of f(x) = log(x − 4)?': {
  'x ≥ 4': 'log 0 is undefined, so x = 4 is not allowed.',
  'x > 0': 'x > 0 is the domain of log x, before the shift right 4.',
  'All real numbers': 'Logarithms are not defined for zero or negative inputs.',
},
'The graph of y = f(x) is moved 3 units left and 2 units down. Which equation describes the new graph?': {
  'y = f(x − 3) − 2': 'f(x − 3) shifts right, not left.',
  'y = f(x + 3) + 2': '+ 2 outside shifts up, not down.',
  'y = f(x − 2) + 3': 'This mixes up which number goes inside and the directions of both shifts.',
},
'If f(x) = 3x − 2, what is f⁻¹(10)?': {
  '28': '28 is f(10), not the inverse.',
  '8/3': '8/3 subtracts 2 instead of adding it: (10 − 2)/3.',
  '1/28': 'An inverse function is not a reciprocal.',
},
'A phone plan costs $30 per month for up to 5 GB of data, plus $10 for each additional GB or part of a GB. What does a month with 7.5 GB cost?': {
  '$55': '$55 charges for exactly 2.5 GB; part of a GB is charged as a whole GB.',
  '$105': '$105 charges $10 for all 7.5 GB and still adds the base price.',
  '$50': '$50 counts only 2 extra GB and ignores the part of a third.',
},
'Which describes the end behavior of f(x) = −2x³ + x?': {
  'Down on the left, up on the right': 'That is the end behavior of a positive leading coefficient, such as 2x³.',
  'Down on both ends': 'Both ends point down only for even degree with a negative leading coefficient.',
  'Up on both ends': 'Both ends point up only for even degree with a positive leading coefficient.',
},
'What are the center and radius of the circle x² + 6x + y² − 4y = 12?': {
  'Center (3, −2), radius 5': 'The signs are reversed: (x + 3)² means h = −3, and (y − 2)² means k = 2.',
  'Center (−3, 2), radius √12': '√12 forgets to add the 9 and 4 used to complete the squares.',
  'Center (−3, 2), radius 25': '25 is r², not r.',
},
'Which equation describes a circle with center (4, −1) and radius 3?': {
  '(x + 4)² + (y − 1)² = 9': 'These signs give center (−4, 1).',
  '(x − 4)² + (y + 1)² = 3': 'The right side must be r² = 9, not r.',
  '(x − 4)² − (y + 1)² = 9': 'A minus sign between the squares makes a hyperbola, not a circle.',
},
'The ellipse x²/16 + y²/9 = 1 is centered at the origin. How long is its horizontal axis from end to end?': {
  '4': '4 is the distance from the center to one end, half the axis.',
  '16': '16 is a², not a length.',
  '6': '6 is the vertical axis (2 × 3).',
},
'Which equation has a hyperbola as its graph?': {
  'x²/9 + y²/4 = 1': 'A plus sign between the squared terms makes an ellipse.',
  'y = x²/9 + 4': 'Only x is squared, so this is a parabola.',
  'x² + y² = 9': 'This is a circle of radius 3.',
},
'What is the surface area of a closed rectangular box 5 inches long, 4 inches wide and 3 inches high?': {
  '60 square inches': '60 is the volume (5 × 4 × 3), in cubic inches.',
  '47 square inches': '47 counts only three faces; a closed box has each face twice.',
  '120 square inches': '120 doubles the volume; surface area adds face areas.',
},
'What is the total surface area of a cylinder with radius 3 and height 10, including both ends?': {
  '60π': '60π is the curved side only; add the two circular ends.',
  '90π': '90π is the volume, πr²h.',
  '69π': '69π includes only one end.',
},
'A figure is a 10-by-6 rectangle with a semicircle attached along one 6-unit side. What is the area of the figure?': {
  '60 + 9π': '9π is a full circle; only half is attached.',
  '60 + 18π': '18π uses the diameter 6 as the radius.',
  '60 + 3π': "3π is the semicircle's arc length, a length, not an area.",
},
'Triangles ABC and DEF are similar, with AB = 6 and DE = 9. The area of triangle ABC is 20. What is the area of triangle DEF?': {
  '30': '30 scales the area by 3/2, the length ratio; areas use its square.',
  '23': '23 adds 3 to the area, as if similar figures differed by a constant.',
  '67.5': '67.5 cubes the ratio; that is for volumes.',
},
'Two fair six-sided number cubes are rolled. What is the probability that the sum is 7?': {
  '1/11': 'The 11 possible sums (2 to 12) are not equally likely.',
  '7/36': '7/36 uses the sum itself as the number of ways.',
  '1/36': '1/36 counts only one way to roll a 7.',
},
'A fair coin is flipped 3 times. How many outcomes are in the sample space?': {
  '6': '6 multiplies 2 by 3 instead of using 2 three times.',
  '3': '3 counts the flips, not the outcomes.',
  '9': '9 is 3², the wrong base and exponent.',
},
'A line of best fit for study hours (x) and test score (y) is y = 4.5x + 62. Which is the best interpretation of the slope?': {
  'A student who studies 0 hours scores 4.5 points.': 'The predicted score at 0 hours is the intercept, 62.',
  'Each hour of study causes a score increase of exactly 4.5 points.': 'A line fit to observational data shows association, not cause, and predictions are not exact.',
  'Scores increase by 62 points for each hour of study.': '62 is the intercept, not the rate of change.',
},
'A scatterplot shows a strong negative linear association between car age and resale value. Which statement is supported?': {
  'Age causes every car to lose the same dollar amount each year.': 'Association does not prove cause, and points vary around the line.',
  'Every older car is worth less than every newer car.': 'A trend allows exceptions; not every pair of cars follows it.',
  'The correlation coefficient is close to +1.': 'Negative association means r is near −1, not +1.',
},
'A school wants to estimate how many of its 1,200 students would ride a new late bus. Which method gives the most reliable estimate?': {
  'Survey students who stay after school on one day.': 'Students already staying late are more likely to want the bus: a biased convenience sample.',
  'Post an online poll and count everyone who answers.': 'A voluntary-response poll over-represents students with strong opinions.',
  'Ask the 30 students in the debate club.': 'One club is not representative of the whole school.',
},
'Researchers randomly assign 200 volunteers to take either a new vitamin or a placebo, then compare cold rates. What kind of study is this, and what can it show?': {
  'An observational study; it can show only an association.': 'Assigning treatments makes this an experiment, not an observational study.',
  'A survey; it can show cause and effect for everyone.': 'No one is just being asked questions; treatments are assigned.',
  'An experiment; its results apply to every adult in the country.': 'Volunteers are not a random sample of all adults, so the results may not generalize that far.',
},
"A student uses the line y = 2.1x + 15 to predict y when x = 40. The data's x-values range from 2 to 12. What is the main concern?": {
  'The slope is too small to use.': 'Any slope can be used; size is not the problem.',
  'The y-intercept must be 0 for a prediction.': 'Lines of best fit do not need a zero intercept.',
  'A line of best fit can never be used for predictions.': 'Predictions inside the data range (interpolation) are reasonable.',
},
'A residual is the actual value minus the predicted value. A data point is (6, 50), and the line of best fit predicts 44 at x = 6. What is the residual?': {
  '−6': '−6 subtracts in the wrong order (predicted − actual).',
  '94': '94 adds the values.',
  '0.88': '0.88 divides predicted by actual; a residual is a difference.',
},
'A rectangular tank 4 feet by 3 feet by 2 feet is full of water. One cubic foot holds about 7.5 gallons. About how many gallons does the tank hold?': {
  '24': '24 is the volume in cubic feet; convert to gallons.',
  '67.5': '67.5 adds the dimensions (4 + 3 + 2 = 9) before multiplying by 7.5.',
  '3.2': '3.2 divides 24 by 7.5 instead of multiplying.',
},
'A store marks up a jacket 40% from its $50 cost, then puts it on sale at 25% off. What is the sale price?': {
  '$57.50': '$57.50 combines the percents first (40% − 25% = 15%); successive percents multiply.',
  '$17.50': '$17.50 is the discount, not the sale price.',
  '$70.00': '$70.00 is the price before the sale.',
},
'A car travels 150 miles on 6 gallons of gas. At that rate, how many gallons does it need for 425 miles?': {
  '25': '25 is miles per gallon, not the gallons needed.',
  '70.8': '70.8 divides 425 by 6 gallons instead of by the mileage rate.',
  '10,625': '10,625 multiplies 425 by 25; divide miles by miles per gallon.',
},
'For the data set 3, 8, 8, 10, 15, 22, how much greater is the mean than the median?': {
  '9': '9 is the median itself, not the difference.',
  '11': '11 is the mean itself, not the difference.',
  '0': 'The large value 22 pulls the mean above the median, so they are not equal.',
},
}
