# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'Monthly income is $2,400 and expenses are $2,550. What is the monthly cash flow?': {
  '$150 (positive)': 'Expenses are larger than income, so the difference is negative.',
  '$4,950': 'That adds income and expenses instead of subtracting.',
  '$0': 'Cash flow is zero only when income equals expenses.',
},
'Assets total $12,000 and liabilities total $15,500. What is net worth?': {
  '$3,500': 'Liabilities are larger, so net worth is negative.',
  '$27,500': 'That adds assets and liabilities instead of subtracting.',
  '$12,000': 'That ignores liabilities.',
},
'Which is an example of present bias?': {
  'Comparing three prices before buying': 'Comparison shopping is a careful, future-minded habit.',
  'Setting an automatic transfer to savings': 'Automatic saving is a strategy that counters present bias.',
  'Checking a credit report once a year': 'That is a protective habit, not a bias.',
},
'Treating a tax refund as free money to spend, while budgeting paychecks carefully, is called': {
  'Loss aversion': 'Loss aversion is feeling losses more strongly than gains.',
  'Anchoring': 'Anchoring is being swayed by the first number you see.',
  'Diversification': 'Diversification is an investing idea about spreading risk.',
},
'Which pay amount should a budget be built on?': {
  'Gross pay': 'Gross pay includes taxes and deductions that never reach your account.',
  'The highest month of the year': 'Planning on the best month leaves gaps in normal months.',
  'Hoped-for raises': 'Budgets should use income you can count on.',
},
'Car registration ($120), insurance ($600) and holiday gifts ($480) are due once a year. How much should go into a sinking fund each month?': {
  '$1,200': 'That is the yearly total, not the monthly amount.',
  '$50': 'That covers only half of the $1,200 yearly total.',
  '$400': 'That divides by three bills instead of twelve months.',
},
'Take-home pay is $3,000. Under the 50/30/20 guideline, how much goes to savings and extra debt payments?': {
  '$900': 'That is the 30 percent share for wants.',
  '$1,500': 'That is the 50 percent share for needs.',
  '$300': 'That is 10 percent, not 20 percent.',
},
'In a zero-based budget, what equals zero?': {
  'The savings account balance': 'Zero-based does not mean having no savings.',
  'Spending on wants': 'Wants can be included on purpose.',
  'Checking account balance at month end': 'It is about the plan; it does not require an empty account.',
},
'Which expense is irregular?': {
  'Monthly rent': 'Rent is a fixed monthly expense.',
  'Weekly groceries': 'Groceries are a regular variable expense.',
  'A monthly phone bill': 'That is a regular monthly bill.',
},
'Job A pays $2,000 more a year in salary than Job B. Job B adds a $3,000 retirement match and $1,800 more toward health insurance. Which offers more total compensation, counting only these items?': {
  'Job A, by $2,000': 'That ignores $4,800 of benefits in Job B.',
  'They are equal': "Job B's benefits exceed the salary difference.",
  'Job B, by $4,800': "That forgets Job A's $2,000 salary advantage.",
},
'Under federal law, most hourly workers who work more than 40 hours in a week must be paid': {
  'Their regular rate only': 'Federal law requires overtime pay for most hourly workers.',
  'Double time for all hours': 'Overtime applies only to hours over 40, at one and a half times the rate.',
  'Nothing extra': 'Overtime pay is required for most hourly jobs.',
},
'An hourly worker earns $16 an hour and works 44 hours in a week. With time and a half for overtime, what is the gross pay?': {
  '$704': 'That pays all 44 hours at the regular rate.',
  '$768': 'That pays the 4 overtime hours at double time.',
  '$640': 'That counts only 40 hours.',
},
'Which of these is covered by FDIC insurance?': {
  'A stock fund bought through a bank': 'Investments are not deposits, even when sold at a bank.',
  'Crypto held in an app': 'Crypto assets are not FDIC-insured.',
  'An annuity': 'Annuities are insurance products, not deposits.',
},
'What does SIPC protect?': {
  'Losses when stock prices fall': 'SIPC does not cover market losses.',
  'Bank deposits': 'Bank deposits are covered by the FDIC.',
  'All payment app balances': 'Payment apps are not SIPC members by default.',
},
'An account charges a $10 monthly fee. What is the yearly cost?': {
  '$10': 'That is one month.',
  '$100': 'That counts only 10 months.',
  '$1,200': 'That multiplies by 120 instead of 12.',
},
'You report a lost debit card within two business days, after $300 of unauthorized charges. What is your maximum liability under federal rules?': {
  '$0 in every case': '$0 applies if you report before any use; here charges already happened.',
  '$500': 'The $500 cap applies to later reports.',
  '$300': 'Prompt reporting limits the loss to $50.',
},
'Essential monthly expenses are $2,200. What is a three-month emergency fund target?': {
  '$2,200': 'That is one month.',
  '$4,400': 'That is two months.',
  '$13,200': 'That is six months.',
},
'Which cost is a true emergency fund expense?': {
  'Holiday gifts': 'Holidays are predictable; use a sinking fund.',
  'A concert ticket sale': 'That is a want, not an emergency.',
  'Yearly car registration': 'It is expected every year; use a sinking fund.',
},
'You need $1,800 in 9 months. What monthly amount is needed, ignoring interest?': {
  '$180': 'That would take 10 months.',
  '$225': 'That would take 8 months.',
  '$150': 'That would take 12 months.',
},
'$2,000 earns 5 percent interest compounded yearly. What is the balance after 2 years?': {
  '$2,200': 'That is simple interest; compounding adds interest on interest.',
  '$2,100': 'That is only one year.',
  '$2,500': 'That uses 25 percent total growth.',
},
'Using the rule of 72, about how long does money take to double at 8 percent?': {
  '8 years': 'That would require 9 percent.',
  '12 years': 'That would be 6 percent.',
  '72 years': 'Divide 72 by the rate.',
},
'Savings earn 1 percent while inflation is 3 percent. What is the approximate real return?': {
  '4 percent': 'Inflation is subtracted, not added.',
  '2 percent': 'The sign is wrong: prices rise faster than the balance.',
  '1 percent': 'That ignores inflation.',
},
'A 24-ounce box costs $3.60 and a 16-ounce box costs $2.56. Which has the lower unit price?': {
  'The 16-ounce box, at 16 cents an ounce': '16 cents is higher than 15 cents.',
  'They cost the same per ounce': '15 cents and 16 cents differ.',
  'The 24-ounce box, at 10 cents an ounce': '$3.60 / 24 is 15 cents, not 10 cents.',
},
"A store card offers 'no interest for 12 months' with deferred interest. If $100 is still owed at month 12, what can happen?": {
  'Nothing; the promo protects you': 'Deferred interest applies when the balance is not paid in full.',
  'The $100 is forgiven': 'Balances are not forgiven.',
  'Interest starts only on the $100 from that day': 'Deferred interest can reach back to the start.',
},
'Which is the official site for free credit reports from all three bureaus?': {
  'Any site advertising free scores': 'Many such sites sell services.',
  "A credit repair company's site": 'They are not the federal free-report source.',
  'A social media ad': 'Ads are not the authorized source.',
},
'Which factor carries the most weight in FICO scores?': {
  'Credit mix': 'Mix is about 10 percent.',
  'New credit': 'New credit is about 10 percent.',
  'Income': 'Income is not in credit reports.',
},
'A card has a $1,500 limit and a $600 statement balance. What is its utilization?': {
  '25 percent': 'That would be a $375 balance.',
  '60 percent': 'That reverses the balance and available credit.',
  '4 percent': 'That misplaces the decimal.',
},
'You pay your card in full each month, but a high balance shows on your credit report. The most likely reason is': {
  'Paying in full hurts scores': 'Paying in full is a strong habit.',
  'Your report is always wrong': 'This is normal reporting, not an error.',
  'Credit limits are reported as balances': 'Limits and balances are reported separately.',
},
'Which is true about APR?': {
  'It always includes every possible fee': 'Some charges, such as late fees, can fall outside it.',
  'It is the monthly payment': 'APR is a yearly rate, not a payment.',
  'It applies only to savings accounts': 'Savings use APY; APR is for borrowing.',
},
'A $15,000 car loan at 7 percent has a 36-month and a 72-month option. Which is true?': {
  'The 72-month loan costs less in total': 'More months of interest raise the total.',
  'Both cost the same in total': 'Term changes total interest.',
  'The 36-month loan has the lower payment': 'Shorter terms have higher payments.',
},
'Debts: $800 at 22 percent, $300 at 12 percent, $5,000 at 5 percent. Which gets extra money first under the avalanche method?': {
  'The $300 debt at 12 percent': 'That is the snowball choice (smallest balance).',
  'The $5,000 debt at 5 percent': 'That has the lowest rate.',
  'All equally': 'Avalanche targets one debt at a time.',
},
'A payday loan charges $15 per $100 for two weeks. What is the fee on $300?': {
  '$15': 'That is the fee on $100.',
  '$30': 'That is the fee on $200.',
  '$4.50': 'That misplaces the decimal.',
},
'Estimate one month of interest on a $1,800 card balance at 20 percent APR.': {
  '$360': 'That is a full year of interest.',
  '$36': 'That uses 24 percent instead of 20 percent.',
  '$300': 'That divides by too few months.',
},
'How can you avoid interest on new credit card purchases?': {
  'Pay only the minimum on time': 'A carried balance is charged interest.',
  'Take a cash advance to pay the bill': 'Cash advances charge fees and immediate interest.',
  'Pay a few days late': 'Late payments add fees and may raise the rate.',
},
'A company promises to remove accurate late payments from your report for a fee. This is': {
  'A standard legal service': 'Accurate, timely information stays on reports.',
  'Required by the FDCPA': 'The FDCPA covers debt collectors, not credit repair.',
  'Free under federal law': 'The offer is paid and misleading.',
},
'Monthly debt payments are $900 and gross monthly income is $4,500. What is the debt-to-income ratio?': {
  '5 percent': 'That divides the wrong way and misplaces the decimal.',
  '25 percent': 'That would be $1,125 of payments.',
  '50 percent': 'That would be $2,250 of payments.',
},
}
