import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('wk_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L

UNIT = {
"title": "Graphic Literacy",
"summary": "Reading tables, bar, line and pie graphs, flowcharts, diagrams, floor plans and maps; comparing graphics; spotting trends; and making decisions from complex workplace graphics, from level 3 to level 7.",
"lessons": [

L("Reading tables and simple graphs (levels 3 and 4)",
  "Find a value in a table or simple graph, read headings, labels and units, and compare two values.",
  """
What the Graphic Literacy test does. Graphic Literacy (38 questions, 55 minutes) shows workplace graphics: tables, charts, graphs, diagrams, floor plans, maps, forms and dashboards. You find information, compare it, notice trends, and use it to make decisions. At level 3 the graphic is simple and the question asks for one value. At level 7 there may be several detailed graphics, and you must combine them to reach a conclusion.

Read the graphic before the question.
1. Title: what is this about?
2. Labels and headings: what does each row, column or axis mean?
3. Units: dollars? thousands of dollars? hours? percent?
4. Key or legend: what do colors, symbols or line styles stand for?
5. Notes and footnotes: they often change how the numbers should be read.

Tables. Find the row and column that match the question and read where they meet. Run a finger (or the cursor) along the row so you do not slip to the next line.

| Shift | Mon | Tue | Wed | Thu | Fri |
| Day | 42 | 45 | 39 | 48 | 51 |
| Evening | 33 | 30 | 36 | 34 | 40 |
| Night | 18 | 20 | 17 | 22 | 25 |

How many orders did the evening shift fill on Wednesday? Find the Evening row and the Wed column: 36.

Simple bar graphs. The height (or length) of each bar shows a value. Read across from the top of the bar to the scale. If the bar falls between grid lines, estimate.

%chart bar
title: Customer calls by day
y: Calls
Mon: 120
Tue: 95
Wed: 110
Thu: 140
Fri: 160

On which day were there the fewest calls? Tuesday, the shortest bar (95).

Level 4. Level 4 questions may ask you to compare two values, find the highest or lowest, or find a value in a slightly busier graphic, such as a table with more rows or a graph with two kinds of bars.
""",
  """
Using the shift table: which shift filled the most orders on Friday? Day (51). How many more orders did the day shift fill than the night shift on Thursday? 48 − 22 = 26.
""",
  [("Axis", "A reference line on a graph, with a scale and a label."),
   ("Legend (key)", "The guide that explains colors, symbols or line styles in a graphic."),
   ("Units", "What the numbers measure, often stated in the title or axis label, such as thousands of dollars.")],
  "Find a table or chart at work, school or online (a bus schedule, a nutrition label, a weather chart). Write three questions about it and answer them.",
  [("In the shift table, how many orders did the night shift fill on Tuesday?",
    ["30", "20", "45", "18"], 1, "Night row, Tue column: 20."),
   ("In the customer calls chart, how many calls came in on Thursday?",
    ["160", "140", "120", "110"], 1, "The Thursday bar reaches 140."),
   ("What should you read FIRST to understand any graphic?",
    ["The smallest number", "The title, labels and units", "The last row", "The answer choices"], 1,
    "The title, labels and units tell you what the numbers mean. Reading them first prevents most errors.")],
  """
Why units trip people up. A sales table labeled "in thousands" with a value of 48 means $48,000. On the test, an answer choice will often be the number without the units applied. Always check headings and footnotes for "thousands," "percent," or "per 100."

Scanning vs reading. Tables are for looking things up, not reading top to bottom. Expert readers go straight to the right row and column. Practice with real tables (bus schedules, sports statistics, price lists) builds this skill quickly.

Accessible graphics. Good workplace graphics label values directly, avoid color-only keys and use clear titles. When you create graphics at work, these habits make them easier for everyone to read, including colleagues with color vision differences.
""",
  [("A table's title says \"Revenue (in thousands of dollars).\" A cell shows 7.5. What is the revenue?", "$7,500."),
   ("In the shift table, which day had the most evening orders?", "Friday, with 40."),
   ("What is the total number of orders filled by all shifts on Monday in the shift table?", "42 + 33 + 18 = 93.")],
  [_h.CENSUS_VIZ, _h.ACT_TESTS]),

L("Bar graphs, line graphs and pie charts (levels 4 and 5)",
  "Read and compare values in grouped bar graphs, line graphs and pie charts, and use a legend to tell data series apart.",
  """
Grouped bar graphs show two or more series side by side. Use the legend to tell them apart.

%chart bar
title: Units produced by line, first quarter
y: Units
series: Line A, Line B
Jan: 400, 350
Feb: 420, 390
Mar: 380, 450

In March, Line B (450) produced 70 more units than Line A (380). In January, Line A produced more.

Line graphs show change over time. The steeper the line, the faster the change. A line going up from left to right shows an increase.

%chart line
title: Average wait time at the service desk
y: Minutes
8 am: 4
10 am: 9
12 pm: 15
2 pm: 11
4 pm: 7

The wait rose from 8 am to a peak at 12 pm (15 minutes), then fell. The biggest jump was between 10 am and 12 pm (6 minutes).

Pie charts show parts of a whole. All slices add up to 100% (or the total). To turn a slice into an amount, multiply its percent by the total.

%chart pie
title: Monthly budget for a small shop (percent of $20,000)
y: %
Payroll: 45
Rent: 20
Inventory: 25
Utilities: 6
Other: 4

Inventory is 25% of $20,000 = $5,000. Payroll and rent together are 65%.

Level 5 questions combine a reading with a calculation (a difference, a total, a percent) or ask you to compare across series and time.
""",
  """
From the wait-time graph: a manager wants to add a second clerk during the two-hour period when the wait is longest. The wait peaks at 12 pm (15 minutes), with 9 at 10 am and 11 at 2 pm, so the best window is around 11 am to 1 pm.
""",
  [("Series", "One set of related data in a graph, shown in one color or line style."),
   ("Trend", "The general direction of data over time: rising, falling or steady."),
   ("Pie chart", "A circle divided into slices that show parts of a whole.")],
  "Track something for five days (hours of sleep, money spent, emails received). Draw a bar graph and a line graph of the same data. Which shows the change over time more clearly?",
  [("In the units-produced graph, which month did Line A produce the most?",
    ["January", "February", "March", "Line A was the same every month"], 1, "Line A: 400, 420, 380. February is highest."),
   ("In the wait-time graph, how much did the wait change from 12 pm to 4 pm?",
    ["It fell 8 minutes", "It rose 8 minutes", "It fell 4 minutes", "It fell 11 minutes"], 0, "From 15 to 7 minutes: a drop of 8 minutes."),
   ("In the budget pie chart, how many dollars go to utilities?",
    ["$600", "$1,200", "$6,000", "$120"], 1, "6% of $20,000 = 0.06 × $20,000 = $1,200.")],
  """
Choosing the right chart. Bar graphs compare categories; line graphs show change over a continuous span such as time; pie charts show parts of one whole, and work best with a few slices. Data visualization guides, such as the U.S. Census Bureau's, recommend bars over pies whenever precise comparisons matter, because people judge lengths more accurately than angles.

Misleading scales. A bar graph whose vertical axis starts at 300 instead of 0 makes small differences look huge. Check where the scale starts before judging "a big jump." Level 6 and 7 questions sometimes test whether a conclusion is supported or exaggerated.

Reading between gridlines. If a point sits halfway between 10 and 15, read it as about 12.5. Answer choices are usually far enough apart that a careful estimate is enough.
""",
  [("In the grouped bar graph, what was Line B's total for the quarter?", "350 + 390 + 450 = 1,190 units."),
   ("By how many minutes did the wait time increase from 8 am to 10 am?", "9 − 4 = 5 minutes."),
   ("In the budget pie chart, what is the combined dollar amount for payroll and inventory?", "45% + 25% = 70% of $20,000 = $14,000.")],
  [_h.CENSUS_VIZ, _h.KHAN_STATS, _h.OS_STATS]),

L("Diagrams, flowcharts, floor plans and maps (levels 4 and 5)",
  "Follow a flowchart, read a labeled diagram, measure with a scale on a floor plan or map, and use a form.",
  """
Flowcharts show the steps of a process and the decisions along the way. Start at the start symbol and follow the arrows. A diamond is a yes/no decision; take the branch that matches the situation.

Returns flowchart, written as steps:
1. Customer brings an item to the desk.
2. Is there a receipt? If no, offer store credit only. If yes, go to step 3.
3. Was the item bought within 30 days? If no, offer store credit only. If yes, go to step 4.
4. Is the item unopened? If yes, give a full refund. If no, give a refund minus a 15% restocking fee.

A customer has a receipt, bought the item 12 days ago, and has opened it. Follow the steps: receipt yes, within 30 days yes, unopened no: refund minus 15%.

Labeled diagrams show the parts of equipment or a layout. Match labels to parts, and read callouts and notes.

Floor plans and maps use a scale. If 1 inch = 8 feet, a wall drawn 2.5 inches long is 2.5 × 8 = 20 feet. Maps may use a scale bar ("1 cm = 5 km") and a north arrow. Distances along roads are the sum of each segment.

Forms and schedules. Work orders, time sheets and shipping labels are graphics too. Find the field that answers the question, and check dates and units.

| Route | Leaves depot | Stop 1 | Stop 2 | Returns |
| 12 | 7:15 am | 8:05 am | 9:40 am | 11:00 am |
| 14 | 7:45 am | 8:30 am | 10:10 am | 12:05 pm |
| 17 | 8:30 am | 9:20 am | 11:15 am | 1:30 pm |

Which route is out the longest? Route 12: 3 h 45 min; Route 14: 4 h 20 min; Route 17: 5 h. Route 17.
""",
  """
A floor plan uses the scale 1/4 inch = 1 foot. A storage room measures 3 inches by 2 1/2 inches on the plan. Real size: 3 ÷ 1/4 = 12 feet by 2.5 ÷ 1/4 = 10 feet. Area: 120 square feet.
""",
  [("Flowchart", "A diagram of the steps and decisions in a process, connected by arrows."),
   ("Scale", "The ratio between a drawing's size and the real size, such as 1 inch = 8 feet."),
   ("Callout", "A label with a line pointing to a specific part of a diagram.")],
  "Draw a flowchart for a task you do often (opening a store, starting a car, checking in a patient). Include at least one decision diamond.",
  [("In the returns flowchart, what does a customer with no receipt receive?",
    ["A full refund", "A refund minus 15%", "Store credit only", "Nothing"], 2, "Step 2: no receipt means store credit only."),
   ("On a map, 1 inch = 12 miles. Two towns are 3.5 inches apart. How far apart are they?",
    ["15.5 miles", "36 miles", "42 miles", "48 miles"], 2, "3.5 × 12 = 42 miles."),
   ("In the route table, when does Route 14 reach Stop 2?",
    ["8:30 am", "10:10 am", "9:40 am", "12:05 pm"], 1, "Route 14 row, Stop 2 column: 10:10 am.")],
  """
Standard flowchart symbols. Ovals mark start and end, rectangles are actions, diamonds are decisions, and parallelograms are inputs or outputs. Process documents in manufacturing and health care often follow these conventions, which is why WorkKeys uses them.

Architectural scales. Floor plans in the U.S. often use 1/4 inch = 1 foot (written 1/4" = 1'-0"). Engineering drawings may use 1 inch = 10 feet or metric ratios such as 1:100. A ratio scale of 1:100 means 1 cm on the plan is 100 cm (1 m) in reality.

Reading a form under time pressure. Forms put the same information in the same place every time. Learn the layout of forms you will use on the job, and on the test, scan the field labels before reading values.
""",
  [("Using the returns flowchart, what does a customer with a receipt, an unopened item and a 45-day-old purchase receive?", "Store credit only, because the purchase is not within 30 days."),
   ("A plan's scale is 1:50. A wall measures 8 cm on the plan. How long is the real wall?", "8 × 50 = 400 cm = 4 meters."),
   ("In the route table, how long is Route 12 between leaving the depot and Stop 1?", "7:15 am to 8:05 am = 50 minutes.")],
  [_h.CENSUS_VIZ, _h.OSHA]),

L("Comparing graphics and spotting trends (levels 5 and 6)",
  "Compare information across two graphics, identify trends and rates of change, and judge whether a statement is supported by the data.",
  """
Two graphics at once. Level 5 and 6 questions often give a table and a graph, or two graphs, and ask you to connect them. First figure out what each graphic shows and how they link (the same months? the same products?). Then find the piece you need in each.

%chart line
title: Defects per 1,000 parts, by machine
y: Defects
series: Machine 1, Machine 2
Week 1: 12, 8
Week 2: 10, 9
Week 3: 9, 11
Week 4: 7, 14

| Machine | Parts made per week |
| Machine 1 | 5,000 |
| Machine 2 | 8,000 |

Trend: Machine 1's defect rate is falling (12 to 7); Machine 2's is rising (8 to 14). In week 4, Machine 2 made 8,000 parts at 14 per 1,000, about 14 × 8 = 112 defective parts; Machine 1 made 5,000 at 7 per 1,000 = 35.

Rate of change. The steepest part of a line shows the fastest change. Compare the size of changes, not just their direction.

Supported or not? A statement is supported only if the graphic shows it. "Machine 2 is broken" is not shown; "Machine 2's defect rate rose every week" is. Watch for statements that go too far, mix up per-unit rates with totals, or use data from the wrong row.

Percent vs count. A larger percent of a smaller group can be fewer people than a smaller percent of a larger group. Always ask: percent of what?
""",
  """
Two stores: Store A had 2,000 customers and a 5% complaint rate; Store B had 6,000 customers and a 3% complaint rate. Store A's rate is higher, but Store B had more complaints: A = 100, B = 180.
""",
  [("Rate of change", "How fast a value changes, shown by the steepness of a line."),
   ("Supported conclusion", "A statement the data actually shows, without going beyond it."),
   ("Rate vs total", "A rate (per 1,000, percent) describes frequency; a total counts the actual number.")],
  "Find a news article with a chart. Write one conclusion the chart supports and one claim in the article that goes beyond what the chart shows.",
  [("In the defects graph, in which week were the two machines' defect rates closest?",
    ["Week 1", "Week 2", "Week 3", "Week 4"], 1, "Week 2: 10 and 9, a difference of 1. Week 3 differs by 2."),
   ("Which statement is supported by the defects graph?",
    ["Machine 2 needs to be replaced", "Machine 1's defect rate fell every week", "Machine 2 made more parts in week 4 than in week 1", "Both machines improved"], 1,
    "Machine 1 went 12, 10, 9, 7, falling every week. The others go beyond the data or contradict it."),
   ("Using both graphics, about how many defective parts did Machine 1 make in week 1?",
    ["12", "60", "96", "120"], 1, "12 per 1,000 × 5,000 parts = 12 × 5 = 60.")],
  """
Correlation is not cause. If sales rose when a new ad ran, the ad may have helped, or the season may have. A graph can show that two things move together; it cannot by itself show why. Level 6 and 7 questions reward answers that stay within the data.

Normalizing. Comparing raw totals across groups of different sizes misleads. Rates (per 1,000, percent, per hour) put groups on equal footing. Choose rates to compare how often something happens, and totals to plan how much of something you need.

Dashboards. Many workplaces display several charts on one screen. Read each panel's title and time frame; panels may cover different periods, and combining them carelessly causes errors.
""",
  [("In week 4, how many more defective parts did Machine 2 make than Machine 1?", "Machine 2: 14 × 8 = 112. Machine 1: 7 × 5 = 35. Difference: 77."),
   ("Is this statement supported: \"Machine 2's defect rate doubled from week 1 to week 4\"? Explain.", "No. It went from 8 to 14, an increase of 75%, not 100%."),
   ("A plant with 400 workers had 10 injuries; a plant with 1,200 workers had 18. Which plant has the higher injury rate?", "400-worker plant: 10/400 = 2.5%. 1,200-worker plant: 18/1,200 = 1.5%. The smaller plant has the higher rate.")],
  [_h.CENSUS_VIZ, _h.OS_STATS, _h.KHAN_STATS]),

L("Level 6 and 7: decisions from complex graphics",
  "Combine several detailed graphics, apply conditions from a note or policy, and choose the best decision supported by the data.",
  """
What makes levels 6 and 7 hard. The graphics are dense (many rows, several series, footnotes), you may need two or three graphics at once, and the question asks for a decision: which supplier, which schedule, which machine, which location. You may need to calculate, apply a rule from a note, and rule out choices that fit only part of the data.

A routine for decision questions.
1. Read the question and note the decision and its conditions (cheapest that arrives by Friday; highest rated with at least 50 reviews).
2. Scan every graphic's title, units and notes.
3. Eliminate options that fail any condition.
4. Compare the remaining options on the goal.
5. Double-check the winner against every condition.

Worked example.

| Supplier | Price per case | Delivery days | On-time rate | Minimum order |
| North Co. | $41.50 | 2 | 98% | 20 cases |
| Bay Supply | $38.90 | 5 | 91% | 50 cases |
| Delta Parts | $39.75 | 3 | 96% | 10 cases |
| Summit | $37.20 | 7 | 88% | 100 cases |

Note: Orders must arrive within 4 days, and the supplier's on-time rate must be at least 95%.

You need 30 cases. Which supplier should you choose? Eliminate Bay (5 days, 91%) and Summit (7 days, 88%, and a 100-case minimum). North Co. and Delta both qualify. Delta is cheaper ($39.75 vs $41.50). Cost: 30 × $39.75 = $1,192.50.

Level 7 twist: if the order were 8 cases, Delta's 10-case minimum would rule it out, and North Co.'s 20-case minimum would too. A level 7 question might then ask what the best option is, and the answer may be "order 10 from Delta" if buying extra is allowed, which depends on the note. Read the conditions word for word.
""",
  """
Using the supplier table, if the on-time rule were dropped but delivery still had to be within 4 days, the qualifying suppliers would still be North Co. and Delta, because Bay and Summit fail the delivery rule. Delta is still the choice.
""",
  [("Condition", "A requirement the answer must meet, often stated in a note."),
   ("Eliminate", "Rule out options that fail any condition before comparing the rest."),
   ("Dashboard", "A display that combines several charts and numbers about one operation.")],
  "Compare three options for a real purchase using a table you make: price, delivery or wait time, ratings and one condition that matters to you. Use the elimination routine to decide.",
  [("Using the supplier table and note, which supplier is cheapest per case among those that qualify?",
    ["Summit", "Bay Supply", "Delta Parts", "North Co."], 2, "Only North Co. and Delta meet both conditions. Delta's $39.75 is less than North's $41.50."),
   ("Why is Bay Supply ruled out?",
    ["Its price is too high", "Its delivery takes 5 days and its on-time rate is 91%", "Its minimum order is too small", "It has the fastest delivery"], 1,
    "Bay fails both conditions: delivery over 4 days and an on-time rate below 95%."),
   ("If you need 60 cases and the note's conditions still apply, what is the total from the best supplier?",
    ["$2,385.00", "$2,490.00", "$2,334.00", "$2,232.00"], 0, "Delta still qualifies and is cheapest: 60 × $39.75 = $2,385.00.")],
  """
Satisficing and optimizing. In decision research, "satisficing" means picking the first option that meets every condition, and "optimizing" means picking the best among those that do. WorkKeys decision questions usually want both: eliminate by conditions, then optimize on the stated goal.

Footnotes carry the hardest information. Test writers put key conditions in notes below a graphic ("prices exclude a $25 handling fee for orders under 20 cases"). Read every note before choosing.

Building real-world skill. Ask your supervisor or teacher for a real report or dashboard and practice asking: what decision could this support? What would I need to know that it does not show?
""",
  [("Add a condition that the supplier must offer delivery in 2 days or less. Who qualifies, and what do 30 cases cost?", "Only North Co. (2 days, 98%). 30 × $41.50 = $1,245.00."),
   ("What is the difference in cost for 40 cases between North Co. and Delta?", "40 × ($41.50 − $39.75) = 40 × $1.75 = $70.00."),
   ("Name the five steps of the decision routine.", "Read the decision and conditions; scan titles, units and notes; eliminate options that fail a condition; compare the rest on the goal; double-check the winner.")],
  [_h.CENSUS_VIZ, _h.OS_STATS]),

]}
