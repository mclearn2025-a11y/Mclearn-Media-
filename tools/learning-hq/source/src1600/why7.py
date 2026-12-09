# Why-not rationales generated from bank7.py.
WHY = {
'If 6x − 9 = 3x + 18, what is the value of x?': {
  '3': 'Comes from 3x = 9, which miscombines the constants: 18 + 9 = 27, not 9.',
  '6': 'An arithmetic slip: subtracting 3x and adding 9 gives 3x = 27, so x = 9, not 6.',
  '27': '27 is the value of 3x; divide by 3 to get x = 9.',
},
'What is the slope of the line 4x + 2y = 10?': {
  '2': 'Sign error: solving for y gives y = −2x + 5, so the slope is negative.',
  '4': '4 is the x-coefficient before solving for y; dividing by 2 gives −2.',
  '−1/2': 'That is the reciprocal; the slope is −4/2 = −2.',
},
'A shirt costs $24 and is on sale for 25% off. What is the sale price?': {
  '$6': '$6 is the discount (25% of $24), not the sale price.',
  '$19': 'Price after 25% off is 0.75 × $24 = $18, not $19.',
  '$20': 'Price after 25% off is 0.75 × $24 = $18, not $20.',
},
'If f(x) = 3x² − 2x, what is f(−2)?': {
  '8': 'Sign error on the second term: −2(−2) = +4, so f(−2) = 12 + 4 = 16, not 12 − 4.',
  '−16': 'Squaring −2 gives +4, so 3(4) = 12 is positive; the result is 16, not −16.',
  '12': 'Leaves out the −2x term, which adds +4: 12 + 4 = 16.',
},
'The sum of three consecutive integers is 72. What is the largest?': {
  '24': 'The integers are 23, 24, 25 (72 ÷ 3 = 24 is the middle one); 24 is not the largest.',
  '23': '23 is the smallest of 23, 24, 25.',
  '26': '24 + 25 + 26 = 75, not 72.',
},
'Which is equivalent to (3x²y)(−2xy³)?': {
  '−6x²y³': 'Exponents of like bases add: x²·x = x³ and y·y³ = y⁴.',
  '6x³y⁴': 'Sign error: 3 × (−2) = −6.',
  'x³y⁴': 'Drops the coefficient 3 × (−2) = −6.',
},
'A line passes through (2, −1) and (6, 7). What is its y-intercept?': {
  '5': 'Sign error: slope is (7 + 1)/(6 − 2) = 2, and −1 = 2(2) + b gives b = −5.',
  '2': '2 is the slope, not the y-intercept.',
  '−3': 'With slope 2, −1 = 2(2) + b gives b = −5, not −3.',
},
'What is the area of a circle with circumference 10π?': {
  '100π': 'Uses 10 as the radius; 2πr = 10π gives r = 5.',
  '10π': '10π is the circumference, not the area.',
  '5π': 'Forgets to square the radius: π(5²) = 25π.',
},
'If 2^(x) = 32, what is 2^(x − 2)?': {
  '30': '2^(x − 2) is 32 ÷ 4, not 32 − 2.',
  '16': '16 is 2^(x − 1) = 32 ÷ 2; subtracting 2 from the exponent divides by 4.',
  '4': 'x = 5, so 2^(x − 2) = 2³ = 8, not 2².',
},
'A store sells 3 notebooks for $4.50. At this rate, how much do 8 notebooks cost?': {
  '$13.50': 'Each notebook costs $1.50, so $13.50 is the price of 9 notebooks.',
  '$10.50': '$10.50 is the price of 7 notebooks.',
  '$12.50': '8 × $1.50 = $12.00, not $12.50.',
},
'For which value of x is |2x − 5| = 9?': {
  '2': '|2(2) − 5| = |−1| = 1, not 9.',
  '−7': '|2(−7) − 5| = 19, not 9 (the other solution is −2).',
  '9': '|2(9) − 5| = 13, not 9.',
},
'The table shows y = 4 when x = 1 and y = 12 when x = 3, and the relationship is linear. What is y when x = 6?': {
  '18': 'The rate is (12 − 4)/(3 − 1) = 4, so y = 4x and y(6) = 24, not 18.',
  '20': 'y = 4x gives 24 at x = 6, not 20.',
  '28': 'y = 4x gives 24 at x = 6, not 28.',
},
'Which of the following is a solution to x² + 2x − 15 = 0?': {
  '−3': 'Sign error: x² + 2x − 15 = (x + 5)(x − 3), so the roots are 3 and −5.',
  '5': 'Sign error: the root is −5, not 5; 25 + 10 − 15 = 20 ≠ 0.',
  '15': '15 is the constant term; 225 + 30 − 15 ≠ 0.',
},
'A triangle has angles in the ratio 2:3:4. What is the largest angle?': {
  '60°': 'The parts are 2k + 3k + 4k = 180, so k = 20; 60° is the middle angle.',
  '90°': 'The largest angle is 4 × 20 = 80°; 90° does not fit the ratio.',
  '40°': '40° is the smallest angle.',
},
'If y varies inversely with x and y = 6 when x = 4, what is y when x = 8?': {
  '12': 'Treats it as direct variation; inverse variation keeps xy = 24, so y = 24/8 = 3.',
  '2': 'xy = 24, so y = 24/8 = 3, not 2.',
  '24': '24 is the constant xy, not y.',
},
'What is the distance between (−2, 3) and (4, −5)?': {
  '8': '8 is only the vertical change; the horizontal change is 6.',
  '14': 'Adds the changes 6 + 8 instead of using √(6² + 8²) = 10.',
  '√20': 'The changes are 6 and 8, so the distance is √(36 + 64) = 10, not √20.',
},
'A savings account balance B (in dollars) after t years is B = 2,500(1.03)^t. What is the initial balance?': {
  '$2,575': '$2,575 is the balance after 1 year (t = 1); the initial balance is at t = 0.',
  '$1.03': '1.03 is the growth factor, not a dollar amount.',
  '$75': "$75 is the first year's interest.",
},
'If the mean of 5, 8, x and 11 is 9, what is x?': {
  '9': '9 is the mean; the sum must be 4 × 9 = 36, so x = 36 − 24 = 12.',
  '10': 'The sum must be 36, so x = 36 − 24 = 12, not 10.',
  '13': 'The sum must be 36, so x = 36 − 24 = 12, not 13.',
},
'Which inequality represents all numbers at least 4 units from 0 on a number line?': {
  '|x| ≤ 4': '|x| ≤ 4 means within 4 units of 0, the opposite.',
  '|x| > −4': 'Every number satisfies |x| > −4.',
  'x ≥ 4': 'Leaves out the negative side (x ≤ −4).',
},
'A rectangle has length 12 and diagonal 13. What is its width?': {
  '1': 'Subtracts the lengths (13 − 12); use the Pythagorean theorem: √(169 − 144) = 5.',
  '25': '25 is the width squared.',
  '√313': 'Adds the squares; the width is √(13² − 12²) = 5.',
},
'If 3x + 2y = 18 and y = 3, what is x?': {
  '6': 'Ignores the 2y term: 3x + 6 = 18 gives x = 4.',
  '5': '3x = 18 − 6 = 12, so x = 4, not 5.',
  '3': '3x = 12, so x = 4, not 3.',
},
'A cube has surface area 150 square units. What is its volume?': {
  '25': '25 is the area of one face (150 ÷ 6); the edge is 5, so the volume is 125.',
  '150': '150 is the surface area, not the volume.',
  '216': '216 = 6³ uses 6 as the edge; the edge is √25 = 5.',
},
'Which expression is equivalent to (x + 3)² − 9?': {
  'x² − 6': 'Not the expansion: (x + 3)² = x² + 6x + 9, minus 9 gives x² + 6x.',
  'x² + 6x + 18': 'Adds 9 instead of subtracting it.',
  'x²': '(x + 3)² is not x² + 9; the middle term 6x stays.',
},
'The function f(x) = 2(x − 1)(x − 5) has its vertex at x =': {
  '1': '1 is a zero; the vertex is halfway between the zeros 1 and 5.',
  '5': '5 is a zero; the vertex is halfway between 1 and 5.',
  '−3': 'Sign error: the vertex is at (1 + 5)/2 = 3.',
},
'Which describes all values of k for which the system y = 3x + k and y = 3x − 2 has no solution?': {
  '−2 only': 'k = −2 gives the same line, so there are infinitely many solutions.',
  '3 only': 'k = 3 works, but so does every value other than −2.',
  '0 only': 'k = 0 works, but so does every value other than −2.',
},
'If √(x − 3) = x − 5, what is the solution?': {
  '4': 'x = 4 is extraneous: √1 = 1, but 4 − 5 = −1.',
  '4 and 7': 'Only 7 checks; 4 is extraneous because √1 = 1 ≠ −1.',
  '3': '√0 = 0, but 3 − 5 = −2.',
},
'If (x − 4)² = 49, what is the sum of the possible values of x?': {
  '14': 'Adds 7 + 7; the roots are 4 ± 7 = 11 and −3, which sum to 8.',
  '7': '7 is the square root of 49, not the sum of the values of x.',
  '11': '11 is only one root; the other is −3, so the sum is 8.',
},
'The graph of y = ax² + bx + c opens downward and has two x-intercepts. Which must be true?': {
  'a > 0 and b² − 4ac > 0': 'A parabola that opens downward has a < 0.',
  'a < 0 and b² − 4ac < 0': 'b² − 4ac < 0 means no x-intercepts.',
  'a > 0 and c > 0': 'A parabola that opens downward has a < 0.',
},
'If x/y = 3/4 and y/z = 2/5, what is x/z?': {
  '8/15': 'Divides the ratios: (2/5) ÷ (3/4) = 8/15; multiply instead: (3/4)(2/5) = 3/10.',
  '6/9': 'Multiplies numerators but adds denominators; the product is 6/20 = 3/10.',
  '15/8': 'Divides (3/4) ÷ (2/5) = 15/8; multiply instead to get 3/10.',
},
'A circle in the xy-plane has center (−1, 4) and passes through (2, 8). Which is its equation?': {
  '(x − 1)² + (y + 4)² = 25': 'Signs are flipped; the center (−1, 4) gives (x + 1)² and (y − 4)².',
  '(x + 1)² + (y − 4)² = 5': '5 is the radius; the right side must be r² = 25.',
  '(x − 2)² + (y − 8)² = 25': 'Uses the point on the circle as the center.',
},
'The polynomial p(x) = x³ − 6x² + 11x − 6 has x − 1 as a factor. Which is another factor?': {
  'x + 1': 'p(−1) = −24, not 0, so x + 1 is not a factor.',
  'x + 2': 'p(−2) = −60, not 0, so x + 2 is not a factor.',
  'x − 6': 'p(6) = 60, not 0, so x − 6 is not a factor (the factors are x − 1, x − 2, x − 3).',
},
'In a right triangle, sin θ = 3/5. What is tan θ?': {
  '4/3': '4/3 is adjacent/opposite (cotangent), flipped.',
  '4/5': '4/5 is the cosine.',
  '5/3': '5/3 is the cosecant (hypotenuse/opposite).',
},
'A data set of 9 values has median 20. Two values, 5 and 40, are added. What is the new median?': {
  '22.5': 'Adding one value below and one above keeps the same middle value.',
  '17.5': 'Adding one value below and one above keeps the same middle value.',
  'Cannot be determined': 'It can be found: one new value falls on each side of 20, so the median stays 20.',
},
'If 5^(2x) = 125^(x − 1), what is x?': {
  '1': '125 = 5³, so 2x = 3(x − 1) gives x = 3; x = 1 gives 5² ≠ 5⁰.',
  '−3': 'Sign error: 2x = 3x − 3 gives x = 3.',
  '2': 'x = 2 gives 5⁴ ≠ 5³.',
},
'A population is 8,000 and decreases by 5% each year. Which expression gives the population after t years?': {
  '8,000(0.05)^t': '0.05 keeps only the 5% lost each year; 95% remains.',
  '8,000 − 0.05t': 'That subtracts 0.05 people per year; a percent decrease is exponential.',
  '8,000(1.05)^t': '1.05 is 5% growth, not decrease.',
},
'The equation x² + y² + 8x − 2y = 8 is a circle. What is its radius?': {
  '8': '8 is the constant on the right; completing the square gives r² = 8 + 16 + 1 = 25.',
  '√8': 'Forgets to add the 16 and 1 from completing the square.',
  '25': '25 is r²; the radius is 5.',
},
'A survey of 400 randomly chosen students finds 62% prefer a later start. The margin of error is 5%. Which is a plausible value for the percent of all students who prefer a later start?': {
  '52%': '52% is below the plausible range 57% to 67%.',
  '70%': '70% is above the plausible range 57% to 67%.',
  '45%': '45% is below the plausible range 57% to 67%.',
},
'If 4x − y = 7 and 2x + y = 11, what is the value of 6x?': {
  '3': '3 is x; adding the equations gives 6x = 18 directly.',
  '12': 'Adding the equations gives 6x = 18, not 12.',
  '36': 'Doubles 18; 6x itself is 18.',
},
"A cylinder and a cone have the same radius and height. The cylinder's volume is 54π. What is the cone's volume?": {
  '54π': '54π is the cylinder; a cone is 1/3 of the cylinder.',
  '27π': 'Halves the cylinder; a cone is 1/3, not 1/2.',
  '162π': 'Triples instead of taking 1/3.',
},
'What is the remainder when x³ + 2x − 7 is divided by x + 2?': {
  '5': '5 is p(2); dividing by x + 2 needs p(−2).',
  '−3': 'p(−2) = −8 − 4 − 7 = −19, not −3.',
  '9': 'p(−2) = −8 − 4 − 7 = −19, not 9.',
},
'Line k is perpendicular to y = −(1/4)x + 2 and passes through (1, 3). What is its equation?': {
  'y = −4x + 7': 'The perpendicular slope is 4 (negative reciprocal of −1/4), not −4.',
  'y = (1/4)x + 2.75': 'Slope 1/4 is not the negative reciprocal of −1/4; it should be 4.',
  'y = 4x + 3': "Uses the point's y-value as the intercept; y − 3 = 4(x − 1) gives y = 4x − 1.",
},
'In triangle ABC, DE is parallel to BC, with D on AB and E on AC. AD = 4, DB = 6, and DE = 5. What is BC?': {
  '7.5': 'Uses DE × DB/AD; the ratio is AB/AD = 10/4, so BC = 12.5.',
  '10': 'BC = 5 × (10/4) = 12.5, not 10.',
  '15': 'BC = 5 × (10/4) = 12.5, not 15.',
},
"A store's profit P (in dollars) is P = −2x² + 80x − 300, where x is the price. What price gives the most profit?": {
  '$40': 'The vertex is at x = −80/(2 × −2) = 20; 40 = 80/2 leaves out the 2 in a = −2.',
  '$80': '80 is the coefficient of x, not the best price.',
  '$10': 'At $10 the profit is 300; at $20 it is 500.',
},
'If a/b = 5 and b = 2c, what is a in terms of c?': {
  '5c': 'Forgets that b = 2c: a = 5b = 10c.',
  '2.5c': 'Divides by 2 instead of multiplying.',
  '7c': 'Adds 5 + 2 instead of multiplying.',
},
'The angle measures of a quadrilateral are x, 2x, 3x and 4x. What is the largest angle?': {
  '36°': '36° is x; the largest angle is 4x = 144°.',
  '120°': '10x = 360 gives x = 36, so the angles are 36°, 72°, 108° and 144°; 120° is not one of them.',
  '160°': '160° assumes the angles sum to 400°; they sum to 360°.',
},
'A random sample of 50 light bulbs from a shipment of 2,000 has 3 defective bulbs. About how many in the shipment are defective?': {
  '60': '3/50 of 2,000 is 120; 60 is half of that.',
  '30': '3/50 of 2,000 is 120, not 30.',
  '150': '3/50 of 2,000 is 120, not 150.',
},
'Which value of x makes (x + 1)/(x − 2) undefined?': {
  '−1': 'x = −1 makes the numerator zero, so the value is 0 (defined).',
  '0': 'At x = 0 the value is 1/(−2), which is defined.',
  '1': 'At x = 1 the value is 2/(−1), which is defined.',
},
'If 0 < x < 1, which is greatest?': {
  'x': 'For 0 < x < 1, x < 1 < 1/x.',
  'x²': 'x² is even smaller than x.',
  '√x × x': '√x × x = x^1.5 is smaller than x.',
},
"An arc of a circle with radius 12 has length 4π. What is the arc's central angle in degrees?": {
  '30°': 'The arc is 4π/(24π) = 1/6 of the circle, so 60°; 30° is half that.',
  '120°': '120° is double; 1/6 of 360° is 60°.',
  '4°': '4 is part of the arc length, not an angle; the angle is 60° (π/3 radians).',
},
'Two dice are rolled. What is the probability that the sum is 7?': {
  '1/12': 'Six of the 36 outcomes sum to 7, so 6/36 = 1/6, not 3/36.',
  '7/36': 'There are 6 ways to make 7, not 7.',
  '1/36': 'Counts only one of the 6 ways to make 7.',
},
"The museum's new wing, designed to let natural light fill every gallery, ___ visitors since it opened in May. Which choice conforms to the conventions of Standard English?": {
  'have drawn': "The subject is 'wing' (singular), so 'has drawn', not 'have drawn'.",
  'drawing': "'drawing' cannot serve as the sentence's main verb.",
  'to draw': "'to draw' cannot serve as the sentence's main verb.",
},
'Neither the coach nor the players ___ expected the storm to delay the game. Which choice conforms to the conventions of Standard English?': {
  'has': "With 'neither... nor', the verb agrees with the nearer subject 'players' (plural), so 'has' is wrong.",
  'was': "'was' is singular and cannot pair with 'expected' here.",
  'is': "'is' is singular and present tense, but the storm already delayed the game.",
},
'Each of the volunteers ___ a reflective vest before the cleanup began. Which choice conforms to the conventions of Standard English?': {
  'were receiving': "'Each' is singular, so 'were receiving' is wrong.",
  'have received': "'Each' is singular, so 'have received' is wrong.",
  'receive': "'Each' is singular, and the event is in the past, so 'receive' is wrong.",
},
'The researchers found that the bees returned to the same flowers ___ suggesting the insects remember rewarding locations. Which choice conforms to the conventions of Standard English?': {
  '; ': "A semicolon must join two independent clauses; 'suggesting...' is not one.",
  ': ': 'A colon is not used before a participial phrase like this.',
  '. ': "A period leaves 'Suggesting...' as a fragment.",
},
'Grace Hopper helped develop COBOL, a programming language designed to read like English ___ it remained in use for decades. Which choice conforms to the conventions of Standard English?': {
  ', ': 'A comma alone between two independent clauses is a comma splice.',
  ' ': 'No punctuation makes a run-on sentence.',
  ' and,': "The comma belongs before 'and', not after it.",
},
'The festival featured three kinds of music ___ jazz, blues and gospel. Which choice conforms to the conventions of Standard English?': {
  '; ': 'A semicolon cannot introduce a list.',
  ', such as: ': "'such as' with a colon is redundant and incorrect.",
  ' ': "The list needs a colon after 'music'.",
},
"The novelist's latest book, which ___ set in a small coastal town, explores grief and recovery. Which choice conforms to the conventions of Standard English?": {
  'are': "'which' refers to 'book' (singular), so 'are' is wrong.",
  'were': "'were' is plural.",
  'being': "'being' cannot serve as the verb of the clause.",
},
'Sea otters use rocks as tools to open shellfish. ___, some otters keep a favorite rock tucked under their arm while they swim. Which choice completes the text with the most logical transition?': {
  'However': 'No contrast: the second sentence adds a striking example of the same tool use.',
  'Nevertheless': 'No contrast: the second sentence builds on the first.',
  'In contrast': 'No contrast: the second sentence builds on the first.',
},
'Early maps of the coastline were drawn from ships and were often inaccurate. ___, satellite images allow mapmakers to measure the coast to within a few meters. Which choice completes the text with the most logical transition?': {
  'Therefore': "Satellite images are not a result of old maps' inaccuracy; the shift is in time.",
  'For example': 'Not an example of early maps.',
  'Similarly': 'Not a similarity: modern images are accurate, unlike early maps.',
},
"The study's sample was small. ___, its findings should be confirmed by larger studies before they shape policy. Which choice completes the text with the most logical transition?": {
  'Moreover': "'Moreover' adds a point; the sentence states a consequence of the small sample.",
  'Instead': 'Nothing is being replaced.',
  'Likewise': 'Not a similarity; it is a consequence.',
},
"The architect's early houses were ornate and heavily decorated. Her later work, ___, used plain surfaces and simple shapes. Which choice completes the text with the most logical transition?": {
  'for instance': 'Not an example: her later work contrasts with her early work.',
  'as a result': 'Not a result: the sentences contrast her two periods.',
  'in addition': 'Not an addition: the later work differs.',
},
"Although critics praised the film's visual style, many found its plot so ___ that they struggled to follow the story. Which choice completes the text with the most logical and precise word?": {
  'predictable': 'A predictable plot would be easy to follow.',
  'brief': 'Length does not explain why viewers struggled to follow it.',
  'cheerful': 'Mood does not explain confusion.',
},
'The scientist was careful not to overstate her results; her conclusions were ___, noting that more data were needed. Which choice completes the text with the most logical and precise word?': {
  'reckless': 'She was careful, not reckless.',
  'triumphant': "'triumphant' suggests overstating, the opposite.",
  'dismissive': 'She did not dismiss her results; she qualified them.',
},
'Because the bridge was built to ___ strong winds, engineers were not surprised when it survived the hurricane undamaged. Which choice completes the text with the most logical and precise word?': {
  'invite': 'A bridge is not built to invite wind.',
  'measure': 'Surviving the hurricane shows strength, not measuring.',
  'predict': 'Surviving shows strength, not predicting.',
},
"The mayor's speech was ___: in just three minutes, she explained the budget, the new park and the road repairs. Which choice completes the text with the most logical and precise word?": {
  'rambling': 'Three minutes for three topics is the opposite of rambling.',
  'secretive': 'She explained openly.',
  'hesitant': 'She explained clearly and quickly, not hesitantly.',
},
'Once considered a fringe theory, the idea that continents move is now ___ by geologists, supported by evidence from seafloor spreading. Which choice completes the text with the most logical and precise word?': {
  'rarely discussed': "It is now supported by evidence, so 'rarely discussed' does not fit.",
  'strongly opposed': 'Supported by evidence, so not opposed.',
  'newly invented': "It was 'once considered', so it is not new.",
},
'Text: "Many people believe goldfish have a memory span of only a few seconds. In experiments, however, goldfish trained to push a lever for food remembered the task for several months." The text mainly serves to': {
  'explain how to train goldfish': 'The text gives no instructions.',
  'argue that goldfish make better pets than other fish': 'No comparison with other pets.',
  'describe the history of memory research': 'Not a history of memory research.',
},
'Text: "Urban gardens do more than produce vegetables. Researchers in one city found that neighborhoods with community gardens reported stronger ties among neighbors and lower rates of vandalism." Which choice best states the main idea?': {
  'Vegetables grow best in cities': 'The text does not compare where vegetables grow best.',
  'Vandalism is common in neighborhoods without gardens': 'It reports lower vandalism in garden areas but makes no general claim.',
  'Researchers prefer urban gardens to farms': 'No comparison with farms.',
},
'Text: "The octopus can change both the color and texture of its skin in less than a second, even though it is colorblind. Scientists think light-sensitive proteins in the skin itself may help." According to the text, scientists think the octopus\'s skin': {
  'cannot change texture': 'The text says it does change texture.',
  'is slower to change than its eyes': 'No comparison with its eyes.',
  'only changes color at night': 'Nothing about night.',
},
'Text: "In 1928 Alexander Fleming noticed that mold growing on a culture plate had killed the bacteria around it." A student claims Fleming\'s discovery was unplanned. Which quotation from the text best supports the claim?': {
  '"In 1928"': 'A date does not show that the finding was unplanned.',
  '"had killed the bacteria"': 'This is the result, not how it was noticed.',
  '"around it"': 'A location only.',
},
'A researcher claims that a new bike lane increased cycling on Main Street. Which finding would most directly support the claim?': {
  'Many residents said they liked bikes': 'Opinions about bikes do not measure cycling on Main Street.',
  'The bike lane was painted green': 'Paint color says nothing about cycling counts.',
  'Car traffic was heavy on Main Street before the lane opened': 'Shows conditions before only; no change in cycling.',
},
"A student claims that a city's tree-planting program cooled its streets. Which finding would most directly weaken the claim?": {
  'Residents planted more flowers': "Flowers are unrelated to the trees' effect.",
  'The trees were native species': 'Species type does not test whether trees caused cooling.',
  'Summers have become longer': "Season length does not test the trees' effect on temperature.",
},
'Text 1: "Homework in elementary school builds discipline and reinforces skills." Text 2: "Studies find little link between homework and achievement for young children, though the link grows stronger in high school." How would the author of Text 2 most likely respond to Text 1?': {
  'By agreeing that homework helps young children the most': 'Text 2 finds little benefit for young children.',
  'By arguing that discipline is unimportant': 'Text 2 does not discuss discipline.',
  'By claiming homework should be banned in high school': 'Text 2 finds a stronger link in high school, not a reason to ban it.',
},
'Text: "Bats emit high-pitched calls and listen for the echoes to locate insects. Some moths, in turn, produce clicks that jam bats\' echolocation." Based on the text, the moths\' clicks most likely': {
  'attract bats to the moths': 'Jamming echolocation would hinder bats, not attract them.',
  'help moths find food': 'The text does not connect the clicks to food.',
  'warn other moths of rain': 'Nothing about weather.',
},
'Text: "Scientists measured the average body length of a lizard species on an island before and after a hurricane. Survivors had larger toe pads and shorter back legs than the population before the storm." The text suggests that the hurricane': {
  'caused all lizards to grow longer': 'Survivors had shorter legs, not longer bodies overall.',
  'had no effect on the lizards': 'The traits changed, so it had an effect.',
  'killed only the youngest lizards': 'The text does not mention age.',
},
'Table: Average daily screen time for teens — 2015: 6.7 hours; 2019: 7.2 hours; 2021: 8.6 hours. A student claims screen time increased most between 2019 and 2021. Which choice uses the data to support the claim?': {
  'Screen time was 6.7 hours in 2015': 'One value alone shows no change.',
  'Teens spent more than 8 hours on screens in 2021': 'One value alone shows no change.',
  'Screen time was lowest in 2015': 'Says nothing about which change was largest.',
},
"Notes: The Great Green Wall is a project to plant trees across Africa's Sahel region. It aims to restore 100 million hectares of land. It began in 2007. The student wants to emphasize the project's scale. Which choice best does so?": {
  'The Great Green Wall began in 2007.': 'A date alone does not show scale.',
  'Trees are being planted in Africa.': 'Too vague to show scale.',
  'The Sahel is a region of Africa.': 'A location alone does not show scale.',
},
"Notes: Katherine Johnson was a mathematician at NASA. She calculated trajectories for early spaceflights. John Glenn asked her to check the computer's numbers before his 1962 orbit. The student wants to emphasize how much Johnson was trusted. Which choice best does so?": {
  'Katherine Johnson worked at NASA.': 'Only her job, not trust.',
  'Johnson calculated trajectories.': 'Only her role, not trust.',
  'John Glenn orbited Earth in 1962.': "Only Glenn's flight.",
},
'Text: "The poet describes the city at dawn as \'a held breath, all its noise still folded in its pockets.\'" The metaphor most nearly suggests that the city is': {
  'permanently silent': "'held breath' implies a pause before noise returns, not permanent silence.",
  'dangerous': 'Nothing suggests danger.',
  'abandoned': "Noise 'still folded in its pockets' means people are there.",
},
'Text: "She had rehearsed the speech a dozen times, yet when she reached the podium her notes seemed written in a stranger\'s hand." The sentence mainly conveys the character\'s': {
  'lack of preparation': 'She rehearsed a dozen times.',
  'dislike of public speaking contests': 'No contest or dislike is mentioned.',
  'poor handwriting': "The 'stranger's hand' is figurative for nerves.",
},
'Text: "The committee will entertain proposals for the new library design until June." As used in the text, \'entertain\' most nearly means': {
  'amuse': 'Committees consider proposals; they do not amuse them.',
  'host': 'A committee does not host proposals.',
  'perform': 'Proposals are not performed.',
},
'Text: "The results were striking: students who slept eight hours outperformed those who slept six." As used in the text, \'striking\' most nearly means': {
  'violent': "'striking' here means notable, not violent.",
  'attractive': 'Not about looks.',
  'hitting': 'Not the literal meaning of hitting.',
},
'Text: "The town\'s founders were not merely farmers; they were also surveyors, mapmakers and, when necessary, diplomats." The text mainly emphasizes': {
  "the town's farming methods": 'The sentence says they were more than farmers.',
  "the founders' disagreements": 'No disagreements are mentioned.',
  'the difficulty of mapmaking': 'Mapmaking is listed, not discussed.',
},
'Text: "Many assume that deserts are lifeless. Yet after a rare rain, seeds that have lain dormant for years sprout, and the ground blooms within days." The second sentence functions to': {
  'restate the first sentence': 'It contradicts the first sentence.',
  'introduce an unrelated topic': 'It stays on deserts.',
  'explain why deserts receive little rain': 'It does not explain rainfall.',
},
'Text: "The first sentence of the essay states its claim: public libraries are among the most valuable institutions a city can fund. The essay then describes three programs at one library." The programs most likely function to': {
  'argue against the claim': 'They support the claim, not argue against it.',
  'describe the history of libraries in general': 'They are from one library, not a general history.',
  "list the library's hours": 'Programs, not hours.',
},
'The data ___ collected over three summers, which allowed the team to compare years. Which choice conforms to the conventions of Standard English?': {
  'was being': "'was being' is singular and wrong in tense.",
  'is': "'is' is singular and present, but the collecting is past.",
  'been': "'been' needs a helping verb.",
},
'The hikers reached the summit at noon, ate lunch, and ___ before the storm arrived. Which choice conforms to the conventions of Standard English?': {
  'descending': 'Breaks the parallel past-tense list (reached, ate, descended).',
  'had descend': "'had descend' is not a standard verb form.",
  'to descend': 'Breaks the parallel list.',
},
'Walking through the old factory, ___. Which choice conforms to the conventions of Standard English?': {
  'rusted machines were still in place': 'Dangling: the machines were not walking.',
  'the machines were rusted': 'Dangling: the machines were not walking.',
  'it was noticed that the machines were rusted': "Dangling: 'it' was not walking.",
},
"The orchestra played the symphony's final movement ___ the audience rose to its feet. Which choice conforms to the conventions of Standard English?": {
  ',': 'A comma alone between two independent clauses is a comma splice.',
  ' and,': "The comma belongs before 'and'.",
  ';and': "Needs a space, and a semicolon is not used with 'and' here.",
},
'Marie Curie, ___ won Nobel Prizes in both physics and chemistry, remains a model for young scientists. Which choice conforms to the conventions of Standard English?': {
  'whom': "'whom' is an object form; Curie is the subject of 'won'.",
  'which': "'which' is for things, not people.",
  'whose': "'whose' shows possession.",
},
'The company announced ___ quarterly results on Tuesday. Which choice conforms to the conventions of Standard English?': {
  "it's": "'it's' means 'it is'.",
  'their': "'company' is singular, so 'its', not 'their'.",
  "its'": "'its'' is not a word.",
},
'Two of the ___ paintings were damaged in the flood. Which choice conforms to the conventions of Standard English? (The paintings belong to one artist.)': {
  'artists': "'artists' is plural with no possession.",
  "artists'": "'artists'' is plural possessive, but there is one artist.",
  'artist': "'artist' shows no possession.",
},
'Researchers have long debated whether dinosaurs were warm-blooded. Recent studies of bone growth rings suggest that many species grew quickly, a pattern more typical of warm-blooded animals. Which choice best states the main idea?': {
  'Dinosaurs grew slowly': 'The studies suggest fast growth.',
  'Bone growth rings cannot be studied': 'The studies used growth rings.',
  'The debate about dinosaurs has ended completely': "The text says it 'suggests', not that the debate ended.",
},
'A scientist hypothesizes that a plant closes its leaves at night to reduce water loss. Which finding would most directly support this hypothesis?': {
  'The plant closes its leaves in the dark': 'Restates the behavior; does not test water loss.',
  'The plant grows in dry regions': 'Location alone does not test the cause.',
  'Other plants do not close their leaves': 'Other plants do not test this plant.',
},
'Text: "Survey respondents said they would pay more for products in recyclable packaging. Sales data, however, showed little change when recyclable options cost more." The text suggests that': {
  'recyclable packaging is cheaper': 'Not stated; recyclable options cost more.',
  'surveys are always accurate': 'The text shows a survey disagreeing with sales.',
  'people never buy recyclable products': 'Sales changed little, not to zero.',
},
'Text: "Some historians argue that the printing press caused the spread of literacy. Others note that literacy rates were already rising in some cities before printing arrived." The second sentence': {
  'repeats the first claim': 'It does not repeat the claim.',
  'proves the first claim': 'It challenges the claim.',
  'changes the topic': 'Same topic.',
},
"The chef's approach to cooking is ___: she adjusts each recipe based on what is fresh at the market that morning. Which choice completes the text with the most logical and precise word?": {
  'rigid': 'Adjusting daily is the opposite of rigid.',
  'careless': 'She chooses carefully.',
  'expensive': 'Cost is not mentioned.',
},
"The witness's account was ___, changing each time she told it, so investigators gave it little weight. Which choice completes the text with the most logical and precise word?": {
  'detailed': 'A detailed account would not change each time.',
  'credible': 'Investigators gave it little weight, so not credible.',
  'brief': 'Length is not the issue.',
},
'The two studies reached different conclusions. ___, the authors agree that more research is needed. Which choice completes the text with the most logical transition?': {
  'Therefore': 'Not a result of the different conclusions.',
  'For example': 'Not an example.',
  'Similarly': "'Similarly' signals no contrast, but agreement follows a difference.",
},
"Notes: Svalbard Global Seed Vault stores seeds from around the world. It is built inside a mountain in Norway. It protects crop diversity against disasters. The student wants to explain the vault's purpose. Which choice best does so?": {
  'The vault is in Norway.': 'Location only, not purpose.',
  'The vault is inside a mountain.': 'Location only, not purpose.',
  'Seeds come from around the world.': 'Origin, not purpose.',
},
}
