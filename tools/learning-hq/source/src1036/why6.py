# Why-not rationales generated from bank6.py.
WHY = {
'What is 5/6 − 1/4?': {
  '2/3': 'Use 12ths: 10/12 - 3/12 = 7/12.',
  '1/2': '10/12 - 3/12 = 7/12, not 6/12.',
  '3/10': 'Do not subtract across; use a common denominator.',
},
'What is 1.2 × 0.15?': {
  '0.018': 'The decimal point is one place off.',
  '1.8': 'The decimal point is one place off.',
  '0.0018': 'The decimal point is two places off.',
},
'A car travels 210 miles in 3.5 hours. What is its average speed?': {
  '55 mph': '210 ÷ 3.5 = 60.',
  '65 mph': '210 ÷ 3.5 = 60.',
  '70 mph': '210 ÷ 3.5 = 60.',
},
'What is 18 as a percent of 72?': {
  '18%': 'Uses the part as the percent.',
  '36%': '18 ÷ 72 = 0.25.',
  '40%': '18 ÷ 72 = 0.25.',
},
'A jacket costs $80 and is on sale for 15% off. What is the sale price?': {
  '$65': '15% of $80 is $12, so $68.',
  '$70': 'Takes off only $10.',
  '$72': 'That is 10% off.',
},
'A population of 2,000 grows 5% per year. What is it after 2 years?': {
  '2,200': 'Adds 5% of 2,000 twice; growth compounds.',
  '2,100': 'That is one year only.',
  '2,250': '2,000 x 1.05² = 2,205.',
},
'The ratio of boys to girls in a class is 3:4. If there are 28 students, how many are girls?': {
  '12': 'That is the number of boys.',
  '14': 'Splits evenly; the ratio is 3:4.',
  '21': 'That is 3/4 of 28.',
},
'What is the greatest common factor of 48 and 72?': {
  '12': 'A common factor, but not the greatest.',
  '36': '36 does not divide 48.',
  '8': 'A common factor, but not the greatest.',
},
'Evaluate 2³ · 2⁻⁵.': {
  '1/8': '2^(3-5) = 2^-2 = 1/4.',
  '4': 'Flips the sign of the exponent.',
  '−4': 'A negative exponent gives a fraction, not a negative number.',
},
'What is (2x²y)³?': {
  '6x⁶y³': 'Multiplies 2 by 3; the 2 must be cubed.',
  '8x⁵y³': 'Adds exponents 2 + 3; raise a power to a power by multiplying.',
  '2x⁶y³': 'Forgets to cube the 2.',
},
'Simplify (12x⁵)/(4x²).': {
  '8x³': 'Subtracts 12 - 4; divide the coefficients.',
  '3x⁷': 'Adds exponents; subtract when dividing.',
  '3x^2.5': 'Divides exponents; subtract them.',
},
'What is √50 + √18?': {
  '√68': 'You cannot add radicands.',
  '5√2 + 3': '√18 = 3√2, not 3.',
  '15√2': 'Multiplies 5 and 3; add like radicals.',
},
'What is |−7| − |3 − 10|?': {
  '14': 'Adds instead of subtracting.',
  '−14': '7 - 7 = 0.',
  '4': '|3 - 10| = 7, not 3.',
},
'Solve 3x − 7 = 2x + 5.': {
  '−12': 'Check: 3(-12) - 7 = -43, but 2(-12) + 5 = -19.',
  '2': 'Check: -1 vs 9.',
  '−2': 'Check: -13 vs 1.',
},
'Solve 2(x + 4) = 5x − 1.': {
  '−3': 'Check: 2(1) = 2, but 5(-3) - 1 = -16.',
  '7/3': 'Check: 2(7/3 + 4) = 38/3, but 5(7/3) - 1 = 32/3.',
  '1': 'Check: 2(5) = 10, but 5(1) - 1 = 4.',
},
'Solve for y: 4x + 2y = 10.': {
  'y = 10 − 4x': 'Forgets to divide by 2.',
  'y = 2x − 5': 'Signs reversed.',
  'y = 5 + 2x': 'Sign error on 2x.',
},
'If 3/x = 12/20, what is x?': {
  '4': '3/4 ≠ 12/20.',
  '6': '3/6 ≠ 12/20.',
  '8': '3/8 ≠ 12/20.',
},
'Solve 5 − 2x ≥ 11.': {
  'x ≥ −3': 'Forgets to flip the sign when dividing by -2.',
  'x ≥ 3': 'Sign error.',
  'x ≤ 3': 'Sign error.',
},
'Solve |x − 4| = 9.': {
  'x = 13 only': 'Misses the case x - 4 = -9.',
  'x = −13 or x = 5': 'Signs reversed.',
  'x = 5 only': 'Misses x = 13, and 5 does not work.',
},
'Solve the system: x + y = 10 and x − y = 4.': {
  '(6, 4)': '6 - 4 = 2, not 4.',
  '(3, 7)': '3 - 7 = -4, not 4.',
  '(8, 2)': '8 - 2 = 6, not 4.',
},
'Solve the system: 2x + y = 7 and x − y = 2.': {
  '(1, 5)': '1 - 5 = -4, not 2.',
  '(2, 3)': '2 - 3 = -1, not 2.',
  '(4, −1)': '4 - (-1) = 5, not 2.',
},
'Factor x² − 9x + 20.': {
  '(x + 4)(x + 5)': 'Gives +9x.',
  '(x − 2)(x − 10)': 'Gives -12x.',
  '(x − 4)(x + 5)': 'Gives x² + x - 20.',
},
'Factor 4x² − 25.': {
  '(2x − 5)²': 'Gives 4x² - 20x + 25.',
  '(4x − 5)(x + 5)': 'Gives 4x² + 15x - 25.',
  '(2x + 5)²': 'Gives 4x² + 20x + 25.',
},
'What are the solutions of x² − 2x − 15 = 0?': {
  'x = −5 or x = 3': 'Signs reversed.',
  'x = 15 or x = −1': 'Those solve x² - 14x - 15 = 0.',
  'x = 3 or x = 5': 'Their product is +15, not -15.',
},
'What are the solutions of 2x² + 3x − 2 = 0?': {
  'x = −1/2 or x = 2': 'Signs reversed.',
  'x = 2 or x = −2': 'x = 2 gives 8 + 6 - 2 = 12.',
  'x = 1 or x = −2': 'x = 1 gives 2 + 3 - 2 = 3.',
},
'How many real solutions does x² + 4x + 5 = 0 have?': {
  '1': 'One root needs discriminant 0; here 16 - 20 = -4.',
  '2': 'Two roots need a positive discriminant.',
  'Infinitely many': 'A quadratic has at most 2 roots.',
},
'What is the vertex of y = (x − 3)² + 2?': {
  '(−3, 2)': '(x - 3) means h = 3, not -3.',
  '(3, −2)': 'The +2 means k = 2.',
  '(2, 3)': 'Coordinates swapped.',
},
'What is the vertex of y = x² − 6x + 1?': {
  '(−3, 28)': 'Wrong sign for h.',
  '(3, 1)': 'That is the y-intercept.',
  '(6, 1)': '(6, 1) is on the curve but is not the vertex.',
},
'If f(x) = 3x² − 2x, what is f(−2)?': {
  '8': 'Sign error on -2(-2).',
  '−16': '3(4) + 4 = 16.',
  '10': '3(4) + 4 = 16.',
},
'If f(x) = 2x + 1 and g(x) = x², what is f(g(3))?': {
  '49': 'That is g(f(3)).',
  '13': 'g(3) = 9, so f(9) = 19.',
  '10': 'g(3) = 9, so f(9) = 19.',
},
'If f(x) = 2x + 1 and g(x) = x², what is g(f(3))?': {
  '19': 'That is f(g(3)).',
  '13': 'f(3) = 7, so g(7) = 49.',
  '36': 'f(3) = 7, not 6.',
},
'What is the inverse of f(x) = 3x − 6?': {
  'f⁻¹(x) = 3x + 6': 'Does not undo the steps.',
  'f⁻¹(x) = (x − 6)/3': 'Sign error.',
  'f⁻¹(x) = x/3 − 6': 'Order of steps reversed.',
},
'What is the slope of the line through (2, 5) and (6, −3)?': {
  '2': 'Sign error; y falls from 5 to -3.',
  '1/2': 'Run over rise.',
  '−1/2': 'Reciprocal of the slope.',
},
'What is the y-intercept of 3x − 4y = 12?': {
  '3': 'Sign error.',
  '4': 'That is the x-intercept.',
  '−4': 'That is the y coefficient.',
},
'Which line is perpendicular to y = 2x + 3?': {
  'y = 2x − 1': 'Same slope, so parallel.',
  'y = ½x + 3': 'Reciprocal, but not opposite in sign.',
  'y = −2x + 3': 'Opposite in sign, but not reciprocal.',
},
'What is the distance between (−2, 3) and (4, 11)?': {
  '8': 'That is only the vertical change.',
  '14': 'Adds the changes.',
  '√28': '√(36 + 64) = 10.',
},
'What is the midpoint of (−4, 6) and (8, −2)?': {
  '(4, 4)': 'Sums not halved.',
  '(2, 4)': 'The y-sum is not halved.',
  '(6, −4)': 'That is half of each difference.',
},
'What is the equation of a circle with center (2, −3) and radius 4?': {
  '(x + 2)² + (y − 3)² = 16': 'Signs flipped.',
  '(x − 2)² + (y + 3)² = 4': 'The radius must be squared.',
  '(x − 2)² + (y − 3)² = 16': 'y sign wrong; (y + 3) means k = -3.',
},
'A rectangle is 12 by 5. What is the length of its diagonal?': {
  '17': 'Adds the sides.',
  '√119': 'Subtracts the squares.',
  '60': 'That is the area.',
},
'What is the area of a triangle with base 10 and height 7?': {
  '70': 'Forgets the 1/2.',
  '17': 'Adds base and height.',
  '140': 'Multiplies by 2.',
},
'A circle has circumference 18π. What is its area?': {
  '36π': 'r = 9, so area is 81π.',
  '18π': 'That is the circumference.',
  '324π': 'Uses the diameter as the radius.',
},
'What is the volume of a cylinder with radius 3 and height 5?': {
  '30π': 'That is the side area 2πrh.',
  '15π': 'Forgets to square the radius.',
  '75π': 'Swaps radius and height.',
},
'What is the volume of a cube with surface area 54?': {
  '9': "That is one face's area.",
  '54': 'That is the surface area.',
  '81': 'Side is 3, so volume is 27.',
},
'The interior angles of a hexagon sum to': {
  '540°': 'That is a pentagon.',
  '1080°': 'That is an octagon.',
  '360°': 'That is a quadrilateral.',
},
'Two angles are supplementary. One is 4 times the other. What is the smaller angle?': {
  '45°': 'Uses 90° instead of 180°.',
  '18°': 'x + 4x = 180 gives x = 36.',
  '30°': 'x + 4x = 180 gives x = 36.',
},
'In a right triangle, the legs are 8 and 15. What is the hypotenuse?': {
  '23': 'Adds the legs.',
  '√161': 'Subtracts the squares.',
  '13': '√(64 + 225) = 17.',
},
'In a 30-60-90 triangle, the shortest side is 5. What is the hypotenuse?': {
  '5√3': 'That is the longer leg.',
  '5√2': 'That ratio is for 45-45-90 triangles.',
  '15': 'The hypotenuse is twice the short side.',
},
'In a 45-45-90 triangle with legs of 6, the hypotenuse is': {
  '12': 'Doubles the leg.',
  '6√3': 'That ratio is for 30-60-90 triangles.',
  '3√2': 'Halves instead of multiplying.',
},
'In right triangle ABC with right angle C, if sin A = 3/5, what is cos A?': {
  '3/4': 'That is tangent.',
  '5/3': 'That is cosecant.',
  '5/4': 'That is secant.',
},
'In a right triangle, tan θ = 5/12. What is sin θ?': {
  '12/13': 'That is cosine.',
  '5/12': 'That is tangent.',
  '13/5': 'That is cosecant.',
},
'Convert 150° to radians.': {
  '3π/4': 'That is 135°.',
  '2π/3': 'That is 120°.',
  '5π/3': 'That is 300°.',
},
'What is the period of y = sin(2x)?': {
  '2π': 'That is the period of sin x.',
  '4π': 'Multiplies by 2 instead of dividing.',
  'π/2': '2π ÷ 2 = π.',
},
'What is the amplitude of y = −3cos x + 1?': {
  '−3': 'Amplitude is always positive.',
  '1': 'That is the vertical shift.',
  '4': 'Adds the shift.',
},
'What is the mean of 4, 8, 10, 12, 16?': {
  '9': 'Sum 50 ÷ 5 = 10.',
  '11': 'Sum 50 ÷ 5 = 10.',
  '12': '50 ÷ 5 = 10.',
},
'What is the median of 3, 9, 2, 7, 5, 11?': {
  '5': 'One middle value only; average 5 and 7.',
  '7': 'One middle value only.',
  '6.5': 'The middle two are 5 and 7, which average to 6.',
},
'The mean of five numbers is 20. Four of them are 15, 18, 22 and 25. What is the fifth?': {
  '18': 'The total must be 100; 100 - 80 = 20.',
  '22': '100 - 80 = 20.',
  '25': '100 - 80 = 20.',
},
'A bag has 4 red, 6 blue and 10 green marbles. What is the probability of drawing a blue marble?': {
  '1/5': 'That is red (4/20).',
  '1/2': 'That is green (10/20).',
  '3/5': 'Blue is 6 of 20.',
},
'Two fair coins are flipped. What is the probability of getting exactly one head?': {
  '1/4': 'Counts only one order (HT or TH).',
  '3/4': "That is 'at least one head'.",
  '1/3': 'The outcomes HH, HT, TH, TT are equally likely; there are four, not three.',
},
'Two dice are rolled. What is the probability that the sum is 7?': {
  '1/12': 'There are 6 ways out of 36.',
  '7/36': '6/36, not 7/36.',
  '1/36': 'Counts only one way.',
},
'How many ways can 5 books be arranged on a shelf?': {
  '25': 'That is 5².',
  '60': 'That is 5 x 4 x 3.',
  '720': 'That is 6!.',
},
'How many different 2-person committees can be chosen from 6 people?': {
  '30': 'Counts order (6 x 5); a committee is unordered.',
  '12': 'Not the count of pairs.',
  '36': 'That is 6².',
},
'A menu has 3 appetizers, 4 entrées and 2 desserts. How many 3-course meals with one of each are possible?': {
  '9': 'Adds the choices.',
  '12': 'Leaves out desserts.',
  '48': '3 x 4 x 2 = 24.',
},
'What is the 10th term of the arithmetic sequence 3, 7, 11, …?': {
  '43': 'That is the 11th term.',
  '40': '10 x 4 is not the rule.',
  '35': 'That is the 9th term.',
},
'What is the 6th term of the geometric sequence 2, 6, 18, …?': {
  '162': 'That is the 5th term.',
  '1458': 'That is the 7th term.',
  '243': 'Forgets the starting 2.',
},
'What is log₂ 32?': {
  '4': '2^4 = 16.',
  '16': '32 ÷ 2.',
  '6': '2^6 = 64.',
},
'Solve 3^(x + 1) = 81.': {
  '4': 'That is x + 1.',
  '2': '3^3 = 27, not 81.',
  '27': '81 ÷ 3.',
},
'Matrix A = [[1, 2], [3, 4]]. What is its determinant?': {
  '2': 'Sign reversed.',
  '10': 'Adds products.',
  '−10': 'ad - bc = 4 - 6 = -2.',
},
'What is i⁴, where i² = −1?': {
  '−1': 'That is i².',
  'i': 'That is i^5.',
  '−i': 'That is i³.',
},
'If y varies directly with x and y = 12 when x = 4, what is y when x = 10?': {
  '40': 'Multiplies by 4.',
  '22': 'Adds 10.',
  '3': 'That is the constant k.',
},
'If y varies inversely with x and y = 6 when x = 4, what is y when x = 8?': {
  '12': 'Treats it as direct variation.',
  '2': 'xy = 24, so y = 3.',
  '48': 'Multiplies.',
},
'A line has slope 3 and passes through (1, 2). Which is its equation?': {
  'y = 3x + 2': "Uses the point's y-value as the intercept; at x = 1 this gives 5.",
  'y = 3x + 1': 'At x = 1 this gives 4, not 2.',
  'y = 3x − 2': 'At x = 1 this gives 1, not 2.',
},
'Table: Mass of salt added (g) 0, 5, 10, 15; boiling point of water (°C) 100.0, 100.4, 100.9, 101.3. As salt mass increases, boiling point': {
  'Decreases': 'Each value is higher than the last.',
  'Stays the same': 'The values change.',
  'Varies randomly': 'The values rise steadily.',
},
'Table: Mass of salt added (g) 0, 5, 10, 15; boiling point (°C) 100.0, 100.4, 100.9, 101.3. At 20 g, the boiling point would most likely be about': {
  '100.5 °C': 'That is about the 5 g value.',
  '101.0 °C': 'That fits about 10-11 g.',
  '103.0 °C': 'Too high; the rise is about 0.4 °C per 5 g.',
},
'Table: Plant height (cm) after 4 weeks under red light 12, blue light 18, green light 8, white light 20. Which light produced the shortest plants?': {
  'Red': 'Red gave 12 cm.',
  'Blue': 'Blue gave 18 cm.',
  'White': 'White gave the tallest plants.',
},
'Table: Plant height (cm) after 4 weeks under red 12, blue 18, green 8, white 20. A student hypothesizes that plants grow least in light they reflect. The data': {
  'Contradict it': 'Green gave the least growth, which fits the idea.',
  'Are unrelated': 'Plants reflect green, and green gave the least growth.',
  'Show white light reflects most': 'The table gives no reflection data.',
},
'Experiment: Students drop a ball from 1 m, 2 m and 3 m and record bounce height. The control variable that must stay constant is': {
  'Drop height': 'Height is the independent variable.',
  'Bounce height': 'Bounce height is the dependent variable.',
  'Number of trials only': 'The ball type must stay the same.',
},
'Experiment: A researcher tests fertilizer amounts (0, 5, 10 g) on bean plants. The group with 0 g is the': {
  'Dependent variable': 'The dependent variable is growth.',
  'Hypothesis': 'The hypothesis is a prediction.',
  'Independent variable': 'The amounts are the independent variable.',
},
'In a study, the independent variable is plotted on which axis?': {
  'y-axis': 'The dependent variable goes on the y-axis.',
  'Both': 'Each axis has one role.',
  'Neither': 'The independent variable is on the x-axis.',
},
'Graph description: Population of rabbits rises, then foxes rise shortly after; when rabbits fall, foxes fall. The pattern suggests': {
  'Competition for the same food': "Competitors don't rise in sequence like this.",
  'Mutualism': 'Mutualism benefits both, without a lag.',
  'No relationship': 'The pattern is clearly linked.',
},
'Table: Time (s) 0, 1, 2, 3; distance (m) 0, 5, 20, 45. The object is': {
  'Moving at constant speed': 'Distance per second grows.',
  'Stationary': 'It moves.',
  'Slowing down': 'Each second covers more distance.',
},
'Table: Time (s) 0, 1, 2, 3; distance (m) 0, 5, 20, 45. If the pattern continues, distance at 4 s is': {
  '60 m': 'Adds a fixed 15 m; the gaps keep growing.',
  '65 m': 'Adds 20 m; the gaps are 5, 15, 25, so the next is 35.',
  '100 m': 'Distance is 5t², which is 80 m.',
},
'Table: Voltage (V) 2, 4, 6, 8; current (A) 0.5, 1.0, 1.5, 2.0. The resistance (V/I) is': {
  '2 Ω': 'V/I = 2/0.5 = 4.',
  '0.25 Ω': 'That is I/V.',
  '8 Ω': 'V/I = 4 for every row.',
},
'Table: Voltage (V) 2, 4, 6, 8; current (A) 0.5, 1.0, 1.5, 2.0. Current and voltage are': {
  'Inversely proportional': 'They rise together.',
  'Unrelated': 'They rise together, at a constant ratio.',
  'Exponentially related': 'The ratio is constant.',
},
'Study 1 shows enzyme activity peaks at pH 7. Study 2, using a different enzyme, shows a peak at pH 2. These results suggest': {
  'All enzymes work best at pH 7': 'One enzyme peaks at pH 2.',
  "pH doesn't affect enzymes": 'pH clearly matters.',
  'Study 2 is wrong': 'Different enzymes can differ.',
},
'Scientist A says dinosaurs went extinct mainly because of an asteroid impact. Scientist B says massive volcanic eruptions were the main cause. Both scientists would likely agree that': {
  'Dinosaurs are still alive': 'Both say they died out.',
  'Asteroids never hit Earth': 'Scientist A cites one.',
  'Volcanoes are harmless': 'Scientist B blames them.',
},
"Scientist A: the universe's expansion is slowing. Scientist B: it is accelerating. Evidence that distant supernovae are dimmer than expected would support": {
  'Scientist A': 'Dimmer means farther than expected, so faster expansion.',
  'Both': 'The findings fit only Scientist B.',
  'Neither': 'The evidence fits Scientist B.',
},
"A student measures the same sample's mass five times: 10.2, 10.1, 10.2, 10.3, 10.2 g. The best estimate of mass is": {
  '10.1 g': 'An outlier-like low reading.',
  '10.3 g': 'The single highest reading.',
  '51.0 g': 'That is the sum, not an estimate.',
},
'Table: Altitude (km) 0, 2, 4, 6; air pressure (kPa) 101, 80, 62, 47. As altitude increases, pressure': {
  'Increases': 'Pressure falls.',
  'Stays constant': 'Values change.',
  'Rises then falls': 'It only falls.',
},
'Table: Altitude (km) 0, 2, 4, 6; air pressure (kPa) 101, 80, 62, 47. At 3 km, pressure is most likely about': {
  '55 kPa': 'That fits about 5 km.',
  '85 kPa': 'That fits about 1.5 km.',
  '90 kPa': 'That fits about 1 km.',
},
'Table: Concentration of reactant (M) 0.1, 0.2, 0.4; reaction rate (M/s) 0.01, 0.04, 0.16. Doubling concentration': {
  'Doubles the rate': 'From 0.1 to 0.2 M, the rate goes from 0.01 to 0.04.',
  'Halves the rate': 'The rate rises.',
  'Has no effect': 'The rate changes.',
},
'An experiment finds that seeds germinate faster at 25 °C than at 15 °C or 35 °C. A conclusion is that': {
  'Higher temperature is always better': '35 °C was slower.',
  'Temperature has no effect': 'Rates differed.',
  "Seeds don't germinate at 35 °C": 'The data show slower, not zero, germination.',
},
"Which change would most improve the reliability of a study's results?": {
  'Using one trial': 'One trial is unreliable.',
  'Changing several variables at once': 'That confounds the results.',
  'Removing the control group': 'Controls are needed.',
},
'A hypothesis must be': {
  'Proven': 'Hypotheses are tested, not already proven.',
  'Always correct': 'They can be wrong.',
  'Unrelated to data': 'They must be testable with data.',
},
'Graph description: A line of best fit for plant growth versus water shows growth rising up to 40 mL per day, then falling. A gardener wanting maximum growth should give about': {
  '0 mL': 'Growth is lowest at zero water.',
  '80 mL': 'Growth falls past 40 mL.',
  'As much as possible': 'Too much reduces growth.',
},
'Table: Depth in lake (m) 0, 5, 10, 15; dissolved oxygen (mg/L) 9, 8, 5, 2. Which organisms are most likely found at 15 m?': {
  'Those needing high oxygen': 'Oxygen is lowest there.',
  'Only plants': 'Plants need light; that is not the issue here.',
  'No organisms ever': '2 mg/L can support some life.',
},
'Table: Trial 1, 2, 3 for a pendulum of length 1 m: period 2.01 s, 2.00 s, 1.99 s. Variation among trials is most likely due to': {
  'Changes in gravity': 'Gravity does not change between trials.',
  'The pendulum changing length': 'The length is fixed.',
  'A different pendulum': 'The same pendulum is used.',
},
'Pendulum data: length 0.25 m → period 1.0 s; 1.0 m → 2.0 s. Quadrupling length': {
  'Quadruples the period': 'The period goes as the square root of length.',
  'Halves the period': 'The period rises.',
  'Has no effect': 'The period changes.',
},
'Pendulum data: length 0.25 m → 1.0 s, 1.0 m → 2.0 s. The period for 2.25 m would be about': {
  '4.5 s': 'Assumes period grows with length directly.',
  '2.5 s': 'Period is 2√L here: 2 x 1.5 = 3.0.',
  '9.0 s': 'Squares instead of taking the root.',
},
'A student tests whether a heavier pendulum bob changes the period. Which result would show mass has no effect?': {
  'Longer period for heavier mass': 'That shows an effect.',
  'Shorter period for heavier mass': 'That shows an effect.',
  'No pendulum swing': 'That tests nothing.',
},
'Table: Species A survives in salinity 0 to 10 ppt; Species B 5 to 35 ppt. At 8 ppt,': {
  'Only A survives': 'B also survives at 8.',
  'Only B survives': 'A also survives at 8.',
  'Neither survives': 'Both ranges include 8.',
},
'Table: Species A survives at 0 to 10 ppt; Species B 5 to 35 ppt. Seawater is about 35 ppt. Which species is likely marine?': {
  'Species A': "A's limit is 10 ppt.",
  'Both': 'A cannot handle 35 ppt.',
  'Neither': 'Only B tolerates 35 ppt.',
},
'Study: Mice given a new drug ran 20% longer on wheels than untreated mice. Which additional control would strengthen the conclusion?': {
  'Using fewer mice': 'Fewer mice weakens it.',
  'Letting mice choose the drug': 'Choice adds bias.',
  'Testing only one mouse': 'One mouse is too few.',
},
'Graph description: CO₂ concentration at a station rises each year with a seasonal up-and-down pattern. The seasonal pattern is most likely due to': {
  'Volcanic eruptions every year': 'Eruptions are not yearly or seasonal.',
  'Ocean tides': 'Tides are daily, not seasonal.',
  'Measurement errors': 'The pattern is regular.',
},
'Table: Distance from light bulb (cm) 10, 20, 40; light intensity (units) 400, 100, 25. Intensity follows': {
  'A direct relationship': 'Intensity falls as distance rises.',
  'A linear decrease': 'The drops are not equal.',
  'No pattern': 'Doubling distance always quarters intensity.',
},
'Table: Distance (cm) 10, 20, 40; intensity 400, 100, 25. Intensity at 80 cm would be about': {
  '12.5': 'Halves instead of quartering.',
  '20': 'Doubling distance divides by 4: 25 ÷ 4.',
  '0': 'It falls but does not reach zero.',
},
'Experiment 1 uses distilled water; Experiment 2 uses tap water. Results differ. The variable that changed is': {
  'Temperature': 'Not mentioned.',
  'Container size': 'Not mentioned.',
  'Time': 'Not mentioned.',
},
'Which of the following is a qualitative observation?': {
  "The solution's mass is 25 g": 'Quantitative (a number).',
  'The temperature rose 5 °C': 'Quantitative.',
  'The volume is 50 mL': 'Quantitative.',
},
'Table: Rock layer A is above B, which is above C. According to the principle of superposition, the oldest layer is': {
  'A': 'Top layers are youngest.',
  'B': 'B is in the middle.',
  'All the same age': 'Layers form over time.',
},
'Graph description: Solubility of gas in water decreases as temperature increases. A warm lake will most likely have': {
  'More dissolved oxygen': 'Gas solubility falls with heat.',
  'The same oxygen': 'Warm water holds less.',
  'No oxygen': 'Some oxygen remains.',
},
'Two students measure the boiling point of water at sea level: 100.1 °C and 99.8 °C. Accepted value is 100.0 °C. Which is more accurate?': {
  '99.8 °C': 'It is 0.2 off; 100.1 is only 0.1 off.',
  'Both equally': '100.1 is closer.',
  'Neither': '100.1 is close to 100.0.',
},
'Table: Bacteria colonies count after 0, 1, 2, 3 hours: 100, 200, 400, 800. The growth is': {
  'Linear': 'Linear would add a fixed amount.',
  'Decreasing': 'It grows.',
  'Constant': 'It changes.',
},
'Table: Bacteria doubling every hour from 100. After 5 hours, the count would be': {
  '1,600': 'That is 4 hours.',
  '500': 'Adds instead of doubling.',
  '6,400': 'That is 6 hours.',
},
'Study: Students compare heart rates before and after exercise. The dependent variable is': {
  'Exercise': 'That is the independent variable.',
  'Time of day': 'Not measured.',
  'Student age': 'Not measured.',
},
'In a study of fertilizer and crop yield, a confounding variable could be': {
  'Fertilizer amount': 'That is the independent variable.',
  'Crop yield': 'That is the dependent variable.',
  'The hypothesis': 'A hypothesis is not a variable.',
},
'Table: Car mass (kg) 1,000, 1,500, 2,000; stopping distance (m) at same speed 40, 60, 80. Stopping distance is': {
  'Inversely related to mass': 'Distance rises with mass.',
  'Unrelated to mass': 'Distance changes with mass.',
  'Exponential in mass': 'It rises by equal steps.',
},
"Model 1: the Moon formed from debris after a large impact with Earth. Model 2: the Moon was captured by Earth's gravity. Evidence that Moon rocks are chemically very similar to Earth's mantle supports": {
  'Model 2': 'Capture would not explain chemical similarity.',
  'Both equally': 'It favors Model 1.',
  'Neither': 'It supports Model 1.',
},
"A student says, 'Plants need sunlight to grow.' To test this, the best experiment is": {
  'Grow one plant in sunlight': 'No comparison group.',
  'Ask a gardener': 'An opinion is not a test.',
  'Grow plants in different soils': 'Soil is a different variable.',
},
'Table: pH of solutions: lemon juice 2, water 7, baking soda solution 9. Which is basic?': {
  'Lemon juice': 'pH 2 is acidic.',
  'Water': 'pH 7 is neutral.',
  'None': 'Baking soda solution is basic.',
},
'Which pH change represents a tenfold increase in hydrogen ion concentration?': {
  'From 4 to 5': 'pH rising means less H+.',
  'From 5 to 6': 'pH rising means less H+.',
  'From 5 to 15': 'pH rising means less H+, and 15 is off the usual scale.',
},
'Graph description: Two lines show average temperature in City X and City Y over a year. X varies 0 to 30 °C; Y varies 18 to 24 °C. City Y is most likely': {
  'In a continental interior': 'Interiors have big swings.',
  'At the North Pole': 'Poles are cold.',
  'In a desert with large swings': 'Deserts swing widely.',
},
'Experiment: A sealed flask with a balloon on top is heated, and the balloon inflates. This shows that gas': {
  'Contracts when heated': 'It inflates.',
  'Is unaffected by heat': 'It responds.',
  'Turns to liquid': 'It stays a gas.',
},
'Table: Temperature (K) 200, 300, 400; gas volume (L) at constant pressure 2.0, 3.0, 4.0. Volume is': {
  'Inversely proportional': 'Volume rises with temperature.',
  'Constant': 'Volume changes.',
  'Unrelated': 'They are proportional.',
},
'Table: Pressure (atm) 1, 2, 4; volume (L) at constant temperature 12, 6, 3. This illustrates': {
  "Charles's law": "Charles's law is volume and temperature.",
  'Direct proportion': 'Volume falls as pressure rises.',
  'No relationship': 'They are inversely related.',
},
'A student wants to know if music affects test scores. She plays music for one class and not for another. A flaw is': {
  'Music is loud': 'Volume is not the flaw.',
  'There are two groups': 'Two groups are needed.',
  'Scores are numbers': 'Numbers are fine.',
},
'Random assignment of participants to groups helps': {
  'Guarantee positive results': 'It cannot ensure results.',
  'Eliminate all errors': 'Some error remains.',
  'Increase sample size': 'Sample size is separate.',
},
'Table: Trials with catalyst: reaction time 30 s; without catalyst: 90 s. The catalyst': {
  'Slows the reaction': '30 s is faster than 90 s.',
  'Has no effect': 'Times differ.',
  'Is used up': 'Catalysts are not used up.',
},
'Graph description: Enzyme activity increases with temperature to 37 °C, then drops sharply. The drop is most likely due to': {
  'More substrate': 'Substrate is not changed.',
  'Lower pressure': 'Pressure is not involved.',
  'Increased pH': 'pH is not changed.',
},
'Data: Earthquake P-waves travel about 6 km/s; S-waves about 3.5 km/s. At a station 210 km away, the P-wave arrives': {
  'At the same time': 'P-waves are faster.',
  'After the S-wave': 'P-waves are faster.',
  'About 5 s before': '210/3.5 - 210/6 = 60 - 35 = 25 s.',
},
"Study: A medication reduced symptoms in 60% of patients; a placebo reduced symptoms in 45%. The medication's added benefit is about": {
  '60%': "That is the drug group's total.",
  '45%': 'That is the placebo.',
  '105%': 'That adds them.',
},
'Table: Concentration of sugar solution 0%, 10%, 20%; potato slice mass change +8%, 0%, −10%. A slice placed in 10% solution': {
  'Gains much water': '10% gives 0% change.',
  'Loses much water': '10% gives 0% change.',
  'Dissolves': 'Potatoes do not dissolve.',
},
'Table: potato slices: 0% sugar → +8% mass; 20% sugar → −10% mass. The mass change is caused by': {
  'Photosynthesis': 'Photosynthesis needs light.',
  'Respiration': 'Respiration does not move water this way.',
  'Combustion': 'Nothing burns.',
},
'Which statement is a conclusion rather than an observation?': {
  'The plant is 20 cm tall': 'An observation.',
  'The leaves are green': 'An observation.',
  'The soil is wet': 'An observation.',
},
'Data: Wavelength of light (nm) 450 blue, 550 green, 650 red. Which has the highest frequency?': {
  'Green': 'Longer wavelength, lower frequency.',
  'Red': 'The longest wavelength.',
  'All equal': 'They differ.',
},
'Two models of light: Model 1 (wave) explains interference; Model 2 (particle) explains the photoelectric effect. Scientists today': {
  'Reject both': 'Both have evidence.',
  'Accept only Model 1': 'Model 2 explains other effects.',
  'Accept only Model 2': 'Model 1 explains interference.',
},
'Table: Altitude (m) 0, 1,000, 2,000; boiling point of water (°C) 100, 96.7, 93.4. At higher altitude, cooking pasta takes': {
  'Less time': 'Lower boiling temperature means slower cooking.',
  'The same time': 'The temperature differs.',
  'No time': 'Cooking still takes time.',
},
'In an experiment, the results do not support the hypothesis. The scientist should': {
  'Change the data': 'Changing data is dishonest.',
  'Ignore the results': 'Results must be reported.',
  'Repeat until results agree': 'That is biased.',
},
'Table: Number of trials 10, 100, 1,000; proportion of heads 0.7, 0.54, 0.502. The data illustrate': {
  'Coins are biased': 'A fair coin is suggested.',
  'Fewer trials are better': 'More trials are more stable.',
  'Proportions increase': 'They approach 0.5.',
},
'Graph description: Ice core data show CO₂ and temperature rising and falling together over 400,000 years. This shows that the two are': {
  'Proven to be unrelated': 'They move together.',
  'Opposites': 'They move together.',
  'Constant': 'They change.',
},
}
