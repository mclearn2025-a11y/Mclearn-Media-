# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Money, goals and your paycheck'
Q = [
('Which of these is earned income?', ['Wages from a part-time job', 'Interest from a savings account', 'A birthday gift', 'A tax refund'], 0, 'Earned income comes from work: wages, salary, tips, commissions and self-employment.'),
('Which expense is a need rather than a want?', ['Basic groceries', 'A premium streaming service', 'Concert tickets', 'Name-brand sneakers when basic shoes would work'], 0, 'Needs are required for basic living and earning income, such as food, shelter and transportation to work.'),
('You choose to work an extra shift instead of going to a game with friends. The game you gave up is your', ['Opportunity cost', 'Net pay', 'Fixed expense', 'Interest'], 0, 'Opportunity cost is the value of the next best choice you give up.'),
('Spending that rises every time income rises is called', ['Lifestyle creep', 'Compound interest', 'A sinking fund', 'Opportunity cost'], 0, 'Lifestyle creep keeps a higher income from ever feeling like more.'),
('Which goal is a medium-term goal?', ['Saving a car down payment over three years', 'Buying lunch tomorrow', 'Saving for retirement in 40 years', "Paying this month's phone bill"], 0, 'Medium-term goals take about one to five years.'),
('You need $900 in 6 months for a laptop. How much must you save each month?', ['$150', '$90', '$180', '$54'], 0, '$900 divided by 6 months is $150 a month.'),
('What does the T in a SMART goal stand for?', ['Time-bound', 'Tracked', 'Taxable', 'Total'], 0, 'A SMART goal has a deadline.'),
('Jalen earns $15 an hour and works 30 hours a week. What is his gross weekly pay?', ['$450', '$345', '$405', '$500'], 0, 'Gross pay = 30 hours x $15 = $450.'),
('Which tax is 1.45 percent of all wages?', ['Medicare tax', 'Social Security tax', 'Mississippi income tax', 'Sales tax'], 0, 'Medicare tax is 1.45 percent of wages, matched by the employer.'),
('Which form does your employer send after the year ends showing your wages and taxes withheld?', ['Form W-2', 'Form W-4', 'Form I-9', 'Form 1040'], 0, 'Employers send Form W-2 after the year ends; you need it to file taxes.'),
('While tracking spending, you find a $12 monthly app you never use. Canceling it saves how much a year?', ['$144', '$12', '$120', '$1,440'], 0, '$12 x 12 months = $144 a year.'),
('What is the main purpose of tracking spending for a month?', ['To see where money really goes before building a budget', 'To feel guilty about purchases', 'To raise your credit score', 'To lower your taxes'], 0, 'Tracking shows the real picture that a good budget is built on.'),
]
CAT2 = 'Building a budget'
Q2 = [
('A household takes home $4,000 a month. Under the 50/30/20 guideline, about how much is for needs?', ['$2,000', '$1,200', '$800', '$4,000'], 0, '50 percent of $4,000 is $2,000.'),
('In a zero-based budget, savings counts as', ['A job for some of your dollars, just like rent', 'Money left over after spending', 'Something to skip', 'Part of gross pay only'], 0, 'Every dollar gets a job, including savings and extra debt payments.'),
('HUD considers a household cost-burdened when housing costs are more than', ['30 percent of income', '10 percent of income', '50 percent of income', '75 percent of income'], 0, "HUD's cost-burden measure is housing costs above 30 percent of income."),
('Which budget method uses cash or separate buckets for each category and stops when one is empty?', ['The envelope method', 'The 50/30/20 guideline', 'Pay yourself first', 'Gross-pay budgeting'], 0, 'The envelope method limits each category to its cash or bucket.'),
('Which is an occasional (periodic) expense?', ['A six-month car insurance premium', 'Weekly groceries', 'Monthly rent', 'A daily coffee'], 0, 'Costs that come once or twice a year are occasional expenses.'),
('Occasional costs total $1,440 a year. What should go into the sinking fund each month?', ['$120', '$144', '$100', '$1,440'], 0, '$1,440 / 12 = $120 a month.'),
('Utility budget billing works by', ["Averaging the year's costs into equal monthly payments", 'Making electricity free in summer', 'Charging only in winter', 'Lowering your total usage automatically'], 0, 'Budget billing makes bills predictable; usage is still paid for.'),
("A server's monthly take-home pay was $1,800, $2,500, $2,100 and $1,700 in four normal months. What baseline should needs be planned on?", ['$1,700', '$2,500', '$2,025', '$8,100'], 0, 'Plan needs on a low but realistic month.'),
('What is an income buffer?', ['A holding account that receives uneven income and pays you a steady amount', 'A credit card used in slow months', 'A payday loan', 'A tax refund'], 0, 'A buffer smooths uneven income into a steady paycheck.'),
('About what share of most net self-employment earnings goes to self-employment tax?', ['About 15.3 percent', 'About 7.65 percent', 'About 2 percent', 'Nothing; gig work is tax-free'], 0, 'Self-employment tax covers Social Security and Medicare at about 15.3 percent of most net earnings.'),
('You planned $150 for gas and spent $120. The variance is', ['+$30', '-$30', '$120', '$270'], 0, '$150 planned - $120 actual = $30 under plan.'),
('You consistently overspend on groceries by $50 even with careful shopping. The best fix is to', ['Raise the grocery amount and lower another category', 'Keep the same unrealistic plan', 'Stop tracking groceries', 'Put groceries on a credit card every month'], 0, 'Budgets should reflect real costs; move money from another category on purpose.'),
]
CAT3 = 'Banking and payments'
Q3 = [
('FDIC insurance covers deposits up to', ['$250,000 per depositor, per insured bank, per ownership category', '$25,000 per account', '$1 million per person at all banks combined', 'Any amount, with no limit'], 0, 'The standard FDIC amount is $250,000 per depositor, per insured bank, per ownership category.'),
('Which agency insures deposits at credit unions?', ['The NCUA', 'The FDIC', 'The SEC', 'The IRS'], 0, 'The National Credit Union Administration insures credit union deposits.'),
('Which of these is NOT covered by FDIC insurance, even if bought at a bank?', ['A mutual fund', 'A checking account', 'A certificate of deposit', 'A money market deposit account'], 0, 'Investments such as mutual funds, stocks and bonds are not FDIC insured.'),
('A report from ChexSystems shows', ['Your past history with bank accounts, such as unpaid overdrafts', 'Your credit score', 'Your tax refund', 'Your paycheck amount'], 0, 'Banks use ChexSystems reports when you open an account.'),
('Why might a credit union have lower fees than a large bank?', ['It is a not-for-profit owned by its members', 'It is owned by the government', 'It is not insured', 'It is not allowed to charge fees'], 0, 'Profits go back to members through lower fees or better rates.'),
('Money left sitting in a payment app balance', ['May not be insured, so moving it to an insured account is safer', 'Is always FDIC insured', 'Earns high guaranteed interest', 'Cannot be moved to a bank'], 0, 'The CFPB has warned that funds held in payment apps may not be covered by deposit insurance.'),
('Your debit card is stolen and you report it before anyone uses it. Under federal rules you owe', ['$0', '$50', '$500', 'Everything that was taken'], 0, 'Report before any unauthorized use and you owe nothing.'),
('For everyday debit card purchases, a bank may charge an overdraft fee only if you', ['Opted in to overdraft coverage', 'Have a savings account at the bank', 'Shop online', 'Are over 21'], 0, 'Federal rules require your opt-in for overdraft fees on ATM and one-time debit card transactions.'),
('Why is a person-to-person payment to a stranger risky?', ['Payments move instantly and are hard to reverse if it was a scam', 'They are always illegal', 'They charge a 20 percent fee', 'They lower your credit score'], 0, 'Only send P2P payments to people you know and trust.'),
('Beginning balance $520, deposits $1,200, withdrawals $1,050, fees $10. What is the ending balance?', ['$660', '$670', '$2,780', '$650'], 0, '$520 + $1,200 - $1,050 - $10 = $660.'),
('A check you wrote has not cleared the bank yet. When reconciling, it is a', ['Outstanding item', 'Deposit in transit', 'Fee', 'Credit'], 0, 'Outstanding items are subtracted from the statement balance when reconciling.'),
('Which login protection is strongest?', ['A unique password plus an app-based code or security key', 'The same password on every site', 'Your birthday as a password', 'Sharing your code with a trusted caller'], 0, 'Unique passwords and multi-factor login with an app or key give strong protection.'),
]
