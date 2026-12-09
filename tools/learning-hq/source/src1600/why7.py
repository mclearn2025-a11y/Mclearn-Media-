# Why-not rationales generated from bank7.py.
WHY = {
'If 6x − 9 = 3x + 18, what is the value of x?': {
  '3': 'Check: 9 vs 27.',
  '6': 'Check: 27 vs 36.',
  '27': 'Forgets to divide 27 by 3.',
},
'What is the slope of the line 4x + 2y = 10?': {
  '2': 'Sign error.',
  '4': 'That is the x coefficient.',
  '−1/2': 'Reciprocal.',
},
'A shirt costs $24 and is on sale for 25% off. What is the sale price?': {
  '$6': 'That is the discount.',
  '$19': '$24 x 0.75 = $18.',
  '$20': '$24 x 0.75 = $18.',
},
'If f(x) = 3x² − 2x, what is f(−2)?': {
  '8': 'Sign error on -2(-2).',
  '−16': 'Sign error.',
  '12': '3(4) + 4 = 16.',
},
'The sum of three consecutive integers is 72. What is the largest?': {
  '24': 'That is the middle.',
  '23': 'That is the smallest.',
  '26': '24, 25, 26 sum to 75.',
},
'Which is equivalent to (3x²y)(−2xy³)?': {
  '−6x²y³': 'Exponents must add: x^(2+1), y^(1+3).',
  '6x³y⁴': 'Sign error.',
  'x³y⁴': 'Leaves out -6.',
},
'A line passes through (2, −1) and (6, 7). What is its y-intercept?': {
  '5': 'Sign error.',
  '2': 'That is an x-value.',
  '−3': 'Slope 2 gives b = -5.',
},
'What is the area of a circle with circumference 10π?': {
  '100π': 'Uses the diameter 10 as the radius.',
  '10π': 'That is the circumference.',
  '5π': 'Forgets to square.',
},
'If 2^(x) = 32, what is 2^(x − 2)?': {
  '30': 'Subtracts 2 from 32.',
  '16': 'That is 2^4.',
  '4': 'That is 2^2.',
},
'A store sells 3 notebooks for $4.50. At this rate, how much do 8 notebooks cost?': {
  '$13.50': 'That is 9 notebooks.',
  '$10.50': 'That is 7 notebooks.',
  '$12.50': '$1.50 x 8 = $12.',
},
'For which value of x is |2x − 5| = 9?': {
  '2': '|2(2) - 5| = 1.',
  '−7': '|2(-7) - 5| = 19.',
  '9': '|2(9) - 5| = 13.',
},
'The table shows y = 4 when x = 1 and y = 12 when x = 3, and the relationship is linear. What is y when x = 6?': {
  '18': 'Adds 6.',
  '20': 'y = 4x, so 24.',
  '28': 'y = 4x, so 24.',
},
'Which of the following is a solution to x² + 2x − 15 = 0?': {
  '−3': 'Sign error.',
  '5': 'Sign error.',
  '15': 'Not a root.',
},
'A triangle has angles in the ratio 2:3:4. What is the largest angle?': {
  '60°': 'That is the middle angle.',
  '90°': 'The angles sum to 180, not 200.',
  '40°': 'That is the smallest.',
},
'If y varies inversely with x and y = 6 when x = 4, what is y when x = 8?': {
  '12': 'Treats it as direct variation.',
  '2': 'xy = 24, so y = 3.',
  '24': 'Multiplies.',
},
'What is the distance between (−2, 3) and (4, −5)?': {
  '8': 'That is the vertical change only.',
  '14': 'Adds the changes.',
  '√20': '√(36 + 64) = 10.',
},
'A savings account balance B (in dollars) after t years is B = 2,500(1.03)^t. What is the initial balance?': {
  '$2,575': 'That is after one year.',
  '$1.03': 'That is the growth factor.',
  '$75': "That is one year's interest.",
},
'If the mean of 5, 8, x and 11 is 9, what is x?': {
  '9': 'The total must be 36; 36 - 24 = 12.',
  '10': '36 - 24 = 12.',
  '13': '36 - 24 = 12.',
},
'Which inequality represents all numbers at least 4 units from 0 on a number line?': {
  '|x| ≤ 4': 'That is within 4.',
  '|x| > −4': 'All x satisfy that.',
  'x ≥ 4': 'Misses the negative side.',
},
'A rectangle has length 12 and diagonal 13. What is its width?': {
  '1': 'Subtracts lengths.',
  '25': 'That is 5².',
  '√313': 'Adds the squares.',
},
'If 3x + 2y = 18 and y = 3, what is x?': {
  '6': 'Ignores the 2y term.',
  '5': '3x = 12 gives 4.',
  '3': '3x = 12 gives 4.',
},
'A cube has surface area 150 square units. What is its volume?': {
  '25': "That is one face's area.",
  '150': 'That is the surface area.',
  '216': 'That is 6³.',
},
'Which expression is equivalent to (x + 3)² − 9?': {
  'x² − 6': 'Not the expansion.',
  'x² + 6x + 18': 'Adds 9 instead of subtracting.',
  'x²': 'Leaves out 6x.',
},
'The function f(x) = 2(x − 1)(x − 5) has its vertex at x =': {
  '1': 'That is a zero.',
  '5': 'That is a zero.',
  '−3': 'Sign error.',
},
'For what value of k does the system y = 3x + k and y = 3x − 2 have no solution?': {
  '−2': 'Same line (infinitely many).',
  '3': 'Not the intercept.',
  '0 only': 'Other values also give no solution.',
},
'If √(x − 3) = x − 5, what is the solution?': {
  '4': 'Extraneous: √1 = 1 but 4 - 5 = -1.',
  '4 and 7': 'x = 4 is extraneous.',
  '3': '√0 = 0, but 3 - 5 = -2.',
},
'If (x − 4)² = 49, what is the sum of the possible values of x?': {
  '14': 'Adds 7 + 7.',
  '7': 'That is the distance from 4.',
  '11': 'That is one root.',
},
'The graph of y = ax² + bx + c opens downward and has two x-intercepts. Which must be true?': {
  'a > 0 and b² − 4ac > 0': 'Opens upward.',
  'a < 0 and b² − 4ac < 0': 'No x-intercepts.',
  'a > 0 and c > 0': 'Opens upward.',
},
'If x/y = 3/4 and y/z = 2/5, what is x/z?': {
  '8/15': 'Not the product of the ratios.',
  '6/9': 'Adds the ratios.',
  '15/8': 'Inverted.',
},
'A circle in the xy-plane has center (−1, 4) and passes through (2, 8). Which is its equation?': {
  '(x − 1)² + (y + 4)² = 25': 'Signs flipped.',
  '(x + 1)² + (y − 4)² = 5': 'The radius must be squared.',
  '(x − 2)² + (y − 8)² = 25': 'Uses the point as the center.',
},
'The polynomial p(x) = x³ − 6x² + 11x − 6 has x − 1 as a factor. Which is another factor?': {
  'x + 1': 'p(-1) = -24, not 0.',
  'x + 2': 'p(-2) = -60, not 0.',
  'x − 6': 'p(6) = 60, not 0.',
},
'In a right triangle, sin θ = 3/5. What is tan θ?': {
  '4/3': 'That is cotangent.',
  '4/5': 'That is cosine.',
  '5/3': 'That is cosecant.',
},
'A data set of 9 values has median 20. Two values, 5 and 40, are added. What is the new median?': {
  '22.5': 'The middle value stays 20.',
  '17.5': 'The middle value stays 20.',
  'Cannot be determined': 'One value is added on each side.',
},
'If 5^(2x) = 125^(x − 1), what is x?': {
  '1': '2 ≠ 0.',
  '−3': 'Sign error.',
  '2': '2x = 4 vs 3x - 3 = 3.',
},
'A population is 8,000 and decreases by 5% each year. Which expression gives the population after t years?': {
  '8,000(0.05)^t': 'Keeps only the lost 5%.',
  '8,000 − 0.05t': 'Linear.',
  '8,000(1.05)^t': 'That is growth.',
},
'The equation x² + y² + 8x − 2y = 8 is a circle. What is its radius?': {
  '8': 'That is the constant.',
  '√8': 'Forgets completing the square.',
  '25': 'That is r².',
},
'A survey of 400 randomly chosen students finds 62% prefer a later start. The margin of error is 5%. Which is a plausible value for the percent of all students who prefer a later start?': {
  '52%': 'Below 57%.',
  '70%': 'Above 67%.',
  '45%': 'Below 57%.',
},
'If 4x − y = 7 and 2x + y = 11, what is the value of 6x?': {
  '3': 'That is x.',
  '12': 'Not 6x.',
  '36': 'Doubles 18.',
},
"A cylinder and a cone have the same radius and height. The cylinder's volume is 54π. What is the cone's volume?": {
  '54π': 'A cone is 1/3 of the cylinder.',
  '27π': 'Halves instead of thirds.',
  '162π': 'Triples instead.',
},
'What is the remainder when x³ + 2x − 7 is divided by x + 2?': {
  '5': 'That is p(2).',
  '−3': 'Not p(-2).',
  '9': 'p(-2) = -8 - 4 - 7 = -19.',
},
'Line k is perpendicular to y = −(1/4)x + 2 and passes through (1, 3). What is its equation?': {
  'y = −4x + 7': 'Wrong slope.',
  'y = (1/4)x + 2.75': 'That is parallel.',
  'y = 4x + 3': 'Uses y as the intercept.',
},
'In triangle ABC, DE is parallel to BC, with D on AB and E on AC. AD = 4, DB = 6, and DE = 5. What is BC?': {
  '7.5': 'Uses DB/AD.',
  '10': 'Not the ratio 10/4.',
  '15': 'Not the ratio 10/4.',
},
"A store's profit P (in dollars) is P = −2x² + 80x − 300, where x is the price. What price gives the most profit?": {
  '$40': 'Divides 80 by 2.',
  '$80': 'That is a coefficient.',
  '$10': 'Too low.',
},
'If a/b = 5 and b = 2c, what is a in terms of c?': {
  '5c': 'Forgets b = 2c.',
  '2.5c': 'Divides instead.',
  '7c': 'Adds.',
},
'The angle measures of a quadrilateral are x, 2x, 3x and 4x. What is the largest angle?': {
  '36°': 'That is x.',
  '120°': 'That is 3x - 24.',
  '160°': 'That is not 4x.',
},
'A random sample of 50 light bulbs from a shipment of 2,000 has 3 defective bulbs. About how many in the shipment are defective?': {
  '60': 'Half.',
  '30': 'Too low.',
  '150': 'Too high.',
},
'Which value of x makes (x + 1)/(x − 2) undefined?': {
  '−1': 'Makes the numerator zero.',
  '0': 'Defined.',
  '1': 'Defined.',
},
'If 0 < x < 1, which is greatest?': {
  'x': 'x < 1/x.',
  'x²': 'Smaller still.',
  '√x × x': 'Smaller still.',
},
"An arc of a circle with radius 12 has length 4π. What is the arc's central angle in degrees?": {
  '30°': 'Half.',
  '120°': 'Double.',
  '4°': 'Not degrees.',
},
'Two dice are rolled. What is the probability that the sum is 7?': {
  '1/12': '6 of 36 ways.',
  '7/36': '6/36, not 7/36.',
  '1/36': 'Counts one way.',
},
"The museum's new wing, designed to let natural light fill every gallery, ___ visitors since it opened in May. Which choice conforms to the conventions of Standard English?": {
  'have drawn': "'Wing' is singular.",
  'drawing': 'Not finite.',
  'to draw': 'Not finite.',
},
'Neither the coach nor the players ___ expected the storm to delay the game. Which choice conforms to the conventions of Standard English?': {
  'has': "With 'nor', the verb agrees with 'players'.",
  'was': 'Singular.',
  'is': 'Singular.',
},
'Each of the volunteers ___ a reflective vest before the cleanup began. Which choice conforms to the conventions of Standard English?': {
  'were receiving': "'Each' is singular.",
  'have received': 'Plural helper.',
  'receive': 'Plural.',
},
'The researchers found that the bees returned to the same flowers ___ suggesting the insects remember rewarding locations. Which choice conforms to the conventions of Standard English?': {
  '; ': 'A semicolon breaks the -ing phrase off.',
  ': ': 'A colon does not fit.',
  '. ': 'A fragment.',
},
'Grace Hopper helped develop COBOL, a programming language designed to read like English ___ it remained in use for decades. Which choice conforms to the conventions of Standard English?': {
  ', ': 'Comma splice.',
  ' ': 'Run-on.',
  ' and,': 'Misplaced comma.',
},
'The festival featured three kinds of music ___ jazz, blues and gospel. Which choice conforms to the conventions of Standard English?': {
  '; ': 'A semicolon cannot introduce a list.',
  ', such as: ': 'Redundant.',
  ' ': 'Missing punctuation.',
},
"The novelist's latest book, which ___ set in a small coastal town, explores grief and recovery. Which choice conforms to the conventions of Standard English?": {
  'are': "'Book' is singular.",
  'were': 'Plural, past.',
  'being': 'Not finite.',
},
'Sea otters use rocks as tools to open shellfish. ___, some otters keep a favorite rock tucked under their arm while they swim. Which choice completes the text with the most logical transition?': {
  'However': 'No contrast.',
  'Nevertheless': 'No contrast.',
  'In contrast': 'No contrast.',
},
'Early maps of the coastline were drawn from ships and were often inaccurate. ___, satellite images allow mapmakers to measure the coast to within a few meters. Which choice completes the text with the most logical transition?': {
  'Therefore': 'Not a result.',
  'For example': 'Not an example.',
  'Similarly': 'Not a similarity.',
},
"The study's sample was small. ___, its findings should be confirmed by larger studies before they shape policy. Which choice completes the text with the most logical transition?": {
  'Moreover': 'Not an addition.',
  'Instead': 'Not a replacement.',
  'Likewise': 'Not a similarity.',
},
"The architect's early houses were ornate and heavily decorated. Her later work, ___, used plain surfaces and simple shapes. Which choice completes the text with the most logical transition?": {
  'for instance': 'Not an example.',
  'as a result': 'Not a result.',
  'in addition': 'Not an addition.',
},
"Although critics praised the film's visual style, many found its plot so ___ that they struggled to follow the story. Which choice completes the text with the most logical and precise word?": {
  'predictable': 'Predictable plots are easy to follow.',
  'brief': 'Length is not the issue.',
  'cheerful': 'Mood is not the issue.',
},
'The scientist was careful not to overstate her results; her conclusions were ___, noting that more data were needed. Which choice completes the text with the most logical and precise word?': {
  'reckless': 'Careful, not reckless.',
  'triumphant': 'Not overstated.',
  'dismissive': 'She did not dismiss them.',
},
'Because the bridge was built to ___ strong winds, engineers were not surprised when it survived the hurricane undamaged. Which choice completes the text with the most logical and precise word?': {
  'invite': 'It survived.',
  'measure': 'Not measure.',
  'predict': 'Not predict.',
},
"The mayor's speech was ___: in just three minutes, she explained the budget, the new park and the road repairs. Which choice completes the text with the most logical and precise word?": {
  'rambling': 'Three minutes is not rambling.',
  'secretive': 'She explained.',
  'hesitant': 'She explained clearly.',
},
'Once considered a fringe theory, the idea that continents move is now ___ by geologists, supported by evidence from seafloor spreading. Which choice completes the text with the most logical and precise word?': {
  'rarely discussed': 'It is supported by evidence.',
  'strongly opposed': 'It is supported.',
  'newly invented': 'It is old.',
},
'Text: "Many people believe goldfish have a memory span of only a few seconds. In experiments, however, goldfish trained to push a lever for food remembered the task for several months." The text mainly serves to': {
  'explain how to train goldfish': 'No instructions.',
  'argue that goldfish make better pets than other fish': 'No pet comparison.',
  'describe the history of memory research': 'No history.',
},
'Text: "Urban gardens do more than produce vegetables. Researchers in one city found that neighborhoods with community gardens reported stronger ties among neighbors and lower rates of vandalism." Which choice best states the main idea?': {
  'Vegetables grow best in cities': 'Not about growth.',
  'Vandalism is common in neighborhoods without gardens': 'Not stated.',
  'Researchers prefer urban gardens to farms': 'Not stated.',
},
'Text: "The octopus can change both the color and texture of its skin in less than a second, even though it is colorblind. Scientists think light-sensitive proteins in the skin itself may help." According to the text, scientists think the octopus\'s skin': {
  'cannot change texture': 'It does change texture.',
  'is slower to change than its eyes': 'Not compared.',
  'only changes color at night': 'Not stated.',
},
'Text: "In 1928 Alexander Fleming noticed that mold growing on a culture plate had killed the bacteria around it." A student claims Fleming\'s discovery was unplanned. Which quotation from the text best supports the claim?': {
  '"In 1928"': 'A date.',
  '"had killed the bacteria"': 'Result, not chance.',
  '"around it"': 'Location only.',
},
'A researcher claims that a new bike lane increased cycling on Main Street. Which finding would most directly support the claim?': {
  'Many residents said they liked bikes': 'Opinion, not counts.',
  'The bike lane was painted green': 'Color is unrelated.',
  'Car traffic was heavy on Main Street before the lane opened': 'Before only.',
},
"A student claims that a city's tree-planting program cooled its streets. Which finding would most directly weaken the claim?": {
  'Residents planted more flowers': 'Flowers are unrelated.',
  'The trees were native species': 'Not about cooling.',
  'Summers have become longer': 'Not about cooling.',
},
'Text 1: "Homework in elementary school builds discipline and reinforces skills." Text 2: "Studies find little link between homework and achievement for young children, though the link grows stronger in high school." How would the author of Text 2 most likely respond to Text 1?': {
  'By agreeing that homework helps young children the most': 'Text 2 says the opposite.',
  'By arguing that discipline is unimportant': 'Not argued.',
  'By claiming homework should be banned in high school': 'Text 2 finds benefits in high school.',
},
'Text: "Bats emit high-pitched calls and listen for the echoes to locate insects. Some moths, in turn, produce clicks that jam bats\' echolocation." Based on the text, the moths\' clicks most likely': {
  'attract bats to the moths': 'Clicks jam echolocation.',
  'help moths find food': 'Not stated.',
  'warn other moths of rain': 'Not stated.',
},
'Text: "Scientists measured the average body length of a lizard species on an island before and after a hurricane. Survivors had larger toe pads and shorter back legs than the population before the storm." The text suggests that the hurricane': {
  'caused all lizards to grow longer': 'Not stated.',
  'had no effect on the lizards': 'Traits changed.',
  'killed only the youngest lizards': 'Not stated.',
},
'Table: Average daily screen time for teens — 2015: 6.7 hours; 2019: 7.2 hours; 2021: 8.6 hours. A student claims screen time increased most between 2019 and 2021. Which choice uses the data to support the claim?': {
  'Screen time was 6.7 hours in 2015': 'One value.',
  'Teens spent more than 8 hours on screens in 2021': 'One value.',
  'Screen time was lowest in 2015': 'Not about the change.',
},
"Notes: The Great Green Wall is a project to plant trees across Africa's Sahel region. It aims to restore 100 million hectares of land. It began in 2007. The student wants to emphasize the project's scale. Which choice best does so?": {
  'The Great Green Wall began in 2007.': 'A date.',
  'Trees are being planted in Africa.': 'Too vague.',
  'The Sahel is a region of Africa.': 'Location.',
},
"Notes: Katherine Johnson was a mathematician at NASA. She calculated trajectories for early spaceflights. John Glenn asked her to check the computer's numbers before his 1962 orbit. The student wants to emphasize how much Johnson was trusted. Which choice best does so?": {
  'Katherine Johnson worked at NASA.': 'Job only.',
  'Johnson calculated trajectories.': 'Role only.',
  'John Glenn orbited Earth in 1962.': 'Glenn only.',
},
'Text: "The poet describes the city at dawn as \'a held breath, all its noise still folded in its pockets.\'" The metaphor most nearly suggests that the city is': {
  'permanently silent': 'Not permanent.',
  'dangerous': 'Not dangerous.',
  'abandoned': 'Not abandoned.',
},
'Text: "She had rehearsed the speech a dozen times, yet when she reached the podium her notes seemed written in a stranger\'s hand." The sentence mainly conveys the character\'s': {
  'lack of preparation': 'She rehearsed.',
  'dislike of public speaking contests': 'Not stated.',
  'poor handwriting': 'Not stated.',
},
'Text: "The committee will entertain proposals for the new library design until June." As used in the text, \'entertain\' most nearly means': {
  'amuse': 'Not amuse.',
  'host': 'Not host.',
  'perform': 'Not perform.',
},
'Text: "The results were striking: students who slept eight hours outperformed those who slept six." As used in the text, \'striking\' most nearly means': {
  'violent': 'Not violent.',
  'attractive': 'Not attractive.',
  'hitting': 'Not literal.',
},
'Text: "The town\'s founders were not merely farmers; they were also surveyors, mapmakers and, when necessary, diplomats." The text mainly emphasizes': {
  "the town's farming methods": 'Not farming.',
  "the founders' disagreements": 'Not stated.',
  'the difficulty of mapmaking': 'Not stated.',
},
'Text: "Many assume that deserts are lifeless. Yet after a rare rain, seeds that have lain dormant for years sprout, and the ground blooms within days." The second sentence functions to': {
  'restate the first sentence': 'It contradicts.',
  'introduce an unrelated topic': 'Same topic.',
  'explain why deserts receive little rain': 'Not explained.',
},
'Text: "The first sentence of the essay states its claim: public libraries are among the most valuable institutions a city can fund. The essay then describes three programs at one library." The programs most likely function to': {
  'argue against the claim': 'They support.',
  'describe the history of libraries in general': 'One library.',
  "list the library's hours": 'Not hours.',
},
'The data ___ collected over three summers, which allowed the team to compare years. Which choice conforms to the conventions of Standard English?': {
  'was being': 'Not standard.',
  'is': "'Data' is plural here.",
  'been': 'Not finite.',
},
'The hikers reached the summit at noon, ate lunch, and ___ before the storm arrived. Which choice conforms to the conventions of Standard English?': {
  'descending': 'Breaks the past-tense list.',
  'had descend': 'Not standard.',
  'to descend': 'Breaks the list.',
},
'Walking through the old factory, ___. Which choice conforms to the conventions of Standard English?': {
  'rusted machines were still in place': 'The machines did not walk.',
  'the machines were rusted': 'The machines did not walk.',
  'it was noticed that the machines were rusted': 'Dangling.',
},
"The orchestra played the symphony's final movement ___ the audience rose to its feet. Which choice conforms to the conventions of Standard English?": {
  ',': 'Comma splice.',
  ' and,': 'Misplaced comma.',
  ';and': 'Missing space and wrong punctuation.',
},
'Marie Curie, ___ won Nobel Prizes in both physics and chemistry, remains a model for young scientists. Which choice conforms to the conventions of Standard English?': {
  'whom': "Subject of 'won'.",
  'which': 'For things.',
  'whose': 'Possessive.',
},
'The company announced ___ quarterly results on Tuesday. Which choice conforms to the conventions of Standard English?': {
  "it's": "Means 'it is'.",
  'their': "'Company' is singular.",
  "its'": 'Not a word.',
},
'Two of the ___ paintings were damaged in the flood. Which choice conforms to the conventions of Standard English? (The paintings belong to one artist.)': {
  'artists': 'Missing the apostrophe.',
  "artists'": 'Plural artists.',
  'artist': 'Missing possession.',
},
'Researchers have long debated whether dinosaurs were warm-blooded. Recent studies of bone growth rings suggest that many species grew quickly, a pattern more typical of warm-blooded animals. Which choice best states the main idea?': {
  'Dinosaurs grew slowly': 'They grew quickly.',
  'Bone growth rings cannot be studied': 'They were studied.',
  'The debate about dinosaurs has ended completely': "'Debated' continues.",
},
'A scientist hypothesizes that a plant closes its leaves at night to reduce water loss. Which finding would most directly support this hypothesis?': {
  'The plant closes its leaves in the dark': 'Restates the behavior.',
  'The plant grows in dry regions': 'Location is not a test.',
  'Other plants do not close their leaves': 'Other plants are unrelated.',
},
'Text: "Survey respondents said they would pay more for products in recyclable packaging. Sales data, however, showed little change when recyclable options cost more." The text suggests that': {
  'recyclable packaging is cheaper': 'Not stated.',
  'surveys are always accurate': 'Not stated.',
  'people never buy recyclable products': 'Not stated.',
},
'Text: "Some historians argue that the printing press caused the spread of literacy. Others note that literacy rates were already rising in some cities before printing arrived." The second sentence': {
  'repeats the first claim': 'It complicates.',
  'proves the first claim': 'It complicates.',
  'changes the topic': 'Same topic.',
},
"The chef's approach to cooking is ___: she adjusts each recipe based on what is fresh at the market that morning. Which choice completes the text with the most logical and precise word?": {
  'rigid': 'Adjusting is not rigid.',
  'careless': 'Careful choices.',
  'expensive': 'Not cost.',
},
"The witness's account was ___, changing each time she told it, so investigators gave it little weight. Which choice completes the text with the most logical and precise word?": {
  'detailed': 'Detail is not inconsistency.',
  'credible': 'It was given little weight.',
  'brief': 'Length is not the issue.',
},
'The two studies reached different conclusions. ___, the authors agree that more research is needed. Which choice completes the text with the most logical transition?': {
  'Therefore': 'Not a result.',
  'For example': 'Not an example.',
  'Similarly': 'Not a similarity.',
},
"Notes: Svalbard Global Seed Vault stores seeds from around the world. It is built inside a mountain in Norway. It protects crop diversity against disasters. The student wants to explain the vault's purpose. Which choice best does so?": {
  'The vault is in Norway.': 'Location.',
  'The vault is inside a mountain.': 'Location.',
  'Seeds come from around the world.': 'Origin.',
},
}
