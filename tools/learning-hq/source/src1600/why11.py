# Why-not rationales generated from bankx2.py.
WHY = {
'If 4x + 9 = 37, what is the value of x?': {
  '6': 'x = 6 gives 33, not 37.',
  '11.5': '11.5 adds 9 instead of subtracting: 46 ÷ 4.',
  '28': '28 is 4x; divide by 4.',
},
'A streaming service costs $11 per month. How much does it cost for 9 months?': {
  '$90': '$90 is 9 × $10.',
  '$20': '$20 adds 11 + 9.',
  '$108': '$108 is 9 × $12.',
},
'What is 0.4 written as a percent?': {
  '4%': 'Misplaces the decimal: 0.4 = 40%.',
  '0.4%': '0.4% is 0.004.',
  '400%': '400% is 4.',
},
'Which expression is equivalent to 6x + 2x − 3?': {
  '5x': 'Drops the constant and subtracts instead of combining.',
  '8x + 3': 'Sign error on the constant.',
  '12x − 3': 'Multiplies 6 × 2 instead of adding.',
},
'A triangle has a base of 10 and a height of 6. What is its area?': {
  '60': '60 forgets the 1/2.',
  '16': '16 adds base and height.',
  '15': '15 halves twice.',
},
'If q(x) = x² + 1, what is q(4)?': {
  '9': '9 adds 4 + 4 + 1.',
  '16': '16 forgets the +1.',
  '25': '25 is (4 + 1)².',
},
'Pencils cost $0.35 each. How many pencils can be bought with $7?': {
  '35': '35 confuses the price with the count.',
  '2': '2 is 7 ÷ 3.5.',
  '24': '24 × $0.35 = $8.40, more than $7.',
},
'What is the y-intercept of y = 6x − 11?': {
  '6': '6 is the slope.',
  '11': 'Sign error: the constant is −11.',
  '−6': 'Mixes the slope and sign.',
},
'What is 25% of 64?': {
  '25': '25 is the percent, not the amount.',
  '6.4': 'Misplaces the decimal; 64 ÷ 4 = 16.',
  '40': '40 is 64 − 24.',
},
'Which point lies on the line y = x + 8?': {
  '(10, 2)': 'Swaps the coordinates: 2 ≠ 10 + 8.',
  '(0, −8)': 'Sign error: at x = 0, y = 8.',
  '(8, 0)': '0 ≠ 8 + 8.',
},
'If x/5 = 9, what is x?': {
  '14': 'Adds 5 + 9; multiply instead.',
  '1.8': 'Divides 9 by 5.',
  '4': 'Subtracts.',
},
'What is the perimeter of a square with side length 13?': {
  '169': '169 is the area.',
  '26': '26 is two sides.',
  '39': '39 is three sides.',
},
"Which inequality represents 'x is at least 12'?": {
  'x > 12': "'at least' includes 12.",
  'x ≤ 12': "'at least' means 12 or more.",
  'x < 12': 'That is less than 12.',
},
'If 2y − 7 = 15, what is y?': {
  '4': 'y = 4 gives 1, not 15.',
  '8': '8 is 15 − 7; it should be 15 + 7 = 22.',
  '22': '22 is 2y; divide by 2.',
},
'What is the mean of 6, 10, 14?': {
  '30': '30 is the sum.',
  '14': '14 is the largest.',
  '8': 'The mean is 30 ÷ 3 = 10, not 8.',
},
'A car uses 1 gallon of gas every 32 miles. How many gallons does it use for 160 miles?': {
  '4': '4 gallons covers only 128 miles.',
  '128': '128 is 160 − 32.',
  '6': '6 gallons covers 192 miles.',
},
'What is 3² + 4²?': {
  '49': '49 is (3 + 4)².',
  '14': '14 is 3 × 2 + 4 × 2.',
  '12': '12 is 3 × 4.',
},
'Which fraction is equal to 0.75?': {
  '7/5': '7/5 = 1.4.',
  '1/75': '1/75 is tiny.',
  '4/3': '4/3 is inverted.',
},
'A shirt costs $18 and a tax of 5% is added. What is the tax?': {
  '$9.00': '$9.00 is 50%.',
  '$1.80': '$1.80 is 10%.',
  '$0.50': '$0.50 is not 5% of $18.',
},
'If 3x = 2x + 13, what is x?': {
  '2.6': '2.6 is 13 ÷ 5.',
  '5': '5 adds 3 + 2.',
  '39': '39 is 3 × 13.',
},
'Line k has slope 2 and passes through (1, 5). What is the y-intercept of line k?': {
  '5': '5 is the y-value of the point.',
  '7': '7 adds 5 + 2; subtract instead.',
  '−3': 'Sign error: 5 = 2(1) + b gives b = 3.',
},
'A school buys notebooks for $2.50 each and folders for $1.25 each. It spends $40 on 10 notebooks and some folders. How many folders?': {
  '10': 'Ten notebooks cost $25; $15 left buys 12 folders, not 10.',
  '20': '20 folders cost $25, too much.',
  '8': '8 folders cost $10, leaving $5 unspent.',
},
'Which system has the solution (2, −1)?': {
  'x + y = 3 and x − y = 1': '(2, −1) gives x + y = 1, not 3.',
  'x + y = −1 and x − y = 2': '(2, −1) gives x + y = 1, not −1.',
  'x + y = 2 and x − y = −1': '(2, −1) gives x + y = 1, not 2.',
},
'A recipe needs 2/3 cup of oil to make 12 muffins. How much oil is needed for 30 muffins?': {
  '2 cups': '30/12 × 2/3 = 5/3, not 2.',
  '10/3 cups': '10/3 doubles 5/3.',
  '1 cup': '1 cup is too little.',
},
'If f(x) = 3x − 5 and f(a) = 16, what is a?': {
  '43': '43 is f(16).',
  '11/3': '11/3 subtracts 5: (16 − 5)/3.',
  '21': '21 is 16 + 5 without dividing by 3.',
},
"A store's price p after a 30% markup on cost c is": {
  'p = 0.3c': '0.3c is the markup alone.',
  'p = c + 30': 'Adds 30 dollars, not 30%.',
  'p = 0.7c': '0.7c is a 30% discount.',
},
'What is the solution to 4(x + 1) − 2 = 3x + 9?': {
  'x = 11': 'x = 11 gives 46 vs 42.',
  'x = 5': 'x = 5 gives 22 vs 24.',
  'x = −7': 'Sign error.',
},
'The scatterplot of hours studied (x) and score (y) has line of best fit y = 4x + 60. What does 4 represent?': {
  'The score with no studying': '60 is the score with no studying.',
  'The number of students': 'Not a count.',
  'The maximum score': 'No maximum is given.',
},
"A rectangle's length is 3 more than its width, and its area is 40. What is its width?": {
  '8': '8 is the length.',
  '4': '4 × 7 = 28, not 40.',
  '10': '10 × 13 = 130.',
},
'Which value is a solution of x² − 6x + 8 = 0?': {
  '−4': '(−4)² + 24 + 8 = 48, not 0.',
  '8': '64 − 48 + 8 = 24, not 0.',
  '6': '36 − 36 + 8 = 8, not 0.',
},
'What is the value of (−2)⁴?': {
  '−16': 'An even power of a negative is positive.',
  '8': '8 is (−2) × (−4); (−2)⁴ = 16.',
  '−8': 'An even power is positive.',
},
'A survey found 18 of 60 students prefer soccer. If the school has 900 students, about how many prefer soccer?': {
  '180': '180 is 20% of 900; 18/60 is 30%.',
  '300': '300 is 1/3 of 900.',
  '540': '540 is 60% of 900.',
},
'Which expression is equivalent to √(72)?': {
  '2√6': '2√6 = √24.',
  '36√2': '36√2 = √2,592.',
  '8√3': '8√3 = √192.',
},
'A line passes through (−1, 2) and (3, 10). What is its slope?': {
  '8': '8 is the rise only.',
  '1/2': 'Inverted.',
  '4': '4 is the run only.',
},
'The sum of two numbers is 50 and their difference is 14. What is the larger number?': {
  '18': '18 is the smaller number.',
  '36': '36 + 14 = 50, but their difference is 22, not 14.',
  '25': '25 is half of 50.',
},
'If 0.2x + 1.5 = 4.7, what is x?': {
  '6.2': '6.2 adds 1.5.',
  '32': '32 doubles.',
  '1.6': 'Misplaces the decimal.',
},
'A circular garden path has radius 15 meters. What is the length of an arc of the path with central angle 48°?': {
  '30π meters': '30π is the whole circumference.',
  '2π meters': '2π is half.',
  '8π meters': '8π is double.',
},
'How many solutions does 3(x − 2) = 3x − 6 have?': {
  'None': 'Both sides are 3x − 6.',
  'Exactly one': 'Both sides are identical.',
  'Exactly two': 'A linear equation cannot have two.',
},
'How many solutions does 2(x + 4) = 2x + 5 have?': {
  'Infinitely many': '2x + 8 can never equal 2x + 5.',
  'Exactly one': 'The sides differ by 3.',
  'Exactly two': 'There is no x that works.',
},
'Which equation describes a line perpendicular to y = (1/3)x + 2?': {
  'y = 3x + 1': 'Same slope sign, not the negative reciprocal.',
  'y = (1/3)x − 2': 'Parallel.',
  'y = −(1/3)x': 'Opposite sign only.',
},
'The table shows t = 0, 1, 2 with N = 50, 100, 200. Which function fits?': {
  'N = 50t + 50': 'Linear gives 150 at t = 2, not 200.',
  'N = 100t': '100t gives 0 at t = 0.',
  'N = 50 + 2t': 'Grows by 2 each step.',
},
'A bag has 5 red and 15 blue chips. What percent are red?': {
  '33%': '33% is 5/15, red to blue.',
  '5%': '5 is the count.',
  '75%': '75% is blue.',
},
'Which is equivalent to x²y³ · xy²?': {
  'x²y⁶': 'Adds x-exponents wrong, multiplies y.',
  'x³y⁶': 'Multiplies y-exponents.',
  'x²y⁵': "Leaves out x's added exponent.",
},
'If the median of 3, 8, x, 12, 15 (in order) is 10, what is x?': {
  '9': '9 is not the middle value of 10.',
  '11': '11 is not 10.',
  '8': '8 is not 10.',
},
'A right triangle has legs 5 and 12. What is the hypotenuse?': {
  '17': '17 adds the legs.',
  '15': '15 is not √169.',
  '60': '60 is 5 × 12.',
},
'If y = 2x² and x = −3, what is y?': {
  '−18': 'Squaring −3 gives +9.',
  '36': 'Doubles 18.',
  '12': '12 multiplies 2 × 3 × 2.',
},
'A 15% tip on a $46 bill is closest to': {
  '$4.60': '$4.60 is 10%.',
  '$9.20': '$9.20 is 20%.',
  '$5.50': '$5.50 is 12%.',
},
'Which value of x makes (x + 2)/5 = (x − 1)/2 true?': {
  '−3': 'Sign error.',
  '4': 'x = 4 gives 6/5 vs 3/2.',
  '1': 'x = 1 gives 3/5 vs 0.',
},
'For what value of k does x² + kx + 16 = 0 have exactly one real solution, if k > 0?': {
  '4': 'k = 4 gives a negative discriminant.',
  '16': '16 is the constant.',
  '32': '32 doubles 16.',
},
'If 2^(x + 3) = 32, what is x?': {
  '5': '5 is x + 3.',
  '8': '8 is 2³.',
  '3': '2⁶ = 64, not 32.',
},
"The function h(t) = −16t² + 64t gives a ball's height in feet. What is the maximum height?": {
  '32 feet': 'At the vertex t = 2 the height is −64 + 128 = 64, not 32.',
  '128 feet': '128 doubles the maximum.',
  '16 feet': '16 is the coefficient.',
},
'A quantity decreases by 20% and then increases by 20%. The final amount compared with the original is': {
  'the same': 'The second 20% applies to a smaller amount.',
  '4% more': '0.8 × 1.2 = 0.96.',
  '20% less': '20% ignores the increase.',
},
'If x − 1/x = 4, what is x² + 1/x²?': {
  '16': '16 forgets the +2 from squaring.',
  '14': '14 subtracts 2.',
  '20': '20 adds 4.',
},
'In a right triangle, tan A = 7/24. What is cos A?': {
  '7/25': '7/25 is sin A.',
  '24/7': '24/7 is cot A.',
  '25/24': 'Inverted.',
},
'The graph of y = (x − 3)(x + 5) crosses the x-axis at which points?': {
  'x = −3 and x = 5': 'Sign error.',
  'x = 3 and x = 5': 'Sign error on −5.',
  'x = −15': '−15 is the product.',
},
'What is the minimum value of y = x² − 10x + 31?': {
  '31': '31 is the constant.',
  '5': '5 is the x-value of the vertex.',
  '−6': 'Sign error.',
},
'If a/b = 3/5 and b/c = 10/7, what is a/c?': {
  '3/7': '3/7 drops the 10/5 = 2 factor.',
  '13/12': '(3 + 10)/(5 + 7) adds instead of multiplying.',
  '21/50': '21/50 divides.',
},
"A circle's equation is (x − 1)² + (y + 4)² = 49. Which point lies on the circle?": {
  '(1, 4)': 'Sign error on y.',
  '(7, −4)': 'Distance 6, not 7.',
  '(0, 0)': 'Distance √17 ≈ 4.1.',
},
'The sum of the solutions of 2x² − 7x + 3 = 0 is': {
  '3/2': '3/2 is the product.',
  '−7/2': 'Sign error.',
  '7': '7 forgets to divide by 2.',
},
'For what value of c does the system 3x − 2y = 12 and 6x − 4y = c have infinitely many solutions?': {
  '12': '12 gives a parallel line.',
  '6': '6 gives a parallel line.',
  '36': '36 gives a parallel line.',
},
"A cylinder and a cone share the same radius and height. The cylinder's volume is 60π. What is the cone's volume?": {
  '60π': 'A cone is 1/3 of the cylinder.',
  '180π': '180π triples.',
  '30π': '30π halves.',
},
'The expression (x² + 5x + 6)/(x² − 4) simplifies to which, for x ≠ ±2?': {
  '(x + 3)/(x + 2)': 'Wrong factor cancelled.',
  '(x + 2)/(x − 3)': 'Inverted.',
  'x + 3': 'Leaves out the denominator.',
},
'If f(x) = 2^x, what is f(5) − f(4)?': {
  '2': '2 is f(1).',
  '32': '32 is f(5).',
  '8': '8 is f(3).',
},
"A data set's standard deviation is 4. If every value is multiplied by 3, the new standard deviation is": {
  '4': 'Multiplying values multiplies spread.',
  '7': '7 adds 3.',
  '36': '36 multiplies by 9.',
},
'In triangle ABC, angle A = 60° and angle B = 2 × angle C. What is angle C?': {
  '60°': '60° is A.',
  '80°': '80° is B.',
  '20°': '20° is half of C.',
},
'Which value of x satisfies √(x + 7) = x − 5?': {
  '2': 'x = 2 gives 3 vs −3.',
  '9 and 2': '2 is extraneous.',
  '−9': '√(−2) is not real.',
},
'A population grows from 1,200 to 1,500 in one year. If it keeps growing by the same percent, what is it after another year?': {
  '1,800': '1,800 adds 300 again; the growth is 25%.',
  '1,750': '1,750 is not 25% more.',
  '2,000': '2,000 is too much.',
},
"Points (2, 3) and (8, 11) are endpoints of a diameter. What is the circle's center?": {
  '(6, 8)': '6 and 8 are the differences.',
  '(3, 4)': 'Half the differences.',
  '(10, 14)': 'Sums.',
},
"The chef's soup was so ___ that diners asked for the recipe. Which choice completes the text with the most logical and precise word?": {
  'bland': 'Bland soup would not be requested.',
  'cold': 'Temperature does not explain it.',
  'spilled': "Spilled soup can't be eaten.",
},
'The museum guard was ___; he noticed every visitor who came too close to the paintings. Which choice completes the text with the most logical and precise word?': {
  'sleepy': 'He noticed everyone, so not sleepy.',
  'careless': 'Not careless.',
  'absent': 'He was there.',
},
'After weeks without rain, the river was nearly ___. Which choice completes the text with the most logical and precise word?': {
  'flooded': 'No rain means low water.',
  'frozen': 'Not frozen.',
  'loud': 'Not loud.',
},
"Which choice conforms to the conventions of Standard English? 'The students ___ their projects yesterday.'": {
  'present': "Present tense; 'yesterday' needs past.",
  'presents': 'Singular present.',
  'will present': 'Future.',
},
"Which choice conforms to the conventions of Standard English? 'My brother and I ___ to the concert.'": {
  'goes': 'Singular.',
  'is going': 'Singular.',
  'has went': "'has went' is not standard.",
},
"Which choice conforms to the conventions of Standard English? 'The garden has roses, tulips ___ daisies.'": {
  '; and': 'A semicolon is not used.',
  ': and': 'A colon is not used.',
  'and,': "The comma goes before 'and'.",
},
"Which choice conforms to the conventions of Standard English? 'The ___ tail wagged happily.'": {
  'dogs': 'Missing apostrophe.',
  "dogs's": 'Not standard.',
  'dog': 'Missing possession.',
},
"Which transition best completes the text? 'It started to rain. ___, we went inside.'": {
  'However': 'No contrast.',
  'For example': 'Not an example.',
  'Similarly': 'Not similar.',
},
"Which transition best completes the text? 'Some birds migrate. ___, robins often fly south for the winter.'": {
  'However': 'No contrast.',
  'Instead': 'Not replaced.',
  'Nevertheless': 'No contrast.',
},
"Text: 'The town's library added evening hours, and visits by working adults doubled.' Which choice best states the main idea?": {
  'The library closed': 'It added hours.',
  'Working adults dislike libraries': 'They visited more.',
  'Visits fell': 'Visits doubled.',
},
"Text: 'Penguins cannot fly, but they are excellent swimmers.' According to the text, penguins": {
  'fly long distances': 'They cannot fly.',
  'cannot swim': 'They swim well.',
  'live in deserts': 'Not mentioned.',
},
"Text: 'The bakery sold out of bread by noon every day that week.' What does this suggest?": {
  'No one liked the bread': 'It sold out.',
  'The bakery was closed': 'It was open.',
  'Bread was free': 'Not stated.',
},
"Text: 'Maya practiced piano every morning before school.' This sentence mainly shows Maya's": {
  'laziness': 'Daily practice is not lazy.',
  'boredom': 'Not stated.',
  'anger': 'Not stated.',
},
"Which choice conforms to the conventions of Standard English? 'Our team ___ the trophy last spring.'": {
  'wins': 'Present.',
  'winning': 'Not a main verb.',
  'will win': 'Future.',
},
"Which choice conforms to the conventions of Standard English? 'There ___ many reasons to recycle.'": {
  'is': "'reasons' is plural.",
  'was': 'Singular.',
  'has': 'Not standard.',
},
"Which choice conforms to the conventions of Standard English? 'Each player ___ a uniform.'": {
  'have': "'Each' is singular.",
  'are having': 'Plural.',
  'were': 'Plural.',
},
"Text: 'The scientist repeated the experiment three times to be sure of the results.' Why did the scientist repeat it?": {
  'To waste time': 'Not stated.',
  'Because the first try was perfect': 'It was being checked.',
  'To change the topic': 'Not stated.',
},
"Which choice best completes the text? 'Lightning is very hot; ___, it can heat the surrounding air to about five times the temperature of the Sun's surface.'": {
  'however': 'No contrast.',
  'for example,': 'Not an example.',
  'similarly': 'Not similar.',
},
"The historian's account was ___, drawing on letters, diaries and official records. Which choice completes the text with the most logical and precise word?": {
  'fictional': 'Uses records, so not fictional.',
  'brief': 'Not brief.',
  'careless': 'Not careless.',
},
'Although the plan seemed ___ at first, it proved effective. Which choice completes the text with the most logical and precise word?': {
  'brilliant': "'Although' needs a negative first view.",
  'obvious': 'Not a contrast.',
  'complete': 'Not a contrast.',
},
'The negotiator remained ___ even when others raised their voices. Which choice completes the text with the most logical and precise word?': {
  'furious': 'Not furious.',
  'absent': 'Not absent.',
  'confused': 'Not confused.',
},
"Which choice conforms to the conventions of Standard English? 'The committee members ___ their votes after a long debate.'": {
  'casts': 'Singular.',
  'is casting': 'Singular.',
  'has cast': 'Singular.',
},
"Which choice conforms to the conventions of Standard English? 'The novel's ___ a young inventor, faces many setbacks.'": {
  'protagonist': 'Needs commas around the appositive.',
  'protagonist;': 'A semicolon breaks the sentence.',
  'protagonist:': 'A colon breaks the sentence.',
},
"Which choice conforms to the conventions of Standard English? 'The city installed solar panels on its ___ it also planted rooftop gardens.'": {
  'schools,': 'Comma splice.',
  'schools': 'Run-on.',
  'schools, and,': 'Extra comma.',
},
"Which choice conforms to the conventions of Standard English? 'By next June, the engineers ___ the new bridge.'": {
  'completed': "Past does not fit 'by next June'.",
  'complete': 'Present does not fit.',
  'had completed': 'Past perfect does not fit.',
},
"Which choice conforms to the conventions of Standard English? 'The data set, which includes responses from 2,000 ___ shows a clear trend.'": {
  'people': 'Needs a closing comma.',
  'people;': 'A semicolon breaks it.',
  'people:': 'A colon breaks it.',
},
"Which transition best completes the text? 'The first experiment showed no effect. ___, the second, larger study found a small but clear benefit.'": {
  'Therefore': 'Not a result.',
  'Similarly': 'Not similar.',
  'For example': 'Not an example.',
},
"Which transition best completes the text? 'Electric cars produce no tailpipe emissions. ___, their overall impact depends on how electricity is generated.'": {
  'Thus': 'Not a result.',
  'For instance': 'Not an example.',
  'Likewise': 'Not similar.',
},
"Which transition best completes the text? 'The bridge's design reduced material costs. ___, it was completed months ahead of schedule.'": {
  'However': 'No contrast.',
  'Instead': 'Not replaced.',
  'Otherwise': 'Not a condition.',
},
"Text: 'Researchers found that students who slept at least eight hours before an exam scored higher on average than those who slept less.' Which claim does this most directly support?": {
  'Sleep guarantees perfect scores': 'Too strong.',
  'Studying is unnecessary': 'Not shown.',
  'Exams cause sleep loss': 'Reverses the link.',
},
"Text: 'The ancient city's streets were laid out in a precise grid, and drainage channels ran beneath them.' What can reasonably be inferred?": {
  'The city was built randomly': 'Planning, not random.',
  'The city had no rain': 'Drains suggest rain.',
  'The city was abandoned immediately': 'Not stated.',
},
"Text: 'The poet's later work abandons rhyme in favor of looser rhythms that echo conversation.' The text suggests that the poet's style": {
  'never changed': 'It changed.',
  'became more rhymed': 'Less rhyme.',
  'was always conversational': 'It changed.',
},
"A student's notes: The Mariana Trench is the deepest known part of the ocean. Its deepest point is about 11,000 meters. Few crewed vessels have reached it. The student wants to emphasize how hard it is to reach. Which choice best does so?": {
  'The Mariana Trench is in the ocean.': 'Location only.',
  'The Mariana Trench is deep.': 'Does not mention difficulty.',
  'Many people study the ocean.': 'Off topic.',
},
"A student's notes: Marie Tharp (1920–2006) was a geologist and cartographer. She mapped the ocean floor using sonar data. Her maps revealed the Mid-Atlantic Ridge's rift valley. The student wants to explain Tharp's contribution. Which choice best does so?": {
  'Marie Tharp was born in 1920.': 'Date only.',
  'Marie Tharp died in 2006.': 'Date only.',
  'Sonar uses sound.': 'Off topic.',
},
"Text: 'The tortoise's slow metabolism allows it to survive long periods without food.' As used in the text, 'allows' most nearly means": {
  'forbids': 'Not forbids.',
  'requires': 'Not requires.',
  'describes': 'Not describes.',
},
"Text: 'The report offered a sober assessment of the project's risks.' As used in the text, 'sober' most nearly means": {
  'not drunk': 'Not the literal sense.',
  'dull-colored': 'Not color.',
  'cheerful': 'Not cheerful.',
},
"Text: 'The mayor's proposal drew a tepid response from the council.' As used in the text, 'tepid' most nearly means": {
  'warm': 'Not warm.',
  'angry': 'Not angry.',
  'excited': 'Not excited.',
},
'Table: Bike rentals per day — Monday 120, Tuesday 135, Wednesday 90 (rain), Thursday 140. Which statement is best supported?': {
  'Rentals rose every day': 'Wednesday fell.',
  'Rain increased rentals': 'Rain lowered rentals.',
  'Thursday had the fewest rentals': 'Wednesday was fewest.',
},
"Graph description: A town's population was 8,000 in 2000 and 12,000 in 2020. Which choice correctly completes the claim? 'Over 20 years, the population grew by ___.'": {
  '4%': '4,000 is 50% of 8,000, not 4%.',
  '33%': '33% uses 12,000 as the base.',
  '150%': '150% is the new size relative to the old.',
},
"Which choice conforms to the conventions of Standard English? 'The orchestra played three ___ a symphony, a concerto and an overture.'": {
  'works;': 'A semicolon cannot introduce a list.',
  'works,': 'A comma is unclear.',
  'works—,': 'Not standard.',
},
"Which choice conforms to the conventions of Standard English? 'Either the coach or the players ___ the equipment.'": {
  'carries': "With 'either... or', the verb agrees with 'players' (plural).",
  'is carrying': 'Singular.',
  'has carried': 'Singular.',
},
"Which choice conforms to the conventions of Standard English? 'Startled by the noise, ___.'": {
  'the woods filled with running deer': 'Dangling.',
  "running was the deer's response": 'Dangling.',
  'the noise made the deer run': 'Dangling.',
},
"Which choice conforms to the conventions of Standard English? 'Ruth Bader Ginsburg, who served on the Supreme Court for 27 years, ___ known for her dissents.'": {
  'being': 'Not a main verb.',
  'to be': 'Not a main verb.',
  'having been': 'Not a main verb.',
},
"Text 1: 'Year-round schooling prevents summer learning loss.' Text 2: 'Studies show year-round calendars redistribute breaks but do not always increase total learning time.' Text 2 most directly": {
  'agrees completely': 'It questions.',
  'discusses sports': 'Off topic.',
  'rejects all schools': 'It does not reject schools.',
},
"Text: 'While the composer was celebrated in Vienna, she was nearly unknown in her hometown.' What is the function of 'While'?": {
  'It shows time only': 'Not only time.',
  'It gives an example': 'Not an example.',
  'It shows cause': 'Not cause.',
},
"Text: 'A study found that people who walked in a park reported lower stress than people who walked along a busy street.' Which finding would most strengthen the study's conclusion about parks?": {
  'Participants chose their route': 'Self-selection weakens it.',
  'Only one person was studied': 'One person weakens it.',
  'The walks were different lengths': 'Uneven walks weaken it.',
},
"Text: 'The factory reduced its water use by 40% after installing a recycling system, though installation took a year.' Which choice best summarizes the text?": {
  'The factory used more water': 'Water use fell.',
  'Installation was quick': 'Installation took a year.',
  'The factory closed': 'Not stated.',
},
"Text: 'The violinist practiced difficult passages slowly, gradually increasing speed.' The sentence mainly shows the violinist's": {
  'carelessness': 'Methodical, not careless.',
  'impatience': 'Slow practice is patient.',
  'disinterest': 'Shows interest.',
},
"Which choice conforms to the conventions of Standard English? 'The museum's collection ___ artifacts from six continents.'": {
  'include': "'collection' is singular.",
  'are including': 'Plural.',
  'have included': 'Plural.',
},
"The critic praised the novel's ___ structure, in which each chapter reveals a different character's version of the same day. Which choice completes the text with the most logical and precise word?": {
  'linear': 'Multiple versions are not linear.',
  'simplistic': 'Not simple.',
  'chronological': 'Not just chronological.',
},
'Though initially dismissed as ___, the theory gained acceptance once new fossil evidence supported it. Which choice completes the text with the most logical and precise word?': {
  'proven': "'proven' does not contrast.",
  'conventional': 'Not conventional.',
  'obvious': 'Not obvious.',
},
"The economist's forecast was deliberately ___, avoiding precise predictions in an uncertain market. Which choice completes the text with the most logical and precise word?": {
  'definitive': 'Avoided precision, so not definitive.',
  'exuberant': 'Not exuberant.',
  'erroneous': 'Not erroneous.',
},
"Text: 'Some ecologists argue that removing invasive species always benefits native ecosystems. Yet in several wetlands, removing invasive plants without replanting natives led to erosion and further invasion.' Which choice best describes the function of the second sentence?": {
  'It supports the claim fully': 'It does not support.',
  "It defines 'invasive species'": 'No definition.',
  'It changes the topic': 'Same topic.',
},
"Text: 'Early studies suggested that the drug improved memory. However, those studies lacked control groups, and a later controlled trial found no effect.' Which choice best describes the overall structure?": {
  'A definition followed by examples': 'No definition.',
  'A chronological biography': 'Not a biography.',
  'A list of advantages': 'Not a list.',
},
"Text 1: 'Social media isolates teenagers.' Text 2: 'Effects of social media vary: for some teens it builds connection, for others it increases isolation, depending on how it is used.' How would the author of Text 2 most likely respond to Text 1?": {
  'By agreeing fully': 'Not agree.',
  'By denying teens use social media': 'Not stated.',
  'By discussing television': 'Off topic.',
},
"Text: 'The novelist's sentences are long and winding, mirroring the narrator's restless mind.' What is the relationship the text identifies?": {
  'The style contradicts the character': 'It matches.',
  'The style is unrelated to the character': 'It is related.',
  'The narrator dislikes long sentences': 'Not stated.',
},
"Text: 'Because the fossils were found in rock layers of different ages, researchers concluded the species survived for millions of years.' Which assumption underlies this conclusion?": {
  'Rock layers are all the same age': 'Different ages are needed.',
  'Fossils move between layers frequently': 'Would undermine it.',
  'The species lived only briefly': 'Contradicts it.',
},
"Which choice conforms to the conventions of Standard English? 'The theory, along with its many critics' objections, ___ discussed in the article.'": {
  'are': "'theory' is singular.",
  'were': 'Plural.',
  'have been': 'Plural.',
},
"Which choice conforms to the conventions of Standard English? 'The researchers tested three variables—temperature, humidity and ___ to see which affected growth.'": {
  'light,': 'Needs a closing dash to match the opening dash.',
  'light;': 'A semicolon breaks it.',
  'light': 'Missing punctuation.',
},
"Which choice conforms to the conventions of Standard English? 'Not only did the team finish early, ___ under budget.'": {
  'but also finished': "'but also finished' has no subject.",
  'they also finished': 'Comma splice.',
  'and also finishing': 'Not parallel.',
},
"Which transition best completes the text? 'The vaccine was highly effective in trials. ___, public health officials cautioned that real-world effectiveness might be lower.'": {
  'Consequently': 'Not a result.',
  'For instance': 'Not an example.',
  'Similarly': 'Not similar.',
},
"Which transition best completes the text? 'Few historians doubt the treaty's importance. ___, they disagree sharply about its causes.'": {
  'As a result': 'Not a result.',
  'For example': 'Not an example.',
  'In other words': 'Not a restatement.',
},
"Text: 'The architect insisted that the library's windows face north, so that steady, indirect light would protect the manuscripts.' Which choice best states the reasoning?": {
  'North-facing windows are cheaper': 'Cost is not mentioned.',
  'Manuscripts need direct sunlight': 'The opposite.',
  'The architect preferred the view': 'View is not mentioned.',
},
'Table: Test scores — Group A (tutoring): before 70, after 82; Group B (no tutoring): before 71, after 74. Which conclusion is best supported?': {
  'Group B improved more': 'A gained 12, B gained 3.',
  'Neither group improved': 'Both rose.',
  'Tutoring lowered scores': 'Scores rose.',
},
"Text: 'The species thrives in polluted harbors where competitors cannot survive, an advantage that has allowed it to spread rapidly.' The text suggests that the species' spread is mainly due to": {
  'a lack of food': 'Not stated.',
  'human protection': 'Not stated.',
  'cold water': 'Not stated.',
},
"Text: 'The author claims that cities with more green space have healthier residents.' Which finding, if true, would most weaken a causal interpretation?": {
  'Green space reduces heat': 'Supports a benefit.',
  'Parks encourage walking': 'Supports a benefit.',
  'Trees filter air': 'Supports a benefit.',
},
"Text: 'In her memoir, the scientist describes failure not as an obstacle but as information.' What does the phrase 'as information' suggest about her view?": {
  'Failures should be hidden': 'She uses them.',
  'Failures are always final': 'Not final.',
  'Information causes failure': 'Reversed.',
},
}
