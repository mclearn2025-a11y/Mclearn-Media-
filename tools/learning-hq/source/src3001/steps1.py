# Worked, step-by-step solutions for money math questions, matched to questions by their exact text.
# merge.py attaches each list to the question as "steps". Keep each step short: one move per step.
STEPS = {
    'A 40-ounce box costs $6.00 and a 25-ounce box costs $4.25. Which has the lower unit price?': [
        'Unit price = price / ounces.', '40-ounce box: $6.00 / 40 = $0.15 an ounce.', '25-ounce box: $4.25 / 25 = $0.17 an ounce.', 'The 40-ounce box is cheaper per ounce.'],
    'Occasional costs total $1,440 a year. What should go into the sinking fund each month?': [
        'Divide the yearly total by 12 months.', '$1,440 / 12 = $120 a month.'],
    'Jalen earns $15 an hour and works 30 hours a week. What is his gross weekly pay?': [
        'Gross pay = hours x hourly rate.', '30 x $15 = $450.'],
    '$1,000 earns 3 percent simple interest for 4 years. How much interest?': [
        'Simple interest = principal x rate x time.', '$1,000 x 0.03 = $30 a year.', '$30 x 4 years = $120.'],
    'You save $250 a month (including retirement) from a $2,500 gross monthly income. Your savings rate is': [
        'Savings rate = amount saved / income.', '$250 / $2,500 = 0.10.', '0.10 = 10 percent.'],
    'A health plan has a $1,000 deductible and 20 percent coinsurance. A covered bill is $3,000 and the deductible has not been met. What do you pay?': [
        'You pay the deductible first: $1,000.', 'Amount left: $3,000 - $1,000 = $2,000.', 'Your coinsurance: 20% x $2,000 = $400.', 'Total: $1,000 + $400 = $1,400.'],
    'Beginning balance $520, deposits $1,200, withdrawals $1,050, fees $10. What is the ending balance?': [
        'Add deposits: $520 + $1,200 = $1,720.', 'Subtract withdrawals: $1,720 - $1,050 = $670.', 'Subtract fees: $670 - $10 = $660.'],
    "A server's monthly take-home pay was $1,800, $2,500, $2,100 and $1,700 in four normal months. What baseline should needs be planned on?": [
        'On uneven income, plan needs on a low but realistic month.', 'The lowest normal month is $1,700.', 'Use $1,700 as the baseline; assign anything above it when it arrives.'],
    'While tracking spending, you find a $12 monthly app you never use. Canceling it saves how much a year?': [
        '$12 x 12 months = $144 a year.'],
    'You planned $150 for gas and spent $120. The variance is': [
        'Variance = planned - actual.', '$150 - $120 = +$30 (under plan).'],
    'A $60 pair of shoes is worn 150 times. What is the cost per use?': [
        'Cost per use = price / uses.', '$60 / 150 = $0.40, or 40 cents.'],
    'A household takes home $4,000 a month. Under the 50/30/20 guideline, about how much is for needs?': [
        'Needs get 50 percent.', '$4,000 x 0.50 = $2,000.'],
    'A 52-week savings challenge saves $1 in week 1 up to $52 in week 52. The total is': [
        'Sum of 1 to n = n x (n + 1) / 2.', '52 x 53 / 2 = 2,756 / 2.', '= $1,378.'],
    'Using the rule of 72, money earning 4 percent doubles in about': [
        'Years to double = 72 / rate.', '72 / 4 = 18 years.'],
    'You need $900 in 6 months for a laptop. How much must you save each month?': [
        'Monthly amount = goal / months.', '$900 / 6 = $150.'],
    '$1,000 at 10 percent compounded yearly for 2 years grows to': [
        'Year 1: $1,000 x 1.10 = $1,100.', 'Year 2: $1,100 x 1.10 = $1,210.'],
    'A $75 fee on a $500 two-week payday loan equals an APR of about': [
        'Fee as a share of the loan: $75 / $500 = 0.15 for 14 days.', 'Per day: 0.15 / 14 = about 0.0107.', 'Per year: 0.0107 x 365 = about 3.91.', '= about 391 percent APR.'],
    'Monthly debt payments are $900 and gross monthly income is $3,000. What is the debt-to-income ratio?': [
        'Debt-to-income = debt payments / gross income.', '$900 / $3,000 = 0.30 = 30 percent.'],
    'Credit card debt at 24 percent with no payments doubles in about': [
        'Years to double = 72 / rate.', '72 / 24 = 3 years.'],
    'Assets are $20,000 and liabilities are $8,500. What is net worth?': [
        'Net worth = assets - liabilities.', '$20,000 - $8,500 = $11,500.'],
    'Essential expenses are $1,500 a month. What is a six-month emergency fund?': [
        '6 x $1,500 = $9,000.'],
    'You need $1,200 in 8 months. How much must you save each month?': [
        'Monthly amount = goal / months.', '$1,200 / 8 = $150.'],
    "Maria's gross pay for a check is $900. What is the Social Security tax?": [
        'Social Security rate: 6.2 percent = 0.062.', '$900 x 0.062 = $55.80.'],
    'A $5 snack bought 4 days a week costs about how much per year?': [
        'Per week: $5 x 4 = $20.', 'Per year: $20 x 52 weeks = $1,040.'],
    'Car registration costs $96 once a year. How much should you set aside each month?': [
        '$96 / 12 months = $8 a month.'],
    'Under the 50/30/20 guideline, how much of $3,000 take-home pay goes to savings and extra debt payments?': [
        'Savings and extra debt payments get 20 percent.', '$3,000 x 0.20 = $600.'],
    'Holiday gifts cost $480 a year. What is the monthly sinking fund amount?': [
        '$480 / 12 months = $40 a month.'],
    "A rideshare driver's take-home pay over 4 normal months was $1,600, $2,300, $1,900 and $2,700. What baseline should needs be planned on?": [
        'On uneven income, plan needs on a low but realistic month.', 'The lowest normal month is $1,600.', 'Use $1,600 as the baseline so lean months are covered.'],
    'You planned $200 for groceries and spent $240. The variance is': [
        'Variance = planned - actual.', '$200 - $240 = -$40 (over plan).'],
    'An account has a $10 monthly fee. What does it cost per year if you cannot avoid the fee?': [
        '$10 x 12 months = $120 a year.'],
    'Beginning balance $300, deposits $900, withdrawals $850, fees $5. What is the ending balance?': [
        'Add deposits: $300 + $900 = $1,200.', 'Subtract withdrawals: $1,200 - $850 = $350.', 'Subtract fees: $350 - $5 = $345.'],
    'Essential expenses are $2,000 a month. What is a four-month emergency fund?': [
        '4 x $2,000 = $8,000.'],
    '$500 earns 6 percent simple interest for 2 years. How much interest is earned?': [
        'Simple interest = principal x rate x time.', '$500 x 0.06 = $30 a year.', '$30 x 2 years = $60.'],
    'Using the rule of 72, about how long does it take money to double at 8 percent?': [
        'Years to double = 72 / rate.', '72 / 8 = 9 years.'],
    'How much do you save in total with the 52-week challenge ($1, $2, ... up to $52)?': [
        'Sum of 1 to n = n x (n + 1) / 2.', '52 x 53 / 2 = 2,756 / 2.', '= $1,378.'],
    'A 24-ounce jar costs $3.60. What is the unit price?': [
        'Unit price = price / ounces.', '$3.60 / 24 = $0.15, or 15 cents an ounce.'],
    'A $50 fee on a $300 two-week payday loan equals an APR of about': [
        'Fee as a share of the loan: $50 / $300 = about 0.1667 for 14 days.', 'Per day: 0.1667 / 14 = about 0.0119.', 'Per year: 0.0119 x 365 = about 4.35.', '= about 435 percent APR.'],
    'A car policy has a $500 deductible. A covered repair costs $2,300. How much does the insurer pay?': [
        'Insurer pays the loss minus your deductible.', '$2,300 - $500 = $1,800.'],
    'Assets total $12,000 and liabilities total $15,000. What is net worth?': [
        'Net worth = assets - liabilities.', '$12,000 - $15,000 = -$3,000.'],
    'Monthly debt payments are $600 and gross monthly income is $4,000. What is the debt-to-income ratio?': [
        'Debt-to-income = debt payments / gross income.', '$600 / $4,000 = 0.15 = 15 percent.'],
    'Upfront move-in costs total $1,800 and you have 6 months. How much should you save each month?': [
        'Monthly amount = goal / months.', '$1,800 / 6 = $300.'],
}
