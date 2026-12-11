# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Money Foundations and Budgeting'
Q = [
('Monthly income is $2,400 and expenses are $2,550. What is the monthly cash flow?', ['-$150 (negative)', '$150 (positive)', '$4,950', '$0'], 0, 'Cash flow = income - expenses = $2,400 - $2,550 = -$150.'),
('Assets total $12,000 and liabilities total $15,500. What is net worth?', ['-$3,500', '$3,500', '$27,500', '$12,000'], 0, 'Net worth = assets - liabilities = $12,000 - $15,500 = -$3,500.'),
('Which is an example of present bias?', ['Spending $40 today instead of saving it for a goal you care about more', 'Comparing three prices before buying', 'Setting an automatic transfer to savings', 'Checking a credit report once a year'], 0, 'Present bias means valuing a reward now more than a larger reward later.'),
('Treating a tax refund as free money to spend, while budgeting paychecks carefully, is called', ['Mental accounting', 'Loss aversion', 'Anchoring', 'Diversification'], 0, 'Mental accounting treats money differently depending on its source or label.'),
('Which pay amount should a budget be built on?', ['Take-home (net) pay', 'Gross pay', 'The highest month of the year', 'Hoped-for raises'], 0, 'Budget with take-home pay, the amount actually deposited.'),
('Car registration ($120), insurance ($600) and holiday gifts ($480) are due once a year. How much should go into a sinking fund each month?', ['$100', '$1,200', '$50', '$400'], 0, '$120 + $600 + $480 = $1,200 a year; $1,200 / 12 = $100 a month.'),
('Take-home pay is $3,000. Under the 50/30/20 guideline, how much goes to savings and extra debt payments?', ['$600', '$900', '$1,500', '$300'], 0, '20 percent of $3,000 = $600.'),
('In a zero-based budget, what equals zero?', ['Planned income minus planned uses, including saving', 'The savings account balance', 'Spending on wants', 'Checking account balance at month end'], 0, 'Every dollar of expected income is assigned a job, so income minus uses equals zero.'),
('Which expense is irregular?', ['A six-month car insurance premium', 'Monthly rent', 'Weekly groceries', 'A monthly phone bill'], 0, 'Irregular expenses come once or a few times a year and are planned with a sinking fund.'),
('Job A pays $2,000 more a year in salary than Job B. Job B adds a $3,000 retirement match and $1,800 more toward health insurance. Which offers more total compensation, counting only these items?', ['Job B, by $2,800', 'Job A, by $2,000', 'They are equal', 'Job B, by $4,800'], 0, 'Job B: $3,000 + $1,800 = $4,800 in benefits; $4,800 - $2,000 = $2,800 more.'),
('Under federal law, most hourly workers who work more than 40 hours in a week must be paid', ['Time and a half for the extra hours', 'Their regular rate only', 'Double time for all hours', 'Nothing extra'], 0, 'Overtime under federal law is generally 1.5 times the regular rate for hours over 40.'),
('An hourly worker earns $16 an hour and works 44 hours in a week. With time and a half for overtime, what is the gross pay?', ['$736', '$704', '$768', '$640'], 0, '40 x $16 = $640; 4 x $24 = $96; $640 + $96 = $736.'),
]
CAT2 = 'Banking, Saving and Financial Services'
Q2 = [
('Which of these is covered by FDIC insurance?', ['A certificate of deposit at an FDIC-insured bank', 'A stock fund bought through a bank', 'Crypto held in an app', 'An annuity'], 0, 'FDIC insurance covers deposits such as checking, savings, money market deposit accounts and CDs.'),
('What does SIPC protect?', ['Customer assets that are missing when a member brokerage fails, up to limits', 'Losses when stock prices fall', 'Bank deposits', 'All payment app balances'], 0, 'SIPC covers up to $500,000, including $250,000 cash, when a member firm fails and assets are missing.'),
('An account charges a $10 monthly fee. What is the yearly cost?', ['$120', '$10', '$100', '$1,200'], 0, '$10 x 12 = $120.'),
('You report a lost debit card within two business days, after $300 of unauthorized charges. What is your maximum liability under federal rules?', ['$50', '$0 in every case', '$500', '$300'], 0, 'Reporting within two business days limits liability to $50.'),
('Essential monthly expenses are $2,200. What is a three-month emergency fund target?', ['$6,600', '$2,200', '$4,400', '$13,200'], 0, '3 x $2,200 = $6,600.'),
('Which cost is a true emergency fund expense?', ['An urgent car repair needed to get to work', 'Holiday gifts', 'A concert ticket sale', 'Yearly car registration'], 0, 'Emergency funds are for costs that are necessary, urgent and unexpected.'),
('You need $1,800 in 9 months. What monthly amount is needed, ignoring interest?', ['$200', '$180', '$225', '$150'], 0, '$1,800 / 9 = $200.'),
('$2,000 earns 5 percent interest compounded yearly. What is the balance after 2 years?', ['$2,205', '$2,200', '$2,100', '$2,500'], 0, '$2,000 x 1.05 = $2,100; $2,100 x 1.05 = $2,205.'),
('Using the rule of 72, about how long does money take to double at 8 percent?', ['9 years', '8 years', '12 years', '72 years'], 0, '72 / 8 = 9 years.'),
('Savings earn 1 percent while inflation is 3 percent. What is the approximate real return?', ['-2 percent', '4 percent', '2 percent', '1 percent'], 0, 'Real return is about nominal rate minus inflation: 1 - 3 = -2 percent.'),
('A 24-ounce box costs $3.60 and a 16-ounce box costs $2.56. Which has the lower unit price?', ['The 24-ounce box, at 15 cents an ounce', 'The 16-ounce box, at 16 cents an ounce', 'They cost the same per ounce', 'The 24-ounce box, at 10 cents an ounce'], 0, '$3.60 / 24 = $0.15; $2.56 / 16 = $0.16.'),
("A store card offers 'no interest for 12 months' with deferred interest. If $100 is still owed at month 12, what can happen?", ['Interest may be charged back to the purchase date on the original amount', 'Nothing; the promo protects you', 'The $100 is forgiven', 'Interest starts only on the $100 from that day'], 0, 'With deferred interest, missing the payoff deadline can trigger all interest from the purchase date.'),
]
CAT3 = 'Credit and Borrowing'
Q3 = [
('Which is the official site for free credit reports from all three bureaus?', ['AnnualCreditReport.com', 'Any site advertising free scores', "A credit repair company's site", 'A social media ad'], 0, 'AnnualCreditReport.com is authorized under federal law.'),
('Which factor carries the most weight in FICO scores?', ['Payment history', 'Credit mix', 'New credit', 'Income'], 0, 'Payment history is about 35 percent of FICO scores.'),
('A card has a $1,500 limit and a $600 statement balance. What is its utilization?', ['40 percent', '25 percent', '60 percent', '4 percent'], 0, '$600 / $1,500 = 0.40 = 40 percent.'),
('You pay your card in full each month, but a high balance shows on your credit report. The most likely reason is', ['The issuer reports the statement balance before your payment arrives', 'Paying in full hurts scores', 'Your report is always wrong', 'Credit limits are reported as balances'], 0, 'Issuers usually report the balance on the statement closing date.'),
('Which is true about APR?', ['It must be disclosed before you sign but may not include every fee, such as late fees', 'It always includes every possible fee', 'It is the monthly payment', 'It applies only to savings accounts'], 0, 'Truth in Lending requires APR disclosure; what it includes depends on the product.'),
('A $15,000 car loan at 7 percent has a 36-month and a 72-month option. Which is true?', ['The 72-month loan has a lower payment and more total interest', 'The 72-month loan costs less in total', 'Both cost the same in total', 'The 36-month loan has the lower payment'], 0, 'About $463 vs $256 a month; about $1,670 vs $3,410 in interest.'),
('Debts: $800 at 22 percent, $300 at 12 percent, $5,000 at 5 percent. Which gets extra money first under the avalanche method?', ['The $800 debt at 22 percent', 'The $300 debt at 12 percent', 'The $5,000 debt at 5 percent', 'All equally'], 0, 'Avalanche pays the highest interest rate first.'),
('A payday loan charges $15 per $100 for two weeks. What is the fee on $300?', ['$45', '$15', '$30', '$4.50'], 0, '$300 / $100 = 3; 3 x $15 = $45.'),
('Estimate one month of interest on a $1,800 card balance at 20 percent APR.', ['$30', '$360', '$36', '$300'], 0, '$1,800 x 0.20 / 12 = $30.'),
('How can you avoid interest on new credit card purchases?', ['Pay the full statement balance by the due date each month', 'Pay only the minimum on time', 'Take a cash advance to pay the bill', 'Pay a few days late'], 0, 'Paying in full keeps the grace period.'),
('A company promises to remove accurate late payments from your report for a fee. This is', ['A red flag, because accurate information cannot legally be removed', 'A standard legal service', 'Required by the FDCPA', 'Free under federal law'], 0, 'Disputing errors is free; accurate negatives remain for the legal period.'),
('Monthly debt payments are $900 and gross monthly income is $4,500. What is the debt-to-income ratio?', ['20 percent', '5 percent', '25 percent', '50 percent'], 0, '$900 / $4,500 = 0.20 = 20 percent.'),
]
