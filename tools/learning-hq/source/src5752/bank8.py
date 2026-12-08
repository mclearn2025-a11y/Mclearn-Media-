# Math: Data Interpretation, Statistics and Probability
CAT = "Math: Data Interpretation, Statistics and Probability"
PASSAGES = [
{"id": "c-dat-1", "title": "Table: book fair sales", "cat": CAT, "text": """# Books sold at the school book fair
| Day | Fiction | Nonfiction | Total |
| Monday | 42 | 18 | 60 |
| Tuesday | 35 | 25 | 60 |
| Wednesday | 50 | 30 | 80 |
| Thursday | 28 | 22 | 50 |""",
 "qs": [
 ("What was the mean number of books sold per day?", ["60", "62.5", "65", "250"], 1, "Total 250 ÷ 4 days = 62.5."),
 ("On which day was nonfiction the greatest percent of books sold?", ["Monday", "Tuesday", "Wednesday", "Thursday"], 3, "Thursday: 22/50 = 44%; Tuesday 41.7%; Wednesday 37.5%; Monday 30%."),
 ("What fraction of all books sold during the four days were fiction?", ["155/250", "95/250", "1/2", "42/60"], 0, "42 + 35 + 50 + 28 = 155 fiction out of 250."),
 ]},
{"id": "c-dat-2", "title": "Box plot summary: quiz scores", "cat": CAT, "text": """# Five-number summary of quiz scores for two classes
| Class | Minimum | Q1 | Median | Q3 | Maximum |
| Class A | 55 | 70 | 78 | 85 | 96 |
| Class B | 62 | 72 | 76 | 80 | 90 |""",
 "qs": [
 ("Which class had the greater interquartile range?", ["Class A", "Class B", "They are equal", "Cannot be determined"], 0, "A: 85 − 70 = 15; B: 80 − 72 = 8."),
 ("About what percent of Class B scored 80 or below?", ["25%", "50%", "75%", "100%"], 2, "Q3 marks about the 75th percentile."),
 ("Which statement is supported?", ["Class B's scores were more spread out.", "Class A had the higher median.", "Every Class A student scored above 70.", "Class B's lowest score was 55."], 1, "Medians: 78 vs 76."),
 ]},
]
Q = [
("What is the mean of 12, 15, 18, 20, 25?", ["18", "18.5", "17", "90"], 0, "90 ÷ 5 = 18."),
("What is the median of 7, 3, 9, 12, 5, 10?", ["8", "7", "9", "7.67"], 0, "Ordered 3, 5, 7, 9, 10, 12; (7 + 9)/2 = 8."),
("What is the mode of 4, 6, 6, 7, 9, 9, 9, 11?", ["6", "7.625", "9", "11"], 2, "9 appears most often."),
("What is the range of 23, 41, 17, 35, 29?", ["24", "18", "41", "12"], 0, "41 − 17."),
("A student's mean on 4 tests is 82. What must she score on the 5th test for a mean of 85?", ["88", "97", "90", "95"], 1, "Need 425 total; 425 − 328 = 97."),
("Data: 10, 12, 13, 15, 80. Which measure best represents a typical value?", ["Mean", "Median", "Range", "Maximum"], 1, "The outlier 80 distorts the mean."),
("Each value in a data set is increased by 4. What happens to the mean?", ["It stays the same.", "It increases by 4.", "It doubles.", "It decreases by 4."], 1, "Adding a constant shifts the mean."),
("Each value in a data set is increased by 4. What happens to the range?", ["It increases by 4.", "It stays the same.", "It doubles.", "It decreases."], 1, "Spread is unchanged by shifting."),
("Class A (20 students) averaged 80 and Class B (30 students) averaged 90. What is the combined mean?", ["85", "86", "84", "88"], 1, "(1,600 + 2,700) ÷ 50 = 86."),
("A distribution has a long tail of high values. How do the mean and median compare?", ["Mean > median", "Mean < median", "Mean = median", "Cannot compare"], 0, "Right skew pulls the mean up."),
("Which display is best for showing the percent of a budget spent in each category?", ["Line graph", "Circle graph", "Scatterplot", "Stem-and-leaf plot"], 1, "Parts of a whole."),
("Which display best shows the relationship between hours studied and test scores for 30 students?", ["Circle graph", "Scatterplot", "Pictograph", "Bar graph of one student"], 1, "Two numerical variables."),
("In a circle graph, a category is 15% of the total. What is its central angle?", ["15°", "54°", "45°", "36°"], 1, "0.15 × 360."),
("A circle graph shows that 40% of 350 students chose soccer. How many chose soccer?", ["140", "120", "175", "40"], 0, "0.4 × 350."),
("A scatterplot shows that as outdoor temperature rises, heating costs fall. This is", ["A positive association", "A negative association", "No association", "Proof of causation"], 1, "One rises as the other falls."),
("Stem-and-leaf plot: 2 | 3 5 8; 3 | 0 4 4 7; 4 | 1. What is the median?", ["34", "32", "30", "37"], 1, "Values 23, 25, 28, 30, 34, 34, 37, 41; median (30 + 34)/2 = 32."),
("For the stem-and-leaf plot 2 | 3 5 8; 3 | 0 4 4 7; 4 | 1, what is the mode?", ["30", "34", "37", "None"], 1, "34 appears twice."),
("What is the probability of rolling an even number on a fair six-sided die?", ["1/6", "1/3", "1/2", "2/3"], 2, "3 of 6."),
("A bag has 5 red, 3 blue and 2 green marbles. What is the probability of drawing a blue marble?", ["3/10", "3/7", "1/3", "1/5"], 0, "3 of 10."),
("The probability of rain tomorrow is 0.35. What is the probability it does not rain?", ["0.35", "0.65", "0.5", "1.35"], 1, "1 − 0.35."),
("A coin is flipped and a die is rolled. What is the probability of heads and a 5?", ["1/12", "1/6", "1/8", "2/3"], 0, "1/2 × 1/6."),
("Two cards are drawn without replacement from 4 red and 6 black cards. What is the probability both are red?", ["2/15", "4/25", "4/10", "1/5"], 0, "4/10 × 3/9 = 12/90 = 2/15."),
("How many outfits can be made from 4 shirts, 3 pants and 2 pairs of shoes?", ["9", "24", "12", "18"], 1, "4 × 3 × 2."),
("How many ways can 5 students line up in a row?", ["25", "120", "60", "5"], 1, "5! = 120."),
("In how many ways can a committee of 2 be chosen from 6 people?", ["12", "15", "30", "36"], 1, "6 × 5 ÷ 2."),
("A spinner has a 1/4 chance of landing on blue. In 80 spins, about how many times should it land on blue?", ["4", "20", "25", "40"], 1, "80 × 1/4."),
("A coin landed heads 58 times in 100 flips. What is the experimental probability of heads?", ["0.5", "0.58", "0.42", "58"], 1, "58/100."),
("What is the probability that the sum of two fair dice is 7?", ["1/12", "1/6", "7/36", "1/7"], 1, "6 of 36."),
("A survey of 50 volunteers at a gym found that 90% exercise daily. Why might this not represent all adults in the town?", ["The sample is too large.", "Gym volunteers are not a random, representative sample of adults.", "Surveys are never useful.", "90% is too high to be possible."], 1, "Self-selected gym members are likely more active."),
("A histogram shows heights of 40 plants in intervals of 5 cm. The tallest bar is for 20-25 cm, with 14 plants. What percent of the plants are 20-25 cm?", ["14%", "35%", "28%", "20%"], 1, "14 ÷ 40 = 0.35."),
("Five-number summary: min 10, Q1 18, median 24, Q3 30, max 46. What is the interquartile range?", ["36", "12", "24", "6"], 1, "30 − 18."),
("Data: 3, 5, 5, 6, 8, 9. If 20 is added to the data set, which measure changes the most?", ["Median", "Mode", "Mean", "None"], 2, "The mean is most affected by an outlier."),
("Which data set has the greatest standard deviation?", ["5, 5, 5, 5", "4, 5, 5, 6", "1, 5, 5, 9", "5, 6, 5, 6"], 2, "Values farthest from the mean."),
("A line graph shows sales rising from 200 in January to 350 in June. What was the average monthly increase?", ["25", "30", "50", "150"], 1, "150 over 5 months."),
("A bar graph's vertical axis starts at 80 instead of 0. Bars show 85 and 90. What effect does this have?", ["It makes the difference look larger than it is.", "It makes the difference look smaller.", "It has no effect.", "It changes the data values."], 0, "A truncated axis exaggerates differences."),
("A bag has 3 red and 7 blue chips. A chip is drawn, replaced, and another is drawn. What is the probability both are blue?", ["49/100", "7/10", "42/90", "14/20"], 0, "7/10 × 7/10."),
("Which event is impossible when rolling a standard die?", ["Rolling a 6", "Rolling a number less than 7", "Rolling a 0", "Rolling an odd number"], 2, "No face shows 0."),
("Test scores: 72, 85, 85, 90, 93. What are the mean and median?", ["Mean 85, median 85", "Mean 85, median 90", "Mean 87, median 85", "Mean 85, median 87"], 0, "Sum 425 ÷ 5 = 85; middle 85."),
("A data set's mean is 50. A value of 50 is added. What happens to the mean?", ["It increases.", "It decreases.", "It stays 50.", "It doubles."], 2, "Adding the mean doesn't change it."),
("A survey found 120 of 300 students prefer morning classes. If the school has 1,500 students, about how many would be expected to prefer morning classes?", ["400", "600", "120", "750"], 1, "40% of 1,500."),
("Which statement about correlation is true?", ["Correlation proves causation.", "A strong correlation shows two variables are associated but doesn't prove one causes the other.", "Correlation is always positive.", "Correlation requires a circle graph."], 1, "Association isn't causation."),
("Ten students' quiz scores have a mean of 7. One student's score of 2 is corrected to 12. What is the new mean?", ["7", "8", "12", "9"], 1, "Total rises by 10: 80 ÷ 10 = 8."),
("A three-digit code uses digits 1-9 with no repetition. How many codes are possible?", ["729", "504", "27", "84"], 1, "9 × 8 × 7."),
("P(A) = 0.3 and P(B) = 0.4, and A and B can't both happen. What is P(A or B)?", ["0.12", "0.7", "0.1", "0.58"], 1, "Mutually exclusive: add."),
("In a dot plot of 15 values, 9 values are at 4 and the rest are spread from 5 to 10. What is the mode?", ["4", "5", "10", "7"], 0, "4 occurs most often."),
("Which display shows each individual data value and the shape of the distribution for a small numerical data set?", ["Dot plot", "Circle graph", "Line graph of totals", "Venn diagram"], 0, "Dot plots show every value."),
]
