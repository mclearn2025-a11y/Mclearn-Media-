import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('cs_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L; H = _h

UNIT = {
"title": "Math for government work",
"summary": "The arithmetic civil service tests use, set in public-sector tasks: whole numbers, decimals and money; fractions, ratios and proportions; percents; office record keeping with tables, totals and averages; and word problems with time, rates and measurement.",
"lessons": [

L("Whole numbers, decimals and money",
  "Add, subtract, multiply and divide whole numbers, decimals and money amounts accurately, and estimate to check answers.",
  """
Most civil service math is arithmetic, not algebra. Clerical, account clerk, cashier, postal and many public safety tests ask you to total receipts, make change, find balances and check figures. Some tests allow a basic calculator and some don't; the exam announcement says which. Either way, the skills below and the habit of estimating will protect you from careless errors.

Place value. In 4,072.35 the 4 is thousands, 0 hundreds, 7 tens, 2 ones, 3 tenths, 5 hundredths. Money is written to hundredths (cents). Line up decimal points before adding or subtracting.

Adding and subtracting money. Write amounts in a column with the decimal points lined up, and fill empty places with zeros:
  $  45.60
  $   7.05
+ $ 112.00
= $ 164.65
Subtracting: to find change from $50.00 for a $37.48 purchase, subtract: 50.00 - 37.48 = 12.52. Or count up, as cashiers do: $37.48 + $0.02 = $37.50; + $0.50 = $38.00; + $2.00 = $40.00; + $10.00 = $50.00. Change = $0.02 + $0.50 + $2.00 + $10.00 = $12.52.

Multiplying decimals. Multiply as if there were no decimal points, then count the decimal places in both numbers and put that many in the answer. 12 forms × $3.75 = $45.00. 2.5 × 0.4 = 1.00 (one place + one place = two places).

Dividing decimals. Move the decimal point in the divisor to make it a whole number, and move the dividend's point the same number of places. 7.2 ÷ 0.3 = 72 ÷ 3 = 24. When dividing money among people, round to the cent and check: $100.00 ÷ 3 = $33.33 each, with $0.01 left over.

Order of operations. When a problem mixes operations: parentheses first, then multiplication and division from left to right, then addition and subtraction from left to right. 20 + 4 × 5 = 40, not 120.

Rounding. Round to the place the question asks for. Look one place to the right: 5 or more rounds up, 4 or less stays. $14.865 rounds to $14.87. 3,450 rounded to the nearest thousand is 3,000.

Estimating. Before you choose an answer, round each number and work it out roughly. 498 + 203 + 799 is about 500 + 200 + 800 = 1,500. If a choice is 15,000 or 150, you know it's wrong. Estimation is the single best defense against a decimal-point slip, which is the most common wrong answer test writers plant.

Units in money problems. Watch for cents versus dollars ("each stamp costs 78 cents"), per item versus per box ("$12 per box of 24"), and totals versus differences. Underline what the question asks: the total, the difference, the change, the cost per item.

Negative balances. Budgets and accounts can go below zero. If a fund has $1,250 and spending is $1,400, the balance is -$150 (a $150 deficit or overdraft).

A five-step routine for any arithmetic question:
1. Underline the question (what number is wanted?).
2. List the numbers you need, with units.
3. Estimate.
4. Compute carefully, lining up decimal points.
5. Compare with your estimate and reread the question before you mark.
""",
  """
A clerk receives three payments: $127.50, $48.25 and $9.80. She has $200 in the drawer at the start. How much is in the drawer now? Estimate: 128 + 48 + 10 = 186, plus 200 is about 386. Exact: 127.50 + 48.25 + 9.80 = 185.55; 200.00 + 185.55 = $385.55. The estimate confirms it.
""",
  [("Place value", "The value of a digit based on its position, such as tens or hundredths."),
   ("Estimate", "A rough answer found by rounding, used to check the exact answer."),
   ("Order of operations", "The rule for which operations come first: parentheses, multiplication and division, then addition and subtraction.")],
  "Keep the receipts from three purchases this week. Total them without a calculator, then figure the change you would get from $100. Check with a calculator.",
  [("A customer pays $20.00 for a $13.62 fee. What is the change?",
    ["$6.38", "$7.38", "$6.48", "$33.62"], 0,
    "20.00 - 13.62 = 6.38."),
   ("What is 15 + 3 × 4?",
    ["27", "72", "22", "60"], 0,
    "Multiply first: 3 × 4 = 12; then 15 + 12 = 27."),
   ("Which is the best estimate of 412 + 298 + 503?",
    ["About 1,200", "About 120", "About 12,000", "About 900"], 0,
    "400 + 300 + 500 = 1,200.")],
  [("A box of 24 folders costs $12.00. What does one folder cost?", "$12.00 ÷ 24 = $0.50."),
   ("A fund had $2,500. Spending was $1,180 and $1,465. What is the balance?", "2,500 - 1,180 - 1,465 = -145, a $145 deficit.")],
  [H.KHAN_ARITH, H.OS_PREALG]),

L("Fractions, ratios and proportions",
  "Compute with fractions, write and simplify ratios, and solve proportion problems that come up in government work.",
  """
Fractions, ratios and proportions show up whenever a test asks you to split a workload, scale a recipe for a school cafeteria, compare staffing levels or read a map scale.

Fractions. A fraction is part over whole: 3/8 means 3 parts of 8 equal parts.
- Simplify by dividing top and bottom by the same number: 12/16 = 3/4.
- Add or subtract with a common denominator: 1/4 + 2/3 = 3/12 + 8/12 = 11/12.
- Multiply straight across: 2/3 × 3/5 = 6/15 = 2/5.
- Divide by multiplying by the reciprocal (flip the second fraction): 3/4 ÷ 1/2 = 3/4 × 2/1 = 6/4 = 1 1/2.
- "Of" means multiply: 2/5 of 60 cases is 2/5 × 60 = 24 cases.
- Mixed numbers: change to improper fractions first. 2 1/2 × 4 = 5/2 × 4 = 10.

Fractions, decimals and percents are the same values written three ways. Learn the common ones: 1/2 = 0.5 = 50%; 1/4 = 0.25 = 25%; 3/4 = 0.75 = 75%; 1/5 = 0.2 = 20%; 1/8 = 0.125 = 12.5%; 1/3 is about 0.333 = 33 1/3%; 2/3 is about 0.667 = 66 2/3%; 1/10 = 0.1 = 10%.

Comparing fractions. To see which is larger, use a common denominator or convert to decimals: 5/8 = 0.625 and 3/5 = 0.6, so 5/8 is larger.

Ratios. A ratio compares two amounts: 3 clerks to 2 supervisors is 3:2. Order matters: the ratio of supervisors to clerks is 2:3. Simplify like a fraction: 12:8 = 3:2. A ratio can also give a part of a total: if a team is 3 clerks to 2 supervisors, then clerks are 3 of every 5 people, or 3/5 of the team.

Splitting by a ratio. To split 450 cases between two offices in the ratio 2:3, add the parts (2 + 3 = 5), find one part (450 ÷ 5 = 90), and multiply: 2 × 90 = 180 and 3 × 90 = 270. Check: 180 + 270 = 450.

Proportions. A proportion says two ratios are equal: a/b = c/d. Solve by cross-multiplying. If 4 inspectors can inspect 36 buildings in a day, how many can 7 inspectors inspect (same rate)? 4/36 = 7/x, so 4x = 252 and x = 63. Or find the unit rate: 36 ÷ 4 = 9 buildings per inspector, × 7 = 63.

Map and drawing scales. If 1 inch = 40 feet on a site plan, a 3.5-inch wall is 3.5 × 40 = 140 feet. If 2 cm = 5 km, then 9 cm = 9 × 2.5 = 22.5 km.

Direct versus inverse relationships. Most proportion problems are direct: more workers, more buildings inspected. Some are inverse: more workers, fewer days to finish a fixed job. If 6 workers need 10 days to paint a building, 12 workers need about 5 days (6 × 10 = 60 worker-days; 60 ÷ 12 = 5), assuming they all work at the same rate. Ask yourself which way the answer should move before you compute.

Checking. After you solve, plug the answer back in and ask whether it makes sense. If 7 inspectors are predicted to finish fewer buildings than 4, something went wrong.
""",
  """
A county office receives 840 applications. Two teams split them in the ratio 3:4. How many does the larger team process? Parts: 3 + 4 = 7. One part: 840 ÷ 7 = 120. Larger team: 4 × 120 = 480. Check: 3 × 120 = 360; 360 + 480 = 840.
""",
  [("Ratio", "A comparison of two amounts, written 3:2 or 3 to 2."),
   ("Proportion", "An equation saying two ratios are equal, solved by cross-multiplying."),
   ("Reciprocal", "A fraction flipped upside down; dividing by a fraction means multiplying by its reciprocal.")],
  "Write three proportion problems from your own life (gas mileage, a recipe, a work rate). Solve each two ways: cross-multiplying and unit rate.",
  [("What is 3/4 of 120?",
    ["90", "160", "30", "40"], 0,
    "3/4 × 120 = 90."),
   ("A team has 12 clerks and 4 supervisors. What is the ratio of supervisors to clerks in simplest form?",
    ["1:3", "3:1", "4:12", "1:4"], 0,
    "4:12 simplifies to 1:3, supervisors first."),
   ("If 5 workers process 60 claims in a day, how many claims do 8 workers process at the same rate?",
    ["96", "75", "100", "37.5"], 0,
    "Each worker does 60 ÷ 5 = 12; 12 × 8 = 96.")],
  [("Add 2/3 + 1/6.", "4/6 + 1/6 = 5/6."),
   ("On a map, 1 inch = 25 miles. Two towns are 3.2 inches apart. How far apart are they?", "3.2 × 25 = 80 miles.")],
  [H.KHAN_PRE, H.OS_PREALG]),

L("Percents: discounts, increases, rates and tax",
  "Find a percent of a number, percent change and the original amount, and solve tax, discount and budget percent problems.",
  """
Percent problems appear on almost every civil service math section. Budgets rise and fall by percents, taxes and fees are percents, and reports compare this year with last year in percents.

What percent means. Percent means per hundred: 18% = 18/100 = 0.18. To change a percent to a decimal, move the decimal point two places left (6.5% = 0.065). To change a decimal to a percent, move it two places right (0.375 = 37.5%).

The three basic questions. Every basic percent problem is part = percent × whole. Know which number is missing.
1. Find the part: What is 15% of 240? 0.15 × 240 = 36.
2. Find the percent: 36 is what percent of 240? 36 ÷ 240 = 0.15 = 15%.
3. Find the whole: 36 is 15% of what number? 36 ÷ 0.15 = 240.

Mental shortcuts. 10% is the number with the decimal moved one place left: 10% of 450 = 45. Then 5% is half of that (22.5), 20% is double (90), 1% moves two places (4.5). 15% = 10% + 5% = 67.5. These shortcuts are fast and help you estimate.

Percent change. Change ÷ original × 100.
- A budget rises from $80,000 to $92,000. Change = 12,000. 12,000 ÷ 80,000 = 0.15, a 15% increase.
- Staff drops from 50 to 42. Change = 8. 8 ÷ 50 = 0.16, a 16% decrease.
Always divide by the ORIGINAL (the "from" number). Dividing by the new number is the most common planted wrong answer.

Increases and decreases. To raise a number by 8%, multiply by 1.08. To cut by 8%, multiply by 0.92. A $1,250 rent raised 4% is 1,250 × 1.04 = $1,300. A $60 item with a 25% discount costs 60 × 0.75 = $45.

Finding the original. If a price after a 20% discount is $64, the original is 64 ÷ 0.80 = $80, not $64 + 20% of 64. If a fee after a 5% tax is $42, the fee before tax is 42 ÷ 1.05 = $40.

Successive percents don't add. A 10% cut followed by a 10% increase doesn't return you to the start: 100 × 0.90 = 90; 90 × 1.10 = 99. Two 10% raises are 100 × 1.10 × 1.10 = 121, a 21% total increase.

Sales tax and fees. Tax = price × rate. Total = price × (1 + rate). A $45 purchase at 7% tax: tax = $3.15; total = $48.15. Tax rates differ by state and city, so test problems give you the rate.

Percent of a budget. "The parks department spends 35% of a $2.4 million budget on salaries." 0.35 × 2,400,000 = $840,000. Write big numbers in full or use millions consistently (0.35 × 2.4 million = 0.84 million).

Percentage points versus percent. If an approval rate rises from 40% to 50%, it rose 10 percentage points, which is a 25% increase (10 ÷ 40). Read reports carefully for which one is meant.

Check: does the answer make sense? A 15% raise should give a bigger number; a discount a smaller one; a percent of a whole should be smaller than the whole when the percent is under 100.
""",
  """
Last year a city received 1,600 pothole reports. This year it received 1,240. What is the percent change? Change = 1,240 - 1,600 = -360. Divide by the original: 360 ÷ 1,600 = 0.225. Answer: a 22.5% decrease. A choice of about 29% comes from dividing by 1,240, the new number, which is the classic error.
""",
  [("Percent", "A number out of 100; 18% means 18 per 100, or 0.18."),
   ("Percent change", "The change divided by the original amount, times 100."),
   ("Percentage point", "The simple difference between two percents, such as 40% to 50% (10 points).")],
  "Find a public budget summary for your city, county or state (search 'budget in brief'). Pick two departments and compute what percent of the total each one gets and how much each changed from last year.",
  [("What is 15% of 80?",
    ["12", "8", "16", "5.3"], 0,
    "10% is 8 and 5% is 4; 8 + 4 = 12."),
   ("A department's staff grew from 40 to 46. What is the percent increase?",
    ["15%", "6%", "13%", "46%"], 0,
    "Change 6 ÷ original 40 = 0.15 = 15%."),
   ("After a 20% discount, a uniform costs $48. What was the original price?",
    ["$60", "$57.60", "$38.40", "$68"], 0,
    "48 ÷ 0.80 = 60.")],
  [("A $2,000 grant is cut 10%, then the new amount is raised 10%. What is the final amount?", "2,000 × 0.90 = 1,800; 1,800 × 1.10 = $1,980."),
   ("A $36 permit fee has 6% tax added. What is the total?", "36 × 1.06 = $38.16.")],
  [H.KHAN_PRE, H.OS_PREALG]),

L("Office record keeping: tables, totals and averages",
  "Complete and check tables of office records, compute totals, differences and averages, and answer questions from the data.",
  """
Office record keeping is a named subject on many clerical exams. New York State's entry-level clerical guide lists record keeping, and county exam descriptions explain it as organizing numerical data from several sources and completing tables with totals and percents. The questions give you a set of records, such as daily counts of applications at several offices, and ask you to fill in totals, find differences, or pick the office that meets a condition.

Read the table before the questions. Spend 30 seconds on:
- The title and what each row and column stands for.
- Units: dollars, hundreds, hours, cases.
- Any notes: "figures in thousands," "excludes holidays," "totals include all regions."
Mistakes on these questions are usually reading mistakes, not math mistakes.

Totals and cross-checks. A table with row totals and column totals must agree: the sum of the row totals equals the sum of the column totals (the grand total). When you complete a table, use this as a check. If they don't match, an addition is wrong.

Averages. The mean (average) is the total divided by the number of values. Five offices processed 42, 38, 51, 45 and 44 forms: total 220, mean 220 ÷ 5 = 44.
- Median: the middle value when sorted (38, 42, 44, 45, 51 → 44). With an even count, average the two middle values.
- Mode: the most common value.
- Range: highest minus lowest (51 - 38 = 13).
Averages over different-sized groups need weighting: if Office A averages 20 forms a day over 10 days and Office B averages 30 a day over 5 days, the combined average is (200 + 150) ÷ 15 = 23.3, not (20 + 30) ÷ 2 = 25.

Finding a missing value. If the average of four weeks must be 150 and three weeks were 140, 160 and 145, the fourth must be 4 × 150 - (140 + 160 + 145) = 600 - 445 = 155.

Comparing and filtering. Questions like "Which office had the greatest increase from March to April?" need a quick difference column. Write the differences beside the table rather than holding them in your head. "How many offices processed more than 40 in every month?" needs you to check every value for each office; a single month under 40 rules an office out.

Percents in tables. "What percent of all applications came from the North office?" is North's total ÷ grand total. Use the right total: the question may want a percent of one month, or of the whole year.

Running balances. Ledgers show a starting balance, deposits (add) and withdrawals (subtract) in date order, with a new balance on each line. To check a ledger, recompute each line from the line above. An error on one line carries into every later balance, so find the first wrong line.

Speed with accuracy. On a timed test, record keeping can take a while. Do the totals once, carefully, and write them down; several questions in a set usually use the same totals.

Reading charts. Some tests show the same data as a bar or line graph. Read the axis labels and scale first. A bar that reaches halfway between 200 and 300 on a scale marked in hundreds is about 250.
""",
  """
Weekly permit applications:
| Office | Week 1 | Week 2 | Week 3 | Total |
| North | 34 | 41 | 38 | 113 |
| South | 29 | 33 | 31 | 93 |
| East | 45 | 39 | 42 | 126 |
Column totals: Week 1 = 108, Week 2 = 113, Week 3 = 111; grand total 332. Row totals 113 + 93 + 126 = 332, so the table checks. East's average per week = 126 ÷ 3 = 42. East is 126 ÷ 332, about 38% of all applications.
""",
  [("Mean", "The total of the values divided by how many values there are."),
   ("Median", "The middle value when the values are put in order."),
   ("Grand total", "The total of all values in a table; row totals and column totals must both add up to it.")],
  "Make a small table of your own spending for one week (food, transport, other) by day. Add row totals, column totals and a grand total, and check that both ways agree. Then find the daily average and the median day.",
  [("Four offices processed 18, 22, 25 and 15 cases. What is the mean?",
    ["20", "22", "25", "80"], 0,
    "18 + 22 + 25 + 15 = 80; 80 ÷ 4 = 20."),
   ("In a table, the row totals add to 540 but the column totals add to 530. What does this show?",
    ["At least one addition in the table is wrong", "The table is correct", "The mean is 535", "The median is 540"], 0,
    "Row and column totals must both equal the grand total; a mismatch shows an error."),
   ("What is the median of 7, 3, 9, 4, 6?",
    ["6", "5.8", "9", "4"], 0,
    "In order: 3, 4, 6, 7, 9. The middle value is 6.")],
  [("A ledger starts at $500. Deposits: $120, $75. Withdrawals: $210. What is the ending balance?", "500 + 120 + 75 - 210 = $485."),
   ("The average of five weeks must be 60. Four weeks were 55, 62, 58 and 61. What must the fifth be?", "5 × 60 = 300; 300 - 236 = 64.")],
  [H.NYCS_GUIDE, H.KHAN_ARITH, H.OS_PREALG]),

L("Word problems: time, rates, measurement and schedules",
  "Solve multi-step word problems about time, pay, rates, distance, unit conversions and work schedules.",
  """
Word problems combine skills from the whole unit in a real-looking situation: a payroll, a route, a supply order, a shift schedule. The math is usually simple. The challenge is turning words into steps.

A method for every word problem:
1. Read the question sentence first. What exactly is wanted, and in what units?
2. List the facts you need. Ignore numbers you don't need (tests include extra ones).
3. Plan the steps in words: "find hours per week, then multiply by rate, then add overtime."
4. Compute, writing each step down.
5. Check units and size. Is the answer in hours when hours were asked? Is it reasonable?

Time. There are 60 minutes in an hour, so time doesn't work like decimals: 1 hour 45 minutes is 1.75 hours, not 1.45. To add 2 h 50 min + 1 h 25 min: 3 h 75 min = 4 h 15 min. Elapsed time across noon or midnight: 9:40 a.m. to 3:15 p.m. is 9:40 to 12:00 (2 h 20 min) plus 12:00 to 3:15 (3 h 15 min) = 5 h 35 min. Many public safety jobs use the 24-hour clock: 1500 is 3:00 p.m.; 0730 is 7:30 a.m.; 2245 is 10:45 p.m.

Pay. Gross pay = hours × hourly rate. Overtime under the federal Fair Labor Standards Act is generally paid at 1.5 times the regular rate for hours over 40 in a workweek for covered employees (public agencies have some special rules, such as compensatory time). Test problems tell you the rule to use. Example: 46 hours at $18 per hour with time-and-a-half over 40: 40 × 18 = 720; 6 × 27 = 162; total $882.

Rates. Distance = rate × time. Work done = rate × time. A plow truck covering 18 miles per hour for 2.5 hours covers 45 miles. If one clerk files 40 folders an hour and another files 60, together they file 100 an hour, so 500 folders take 5 hours.

Unit conversions. Use the factors the test gives or these common ones: 12 inches = 1 foot; 3 feet = 1 yard; 5,280 feet = 1 mile; 16 ounces = 1 pound; 2,000 pounds = 1 ton; 4 quarts = 1 gallon; 1,000 meters = 1 kilometer. Multiply when going to a smaller unit (feet to inches), divide when going to a larger one (inches to feet). Keep units written next to the numbers so they "cancel."

Measurement. Perimeter is the distance around (add all sides). Area is length × width for rectangles, in square units. A room 12 feet by 15 feet needs 180 square feet of flooring. If carpet is sold by the square yard (9 square feet), that's 180 ÷ 9 = 20 square yards. Volume of a box is length × width × height, in cubic units.

Schedules and coverage. Shift problems ask how many staff are needed or who is on duty. Draw a quick timeline. If a desk must be covered from 7 a.m. to 11 p.m. (16 hours) with 8-hour shifts, you need 2 shifts a day; to cover 7 days with workers who each work 5 shifts a week, you need 2 × 7 = 14 shifts, so at least 3 workers (2 would only cover 10 shifts).

Multiple steps, one question. Watch for questions that end with a twist: "How much MORE...," "How much is LEFT...," "What is the cost PER person." The last step is often a subtraction or a division that careless readers skip.
""",
  """
A road crew starts at 0645 and works until 1530 with a 30-minute unpaid lunch. Each worker earns $21 an hour. What does one worker earn for the day? Time: 0645 to 1530 is 8 h 45 min. Minus lunch: 8 h 15 min = 8.25 hours. Pay: 8.25 × 21 = $173.25.
""",
  [("Elapsed time", "The amount of time between a start time and an end time."),
   ("Rate", "An amount per unit of time or per item, such as miles per hour or forms per hour."),
   ("24-hour clock", "A way of writing time from 0000 to 2359; 1500 is 3:00 p.m.")],
  "Plan next week's schedule for an imaginary front desk open 8 a.m. to 6 p.m., Monday to Saturday, with 5-hour shifts. Work out how many shifts you need and the smallest number of workers if each works at most 4 shifts.",
  [("How long is it from 10:50 a.m. to 2:20 p.m.?",
    ["3 hours 30 minutes", "4 hours 30 minutes", "3 hours 70 minutes", "3 hours 10 minutes"], 0,
    "10:50 to 12:00 is 1 h 10 min; 12:00 to 2:20 is 2 h 20 min; total 3 h 30 min."),
   ("A worker earns $20 an hour with time-and-a-half over 40 hours. What is the pay for 44 hours?",
    ["$920", "$880", "$1,320", "$960"], 0,
    "40 × 20 = 800; 4 × 30 = 120; total $920."),
   ("How many square feet are in a room 14 feet by 11 feet?",
    ["154", "50", "25", "308"], 0,
    "Area = 14 × 11 = 154 square feet.")],
  [("Convert 2,100 seconds to minutes.", "2,100 ÷ 60 = 35 minutes."),
   ("Two clerks file 45 and 55 folders an hour. How long to file 700 folders together?", "100 folders an hour; 700 ÷ 100 = 7 hours.")],
  [H.KHAN_PRE, H.OS_PREALG, ["U.S. Department of Labor: overtime pay (Fair Labor Standards Act)", "https://www.dol.gov/agencies/whd/overtime"]]),

]}
