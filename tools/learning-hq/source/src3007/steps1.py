# Worked, step-by-step solutions for money math questions, matched to questions by their exact text.
# merge.py attaches each list to the question as "steps". Keep each step short: one move per step.
STEPS = {
    "Startup costs are estimated at $4,000. With a 15 percent cushion, how much should the owner plan for?": [
        '15 percent = 0.15.', 'Cushion: $4,000 x 0.15 = $600.', 'Total: $4,000 + $600 = $4,600.'],
    "A C corporation has $60,000 of taxable profit. What is its federal income tax at 21 percent?": [
        '21 percent = 0.21.', '$60,000 x 0.21 = $12,600.'],
    "Monthly profit is $2,500. The owner sets aside 25 percent for taxes and keeps $300 as a cushion. How much can the owner draw?": [
        'Tax set-aside: $2,500 x 0.25 = $625.', 'Subtract taxes: $2,500 - $625 = $1,875.', 'Subtract the cushion: $1,875 - $300 = $1,575.'],
    "Variable cost is $5 per unit. Fixed costs are $1,200 a month and the owner expects to sell 300 units. What is the full cost per unit?": [
        'Fixed share per unit: $1,200 / 300 = $4.', 'Full cost: $5 + $4 = $9.'],
    "An item costs $20 and sells for $30. What is the gross margin?": [
        'Profit: $30 - $20 = $10.', 'Margin divides by price: $10 / $30 = 0.333.', 'Gross margin = 33.3 percent.'],
    "An item costs $20 and sells for $30. What is the markup?": [
        'Profit: $30 - $20 = $10.', 'Markup divides by cost: $10 / $20 = 0.50.', 'Markup = 50 percent.'],
    "Cost is $24. What price gives a 40 percent gross margin?": [
        'Price = cost / (1 - margin).', '1 - 0.40 = 0.60.', '$24 / 0.60 = $40.', 'Check: ($40 - $24) / $40 = 40 percent.'],
    "Price $50, variable cost $20, fixed costs $3,000 a month. What is break-even in units?": [
        'Contribution margin: $50 - $20 = $30.', 'Break-even: $3,000 / $30 = 100 units.'],
    "Price $50, variable cost $20, fixed costs $3,000. How many units earn a $1,500 monthly profit?": [
        'Contribution margin: $50 - $20 = $30.', 'Add the profit goal to fixed costs: $3,000 + $1,500 = $4,500.', '$4,500 / $30 = 150 units.'],
    "Break-even comes out to 41.2 units. How many must the business sell to break even?": [
        'A business cannot sell 0.2 of a unit.', 'At 41 units it is still slightly short.', 'Round up: 42 units.'],
    "Revenue $20,000, cost of goods sold $8,000, operating expenses $9,000. What is net profit (no other items)?": [
        'Gross profit: $20,000 - $8,000 = $12,000.', 'Net profit: $12,000 - $9,000 = $3,000.'],
    "Starting cash is $6,000. This week the business collects $3,400 and pays $4,100 of bills and a $500 loan payment. What is ending cash?": [
        'Add cash in: $6,000 + $3,400 = $9,400.', 'Subtract bills: $9,400 - $4,100 = $5,300.', 'Subtract the loan payment: $5,300 - $500 = $4,800.'],
    "A business has $4,000 of fixed costs a month. What is a three-month cash reserve?": [
        '$4,000 x 3 = $12,000.'],
    "Budgeted supplies were $800; actual spending was $950. What is the variance?": [
        'Variance = actual - budget.', '$950 - $800 = $150.', 'Spending was higher than planned, so it is $150 over budget.'],
    "A $3,000 invoice has terms 2/10 net 30. How much does the customer pay if they pay on day 7?": [
        'Day 7 is within 10 days, so the 2 percent discount applies.', 'Discount: $3,000 x 0.02 = $60.', 'Pay: $3,000 - $60 = $2,940.'],
    "Card sales are $8,000 a month with a 3 percent processing fee. What are the monthly fees (ignoring fixed fees)?": [
        '3 percent = 0.03.', '$8,000 x 0.03 = $240.'],
    "Cost of goods sold is $72,000 a year and average inventory is $12,000. What is inventory turnover?": [
        'Turnover = COGS / average inventory.', '$72,000 / $12,000 = 6.', 'Days in stock: 365 / 6 = about 61 days.'],
    "Daily use is 6 units, supplier lead time is 7 days and safety stock is 10 units. What is the reorder point?": [
        'Use during lead time: 6 x 7 = 42.', 'Add safety stock: 42 + 10 = 52 units.'],
    "A 40-year-old withdraws $20,000 early from a retirement account in the 22 percent bracket. What is the estimated federal tax plus the 10 percent penalty?": [
        'Income tax: $20,000 x 0.22 = $4,400.', 'Penalty: $20,000 x 0.10 = $2,000.', 'Total: $4,400 + $2,000 = $6,400.'],
    "A grant requires $1 of matching funds for every $2 awarded. For an $8,000 grant, how much must the business provide?": [
        'Groups of $2 in the grant: $8,000 / $2 = 4,000.', 'Match $1 for each: 4,000 x $1 = $4,000.'],
    "A merchant cash advance of $15,000 has a factor rate of 1.4. How much will be repaid?": [
        'Repaid = advance x factor rate.', '$15,000 x 1.4 = $21,000.', 'Cost: $21,000 - $15,000 = $6,000.'],
    "An investor pays $25,000 for 20 percent of a business. What is the post-money valuation?": [
        'Post-money valuation = investment / percent sold.', '20 percent = 0.20.', '$25,000 / 0.20 = $125,000.'],
    "A rewards crowdfunding campaign raises $10,000 with 8 percent total fees. How much does the business receive?": [
        'Fees: $10,000 x 0.08 = $800.', 'Received: $10,000 - $800 = $9,200.'],
    "Net self-employment profit is $20,000. About how much self-employment tax is owed?": [
        'Net earnings subject to SE tax: $20,000 x 0.9235 = $18,470.', 'SE tax: $18,470 x 0.153 = about $2,826.'],
    "A taxable sale is $180 at Mississippi's 7 percent general rate. What is the total charged?": [
        'Tax: $180 x 0.07 = $12.60.', 'Total: $180 + $12.60 = $192.60.'],
    "An employee earns $800 gross this week. What is the employer's matching FICA?": [
        'Employer FICA is 7.65 percent (6.2 Social Security + 1.45 Medicare).', '$800 x 0.0765 = $61.20.'],
    "An owner drives 5,000 business miles in 2026. What is the standard mileage deduction?": [
        '2026 rate: 72.5 cents = $0.725 per mile.', '5,000 x $0.725 = $3,625.'],
    "A home office of 220 square feet qualifies. What is the simplified method deduction?": [
        'Simplified rate: $5 per square foot, up to 300 square feet.', '220 is under the limit.', '220 x $5 = $1,100.'],
    "A SEP IRA owner contributes 12 percent of pay for herself. An eligible employee earns $35,000. How much must she contribute for the employee?": [
        'SEP contributions must be the same percentage for eligible employees.', '$35,000 x 0.12 = $4,200.'],
    "A policy has a $1,000 deductible. A covered loss is $6,500. How much does insurance pay?": [
        'The owner pays the deductible first: $1,000.', 'Insurance pays the rest: $6,500 - $1,000 = $5,500.'],
    "A $4,000 job requires a 35 percent deposit. How much is due at completion?": [
        'Deposit: $4,000 x 0.35 = $1,400.', 'Balance: $4,000 - $1,400 = $2,600.'],
    "Total assets are $85,000 and total liabilities are $30,000. What is owner's equity?": [
        "Owner's equity = assets - liabilities.", '$85,000 - $30,000 = $55,000.'],
    "Current assets are $24,000 and current liabilities are $16,000. What is the current ratio?": [
        'Current ratio = current assets / current liabilities.', '$24,000 / $16,000 = 1.5.'],
    "An item costs $10 and sells for $15. What is the gross margin?": [
        'Profit: $15 - $10 = $5.', 'Margin divides by price: $5 / $15 = 0.333.', 'Gross margin = 33.3 percent (the markup is 50 percent).'],
    "Break-even comes out to 53.9 units. How many must you sell?": [
        'You cannot sell part of a unit.', 'Round up: 54.'],
}
