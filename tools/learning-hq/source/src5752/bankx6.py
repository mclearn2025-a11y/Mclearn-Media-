# Added 2026-12-10 after comparing the course with the official ETS Study Companions (5713, 5723, 5733): scenario items for
# outline topics with thin coverage. Original McLearn Media items, not ETS questions.
CAT = "Math: Number and Quantity"
Q = [
("Which of these numbers is prime?", ["37", "39", "51", "57"], 0, "37 has exactly two factors, 1 and 37, so 37 is prime."),
("Which number is divisible by both 3 and 5?", ["135", "125", "132", "143"], 0, "135 ends in 5 and its digits add to 9, a multiple of 3, so 135 is divisible by both."),
("A pump moves water at a constant rate of 15 cubic feet per minute. How many cubic feet does it move in 2 hours?", ["1,800", "30", "900", "7.5"], 0, "2 hours = 120 minutes, and 15 x 120 = 1,800 cubic feet."),
("A hallway is 18 feet long. How many yards is that?", ["6", "54", "216", "1.5"], 0, "3 feet = 1 yard, so 18 / 3 = 6 yards."),
("A recipe uses 750 milliliters of milk. How many liters is that?", ["0.75", "7.5", "75", "750,000"], 0, "1 liter = 1,000 milliliters, so 750 / 1,000 = 0.75 liters."),
]
CAT2 = "Math: Algebra and Geometry"
Q2 = [
("Which expression is equivalent to 6(x + 4)?", ["6x + 24", "6x + 4", "x + 24", "10x"], 0, "By the distributive property, 6(x + 4) = 6x + 6(4) = 6x + 24."),
("What are the solutions of x squared = 49?", ["x = 7 or x = -7", "x = 7 only", "x = 24.5", "x = 2,401"], 0, "Both 7 x 7 and (-7) x (-7) equal 49, so x = 7 or x = -7."),
("A sequence starts at 2, and each term is 3 more than twice the term before. What is the fourth term?", ["37", "11", "17", "29"], 0, "Terms: 2, then 2(2) + 3 = 7, then 2(7) + 3 = 17, then 2(17) + 3 = 37."),
("Which statement is always true?", ["Every square is a rhombus", "Every rhombus is a square", "Every rectangle is a square", "Every parallelogram is a rectangle"], 0, "A square has four equal sides, so it meets the definition of a rhombus."),
("Two triangles are similar. The shorter triangle has sides 3, 4 and 5; the longer has a shortest side of 9. What is the longest side of the larger triangle?", ["15", "11", "12", "45"], 0, "The scale factor is 9 / 3 = 3, so the longest side is 5 x 3 = 15."),
]
CAT3 = "Math: Data Interpretation, Statistics and Probability"
Q3 = [
("In a random sample of 80 students at a school of 1,200, 20 said they bike to school. About how many students at the school bike to school?", ["300", "20", "25", "60"], 0, "20 / 80 = 25%, and 25% of 1,200 = 300 students."),
("A line of best fit for hours studied (h) and test score (s) is s = 5h + 60. What score does the model predict for 4 hours of study?", ["80", "64", "69", "260"], 0, "s = 5(4) + 60 = 80."),
("A study finds that cities with more ice cream sales have more sunburn cases. Which conclusion is best supported?", ["The two are correlated, possibly because both rise in hot, sunny weather; the data do not show that ice cream causes sunburn", "Ice cream causes sunburn", "Sunburn causes people to buy ice cream", "There is no relationship"], 0, "Correlation is not causation; a third factor such as hot weather may explain both."),
]
CAT4 = "Writing: Language and Research Skills"
Q4 = [
("Which sentence uses a pronoun correctly?", ["The principal and I met with the families", "The principal and myself met with the families", "Myself and the principal met with the families", "The principal and me met with the families"], 0, "A compound subject needs the subject pronoun 'I'."),
("'When Ms. Ruiz called Mrs. Lee, she said the meeting had moved.' What is the error?", ["A vague pronoun: 'she' could refer to either woman", "A subject-verb agreement error", "A comma splice", "No error"], 0, "A vague pronoun lacks a clear antecedent; name the speaker to fix it."),
("'The committee has reviewed the proposals and will announce its decision on Friday.' Which choice is best?", ["No error", "Change 'has' to 'have'", "Change 'its' to 'their'", "Change 'will announce' to 'announced'"], 0, "Every part is correct, so 'No error' is the right choice."),
]
