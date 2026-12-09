# Why-not rationales generated from bank8.py.
WHY = {
'If 7x + 4 = 3x + 24, what is the value of x?': {
  '4': '4x = 20 gives x = 5, not 4.',
  '7': '7 is a coefficient, not the solution; 4x = 20 gives x = 5.',
  '20': '20 is the value of 4x; divide by 4 to get 5.',
},
'A bike rental costs $12 plus $4 per hour. How much does a 5-hour rental cost?': {
  '$20': '$20 is the hourly charge alone (5 × $4); add the $12 fee.',
  '$60': 'Multiplies $12 by 5; the $12 is a one-time fee.',
  '$17': 'Adds 12 + 5; the cost is 12 + 4(5) = $32.',
},
'What is 3/8 written as a percent?': {
  '38%': 'Rounds; 3 ÷ 8 = 0.375 exactly, or 37.5%.',
  '3.8%': 'Misplaces the decimal: 0.375 = 37.5%.',
  '62.5%': '62.5% is 5/8, the part left over.',
},
'Which is equivalent to 5x − 2(x − 6)?': {
  '3x − 12': 'Sign error: −2 × −6 = +12.',
  '7x − 12': 'Adds 5x + 2x; it should be 5x − 2x = 3x.',
  '3x − 6': '−2 × −6 is +12, not −6.',
},
'A rectangle has area 54 and width 6. What is its perimeter?': {
  '15': '15 is half the perimeter (9 + 6).',
  '60': '60 doubles the perimeter.',
  '24': 'The length is 54 ÷ 6 = 9, so the perimeter is 2(9 + 6) = 30, not 24.',
},
'If y = 4x − 3, what is y when x = −2?': {
  '−5': 'Adds 3 instead of subtracting: 4(−2) − 3 = −11.',
  '5': 'Uses x = 2 instead of −2.',
  '11': 'Sign error; 4(−2) − 3 = −11.',
},
'What is the mean of 12, 15, 18, 21 and 24?': {
  '15': '15 is the second value, not the mean.',
  '21': '21 is the fourth value.',
  '90': '90 is the sum; divide by 5 to get 18.',
},
'The ratio of cats to dogs at a shelter is 2:3. There are 18 dogs. How many cats are there?': {
  '27': 'Inverts the ratio: 18 × 3/2 = 27.',
  '6': 'There are 2 cats for every 3 dogs; 18 dogs is 6 groups, so 12 cats. 6 is the number of groups.',
  '9': '9 is half of 18; the ratio is 2:3, not 1:2.',
},
'What is the y-intercept of y = −5x + 8?': {
  '−5': '−5 is the slope.',
  '5': '5 is not part of the intercept; the intercept is the constant 8.',
  '−8': 'Sign error: the constant is +8.',
},
'Solve 3(x − 2) = 15.': {
  '3': 'x = 3 gives 3(1) = 3, not 15.',
  '5': '5 is x − 2, not x.',
  '9': 'x = 9 gives 3(7) = 21, not 15.',
},
'A line has slope 3 and passes through (2, 5). What is its equation?': {
  'y = 3x + 5': "Uses the point's y-value as the intercept; 5 = 3(2) + b gives b = −1.",
  'y = 3x + 1': 'Sign error: b = 5 − 6 = −1.',
  'y = 3x − 5': '5 = 3(2) + b gives b = −1, not −5.',
},
'Which of the following is equivalent to (2x³)²?': {
  '2x⁶': 'Forgets to square the coefficient 2.',
  '4x⁵': 'Adds exponents 3 + 2; a power of a power multiplies: x³ˣ² = x⁶.',
  '2x⁹': 'Wrong coefficient and exponent: 2² = 4 and 3 × 2 = 6.',
},
"A phone's price dropped from $500 to $425. By what percent did it decrease?": {
  '75%': '75 is the drop in dollars, not the percent; 75/500 = 15%.',
  '17.6%': 'Divides 75 by 425 (the new price); percent decrease uses the original $500.',
  '85%': '85% is the share remaining, not the decrease.',
},
'If x² = 81 and x < 0, what is x?': {
  '9': 'x < 0, so x must be negative.',
  '−81': '−81 is −x², not x.',
  '±9': 'x < 0 rules out +9.',
},
'How many solutions does x² + 4 = 0 have in the real numbers?': {
  'One': 'x² = −4 has no real solution, not one.',
  'Two': 'x² = −4 has no real solutions.',
  'Infinitely many': 'x² = −4 has no real solutions.',
},
'A triangle has sides 6, 8 and 10. What is its area?': {
  '48': '48 is base × height without halving.',
  '30': '30 is not the area; (1/2)(6)(8) = 24.',
  '40': '40 is not the area; (1/2)(6)(8) = 24.',
},
'If f(x) = (x − 3)², what is f(1)?': {
  '−4': 'A square cannot be negative: (1 − 3)² = 4.',
  '2': 'Forgets to square −2.',
  '16': 'Squares 4 instead of 1 − 3 = −2.',
},
'A store sells apples at 3 for $2. How much do 12 apples cost?': {
  '$6': '12 apples is 4 groups of 3, so 4 × $2 = $8, not $6.',
  '$24': 'Multiplies 12 × $2; that prices each apple at $2.',
  '$4': '$4 is the cost of 6 apples.',
},
'The graph of y = x² + 6x + 5 crosses the x-axis at which points?': {
  'x = 1 and x = 5': 'Sign error: x² + 6x + 5 = (x + 1)(x + 5), so the zeros are −1 and −5.',
  'x = −1 and x = 5': 'Mixed signs; both zeros are negative.',
  'x = 1 and x = −5': 'Mixed signs; both zeros are negative.',
},
'For what value of b does 2x + b = 2x − 7 have infinitely many solutions?': {
  '7': 'Sign error: the sides match only when b = −7.',
  '0': 'b = 0 gives 0 = −7, no solution.',
  '2': 'b = 2 gives 2 = −7, no solution.',
},
'The system y = 2x + 3 and 4x − 2y = −6 has how many solutions?': {
  'None': "The second equation rewrites as y = 2x + 3, the same line, so it is not 'none'.",
  'Exactly one': 'They are the same line, so not exactly one.',
  'Exactly two': 'Two lines cannot cross in exactly two points.',
},
'If 9^x = 27, what is x?': {
  '3': '9³ is far more than 27; 3^(2x) = 3³ gives x = 3/2.',
  '2/3': 'Inverted: 2x = 3, not 3x = 2.',
  '1/3': '9^(1/3) is not 27.',
},
'A quadratic has zeros at x = −2 and x = 6. What is the x-coordinate of its vertex?': {
  '4': "4 is half the distance between the zeros, not the vertex's position; the vertex is at (−2 + 6)/2 = 2.",
  '−2': '−2 is a zero, not the vertex.',
  '6': '6 is a zero, not the vertex.',
},
'If (x + a)² = x² + 10x + 25, what is a?': {
  '10': '10 is 2a, so a = 5.',
  '25': '25 is a², so a = 5.',
  '2.5': 'Divides 5 in half again; 2a = 10 gives a = 5.',
},
'In a circle, a central angle of 45° intercepts an arc of length 3π. What is the radius?': {
  '6': '45° is 1/8 of the circle, so 2πr/8 = 3π gives r = 12; r = 6 would give an arc of 1.5π.',
  '24': '24 is the diameter; the radius is 12.',
  '3': "3 uses the arc length's coefficient alone.",
},
'What is the value of k if the point (k, 4) lies on the line 3x − 2y = 7?': {
  '1/3': 'k = 1/3 gives 1 − 8 = −7, not 7.',
  '−5': 'Sign error: 3k = 15, so k = 5.',
  '3': '3(3) − 8 = 1, not 7.',
},
"A survey of a random sample of 250 residents found 40% favor a new park. Which is the best estimate of how many of the town's 12,000 residents favor it?": {
  '100': '100 is 40% of the sample of 250, not the town.',
  '7,200': '7,200 is the 60% who do not favor it.',
  '480': 'Misplaces a digit: 40% of 12,000 is 4,800.',
},
'The function f(x) = 3(2)^x. What is f(4) ÷ f(2)?': {
  '2': 'f(4)/f(2) = 2^(4 − 2) = 4, not 2.',
  '8': '8 is 2³; the exponents differ by 2.',
  '12': '12 is f(2), not the ratio.',
},
'A data set has a mean of 30. Each value is decreased by 5. What is the new mean?': {
  '30': 'Subtracting 5 from every value lowers the mean by 5.',
  '35': 'The mean goes down, not up.',
  '6': 'Divides 30 by 5; subtracting 5 from each value lowers the mean by 5.',
},
'Which describes the relationship between x and y if y = 5/x?': {
  'y varies directly with x': 'Direct variation is y = kx.',
  'y is exponential in x': 'Exponential would have x in an exponent.',
  'y is constant': 'y changes as x changes.',
},
'In right triangle PQR with right angle at R, PQ = 17 and QR = 8. What is cos Q?': {
  '15/17': '15/17 is sin Q (opposite PR = 15 over hypotenuse).',
  '8/15': '8/15 is QR/PR, cotangent of Q, not cosine.',
  '17/8': 'Inverted; cosine is adjacent/hypotenuse, 8/17.',
},
'If 2x − 3y = 12 and 4x − 6y = k has no solution, which could k be?': {
  '24': 'Doubling the first equation gives 4x − 6y = 24, so k = 24 makes the same line (infinitely many solutions).',
  '48 ÷ 2': '48 ÷ 2 = 24, which gives the same line.',
  '2 × 12': '2 × 12 = 24, which gives the same line.',
},
'The expression x² − 6x + c is a perfect square trinomial. What is c?': {
  '36': '36 is 6²; c is (6/2)² = 9.',
  '−9': 'A perfect square needs +9.',
  '3': '3 is half of 6, not its square.',
},
'A cylinder has volume 72π and height 8. What is its radius?': {
  '9': '9 is r²; r = 3.',
  '6': 'r = 6 gives π(36)(8) = 288π, not 72π.',
  '√8': 'Takes the square root of the height.',
},
'If a and b are positive and a² − b² = 33 and a + b = 11, what is a − b?': {
  '22': '22 is 2 × 11; a − b = 33 ÷ 11 = 3.',
  '11': '11 is a + b.',
  '33': '33 is a² − b².',
},
'What is the sum of the solutions of |2x − 4| = 10?': {
  '7': '7 is one solution; the other is −3, so the sum is 4.',
  '−3': '−3 is one solution; the other is 7.',
  '10': '10 is the right side, not the sum.',
},
'A sequence starts at 5 and each term is 3 times the one before. What is the 5th term?': {
  '135': '135 is the 4th term (5, 15, 45, 135, 405).',
  '1,215': '1,215 is the 6th term.',
  '45': '45 is the 3rd term.',
},
'If the graph of y = f(x) is shifted down 4 units, which equation describes the new graph?': {
  'y = f(x − 4)': 'f(x − 4) shifts right 4.',
  'y = f(x + 4)': 'f(x + 4) shifts left 4.',
  'y = f(x) + 4': '+ 4 shifts up, not down.',
},
"Two similar cylinders have heights 3 and 6. The smaller has volume 20. What is the larger's volume?": {
  '40': 'Doubles only; volume scales by 2³ = 8.',
  '80': 'Scales by 4 (the square); volume scales by the cube.',
  '120': 'Scales by 6; volume scales by 2³ = 8.',
},
'A line makes a 45° angle with the positive x-axis. What is its slope?': {
  '0': 'Slope 0 is a horizontal line.',
  '√2': '√2 is not tan 45°; tan 45° = 1.',
  'Undefined': 'Undefined slope is a vertical line.',
},
'The equation h = −5t² + 20t + 1 gives height in meters. What is the maximum height?': {
  '20 m': 'Leaves out the starting height 1: −20 + 40 + 1 = 21.',
  '16 m': '16 is not the maximum; at t = 2 the height is 21.',
  '41 m': 'Adds instead of subtracts; h(2) = −20 + 40 + 1 = 21.',
},
'If 3 ≤ x ≤ 7 and 2 ≤ y ≤ 5, what is the greatest possible value of x − y?': {
  '2': '2 uses 7 − 5; take the largest x and smallest y: 7 − 2 = 5.',
  '4': '4 uses 7 − 3; the smallest y is 2.',
  '9': '9 adds; x − y is greatest at 7 − 2 = 5.',
},
'A median of 5 values is 12, and every value is a different whole number. Which must be true?': {
  'The mean is 12': 'The mean depends on the other values.',
  'The range is 12': 'The range can be any size.',
  'All values are less than 12': 'Two values must be greater than 12.',
},
'Which equation has solutions x = 4 and x = −1/2?': {
  '(x + 4)(2x − 1) = 0': 'Gives zeros −4 and 1/2.',
  '(x − 4)(x + 2) = 0': 'Gives zeros 4 and −2.',
  '(x + 4)(x − 1/2) = 0': 'Gives zeros −4 and 1/2.',
},
'What is the remainder when 2x³ − x + 4 is divided by x − 1?': {
  '3': 'p(1) = 2 − 1 + 4 = 5, not 3.',
  '4': '4 is the constant term only.',
  '7': 'p(1) = 2 − 1 + 4 = 5, not 7.',
},
'An angle is inscribed in a semicircle. What is its measure?': {
  '180°': '180° is the arc; the inscribed angle is half, 90°.',
  '45°': 'Half of 90°.',
  '60°': 'An angle in a semicircle is always 90°.',
},
'A random sample shows a margin of error of ±3%. If the sample size is quadrupled (other things equal), the margin of error will be about': {
  '±0.75%': 'Margin shrinks by √4 = 2, not 4.',
  '±6%': 'A larger sample lowers the margin.',
  '±3%': 'A larger sample lowers the margin of error.',
},
'If 1/x + 1/(2x) = 1/4, what is x?': {
  '4': 'x = 4 gives 1/4 + 1/8 = 3/8, not 1/4.',
  '3': 'x = 3 gives 1/3 + 1/6 = 1/2.',
  '8': 'x = 8 gives 1/8 + 1/16 = 3/16.',
},
'The point (3, −4) is reflected across the y-axis. What are the new coordinates?': {
  '(3, 4)': '(3, 4) is a reflection across the x-axis.',
  '(−3, 4)': '(−3, 4) reflects across both axes.',
  '(−4, 3)': '(−4, 3) swaps the coordinates.',
},
'How many integers satisfy −3 < 2x + 1 ≤ 9?': {
  '5': '−2 < x ≤ 4 gives −1, 0, 1, 2, 3, 4: six integers, not five.',
  '7': 'Counts −2, which is not included.',
  '4': 'Too few; there are six integers.',
},
"The committee's report, along with several supporting documents, ___ released yesterday. Which choice conforms to the conventions of Standard English?": {
  'were': "The subject is 'report' (singular); 'along with' does not make it plural.",
  'are': 'Plural and present.',
  'have been': "Plural, and 'yesterday' needs the simple past.",
},
'Hundreds of volunteers arrived early ___ by noon, the beach was clean. Which choice conforms to the conventions of Standard English?': {
  ', ': 'A comma alone between two independent clauses is a comma splice.',
  ' ': 'No punctuation makes a run-on.',
  ': and': "': and' is not standard.",
},
'The mountain town is known for three things ___ its hot springs, its festivals and its bakery. Which choice conforms to the conventions of Standard English?': {
  '; ': 'A semicolon cannot introduce a list.',
  ', ': 'A comma does not introduce a list after a complete clause.',
  ' ': 'The list needs a colon.',
},
'Neither the instructions nor the diagram ___ clear enough for the students. Which choice conforms to the conventions of Standard English?': {
  'were': "With 'neither... nor', the verb agrees with the nearer subject 'diagram' (singular).",
  'are': 'Plural and present.',
  'have been': 'Plural.',
},
"The poet's newest collection explores memory, ___ it also experiments with unusual forms. Which choice conforms to the conventions of Standard English?": {
  '': 'No conjunction makes a comma splice.',
  'it': "'it' makes a comma splice.",
  'so it': "'so' signals a result that is not there.",
},
'Tired after the long hike, ___. Which choice conforms to the conventions of Standard English?': {
  'sleep came quickly to the campers': 'Dangling: sleep was not tired.',
  'the tents were set up quickly': 'Dangling: the tents were not tired.',
  'it was easy to fall asleep': "Dangling: 'it' was not tired.",
},
'Researchers studied coral reefs in Belize, Fiji ___ Indonesia. Which choice conforms to the conventions of Standard English?': {
  '; and': 'A semicolon is not used in a simple list.',
  ': and': 'A colon is not used before the last list item.',
  ' and,': "The comma goes before 'and'.",
},
"Rosalind Franklin's X-ray images ___ key evidence for the structure of DNA. Which choice conforms to the conventions of Standard English?": {
  'providing': "'providing' cannot be the main verb.",
  'to provide': "'to provide' cannot be the main verb.",
  'having provided': "'having provided' cannot be the main verb.",
},
'The engineers tested the new material in extreme cold. ___, it remained flexible at temperatures far below freezing. Which choice completes the text with the most logical transition?': {
  'Therefore': 'Not a result of testing; staying flexible is the surprising finding.',
  'Similarly': 'Nothing similar comes before.',
  'For instance': 'Not an example.',
},
"Some critics praised the album's lyrics. ___, others found the music repetitive. Which choice completes the text with the most logical transition?": {
  'Moreover': "'Moreover' adds a similar point, but this one contrasts.",
  'Consequently': 'Not a result.',
  'For example': 'Not an example.',
},
'The city added bus lanes on its busiest roads. ___, average commute times on those routes fell by eight minutes. Which choice completes the text with the most logical transition?': {
  'Nevertheless': 'No contrast: shorter commutes follow from the new lanes.',
  'In contrast': 'No contrast.',
  'Likewise': 'No similarity is drawn.',
},
'Many desert plants store water in thick stems. ___, the saguaro cactus can expand its stem like an accordion after rain. Which choice completes the text with the most logical transition?': {
  'However': 'No contrast: the saguaro is an example.',
  'Instead': 'Nothing is replaced.',
  'Nonetheless': 'No contrast.',
},
"The historian's account was ___, citing letters, diaries and official records for nearly every claim. Which choice completes the text with the most logical and precise word?": {
  'careless': 'Citing sources for nearly every claim is careful, not careless.',
  'brief': 'Thoroughness, not length, is shown.',
  'speculative': 'Citing records is the opposite of speculative.',
},
"Because the evidence was only ___, the jury could not be certain of the defendant's guilt. Which choice completes the text with the most logical and precise word?": {
  'conclusive': 'Conclusive evidence would make the jury certain.',
  'overwhelming': 'Overwhelming evidence would make the jury certain.',
  'eyewitness': "Eyewitness evidence is direct, which does not fit 'only'.",
},
'The new policy was meant to ___ traffic congestion, but some residents worried it would only shift cars to side streets. Which choice completes the text with the most logical and precise word?': {
  'worsen': 'The policy was meant to reduce congestion.',
  'celebrate': 'Policies do not celebrate congestion.',
  'measure': 'The aim was to reduce, not measure.',
},
'Her reply was so ___ that no one could tell whether she supported the plan. Which choice completes the text with the most logical and precise word?': {
  'enthusiastic': 'An enthusiastic reply would show support.',
  'blunt': 'A blunt reply would be clear.',
  'hostile': 'A hostile reply would show opposition.',
},
'Text: "For years, scientists assumed that plants grew toward light only because of chemical signals in the stem. Recent work shows that some plants also respond to light sensed in their roots." The text mainly serves to': {
  'argue that plants do not need light': 'The text does not say plants do not need light.',
  'explain how to grow plants indoors': 'No growing instructions.',
  'reject all earlier research on plants': 'It adds to earlier research; it does not reject it.',
},
'Text: "The violinist practiced the same eight bars for an hour, slowing them down, speeding them up, playing them with her eyes closed." The text mainly emphasizes the violinist\'s': {
  'dislike of practice': 'Practicing an hour shows dedication, not dislike.',
  'lack of skill': 'Repetition shows effort, not lack of skill.',
  'preference for new music': 'She repeats the same passage.',
},
'Text 1: "Remote work boosts productivity by eliminating commutes and office distractions." Text 2: "Studies show productivity effects of remote work vary widely, depending on the task and how teams communicate." How would the author of Text 2 most likely respond to Text 1?': {
  'By agreeing that remote work always raises productivity': 'Text 2 says the effects vary.',
  'By claiming offices have no distractions': 'Text 2 does not discuss office distractions.',
  'By arguing that commutes are productive': 'Text 2 does not discuss commutes.',
},
"A researcher claims that a school's new reading program raised scores. Which finding would most directly support this claim?": {
  "Students liked the program's books": 'Liking books does not show higher scores.',
  'The program was expensive': 'Cost does not show results.',
  'Scores rose at all schools in the state equally': 'Equal rises everywhere would weaken the claim.',
},
'A biologist hypothesizes that a bird species sings louder in cities because of traffic noise. Which finding would most directly support the hypothesis?': {
  'City birds are larger': 'Size is unrelated to song volume.',
  'Birds sing in the morning': 'Time of day does not test noise.',
  'Some birds live in forests': 'Forest birds do not test noise in the city.',
},
'Table: Library visits — 2019: 52,000; 2020: 18,000; 2021: 31,000; 2022: 47,000. Which statement is supported by the table?': {
  'Visits rose every year': 'Visits fell in 2020.',
  'Visits were highest in 2022': '2019 (52,000) was higher than 2022 (47,000).',
  'Visits were lowest in 2019': '2019 was highest; 2020 was lowest.',
},
'Notes: The James Webb Space Telescope launched in 2021. It observes in infrared light. Infrared lets it see through dust and observe very distant galaxies. The student wants to explain why the telescope uses infrared. Which choice best does so?': {
  'The James Webb Space Telescope launched in 2021.': 'Gives the date only, not the reason.',
  'Infrared is a type of light.': 'Does not explain the reason.',
  'Galaxies are very distant.': 'Does not explain why infrared is used.',
},
"Notes: Wangari Maathai founded the Green Belt Movement in 1977. The group planted over 30 million trees in Kenya. She won the Nobel Peace Prize in 2004. The student wants to emphasize the movement's impact. Which choice best does so?": {
  'Wangari Maathai was born in Kenya.': 'Birthplace does not show impact.',
  'The Green Belt Movement began in 1977.': 'A date does not show impact.',
  'Maathai won a prize in 2004.': "The prize is not the movement's impact.",
},
'Text: "The old map, faded and torn, still showed the route the explorers had taken — a thin line winding between mountains no one had named." The phrase \'mountains no one had named\' mainly suggests that the region was': {
  'well mapped': 'Unnamed mountains suggest the area was not well mapped.',
  'densely populated': 'Nothing suggests people lived there.',
  'flat': 'Mountains are not flat.',
},
'Text: "Her garden was less a hobby than an argument — every row of native plants a rebuttal to the neighborhood\'s perfect lawns." The metaphor of an \'argument\' suggests the garden': {
  'was poorly planned': 'Nothing suggests poor planning.',
  'was a source of conflict with family': 'Family is not mentioned.',
  'was used for scientific debate': "The 'argument' is a metaphor, not science.",
},
'Text: "The senator\'s proposal met with fierce opposition, yet it passed by a single vote." As used in the text, \'met with\' most nearly means': {
  'scheduled': "'met with' here means encountered.",
  'greeted politely': 'Not greeted politely; the opposition was fierce.',
  'joined': 'Not joined.',
},
'Text: "The study\'s design was sound, but its sample was too narrow to support broad conclusions." As used in the text, \'sound\' most nearly means': {
  'noisy': "'sound' here means well-reasoned, not noisy.",
  'asleep': "Not asleep ('sound asleep' is another sense).",
  'musical': 'Not musical.',
},
'Text: "Coral reefs cover less than 1% of the ocean floor but support about a quarter of marine species." This sentence mainly emphasizes': {
  "the ocean's depth": 'Depth is not mentioned.',
  'the number of fish species': 'Gives a share, not a count.',
  'the location of reefs': 'No location is given.',
},
'Text: "Early critics dismissed the painter\'s work as unfinished. Today, her loose brushstrokes are seen as a deliberate break from tradition." The text mainly': {
  'argues that the painter was careless': 'The text says the style was deliberate.',
  'describes how to paint': 'No instructions.',
  "lists the painter's works": 'No works are listed.',
},
'Text: "Bees returning to the hive perform a \'waggle dance.\' The dance\'s angle indicates direction, and its length indicates distance." Based on the text, a bee that performs a much longer waggle than usual most likely found food that is': {
  'closer': 'The text says length indicates distance, so a longer waggle means farther.',
  'sweeter': 'Longer means farther, not closer.',
  'in the shade': 'Sweetness is not signaled by length.',
},
'Text: "Although fireflies glow to attract mates, some predatory fireflies mimic other species\' flashes to lure them in." The text suggests that the predatory fireflies': {
  'never produce light': 'They flash, so they do produce light.',
  'glow only to attract mates': 'They also glow to lure prey.',
  'are harmless': 'They prey on other fireflies.',
},
'Text: "The town council postponed the vote, citing the need for more public input." A student claims the council wanted to hear from residents. Which quotation best supports the claim?': {
  '"The town council"': 'Names the council, not its reason.',
  '"postponed the vote"': 'Says what happened, not why.',
  '"The town"': 'Names the place only.',
},
"The film's soundtrack, which features several local musicians ___ been nominated for an award. Which choice conforms to the conventions of Standard English?": {
  ' has': 'The relative clause needs a closing comma.',
  ', have': "Plural; 'soundtrack' is singular.",
  '; has': 'A semicolon cannot separate a subject from its verb.',
},
'Each spring, the river floods its banks ___ farmers rely on the rich soil it leaves behind. Which choice conforms to the conventions of Standard English?': {
  ',': 'Comma splice.',
  ' and,': "The comma goes before 'and'.",
  ': and': "': and' is not standard.",
},
'The architect ___ designs blend modern materials with traditional forms, spoke at the conference. Which choice conforms to the conventions of Standard English?': {
  ' whose': 'The clause needs a comma before it.',
  ", who's": "'who's' means 'who is'.",
  ', which': "'which' is for things, not people.",
},
"The museum's collection ___ more than 10,000 artifacts from around the world. Which choice conforms to the conventions of Standard English?": {
  'include': "'collection' is singular.",
  'including': "'including' cannot be the main verb.",
  'have included': 'Plural.',
},
'Before the museum opened its new wing, curators ___ every artifact twice. Which choice conforms to the conventions of Standard English?': {
  'catalogue': 'Present tense does not fit an earlier past action.',
  'have catalogued': 'Present perfect does not fit before a past event.',
  'are cataloguing': 'Present progressive does not fit.',
},
'The data suggest that sleep improves memory ___ more research is needed to confirm the effect in older adults. Which choice conforms to the conventions of Standard English?': {
  ' but,': "The comma goes before 'but'.",
  '; but,': "A semicolon and 'but,' together are not standard.",
  ', but,': "No comma follows 'but'.",
},
"A student wrote: 'The reason the bridge closed was because of ice.' Which revision is clearest and most concise?": {
  'The reason the bridge closed was due to the fact of ice.': 'Wordy and redundant.',
  'Because of ice was the reason the bridge closed.': 'Awkward and redundant.',
  'The bridge closed, the reason being because of ice.': 'Wordy and redundant.',
},
'Text: "Few people noticed the small notebook on the bench, but the scientist who found it realized at once that its sketches described a species no one had recorded." The text mainly conveys the scientist\'s': {
  'lack of interest': "She 'realized at once', so she was interested.",
  'confusion about the sketches': 'She understood the sketches.',
  'plan to sell the notebook': 'Selling is not mentioned.',
},
"A student claims that a city's new park increased nearby small-business sales. Which finding would most weaken the claim?": {
  'Customers said they liked the park': 'Liking the park does not test sales.',
  'The park opened in spring': 'Opening time does not test sales.',
  'More people walked in the park on weekends': 'Walking does not show sales.',
},
'Text: "Many assume that sharks must keep swimming to breathe. In fact, some species, such as nurse sharks, can rest on the seafloor and pump water over their gills." The text primarily': {
  'argues that sharks cannot breathe': 'It says some sharks can breathe while resting.',
  'describes how to keep sharks as pets': 'No pet advice.',
  'explains why sharks are dangerous': 'Danger is not discussed.',
},
'The planning committee could not reach a decision; ___, it scheduled another meeting for next week. Which choice completes the text with the most logical transition?': {
  'for example': 'Not an example.',
  'nevertheless': 'No contrast.',
  'similarly': 'No similarity.',
},
"The author's first novel sold poorly. Her second, ___, became a bestseller within months. Which choice completes the text with the most logical transition?": {
  'for instance': 'Not an example.',
  'as a result': 'Not a result.',
  'similarly': 'The novels differ, so not similar.',
},
"The scientist's conclusions were ___: she acknowledged several limitations and called for further study. Which choice completes the text with the most logical and precise word?": {
  'definitive': 'She acknowledged limits, so not definitive.',
  'careless': 'Careful, not careless.',
  'exaggerated': 'The opposite of exaggerated.',
},
'The documentary presents a ___ view of the conflict, giving weight to the perspectives of all sides. Which choice completes the text with the most logical and precise word?': {
  'one-sided': 'All sides get weight, so not one-sided.',
  'hostile': 'Not hostile.',
  'trivial': 'Not trivial.',
},
'Text: "The economist warned that the recovery, while real, was fragile: a single shock to energy prices could reverse months of progress." As used in the text, \'fragile\' most nearly means': {
  'made of glass': "Here 'fragile' is figurative, not glass.",
  'very large': 'Not about size.',
  'permanent': 'The opposite of permanent.',
},
'Text: "In her later essays, the critic grew more generous, praising writers she had once dismissed." The text suggests that the critic\'s views': {
  'remained the same': 'Her views changed.',
  'were always negative': 'She grew more generous.',
  'focused only on poetry': 'Poetry is not mentioned.',
},
'Notes: The axolotl is a salamander from Mexico. It can regrow limbs, parts of its heart and even parts of its brain. Scientists study it to learn about tissue repair. The student wants to explain why scientists study the axolotl. Which choice best does so?': {
  'The axolotl is from Mexico.': 'Origin, not why it is studied.',
  'The axolotl is a salamander.': 'Classification, not why it is studied.',
  'Some animals can regrow limbs.': 'Too general, and does not give the reason.',
},
}
