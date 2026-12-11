# Worked, step-by-step solutions for money math questions, matched to questions by their exact text.
# merge.py attaches each list to the question as "steps". Keep each step short: one move per step.
STEPS = {
    'Cards: $600 of a $2,000 limit and $200 of a $2,000 limit. What is overall utilization?': [
        'Total balances: $600 + $200 = $800.', 'Total limits: $2,000 + $2,000 = $4,000.', '$800 / $4,000 = 0.20 = 20 percent.'],
    'You close a no-balance card with a $4,000 limit. Your other card shows $1,200 of a $4,000 limit. What happens to overall utilization?': [
        'Before: $1,200 / ($4,000 + $4,000) = $1,200 / $8,000 = 15 percent.', 'After closing, only one limit remains: $1,200 / $4,000 = 30 percent.', 'Utilization doubles from 15 to 30 percent.'],
    'A secured card has a $400 limit. What statement balance keeps utilization at 10 percent?': [
        '10 percent = 0.10.', '$400 x 0.10 = $40.'],
    'A credit-builder loan of $500 has 12 payments of $44. What is the total cost of borrowing?': [
        'Total paid: 12 x $44 = $528.', 'Cost: $528 - $500 = $28.'],
    'A card with a $2,000 limit closes on the 15th. You spent $500. How much should you pay before the 15th to report a 10 percent balance?': [
        'Target balance: 10% x $2,000 = $200.', 'Payment needed: $500 - $200 = $300.'],
    'What is the daily periodic rate on a 18.25 percent APR (365 days)?': [
        'Daily rate = APR / 365.', '0.1825 / 365 = 0.0005.', '0.0005 = 0.05 percent a day.'],
    'Estimate one month of interest on $2,400 at 21 percent APR.': [
        'Yearly interest: $2,400 x 0.21 = $504.', 'One month: $504 / 12 = $42.'],
    'You transfer $3,000 with a 3 percent fee to a 0 percent card for 15 months. What monthly payment clears it in time?': [
        'Fee: $3,000 x 0.03 = $90.', 'New balance: $3,000 + $90 = $3,090.', 'Monthly payment: $3,090 / 15 = $206.'],
    'A $300 cash advance has a fee of 5 percent or $10, whichever is greater. What is the fee?': [
        '5 percent of $300: $300 x 0.05 = $15.', 'Compare with $10: $15 is greater.', 'Fee = $15.'],
    'A $9,000 loan has a 5 percent origination fee subtracted from the proceeds. How much do you receive?': [
        'Fee: $9,000 x 0.05 = $450.', 'Proceeds: $9,000 - $450 = $8,550.', 'You still owe the full $9,000.'],
    'A loan balance is $12,000 at 6 percent APR. How much of the next payment is interest?': [
        'Monthly interest = balance x rate / 12.', '$12,000 x 0.06 = $720 a year.', '$720 / 12 = $60.'],
    'You owe $16,000 on a car worth $13,000. What is your negative equity?': [
        'Negative equity = amount owed - value.', '$16,000 - $13,000 = $3,000.'],
    'One discount point costs $2,000 and saves $40 a month. What is the break-even time?': [
        'Break-even = cost / monthly savings.', '$2,000 / $40 = 50 months.', '50 months is about 4 years and 2 months.'],
    'A payday loan charges $15 per $100 for 14 days. About what is the APR?': [
        'Fee rate for 14 days: $15 / $100 = 0.15.', 'Per day: 0.15 / 14 = about 0.0107.', 'Per year: 0.0107 x 365 = about 3.91.', '= about 391 percent APR.'],
    'Gross monthly income is $4,000. Debt payments total $1,200. What is the debt-to-income ratio?': [
        'Debt-to-income = debt payments / gross income.', '$1,200 / $4,000 = 0.30 = 30 percent.'],
    'Your cards average 24 percent on $6,000. A consolidation loan offers 11 percent. About how much interest is saved in the first year if the balance stays near $6,000?': [
        'Card interest: $6,000 x 0.24 = $1,440.', 'Loan interest: $6,000 x 0.11 = $660.', 'Savings: $1,440 - $660 = about $780.'],
    'A card balance of $4,000 moves from 27 percent APR to a hardship rate of 9 percent. About how much interest is saved in one year if the balance stays near $4,000?': [
        'At 27 percent: $4,000 x 0.27 = $1,080.', 'At 9 percent: $4,000 x 0.09 = $360.', 'Savings: $1,080 - $360 = $720.'],
    'A settlement company charges 20 percent of $10,000 enrolled and settles the debt for $5,000. What is the total paid before taxes?': [
        'Fee: $10,000 x 0.20 = $2,000.', 'Total: $5,000 + $2,000 = $7,000.'],
    'Weekly disposable earnings are $500. Under federal limits, what is the most that can be garnished for a consumer debt?': [
        '25 percent of disposable earnings: $500 x 0.25 = $125.', 'Amount above 30 x $7.25 ($217.50): $500 - $217.50 = $282.50.', 'The limit is the lesser: $125.'],
    'Weekly disposable earnings are $240. What is the most that can be garnished for a consumer debt?': [
        '25 percent: $240 x 0.25 = $60.', 'Amount above $217.50: $240 - $217.50 = $22.50.', 'The limit is the lesser: $22.50.'],
    'A credit repair company charges $79 a month for 9 months. What is the total?': [
        '$79 x 9 = $711.', 'Disputing errors yourself costs nothing.'],
    'Estimate one month of interest on $3,000 at 20 percent APR.': [
        'Yearly interest: $3,000 x 0.20 = $600.', 'One month: $600 / 12 = $50.'],
}
