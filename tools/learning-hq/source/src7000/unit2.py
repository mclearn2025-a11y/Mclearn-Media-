import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('wk_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L

UNIT = {
"title": "Applied Math I: Levels 3 and 4",
"summary": "One- and two-step workplace math: money, whole numbers, fractions, decimals, percents, simple measurement and conversions, averages and ratios, plus a routine for reading word problems and the formula sheet.",
"lessons": [

L("Whole numbers, money and one-step problems (level 3)",
  "Solve one-step workplace problems with whole numbers and money, and choose the right operation from the situation.",
  """
What level 3 looks like. Level 3 Applied Math questions are short and direct. The information you need is given in the order you need it, there is little or no extra information, and one operation (add, subtract, multiply or divide) solves the problem. Typical tasks: total a few prices, make change, find how many boxes fit, or multiply an hourly wage by hours.

Choosing the operation. The words in a problem describe an action. Ask: what is happening?
- Combining amounts (a total, altogether, in all): add.
- Finding a difference (how much more, how many left, change from a bill): subtract.
- Equal groups (each, per, every, at a rate of): multiply to find the total.
- Splitting into equal groups (each gets, how many per, share equally): divide.

Money. Line up decimal points when adding or subtracting money. To make change, subtract the total from the amount paid: if a customer pays $20.00 for a $13.47 order, the change is $20.00 − $13.47 = $6.53. You can check by counting up: $13.47 + $0.53 = $14.00, + $6.00 = $20.00.

Wages. Pay = hourly rate × hours. At $15.25 per hour for 8 hours, pay is $122.00.

Remainders. In workplace division, the remainder changes the answer depending on the question. If 75 parts go into boxes of 8, then 75 ÷ 8 = 9 remainder 3:
- "How many full boxes?" 9.
- "How many boxes are needed to pack every part?" 10 (round up).
- "How many parts are left over?" 3.

Estimate first. Round to friendly numbers and estimate before you calculate: 6 cases at $19.89 is about 6 × $20 = $120. If your calculator says $1,193.40, you know you pressed a wrong key.
""",
  """
A cashier rings up a $4.29 sandwich, a $1.89 drink and a $2.15 snack. Total: $4.29 + $1.89 + $2.15 = $8.33. The customer pays with a $10 bill. Change: $10.00 − $8.33 = $1.67.
""",
  [("Operation", "Addition, subtraction, multiplication or division."),
   ("Remainder", "What is left over after dividing into equal groups."),
   ("Estimate", "A quick approximate answer used to check a calculation.")],
  "Keep a receipt from a store. Re-add the items by hand, then check the tax and change. Write the operation you used for each step.",
  [("A worker earns $16 per hour and works 7 hours. How much does the worker earn?",
    ["$23", "$112", "$102", "$116"], 1, "Pay = rate × hours = $16 × 7 = $112."),
   ("Sixty-two bottles are packed 6 to a case. How many cases are needed to pack all the bottles?",
    ["10", "11", "12", "9"], 1, "62 ÷ 6 = 10 remainder 2. The 2 extra bottles need another case, so 11 cases."),
   ("A customer's total is $17.36 and she pays with a $20 bill. How much change does she get?",
    ["$3.74", "$2.64", "$2.74", "$3.64"], 1, "$20.00 − $17.36 = $2.64.")],
  """
Why "keywords" are not enough. Many students learn that "left" means subtract. But "Each box has 12 left in it; how many in 5 boxes?" is multiplication. Instead of hunting for keywords, picture the situation: are you joining, separating, making equal groups or sharing equally? Drawing a quick sketch or bar model takes seconds and prevents most operation errors.

Checking with inverse operations. Addition checks subtraction and multiplication checks division: if 75 ÷ 8 = 9 remainder 3, then 8 × 9 + 3 should equal 75. It does.

Workplace reality. In real jobs, wrong arithmetic costs money: an order of 10 cases instead of 11 leaves a customer short. That is why WorkKeys asks about remainders in context and why employers value people who check their work.
""",
  [("A shift lead orders 4 boxes of gloves at $12.75 each. What is the total?", "4 × $12.75 = $51.00."),
   ("140 brochures are split equally among 6 stores. How many does each store get, and how many are left?", "140 ÷ 6 = 23 remainder 2. Each store gets 23, and 2 are left over."),
   ("Estimate 9 × $31.20, then compute exactly.", "Estimate 9 × $30 = $270. Exact: 9 × $31.20 = $280.80.")],
  [_h.KHAN_ARITH, _h.OS_PREALG]),

L("Fractions, decimals and percents at work (levels 3 and 4)",
  "Convert between fractions, decimals and percents and use them in simple workplace problems such as discounts, tips and portions.",
  """
Three ways to write a part. One half can be written as the fraction 1/2, the decimal 0.5 or the percent 50%. Workplace problems switch between them, so be fluent with these common ones:
- 1/2 = 0.5 = 50%
- 1/4 = 0.25 = 25%; 3/4 = 0.75 = 75%
- 1/5 = 0.2 = 20%
- 1/10 = 0.1 = 10%
- 1/3 ≈ 0.333 ≈ 33.3%; 2/3 ≈ 0.667 ≈ 66.7%
- 1/8 = 0.125 = 12.5%

Converting.
- Fraction to decimal: divide the top by the bottom. 3/8 = 3 ÷ 8 = 0.375.
- Decimal to percent: multiply by 100 (move the point two places right). 0.375 = 37.5%.
- Percent to decimal: divide by 100. 6% = 0.06.

Percent of a number. Change the percent to a decimal and multiply. 15% of $40 = 0.15 × $40 = $6.

Level 3 percent problems give you the percent and the amount and ask for a simple part (a 10% discount on $30). Level 4 adds a second step: after the discount, what is the price? $30 − $3 = $27, or in one step 90% of $30 = 0.9 × $30 = $27.

Fractions of amounts. To find 3/4 of 24 gallons, divide by the bottom and multiply by the top: 24 ÷ 4 = 6, × 3 = 18 gallons.

Adding fractions with the same denominator. 1/8 inch + 3/8 inch = 4/8 inch = 1/2 inch. Different denominators need a common denominator: 1/2 + 1/4 = 2/4 + 1/4 = 3/4.

Mixed numbers. A board 5 1/2 feet long is 5.5 feet. Converting mixed numbers to decimals is often the easiest way to use a calculator.
""",
  """
A restaurant adds an 18% tip to a $45.00 bill for a large party. Tip: 0.18 × $45.00 = $8.10. Total: $45.00 + $8.10 = $53.10. In one step: 1.18 × $45.00 = $53.10.
""",
  [("Percent", "Parts per hundred: 35% means 35 out of 100."),
   ("Denominator", "The bottom number of a fraction: how many equal parts make a whole."),
   ("Mixed number", "A whole number and a fraction, such as 2 3/4.")],
  "Find three sale signs (in a store or online). For each, calculate the discount amount and the sale price, and check the store's math.",
  [("What is 3/5 written as a percent?",
    ["35%", "60%", "53%", "0.6%"], 1, "3 ÷ 5 = 0.6, and 0.6 × 100 = 60%."),
   ("A $60 jacket is 25% off. What is the sale price?",
    ["$15", "$35", "$45", "$48"], 2, "25% of $60 is $15, and $60 − $15 = $45. Or 75% of $60 = $45."),
   ("A recipe needs 3/4 cup of oil for one batch. How much oil is needed for 4 batches?",
    ["3 cups", "4 3/4 cups", "2 cups", "1 cup"], 0, "4 × 3/4 = 12/4 = 3 cups.")],
  """
Why percents dominate workplace math. Percents let us compare parts of different-sized wholes: a 4% defect rate means the same thing on a run of 500 parts or 50,000. Sales tax, discounts, commissions, tips, interest, markups and error rates are all percents.

The "of means multiply" rule. In "20% of 150," the word "of" tells you to multiply: 0.20 × 150 = 30. The same works with fractions: "2/3 of 90" is 2/3 × 90 = 60.

Finding 10% and building from it. To find 15% mentally, find 10% (move the decimal one place left) and add half of that: 10% of $48 is $4.80, half is $2.40, so 15% is $7.20. Mental strategies help you catch calculator mistakes.

Rounding money. Round money to the nearest cent unless the question says otherwise. If a problem says "round to the nearest dollar," do that only at the end.
""",
  [("Convert 7/8 to a decimal and a percent.", "7 ÷ 8 = 0.875 = 87.5%."),
   ("A salesperson earns 5% commission on $2,400 in sales. What is the commission?", "0.05 × $2,400 = $120."),
   ("Add 1 1/2 feet and 2 3/4 feet. Give the answer as a mixed number and a decimal.", "1 2/4 + 2 3/4 = 3 5/4 = 4 1/4 feet = 4.25 feet.")],
  [_h.KHAN_ARITH, _h.OS_PREALG]),

L("Measurement and simple conversions (levels 3 and 4)",
  "Read measurements and convert between common U.S. customary units, and between minutes and hours, using one conversion step.",
  """
Common U.S. customary units you should know (the formula sheet lists many of them, but knowing them saves time):
- Length: 12 inches = 1 foot; 3 feet = 1 yard; 5,280 feet = 1 mile.
- Weight: 16 ounces = 1 pound; 2,000 pounds = 1 ton.
- Volume: 8 fluid ounces = 1 cup; 2 cups = 1 pint; 2 pints = 1 quart; 4 quarts = 1 gallon; 1 gallon = 128 fluid ounces.
- Time: 60 seconds = 1 minute; 60 minutes = 1 hour.

Which way to convert. Going from a big unit to a small unit gives a bigger number, so multiply. Going from small to big gives a smaller number, so divide.
- 3 feet to inches: 3 × 12 = 36 inches.
- 48 ounces to pounds: 48 ÷ 16 = 3 pounds.

Time on a time card. Minutes do not work like decimals. 7 hours 30 minutes is 7.5 hours, not 7.3. Convert minutes to a decimal by dividing by 60: 45 minutes = 45 ÷ 60 = 0.75 hour. Payroll often uses this: 8 hours 15 minutes = 8.25 hours.

Elapsed time. From 8:45 a.m. to 3:15 p.m.: 8:45 to 12:45 is 4 hours; 12:45 to 3:15 is 2 hours 30 minutes; total 6 hours 30 minutes = 6.5 hours.

Reading a ruler. A standard inch ruler is marked in 1/16ths. The longest marks are inches, then halves, quarters, eighths and sixteenths. A mark three sixteenths past 2 inches is 2 3/16 inches.

Level 4 adds a step. For example, find the total length of 4 pieces that are each 2 feet 9 inches long: 2 ft 9 in = 33 inches; 4 × 33 = 132 inches = 11 feet.
""",
  """
A worker clocks in at 6:50 a.m. and out at 3:20 p.m. with a 30-minute unpaid lunch. 6:50 to 2:50 is 8 hours; 2:50 to 3:20 is 30 minutes, so 8 hours 30 minutes on site. Minus 30 minutes lunch = 8 hours paid.
""",
  [("Customary units", "U.S. units such as inches, feet, pounds and gallons."),
   ("Conversion factor", "A relationship between units, such as 12 inches = 1 foot, used to change units."),
   ("Elapsed time", "The amount of time that passes between a start time and an end time.")],
  "Measure three objects with a ruler to the nearest 1/16 inch and convert each to a decimal number of inches.",
  [("How many inches are in 4 1/2 feet?",
    ["48", "54", "52", "45"], 1, "4.5 × 12 = 54 inches."),
   ("A worker logs 7 hours 45 minutes. What is that in decimal hours?",
    ["7.45", "7.75", "7.5", "7.8"], 1, "45 ÷ 60 = 0.75, so 7.75 hours."),
   ("A tank holds 6 gallons. How many quarts is that?",
    ["24", "12", "18", "48"], 0, "Each gallon is 4 quarts: 6 × 4 = 24 quarts.")],
  """
Why the U.S. still uses two systems. Science, medicine and most of the world use the metric (SI) system, but many U.S. trades still use customary units. Workers in health care, manufacturing and logistics often convert between them, which is why Level 6 and 7 Applied Math includes metric conversions (Unit 3). The National Institute of Standards and Technology (NIST) publishes the official conversion factors.

Unit labels prevent mistakes. Write units on every number in your work: "33 in × 4 = 132 in; 132 in ÷ 12 in/ft = 11 ft." If the units do not come out right, the setup is wrong. This habit, called dimensional analysis, scales up to the hardest level 7 problems.

Precision on the job. Rounding too early causes errors that grow. Keep full values until the last step, then round to what the job needs (the nearest 1/16 inch for carpentry, the nearest cent for money, the nearest tenth of an hour on some time cards).
""",
  [("Convert 2.5 pounds to ounces.", "2.5 × 16 = 40 ounces."),
   ("How long is it from 10:40 a.m. to 1:05 p.m.?", "10:40 to 12:40 is 2 hours; 12:40 to 1:05 is 25 minutes. Total 2 hours 25 minutes."),
   ("Three boards are 4 ft 8 in, 3 ft 10 in and 5 ft 6 in long. What is the total length in feet and inches?", "Feet: 4 + 3 + 5 = 12. Inches: 8 + 10 + 6 = 24 = 2 feet. Total 14 feet 0 inches.")],
  [_h.NIST_UNITS, _h.KHAN_GEO, _h.OS_PREALG]),

L("Two-step problems, averages and simple ratios (level 4)",
  "Solve two-step problems, compute averages, and use simple ratios and rates in workplace situations.",
  """
What changes at level 4. Level 4 problems often take two steps, may present information out of order, and may include a little extra information you do not need. They also introduce averages, simple ratios, fractions and percents in context, and reading a value from a simple table before calculating.

A two-step routine.
1. Read the last sentence: what is the question?
2. Underline the numbers you need; cross out the ones you do not.
3. Plan the two steps in words ("find the total cost, then subtract from the budget").
4. Calculate and label each step.
5. Check: does the answer fit the situation?

Averages (means). Add the values, then divide by how many there are. Daily sales of $410, $380, $455 and $395 total $1,640; the average is $1,640 ÷ 4 = $410.

Rates. A rate compares two different units: miles per hour, dollars per pound, parts per minute. If a machine makes 45 parts per minute, in 8 minutes it makes 45 × 8 = 360 parts. To find a unit rate, divide: $7.50 for 3 pounds is $2.50 per pound.

Simple ratios. A ratio compares quantities: 2 parts concentrate to 5 parts water is 2:5. To scale up, multiply both parts by the same number. For 6 parts concentrate, multiply by 3: 6 parts concentrate to 15 parts water.

Watch out for extra information. "A crew of 4 painters uses 3 gallons per room and has 7 rooms to paint. How many gallons are needed?" The number of painters does not matter: 3 × 7 = 21 gallons.
""",
  """
A store orders 5 boxes of light bulbs at $18 each and 3 boxes of batteries at $24 each. Total cost? Step 1: 5 × $18 = $90. Step 2: 3 × $24 = $72. Total: $90 + $72 = $162.
""",
  [("Mean (average)", "The sum of the values divided by the number of values."),
   ("Rate", "A comparison of two different units, such as dollars per hour."),
   ("Ratio", "A comparison of two quantities, written as 2:5 or 2 to 5.")],
  "Track one number for a week (steps walked, miles driven, minutes studied). Compute the daily average and say whether any day was far from the average.",
  [("A worker packs 28, 34, 31 and 27 boxes in four hours. What is the average per hour?",
    ["30", "31", "29", "32"], 0, "28 + 34 + 31 + 27 = 120, and 120 ÷ 4 = 30."),
   ("A cleaning solution uses 1 part bleach to 9 parts water. How much water goes with 3 cups of bleach?",
    ["12 cups", "27 cups", "9 cups", "30 cups"], 1, "Multiply both parts by 3: 3 cups bleach to 27 cups water."),
   ("A van holds 12 passengers. A group of 50 people needs a ride, and each van costs $85 to rent. What is the rental cost?",
    ["$340", "$425", "$4,250", "$510"], 1, "50 ÷ 12 = 4 remainder 2, so 5 vans are needed. 5 × $85 = $425.")],
  """
Why averages can mislead. One very large or small value pulls the mean. Five employees earning $40,000 and one earning $400,000 have a mean salary of $100,000, which describes nobody. The median (the middle value) resists outliers. WorkKeys mostly asks for means, but knowing when they mislead helps on Graphic Literacy too.

Weighted averages. If a store sells 30 items at $2 and 10 items at $6, the average price per item is not ($2 + $6) ÷ 2 = $4. It is (30 × $2 + 10 × $6) ÷ 40 = $120 ÷ 40 = $3. Level 5 and 6 problems sometimes test this.

Unit rates make comparisons fair. "Which is cheaper, 3 lb for $7.50 or 5 lb for $11.75?" Unit prices: $2.50 per lb and $2.35 per lb, so the 5-lb bag is cheaper per pound. This is the core of the "best deal" problems at level 5.
""",
  [("Test scores were 82, 90, 76 and 88. What is the average?", "Sum 336; 336 ÷ 4 = 84."),
   ("A printer prints 24 pages per minute. How long does a 420-page job take?", "420 ÷ 24 = 17.5 minutes."),
   ("A mortar mix is 1 part cement to 3 parts sand. How much of each is in 20 buckets of mix?", "1 + 3 = 4 parts. 20 ÷ 4 = 5 buckets per part: 5 buckets cement and 15 buckets sand.")],
  [_h.KHAN_PRE, _h.OS_PREALG]),

L("Reading the problem and using the formula sheet",
  "Use a reliable routine for workplace word problems, find what you need on the formula sheet, and check answers for reasonableness.",
  """
The formula sheet. On the real Applied Math test you get a formula sheet. It contains common unit conversions (length, weight, volume, time, and metric equivalents), formulas for perimeter, area and volume of common shapes, and temperature conversions. Before you start the first question, spend a minute looking over it so you know what is there. You still need to know when to use each formula; the sheet does not tell you.

The five-step routine (works at every level).
1. Goal: read the last sentence. Write what the answer is (a cost? a number of boxes? feet?).
2. Facts: list the numbers you need with their units. Ignore extra information.
3. Plan: write the steps in words before you calculate.
4. Solve: do one step at a time, labeling units.
5. Check: is the size of the answer reasonable? Is it in the units asked for? Did you answer the question asked (for example, the change, not the total)?

Common traps in the answer choices. Test writers include the answers you get from common mistakes:
- Stopping after step 1 (the total instead of the change).
- Using the wrong operation (dividing when you should multiply).
- Forgetting to convert units (inches vs feet).
- Rounding the wrong way (9.2 boxes means 10 boxes when everything must be packed).
If your answer matches a choice, that is not proof it is right. Check it.

Using a calculator well. Enter numbers carefully, and estimate first so you notice keying mistakes. For multi-step problems, write down intermediate answers. With a percent key, know whether it works the way you expect; using decimals (0.15 for 15%) avoids surprises.
""",
  """
"A carpet costs $3.25 per square foot. A room is 12 feet by 15 feet. Installation is a flat $95. What is the total cost?" Goal: total cost in dollars. Facts: $3.25/sq ft, 12 ft, 15 ft, $95. Plan: area, then carpet cost, then add installation. Solve: 12 × 15 = 180 sq ft; 180 × $3.25 = $585; $585 + $95 = $680. Check: about 200 × $3 = $600 plus about $100, so $680 is reasonable.
""",
  [("Reasonableness check", "Asking whether the answer's size and units make sense in the situation."),
   ("Distractor", "A wrong answer choice built from a common mistake."),
   ("Intermediate answer", "The result of one step that you use in the next step.")],
  "Take five practice problems from this course and, before solving, write the goal, the facts and the plan in words. Then solve and check each.",
  [("A problem asks how much change a customer receives. You find the total cost, $36.40. What is the most common mistake now?",
    ["Choosing $36.40, the total, instead of the change", "Rounding to $36", "Dividing by 2", "Converting to cents"], 0,
    "A common trap is stopping after the first step. The question asks for the change, so subtract the total from the amount paid."),
   ("Which belongs on the formula sheet rather than in a problem?",
    ["The price of a part", "The number of inches in a foot", "A worker's hourly wage", "The size of an order"], 1,
    "Standard conversions and formulas are on the sheet. Facts about the situation are in the problem."),
   ("A 150-mile trip takes 3 hours. A student computes 450 mph. What check would catch the mistake?",
    ["Checking whether a car could reasonably travel that fast", "Using more decimal places", "Reading the formula sheet", "Rounding to the nearest ten"], 0,
    "450 mph is not a reasonable driving speed. The correct calculation is 150 ÷ 3 = 50 mph.")],
  """
Why writing the plan in words works. Math educators call this "problem representation": deciding what kind of problem it is before calculating. Research on problem solving (for example, studies summarized in the Institute of Education Sciences practice guide on math problem solving) finds that students who name the problem type and plan steps solve multi-step problems more accurately.

Why distractors work. Wrong choices look right because they come from real mistakes. If you know the common mistakes, you can check against them: "Did I convert? Did I answer what was asked? Did I round the right way?"

Using estimation as a filter. Before choosing, cross out choices that are clearly too big or too small. On a 55-minute test this can save a minute or two.
""",
  [("Write the five-step routine from memory.", "Goal, facts, plan, solve, check."),
   ("A floor is 10 ft by 14 ft and tile costs $4 per square foot. A student answers $192. What mistake was made, and what is the correct cost?", "The student used the perimeter (10 + 14 + 10 + 14 = 48 ft) instead of the area: 48 × $4 = $192. Area is 10 × 14 = 140 sq ft; cost is 140 × $4 = $560."),
   ("Estimate 19.8 × 51.2, then explain how the estimate would catch a calculator error of 10,137.6.", "Estimate 20 × 50 = 1,000. A result of 10,137.6 is ten times too big, so a decimal point was misplaced; the correct product is 1,013.76.")],
  [["Institute of Education Sciences: Improving mathematical problem solving in grades 4 through 8 (practice guide)", "https://ies.ed.gov/ncee/wwc/PracticeGuide/16"], _h.KHAN_PRE, _h.NIST_UNITS]),

]}
