# Why-not rationales generated from bank9.py.
WHY = {
'If 9x − 5 = 4x + 30, what is the value of x?': {
  '5': '5x = 35 gives x = 7; 5 is the coefficient of x after combining.',
  '35': '35 is the value of 5x; divide by 5.',
  '6': 'x = 6 gives 49 on the left and 54 on the right.',
},
'A gym charges a $25 sign-up fee plus $15 per month. What is the total cost for 8 months?': {
  '$120': '$120 leaves out the $25 sign-up fee.',
  '$200': '$200 multiplies the fee too: 8 × $25.',
  '$135': '$135 is an arithmetic slip; 25 + 15(8) = 145.',
},
'What is 7/20 written as a decimal?': {
  '0.7': '0.7 is 7/10, not 7/20.',
  '0.035': 'Misplaces the decimal: 7 ÷ 20 = 0.35.',
  '2.86': '2.86 is 20 ÷ 7, inverted.',
},
'Which expression is equivalent to 4(2x − 3) − 5x?': {
  '3x − 3': 'Distributes 4 only to 2x: 4(−3) = −12, not −3.',
  '13x − 12': 'Adds 8x + 5x; it should be 8x − 5x.',
  '3x + 12': 'Sign error: 4 × (−3) = −12.',
},
'A square has a perimeter of 36. What is its area?': {
  '36': '36 is the perimeter; each side is 9, so the area is 81.',
  '144': 'Uses 12 as the side.',
  '9': '9 is the side length, not the area.',
},
'If g(x) = 3x² − 2, what is g(−3)?': {
  '−29': 'Squaring −3 gives +9, so 3(9) − 2 = 25, not −29.',
  '29': 'Adds 2 instead of subtracting it.',
  '16': '16 is 2(9) − 2; the coefficient is 3, so 3(9) − 2 = 25.',
},
'A recipe uses 3 cups of flour for every 2 cups of sugar. How many cups of flour are needed with 10 cups of sugar?': {
  '13': 'Adds 3 to 10 instead of scaling by 3/2.',
  '20': 'Uses the ratio 2:1.',
  '6.7': 'Inverts the ratio: 10 × 2/3 ≈ 6.7.',
},
'What is the slope of the line y = −4x + 9?': {
  '9': '9 is the y-intercept.',
  '4': 'Sign error.',
  '−9': 'That is the negative of the intercept.',
},
'What is 30% of 250?': {
  '7.5': 'Misplaces the decimal: 0.30 × 250 = 75.',
  '83.3': '83.3 is 250 ÷ 3.',
  '750': '750 is 3 × 250.',
},
'Which point lies on the line y = 2x − 5?': {
  '(3, 4)': '2(3) − 5 = 1, not 4 (swapped coordinates).',
  '(0, 5)': '2(0) − 5 = −5, not 5.',
  '(2, 1)': '2(2) − 5 = −1, not 1.',
},
'If 3(x + 4) = 2x + 19, what is x?': {
  '15': '15 comes from forgetting to distribute 3 to 4.',
  '5': 'x = 5 gives 27 = 29, false.',
  '31': '31 adds 19 + 12.',
},
"A phone plan's cost is C = 0.10m + 20, where m is minutes. What does 20 represent?": {
  'The cost per minute': '0.10 is the cost per minute.',
  'The number of minutes': 'm is the number of minutes.',
  'The total cost': 'C is the total cost.',
},
'The table shows x = 1, 2, 3 with y = 5, 8, 11. Which equation fits?': {
  'y = 2x + 3': 'y = 2x + 3 gives 5 at x = 1 but 7 at x = 2, not 8.',
  'y = 5x': 'y = 5x gives 10 at x = 2, not 8.',
  'y = x + 4': 'y = x + 4 gives 6 at x = 2, not 8.',
},
'Which system has exactly one solution?': {
  'y = 2x + 1 and y = 2x − 3': 'Same slope, different intercepts: parallel lines, no solution.',
  'y = 2x + 1 and 2y = 4x + 2': '2y = 4x + 2 is the same line: infinitely many solutions.',
  'y = 3 and y = 5': 'Two different horizontal lines never meet.',
},
'A store marks up a $60 item by 35%. What is the new price?': {
  '$95': '$95 adds 35 to 60 instead of 35% of 60.',
  '$21': '$21 is the markup alone.',
  '$75': '$75 uses 25%.',
},
'What is the solution set of x² = 49?': {
  'x = 7 only': 'Leaves out −7; (−7)² = 49 too.',
  'x = 24.5': 'Divides 49 by 2 instead of taking the square root.',
  'x = −7 only': 'Leaves out +7.',
},
'If 2x + y = 11 and x − y = 1, what is x?': {
  '3': 'Adding the equations gives 3x = 12, so x = 4, not 3.',
  '5': '3x = 12 gives x = 4, not 5.',
  '6': 'x = 6 gives y = 5 from the second equation, but 2(6) + 5 = 17 ≠ 11.',
},
'A circle has a circumference of 18π. What is its radius?': {
  '18': '18 is the diameter; the radius is 9.',
  '3': '3 is √9; the radius is 9.',
  '81': '81 is r².',
},
'Which expression equals (3x²)(4x³)?': {
  '7x⁵': 'Adds the coefficients 3 + 4; multiply them.',
  '12x⁶': 'Multiplies the exponents 2 × 3; add them.',
  '7x⁶': 'Adds coefficients and multiplies exponents.',
},
'A survey of 400 students found 140 walk to school. What percent walk?': {
  '14%': '14% misplaces the decimal; 140/400 = 0.35 = 35%.',
  '40%': '140/400 is 0.35, not 0.40.',
  '28%': '28% is 140/500.',
},
'What is the vertex of y = (x − 4)² + 3?': {
  '(−4, 3)': 'Sign error: (x − 4) gives x = 4.',
  '(4, −3)': 'Sign error: + 3 gives y = 3.',
  '(3, 4)': 'Swaps the coordinates.',
},
'If 5^(x) = 125, what is x?': {
  '25': '25 is 5²; 5³ = 125.',
  '5': '5 is the base, not the exponent.',
  '4': '5⁴ = 625, not 125.',
},
'For what value of k does the system 3x + 2y = 7 and 6x + ky = 14 have infinitely many solutions?': {
  '2': 'k = 2 gives a different slope from the first equation, so one solution.',
  '7': '7 is the constant of the first equation.',
  '−4': 'Sign error: doubling 2y gives 4y.',
},
'A population of 2,000 bacteria doubles every 3 hours. How many are there after 12 hours?': {
  '16,000': '16,000 is after 9 hours (three doublings); 12 hours has four.',
  '8,000': '8,000 is after 6 hours.',
  '24,000': '24,000 adds instead of doubling.',
},
'Which is equivalent to (x² − 16)/(x − 4) for x ≠ 4?': {
  'x − 4': 'x² − 16 = (x − 4)(x + 4); after cancelling, x + 4 remains.',
  'x² − 4': 'Divides only the 16 by 4.',
  'x + 16': 'Not a valid simplification.',
},
"The function f(x) = 500(0.9)^t models a car's value in hundreds of dollars after t years. By what percent does the value fall each year?": {
  '90%': '90% is the share kept each year.',
  '9%': '0.9 means a 10% drop, not 9%.',
  '50%': '50% is not shown in the model.',
},
'In a right triangle, the side opposite angle A is 5 and the hypotenuse is 13. What is cos A?': {
  '5/13': '5/13 is sin A.',
  '5/12': '5/12 is tan A.',
  '13/12': 'Inverted, and cosine is never greater than 1.',
},
'What is the sum of the solutions of x² − 7x + 10 = 0?': {
  '10': '10 is the product of the solutions (5 × 2).',
  '−7': 'Sign error: the sum is −b/a = 7.',
  '3': '3 is the difference 5 − 2.',
},
'The mean of 5 numbers is 16. When a sixth number is added, the mean becomes 17. What is the sixth number?': {
  '17': 'The new total is 6 × 17 = 102 and the old total is 80, so 22, not 17.',
  '18': '102 − 80 = 22, not 18.',
  '102': '102 is the new total.',
},
'A line passes through (0, 6) and (3, 0). What is its equation?': {
  'y = 2x + 6': 'Sign error: the slope is (0 − 6)/(3 − 0) = −2.',
  'y = −0.5x + 6': 'Inverts the slope.',
  'y = 6x − 2': 'Swaps the slope and intercept.',
},
'If |2x − 3| = 7, what is the product of the possible values of x?': {
  '10': 'Sign error: the roots are 5 and −2, so the product is −10.',
  '3': '3 is the sum of the roots.',
  '−5': '−5 is not the product.',
},
'How many solutions does x² + 6x + 9 = 0 have?': {
  'Two': '(x + 3)² = 0 has one repeated root.',
  'None': 'x = −3 works.',
  'Infinitely many': 'A quadratic has at most two roots.',
},
'A cone has radius 6 and height 5. What is its volume?': {
  '180π': '180π forgets the 1/3.',
  '30π': '30π uses 1/6.',
  '120π': '120π uses 2/3.',
},
'If f(x) = 2x + 1 and g(x) = x², what is f(g(3))?': {
  '49': '49 is g(f(3)), the reverse order.',
  '13': '13 uses 3 × 2 = 6 instead of 3² = 9.',
  '7': '7 is f(3).',
},
'An arc subtends a central angle of 60° in a circle of radius 12. What is the arc length?': {
  '2π': '2π is 1/12 of the circumference; 60° is 1/6 of 24π, which is 4π.',
  '12π': '12π is half the circumference.',
  '24π': '24π is the whole circumference.',
},
'Which value of b makes x² + bx + 25 a perfect square trinomial with b > 0?': {
  '5': '5 is √25, but b = 2 × 5.',
  '25': '25 is the constant.',
  '50': '50 doubles 25.',
},
'A data set of 7 values has median 20. If the largest value is increased by 10, the median': {
  'becomes 30': 'The median of 7 values is the 4th value; changing only the largest leaves it the same.',
  'becomes 21.4': '21.4 adds 10 ÷ 7 as if it were a mean; the median is the middle value.',
  'cannot be found': 'It can be found; it stays 20.',
},
'If 2/(x + 1) = 3/(x − 1), what is x?': {
  '5': 'Sign error: 2x − 2 = 3x + 3 gives x = −5.',
  '1': 'x = 1 makes 3/(x − 1) undefined.',
  '−1': 'x = −1 makes 2/(x + 1) undefined.',
},
'The equation x² + y² − 6x + 4y = 12 is a circle. What is its radius?': {
  '12': '12 is the constant before completing the square.',
  '√12': 'Leaves out the 9 and 4 from completing the square.',
  '25': '25 is r²; r = 5.',
},
'A random sample of 200 voters found 58% support a measure, with a margin of error of 4 points. Which is the best conclusion?': {
  'Exactly 58% of all voters support it': 'A sample estimates the population, not exactly.',
  'At most 4% oppose it': 'The margin is about support, not opposition.',
  'The sample is too small to say anything': '200 is enough to estimate with a margin.',
},
'If 4^(x + 1) = 8^x, what is x?': {
  '1': '4² = 16, 8¹ = 8.',
  '3': '4⁴ = 256, 8³ = 512.',
  '4': '4⁵ ≠ 8⁴.',
},
'The graph of y = ax² + bx + c opens downward and has x-intercepts at −1 and 5. Where is its axis of symmetry?': {
  'x = 3': '3 is not halfway between −1 and 5.',
  'x = −2': 'Sign error.',
  'x = 4': '4 is not halfway between −1 and 5.',
},
'Two angles are supplementary. One is 40° more than three times the other. What is the smaller angle?': {
  '40°': '40 is the added amount.',
  '145°': '145° is the larger angle.',
  '50°': '50° + 190° ≠ 180°.',
},
'If sin x = cos 28° and 0° < x < 90°, what is x?': {
  '28°': 'sin 28° ≠ cos 28°.',
  '152°': '152° is not acute.',
  '90°': 'sin 90° = 1, not cos 28°.',
},
'What is the remainder when x³ − 2x + 5 is divided by x − 2?': {
  '5': '5 is the constant term only.',
  '1': 'p(2) = 8 − 4 + 5 = 9, not 1.',
  '13': 'p(2) = 8 − 4 + 5 = 9, not 13.',
},
'A tank holds 240 liters and drains at 15 liters per minute. Which equation gives the amount A left after t minutes?': {
  'A = 15t − 240': 'Starts negative at t = 0.',
  'A = 240t − 15': 'Multiplies 240 by t.',
  'A = 240 + 15t': 'Adds instead of draining.',
},
'Points A(1, 1), B(7, 1) and C(7, 9) form a triangle. What is the length of AC?': {
  '14': '14 adds the legs.',
  '8': '8 is one leg.',
  '6': '6 is the other leg.',
},
'If x > 0 and x² − 5x − 14 = 0, what is x?': {
  '2': '−2 is a root, but 2 is not; x > 0 gives 7.',
  '14': '14 is the constant.',
  '5': '5 is the coefficient of x.',
},
'A box has a square base of side s and height 2s. Its volume is 128. What is s?': {
  '8': 's = 8 gives 2(512) = 1,024.',
  '16': 's = 16 is far too large.',
  '2': 's = 2 gives 16.',
},
'If the ratio of boys to girls is 3:5 and there are 40 students, how many girls are there?': {
  '15': '15 is the number of boys.',
  '24': '24 is not 5/8 of 40.',
  '8': '8 is the number of ratio parts (3 + 5), not the number of girls.',
},
"The scientist's findings were ___: other labs repeated the experiment and obtained the same results. Which choice completes the text with the most logical and precise word?": {
  'mysterious': 'Repeated results are not mysterious.',
  'temporary': 'Nothing suggests they were temporary.',
  'controversial': 'Agreement among labs is the opposite of controversy.',
},
"Despite the storm's ___ forecast, the festival drew record crowds. Which choice completes the text with the most logical and precise word?": {
  'cheerful': "'Despite' needs a negative forecast.",
  'accurate': 'Accuracy is not the contrast.',
  'brief': 'Length is not the contrast.',
},
"The coach's speech was ___; it lasted less than a minute but motivated the whole team. Which choice completes the text with the most logical and precise word?": {
  'tedious': 'It was short, so not tedious.',
  'rambling': 'Short, so not rambling.',
  'inaudible': 'It motivated the team, so it was heard.',
},
'The new bridge ___ travel time between the two towns by nearly half. Which choice completes the text with the most logical and precise word?': {
  'invented': 'A bridge does not invent travel time.',
  'ignored': 'It changed travel time.',
  'doubled': "'by nearly half' means it shrank.",
},
"Which choice conforms to the conventions of Standard English? 'The orchestra, along with its two guest soloists, ___ on tour next month.'": {
  'go': "The subject 'orchestra' is singular.",
  'are going': 'Plural.',
  'have gone': 'Plural, and next month needs the future.',
},
"Which choice conforms to the conventions of Standard English? 'Marie Curie won two Nobel Prizes ___ one in physics and one in chemistry.'": {
  ';': 'A semicolon cannot introduce a list.',
  ', and': "'and' makes a confusing list.",
  '—and,': 'Not standard.',
},
"Which choice conforms to the conventions of Standard English? 'The city's oldest ___ built in 1802, still stands.'": {
  'library': 'The phrase needs a comma on both sides.',
  'library;': 'A semicolon cuts the subject from its verb.',
  'library:': 'A colon cuts the subject from its verb.',
},
"Which choice conforms to the conventions of Standard English? 'Each of the paintings ___ been carefully restored.'": {
  'have': "'Each' is singular.",
  'were': "'Each' is singular, and 'were' does not fit 'been'.",
  'are': "'are' does not fit with 'been'.",
},
"Which choice conforms to the conventions of Standard English? 'The researchers tested the ___ water samples from three rivers.'": {
  "team's'": 'Not a valid possessive.',
  "teams's": "The plural 'teams' takes only an apostrophe.",
  'teams': 'Missing the possessive apostrophe.',
},
"Which choice conforms to the conventions of Standard English? 'By the time the guests arrived, the chef ___ the main course.'": {
  'finishes': "Present tense does not fit 'arrived'.",
  'will finish': 'Future does not fit.',
  'has been finishing': 'Progressive does not fit an action completed before.',
},
"Which choice conforms to the conventions of Standard English? 'Coral reefs cover less than 1% of the ocean ___ they support about a quarter of marine species.'": {
  'floor yet': "A comma is needed before 'yet' joining two clauses.",
  'floor, yet,': "No comma follows 'yet'.",
  'floor; yet,': 'Not standard.',
},
"Which transition best completes the text? 'Solar panels lose efficiency in high heat. ___, engineers are testing cooling coatings.'": {
  'Similarly': 'No similarity.',
  'For example': 'Not an example.',
  'Nevertheless': 'Not a contrast.',
},
"Which transition best completes the text? 'Most deserts are hot. ___, Antarctica is classified as a desert because it receives so little precipitation.'": {
  'Therefore': 'Not a result.',
  'Likewise': 'Not a similarity.',
  'In addition': 'Not an addition.',
},
"Which transition best completes the text? 'The author's first novel sold poorly. ___, her second became a bestseller within weeks.'": {
  'As a result': 'Not a result.',
  'Similarly': 'The novels differ.',
  'For instance': 'Not an example.',
},
"Which transition best completes the text? 'Honeybees communicate through dance. ___, a 'waggle dance' tells other bees the direction of food.'": {
  'However': 'No contrast.',
  'In contrast': 'No contrast.',
  'Nonetheless': 'No contrast.',
},
"Text: 'The archaeologist noted that the pottery fragments found at the site were decorated in a style common 300 miles to the north.' Which choice best states a reasonable inference?": {
  'The site was built 300 years ago': "The text says nothing about the site's age.",
  'The pottery was made at the site with a unique local style': 'The style was common to the north, not unique.',
  'The fragments are worthless': 'Nothing suggests they are worthless.',
},
"Text: 'In a study, students who explained a lesson to a peer scored higher on a later test than students who simply reread the lesson.' Which claim does this most directly support?": {
  'Rereading always harms learning': 'Too strong: the study does not show harm.',
  'Peers teach better than teachers': 'Teachers were not compared.',
  'Tests are unreliable': 'Tests are not questioned.',
},
"Text: 'Monarch butterflies migrate up to 3,000 miles. Researchers believe they navigate using the sun's position and an internal clock.' According to the text, monarchs navigate partly by": {
  'the stars': 'The stars are not mentioned.',
  'magnetic rocks': 'Not mentioned.',
  'following other species': 'Not mentioned.',
},
"Text: 'Although the novel is set in 1920s Chicago, its themes of ambition and loneliness feel strikingly modern.' What is the main idea?": {
  'The novel is about modern Chicago': 'It is set in 1920s Chicago.',
  'The novel lacks themes': 'It has themes of ambition and loneliness.',
  'Chicago was lonely in the 1920s': 'Too literal.',
},
"Text: 'The city planted 5,000 trees in neighborhoods with little shade. Two summers later, surface temperatures there had fallen by an average of 2°C.' Which choice best describes the text's structure?": {
  'It compares two cities': 'Only one city.',
  'It argues against planting trees': 'It reports a benefit.',
  'It defines a scientific term': 'No term is defined.',
},
"A student's notes: The Great Wall was built over centuries. Its total length, including all branches, is about 21,000 km. It was meant to protect against invasions. The student wants to emphasize the wall's size. Which choice best does so?": {
  'The Great Wall was built over centuries.': 'Time, not size.',
  'The Great Wall was meant to protect against invasions.': 'Purpose, not size.',
  'The Great Wall is a famous structure.': 'Too vague.',
},
"A student's notes: Ada Lovelace (1815–1852) wrote notes on Charles Babbage's Analytical Engine. Her notes included what many consider the first computer algorithm. The student wants to explain Lovelace's significance. Which choice best does so?": {
  'Lovelace was born in 1815.': 'A birth year does not show significance.',
  'Babbage designed the Analytical Engine.': 'About Babbage.',
  'Lovelace died in 1852.': 'A death year does not show significance.',
},
"A student's notes: Kelp forests grow along cool coasts. Sea otters eat sea urchins. Urchins eat kelp. Where otters disappear, urchins multiply and kelp forests shrink. The student wants to explain why otters matter to kelp forests. Which choice best does so?": {
  'Kelp forests grow along cool coasts.': 'Location only.',
  'Sea otters live in the ocean.': 'Too vague.',
  'Urchins eat kelp.': 'Leaves out otters.',
},
"Text: 'Some critics dismissed the architect's glass museum as a passing fad. Decades later, it is one of the city's most visited landmarks.' The text suggests that the critics": {
  'designed the museum': 'Critics did not design it.',
  'were correct about the fad': 'It became a landmark.',
  'never saw the building': 'Not suggested.',
},
"Text: 'The poet rarely used rhyme, preferring instead the natural rhythms of everyday speech.' As used in the text, 'natural' most nearly means": {
  'wild': 'Not wild.',
  'biological': 'Not biological.',
  'inborn': 'Not inborn.',
},
"Text: 'The committee's report was candid about the project's failures.' As used in the text, 'candid' most nearly means": {
  'hidden': 'The report was open, not hidden.',
  'brief': 'Not brief.',
  'cheerful': 'Not cheerful.',
},
"Text: 'The economist argued that the policy, while well intentioned, would have the perverse effect of raising prices.' As used in the text, 'perverse' most nearly means": {
  'illegal': 'Not illegal.',
  'small': 'Not small.',
  'predictable': 'Not predictable.',
},
"Text: 'Researchers found that crows can recognize individual human faces and remember people who threatened them for years.' Which finding would best support this claim?": {
  'Crows eat a varied diet': 'Diet does not test face memory.',
  'Crows live in large groups': 'Group living does not test it.',
  'Crows can fly long distances': 'Flight does not test it.',
},
'Table: Plant height after 4 weeks — 0 hours of light: 2 cm; 6 hours: 9 cm; 12 hours: 15 cm; 18 hours: 14 cm. Which statement is best supported by the table?': {
  'More light always produced taller plants': '18 hours (14 cm) was not taller than 12 hours (15 cm).',
  'Plants grew best with no light': '0 hours was shortest.',
  'Light had no effect on height': 'Height changed with light.',
},
"Graph description: A city's bicycle commuters rose from 2% of workers in 2010 to 6% in 2020. Which choice most accurately uses the data to complete the claim? 'Over the decade, the share of bicycle commuters ___.'": {
  'doubled': '6% is three times 2%, not twice.',
  'rose by 6 percentage points': 'It rose 4 points, not 6.',
  'fell by half': 'It rose.',
},
"Which choice conforms to the conventions of Standard English? 'The documentary explores three ___ the history of jazz, its key figures and its global influence.'": {
  'topics;': 'A semicolon cannot introduce a list.',
  'topics,': 'A comma is unclear before a list.',
  'topics—,': 'Not standard.',
},
"Which choice conforms to the conventions of Standard English? 'Neither the manager nor the employees ___ aware of the change.'": {
  'was': "With 'neither... nor', the verb agrees with 'employees' (plural).",
  'is': 'Singular.',
  'has been': 'Singular.',
},
"Which choice conforms to the conventions of Standard English? 'The hikers reached the summit at ___ watched the sunrise.'": {
  'dawn, and,': "No commas around 'and' between two verbs.",
  'dawn; and': 'A semicolon does not fit before a verb phrase.',
  'dawn and,': "No comma after 'and'.",
},
"Which choice conforms to the conventions of Standard English? 'After reviewing the data, ___.'": {
  'the forecast was revised by the analysts': 'Dangling: the forecast did not review data.',
  'a revision of the forecast occurred': 'Dangling.',
  'revising the forecast was needed': 'Dangling.',
},
"Which choice conforms to the conventions of Standard English? 'Sonia Sotomayor, who grew up in the Bronx, ___ the first Latina justice of the Supreme Court.'": {
  'becoming': "'becoming' is not a main verb.",
  'to become': "'to become' is not a main verb.",
  'having become': "'having become' is not a main verb.",
},
"Which choice conforms to the conventions of Standard English? 'The museum's collection includes masks from ___ textiles from Peru and pottery from Japan.'": {
  'Nigeria;': 'A semicolon is used only when items have commas inside.',
  'Nigeria:': 'A colon breaks the list.',
  'Nigeria': 'Missing a comma between items.',
},
"Which transition best completes the text? 'The first trial produced no results. ___, the team adjusted the temperature and tried again.'": {
  'Similarly': 'Not a similarity.',
  'For example': 'Not an example.',
  'In conclusion': 'Not a conclusion.',
},
"Which transition best completes the text? 'Glass appears solid. ___, it lacks the ordered crystal structure of most solids.'": {
  'Therefore': 'Not a result.',
  'For instance': 'Not an example.',
  'Likewise': 'Not a similarity.',
},
"Text 1: 'Homework in elementary school builds discipline.' Text 2: 'Studies find little link between elementary homework and achievement.' How would the author of Text 2 most likely respond to Text 1?": {
  'By agreeing completely': 'Text 2 does not agree.',
  'By arguing homework should double': "Text 2 doesn't call for more homework.",
  'By discussing high school sports': 'Sports are not discussed.',
},
"Text 1: 'Electric buses reduce urban air pollution.' Text 2: 'Electric buses are only as clean as the power grid that charges them.' Text 2 most directly": {
  'rejects electric buses entirely': 'It does not reject them.',
  'agrees with no qualification': 'It adds a condition.',
  'changes the subject to trains': 'It stays on buses.',
},
"Text: 'Although the inventor patented more than 100 devices, she is remembered chiefly for a single folding stroller design.' Which choice best describes the function of 'Although'?": {
  'It shows cause and effect': 'Not cause and effect.',
  'It introduces an example': 'Not an example.',
  'It signals a conclusion': 'Not a conclusion.',
},
"Text: 'The sculptor worked in ice, a medium whose impermanence she embraced; each piece melted within days.' What does 'impermanence' refer to?": {
  'The coldness of ice': 'Not coldness.',
  'The size of the sculptures': 'Not size.',
  "The sculptor's fame": 'Not fame.',
},
"Text: 'Sea turtles return to the beaches where they hatched. Scientists think they detect each beach's unique magnetic signature.' Which finding would most weaken this explanation?": {
  'Turtles live for decades': 'Lifespan does not test navigation.',
  'Turtles eat jellyfish': 'Diet does not test navigation.',
  'Turtles lay many eggs': 'Egg count does not test navigation.',
},
"Text: 'A town replaced its streetlights with LEDs. Energy use for lighting fell 60%, but some residents complained the new light was too harsh.' Which choice best summarizes the text?": {
  'Residents demanded LEDs': 'Residents complained.',
  'LEDs used more energy': 'Energy use fell.',
  'The town removed all streetlights': 'Lights were replaced, not removed.',
},
"Which choice conforms to the conventions of Standard English? 'The team's success ___ to careful planning.'": {
  'were due': "'success' is singular.",
  'being due': "'being' is not a main verb.",
  'have been due': 'Plural.',
},
"Which choice conforms to the conventions of Standard English? 'Its feathers wet from the rain, ___.'": {
  'the branch held the shaking sparrow': "The absolute phrase describes the sparrow's feathers, so the sparrow should be the subject.",
  'shaking happened on the branch': 'Leaves no clear subject.',
  "the rain soaked the sparrow's branch": 'The branch has no feathers.',
},
"Which choice conforms to the conventions of Standard English? 'The novel was ___ by critics, who praised its structure.'": {
  'well-received by,': "No comma or 'by' after it here.",
  'well receiving': 'Wrong form.',
  'good received': "'good' is an adjective.",
},
"Text: 'The violinist practiced the same eight bars for an hour, adjusting her bowing until each note rang clearly.' The sentence mainly shows the violinist's": {
  'impatience': 'Practicing an hour is patience.',
  'lack of skill': 'Shows effort.',
  'dislike of music': 'She works to improve.',
},
"Text: 'Volcanic soil is often very fertile, which helps explain why farms cluster on the slopes of active volcanoes despite the danger.' The text suggests that farmers": {
  'are unaware of volcanoes': 'They farm there knowingly.',
  'avoid volcanic regions': 'They farm on volcanoes.',
  'prefer infertile soil': 'Volcanic soil is fertile.',
},
"Text: 'In 1955, Rosa Parks refused to give up her bus seat, an act that helped spark the Montgomery bus boycott.' Which choice best describes the relationship between the two events?": {
  "The boycott caused Parks's refusal": 'Reverses cause and effect.',
  'The events were unrelated': 'The text links them.',
  'The boycott happened before 1955': 'The boycott followed.',
},
}
