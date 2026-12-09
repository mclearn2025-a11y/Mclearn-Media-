# Added 2026-12-09 (official-outline alignment pass): conflicting-viewpoints Science sets. The enhanced ACT Science
# blueprint puts 24-38% of items in Evaluation of Models, Inferences and Experimental Results; the bank was short on
# them. The science in each passage is accurate; the viewpoints are written for practice and are not quotations.
S = "Science"
PASSAGES = [
 {"id": "actS31", "title": "Science passage: Why leaves change color", "cat": S, "text": """Leaves of many trees in temperate climates turn yellow, orange or red in autumn. Two students explain why.

# Student 1
Green chlorophyll is the main pigment in a summer leaf. Yellow and orange pigments called carotenoids are also present all summer, but the much larger amount of chlorophyll hides them. In autumn, shorter days trigger the tree to stop making chlorophyll and to break down what is in the leaf. As the green fades, the carotenoids that were there all along become visible. Leaf color change does not require the tree to make any new pigment.

# Student 2
Autumn colors are new pigments made in response to cold. When nights turn cold, the leaf manufactures yellow, orange and red pigments, and these cover up the green chlorophyll, which stays in the leaf until the leaf falls. Trees in places with warm autumns therefore do not change color.

# Data
| Measurement in sugar maple leaves | July | October |
| Chlorophyll (relative units) | 100 | 8 |
| Carotenoids (relative units) | 22 | 19 |
| Anthocyanins, red pigments (relative units) | 0 | 35 |""",
  "qs": [
   ("Which student's explanation is consistent with the data for carotenoids?", ["Student 1 only", "Student 2 only", "Both students", "Neither student"], 0, "Carotenoids are present in July (22) and roughly unchanged in October (19), so they were there all along, as Student 1 says. Student 2 says yellow and orange pigments are newly made in autumn."),
   ("The data for anthocyanins most strongly weaken which claim?", ["Student 1's claim that color change does not require making any new pigment", "Student 2's claim that red pigments are made in autumn", "Student 1's claim that chlorophyll is broken down", "Student 2's claim that leaves change color"], 0, "Anthocyanins rise from 0 to 35, so a red pigment is newly made in autumn. That contradicts Student 1's statement that no new pigment is needed."),
   ("Which finding about chlorophyll would weaken Student 2's explanation?", ["Chlorophyll levels fall sharply between July and October.", "Chlorophyll is green.", "Leaves contain chlorophyll in summer.", "Chlorophyll absorbs light."], 0, "Student 2 claims chlorophyll stays in the leaf until it falls. The data show it falls from 100 to 8, which weakens that claim."),
   ("On which point about leaf pigments would both students most likely agree?", ["summer leaves contain green chlorophyll.", "carotenoids are made only in autumn.", "cold nights are the only trigger for color change.", "red pigments are present all summer."], 0, "Student 1 calls chlorophyll the main summer pigment, and Student 2 says the new pigments cover up green chlorophyll. Both accept that summer leaves contain it."),
   ("According to Student 1, what is the main trigger for the change in leaf color?", ["Shorter days", "Cold nights", "Lack of water", "Insects eating the leaves"], 0, "Student 1 says shorter days trigger the tree to stop making chlorophyll."),
   ("Suppose a botanist observes maple trees in a region with mild autumns that still turn yellow. This observation is more consistent with which student?", ["Student 1, because the explanation depends on day length, not cold", "Student 2, because the explanation depends on cold", "Both students equally", "Neither student, because maples never turn yellow"], 0, "Student 2 predicts no color change without cold. Day length shortens everywhere in autumn, so Student 1's explanation fits."),
   ("Based on the data, a combined explanation that fits all three pigments would say that autumn color results from:", ["chlorophyll breaking down to reveal carotenoids, plus the making of new red anthocyanins", "only the breakdown of carotenoids", "only the making of new carotenoids", "chlorophyll increasing in autumn"], 0, "The data show falling chlorophyll, steady carotenoids and new anthocyanins. Each student explains part of this."),
  ]},
 {"id": "actS32", "title": "Science passage: What causes the seasons?", "cat": S, "text": """In the Northern Hemisphere, summer is warmer than winter. Two students offer explanations.

# Student 1
Earth's orbit is not a perfect circle, so Earth's distance from the Sun changes during the year. Summer happens when Earth is closest to the Sun, and winter happens when Earth is farthest away. Being closer to the Sun makes the whole planet warmer.

# Student 2
Earth's axis is tilted about 23.5 degrees relative to its orbit, and the tilt points in the same direction in space all year. When the Northern Hemisphere is tilted toward the Sun, sunlight strikes it more directly and days are longer, so it is summer there. At the same time the Southern Hemisphere is tilted away and has winter. Changes in Earth's distance from the Sun are small and are not the main cause of the seasons.

# Data
| Date | Earth-Sun distance (millions of km) | Season in the Northern Hemisphere | Season in the Southern Hemisphere |
| early January | 147.1 | winter | summer |
| early July | 152.1 | summer | winter |""",
  "qs": [
   ("The data for early January most strongly weaken which student's explanation?", ["Student 1", "Student 2", "Both students", "Neither student"], 0, "Earth is closest to the Sun in early January (147.1 million km), yet it is winter in the Northern Hemisphere. Student 1 predicts summer when Earth is closest."),
   ("Which observation in the table is predicted by Student 2 but NOT by Student 1?", ["The two hemispheres have opposite seasons on the same date.", "Earth's distance from the Sun changes during the year.", "It is summer somewhere on Earth in July.", "Earth orbits the Sun."], 0, "Student 1 says the whole planet warms when closer, so both hemispheres should share a season. Student 2's tilt explanation predicts opposite seasons."),
   ("On which point about Earth's orbit would both students most likely agree?", ["Earth's distance from the Sun varies during the year.", "the axis is tilted 23.5 degrees.", "distance is the main cause of the seasons.", "the hemispheres have the same season."], 0, "Student 1 builds the explanation on changing distance, and Student 2 says the distance changes are small; both accept that the distance varies."),
   ("According to the data, Earth's distance from the Sun changes by about what percent between January and July?", ["About 3%", "About 30%", "About 0.3%", "About 50%"], 0, "The difference is 152.1 − 147.1 = 5.0 million km, and 5.0/147.1 is about 3.4%, so about 3%."),
   ("Which additional evidence would most strengthen Student 2's explanation?", ["In June, the Sun is higher in the sky at noon and days are longer in the Northern Hemisphere than in December.", "Mars has an elliptical orbit.", "The Moon has phases.", "Earth's orbit takes about 365 days."], 0, "Student 2 says summer comes from more direct sunlight and longer days when a hemisphere tilts toward the Sun. Higher noon Sun and longer June days support that."),
   ("If Earth's axis had no tilt, Student 2's explanation predicts that:", ["seasonal temperature differences would be much smaller.", "seasons would be more extreme.", "the hemispheres would still have opposite seasons.", "summer would happen in January everywhere."], 0, "With no tilt, sunlight angle and day length would barely change through the year, leaving only small distance effects."),
   ("A student in Australia notes that it is summer there in January. This observation is consistent with:", ["both students", "Student 2 only", "Student 1 only", "neither student"], 0, "Taken alone, a January summer in Australia fits both: Student 1 predicts warmth everywhere when Earth is closest (January), and Student 2 predicts southern summer when the Southern Hemisphere tilts toward the Sun. It is the northern winter in January, shown in the table, that Student 1 cannot explain."),
  ]},
 {"id": "actS33", "title": "Science passage: How did the Moon form?", "cat": S, "text": """Scientists have proposed several hypotheses for the origin of Earth's Moon.

# Scientist 1: Capture
The Moon formed elsewhere in the solar system and was later captured by Earth's gravity as it passed nearby. Because it formed in a different place, its chemical makeup should differ noticeably from Earth's.

# Scientist 2: Giant impact
Early in Earth's history, a Mars-sized body struck the young Earth. The collision threw a large amount of vaporized rock, mostly from the outer, rocky layers of both bodies, into orbit, where it collected to form the Moon. Because the debris came mainly from rocky outer layers, the Moon should have a small iron core and a composition similar to Earth's mantle.

# Scientist 3: Co-formation
Earth and the Moon formed side by side from the same cloud of dust and gas. They should therefore have nearly identical overall compositions, including similar proportions of iron.

# Data
Rock samples returned by the Apollo missions show oxygen isotope ratios almost identical to those of rocks from Earth's mantle. The Moon's density (about 3.3 g/cm³) is much lower than Earth's (about 5.5 g/cm³), which indicates a much smaller proportion of iron. Moon rocks also contain very little water and other easily vaporized substances.""",
  "qs": [
   ("The oxygen isotope data most strongly weaken which hypothesis?", ["Scientist 1's capture hypothesis", "Scientist 2's giant impact hypothesis", "Scientist 3's co-formation hypothesis", "None of the hypotheses"], 0, "Scientist 1 predicts a noticeably different composition, but the isotope ratios are almost identical to Earth's mantle."),
   ("The density data are most inconsistent with which hypothesis?", ["Scientist 3", "Scientist 2", "Both Scientist 2 and Scientist 3", "None of them"], 0, "Scientist 3 predicts similar proportions of iron, but the Moon's much lower density shows far less iron. Scientist 2 predicts a small iron core, which fits."),
   ("Which hypothesis is consistent with BOTH the isotope data and the density data?", ["Scientist 2", "Scientist 1", "Scientist 3", "Scientists 1 and 3"], 0, "The giant impact predicts a mantle-like composition (isotopes match) and little iron (low density)."),
   ("According to Scientist 2, the Moon formed mostly from material that came from:", ["the outer rocky layers of Earth and the impacting body", "Earth's iron core", "a distant part of the solar system", "the Sun"], 0, "Scientist 2 says the debris came mainly from the outer, rocky layers of both bodies."),
   ("The observation that Moon rocks contain very little water is best explained by which hypothesis?", ["Scientist 2, because a giant impact would vaporize and drive off easily vaporized substances", "Scientist 3, because Earth also lacks water", "Scientist 1, because captured objects always contain water", "None, because the data say nothing about water"], 0, "The intense heat of a giant impact would drive off water and other volatile substances, which fits the dry Moon rocks."),
   ("Scientists 1 and 3 would most likely agree that:", ["the Moon was not created by a collision.", "the Moon formed far from Earth.", "the Moon has a large iron core.", "Earth and the Moon have different compositions."], 0, "Neither capture nor co-formation involves a collision. They disagree about where the Moon formed and about its composition."),
   ("Which new finding would most strengthen Scientist 1's hypothesis?", ["Moon rocks with isotope ratios very different from Earth's", "Moon rocks identical to Earth's mantle", "A Moon density greater than Earth's", "Evidence of a giant impact crater on Earth"], 0, "Scientist 1 predicts a different composition, so very different isotope ratios would support capture."),
  ]},
]
