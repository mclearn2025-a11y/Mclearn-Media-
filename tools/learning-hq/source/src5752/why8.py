# Why-not rationales generated from bank8.py.
WHY = {
'What was the mean number of books sold per day?': {
  '60': '60 is the typical daily total, not the mean of 250 over 4 days.',
  '65': "65 isn't 250 ÷ 4.",
  '250': '250 is the four-day total, not the mean.',
},
'On which day was nonfiction the greatest percent of books sold?': {
  'Monday': "Monday's nonfiction is 18/60 = 30%.",
  'Tuesday': "Tuesday's is 25/60 ≈ 42%, less than Thursday's 44%.",
  'Wednesday': "Wednesday's is 30/80 = 37.5%.",
},
'What fraction of all books sold during the four days were fiction?': {
  '95/250': '95/250 is the nonfiction share.',
  '1/2': "1/2 doesn't match 155/250 = 62%.",
  '42/60': "42/60 is only Monday's fiction share.",
},
'Which class had the greater interquartile range?': {
  'Class B': "Class B's IQR is 80 − 72 = 8, less than Class A's 15.",
  'They are equal': "15 and 8 aren't equal.",
  'Cannot be determined': 'The table gives Q1 and Q3, so it can be found.',
},
'About what percent of Class B scored 80 or below?': {
  '25%': '25% is the share above Q3.',
  '50%': '50% is the share at or below the median (76).',
  '100%': 'The maximum is 90, so not all scored 80 or below.',
},
'Which statement is supported?': {
  "Class B's scores were more spread out.": "Class B's range and IQR are both smaller, so it is less spread out.",
  'Every Class A student scored above 70.': "Class A's minimum is 55, below 70.",
  "Class B's lowest score was 55.": "Class B's minimum is 62.",
},
'What is the mean of 12, 15, 18, 20, 25?': {
  '18.5': "18.5 isn't 90 ÷ 5.",
  '17': "17 isn't 90 ÷ 5.",
  '90': '90 is the sum, not the mean.',
},
'What is the median of 7, 3, 9, 12, 5, 10?': {
  '7': '7 is one middle value; the median averages 7 and 9.',
  '9': '9 is the other middle value.',
  '7.67': '7.67 is the mean, not the median.',
},
'What is the mode of 4, 6, 6, 7, 9, 9, 9, 11?': {
  '6': '6 appears twice; 9 appears three times.',
  '7.625': '7.625 is the mean.',
  '11': '11 appears once.',
},
'What is the range of 23, 41, 17, 35, 29?': {
  '18': "18 isn't 41 − 17.",
  '41': '41 is the maximum.',
  '12': "12 isn't the range.",
},
"A student's mean on 4 tests is 82. What must she score on the 5th test for a mean of 85?": {
  '88': "88 doesn't raise the total to 425.",
  '90': '90 gives 418, a mean of 83.6.',
  '95': '95 gives 423, a mean of 84.6.',
},
'Data: 10, 12, 13, 15, 80. Which measure best represents a typical value?': {
  'Mean': 'The outlier 80 pulls the mean up.',
  'Range': 'The range measures spread, not a typical value.',
  'Maximum': 'The maximum is the outlier.',
},
'Each value in a data set is increased by 4. What happens to the mean?': {
  'It stays the same.': 'Adding 4 to each value raises the mean by 4.',
  'It doubles.': "Adding doesn't double the mean.",
  'It decreases by 4.': 'Adding raises the mean.',
},
'Each value in a data set is increased by 4. What happens to the range?': {
  'It increases by 4.': "Adding the same amount to every value doesn't change the range.",
  'It doubles.': 'The range is unchanged.',
  'It decreases.': "The range doesn't decrease.",
},
'Class A (20 students) averaged 80 and Class B (30 students) averaged 90. What is the combined mean?': {
  '85': '85 averages the two means without weighting by class size.',
  '84': '84 weights the wrong way.',
  '88': "88 isn't the weighted mean.",
},
'A distribution has a long tail of high values. How do the mean and median compare?': {
  'Mean < median': 'A long high tail pulls the mean up, not down.',
  'Mean = median': "Skewed data don't have equal mean and median.",
  'Cannot compare': 'Skew tells you how they compare.',
},
'Which display is best for showing the percent of a budget spent in each category?': {
  'Line graph': 'A line graph shows change over time.',
  'Scatterplot': 'A scatterplot shows a relationship between two variables.',
  'Stem-and-leaf plot': 'A stem-and-leaf plot shows individual values.',
},
'Which display best shows the relationship between hours studied and test scores for 30 students?': {
  'Circle graph': 'A circle graph shows parts of a whole.',
  'Pictograph': 'A pictograph shows counts.',
  'Bar graph of one student': "One student isn't a relationship.",
},
'In a circle graph, a category is 15% of the total. What is its central angle?': {
  '15°': '15° uses the percent as degrees.',
  '45°': "45° isn't 0.15 × 360.",
  '36°': '36° is 10%.',
},
'A circle graph shows that 40% of 350 students chose soccer. How many chose soccer?': {
  '120': "120 isn't 40% of 350.",
  '175': '175 is 50%.',
  '40': '40 is the percent.',
},
'A scatterplot shows that as outdoor temperature rises, heating costs fall. This is': {
  'A positive association': 'A positive association means both rise.',
  'No association': 'There is a clear pattern.',
  'Proof of causation': "A scatterplot can't prove cause.",
},
'Stem-and-leaf plot: 2 | 3 5 8; 3 | 0 4 4 7; 4 | 1. What is the median?': {
  '34': '34 is a value but not the middle.',
  '30': '30 is one of the middle values; average 30 and 34.',
  '37': '37 is above the middle.',
},
'For the stem-and-leaf plot 2 | 3 5 8; 3 | 0 4 4 7; 4 | 1, what is the mode?': {
  '30': '30 appears once.',
  '37': '37 appears once.',
  'None': '34 appears twice, so there is a mode.',
},
'What is the probability of rolling an even number on a fair six-sided die?': {
  '1/6': '1/6 is one number.',
  '1/3': '1/3 is two numbers.',
  '2/3': '2/3 is four numbers.',
},
'A bag has 5 red, 3 blue and 2 green marbles. What is the probability of drawing a blue marble?': {
  '3/7': '3/7 leaves out the blue marbles from the total.',
  '1/3': "1/3 isn't 3/10.",
  '1/5': '1/5 is green.',
},
'The probability of rain tomorrow is 0.35. What is the probability it does not rain?': {
  '0.35': '0.35 is the chance of rain.',
  '0.5': '0.5 ignores the given probability.',
  '1.35': "Probabilities can't exceed 1.",
},
'A coin is flipped and a die is rolled. What is the probability of heads and a 5?': {
  '1/6': '1/6 is the die alone.',
  '1/8': "1/8 isn't (1/2)(1/6).",
  '2/3': '2/3 adds the probabilities.',
},
'Two cards are drawn without replacement from 4 red and 6 black cards. What is the probability both are red?': {
  '4/25': '4/25 assumes replacement and the wrong total.',
  '4/10': '4/10 is only the first draw.',
  '1/5': "1/5 isn't (4/10)(3/9).",
},
'How many outfits can be made from 4 shirts, 3 pants and 2 pairs of shoes?': {
  '9': '9 adds the choices.',
  '12': '12 leaves out shoes.',
  '18': "18 isn't 4 × 3 × 2.",
},
'How many ways can 5 students line up in a row?': {
  '25': '25 is 5².',
  '60': '60 is 5!/2.',
  '5': '5 is just the number of students.',
},
'In how many ways can a committee of 2 be chosen from 6 people?': {
  '12': "12 isn't 6 × 5 / 2.",
  '30': '30 counts order.',
  '36': '36 is 6².',
},
'A spinner has a 1/4 chance of landing on blue. In 80 spins, about how many times should it land on blue?': {
  '4': '4 is 80 ÷ 20.',
  '25': "25 isn't 80/4.",
  '40': '40 is half.',
},
'A coin landed heads 58 times in 100 flips. What is the experimental probability of heads?': {
  '0.5': '0.5 is the theoretical probability.',
  '0.42': '0.42 is tails.',
  '58': '58 is a count, not a probability.',
},
'What is the probability that the sum of two fair dice is 7?': {
  '1/12': '1/12 is half the answer.',
  '7/36': '7/36 treats the sum as 7 outcomes.',
  '1/7': "1/7 doesn't count outcomes.",
},
'A survey of 50 volunteers at a gym found that 90% exercise daily. Why might this not represent all adults in the town?': {
  'The sample is too large.': "A sample of 50 isn't too large.",
  'Surveys are never useful.': 'Surveys can be useful.',
  '90% is too high to be possible.': '90% is possible.',
},
'A histogram shows heights of 40 plants in intervals of 5 cm. The tallest bar is for 20-25 cm, with 14 plants. What percent of the plants are 20-25 cm?': {
  '14%': '14% treats the count as a percent.',
  '28%': "28% isn't 14/40.",
  '20%': "20% isn't 14/40.",
},
'Five-number summary: min 10, Q1 18, median 24, Q3 30, max 46. What is the interquartile range?': {
  '36': '36 is the range.',
  '24': '24 is the median.',
  '6': '6 is half the IQR.',
},
'Data: 3, 5, 5, 6, 8, 9. If 20 is added to the data set, which measure changes the most?': {
  'Median': 'The median moves only a little.',
  'Mode': 'The mode stays 5.',
  'None': 'The mean changes.',
},
'Which data set has the greatest standard deviation?': {
  '5, 5, 5, 5': 'All equal values have zero spread.',
  '4, 5, 5, 6': '4, 5, 5, 6 has small spread.',
  '5, 6, 5, 6': '5, 6, 5, 6 has small spread.',
},
'A line graph shows sales rising from 200 in January to 350 in June. What was the average monthly increase?': {
  '25': '25 divides by 6 months instead of 5 intervals.',
  '50': "50 isn't 150 ÷ 5.",
  '150': '150 is the total increase.',
},
"A bar graph's vertical axis starts at 80 instead of 0. Bars show 85 and 90. What effect does this have?": {
  'It makes the difference look smaller.': 'A cut axis exaggerates, not shrinks.',
  'It has no effect.': 'It changes how the gap looks.',
  'It changes the data values.': 'The data values are the same.',
},
'A bag has 3 red and 7 blue chips. A chip is drawn, replaced, and another is drawn. What is the probability both are blue?': {
  '7/10': '7/10 is one draw.',
  '42/90': '42/90 assumes no replacement.',
  '14/20': '14/20 adds the probabilities.',
},
'Which event is impossible when rolling a standard die?': {
  'Rolling a 6': 'Rolling a 6 is possible.',
  'Rolling a number less than 7': 'Every roll is less than 7.',
  'Rolling an odd number': 'Odd numbers are possible.',
},
'Test scores: 72, 85, 85, 90, 93. What are the mean and median?': {
  'Mean 85, median 90': 'The median is 85.',
  'Mean 87, median 85': 'The mean is 85.',
  'Mean 85, median 87': 'The median is 85.',
},
"A data set's mean is 50. A value of 50 is added. What happens to the mean?": {
  'It increases.': 'Adding a value equal to the mean keeps it the same.',
  'It decreases.': 'The mean stays.',
  'It doubles.': "The mean doesn't double.",
},
'A survey found 120 of 300 students prefer morning classes. If the school has 1,500 students, about how many would be expected to prefer morning classes?': {
  '400': "400 isn't 0.4 × 1,500.",
  '120': '120 is the sample count.',
  '750': '750 is 50%.',
},
'Which statement about correlation is true?': {
  'Correlation proves causation.': "Correlation doesn't prove causation.",
  'Correlation is always positive.': 'Correlation can be negative.',
  'Correlation requires a circle graph.': "Correlation isn't tied to a circle graph.",
},
"Ten students' quiz scores have a mean of 7. One student's score of 2 is corrected to 12. What is the new mean?": {
  '7': '7 ignores the change.',
  '12': '12 is the new score.',
  '9': '9 adds too much.',
},
'A three-digit code uses digits 1-9 with no repetition. How many codes are possible?': {
  '729': '729 allows repetition.',
  '27': "27 isn't 9 × 8 × 7.",
  '84': '84 ignores order.',
},
"P(A) = 0.3 and P(B) = 0.4, and A and B can't both happen. What is P(A or B)?": {
  '0.12': '0.12 multiplies.',
  '0.1': '0.1 subtracts.',
  '0.58': '0.58 subtracts the overlap of independent events.',
},
'In a dot plot of 15 values, 9 values are at 4 and the rest are spread from 5 to 10. What is the mode?': {
  '5': "5 isn't the most common.",
  '10': '10 is the top value.',
  '7': "7 isn't the most common.",
},
'Which display shows each individual data value and the shape of the distribution for a small numerical data set?': {
  'Circle graph': "A circle graph doesn't show individual values.",
  'Line graph of totals': "A line graph of totals doesn't show individual values.",
  'Venn diagram': 'A Venn diagram shows overlap.',
},
}
