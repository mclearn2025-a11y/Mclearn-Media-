import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('wk_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L

UNIT = {
"title": "Applied Math II: Levels 5 to 7",
"summary": "Multi-step problems and best-value decisions, percent change and markups, perimeter, area and volume, rates and metric conversions, finding errors and unknowns, and the complex problems of level 7.",
"lessons": [

L("Multi-step problems and best-deal decisions (level 5)",
  "Solve problems of three or more steps, sort out extra information, and compare options to find the best deal.",
  """
What level 5 looks like. Level 5 problems are longer and more realistic. Information may be out of order, some numbers are not needed, and you usually need three or more steps. Typical tasks: compare two price plans, find a total cost with several parts, calculate with mixed units, find the best deal using unit prices, or work with percents and fractions in the same problem.

Comparing options. To decide which option is better, put both on the same footing, usually cost per unit or total cost for the same job.

Example: Supplier A sells a 50-pound bag of fertilizer for $32.50. Supplier B sells a 40-pound bag for $27.20. Unit prices: A = $32.50 ÷ 50 = $0.65 per lb; B = $27.20 ÷ 40 = $0.68 per lb. A is cheaper per pound.

Plans with a fixed fee plus a rate. A rental costs $45 per day plus $0.20 per mile. A second company charges $65 per day with unlimited miles. For a one-day, 150-mile trip: first = $45 + 150 × $0.20 = $75; second = $65. The second is cheaper. For 50 miles: first = $55, so the first is cheaper. The best deal depends on the details, which is exactly what level 5 tests.

Orders with whole units. If a job needs 23 gallons and paint comes in 5-gallon buckets at $129 or single gallons at $32, compare: 4 buckets (20 gal) + 3 gallons = 4 × $129 + 3 × $32 = $516 + $96 = $612; or 5 buckets (25 gal) = $645. The first plan is cheaper.

Keep a table. When a problem has several options, write a small table: option, quantity, cost, total. It keeps the steps visible and makes the comparison obvious.
""",
  """
A café needs 120 cups. Store X sells sleeves of 25 cups for $3.40. Store Y sells sleeves of 40 cups for $5.60. Sleeves needed: X: 120 ÷ 25 = 4.8, so 5 sleeves = $17.00. Y: 120 ÷ 40 = 3 sleeves = $16.80. Store Y costs less for this order even though its price per cup is a little higher ($0.14 against $0.136), because X forces you to buy 5 cups you do not need. The best deal depends on the order, not just the unit price.
""",
  [("Unit price", "The cost of one unit (one pound, one item, one gallon), found by dividing price by quantity."),
   ("Fixed cost", "A charge that stays the same regardless of how much you use."),
   ("Variable cost", "A charge that grows with use, such as a cost per mile.")],
  "Compare two real cell phone or internet plans for your own use. Calculate the monthly cost of each for your actual usage, and decide which is the better deal.",
  [("Brand A: 12 batteries for $9.00. Brand B: 20 batteries for $14.00. Which is cheaper per battery?",
    ["Brand A at $0.75 each", "Brand B at $0.70 each", "They cost the same", "Brand B at $0.75 each"], 1,
    "A: $9.00 ÷ 12 = $0.75. B: $14.00 ÷ 20 = $0.70. Brand B is cheaper."),
   ("A plumber charges a $60 service fee plus $85 per hour. What does a 2.5-hour job cost?",
    ["$212.50", "$272.50", "$145.00", "$362.50"], 1, "2.5 × $85 = $212.50, plus $60 = $272.50."),
   ("A job needs 17 boxes of tile. Tile costs $42 per box, or $380 for a pallet of 10 boxes. What is the lowest cost?",
    ["$714", "$674", "$760", "$680"], 1, "1 pallet (10 boxes) + 7 single boxes = $380 + 7 × $42 = $380 + $294 = $674. Two pallets would cost $760.")],
  """
The break-even point. For "fixed fee plus rate" plans, the break-even point is where the two plans cost the same. With $45 + $0.20 per mile against $65 flat, solve 45 + 0.20m = 65, so m = 100 miles. Under 100 miles, the first plan wins; over 100, the second wins. Thinking about break-even points turns a guess into a rule a manager can use.

Hidden costs. Real comparisons include delivery fees, minimum orders, waste and storage. WorkKeys questions tell you which costs to include, so read for every fee mentioned.

Rounding up for whole units. Whenever goods come in whole packages, a fractional answer means buying another package. The leftover is part of the cost of the plan.
""",
  [("A 64-oz jug costs $5.12 and a 96-oz jug costs $7.20. Which is the better buy per ounce?", "64-oz: $5.12 ÷ 64 = $0.08 per oz. 96-oz: $7.20 ÷ 96 = $0.075 per oz. The 96-oz jug is the better buy."),
   ("Plan A: $30 per month plus $0.05 per text. Plan B: $40 per month unlimited. At how many texts do they cost the same?", "30 + 0.05t = 40, so t = 200 texts."),
   ("A job needs 37 feet of pipe. Pipe comes in 10-foot lengths at $14.50 each. What is the cost?", "37 ÷ 10 = 3.7, so 4 lengths: 4 × $14.50 = $58.00.")],
  [_h.KHAN_PRE, _h.OS_PREALG]),

L("Percent change, markups, discounts and interest (levels 5 and 6)",
  "Calculate percent increase and decrease, successive discounts, markups and simple interest, and find an original amount from a percent.",
  """
Percent change. Percent change = (new − old) ÷ old × 100. Always divide by the ORIGINAL amount.
- Price rose from $40 to $46: change $6; $6 ÷ $40 = 0.15 = 15% increase.
- Staff dropped from 80 to 68: change −12; 12 ÷ 80 = 0.15 = 15% decrease.

Markup and margin. Stores often price items by marking up their cost. A 40% markup on a $25 cost: $25 × 1.40 = $35. The profit is $10.

Successive discounts (level 6). A 20% discount followed by an extra 10% is NOT 30% off. Price $100: after 20% off, $80; after 10% more, $80 × 0.90 = $72. The total discount is 28%. Multiply the multipliers: 0.80 × 0.90 = 0.72.

Sales tax. Tax is added to the price after discounts. A $72 item with 7% tax costs $72 × 1.07 = $77.04.

Working backward (level 6). If a price after a 25% discount is $45, the original was $45 ÷ 0.75 = $60. Do not add 25% of $45 (that gives $56.25, a common wrong answer).

Simple interest. Interest = principal × rate × time (in years). $2,000 at 4.5% per year for 3 years earns $2,000 × 0.045 × 3 = $270.

Percent of a percent. If 60% of applicants pass a test and 25% of those are hired, then 0.60 × 0.25 = 0.15 = 15% of all applicants are hired.
""",
  """
A store buys jackets for $48, marks them up 50%, then runs a 30%-off sale. Price after markup: $48 × 1.5 = $72. Sale price: $72 × 0.70 = $50.40. The store still makes $2.40 per jacket, a 5% profit on cost ($2.40 ÷ $48 = 0.05).
""",
  [("Percent change", "(New − old) ÷ old, written as a percent."),
   ("Markup", "An amount added to cost to set a selling price, often stated as a percent of cost."),
   ("Simple interest", "Interest = principal × rate × time.")],
  "Find a product whose price changed (gas, groceries, a subscription). Calculate the percent change and explain whether it is an increase or decrease.",
  [("Monthly orders rose from 250 to 290. What is the percent increase?",
    ["14%", "16%", "40%", "13.8%"], 1, "Change = 40. 40 ÷ 250 = 0.16 = 16%."),
   ("A $200 tool is discounted 25%, then another 10% at the register. What is the final price?",
    ["$130", "$135", "$140", "$150"], 1, "$200 × 0.75 = $150; $150 × 0.90 = $135. Total discount 32.5%, not 35%."),
   ("After a 20% raise, an employee earns $21.60 per hour. What was the old wage?",
    ["$17.28", "$18.00", "$17.60", "$18.60"], 1, "$21.60 ÷ 1.20 = $18.00. Check: $18.00 × 1.2 = $21.60.")],
  """
Why "divide by the original" matters. A price that falls 50% and then rises 50% ends below where it started: $100 → $50 → $75. The rise is 50% of a smaller base. Business news, budgets and wage negotiations all hinge on which base a percent uses.

Percentage points vs percent. If a defect rate goes from 4% to 6%, it rose 2 percentage points, but that is a 50% increase in the rate (2 ÷ 4). Graphic Literacy and Workplace Documents questions sometimes test this distinction.

Compound interest. Simple interest pays only on the principal. Compound interest pays on interest too: $1,000 at 5% compounded yearly for 2 years is $1,000 × 1.05 × 1.05 = $1,102.50, versus $1,100 simple. WorkKeys level 7 can include compound growth in a few steps; the formula is not needed if you multiply year by year.
""",
  [("A shop's rent went from $1,800 to $1,980. What is the percent increase?", "Change $180; $180 ÷ $1,800 = 0.10 = 10%."),
   ("An item costs $30 to make and sells for $45. What is the markup on cost as a percent?", "$15 ÷ $30 = 0.5 = 50%."),
   ("What is the simple interest on $5,000 at 6% for 18 months?", "18 months = 1.5 years. $5,000 × 0.06 × 1.5 = $450.")],
  [_h.KHAN_PRE, _h.OS_PREALG, ["Consumer Financial Protection Bureau: understanding interest", "https://www.consumerfinance.gov/"]]),

L("Perimeter, area and volume (levels 5 and 6)",
  "Find perimeter, area and volume of rectangles, triangles, circles, cylinders and composite shapes, and use them in job tasks.",
  """
Perimeter is the distance around a shape (fencing, trim, baseboard). Area is the space a flat shape covers, in square units (flooring, paint, sod). Volume is the space inside a solid, in cubic units (concrete, water, storage).

Formulas (these appear on the formula sheet):
- Rectangle: perimeter = 2l + 2w; area = l × w.
- Triangle: area = 1/2 × base × height.
- Circle: circumference = π × diameter (or 2πr); area = π × r². Use π ≈ 3.14.
- Rectangular box: volume = l × w × h.
- Cylinder: volume = π × r² × h.

Composite shapes. Split an L-shaped room into two rectangles, find each area, and add. For a room with a cutout, subtract the cutout.

Square and cubic unit conversions (level 6). Because area has two dimensions, 1 square yard = 3 ft × 3 ft = 9 square feet. Because volume has three, 1 cubic yard = 3 × 3 × 3 = 27 cubic feet. Concrete is sold by the cubic yard, so a slab measured in feet must be converted by dividing cubic feet by 27.

Example: a slab 12 ft by 10 ft by 4 inches thick. Convert 4 in to feet: 4 ÷ 12 = 1/3 ft. Volume = 12 × 10 × 1/3 = 40 cubic feet. In cubic yards: 40 ÷ 27 ≈ 1.48, so order 1.5 cubic yards (or more for waste).

Circles in the workplace. A round tank with a diameter of 6 feet has radius 3 ft and floor area π × 3² ≈ 28.26 square feet. If water stands 4 feet deep, volume ≈ 28.26 × 4 = 113.04 cubic feet. One cubic foot holds about 7.48 gallons, so about 845.5 gallons.
""",
  """
A room is 14 ft by 12 ft with a 3 ft by 4 ft closet cut out of one corner (not carpeted). Carpet area = 14 × 12 − 3 × 4 = 168 − 12 = 156 square feet. At $2.75 per square foot, carpet costs 156 × $2.75 = $429.
""",
  [("Perimeter", "The distance around a two-dimensional shape."),
   ("Area", "The amount of surface a flat shape covers, in square units."),
   ("Volume", "The amount of space inside a solid, in cubic units.")],
  "Measure a room where you live. Find its perimeter (for baseboard) and area (for flooring), and look up a real price per square foot to estimate a flooring cost.",
  [("A fence will go around a rectangular yard 40 ft by 25 ft. How many feet of fence are needed?",
    ["65 ft", "130 ft", "1,000 ft", "100 ft"], 1, "Perimeter = 2 × 40 + 2 × 25 = 80 + 50 = 130 ft."),
   ("How many square feet are in 5 square yards?",
    ["15", "45", "135", "25"], 1, "1 square yard = 9 square feet, so 5 × 9 = 45 square feet."),
   ("A box is 2 ft long, 1.5 ft wide and 1 ft tall. What is its volume?",
    ["4.5 cubic ft", "3 cubic ft", "3.5 cubic ft", "6 cubic ft"], 1, "V = 2 × 1.5 × 1 = 3 cubic feet.")],
  """
Why the square-unit trap is so common. People convert 1 yard = 3 feet and assume 1 square yard = 3 square feet. Drawing a 1-yard square divided into 3-by-3 one-foot squares shows 9 squares. The same reasoning gives 1 square foot = 144 square inches and 1 cubic foot = 1,728 cubic inches.

Waste factors. Trades add extra for waste and cuts: often 5 to 10% for flooring, more for tile laid diagonally. If a problem says "add 10% for waste," multiply the area by 1.10 before ordering.

Coverage rates. Paint is sold by coverage: one gallon might cover about 350 to 400 square feet per coat. A 12 ft by 14 ft room with 8 ft walls has wall area 2 × (12 + 14) × 8 = 416 sq ft. Two coats need 832 sq ft of coverage, about 2.4 gallons at 350 sq ft per gallon, so buy 3 gallons.
""",
  [("Find the area of a triangle with a base of 10 ft and a height of 7 ft.", "1/2 × 10 × 7 = 35 square feet."),
   ("A circular table has a diameter of 4 ft. Find its area using π ≈ 3.14.", "r = 2 ft; area = 3.14 × 2² = 12.56 square feet."),
   ("A trench is 30 ft long, 2 ft wide and 3 ft deep. How many cubic yards of soil come out?", "V = 30 × 2 × 3 = 180 cubic feet; 180 ÷ 27 = 6.67 cubic yards (about 6 2/3).")],
  [_h.KHAN_GEO, _h.OS_PREALG, _h.NIST_UNITS]),

L("Rates, proportions and metric conversions (level 6)",
  "Set up proportions, work with rates such as speed and flow, and convert between metric and customary units.",
  """
Proportions. A proportion says two ratios are equal. If 3 cans of sealant cover 450 square feet, how many cans cover 1,200 square feet? 3/450 = x/1,200, so x = 3 × 1,200 ÷ 450 = 8 cans. Or use the unit rate: 450 ÷ 3 = 150 sq ft per can; 1,200 ÷ 150 = 8 cans.

Distance, rate and time. Distance = rate × time. A truck at 55 mph for 3.5 hours covers 192.5 miles. Time = distance ÷ rate: 240 miles at 60 mph takes 4 hours.

Flow and production rates. A pump moves 30 gallons per minute. A 4,500-gallon tank fills in 4,500 ÷ 30 = 150 minutes = 2.5 hours. Two machines making 40 and 60 parts per hour together make 100 per hour.

The metric system. Metric units use powers of ten: kilo = 1,000; centi = 1/100; milli = 1/1,000. So 1 kilometer = 1,000 meters, 1 meter = 100 centimeters = 1,000 millimeters, 1 liter = 1,000 milliliters, 1 kilogram = 1,000 grams. Within metric, move the decimal point: 2.5 kg = 2,500 g.

Metric to customary (the formula sheet lists these; common ones):
- 1 inch = 2.54 centimeters
- 1 kilogram ≈ 2.2 pounds
- 1 liter ≈ 1.06 quarts
- 1 mile ≈ 1.61 kilometers

Converting with unit fractions. Multiply by a fraction equal to 1 with the units arranged to cancel. 30 cm to inches: 30 cm × (1 in / 2.54 cm) ≈ 11.81 in.

Temperature. °F = (9/5 × °C) + 32 and °C = 5/9 × (°F − 32). 25°C = 9/5 × 25 + 32 = 45 + 32 = 77°F.
""",
  """
A nurse must give 15 mg of a medicine for every 10 kg of body weight. A patient weighs 154 lb. Convert: 154 ÷ 2.2 = 70 kg. Dose: 70 ÷ 10 × 15 = 7 × 15 = 105 mg. (Medical dosing in real life always follows the prescriber's order and facility protocol; this is a math example.)
""",
  [("Proportion", "An equation stating that two ratios are equal."),
   ("Unit fraction", "A conversion factor written as a fraction equal to 1, such as 1 in / 2.54 cm."),
   ("Metric prefix", "kilo (1,000), centi (1/100), milli (1/1,000) and others that scale a base unit.")],
  "Pick a food label that lists grams. Convert its serving size to ounces (1 oz ≈ 28.35 g) and its sugar to teaspoons (1 tsp of sugar ≈ 4 g).",
  [("A machine fills 18 bottles in 2 minutes. How many does it fill in 45 minutes?",
    ["360", "405", "810", "90"], 1, "Rate = 9 bottles per minute. 9 × 45 = 405."),
   ("A part is 7.5 cm long. About how long is it in inches? (1 inch = 2.54 cm)",
    ["19.05 in", "2.95 in", "3.5 in", "2.54 in"], 1, "7.5 ÷ 2.54 ≈ 2.95 inches."),
   ("A delivery route is 156 miles. The driver averages 48 mph. How long does the route take?",
    ["3 hours 15 minutes", "3 hours 25 minutes", "3.15 hours", "2 hours 45 minutes"], 0, "156 ÷ 48 = 3.25 hours = 3 hours 15 minutes.")],
  """
Dimensional analysis. Scientists, nurses and engineers chain unit fractions so units cancel step by step. To convert 60 miles per hour to feet per second: 60 mi/h × 5,280 ft/mi × 1 h/3,600 s = 88 ft/s. If the units cancel to what you want, the setup is right, whatever the numbers.

Exact vs approximate conversions. Since 1959, the inch has been defined as exactly 2.54 cm. Pound-kilogram and quart-liter conversions are rounded (1 kg = 2.20462 lb). Use the values on the formula sheet so your answers match the choices.

Combined rates. When two workers fill orders at different rates, add their rates, not their times. If one fills a truck in 3 hours and another in 6 hours, their rates are 1/3 and 1/6 truck per hour; together 1/2 truck per hour, so 2 hours.
""",
  [("Convert 5 kilometers to miles (1 mile ≈ 1.61 km).", "5 ÷ 1.61 ≈ 3.11 miles."),
   ("Convert 86°F to Celsius.", "5/9 × (86 − 32) = 5/9 × 54 = 30°C."),
   ("A recipe for 12 servings uses 750 g of flour. How much is needed for 30 servings?", "750 ÷ 12 = 62.5 g per serving; × 30 = 1,875 g, or 1.875 kg.")],
  [_h.NIST_UNITS, _h.KHAN_PRE, _h.OS_PREALG]),

L("Finding errors, unknowns and the best method (levels 6 and 7)",
  "Locate errors in a calculation, solve for an unknown in a workplace formula, and choose between methods to make a decision.",
  """
What level 6 adds. Level 6 problems may ask you to find a mistake in someone's calculation, to work backward to an unknown, to use ratios and percents together, or to compare more than two options. Information may be presented in an unusual order, or in a chart.

Finding an error. Redo the calculation one step at a time and compare. Example: a coworker figures the cost of 3 pallets at $215 each plus 8% tax as $215 × 3 + 8 = $653. The error: tax was added as $8 instead of 8%. Correct: $645 × 1.08 = $696.60.

Solving for an unknown. Many workplace formulas can be rearranged:
- Pay: total = rate × hours, so hours = total ÷ rate. To earn $900 at $22.50 per hour takes $900 ÷ $22.50 = 40 hours.
- Distance: time = distance ÷ speed.
- Percent: whole = part ÷ percent. If 18 defective parts were 3% of a run, the run was 18 ÷ 0.03 = 600 parts.
- Average: missing value = target average × count − sum of the others. To average 90 on four tests after 85, 92 and 88, you need 90 × 4 − 265 = 95.

Nonlinear patterns. Some quantities do not grow at a steady rate. Doubling the side of a square multiplies its area by 4; doubling the radius of a pipe multiplies its cross-section area by 4. Recognizing these patterns keeps you from scaling linearly when you should not.

Choosing a method. When two methods are offered (buy or lease, ship by weight or by box, pay per hour or per job), compute each with the same assumptions, then answer the exact question asked: cheapest, fastest, or the difference between them.
""",
  """
A shop pays a courier $8.50 per package, or a flat $120 per day plus $3.25 per package. With 30 packages a day: per-package plan = 30 × $8.50 = $255; flat plan = $120 + 30 × $3.25 = $217.50. The flat plan saves $37.50 per day. Break-even: 8.50p = 120 + 3.25p, so 5.25p = 120 and p ≈ 22.9. Above 22 packages a day, the flat plan is cheaper.
""",
  [("Inverse operation", "An operation that undoes another: division undoes multiplication."),
   ("Break-even point", "The quantity at which two options cost the same."),
   ("Nonlinear", "A relationship that does not change at a constant rate, such as area as a side length grows.")],
  "Write down a formula you use in life (pay, gas mileage, recipe scaling). Rearrange it to solve for each quantity in turn, and test each version with real numbers.",
  [("A worker needs to earn $1,050 this week at $17.50 per hour. How many hours must she work?",
    ["50", "60", "55", "65"], 1, "Hours = $1,050 ÷ $17.50 = 60."),
   ("A supervisor says 12 rejected parts were 2.4% of the shift's output. How many parts were made?",
    ["288", "500", "480", "520"], 1, "12 ÷ 0.024 = 500 parts."),
   ("A coworker calculated 15% of $340 as $5.10. What is the correct amount, and what went wrong?",
    ["$51.00; the decimal was misplaced (0.015 was used instead of 0.15)", "$22.67; the coworker divided by 15", "$5.10 is correct", "$510; the coworker should multiply by 1.5"], 0,
    "0.15 × $340 = $51.00. The coworker used 0.015, a misplaced decimal point.")],
  """
Error analysis as a job skill. Employers prize people who catch mistakes: a wrong decimal on a medication order, a missed conversion on a parts order, a tax added as dollars instead of percent. Reviewing others' work is easier with a habit: estimate the answer first, then check each step's units and size.

Equations without algebra notation. WorkKeys never requires formal algebra symbols, but the thinking is algebra: undo operations in reverse order. If "cost = $60 + $45 per hour" and the bill is $262.50, subtract $60 first ($202.50), then divide by $45 (4.5 hours).

Area and scale. A floor plan at a scale of 1 inch = 4 feet shrinks lengths by 48 times (4 ft = 48 in), but areas by 48 × 48 = 2,304 times. Level 7 problems can involve such scaled drawings.
""",
  [("A contractor's bill is $1,140, which includes a $300 trip fee and labor at $70 per hour. How many labor hours were billed?", "$1,140 − $300 = $840; $840 ÷ $70 = 12 hours."),
   ("To average 500 sales per week over 4 weeks after weeks of 460, 520 and 480, how many are needed in week 4?", "500 × 4 = 2,000; 2,000 − (460 + 520 + 480) = 2,000 − 1,460 = 540."),
   ("A pipe's diameter is doubled. By what factor does its cross-sectional area change?", "Area depends on the radius squared, so it is multiplied by 2² = 4.")],
  [_h.KHAN_PRE, _h.OS_PREALG]),

L("Level 7: complex problems and decisions",
  "Solve level 7 problems with several unit conversions, nonlinear relationships, and incomplete or conflicting information, and make an efficient decision.",
  """
What level 7 looks like. The hardest Applied Math questions combine several skills in one realistic, messy situation:
- Multiple unit conversions, often between metric and customary units, or squared and cubed units.
- Several options to compare, sometimes with conditions (discounts that apply only above a quantity, fees that change).
- Nonlinear quantities, such as area and volume, or percent changes applied in a series.
- Information that must be gathered from different parts of the problem, sometimes with extra numbers that look important.
- Finding the best or most efficient choice, then stating a difference (how much is saved).

A strategy for level 7.
1. Restate the question in your own words. What exactly must you report?
2. Sort the information into "needed" and "not needed."
3. Write each conversion as a unit fraction, so units cancel.
4. Work one option at a time, in a small table.
5. Compare and answer precisely: the cheapest plan, or the amount saved, or the number of units, as asked.
6. Check the size of the answer and the units.

Worked level 7 problem. A landscaper must cover a 30 ft by 18 ft bed with mulch 3 inches deep. Bagged mulch: 2 cubic feet per bag at $4.25. Bulk mulch: $38 per cubic yard plus a $55 delivery fee. Which is cheaper, and by how much?
- Volume: 30 × 18 × (3 ÷ 12) = 30 × 18 × 0.25 = 135 cubic feet.
- Bags: 135 ÷ 2 = 67.5, so 68 bags × $4.25 = $289.00.
- Bulk: 135 ÷ 27 = 5 cubic yards × $38 = $190, + $55 = $245.00.
- Bulk is cheaper by $289.00 − $245.00 = $44.00.

Time pressure. Level 7 problems take longer. Do the problems you know first, then return to long ones. One long problem should not cost you two easier ones.
""",
  """
A lab must ship 4.5 liters of solution in bottles that hold 12 fluid ounces each. 1 liter ≈ 33.8 fluid ounces. Total: 4.5 × 33.8 = 152.1 fl oz. Bottles: 152.1 ÷ 12 = 12.675, so 13 bottles are needed.
""",
  [("Conditional pricing", "A price that changes when a condition is met, such as a discount above 100 units."),
   ("Efficiency", "Getting the job done with the least cost, time or waste."),
   ("Unit fraction chain", "A series of conversion fractions multiplied so units cancel to the unit you want.")],
  "Plan a small project (painting a room, mulching a garden, ordering supplies for an event). Write a level 7-style problem with at least two options and two conversions, solve it, and have someone check your work.",
  [("Carpet costs $27 per square yard. A room is 15 ft by 12 ft. What does the carpet cost?",
    ["$4,860", "$540", "$1,620", "$180"], 1, "Area = 180 sq ft = 180 ÷ 9 = 20 sq yd. 20 × $27 = $540."),
   ("A tank is 2 m long, 1.5 m wide and 1 m deep. How many liters does it hold? (1 cubic meter = 1,000 liters)",
    ["3,000 liters", "300 liters", "4,500 liters", "30,000 liters"], 0, "Volume = 2 × 1.5 × 1 = 3 cubic meters = 3,000 liters."),
   ("Supplier A: $2.40 per unit with free shipping. Supplier B: $2.10 per unit plus $45 shipping, with 5% off orders over 200 units. For 250 units, which is cheaper and by how much?",
    ["A, by $20.25", "B, by $56.25", "B, by $75.00", "A, by $45.00"], 1,
    "A: 250 × $2.40 = $600. B: 250 × $2.10 = $525, less 5% = $498.75, plus $45 = $543.75. B is cheaper by $600 − $543.75 = $56.25.")],
  """
How level 7 differs from a long level 5. Length alone does not make a problem level 7. What makes it hard is that you must decide what to do: which numbers matter, which conversions are needed, which option is better. Practicing with problems you write yourself, from real projects, builds exactly this decision-making.

Checking with a second method. On long problems, check with a different route. For the mulch problem, estimate: 30 × 18 is about 540 sq ft; a quarter foot deep is about 135 cubic feet, which is 5 cubic yards. Both routes agree.

Order of rounding. Round only at the end, except where the situation forces a whole number (bags, bottles, boxes) or a rule says to round at a certain step. Rounding 12.675 bottles down to 12 leaves solution unshipped.
""",
  [("A walkway 40 ft long and 4 ft wide needs gravel 6 inches deep. Gravel is $32 per cubic yard. What is the cost to the nearest dollar?", "V = 40 × 4 × 0.5 = 80 cubic ft; 80 ÷ 27 ≈ 2.96 cubic yards; × $32 ≈ $94.81, or $95."),
   ("Convert 65 miles per hour to kilometers per hour (1 mile ≈ 1.61 km).", "65 × 1.61 ≈ 104.65 km/h, about 105 km/h."),
   ("Option 1: lease a machine for $1,200 per month. Option 2: buy it for $15,000 and pay $300 per month for maintenance. After how many months is buying cheaper?", "Buying: 15,000 + 300m. Leasing: 1,200m. Equal when 900m = 15,000, m ≈ 16.7. From month 17 on, buying is cheaper.")],
  [_h.NIST_UNITS, _h.KHAN_GEO, _h.OS_PREALG]),

]}
