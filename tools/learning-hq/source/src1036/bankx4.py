# Added 2026-12-08 (bank growth round 4, reaching 1,000): ACT English, Math, and one Reading and one Science
# passage set. Original McLearn Media items, not ACT questions. bankx4 sorts after bankx3.
PASSAGES = [
{
"id": "actR13", "cat": "Reading",
"title": "Natural Science: adapted from an original article, \"Why Leaves Change Color\"",
"text": """Each autumn, the forests of the northeastern United States turn red, orange and gold, and visitors drive hundreds of miles to see them. The colors seem to appear suddenly, but most of them were present all along, hidden.

A green leaf is green because it is packed with chlorophyll, the pigment that captures sunlight for photosynthesis. Chlorophyll is constantly broken down and rebuilt during the growing season. Leaves also contain carotenoids, yellow and orange pigments that help capture light and protect the leaf from damage. In summer, there is so much chlorophyll that the carotenoids are masked.

As days shorten in late summer and early autumn, trees begin preparing to drop their leaves. They stop making new chlorophyll and break down the existing chlorophyll, recovering valuable nutrients such as nitrogen to store over winter. As the green fades, the yellows and oranges that were there all along become visible.

Reds and purples are different. They come mostly from anthocyanins, pigments that many trees produce fresh in autumn rather than keeping all year. Producing anthocyanins costs the tree energy at the very moment it is shutting down its leaves, which has puzzled scientists. One leading idea is that anthocyanins act as a kind of sunscreen, protecting the leaf's machinery from light damage while nutrients are being recovered. Another idea, more debated, is that bright red signals to insects that a tree is healthy and well defended.

Weather shapes the display. Sunny days produce more sugars in the leaves, and cool nights trap those sugars there, which favors anthocyanin production. A season of bright days and cool but not freezing nights tends to produce the most brilliant reds. A warm, cloudy autumn, or an early hard frost, often produces duller colors. So when visitors ask whether this will be a good year for leaves, the honest answer is that it depends on the weeks still ahead."""
,
"qs": [
("The main purpose of the passage about autumn leaves is to:",
 ["explain where autumn leaf colors come from and what affects them", "argue that visitors should avoid forests in autumn", "describe the history of the northeastern United States", "explain how to grow trees"], 0, "The passage explains pigments and the weather's role."),
("According to the passage, yellow and orange autumn colors come mainly from:",
 ["carotenoids that were present in the leaf all summer", "anthocyanins made in autumn", "chlorophyll", "insects"], 0, "Carotenoids, present in the leaf all summer, show once the green fades."),
("According to the passage, trees break down chlorophyll in autumn partly to:",
 ["recover nutrients such as nitrogen for the winter", "attract tourists", "make more chlorophyll", "produce carotenoids"], 0, "The third paragraph says so."),
("The passage states that red colors differ from yellow colors in that red pigments:",
 ["are often produced fresh in autumn", "are present all summer", "come from chlorophyll", "appear only after frost"], 0, "Anthocyanins are made in autumn rather than kept all year."),
("The author describes anthocyanin production as puzzling because it:",
 ["costs energy just as the tree is shutting down its leaves", "happens only in summer", "makes leaves green", "has no effect on color"], 0, "The fourth paragraph explains the puzzle."),
("The 'sunscreen' idea suggests that anthocyanins:",
 ["protect the leaf from light damage while nutrients are recovered", "attract birds", "make sugar", "cause leaves to fall"], 0, "That is how the passage describes the idea."),
("Based on the passage, which weather would most likely produce the brightest reds?",
 ["Sunny days with cool but not freezing nights", "Warm, cloudy days", "An early hard frost", "Constant rain"], 0, "The final paragraph names these conditions."),
("The author's final sentence suggests that predictions about leaf color are:",
 ["uncertain until the remaining weather is known", "always accurate", "impossible to make in any year", "based only on tree age"], 0, "It 'depends on the weeks still ahead.'"),
]},
{
"id": "actS19", "cat": "Science",
"title": "Insulating a cup of hot water",
"text": """Students tested how well different materials keep water hot. In each trial, 200 mL of water at 80°C was poured into a steel cup wrapped in one material. The temperature was recorded every 10 minutes for 30 minutes. Room temperature was 22°C in every trial.

| Wrapping | 0 min (°C) | 10 min (°C) | 20 min (°C) | 30 min (°C) |
| None | 80 | 64 | 53 | 45 |
| Aluminum foil | 80 | 66 | 56 | 48 |
| Cotton cloth | 80 | 70 | 62 | 56 |
| Foam sleeve | 80 | 74 | 69 | 65 |

The students then repeated the foam sleeve trial with a lid on the cup. After 30 minutes, the water was at 71°C."""
,
"qs": [
("Which wrapping kept the water hottest after 30 minutes without a lid?",
 ["Foam sleeve", "Cotton cloth", "Aluminum foil", "None"], 0, "65°C is the highest 30-minute value."),
("For the unwrapped cup, how much did the temperature fall in the first 10 minutes?",
 ["16°C", "11°C", "8°C", "35°C"], 0, "80 − 64 = 16."),
("For every wrapping, the temperature dropped fastest during:",
 ["the first 10 minutes", "the last 10 minutes", "the middle 10 minutes", "all intervals equally"], 0, "Each first drop is the largest, since the water is hottest then."),
("Which variable was held constant in all trials?",
 ["The starting water volume and temperature", "The wrapping material", "The temperature at 30 minutes", "Whether a lid was used"], 0, "Each trial used 200 mL at 80°C."),
("Comparing the foam trials with and without a lid suggests that:",
 ["the lid reduced heat loss from the top of the cup", "the lid made no difference", "the lid increased heat loss", "foam does not insulate"], 0, "71°C with a lid compared with 65°C without."),
("If the unwrapped trial had continued for many hours, the water's temperature would most likely approach:",
 ["22°C", "0°C", "45°C", "80°C"], 0, "Water cools toward room temperature, 22°C."),
]},
]

