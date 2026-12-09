# Why-not rationales generated from bank7.py.
WHY = {
'Solve 3x − 7 = 14.': {
  'x = 21': '21 adds 7 to 14 but forgets to divide by 3.',
  'x = 7/3': '7/3 divides 7 by 3 instead of adding 7 first.',
  'x = 3': "3 doesn't check: 3(3) − 7 = 2, not 14.",
},
'Solve 5(x + 2) = 3x + 18.': {
  'x = 8': '8 forgets to divide 2x = 8 by 2.',
  'x = 14': "14 doesn't check: 5(16) ≠ 3(14) + 18.",
  'x = 2': "2 doesn't check: 5(4) = 20, but 3(2) + 18 = 24.",
},
'Solve x/4 − 3 = 5.': {
  'x = 8': '8 adds 3 to 5 and stops before multiplying by 4.',
  'x = 2': '2 divides 8 by 4 instead of multiplying.',
  'x = 20': "20 doesn't check: 20/4 − 3 = 2.",
},
'Solve 2(3x − 1) = 4x + 10.': {
  'x = 4': "4 doesn't check: 2(11) = 22, but 4(4) + 10 = 26.",
  'x = 3': '3 forgets the distributed −2: 6x − 2 = 4x + 10 gives x = 6.',
  'x = 5.5': '5.5 comes from distributing as 6x − 1.',
},
'Solve −4x + 9 > 1.': {
  'x > 2': 'Dividing by −4 flips the inequality sign, so x < 2, not x > 2.',
  'x > −2': 'x > −2 has the wrong sign and direction.',
  'x < −2': 'x < −2 has the wrong sign on 2.',
},
'Solve 3x + 5 ≤ 20.': {
  'x ≥ 5': "Dividing by positive 3 keeps the sign; it doesn't flip.",
  'x ≤ 25/3': '25/3 adds 5 instead of subtracting it.',
  'x < 15': '15 forgets to divide by 3.',
},
"Which expression represents 'seven less than three times a number n'?": {
  '7 − 3n': "7 − 3n reverses the order; 'less than' subtracts 7 from 3n.",
  '3(n − 7)': '3(n − 7) subtracts 7 before multiplying.',
  '3 − 7n': '3 − 7n swaps the numbers.',
},
"Which expression represents 'the sum of a number and 4, multiplied by 5'?": {
  'n + 4 × 5': 'n + 4 × 5 multiplies only the 4.',
  '5n + 4': '5n + 4 multiplies only n.',
  '4n + 5': '4n + 5 swaps the roles.',
},
'Simplify 4a + 3b − a + 2b.': {
  '5a + 5b': '5a adds a instead of subtracting it.',
  '3a + b': 'b drops 2b; 3b + 2b = 5b.',
  '8ab': "Unlike terms can't be combined into 8ab.",
},
'Simplify 3(2x − 5) − 2(x − 4).': {
  '4x − 23': '−23 uses −8 instead of +8 when distributing −2.',
  '8x − 7': '8x adds the x terms instead of subtracting.',
  '4x + 3': '+3 makes a sign error with the constants.',
},
'If y = 2x² − 3, what is y when x = −2?': {
  '−11': '−11 squares −2 as −4.',
  '11': '11 adds 3 instead of subtracting.',
  '−5': '−5 makes a sign error.',
},
'Solve for w: P = 2l + 2w.': {
  'w = P − 2l': 'P − 2l forgets to divide by 2.',
  'w = P/2 − l/2': 'P/2 − l/2 divides only half of 2l.',
  'w = 2P − l': '2P − l rearranges incorrectly.',
},
'A gym charges a $30 fee plus $20 per month. Which equation gives the total cost C for m months?': {
  'C = 30m + 20': 'This swaps the fee and the monthly rate.',
  'C = 50m': '50m charges the fee every month.',
  'C = 20(m + 30)': 'This adds 30 to the months.',
},
'What is the slope of the line through (1, 3) and (4, 12)?': {
  '1/3': '1/3 inverts the slope: rise over run is 9/3.',
  '9': '9 is the rise, not rise over run.',
  '4': '4 is just an x-value.',
},
'What is the y-intercept of y = −2x + 7?': {
  '−2': '−2 is the slope.',
  '2': "2 isn't in the equation as the intercept.",
  '−7': 'The intercept is +7.',
},
'Which equation fits the table x: 0, 1, 2, 3; y: 5, 8, 11, 14?': {
  'y = 5x + 3': 'y = 5x + 3 gives y = 3 at x = 0.',
  'y = 8x': 'y = 8x gives y = 0 at x = 0.',
  'y = x + 5': 'y = x + 5 gives y = 6 at x = 1.',
},
'Plan A costs $25 per month. Plan B costs $10 per month plus a $60 fee. After how many months do they cost the same?': {
  '3': 'At 3 months: A = 75, B = 90.',
  '5': 'At 5 months: A = 125, B = 110.',
  '6': 'At 6 months: A = 150, B = 120.',
},
'Adult tickets cost $9 and child tickets $5. Twenty tickets sold for $140. How many adult tickets were sold?': {
  '12': '12 adults gives 12(9) + 8(5) = 148.',
  '8': '8 adults gives 72 + 60 = 132.',
  '15': '15 adults gives 135 + 25 = 160.',
},
'What is the 15th term of the sequence 4, 7, 10, 13, ...?': {
  '49': '49 uses 15 steps of 3 instead of 14.',
  '45': '45 adds 3 × 14 = 42 to 3, not to 4.',
  '43': '43 uses 13 steps of 3.',
},
'What is the next term: 3, 6, 12, 24, ...?': {
  '30': '30 adds 6.',
  '36': '36 adds 12.',
  '42': '42 adds 18.',
},
'If f(x) = 3x − 4, what is f(5)?': {
  '19': '19 adds 4 instead of subtracting it.',
  '15': '15 forgets to subtract 4.',
  '1': "1 doesn't match 3(5) − 4.",
},
'Simplify x³ · x⁴.': {
  'x¹²': '12 multiplies the exponents; multiplying powers adds them.',
  '2x⁷': "There's no coefficient of 2.",
  'x': 'x is not the product.',
},
'Two angles are complementary. One measures 34°. What is the other?': {
  '146°': '146° is the supplement (180° − 34°).',
  '66°': "66° isn't 90° − 34°.",
  '34°': '34° is the given angle.',
},
'Two angles are supplementary, and one is 3 times the other. What is the smaller angle?': {
  '60°': '60° would make the larger 180°.',
  '30°': "30° isn't 180 ÷ 4.",
  '135°': '135° is the larger angle.',
},
'Two angles of a triangle measure 52° and 71°. What is the third angle?': {
  '67°': "67° doesn't sum to 180°.",
  '47°': "47° doesn't sum to 180°.",
  '123°': '123° is the sum of the two given angles.',
},
'What is the sum of the interior angles of a hexagon?': {
  '540°': '540° is a pentagon.',
  '900°': '900° is a heptagon.',
  '360°': '360° is a quadrilateral.',
},
'A right triangle has legs 6 and 8. What is the hypotenuse?': {
  '14': '14 adds the legs.',
  '12': "12 doesn't satisfy a² + b² = c².",
  '48': '48 is the product of the legs.',
},
'A 25-foot ladder reaches 24 feet up a wall. How far is its base from the wall?': {
  '1 ft': '1 ft is 25 − 24.',
  '5 ft': "5 ft doesn't satisfy 5² + 24² = 25².",
  '12 ft': "12 ft doesn't satisfy the Pythagorean theorem.",
},
'Which set of side lengths can form a triangle?': {
  '2, 3, 6': "2 + 3 < 6, so these can't form a triangle.",
  '4, 5, 10': '4 + 5 < 10.',
  '1, 1, 3': '1 + 1 < 3.',
},
'Two similar triangles have corresponding sides 6 and 15. If the smaller has another side of 4, what is the corresponding side of the larger?': {
  '13': '13 adds 9 instead of multiplying by 2.5.',
  '9': "9 isn't 4 × 2.5.",
  '8': '8 doubles 4 instead of multiplying by 2.5.',
},
'What is the area of a rectangle 12 cm by 7.5 cm?': {
  '39 cm²': '39 is the perimeter.',
  '19.5 cm²': '19.5 adds the sides.',
  '84 cm²': "84 isn't 12 × 7.5.",
},
'What is the area of a triangle with base 14 and height 9?': {
  '126': '126 forgets to halve.',
  '23': '23 adds base and height.',
  '56': "56 isn't (1/2)(14)(9).",
},
'A circle has radius 6. What is its area?': {
  '12π': '12π is the circumference.',
  '6π': '6π is half the circumference.',
  '144π': '144π uses the diameter as the radius.',
},
'A circle has diameter 10. What is its circumference?': {
  '25π': '25π is the area.',
  '5π': '5π uses the radius alone.',
  '100π': '100π squares the diameter.',
},
'What is the area of a trapezoid with bases 8 and 12 and height 5?': {
  '100': '100 forgets to halve.',
  '60': '60 multiplies the longer base by the height.',
  '40': '40 multiplies the shorter base by the height.',
},
'What is the volume of a rectangular box 3 ft by 4 ft by 5 ft?': {
  '47 ft³': '47 is half the surface area.',
  '12 ft³': '12 is one face.',
  '94 ft³': '94 is the surface area.',
},
'What is the volume of a cylinder with radius 2 and height 10?': {
  '20π': "20π doesn't square the radius.",
  '4π': '4π leaves out the height.',
  '80π': '80π squares the height or doubles the radius.',
},
'What is the surface area of a cube with edge 5 cm?': {
  '125 cm²': '125 is the volume.',
  '25 cm²': '25 is one face.',
  '100 cm²': '100 is four faces.',
},
"A rectangle's length and width are both doubled. Its area is multiplied by": {
  '2': "Doubling both dimensions doesn't double the area.",
  '8': '8 is the volume factor for doubling three dimensions.',
  '6': "6 isn't 2 × 2.",
},
'A garden 20 ft by 15 ft needs a fence around it. How many feet of fencing are needed?': {
  '300': '300 is the area.',
  '35': '35 is half the perimeter.',
  '140': '140 doubles the perimeter.',
},
'How many square feet are in 2 square yards?': {
  '6': '6 converts yards to feet linearly; a square yard is 9 square feet.',
  '12': '12 uses 6 sq ft per square yard.',
  '36': '36 is square inches in a square foot.',
},
'What is the distance between (1, 2) and (7, 10)?': {
  '14': '14 adds the changes.',
  '8': '8 is only the vertical change.',
  '6': '6 is only the horizontal change.',
},
'What is the midpoint of (−2, 4) and (6, 10)?': {
  '(4, 14)': '(4, 14) adds without halving.',
  '(2, 3)': '(2, 3) halves the change in y.',
  '(4, 7)': "(4, 7) doesn't average the x-values.",
},
'The point (3, −5) is reflected across the x-axis. What is its image?': {
  '(−3, −5)': '(−3, −5) reflects across the y-axis.',
  '(−3, 5)': '(−3, 5) reflects through the origin.',
  '(5, 3)': '(5, 3) swaps the coordinates.',
},
'The point (−2, 6) is translated 5 units right and 3 units down. What is its image?': {
  '(−7, 9)': '(−7, 9) moves left and up.',
  '(3, 9)': '(3, 9) moves up instead of down.',
  '(−7, 3)': '(−7, 3) moves left instead of right.',
},
'In which quadrant is the point (−4, −7)?': {
  'I': 'Quadrant I has both coordinates positive.',
  'II': 'Quadrant II has negative x and positive y.',
  'IV': 'Quadrant IV has positive x and negative y.',
},
'Parallel lines are cut by a transversal, and one angle is 115°. What is the measure of its corresponding angle?': {
  '65°': '65° is the supplement.',
  '75°': "75° isn't related.",
  '245°': '245° is more than a straight angle.',
},
'How many lines of symmetry does a square have?': {
  '2': 'A rectangle has 2 lines of symmetry.',
  '1': 'A square has more than 1.',
  '8': '8 is too many.',
},
'Each interior angle of a regular pentagon measures': {
  '120°': '120° is a hexagon.',
  '90°': '90° is a square.',
  '72°': '72° is the exterior angle.',
},
'A cone has radius 3 and height 4. What is its volume?': {
  '36π': '36π forgets the 1/3.',
  '4π': "4π isn't the cone formula.",
  '16π': "16π isn't the cone formula.",
},
'Solve the system: x + y = 10 and x − y = 4.': {
  'x = 6, y = 4': '6 − 4 = 2, not 4.',
  'x = 3, y = 7': '3 − 7 = −4, not 4.',
  'x = 5, y = 5': '5 − 5 = 0, not 4.',
},
'Which point lies on the line y = 2x − 1?': {
  '(2, 5)': '2(2) − 1 = 3, not 5.',
  '(0, 1)': '2(0) − 1 = −1.',
  '(4, 6)': '2(4) − 1 = 7.',
},
'A phone plan costs $0.10 per text plus $15 per month. Which inequality shows the number of texts t a customer can send for at most $40?': {
  '0.10 + 15t ≤ 40': 'This swaps the per-text price and the monthly fee.',
  '15t ≥ 40': 'This ignores the fee and treats 15 as the text price.',
  '40 + 0.10t ≤ 15': 'This swaps the budget and the fee.',
},
'If 4x = 2(x + 9), what is 2x?': {
  '9': '9 is x, not 2x.',
  '36': '36 is 4x.',
  '4.5': '4.5 halves x.',
},
'A rectangle has perimeter 50 and length 15. What is its area?': {
  '100': '100 uses the wrong width.',
  '750': '750 multiplies the perimeter by the length.',
  '175': '175 uses the wrong width.',
},
}
