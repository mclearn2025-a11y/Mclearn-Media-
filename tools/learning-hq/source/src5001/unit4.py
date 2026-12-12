UNIT = {
"title": "Mathematics: numbers and operations",
"summary": "Place value, the four operations and their models, fractions, decimals and percents, ratios and proportional reasoning, number theory, properties, order of operations and estimation.",
"lessons": [
{
"title": "Place value and the base-ten system",
"objective": "Write numbers in standard, word and expanded form, identify the place and value of a digit, use powers of 10, and round to any place.",
"content": """Our number system is base ten: each place is worth ten times the place to its right and one-tenth of the place to its left. That single idea explains regrouping, decimals, multiplying by 10 and rounding.

Forms of a number. The number 4,305.27 can be written as:
- Standard (base-ten numerals): 4,305.27
- Word form: four thousand, three hundred five and twenty-seven hundredths. ("And" marks the decimal point.)
- Expanded form: 4,000 + 300 + 5 + 0.2 + 0.07, or 4 × 1,000 + 3 × 100 + 5 × 1 + 2 × 0.1 + 7 × 0.01, or with exponents 4 × 10³ + 3 × 10² + 5 × 10⁰ + 2 × 10⁻¹ + 7 × 10⁻² (exponents below zero are beyond grade 5, but you may see them).

Composing and decomposing numbers. 234 is 2 hundreds, 3 tens, 4 ones, but also 23 tens and 4 ones, or 234 ones, or 1 hundred and 13 tens and 4 ones. Flexibility with these forms underlies regrouping: subtracting 234 − 158 means trading a hundred for ten tens and a ten for ten ones.

Place and value of a digit. In 6,482.15, the 4 is in the hundreds place and its value is 400; the 5 is in the hundredths place and its value is 0.05. The place names to the right of the decimal are tenths, hundredths, thousandths (no "oneths").

The ten-times relationship. A digit in one place represents ten times what it represents in the place to its right. In 555, the first 5 (500) is 10 times the middle 5 (50), which is 10 times the last 5 (5). Extending this: two places apart is 100 times, three places apart is 1,000 times. In 23.12, the 2 in the tens place (20) is 1,000 times the 2 in the hundredths place (0.02), because they are three places apart.

Powers of 10. 10¹ = 10, 10² = 100, 10³ = 1,000; the exponent tells how many zeros follow the 1 for whole-number exponents. Multiplying by 10ⁿ shifts each digit n places to the left (3.47 × 10² = 347); dividing by 10ⁿ shifts digits n places right (52 ÷ 10³ = 0.052). Students should explain this as digits moving to places worth ten times as much, not as "adding zeros," which fails for decimals.

Rounding. To round to a place, look at the digit one place to the right. If it is 5 or more, round up; if less than 5, keep the digit. Then replace the digits to the right with zeros (whole numbers) or drop them (decimals). 48,627 to the nearest thousand: the hundreds digit is 6, so round up to 49,000. 3.846 to the nearest tenth: the hundredths digit is 4, so 3.8. A number line shows rounding as finding the closer of two benchmarks.

Comparing whole numbers and decimals: line up place values. 0.5 is greater than 0.45 because 5 tenths is more than 4 tenths, even though 45 has more digits. This is a classic student misconception ("longer is larger").

Teaching tools: base-ten blocks, place-value charts, place-value disks and number lines make these ideas concrete before students move to symbols.""",
"example": """A fourth grader says 0.38 is greater than 0.4 because 38 is greater than 4. The teacher writes both in a place-value chart: 0.38 has 3 tenths and 8 hundredths; 0.40 has 4 tenths. Shading hundredths grids shows 40 squares versus 38. The student sees that comparing starts at the largest place.""",
"terms": [
{"t": "Expanded form", "d": "A number written as the sum of the values of its digits, such as 300 + 40 + 2."},
{"t": "Place value", "d": "The value of a digit based on its position in a number."},
{"t": "Power of 10", "d": "A number such as 10², 10³ that is 10 multiplied by itself a whole number of times."},
],
"apply": "Write the number 70,604.09 in word form and two different expanded forms. Then explain to a fifth grader why 7 × 10⁴ equals 70,000.",
"quiz": [
{"q": "What is the value of the 7 in 3,725.6?", "choices": ["700", "70", "7", "0.7"], "answer": 0, "explanation": "The 7 is in the hundreds place: 700."},
{"q": "Round 6,451 to the nearest hundred.", "choices": ["6,500", "6,400", "6,450", "7,000"], "answer": 0, "explanation": "The tens digit is 5, so round up to 6,500."},
{"q": "In 444, the value of the first 4 is how many times the value of the last 4?", "choices": ["100", "10", "1,000", "4"], "answer": 0, "explanation": "400 is 100 times 4; the digits are two places apart."},
],
"deeper": """Unitizing. A key idea in early number is that ten ones can be thought of as one ten, and ten tens as one hundred. Students who unitize can count by tens from any number and understand regrouping.

Decimal misconceptions. Research catalogs common errors: thinking longer decimals are larger (0.125 > 0.5), thinking shorter decimals are larger (0.3 > 0.45 'because tenths are bigger than hundredths' applied wrongly), and ignoring zeros. Grids and number lines help.

Standards progression. Place value runs from grade 1 (tens and ones) through grade 5 (decimals to thousandths and powers of 10), a progression described in the Common Core progressions documents.""",
"practice": [
{"task": "Write 3 × 10⁴ + 6 × 10² + 2 × 10⁰ in standard form.", "answer": "30,000 + 600 + 2 = 30,602."},
{"task": "Order from least to greatest: 0.7, 0.07, 0.707, 0.77.", "answer": "0.07, 0.7, 0.707, 0.77."},
{"task": "Round 15.968 to the nearest tenth and to the nearest whole number.", "answer": "Nearest tenth: 16.0 (the hundredths digit 6 rounds 15.9 up to 16.0). Nearest whole number: 16."},
],
"sources": [
["Common Core State Standards: Number and Operations in Base Ten", "https://www.corestandards.org/Math/Content/NBT/"],
["Khan Academy: place value and decimals", "https://www.khanacademy.org/math/arithmetic"],
["NCTM: Illuminations and teaching resources", "https://www.nctm.org/"],
],
},
{
"title": "Operations: problem situations, strategies and models",
"objective": "Identify problem situations for each operation, use inverse relationships, interpret remainders, and explain strategies and models for computing with whole numbers.",
"content": """Problem situations. Students meet operations through stories, and the structure of a story tells which operation fits.

Addition and subtraction situations:
- Adding to: "Sam had 5 shells and found 3 more."
- Taking from: "Sam had 8 shells and gave away 3."
- Putting together / taking apart: "5 red and 3 blue shells; how many in all?" or "8 shells, 5 red; how many blue?"
- Comparing: "Sam has 8 shells and Ana has 5. How many more does Sam have?"
Any unknown can be missing: the result, the change ("Sam had 5 and found some; now he has 8") or the start ("Sam found 3 and now has 8; how many did he start with?"). Start-unknown problems are the hardest for children.

Multiplication and division situations: equal groups (4 bags of 6 apples), arrays (4 rows of 6 chairs), area (a 4 by 6 rectangle) and multiplicative comparison ("6 times as many"). Division has two meanings: partitive (sharing: 24 apples shared among 4 bags, how many in each?) and measurement or quotative (grouping: 24 apples, 6 per bag, how many bags?).

Inverse operations. Addition and subtraction undo each other, as do multiplication and division. Fact families show this: 6 × 4 = 24, 4 × 6 = 24, 24 ÷ 4 = 6, 24 ÷ 6 = 4. Students use inverses to solve and check: ? × 7 = 56 is solved by 56 ÷ 7 = 8.

Interpreting remainders. The context decides what to do with a remainder. 38 students ride in vans that hold 8:
- Round up when everything must be included: 38 ÷ 8 = 4 R6, so 5 vans.
- Ignore the remainder when only full groups count: how many full vans? 4.
- Use the remainder as the answer: how many students are in the van that is not full? 6.
- Share the remainder as a fraction or decimal: 38 cookies shared by 8 people is 4¾ each.

Strategies and algorithms. Before standard algorithms, students use strategies based on place value and properties:
- Addition: adding by place (300 + 40 + 7 ...), making a ten or hundred (198 + 46 = 200 + 44), compensation.
- Subtraction: counting up (adding on from 286 to 503), constant difference (503 − 286 = 497 − 280).
- Multiplication: partial products and the area model. 23 × 14 = (20 + 3)(10 + 4) = 200 + 80 + 30 + 12 = 322. The area model shows each partial product as a rectangle.
- Division: partial quotients (subtracting easy multiples of the divisor) and area models.
The standard algorithms compress these place-value steps. Teachers should be able to explain why each step of an algorithm works and to analyze student errors, such as forgetting to regroup or misaligning digits.

Models: arrays and area models represent multiplication and division; number lines show jumps for addition, subtraction and repeated addition; tape (bar) diagrams show part-whole and comparison relationships and help students choose the operation.

Computing with rational numbers (fractions and decimals) follows the same meanings, which the next lesson takes up.""",
"example": """A student solves 52 − 27 and writes 35. He subtracted the smaller digit from the larger in each place (7 − 2 = 5, 5 − 2 = 3) instead of regrouping. The teacher has him build 52 with base-ten blocks, try to take away 7 ones from 2 ones, and trade a ten for ten ones. The answer, 25, can be checked with the inverse: 25 + 27 = 52.""",
"terms": [
{"t": "Partitive division", "d": "Division as sharing equally: the number of groups is known; find the size of each group."},
{"t": "Measurement (quotative) division", "d": "Division as grouping: the group size is known; find the number of groups."},
{"t": "Partial products", "d": "A multiplication strategy that multiplies each place value separately and adds the products."},
],
"apply": "Write one word problem for each addition/subtraction situation (adding to, taking from, putting together, comparing). Then solve 47 × 36 with an area model and with partial products.",
"quiz": [
{"q": "'There are 30 cookies packed 6 to a box. How many boxes?' This is", "choices": ["Measurement (quotative) division", "Partitive division", "A comparison problem", "Addition"], "answer": 0, "explanation": "The group size is known; we find the number of groups."},
{"q": "56 children need cars that each hold 5 children. How many cars are needed?", "choices": ["12", "11", "11 R1", "10"], "answer": 0, "explanation": "56 ÷ 5 = 11 R1, and every child needs a seat, so round up to 12."},
{"q": "Which partial products represent 34 × 12?", "choices": ["300 + 40 + 60 + 8", "30 + 4 + 10 + 2", "300 + 8", "340 + 12"], "answer": 0, "explanation": "30×10 + 4×10 + 30×2 + 4×2 = 300 + 40 + 60 + 8 = 408."},
],
"deeper": """Cognitively Guided Instruction. Research by Carpenter, Fennema and colleagues showed children solve story problems by modeling the action, and that knowing the problem types helps teachers sequence problems and understand children's strategies.

Tape diagrams. Singapore-style bar models represent quantities as bars and help students see relationships in multistep problems, which reduces reliance on keywords ('in all' does not always mean add).

Keywords mislead. Problems such as 'Sam has 5 more than Ana. Sam has 12. How many does Ana have?' contain 'more' but require subtraction. Teaching students to model the situation works better than keyword lists.""",
"practice": [
{"task": "Solve 503 − 278 by counting up and check with the inverse.", "answer": "278 + 2 = 280, + 20 = 300, + 203 = 503; 2 + 20 + 203 = 225. Check: 225 + 278 = 503."},
{"task": "Use partial quotients to divide 756 ÷ 6.", "answer": "6 × 100 = 600 (156 left), 6 × 20 = 120 (36 left), 6 × 6 = 36 (0 left). 100 + 20 + 6 = 126."},
{"task": "Write a start-unknown story for 'some number plus 9 equals 23' and solve it.", "answer": "Maya had some stickers. She got 9 more and now has 23. How many did she start with? 23 − 9 = 14."},
],
"sources": [
["Common Core State Standards: Operations and Algebraic Thinking (problem situations table)", "https://www.corestandards.org/Math/Content/OA/"],
["Khan Academy: arithmetic and multi-digit operations", "https://www.khanacademy.org/math/arithmetic"],
["NCTM: Principles to Actions and teaching resources", "https://www.nctm.org/"],
],
},
{
"title": "Fractions and decimals: meaning, comparing and computing",
"objective": "Represent fractions with unit fractions, area models and number lines, compare and order rational numbers, convert among fractions, decimals and percents, and compute with fractions.",
"content": """A fraction a/b names a parts of size 1/b. The denominator tells how many equal parts make the whole; the numerator tells how many of those parts. That is why 3/5 = 1/5 + 1/5 + 1/5: three unit fractions of one fifth each. Composing and decomposing fractions this way (3/5 = 2/5 + 1/5) prepares students to add and subtract.

Key ideas:
- Equal parts: fourths of a rectangle must be equal in area, though not always the same shape.
- The same whole: comparing 1/2 of a small pizza with 1/3 of a large one does not show that 1/3 > 1/2. Fractions can be compared only when they refer to the same whole.
- Unit fractions get smaller as the denominator gets larger: 1/8 < 1/4 because the whole is cut into more pieces.
- A fraction is a number with a place on the number line: 3/4 is three jumps of 1/4 from 0.

Comparing and ordering. Strategies: common denominators (2/3 = 8/12 and 3/4 = 9/12), common numerators (3/5 > 3/8, since fifths are bigger than eighths), benchmarks (5/8 is more than 1/2; 3/7 is less), and converting to decimals. To order mixed sets, convert everything to decimals: 0.6, 5/8 = 0.625, 62% = 0.62, so 0.6 < 0.62 < 0.625.

Equivalent fractions: multiply or divide the numerator and denominator by the same nonzero number (2/3 = 4/6 = 10/15). Simplify by dividing by the greatest common factor.

Converting:
- Fraction to decimal: divide numerator by denominator. 3/8 = 0.375.
- Decimal to fraction: read the place value. 0.45 = 45/100 = 9/20.
- Percent means per hundred: 45% = 45/100 = 0.45. Decimal to percent: move the decimal point two places right (0.375 = 37.5%).
Benchmarks to know: 1/2 = 0.5 = 50%, 1/4 = 25%, 3/4 = 75%, 1/5 = 20%, 1/10 = 10%, 1/3 ≈ 33.3%, 1/8 = 12.5%.

Operations with fractions:
- Add and subtract with a common denominator: 2/3 + 1/4 = 8/12 + 3/12 = 11/12. Mixed numbers can be regrouped: 3 1/4 − 1 3/4 = 2 5/4 − 1 3/4 = 1 2/4 = 1 1/2.
- Multiply: multiply numerators and denominators. 2/3 × 3/5 = 6/15 = 2/5. An area model shows this: shade 3/5 of a rectangle one way and 2/3 the other; the overlap is 6 of 15 parts.
- Divide: multiply by the reciprocal. 3/4 ÷ 1/8 = 3/4 × 8 = 6, meaning six eighths fit in three fourths.
- Decimals: add and subtract by lining up place values; multiply as whole numbers, then place the decimal point by counting decimal places (or estimating); divide by making the divisor a whole number.

Multiplication does not always make bigger, and division does not always make smaller. Multiplying by a number less than 1 gives a product smaller than the other factor (12 × 1/2 = 6); multiplying by 0 or 1 does not increase. Dividing by a number less than 1 gives a quotient larger than the dividend (6 ÷ 1/2 = 12, because there are twelve halves in six). Students who learned "multiplying makes bigger" need models to correct this.

Number lines: sums and differences of fractions and decimals can be shown as jumps (from 1/4, jump 1/2 to land on 3/4).""",
"example": """A fifth grader says 2/3 × 1/2 must be bigger than 2/3 "because you're multiplying." The teacher reads it as "one half of two thirds," draws a rectangle split into thirds with two shaded, then halves it horizontally. The double-shaded part is 2 of 6, or 1/3, which is less than 2/3. The student sees that taking a part of something gives less than the whole.""",
"terms": [
{"t": "Unit fraction", "d": "A fraction with numerator 1, such as 1/4; every fraction is a sum of unit fractions."},
{"t": "Reciprocal", "d": "The number that multiplies with a given number to make 1; the reciprocal of 3/4 is 4/3."},
{"t": "Percent", "d": "A rate per hundred; 30% means 30 out of 100."},
],
"apply": "Draw an area model for 3/4 × 2/5 and a number line for 1 1/2 ÷ 1/4. Write a story problem for each.",
"quiz": [
{"q": "Which fraction is greatest?", "choices": ["5/6", "3/4", "2/3", "7/12"], "answer": 0, "explanation": "In twelfths: 10/12, 9/12, 8/12, 7/12. 5/6 is greatest."},
{"q": "What is 0.625 as a fraction in simplest form?", "choices": ["5/8", "6/25", "625/100", "3/5"], "answer": 0, "explanation": "0.625 = 625/1000 = 5/8."},
{"q": "Which expression has a value greater than 8?", "choices": ["8 ÷ 1/2", "8 × 1/2", "8 × 0.9", "8 ÷ 2"], "answer": 0, "explanation": "Dividing by a number less than 1 gives a larger quotient: 8 ÷ 1/2 = 16."},
],
"deeper": """Fractions are a gateway. Studies (for example, Siegler and colleagues, 2012) found that fifth graders' fraction knowledge predicted high school algebra achievement even after controlling for other math knowledge. That is why standards spend grades 3 to 5 building fraction understanding on number lines.

The number line model. Placing fractions on number lines helps students see fractions as numbers with size, not just shaded pieces, and supports comparing and operating.

Common errors. Adding numerators and denominators (1/2 + 1/3 = 2/5), thinking 1/8 > 1/4 because 8 > 4, and misplacing decimal points in multiplication. Each error points to a missing concept rather than carelessness.""",
"practice": [
{"task": "Compute 4 1/3 − 2 5/6.", "answer": "4 2/6 − 2 5/6 = 3 8/6 − 2 5/6 = 1 3/6 = 1 1/2."},
{"task": "Order from least to greatest: 0.35, 3/8, 33%, 1/3.", "answer": "33% = 0.33, 1/3 ≈ 0.333, 0.35, 3/8 = 0.375. So 33%, 1/3, 0.35, 3/8."},
{"task": "Compute 2.4 × 0.15 and explain the decimal placement.", "answer": "24 × 15 = 360. There are three decimal places in the factors, so 0.360 = 0.36. Estimate: about 2 × 0.15 = 0.3, so 0.36 is reasonable."},
],
"sources": [
["Common Core State Standards: Number and Operations, Fractions", "https://www.corestandards.org/Math/Content/NF/"],
["Khan Academy: fractions and decimals", "https://www.khanacademy.org/math/arithmetic"],
["What Works Clearinghouse: Developing Effective Fractions Instruction for K-8 (practice guide)", "https://ies.ed.gov/ncee/wwc/PracticeGuide/15"],
],
},
{
"title": "Ratios, unit rates, proportions and percents",
"objective": "Use ratios and unit rates to describe relationships, solve unit-rate and proportion problems, and solve percent problems including discounts and sales tax.",
"content": """A ratio compares two quantities: 3 cups of flour to 2 cups of sugar can be written 3:2, 3 to 2 or 3/2. Ratios can compare part to part (3 girls to 2 boys) or part to whole (3 girls out of 5 students).

A rate compares quantities with different units (150 miles in 3 hours). A unit rate tells how much for one unit: 150 ÷ 3 = 50 miles per hour. To find a unit rate, divide the first quantity by the second. A 20-ounce box of cereal for $6.99 costs 6.99 ÷ 20 = $0.3495 per ounce, about 35 cents. Unit prices let shoppers compare: if a 32-ounce box costs $9.92, that is $0.31 per ounce, the better buy.

Proportional relationships. Two quantities are proportional when their ratio stays constant: if 2 notebooks cost $5, then 4 cost $10 and 6 cost $15. Ways to solve:
- Unit rate: $5 ÷ 2 = $2.50 each, so 7 notebooks cost $17.50.
- Ratio table: double, halve, add rows.
- Equivalent fractions or cross products: 2/5 = 7/x, so 2x = 35 and x = 17.5.
- Tape diagrams: show the parts of a ratio as equal-sized boxes. If boys to girls is 2:3 and there are 30 students, 5 boxes = 30, so each box is 6: 12 boys, 18 girls.
Not every relationship is proportional. A taxi that charges $3 plus $2 a mile is not proportional, because 1 mile costs $5 and 2 miles cost $7, a ratio that changes.

Percent is a rate per 100. The three common percent problems use part = percent × whole:
- Find the part: 15% of 80 = 0.15 × 80 = 12.
- Find the percent: 12 is what percent of 80? 12 ÷ 80 = 0.15 = 15%.
- Find the whole: 12 is 15% of what number? 12 ÷ 0.15 = 80.

Discounts and sales tax:
- Discount: a $60 jacket at 25% off. Discount = 0.25 × 60 = $15; sale price = $45. Or find 75% of 60 directly.
- Sales tax: a $45 item with 8% tax. Tax = 0.08 × 45 = $3.60; total = $48.60. Or 1.08 × 45.
- Both: a discount is taken first, then tax on the sale price.
- Percent change = change ÷ original × 100. A price rising from $40 to $50 is a 10 ÷ 40 = 25% increase. Falling from $50 to $40 is a 10 ÷ 50 = 20% decrease, a common trick question: the same $10 change gives different percents because the original amount differs.

Mental percent strategies: 10% is moving the decimal one place left; 5% is half of 10%; 1% moves two places; 20% is 2 × 10%. For a 15% tip on $42: 10% = 4.20, 5% = 2.10, total $6.30.

Scale and maps: a map scale of 1 inch : 25 miles is a ratio; 3.5 inches on the map represent 87.5 miles.""",
"example": """A recipe for lemonade uses 3 cups of lemon juice for 8 cups of water. A class needs 20 cups of water. With a ratio table: 3 to 8, 6 to 16, then half of 3 to 8 is 1.5 to 4; 6 + 1.5 = 7.5 cups of lemon juice for 20 cups of water. Check: 3/8 = 7.5/20 = 0.375.""",
"terms": [
{"t": "Ratio", "d": "A comparison of two quantities, such as 3:2."},
{"t": "Unit rate", "d": "A rate expressed for one unit of the second quantity, such as 50 miles per hour."},
{"t": "Proportional relationship", "d": "A relationship in which two quantities keep a constant ratio."},
],
"apply": "Find two sizes of the same product at a store or online. Compute each unit price and decide which is the better buy, then write the problem as a ratio table.",
"quiz": [
{"q": "A car travels 210 miles in 3.5 hours. What is its unit rate?", "choices": ["60 miles per hour", "70 miles per hour", "73.5 miles per hour", "52.5 miles per hour"], "answer": 0, "explanation": "210 ÷ 3.5 = 60 miles per hour."},
{"q": "A $80 pair of shoes is 30% off. What is the sale price?", "choices": ["$56", "$24", "$50", "$104"], "answer": 0, "explanation": "30% of 80 = 24; 80 − 24 = 56."},
{"q": "18 is 40% of what number?", "choices": ["45", "7.2", "72", "43"], "answer": 0, "explanation": "18 ÷ 0.40 = 45."},
],
"deeper": """Proportional reasoning is a major goal of grades 6 and 7, but it begins with multiplicative comparison and fractions in grades 3 to 5. Elementary teachers need to understand where it leads.

Additive versus multiplicative thinking. A common error: if 3 pencils cost 6 cents, a student says 5 pencils cost 8 cents (adding 2 to both). Ratio tables and tape diagrams build the multiplicative view.

Percent greater than 100. A price that doubles is a 100% increase; tripling is 200%. Students who think percent cannot exceed 100 need contexts such as attendance growth.""",
"practice": [
{"task": "Boys to girls in a club is 3:5. There are 40 members. How many girls?", "answer": "8 equal parts = 40, so 1 part = 5. Girls = 5 parts × 5 = 25."},
{"task": "A $120 bike is discounted 20%, then 6% sales tax is added. Find the total.", "answer": "Sale price = 0.8 × 120 = $96. Tax = 0.06 × 96 = $5.76. Total = $101.76."},
{"task": "Is the relationship proportional? 1 hour: $12, 2 hours: $24, 3 hours: $36. And: 1 ticket: $10, 2 tickets: $18.", "answer": "The first is proportional ($12 per hour every time). The second is not: $10 per ticket for one, $9 per ticket for two."},
],
"sources": [
["Common Core State Standards: Ratios and Proportional Relationships (grade 6)", "https://www.corestandards.org/Math/Content/6/RP/"],
["Khan Academy: ratios, rates and percentages", "https://www.khanacademy.org/math/cc-sixth-grade-math"],
["NCTM: teaching proportional reasoning", "https://www.nctm.org/"],
],
},
{
"title": "Number theory, properties, order of operations and reasonableness",
"objective": "Use primes, factors and multiples, apply the properties of operations and the order of operations, and judge the reasonableness of results with estimation and mental math.",
"content": """Number theory:
- A factor divides a number evenly: the factors of 18 are 1, 2, 3, 6, 9, 18.
- A multiple is the product of a number and a whole number: multiples of 6 are 6, 12, 18, 24 ...
- A prime number has exactly two factors, 1 and itself (2, 3, 5, 7, 11, 13, 17, 19, 23, 29 ...). 2 is the only even prime.
- A composite number has more than two factors (4, 6, 8, 9 ...). 1 is neither prime nor composite.
- Prime factorization writes a number as a product of primes, often with a factor tree: 60 = 2 × 2 × 3 × 5 = 2² × 3 × 5. Every whole number greater than 1 has exactly one prime factorization.
- Greatest common factor (GCF): the largest factor two numbers share. GCF of 24 and 36 is 12. Real-world clue: splitting things into the largest equal groups with nothing left over ("24 pencils and 36 erasers into identical kits, the greatest number of kits").
- Least common multiple (LCM): the smallest multiple two numbers share. LCM of 6 and 8 is 24. Real-world clue: when two repeating events happen together again ("hot dogs in packs of 10, buns in packs of 8; the fewest of each to match": 40).
- Divisibility rules: by 2 (even), 3 (digit sum divisible by 3), 5 (ends in 0 or 5), 9 (digit sum divisible by 9), 10 (ends in 0), 4 (last two digits divisible by 4), 6 (divisible by 2 and 3).

Properties of operations:
- Commutative: order does not change a sum or product (a + b = b + a; a × b = b × a). Not true for subtraction or division.
- Associative: grouping does not change a sum or product ((a + b) + c = a + (b + c)).
- Distributive: multiplication distributes over addition or subtraction: a(b + c) = ab + ac. 7 × 23 = 7 × 20 + 7 × 3 = 140 + 21 = 161.
- Identity: a + 0 = a; a × 1 = a.
- Zero property of multiplication: a × 0 = 0.
Students use these to compute mentally: 25 × 17 × 4 = (25 × 4) × 17 = 1,700 uses the commutative and associative properties.

Order of operations: Parentheses (grouping symbols), Exponents, Multiplication and Division from left to right, Addition and Subtraction from left to right. "PEMDAS" can mislead students into always multiplying before dividing; they have equal priority, left to right. 18 ÷ 3 × 2 = 6 × 2 = 12, not 18 ÷ 6 = 3. Example: 4 + 3 × (5 − 2)² = 4 + 3 × 9 = 4 + 27 = 31.

Reasonableness and estimation:
- Estimation strategies: rounding (49 × 21 ≈ 50 × 20 = 1,000), front-end estimation, compatible numbers (437 ÷ 6 ≈ 420 ÷ 6 = 70), benchmarks for fractions (7/8 + 4/9 ≈ 1 + 1/2).
- Mental math: compensation (298 + 156 = 300 + 154), breaking apart, doubling and halving (16 × 25 = 8 × 50 = 4 × 100).
- Checking context: an answer of 3.4 buses or a 9-foot-tall fourth grader is unreasonable. Comparing an exact answer with an estimate catches misplaced decimal points and regrouping errors.""",
"example": """A student computes 6.2 × 48 and gets 2,976. The teacher asks for an estimate: about 6 × 50 = 300. The answer is ten times too large, so the student rechecks and places the decimal point to get 297.6. Estimating first turns a careless error into a quick correction.""",
"terms": [
{"t": "Prime number", "d": "A whole number greater than 1 with exactly two factors: 1 and itself."},
{"t": "Distributive property", "d": "a(b + c) = ab + ac: multiplying a sum equals multiplying each addend and adding."},
{"t": "Least common multiple", "d": "The smallest nonzero number that is a multiple of two or more numbers."},
],
"apply": "Write one real-world problem that needs the GCF and one that needs the LCM. Solve each and explain how you knew which to use.",
"quiz": [
{"q": "What is the value of 20 − 12 ÷ 4 × 2?", "choices": ["14", "16", "4", "18.5"], "answer": 0, "explanation": "12 ÷ 4 = 3, 3 × 2 = 6, 20 − 6 = 14."},
{"q": "Which number is prime?", "choices": ["29", "27", "33", "51"], "answer": 0, "explanation": "29 has only the factors 1 and 29; 27 = 3×9, 33 = 3×11, 51 = 3×17."},
{"q": "8 × 47 = 8 × 40 + 8 × 7 uses which property?", "choices": ["Distributive", "Commutative", "Associative", "Identity"], "answer": 0, "explanation": "The product is distributed over 40 + 7."},
],
"deeper": """Properties as tools. Children use the commutative property informally early ('3 + 8 is the same as 8 + 3, so start with 8'). Naming the properties later helps them justify mental strategies and prepares them for algebra.

Why 1 is not prime. Defining primes as having exactly two factors keeps prime factorization unique; if 1 were prime, 6 could be written as 2 × 3, 1 × 2 × 3, 1 × 1 × 2 × 3 and so on.

Estimation is a skill to teach. Students often see estimation as 'guessing.' Asking for an estimate before every multistep calculation, and discussing whether answers make sense, builds number sense.""",
"practice": [
{"task": "Find the prime factorization of 84 and the GCF and LCM of 84 and 90.", "answer": "84 = 2² × 3 × 7; 90 = 2 × 3² × 5. GCF = 2 × 3 = 6. LCM = 2² × 3² × 5 × 7 = 1,260."},
{"task": "Evaluate 3 × (8 − 2)² ÷ 9 + 1.", "answer": "(8 − 2)² = 36; 3 × 36 = 108; 108 ÷ 9 = 12; 12 + 1 = 13."},
{"task": "Is 1,236 divisible by 3? By 4? By 6? Explain.", "answer": "Digit sum 12 is divisible by 3, so yes. Last two digits 36 ÷ 4 = 9, so yes. Even and divisible by 3, so divisible by 6."},
],
"sources": [
["Common Core State Standards: Operations and Algebraic Thinking", "https://www.corestandards.org/Math/Content/OA/"],
["Khan Academy: factors, multiples and order of operations", "https://www.khanacademy.org/math/pre-algebra"],
["NCTM: number sense and estimation resources", "https://www.nctm.org/"],
],
},
]}