CAT = "English"
Q = [
("Which choice is correct? 'The herd of cattle ___ grazing near the river.'", ["was", "were", "are", "have been"], 0, "'Herd' acts as a single unit here."),
("Which choice is correct? 'Mathematics ___ my favorite subject.'", ["is", "are", "were", "have been"], 0, "'Mathematics' is singular despite the -s."),
("Which choice punctuates correctly? 'After the game ended ___ the fans rushed onto the field.'", [",", ";", ":", "(no punctuation) and"], 0, "A comma follows an introductory dependent clause."),
("Which choice is correct? 'The novel, ___ was published in 1960, won a major award.'", ["which", "that", "who", "whom"], 0, "'Which' introduces a nonessential clause about a thing."),
("Which choice avoids a comma splice? 'The power went out ___ we lit candles.'", [", so", ",", " so,", ";,"], 0, "A comma plus 'so' joins two independent clauses."),
("Which choice is most concise? 'He returned back to his hometown.'", ["He returned to his hometown.", "He returned back again to his hometown.", "He went back and returned to his hometown.", "He returned back home to his hometown."], 0, "'Returned back' is redundant."),
("Which choice is correct? 'The coach praised Maria and ___ for our effort.'", ["me", "I", "myself", "mine"], 0, "'Me' is an object of 'praised'."),
("Which choice is correct? 'Everyone in the choir ___ the song.'", ["knows", "know", "are knowing", "have known"], 0, "'Everyone' is singular."),
("Which choice is correct? 'The bakery, ___ bread is famous, opens at six.'", ["whose", "who's", "which", "that's"], 0, "'Whose' shows possession."),
("Which choice is correct? 'Walking along the beach, ___.'", ["we found a sand dollar", "a sand dollar was found", "the sand dollar appeared", "finding a sand dollar happened"], 0, "The walkers must follow the modifier."),
("Which transition best fits? 'The test was difficult. ___, most students passed.'", ["Still", "Therefore", "For example", "Similarly"], 0, "The second sentence contrasts with the first."),
("Which transition best fits? 'The roads were icy. ___, schools closed for the day.'", ["As a result", "However", "For example", "In contrast"], 0, "Closing schools is a result of icy roads."),
("Which choice is correct? 'The company announced ___ new logo yesterday.'", ["its", "it's", "its'", "it is"], 0, "'Its' is the possessive; 'it's' means 'it is'."),
("Which choice is correct? 'Of the three runners, Jo is the ___.'", ["fastest", "faster", "most fast", "more faster"], 0, "Use the superlative for three or more."),
("Which choice correctly forms the plural possessive? 'The two ___ backpacks were identical.'", ["sisters'", "sister's", "sisters's", "sisters"], 0, "Plural 'sisters' takes an apostrophe after the -s."),
("Which choice keeps the list parallel? 'We cleaned the kitchen, washed the windows and ___.'", ["swept the porch", "sweeping the porch", "to sweep the porch", "the porch was swept"], 0, "All items are past-tense verb phrases."),
("Which choice is correct? 'I wish I ___ taller.'", ["were", "was being", "am", "be"], 0, "The subjunctive 'were' follows 'wish'."),
("Which choice correctly uses a colon? 'She had one goal ___ to finish the marathon.'", [":", ";", ", and", "(no punctuation) which"], 0, "A colon introduces an explanation after a complete clause."),
("Which choice is correct? 'The pair of shoes ___ on sale.'", ["is", "are", "were", "have been"], 0, "'Pair' is singular."),
("Which choice best maintains formal style? 'The findings ___ further study.'", ["warrant", "totally need", "are begging for", "kinda call for"], 0, "'Warrant' is formal and precise."),
("A writer wants to add a sentence supporting the claim that bikes reduce traffic. Which choice fits best?", ["In one city, a bike-lane network cut downtown car trips by 12% in two years.", "Bikes come in many sizes.", "Some people ride bikes for fun.", "Bike helmets are important."], 0, "Only this sentence supports the traffic claim with evidence."),
("Which choice is correct? 'The teacher, as well as her students, ___ excited.'", ["was", "were", "are", "have been"], 0, "'As well as her students' does not change the singular subject."),
("Which choice is correct? 'The soup smells ___.'", ["good", "well", "goodly", "better than"], 0, "After the linking verb 'smells', use the adjective."),
("Which choice is correct? 'The rule will ___ next week.'", ["take effect", "take affect", "make affect", "effect"], 0, "The idiom is 'take effect'."),
("Which choice is correct? 'She has ___ money than her brother.'", ["less", "fewer", "least", "lesser"], 0, "'Money' is noncount, so 'less'."),
("Which choice is correct? 'We would have won if we ___ practiced more.'", ["had", "would have", "have", "would of"], 0, "The past conditional uses 'had'."),
("Which choice best combines the sentences? 'The park is large. It has three ponds.'", ["The large park has three ponds.", "The park is large, it has three ponds.", "The park, it is large and has three ponds.", "Large, the park has, three ponds."], 0, "The combined sentence is concise and correct."),
("Which choice is correct? 'The cat likes to ___ in the sun.'", ["lie", "lay", "laid", "lain"], 0, "'Lie' means to recline."),
]

