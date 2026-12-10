# Why-not rationales for bankx5.py.
WHY = {
"Which of these numbers is prime?": {
  "39": "39 = 3 x 13, so it has more than two factors.",
  "51": "51 = 3 x 17 (its digits add to 6, a multiple of 3).",
  "57": "57 = 3 x 19 (its digits add to 12, a multiple of 3).",
},
"Which number is divisible by both 3 and 5?": {
  "125": "125 ends in 5 but its digits add to 8, not a multiple of 3.",
  "132": "132's digits add to 6, but it does not end in 0 or 5.",
  "143": "143 ends in 3 and its digits add to 8.",
},
"A pump moves water at a constant rate of 15 cubic feet per minute. How many cubic feet does it move in 2 hours?": {
  "30": "30 multiplies by 2 without converting hours to minutes.",
  "900": "900 is the amount for 1 hour, not 2.",
  "7.5": "7.5 divides the rate by 2 instead of multiplying by 120 minutes.",
},
"A hallway is 18 feet long. How many yards is that?": {
  "54": "54 multiplies by 3 instead of dividing.",
  "216": "216 converts feet to inches, not yards.",
  "1.5": "1.5 divides by 12, the inches-per-foot factor.",
},
"A recipe uses 750 milliliters of milk. How many liters is that?": {
  "7.5": "7.5 divides by 100 instead of 1,000.",
  "75": "75 treats milli- as 1/10.",
  "750,000": "750,000 multiplies instead of dividing.",
},
"Which expression is equivalent to 6(x + 4)?": {
  "6x + 4": "Only the x term was multiplied by 6; the 4 must be multiplied too.",
  "x + 24": "The x term must also be multiplied by 6.",
  "10x": "Unlike terms cannot be combined into 10x.",
},
"What are the solutions of x squared = 49?": {
  "x = 7 only": "A negative number squared is also positive, so -7 works too.",
  "x = 24.5": "24.5 divides by 2 instead of taking the square root.",
  "x = 2,401": "2,401 squares 49 instead of taking its square root.",
},
"A sequence starts at 2, and each term is 3 more than twice the term before. What is the fourth term?": {
  "11": "11 doubles 4 and adds 3, which does not follow the sequence from 2.",
  "17": "17 is the third term, not the fourth.",
  "29": "29 adds 3 then doubles, reversing the rule's order.",
},
"Which statement is always true?": {
  "Every rhombus is a square": "A rhombus need not have right angles.",
  "Every rectangle is a square": "A rectangle need not have four equal sides.",
  "Every parallelogram is a rectangle": "A parallelogram need not have right angles.",
},
"Two triangles are similar. The shorter triangle has sides 3, 4 and 5; the longer has a shortest side of 9. What is the longest side of the larger triangle?": {
  "11": "11 adds 6 to 5 instead of using the scale factor.",
  "12": "12 is the larger triangle's middle side.",
  "45": "45 multiplies 5 by 9 instead of by the scale factor 3.",
},
"In a random sample of 80 students at a school of 1,200, 20 said they bike to school. About how many students at the school bike to school?": {
  "20": "20 is the count in the sample, not the school.",
  "25": "25 is the sample percent, not a number of students.",
  "60": "60 uses the wrong proportion.",
},
"A line of best fit for hours studied (h) and test score (s) is s = 5h + 60. What score does the model predict for 4 hours of study?": {
  "64": "64 adds 4 to 60 without multiplying by 5.",
  "69": "69 adds 5 and 4 to 60.",
  "260": "260 multiplies 60 by 4 and adds 20.",
},
"A study finds that cities with more ice cream sales have more sunburn cases. Which conclusion is best supported?": {
  "Ice cream causes sunburn": "Correlation alone does not show cause.",
  "Sunburn causes people to buy ice cream": "The data show only that the two move together.",
  "There is no relationship": "The data do show a positive relationship.",
},
"Which sentence uses a pronoun correctly?": {
  "The principal and myself met with the families": "'Myself' is intensive or reflexive and cannot be part of the subject.",
  "Myself and the principal met with the families": "'Myself' cannot serve as a subject.",
  "The principal and me met with the families": "'Me' is an object pronoun used here as a subject.",
},
"'When Ms. Ruiz called Mrs. Lee, she said the meeting had moved.' What is the error?": {
  "A subject-verb agreement error": "'She said' and 'meeting had moved' agree correctly.",
  "A comma splice": "The comma follows an introductory clause correctly.",
  "No error": "The pronoun's antecedent is unclear, which is an error.",
},
"'The committee has reviewed the proposals and will announce its decision on Friday.' Which choice is best?": {
  "Change 'has' to 'have'": "'Committee' acting as one unit takes the singular 'has'.",
  "Change 'its' to 'their'": "The singular 'committee' takes 'its'.",
  "Change 'will announce' to 'announced'": "The future tense fits a decision still to come.",
},
}
