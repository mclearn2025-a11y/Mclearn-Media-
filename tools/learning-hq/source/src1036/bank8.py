# ACT Science passage sets, batch 1 (40 questions, like one real Science section). Original passages
# written for McLearn Media in the three ACT Science formats: data representation, research summaries
# and conflicting viewpoints. Data are made up for practice but are physically realistic.
PASSAGES = [
{
"id": "actS1", "cat": "Science",
"title": "Data representation: dissolved oxygen in water",
"text": """Fish and other aquatic animals depend on oxygen gas (O2) dissolved in water. Scientists measured the maximum amount of O2 that can dissolve in fresh water and in seawater at different temperatures, at normal sea-level air pressure. Results are in Table 1, in milligrams of O2 per liter of water (mg/L).

Table 1

| Water temperature (°C) | Fresh water O2 (mg/L) | Seawater O2 (mg/L) |
| 0 | 14.6 | 11.2 |
| 10 | 11.3 | 9.0 |
| 20 | 9.1 | 7.4 |
| 30 | 7.6 | 6.2 |
| 40 | 6.4 | 5.2 |

Many trout species become stressed when dissolved O2 falls below about 7 mg/L.""",
"qs": [
("According to Table 1, as water temperature increases, the maximum dissolved O2 in fresh water:",
 ["decreases only", "increases only", "increases, then decreases", "stays the same"], 0,
 "Fresh water O2 falls at every step: 14.6, 11.3, 9.1, 7.6, 6.4."),
("Based on Table 1, the maximum dissolved O2 in fresh water at 15°C is closest to:",
 ["10.2 mg/L", "8.3 mg/L", "11.9 mg/L", "12.9 mg/L"], 0,
 "15°C is halfway between 10°C (11.3) and 20°C (9.1); the midpoint is about 10.2 mg/L."),
("At every temperature in Table 1, compared with fresh water, seawater holds:",
 ["less dissolved O2", "more dissolved O2", "the same amount of dissolved O2", "more O2 at low temperatures and less at high temperatures"], 0,
 "Each seawater value is lower than the fresh water value at the same temperature."),
("Fresh water at about what temperature holds the same maximum dissolved O2 as seawater at 0°C?",
 ["10°C", "0°C", "20°C", "30°C"], 0,
 "Seawater at 0°C holds 11.2 mg/L; fresh water at 10°C holds 11.3 mg/L, the closest match."),
("Based on the passage, in which of the following waters would trout most likely be stressed, even if the water held the maximum O2 possible?",
 ["Fresh water at 40°C", "Fresh water at 10°C", "Fresh water at 20°C", "Fresh water at 0°C"], 0,
 "At 40°C fresh water can hold at most 6.4 mg/L, below the 7 mg/L stress level. At 0, 10 and 20°C the maximum is well above it."),
("If the trend in Table 1 continues, the maximum dissolved O2 in fresh water at 50°C would most likely be:",
 ["less than 6.4 mg/L", "between 6.4 and 7.6 mg/L", "between 7.6 and 9.1 mg/L", "greater than 14.6 mg/L"], 0,
 "Values keep dropping as temperature rises, so 50°C should be below the 40°C value of 6.4 mg/L."),
]},
{
"id": "actS2", "cat": "Science",
"title": "Data representation: pendulum period",
"text": """A pendulum is a mass (the bob) hanging from a string that swings back and forth. The period is the time for one complete swing, over and back. Students measured the period of pendulums with different string lengths and bob masses. Each period is the average of 10 trials, with the bob released from a small angle (10°).

Table 1

| String length (m) | Bob mass (g) | Period (s) |
| 0.25 | 50 | 1.00 |
| 0.25 | 200 | 1.00 |
| 0.50 | 50 | 1.42 |
| 0.50 | 200 | 1.42 |
| 1.00 | 50 | 2.01 |
| 1.00 | 200 | 2.00 |
| 2.00 | 50 | 2.84 |
| 2.00 | 200 | 2.84 |""",
"qs": [
("Based on Table 1, as string length increases, the period:",
 ["increases", "decreases", "stays the same", "increases, then decreases"], 0,
 "Period rises from 1.00 s to 1.42, 2.01 and 2.84 s as length rises."),
("According to Table 1, changing the bob mass from 50 g to 200 g while keeping the length the same caused the period to:",
 ["stay about the same", "double", "be cut in half", "increase by 4 times"], 0,
 "At each length, the 50 g and 200 g periods are equal or differ by only 0.01 s."),
("Based on Table 1, when the string length is multiplied by 4 (for example, from 0.25 m to 1.00 m), the period is multiplied by about:",
 ["2", "4", "1", "16"], 0,
 "1.00 s becomes about 2.00 s, a factor of 2. Period grows with the square root of length."),
("Based on the pattern in Table 1, a pendulum with a 4.00 m string would most likely have a period closest to:",
 ["4.0 s", "2.8 s", "5.7 s", "8.0 s"], 0,
 "4.00 m is 4 times 1.00 m, so the period should double from about 2.0 s to about 4.0 s."),
("Why did the students most likely average 10 trials for each period?",
 ["To reduce the effect of random timing errors", "To make the pendulum swing faster", "To change the mass of the bob", "To keep the string length constant"], 0,
 "Averaging repeated trials reduces random measurement error, such as reaction time with a stopwatch."),
("A student claims that heavier bobs swing more slowly. Do the data support this claim?",
 ["No, because periods for 50 g and 200 g bobs were essentially equal at each length", "Yes, because the 200 g bobs had longer periods at every length", "Yes, because the 200 g bob at 1.00 m had a shorter period", "No, because heavier bobs had much shorter periods"], 0,
 "Mass made no meaningful difference; the 0.01 s gap at 1.00 m is within measurement error and goes the opposite way from the claim."),
]},
{
"id": "actS3", "cat": "Science",
"title": "Data representation: light color and plant growth",
"text": """Plants use light for photosynthesis, but they do not absorb all colors equally. Chlorophyll absorbs blue and red light strongly and reflects much of the green light that hits it, which is why leaves look green.

A class grew bean seedlings for 21 days under lamps that each gave off one color of light, at the same brightness and for 12 hours per day. A control group grew under white light, and another group grew in darkness. All plants had the same soil, water and temperature. At the end, the students dried the plants and measured their average dry mass.

Table 1

| Light color | Main wavelength (nm) | Average dry mass after 21 days (mg) |
| Blue | 450 | 182 |
| Green | 530 | 74 |
| Red | 660 | 196 |
| White (all colors) | 400 to 700 | 205 |
| None (dark) | none | 31 |""",
"qs": [
("According to Table 1, which single color of light produced the greatest average dry mass?",
 ["Red", "Blue", "Green", "White"], 0,
 "Among single colors, red gave 196 mg, more than blue (182) and green (74). White is a mix of all colors, not a single color."),
("The results for green light are best explained by the fact that chlorophyll:",
 ["reflects much of the green light rather than absorbing it", "absorbs green light most strongly", "is destroyed by green light", "absorbs only white light"], 0,
 "The passage says chlorophyll reflects much green light, so less of it powers photosynthesis, giving the low mass of 74 mg."),
("What was the main purpose of the group grown in the dark?",
 ["To show how much the plants grew with no light for photosynthesis", "To test the effect of green light", "To increase the brightness of the lamps", "To change the type of soil"], 0,
 "The dark group gives a baseline with no photosynthesis, so the effect of each light color can be compared with it."),
("Which variable did the students change on purpose (the independent variable)?",
 ["The color of light", "The amount of water", "The type of soil", "The number of days"], 0,
 "Color was varied; soil, water, temperature, brightness and time were kept the same."),
("Seedlings in the dark group still had some dry mass (31 mg) at the end. The most likely reason is that:",
 ["they used food stored in the bean seed", "they photosynthesized using green light", "the dark room had red light", "dry mass cannot be measured accurately"], 0,
 "With no light there is no photosynthesis; seedlings grow at first on food stored in the seed."),
("A student predicts that a lamp at 640 nm, a red-orange color, would produce more dry mass than the green lamp. Based on Table 1, this prediction is:",
 ["reasonable, because 640 nm is close to the 660 nm red light, which produced high dry mass", "unreasonable, because only blue light supports growth", "unreasonable, because 640 nm is closer to green than red", "reasonable, because 640 nm is the wavelength of green light"], 0,
 "640 nm is near red (660 nm), which was strongly absorbed and gave high mass; green (530 nm) gave low mass."),
]},
{
"id": "actS4", "cat": "Science",
"title": "Research summary: catalase activity",
"text": """Catalase is an enzyme found in many living cells. It speeds up the breakdown of hydrogen peroxide (H2O2), a harmful by-product of metabolism, into water and oxygen gas:

2 H2O2 → 2 H2O + O2

Students measured catalase activity in potato extract by collecting the O2 produced in 1 minute.

# Experiment 1

Students added 5 mL of potato extract to 10 mL of 3% H2O2 at different temperatures. The pH was kept at 7.

| Temperature (°C) | O2 produced in 1 min (mL) |
| 10 | 4 |
| 20 | 7 |
| 30 | 11 |
| 40 | 13 |
| 50 | 6 |
| 60 | 1 |

# Experiment 2

Students repeated the procedure at 30°C with solutions buffered to different pH values.

| pH | O2 produced in 1 min (mL) |
| 3 | 1 |
| 5 | 6 |
| 7 | 11 |
| 9 | 8 |
| 11 | 2 |

# Experiment 3

Students boiled potato extract for 5 minutes, cooled it to 30°C, and repeated the procedure at pH 7. They collected 0 mL of O2.""",
"qs": [
("In Experiment 1, catalase activity was greatest at:",
 ["40°C", "30°C", "50°C", "60°C"], 0,
 "The most O2 (13 mL) was produced at 40°C."),
("Which factor was held constant in Experiment 2 but varied in Experiment 1?",
 ["Temperature", "pH", "Volume of potato extract", "Concentration of H2O2"], 0,
 "Experiment 1 varied temperature; Experiment 2 kept it at 30°C and varied pH."),
("Based on Experiment 2, catalase from potatoes works best at a pH closest to:",
 ["7", "3", "5", "11"], 0,
 "The most O2 (11 mL) was produced at pH 7."),
("The results of Experiment 3 are best explained by the idea that boiling:",
 ["changed the enzyme's shape so it could no longer work", "added more H2O2 to the extract", "made the enzyme work faster", "turned the enzyme into oxygen"], 0,
 "High heat denatures enzymes, changing their shape; 0 mL O2 shows the catalase no longer worked, and cooling did not restore it."),
("In Experiment 1, the drop in O2 production from 40°C to 60°C is most likely due to:",
 ["the enzyme beginning to denature at high temperatures", "the H2O2 running out at higher temperatures", "a change in the pH of the solution", "the potato extract freezing"], 0,
 "Activity rises with temperature up to an optimum, then falls as heat begins to damage the enzyme's structure."),
("Based on Experiments 1 and 2, under which conditions would the least O2 most likely be produced in 1 minute?",
 ["60°C and pH 3", "40°C and pH 7", "30°C and pH 7", "40°C and pH 9"], 0,
 "Both 60°C (1 mL) and pH 3 (1 mL) gave the lowest activity in their experiments, so combined they would give very little."),
("If the students wanted to find catalase's optimum temperature more precisely, which additional trials would be most useful?",
 ["Trials at 35°C and 45°C", "Trials at 0°C and 5°C", "Trials at 70°C and 80°C", "Trials at pH 1 and pH 13"], 0,
 "The peak lies between 30°C and 50°C, so testing 35°C and 45°C would narrow it down."),
]},
{
"id": "actS5", "cat": "Science",
"title": "Research summary: rolling balls and ramps",
"text": """Students studied how ramp height and floor surface affect a rolling ball. In each trial, a 100 g rubber ball was released from rest at the top of a ramp. A motion sensor recorded the ball's speed at the bottom of the ramp, and students measured how far the ball rolled across the floor before stopping.

# Study 1

The ramp was released from different heights onto a wood floor. Each result is the average of 5 trials.

| Ramp height (m) | Speed at bottom (m/s) | Distance rolled on wood (m) |
| 0.10 | 1.31 | 0.95 |
| 0.20 | 1.86 | 1.90 |
| 0.40 | 2.63 | 3.80 |
| 0.80 | 3.72 | 7.62 |

# Study 2

The ramp height was kept at 0.40 m, and the floor surface was changed.

| Floor surface | Speed at bottom (m/s) | Distance rolled (m) |
| Carpet | 2.63 | 0.88 |
| Wood | 2.63 | 3.80 |
| Tile | 2.63 | 4.65 |

# Study 3

The ramp height was kept at 0.40 m on the wood floor, and balls of different masses (50 g, 100 g, 200 g), all the same size and material, were used. Each ball reached a speed of 2.63 m/s at the bottom and rolled between 3.78 m and 3.82 m.""",
"qs": [
("According to Study 1, when ramp height doubled from 0.20 m to 0.40 m, the distance rolled on wood:",
 ["about doubled", "stayed the same", "about halved", "increased by about 4 times"], 0,
 "1.90 m became 3.80 m, which is twice as far."),
("According to Study 1, when ramp height doubled, the speed at the bottom:",
 ["increased, but by less than double", "exactly doubled", "decreased", "stayed the same"], 0,
 "1.86 m/s to 2.63 m/s is an increase by a factor of about 1.41, not 2."),
("In Study 2, why was the speed at the bottom the same on every surface?",
 ["The ramp height was the same, and the floor surface does not affect motion on the ramp", "The balls had different masses", "Carpet speeds up the ball", "The motion sensor was broken"], 0,
 "Speed at the bottom depends on the ramp; the floor surface only matters after the ball leaves the ramp."),
("Based on Study 2, which surface exerted the greatest friction on the rolling ball?",
 ["Carpet", "Wood", "Tile", "All surfaces equally"], 0,
 "The ball stopped soonest on carpet (0.88 m), meaning the most friction slowed it."),
("Study 3 was most likely designed to test whether:",
 ["a ball's mass affects its speed and distance rolled", "ramp height affects distance", "floor surface affects speed", "ball size affects friction"], 0,
 "Only mass changed in Study 3; height, surface, size and material were held constant."),
("Based on Study 1, if the ramp height were 0.60 m on wood, the distance rolled would most likely be about:",
 ["5.7 m", "3.8 m", "7.6 m", "2.9 m"], 0,
 "Distance is roughly proportional to height (about 9.5 m of rolling per 1 m of height), so 0.60 m gives about 5.7 m."),
("A student predicts that a ball released from 0.80 m onto carpet would roll farther than a ball released from 0.40 m onto tile. Based on the data, this prediction is most likely:",
 ["incorrect, because on carpet even doubling the height would give only about 1.8 m, less than 4.65 m on tile", "correct, because higher ramps always give longer distances", "correct, because carpet has less friction than tile", "incorrect, because carpet stops all balls immediately"], 0,
 "On carpet 0.40 m gave 0.88 m; doubling the height roughly doubles distance to about 1.8 m, still far less than 4.65 m on tile."),
]},
{
"id": "actS6", "cat": "Science",
"title": "Conflicting viewpoints: why do night-flying insects gather around lights?",
"text": """Moths and many other night-flying insects are often seen circling outdoor lights. Three students offer different explanations.

# Student 1

Insects navigate at night by keeping a distant light source, such as the Moon, at a fixed angle to their path. Because the Moon is so far away, keeping it at a constant angle lets an insect fly in a straight line. A nearby lamp tricks this system: to keep the lamp at a constant angle, the insect must keep turning, so it spirals inward toward the light.

# Student 2

Insects are attracted to the heat given off by lights. Many insects use warmth to find food or mates, and older light bulbs gave off a lot of heat. Insects fly toward the warmest spot and stay near it. This explains why so many insects collect around older, hot bulbs.

# Student 3

Insects keep themselves upright in flight by keeping their backs (dorsal side) turned toward the brightest part of their surroundings, which in nature is almost always the sky. Near an artificial light, the brightest direction is no longer up, so an insect tilts its back toward the lamp. That tilt steers it sideways around the light, and if the light is below it, the insect may tilt until it flips and dives. The insect is not attracted to the lamp; it is trapped by its own steering rule.""",
"qs": [
("Student 1's explanation relies on the idea that insects normally use light from:",
 ["a very distant source, such as the Moon, to fly straight", "nearby lamps to find food", "the ground to stay upright", "warm objects to find mates"], 0,
 "Student 1 says insects keep the distant Moon at a fixed angle to fly in a straight line."),
("Which student claims that insects are NOT attracted to the light itself?",
 ["Student 3", "Student 1", "Student 2", "None of the students"], 0,
 "Student 3 states, 'The insect is not attracted to the lamp; it is trapped by its own steering rule.'"),
("Suppose researchers find that insects gather just as much around cool LED lights, which give off very little heat, as around hot bulbs. This finding would most weaken the explanation of:",
 ["Student 2", "Student 1", "Student 3", "Students 1 and 3 only"], 0,
 "Student 2 says heat draws the insects; if cool lights draw just as many, heat cannot be the main cause."),
("According to Student 3, under natural conditions the brightest part of an insect's surroundings is usually:",
 ["the sky above it", "the ground below it", "nearby flowers", "the insect's own body"], 0,
 "Student 3: 'the brightest part of their surroundings, which in nature is almost always the sky.'"),
("Which observation would be most consistent with Student 3's explanation but harder to explain with Student 1's?",
 ["Insects flying over a light that points upward from the ground suddenly flip upside down and dive", "Insects flying in straight lines on moonlit nights", "Insects gathering more around hot bulbs than cool ones", "Insects avoiding all lights"], 0,
 "Student 3 predicts flipping when the light is below, because the insect tilts its back toward the brightest direction. Student 1's angle-keeping rule does not predict flipping."),
("Students 1 and 3 would both most likely agree that:",
 ["artificial lights interfere with a guidance system insects use in flight", "insects fly toward lights to stay warm", "insects cannot see light at night", "the Moon has no effect on insect flight"], 0,
 "Both describe a normal guidance rule (Moon angle, or back toward the sky) that nearby lamps disrupt; neither involves heat."),
("Researchers filmed insects in high-speed 3D around lights and reported that insects tended to keep their backs turned toward the light, often orbiting it or stalling. These results would most strongly support:",
 ["Student 3", "Student 1", "Student 2", "none of the students"], 0,
 "Keeping the back toward the light is the exact behavior Student 3 describes. (A real 2024 study by Fabian and colleagues reported this pattern.)"),
("Student 1's explanation assumes that the Moon:",
 ["is far enough away that its angle stays nearly the same as an insect flies", "gives off heat that insects can sense", "is always directly overhead", "is brighter than any artificial light"], 0,
 "A constant angle produces a straight path only because the Moon is so distant; a nearby lamp's angle changes quickly as the insect moves."),
]},
]