CAT2 = "Math"
Q2 = [
("If 7x − 9 = 4x + 12, what is x?", ["7", "3", "21", "1"], 0, "3x = 21, so x = 7."),
("What is the slope of the line through (3, −1) and (7, 11)?", ["3", "1/3", "−3", "12"], 0, "(11 − (−1))/(7 − 3) = 12/4 = 3."),
("What is 45% of 120?", ["54", "45", "5.4", "66"], 0, "0.45 × 120 = 54."),
("If k(x) = x² + 4x, what is k(−3)?", ["−3", "21", "3", "−21"], 0, "9 − 12 = −3."),
("What is the area of a circle with radius 7?", ["49π", "14π", "7π", "98π"], 0, "π(7²) = 49π."),
("Solve x² − 11x + 24 = 0.", ["x = 3 or x = 8", "x = −3 or x = −8", "x = 4 or x = 6", "x = 2 or x = 12"], 0, "(x − 3)(x − 8) = 0."),
("A price rises from $50 to $65. What is the percent increase?", ["30%", "15%", "23%", "65%"], 0, "15/50 = 0.30 = 30%."),
("What is the range of 12, 5, 19, 8, 3?", ["16", "19", "9.4", "14"], 0, "19 − 3 = 16."),
("What is 3⁴ ÷ 3²?", ["9", "3", "27", "81"], 0, "3⁽⁴⁻²⁾ = 3² = 9."),
("A right triangle has legs 20 and 21. What is the hypotenuse?", ["29", "41", "27", "420"], 0, "√(400 + 441) = √841 = 29."),
("What is each exterior angle of a regular hexagon?", ["60°", "120°", "45°", "72°"], 0, "360° ÷ 6 = 60°."),
("If 7/x = 21/12, what is x?", ["4", "3", "36", "9"], 0, "21x = 84, so x = 4."),
("What is the distance between (2, −3) and (7, 9)?", ["13", "17", "12", "√74"], 0, "√(5² + 12²) = √169 = 13."),
("A spinner has 8 equal sections numbered 1 to 8. What is the probability of spinning a number greater than 5?", ["3/8", "5/8", "1/2", "1/8"], 0, "6, 7 and 8: 3 of 8."),
("Which is equivalent to (x − 4)²?", ["x² − 8x + 16", "x² − 16", "x² + 16", "x² − 4x + 16"], 0, "(x − 4)(x − 4) = x² − 8x + 16."),
("What is −|−6| + |4|?", ["−2", "10", "2", "−10"], 0, "−6 + 4 = −2."),
("If 3 notebooks cost $7.50, how much do 8 notebooks cost?", ["$20.00", "$18.75", "$22.50", "$15.00"], 0, "$7.50 ÷ 3 = $2.50 each, and $2.50 × 8 = $20.00."),
("What is tan 45°?", ["1", "0", "√2/2", "√3"], 0, "Opposite and adjacent sides are equal, so tan 45° = 1."),
("What is the y-intercept of 3x − 2y = 8?", ["−4", "4", "8/3", "−8"], 0, "Set x = 0: −2y = 8, so y = −4."),
("What is the least common multiple of 9 and 12?", ["36", "108", "3", "21"], 0, "36 is the smallest multiple of both."),
("Which value of x satisfies 4x + 7 < 3?", ["−2", "−1", "0", "1"], 0, "4x < −4, so x < −1. Only −2 works."),
("What is the volume of a cylinder with radius 4 and height 6?", ["96π", "24π", "48π", "576π"], 0, "π(4²)(6) = 96π."),
("What is the 8th term of the arithmetic sequence 20, 17, 14, ...?", ["−1", "2", "−4", "1"], 0, "20 + 7(−3) = −1."),
("If log₁₀ x = 3, what is x?", ["1,000", "30", "300", "100"], 0, "10³ = 1,000."),
("A square's diagonal is 10√2. What is its area?", ["100", "200", "50", "10"], 0, "Side = 10, so area = 100."),
("What is i⁴?", ["1", "−1", "i", "−i"], 0, "i⁴ = (i²)² = (−1)² = 1."),
("If cos θ = 8/17 and θ is acute, what is tan θ?", ["15/8", "8/15", "15/17", "17/8"], 0, "8-15-17 triangle: tan θ = 15/8."),
]
