# Why-not rationales generated from bankx1.py.
WHY = {
'If 11x − 4 = 6x + 31, what is the value of x?': {
  '5': 'x = 5 gives 51 on the left and 61 on the right.',
  '27/5': '27/5 comes from combining the constants wrongly; 5x = 35 gives x = 7.',
  '35': '35 is the value of 5x; divide by 5.',
},
'A taxi charges $3.50 plus $2.25 per mile. What is the fare for a 6-mile ride?': {
  '$13.50': '$13.50 is the mileage charge alone (6 × $2.25); add the $3.50.',
  '$20.25': '$20.25 is 9 × $2.25; the fare is $3.50 + 6 × $2.25 = $17.00.',
  '$34.50': '$34.50 applies the $3.50 to every mile: 6 × ($3.50 + $2.25).',
},
'What is 0.625 written as a fraction in lowest terms?': {
  '62/100': '62/100 drops the 5 thousandths; 0.625 = 625/1000 = 5/8.',
  '3/5': '3/5 = 0.6, not 0.625.',
  '6/25': '6/25 = 0.24.',
},
'Which expression is equivalent to 3(4x + 2) − 7x?': {
  '5x + 2': 'Forgets to multiply 2 by 3.',
  '19x + 6': 'Adds 12x + 7x; it should be 12x − 7x.',
  '5x − 6': 'Sign error on the constant: 3 × 2 = +6.',
},
'A rectangle is 15 cm long and 4 cm wide. What is its area?': {
  '38 cm²': '38 is the perimeter.',
  '19 cm²': '19 is half the perimeter.',
  '120 cm²': '120 doubles the area.',
},
'If p(x) = 5x − 8, what is p(3)?': {
  '−7': 'Sign error: 15 − 8 = 7.',
  '23': 'Adds 8 instead of subtracting it.',
  '15': '15 is 5 × 3 before subtracting 8.',
},
'A map scale is 1 inch : 25 miles. Two towns are 3.2 inches apart on the map. How far apart are they?': {
  '28.2 miles': 'Adds 25 + 3.2.',
  '78 miles': '78 is close but 3.2 × 25 = 80 exactly.',
  '8 miles': 'Misplaces the decimal.',
},
'What is the slope of a line parallel to y = 5x − 3?': {
  '−1/5': '−1/5 is the perpendicular slope; parallel lines have the same slope.',
  '−5': 'Parallel lines have the same slope, not the opposite.',
  '3': '3 is neither the slope nor the intercept (−3).',
},
'What is 12% of 350?': {
  '4.2': 'Misplaces the decimal: 0.12 × 350 = 42.',
  '35': '35 is 10% of 350.',
  '29.2': '29.2 is 350 ÷ 12.',
},
'Which point lies on the line y = −3x + 7?': {
  '(1, 2)': '−3(1) + 7 = 4, not 2.',
  '(0, −7)': '−3(0) + 7 = 7, not −7.',
  '(3, 2)': '−3(3) + 7 = −2, not 2.',
},
'If 5(x − 2) = 3x + 6, what is x?': {
  '2': 'x = 2 gives 0 = 12, false.',
  '−2': 'Sign error: 2x = 16 gives x = 8.',
  '16': '16 is 2x.',
},
'A plumber charges C = 85h + 40, where h is hours. What does 85 represent?': {
  'The fixed fee': 'The fixed fee is 40.',
  'The number of hours': 'h is the number of hours.',
  'The total cost': 'C is the total cost.',
},
'The table shows x = 0, 1, 2 with y = 4, 9, 14. Which equation fits?': {
  'y = 4x + 5': 'y = 4x + 5 gives 5 at x = 0, not 4.',
  'y = 9x': 'y = 9x gives 0 at x = 0, not 4.',
  'y = x + 4': 'y = x + 4 gives 5 at x = 1, not 9.',
},
'Which system has no solution?': {
  'y = 4x + 2 and y = −4x + 2': 'Different slopes cross once.',
  'y = 4x + 2 and 2y = 8x + 4': '2y = 8x + 4 is the same line: infinitely many solutions.',
  'y = x and y = 2x': 'Different slopes cross once (at the origin).',
},
'A $120 item is discounted 15%. What is the sale price?': {
  '$105': '$105 subtracts 15 dollars, not 15%.',
  '$18': '$18 is the discount alone.',
  '$135': '$135 adds 15 dollars.',
},
'What are the solutions of x² = 144?': {
  'x = 12 only': 'Leaves out −12.',
  'x = 72': 'Divides 144 by 2.',
  'x = −12 only': 'Leaves out +12.',
},
'If 3x + 2y = 16 and x − 2y = 0, what is x?': {
  '2': '2 is y; with x = 2y, 3(2y) + 2y = 16 gives y = 2 and x = 4.',
  '8': 'x = 8 gives y = 4, but 24 + 8 ≠ 16.',
  '16/3': '16/3 ignores the second equation.',
},
'A circle has an area of 64π. What is its diameter?': {
  '8': '8 is the radius; the diameter is 16.',
  '32': '32 doubles the diameter.',
  '64': '64 is r².',
},
'Which expression equals (5x³)(2x⁴)?': {
  '7x⁷': 'Adds the coefficients; multiply them.',
  '10x¹²': 'Multiplies the exponents; add them.',
  '7x¹²': 'Adds coefficients and multiplies exponents.',
},
'In a class of 32 students, 12 play an instrument. What fraction play an instrument?': {
  '12/20': '12/20 compares players to non-players.',
  '1/3': '1/3 is not 12/32.',
  '3/4': '3/4 is 24/32, not 12/32.',
},
'What is the vertex of y = (x + 2)² − 5?': {
  '(2, −5)': 'Sign error: (x + 2) gives x = −2.',
  '(−2, 5)': 'Sign error on −5.',
  '(5, −2)': 'Swaps the coordinates and signs.',
},
'If 2^(x) = 64, what is x?': {
  '32': '32 is 2⁵.',
  '8': '8 is √64.',
  '5': '2⁵ = 32, not 64.',
},
'For what value of c does 5x + cy = 10 and 10x + 4y = 20 have infinitely many solutions?': {
  '4': 'c = 4 gives 5x + 4y = 10, a different line from 5x + 2y = 10 (half of the second equation).',
  '5': 'c = 5 gives a different line.',
  '10': 'c = 10 gives a different line.',
},
"A town's population of 5,000 grows by 4% each year. Which expression gives the population after t years?": {
  '5,000(0.04)^t': '0.04 keeps only the growth rate, not the 104%.',
  '5,000 + 0.04t': 'That adds 0.04 people a year; growth is exponential.',
  '5,000(1.4)^t': '1.4 is 40% growth.',
},
'Which is equivalent to (x² − 9)/(x + 3) for x ≠ −3?': {
  'x + 3': 'x + 3 is the factor that cancels.',
  'x² − 3': 'Divides only part.',
  'x − 9': 'Not a valid simplification.',
},
'The function V(t) = 800(0.75)^t gives a value after t years. By what percent does the value decrease each year?': {
  '75%': '75% is the share kept each year.',
  '7.5%': 'Misplaces the decimal: 0.75 keeps 75%, so 25% is lost.',
  '0.75%': 'Misreads 0.75 as a percent.',
},
'In a right triangle, the side adjacent to angle B is 8 and the hypotenuse is 17. What is sin B?': {
  '8/17': '8/17 is cos B.',
  '8/15': '8/15 is cot B (adjacent/opposite).',
  '17/15': "Inverted, and sine can't exceed 1.",
},
'What is the product of the solutions of x² − 3x − 28 = 0?': {
  '28': 'Sign error: the product is c/a = −28.',
  '3': '3 is the sum.',
  '−3': '−3 is the opposite of the sum.',
},
'The mean of 4 numbers is 25. When a fifth number is added, the mean becomes 24. What is the fifth number?': {
  '24': '24 is the new mean.',
  '25': '25 is the old mean.',
  '120': '120 is the new total; the fifth number is 120 − 100 = 20.',
},
'A line passes through (0, −4) and (2, 4). What is its equation?': {
  'y = −4x + 4': 'Sign error in both slope and intercept.',
  'y = 2x − 4': 'The slope is (4 + 4)/2 = 4, not 2.',
  'y = 4x + 4': 'Sign error on the intercept.',
},
'If |x + 4| = 9, what is the sum of the possible values of x?': {
  '8': 'Sign error: x = 5 or −13, sum −8.',
  '5': '5 is one value.',
  '−13': '−13 is one value.',
},
'How many real solutions does x² + 4x + 7 = 0 have?': {
  'One': 'The discriminant 16 − 28 < 0.',
  'Two': 'The discriminant is negative, so no real roots.',
  'Infinitely many': 'A quadratic has at most two roots.',
},
'A sphere has diameter 12. What is its volume?': {
  '2,304π': '2,304π uses the diameter 12 as the radius.',
  '144π': '144π is not the volume; (4/3)π(6³) = 288π.',
  '48π': '48π is (4/3)π(6²), with the radius squared, not cubed.',
},
'If f(x) = x − 4 and g(x) = 3x, what is g(f(10))?': {
  '26': '26 is f(g(10)), reversed.',
  '6': '6 is f(10).',
  '30': '30 is g(10).',
},
"A sector has a central angle of 90° in a circle of radius 8. What is the sector's area?": {
  '64π': '64π is the whole circle.',
  '4π': '4π uses 1/16.',
  '32π': '32π is half the circle.',
},
'Which value of k makes x² − kx + 49 a perfect square trinomial with k > 0?': {
  '7': '7 is √49, but k = 2 × 7.',
  '49': '49 is the constant.',
  '98': '98 doubles 49.',
},
'A data set has values 10, 12, 14, 16 and 98. Which measure of center best represents a typical value?': {
  'The mean, 30': 'The mean is pulled up by 98.',
  'The range, 88': 'The range is a spread, not a center.',
  'The maximum, 98': 'The maximum is the outlier.',
},
'If 3/(x − 2) = 6/(x + 1), what is x?': {
  '−5': 'Sign error: 3x + 3 = 6x − 12 gives x = 5.',
  '1': 'x = 1 gives −3 vs 3.',
  '3': 'x = 3 gives 3 vs 1.5.',
},
'The equation x² + y² − 10x + 6y = 2 is a circle. What is its radius?': {
  '2': '2 is the right-side constant.',
  '√2': 'Leaves out completing the square.',
  '36': '36 is r².',
},
'A study randomly assigned 100 volunteers to drink either green tea or water daily. The tea group had lower blood pressure. Which conclusion is best supported?': {
  'Green tea lowers blood pressure for everyone in the world': 'Volunteers may not represent everyone.',
  'Water raises blood pressure': 'Water was the control, not a cause.',
  'No conclusion is possible': 'Random assignment allows a causal conclusion for similar people.',
},
'If 9^(x) = 27^(x − 1), what is x?': {
  '1': '9¹ = 9, 27⁰ = 1.',
  '2': '9² = 81, 27¹ = 27.',
  '−3': 'Sign error.',
},
'A parabola has x-intercepts at −4 and 2. What is the x-coordinate of its vertex?': {
  '1': 'Sign error.',
  '−2': '−2 is not halfway between −4 and 2.',
  '3': '3 is half the distance, not the midpoint.',
},
'Two angles are complementary. One is 18° less than twice the other. What is the larger angle?': {
  '36°': '36° is the smaller angle.',
  '72°': '72° is 2 × 36 without subtracting 18.',
  '45°': '45° splits 90 evenly.',
},
'If cos x = sin 35° and 0° < x < 90°, what is x?': {
  '35°': 'cos 35° ≠ sin 35°.',
  '145°': 'Not acute.',
  '45°': 'cos 45° ≠ sin 35°.',
},
'What is the remainder when x³ + x² − 4 is divided by x + 2?': {
  '0': 'Not a factor; p(−2) = −8 + 4 − 4 = −8.',
  '8': 'Sign error.',
  '4': 'p(−2) = −8, not 4.',
},
'A pool holds 18,000 gallons and is filled at 300 gallons per hour starting empty. Which equation gives the hours h to fill it?': {
  '18,000h = 300': 'Reversed.',
  'h = 300 + 18,000': 'Adds unrelated quantities.',
  'h = 300 × 18,000': 'Multiplies unrelated quantities.',
},
'Points P(−2, 3) and Q(4, 11) are the endpoints of a diameter. What is the radius?': {
  '10': '10 is the diameter.',
  '7': '7 is not the radius; the diameter is √(36 + 64) = 10.',
  '√50': '√50 is not half of 10.',
},
'If x < 0 and x² − x − 12 = 0, what is x?': {
  '4': '4 is positive.',
  '−4': '−4 is not a root: 16 + 4 − 12 = 8.',
  '3': '3 is positive.',
},
'A box with a square base has volume 200 and height 8. What is the base side length?': {
  '25': '25 is the base area.',
  '√200': '√200 ignores the height.',
  '10': '10 gives volume 800.',
},
'The ratio of red to blue marbles is 2:7. There are 63 marbles. How many are red?': {
  '9': '9 is the number of parts.',
  '49': '49 is the blue marbles.',
  '18': '18 uses 2/7 of 63.',
},
"The museum's new exhibit was so ___ that visitors waited two hours to enter. Which choice completes the text with the most logical and precise word?": {
  'obscure': 'Long waits show popularity, not obscurity.',
  'brief': 'Length does not explain waits.',
  'fragile': 'Fragility does not explain waits.',
},
"Though the scientist's early theory was ___, later experiments confirmed it. Which choice completes the text with the most logical and precise word?": {
  'proven': "'Though... later confirmed' needs doubt.",
  'celebrated': "'proven' would not contrast.",
  'funded': "'celebrated' would not contrast.",
},
"The editor's comments were ___; she pointed out each error and suggested a precise fix. Which choice completes the text with the most logical and precise word?": {
  'careless': 'She noted each error, so not careless.',
  'vague': 'Precise fixes are not vague.',
  'hostile': 'Nothing suggests hostility.',
},
'The new policy will ___ the time students spend waiting for buses. Which choice completes the text with the most logical and precise word?': {
  'invent': 'A policy does not invent time.',
  'admire': 'Not admire.',
  'repeat': 'Not repeat.',
},
"Which choice conforms to the conventions of Standard English? 'The list of required materials ___ posted online.'": {
  'are': "'list' is singular.",
  'were': 'Plural.',
  'have been': 'Plural.',
},
"Which choice conforms to the conventions of Standard English? 'The study had one major ___ its sample was very small.'": {
  'limitation,': 'A comma creates a splice.',
  'limitation': 'Run-on.',
  'limitation, and': "'and' is wrong here.",
},
"Which choice conforms to the conventions of Standard English? 'Frida Kahlo ___ painted many self-portraits, is one of Mexico's best-known artists.'": {
  'who': 'The relative clause needs a comma before it.',
  ', whom': "'whom' is an object; Kahlo is the subject of 'painted'.",
  '; who': 'A semicolon cannot cut the clause off.',
},
"Which choice conforms to the conventions of Standard English? 'Neither of the proposals ___ the budget limit.'": {
  'meet': "'Neither' is singular.",
  'are meeting': 'Plural.',
  'have met': 'Plural.',
},
"Which choice conforms to the conventions of Standard English? 'The ___ nests were built high in the trees.'": {
  "bird's'": 'Not a valid possessive.',
  "birds's": "The plural 'birds' takes only an apostrophe.",
  'birds': 'Missing the apostrophe.',
},
"Which choice conforms to the conventions of Standard English? 'Before the storm hit, the town ___ sandbags along the river.'": {
  'places': "Present does not fit 'hit'.",
  'will place': 'Future does not fit.',
  'has been placing': 'Progressive does not fit.',
},
"Which choice conforms to the conventions of Standard English? 'Deserts cover about a third of Earth's land ___ they support surprising diversity.'": {
  'surface yet': "Needs a comma before 'yet'.",
  'surface, yet,': "No comma after 'yet'.",
  'surface; yet,': 'Not standard.',
},
"Which transition best completes the text? 'The bridge needed repairs. ___, the city closed it for six months.'": {
  'Similarly': 'No similarity.',
  'For instance': 'Not an example.',
  'Nonetheless': 'No contrast.',
},
"Which transition best completes the text? 'Most metals are solid at room temperature. ___, mercury is a liquid.'": {
  'Therefore': 'Not a result.',
  'Likewise': 'Not similar.',
  'In addition': 'Not an addition.',
},
"Which transition best completes the text? 'The first prototype overheated. ___, the second ran smoothly for hours.'": {
  'As a result': 'Not a result.',
  'Similarly': 'The prototypes differ.',
  'For example': 'Not an example.',
},
"Which transition best completes the text? 'Some animals use tools. ___, sea otters use rocks to crack open shells.'": {
  'However': 'No contrast.',
  'In contrast': 'No contrast.',
  'Nevertheless': 'No contrast.',
},
"Text: 'Tree-ring samples from the region show unusually narrow rings for a ten-year period around 1580.' Which choice best states a reasonable inference?": {
  'The trees were planted in 1580': 'Ring width does not show planting date.',
  'The trees grew faster in that decade': 'Narrow rings mean slower growth.',
  'No trees grew in the region': 'The trees grew, just slowly.',
},
"Text: 'Shoppers given a list spent less than shoppers without one, even when both groups had the same budget.' Which claim does this most directly support?": {
  'Lists increase spending': 'The list group spent less.',
  'Budgets do not matter': 'Both groups had the same budget.',
  'Shoppers prefer lists': 'Preference is not tested.',
},
"Text: 'Arctic terns migrate from the Arctic to the Antarctic and back each year, a round trip of roughly 70,000 km.' According to the text, the terns travel": {
  'only within the Arctic': 'They travel to the Antarctic.',
  'once in their lifetime': 'They travel each year.',
  'about 7,000 km': '70,000 km, not 7,000.',
},
"Text: 'Although the city is famous for its skyscrapers, most residents live in low-rise neighborhoods far from downtown.' What is the main idea?": {
  'Skyscrapers house most residents': 'Most live in low-rise neighborhoods.',
  'Downtown is empty': 'Not stated.',
  'The city has no skyscrapers': 'The city is famous for skyscrapers.',
},
"Text: 'The school replaced sugary drinks in vending machines with water. Within a year, sales of water tripled and nurse visits for headaches fell.' Which choice best describes the text's structure?": {
  'It compares two schools': 'Only one school.',
  "It defines 'vending machine'": 'No term is defined.',
  'It argues against water': 'It reports benefits of water.',
},
"A student's notes: The Amazon River carries more water than any other river. It discharges about 209,000 cubic meters per second. It flows through Brazil, Peru and Colombia. The student wants to emphasize the river's volume. Which choice best does so?": {
  'The Amazon flows through Brazil.': 'Location only.',
  'The Amazon flows through three countries.': 'Location only.',
  'The Amazon is a river in South America.': 'Too vague.',
},
"A student's notes: Katherine Johnson (1918–2020) was a NASA mathematician. She calculated trajectories for early spaceflights. John Glenn asked that she verify the computer's calculations before his 1962 orbit. The student wants to show how much Johnson's work was trusted. Which choice best does so?": {
  'Katherine Johnson was born in 1918.': 'A birth year does not show trust.',
  'Katherine Johnson worked at NASA.': 'A job does not show trust.',
  'Katherine Johnson died in 2020.': 'A death year does not show trust.',
},
"A student's notes: Beavers build dams. Dams create ponds. Ponds slow water flow and raise groundwater levels. Wetlands form, supporting many species. The student wants to explain beavers' effect on wetlands. Which choice best does so?": {
  'Beavers build dams.': 'Leaves out wetlands.',
  'Wetlands support many species.': 'Leaves out beavers.',
  'Ponds slow water flow.': 'Leaves out beavers.',
},
"Text: 'Early reviewers called the composer's symphony noisy and formless. Today it is among the most performed works in the orchestral repertoire.' The text suggests that the early reviewers": {
  'wrote the symphony': 'Reviewers did not write it.',
  'were proven right': 'It is now widely performed.',
  'never heard it': 'They reviewed it.',
},
"Text: 'The scientist's account of the discovery was measured, avoiding any exaggeration of its importance.' As used in the text, 'measured' most nearly means": {
  'calculated with a ruler': 'Not a ruler.',
  'lengthy': 'Not length.',
  'rhythmic': 'Not rhythm.',
},
"Text: 'The negotiator's tone was conciliatory, aimed at easing tension between the two sides.' As used in the text, 'conciliatory' most nearly means": {
  'angry': 'Not angry.',
  'confused': 'Not confused.',
  'indifferent': 'Not indifferent.',
},
"Text: 'The author's prose is spare, using few adjectives and short sentences.' As used in the text, 'spare' most nearly means": {
  'extra': 'Not extra.',
  'unused': 'Not unused.',
  'generous': 'The opposite of generous.',
},
"Text: 'Researchers claim that dogs can detect certain diseases by smell.' Which finding would best support this claim?": {
  'Dogs have many smell receptors': 'Receptors do not prove detection.',
  'Dogs are popular pets': 'Popularity is irrelevant.',
  'Some dogs dislike hospitals': 'Dislike is irrelevant.',
},
'Table: Average commute (minutes) — City A: 2010 22, 2020 28; City B: 2010 30, 2020 27. Which statement is best supported by the table?': {
  "Both cities' commutes rose": 'City B fell.',
  'City B always had shorter commutes': 'City B was longer.',
  "City A's commute fell": 'City A rose.',
},
"Graph description: A company's online sales rose from 15% of total sales in 2018 to 45% in 2023. Which choice most accurately completes the claim? 'Over five years, the share of online sales ___.'": {
  'doubled': '45% is three times 15%.',
  'rose by 45 percentage points': 'It rose 30 points.',
  'fell': 'It rose.',
},
"Which choice conforms to the conventions of Standard English? 'The tour includes three ___ the castle, the gardens and the old mill.'": {
  'stops;': 'A semicolon cannot introduce a list.',
  'stops,': 'A comma is unclear before a list.',
  'stops—,': 'Not standard.',
},
"Which choice conforms to the conventions of Standard English? 'Either the students or the teacher ___ the slides.'": {
  'prepare': "With 'either... or', the verb agrees with 'teacher' (singular).",
  'are preparing': 'Plural.',
  'have prepared': 'Plural.',
},
"Which choice conforms to the conventions of Standard English? 'The volunteers planted trees ___ painted the fence.'": {
  ', and,': "No commas around 'and' between two verbs.",
  '; and': 'A semicolon does not fit.',
  'and,': "No comma after 'and'.",
},
"Which choice conforms to the conventions of Standard English? 'Having studied the map, ___.'": {
  'the shorter trail was chosen': 'Dangling: the trail did not study the map.',
  'a choice was made': 'Dangling.',
  'choosing the trail was easy': 'Dangling.',
},
"Which choice conforms to the conventions of Standard English? 'Wangari Maathai, who founded the Green Belt Movement, ___ the Nobel Peace Prize in 2004.'": {
  'receiving': "'receiving' is not a main verb.",
  'to receive': "'to receive' is not a main verb.",
  'having received': "'having received' is not a main verb.",
},
"Which choice conforms to the conventions of Standard English? 'The exhibit features fossils from ___ minerals from Brazil and meteorites from Antarctica.'": {
  'Montana;': 'A semicolon is used only with internal commas.',
  'Montana:': 'A colon breaks the list.',
  'Montana': 'Missing a comma.',
},
"Which transition best completes the text? 'The team's first design failed. ___, they used the failure to identify a weak joint.'": {
  'Similarly': 'No similarity.',
  'For example': 'Not an example.',
  'In summary': 'Not a summary.',
},
"Which transition best completes the text? 'Bats appear to fly blindly. ___, many navigate by echolocation with great precision.'": {
  'Therefore': 'Not a result.',
  'Likewise': 'Not similar.',
  'For instance': 'Not an example.',
},
"Text 1: 'Four-day school weeks save money and improve teacher retention.' Text 2: 'Some studies of four-day weeks find small declines in student achievement.' How would the author of Text 2 most likely respond to Text 1?": {
  'By agreeing with no reservation': 'Text 2 raises a concern.',
  'By arguing for six-day weeks': 'Six-day weeks are not discussed.',
  'By discussing sports schedules': 'Sports are not discussed.',
},
"Text 1: 'Urban gardens improve neighborhood nutrition.' Text 2: 'Urban garden benefits depend on whether residents can access and maintain the plots.' Text 2 most directly": {
  'rejects urban gardens': 'It does not reject them.',
  'agrees without qualification': 'It adds a condition.',
  'changes the topic to parks': 'Parks are not discussed.',
},
"Text: 'While the novel was a commercial failure in the author's lifetime, it is now taught in schools across the country.' What is the function of 'While'?": {
  'It shows time only': 'It contrasts, not only time.',
  'It introduces an example': 'Not an example.',
  'It signals a cause': 'Not a cause.',
},
"Text: 'The dancer's improvisations were ephemeral; no recording captured them, and they existed only in the moment.' What does 'ephemeral' refer to?": {
  "The dancer's training": 'Not training.',
  'The music': 'Not music.',
  'The audience': 'Not the audience.',
},
"Text: 'Researchers proposed that a lake's algae bloom was caused by fertilizer runoff from nearby farms.' Which finding would most weaken this explanation?": {
  'Fertilizer contains nutrients': 'Nutrients support the theory.',
  'Farms are near the lake': 'Nearby farms support it.',
  'Algae need nutrients': 'Algae need nutrients supports it.',
},
"Text: 'A library extended its weekend hours. Visits rose 25%, but staff overtime costs doubled.' Which choice best summarizes the text?": {
  'The library closed on weekends': 'It extended hours.',
  'Visits fell': 'Visits rose.',
  'Costs went down': 'Costs doubled.',
},
"Which choice conforms to the conventions of Standard English? 'The committee's decision ___ final.'": {
  'are': "'decision' is singular.",
  'were': 'Plural.',
  'have been': 'Plural.',
},
"Which choice conforms to the conventions of Standard English? 'Its engine roaring, ___.'": {
  'the runway shook under the plane': 'Dangling: the runway has no engine.',
  'lifting off happened': 'No subject.',
  'the runway was where the plane lifted off': 'Dangling: the runway has no engine.',
},
"Which choice conforms to the conventions of Standard English? 'The performance was ___ by the audience.'": {
  'warm received': "'warm' must be 'warmly'.",
  'warmly receiving': 'Wrong form.',
  'warmly receive': 'Wrong form.',
},
"Text: 'The potter rebuilt the same bowl five times until its walls were evenly thin.' The sentence mainly shows the potter's": {
  'carelessness': 'Rebuilding five times shows care.',
  'impatience': 'Shows patience.',
  'lack of interest': 'Shows interest.',
},
"Text: 'Coastal residents rebuild after hurricanes despite the risk, partly because the coast supports their jobs in fishing and tourism.' The text suggests that residents": {
  'are unaware of hurricanes': 'They know the risk.',
  'avoid the coast': 'They live there.',
  'dislike fishing': 'They work in fishing.',
},
"Text: 'In 1969, the Apollo 11 landing was broadcast live, and an estimated 650 million people watched.' Which choice best describes what the second part of the sentence adds?": {
  'A cause of the landing': 'Not a cause.',
  'A contrast with the first part': 'Not a contrast.',
  'A definition': 'Not a definition.',
},
}
