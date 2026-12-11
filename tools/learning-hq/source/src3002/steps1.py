# Worked, step-by-step solutions for money math questions, matched to questions by their exact text.
# merge.py attaches each list to the question as "steps". Keep each step short: one move per step.
STEPS = {
    'Monthly income is $2,400 and expenses are $2,550. What is the monthly cash flow?': [
        'Cash flow = income - expenses.',
        '$2,400 - $2,550 = -$150.',
        'The minus sign means negative cash flow: $150 more goes out than comes in.',
    ],
    'Assets total $12,000 and liabilities total $15,500. What is net worth?': [
        'Net worth = assets - liabilities.',
        '$12,000 - $15,500 = -$3,500.',
    ],
    'Car registration ($120), insurance ($600) and holiday gifts ($480) are due once a year. How much should go into a sinking fund each month?': [
        'Add the yearly costs: $120 + $600 + $480 = $1,200.',
        'Divide by 12 months: $1,200 / 12 = $100 a month.',
    ],
    'Take-home pay is $3,000. Under the 50/30/20 guideline, how much goes to savings and extra debt payments?': [
        'Savings and extra debt payments get 20 percent.',
        '$3,000 x 0.20 = $600.',
    ],
    'Job A pays $2,000 more a year in salary than Job B. Job B adds a $3,000 retirement match and $1,800 more toward health insurance. Which offers more total compensation, counting only these items?': [
        "Add Job B's extra benefits: $3,000 + $1,800 = $4,800.",
        "Subtract Job A's salary advantage: $4,800 - $2,000 = $2,800.",
        'Job B is worth $2,800 more.',
    ],
    'An hourly worker earns $16 an hour and works 44 hours in a week. With time and a half for overtime, what is the gross pay?': [
        'Regular pay: 40 x $16 = $640.',
        'Overtime rate: $16 x 1.5 = $24 an hour.',
        'Overtime pay: 4 x $24 = $96.',
        'Total: $640 + $96 = $736.',
    ],
    'An account charges a $10 monthly fee. What is the yearly cost?': [
        '$10 x 12 months = $120.',
    ],
    'Essential monthly expenses are $2,200. What is a three-month emergency fund target?': [
        '3 x $2,200 = $6,600.',
    ],
    'You need $1,800 in 9 months. What monthly amount is needed, ignoring interest?': [
        'Monthly amount = goal / months.',
        '$1,800 / 9 = $200.',
    ],
    '$2,000 earns 5 percent interest compounded yearly. What is the balance after 2 years?': [
        'Year 1: $2,000 x 1.05 = $2,100.',
        'Year 2: $2,100 x 1.05 = $2,205.',
        'The extra $5 compared with simple interest is interest earned on interest.',
    ],
    'Using the rule of 72, about how long does money take to double at 8 percent?': [
        'Years to double = 72 / rate.',
        '72 / 8 = 9 years.',
    ],
    'Savings earn 1 percent while inflation is 3 percent. What is the approximate real return?': [
        'Real return = nominal rate - inflation.',
        '1 - 3 = -2 percent.',
    ],
    'A 24-ounce box costs $3.60 and a 16-ounce box costs $2.56. Which has the lower unit price?': [
        'Unit price = price / ounces.',
        '24-ounce box: $3.60 / 24 = $0.15 an ounce.',
        '16-ounce box: $2.56 / 16 = $0.16 an ounce.',
        'The 24-ounce box is cheaper per ounce.',
    ],
    'A card has a $1,500 limit and a $600 statement balance. What is its utilization?': [
        'Utilization = balance / limit.',
        '$600 / $1,500 = 0.40.',
        '0.40 = 40 percent.',
    ],
    'A payday loan charges $15 per $100 for two weeks. What is the fee on $300?': [
        'Count the hundreds: $300 / $100 = 3.',
        'Fee: 3 x $15 = $45.',
    ],
    'Estimate one month of interest on a $1,800 card balance at 20 percent APR.': [
        'Yearly interest: $1,800 x 0.20 = $360.',
        'One month: $360 / 12 = $30.',
    ],
    'Monthly debt payments are $900 and gross monthly income is $4,500. What is the debt-to-income ratio?': [
        'Debt-to-income = debt payments / gross income.',
        '$900 / $4,500 = 0.20 = 20 percent.',
    ],
    'What is the Social Security tax on a $1,000 paycheck?': [
        'Social Security rate: 6.2 percent = 0.062.',
        '$1,000 x 0.062 = $62.00.',
    ],
    'What is the Medicare tax on a $2,400 monthly paycheck?': [
        'Medicare rate: 1.45 percent = 0.0145.',
        '$2,400 x 0.0145 = $34.80.',
    ],
    'For 2026, a single filer has $30,000 of wages and takes the $16,100 standard deduction. What is taxable income?': [
        'Taxable income = income - standard deduction.',
        '$30,000 - $16,100 = $13,900.',
    ],
    'Using 2026 single brackets (10% to $12,400, then 12%), what is the tax on $13,900 of taxable income?': [
        'First slice: 10% x $12,400 = $1,240.',
        'Amount above $12,400: $13,900 - $12,400 = $1,500.',
        'Second slice: 12% x $1,500 = $180.',
        'Total tax: $1,240 + $180 = $1,420.',
    ],
    'Your return shows $2,750 of tax, and $3,100 was withheld. What is the result?': [
        'Compare withholding with tax: $3,100 - $2,750 = $350.',
        'Withholding is larger, so the $350 comes back as a refund.',
    ],
    'A plan has a $1,500 deductible and 20 percent coinsurance. A covered bill is $4,000. What do you pay, if the out-of-pocket maximum is not reached?': [
        'You pay the deductible first: $1,500.',
        'Amount left: $4,000 - $1,500 = $2,500.',
        'Your coinsurance: 20% x $2,500 = $500.',
        'Total: $1,500 + $500 = $2,000.',
    ],
    'Salary is $40,000. The employer matches 50 percent of contributions up to 6 percent of pay. You contribute 6 percent. What is the yearly match?': [
        'Your contribution: 6% x $40,000 = $2,400.',
        'Match: 50% x $2,400 = $1,200.',
    ],
    'A fund has a 0.20 percent expense ratio. What is the yearly cost on $15,000?': [
        '0.20 percent = 0.002.',
        '$15,000 x 0.002 = $30.',
    ],
    'You need $10,800 for a home down payment in 3 years. How much must you save monthly, ignoring interest?': [
        'Months: 3 x 12 = 36.',
        '$10,800 / 36 = $300 a month.',
    ],
    'A renters policy has a $500 deductible. A covered theft costs $1,900. How much does the insurer pay?': [
        'Insurer pays the loss minus your deductible.',
        '$1,900 - $500 = $1,400.',
    ],
    'Assets are $9,000 and liabilities are $6,500. What is net worth?': [
        'Net worth = assets - liabilities.',
        '$9,000 - $6,500 = $2,500.',
    ],
    'Essential monthly expenses are $1,800. What is a three-month emergency fund target?': [
        '3 x $1,800 = $5,400.',
    ],
    '$1,000 earns 10 percent compounded yearly. What is the balance after 2 years?': [
        'Year 1: $1,000 x 1.10 = $1,100.',
        'Year 2: $1,100 x 1.10 = $1,210.',
    ],
    'Savings earn 2 percent while inflation is 4 percent. The real return is about': [
        'Real return = nominal rate - inflation.',
        '2 - 4 = -2 percent.',
    ],
    'A $90 coat worn 60 times costs how much per wear?': [
        'Cost per use = price / uses.',
        '$90 / 60 = $1.50.',
    ],
    'Cards: $300 of $1,000 and $0 of $2,000. What is the overall utilization?': [
        'Total balances: $300 + $0 = $300.',
        'Total limits: $1,000 + $2,000 = $3,000.',
        '$300 / $3,000 = 0.10 = 10 percent.',
    ],
    'Gross biweekly pay is $2,000. What is the Medicare tax?': [
        '$2,000 x 0.0145 = $29.00.',
    ],
    'Under the 50/30/20 guideline, how much of $2,500 take-home pay goes to wants?': [
        'Wants get 30 percent.',
        '$2,500 x 0.30 = $750.',
    ],
}
