# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'Which of these is earned income?': {
  'Interest from a savings account': 'Interest is income, but it is earned by money, not by your work.',
  'A birthday gift': 'A gift is income you did not work for.',
  'A tax refund': 'A refund returns your own overpaid tax; it is not new earned income.',
},
'Which expense is a need rather than a want?': {
  'A premium streaming service': 'Streaming improves life but is not required for basic living.',
  'Concert tickets': 'Entertainment is a want.',
  'Name-brand sneakers when basic shoes would work': 'The basic version meets the need; the brand is a want.',
},
'You choose to work an extra shift instead of going to a game with friends. The game you gave up is your': {
  'Net pay': 'Net pay is take-home pay after deductions.',
  'Fixed expense': 'A fixed expense is a cost that stays the same each month.',
  'Interest': 'Interest is the price of using money over time.',
},
'Spending that rises every time income rises is called': {
  'Compound interest': 'Compound interest is interest earned on interest.',
  'A sinking fund': 'A sinking fund is savings for a known future cost.',
  'Opportunity cost': 'Opportunity cost is what you give up when you choose.',
},
'Which goal is a medium-term goal?': {
  'Buying lunch tomorrow': 'That is an immediate expense, not a goal of one to five years.',
  'Saving for retirement in 40 years': 'That is a long-term goal, more than five years away.',
  "Paying this month's phone bill": 'A current bill is not a medium-term goal.',
},
'You need $900 in 6 months for a laptop. How much must you save each month?': {
  '$90': 'That would take 10 months.',
  '$180': 'That reaches $900 in 5 months, more than needed.',
  '$54': 'This divides the wrong way or uses the wrong numbers; $900 / 6 = $150.',
},
'What does the T in a SMART goal stand for?': {
  'Tracked': 'Tracking helps, but T stands for time-bound: a deadline.',
  'Taxable': 'Taxes are not part of the SMART format.',
  'Total': 'The SMART letters are specific, measurable, achievable, relevant and time-bound.',
},
'Jalen earns $15 an hour and works 30 hours a week. What is his gross weekly pay?': {
  '$345': 'That subtracts deductions; gross pay is before deductions.',
  '$405': 'That is 27 hours of pay, not 30.',
  '$500': 'That would be about 33 hours at $15.',
},
'Which tax is 1.45 percent of all wages?': {
  'Social Security tax': 'Social Security is 6.2 percent up to the yearly wage cap.',
  'Mississippi income tax': "Mississippi's 2026 rate is 4 percent on taxable income above $10,000.",
  'Sales tax': 'Sales tax is charged on purchases, not withheld from wages.',
},
'Which form does your employer send after the year ends showing your wages and taxes withheld?': {
  'Form W-4': 'You fill out the W-4 to set withholding; it is not the yearly statement.',
  'Form I-9': 'The I-9 verifies you can work in the U.S.',
  'Form 1040': "The 1040 is the tax return you file, not your employer's statement.",
},
'While tracking spending, you find a $12 monthly app you never use. Canceling it saves how much a year?': {
  '$12': 'That is one month, not a year.',
  '$120': 'That is 10 months, not 12.',
  '$1,440': 'That multiplies by 120 instead of 12.',
},
'What is the main purpose of tracking spending for a month?': {
  'To feel guilty about purchases': 'Tracking is for information, not shame.',
  'To raise your credit score': 'Tracking spending does not change credit scores.',
  'To lower your taxes': 'Tracking spending is not a tax strategy.',
},
'A household takes home $4,000 a month. Under the 50/30/20 guideline, about how much is for needs?': {
  '$1,200': 'That is 30 percent, the share for wants.',
  '$800': 'That is 20 percent, the share for savings and extra debt payments.',
  '$4,000': 'That is the whole income.',
},
'In a zero-based budget, savings counts as': {
  'Money left over after spending': 'Zero-based budgets assign savings on purpose, not from leftovers.',
  'Something to skip': 'Savings is part of the plan.',
  'Part of gross pay only': 'Budgets use take-home pay.',
},
'HUD considers a household cost-burdened when housing costs are more than': {
  '10 percent of income': "That is far below HUD's 30 percent measure.",
  '50 percent of income': 'Above 50 percent is called severely cost-burdened; the basic measure is 30 percent.',
  '75 percent of income': 'That is not a HUD measure.',
},
'Which budget method uses cash or separate buckets for each category and stops when one is empty?': {
  'The 50/30/20 guideline': '50/30/20 splits income into three broad parts.',
  'Pay yourself first': 'Pay yourself first automates savings, then lets you spend the rest.',
  'Gross-pay budgeting': 'Budgets should use net pay, and this is not a named method.',
},
'Which is an occasional (periodic) expense?': {
  'Weekly groceries': 'Groceries are a variable monthly expense.',
  'Monthly rent': 'Rent is a fixed monthly expense.',
  'A daily coffee': 'A daily coffee is a frequent variable expense.',
},
'Occasional costs total $1,440 a year. What should go into the sinking fund each month?': {
  '$144': 'That divides by 10 months, not 12.',
  '$100': 'That only saves $1,200 a year.',
  '$1,440': 'That is the yearly total, not the monthly amount.',
},
'Utility budget billing works by': {
  'Making electricity free in summer': 'You still pay for what you use.',
  'Charging only in winter': 'Budget billing spreads the cost across all months.',
  'Lowering your total usage automatically': 'It changes the timing of payments, not how much you use.',
},
"A server's monthly take-home pay was $1,800, $2,500, $2,100 and $1,700 in four normal months. What baseline should needs be planned on?": {
  '$2,500': 'That is the best month; planning on it leaves slow months short.',
  '$2,025': 'That is the average; slow months would still fall short.',
  '$8,100': 'That is the four-month total.',
},
'What is an income buffer?': {
  'A credit card used in slow months': 'Borrowing is what a buffer helps you avoid.',
  'A payday loan': 'Payday loans are high-cost debt, not a buffer.',
  'A tax refund': 'A refund is a one-time payment, not a system.',
},
'About what share of most net self-employment earnings goes to self-employment tax?': {
  'About 7.65 percent': 'That is the employee share of FICA; the self-employed pay both halves.',
  'About 2 percent': 'That is far too low.',
  'Nothing; gig work is tax-free': 'Gig income is taxable, including self-employment tax.',
},
'You planned $150 for gas and spent $120. The variance is': {
  '-$30': 'You spent less than planned, so the variance is positive.',
  '$120': 'That is the actual amount, not the difference.',
  '$270': 'That adds the two numbers instead of subtracting.',
},
'You consistently overspend on groceries by $50 even with careful shopping. The best fix is to': {
  'Keep the same unrealistic plan': 'A plan you never meet stops being useful.',
  'Stop tracking groceries': 'Hiding the number does not fix it.',
  'Put groceries on a credit card every month': 'That turns a planning problem into debt.',
},
'FDIC insurance covers deposits up to': {
  '$25,000 per account': 'The standard amount is $250,000, not $25,000.',
  '$1 million per person at all banks combined': 'The limit is per bank and per ownership category, at $250,000.',
  'Any amount, with no limit': 'There is a $250,000 standard limit.',
},
'Which agency insures deposits at credit unions?': {
  'The FDIC': 'The FDIC insures banks, not credit unions.',
  'The SEC': 'The SEC regulates securities markets.',
  'The IRS': 'The IRS collects taxes.',
},
'Which of these is NOT covered by FDIC insurance, even if bought at a bank?': {
  'A checking account': 'Checking accounts are insured deposits.',
  'A certificate of deposit': 'CDs are insured deposits.',
  'A money market deposit account': 'MMDAs are insured deposits.',
},
'A report from ChexSystems shows': {
  'Your credit score': 'Credit scores come from credit reports and scoring models.',
  'Your tax refund': 'ChexSystems does not track taxes.',
  'Your paycheck amount': 'It records account history, not pay.',
},
'Why might a credit union have lower fees than a large bank?': {
  'It is owned by the government': 'Credit unions are member-owned cooperatives.',
  'It is not insured': 'Credit unions are insured by the NCUA.',
  'It is not allowed to charge fees': 'Credit unions can charge fees.',
},
'Money left sitting in a payment app balance': {
  'Is always FDIC insured': 'Some app balances are not insured; read the terms.',
  'Earns high guaranteed interest': 'Payment app balances usually earn little or nothing.',
  'Cannot be moved to a bank': 'You can transfer app balances to your bank.',
},
'Your debit card is stolen and you report it before anyone uses it. Under federal rules you owe': {
  '$50': '$50 is the cap when you report within 2 business days after a loss is used; reporting before use means $0.',
  '$500': 'That cap applies to later reporting.',
  'Everything that was taken': 'Prompt reporting protects you.',
},
'For everyday debit card purchases, a bank may charge an overdraft fee only if you': {
  'Have a savings account at the bank': 'Having savings does not count as opting in.',
  'Shop online': 'Where you shop does not matter.',
  'Are over 21': 'Age is not the rule; your opt-in is.',
},
'Why is a person-to-person payment to a stranger risky?': {
  'They are always illegal': 'P2P payments are legal; the risk is fraud.',
  'They charge a 20 percent fee': 'Most P2P transfers between bank accounts are free.',
  'They lower your credit score': 'P2P payments do not affect credit scores.',
},
'Beginning balance $520, deposits $1,200, withdrawals $1,050, fees $10. What is the ending balance?': {
  '$670': 'This forgets to subtract the $10 fee.',
  '$2,780': 'This adds the withdrawals instead of subtracting them.',
  '$650': 'This subtracts the fee twice.',
},
'A check you wrote has not cleared the bank yet. When reconciling, it is a': {
  'Deposit in transit': 'A deposit in transit is money you deposited that has not posted.',
  'Fee': 'A fee is a bank charge.',
  'Credit': 'A credit adds money to your account.',
},
'Which login protection is strongest?': {
  'The same password on every site': 'Reused passwords let one breach unlock all accounts.',
  'Your birthday as a password': 'Birthdays are easy to guess or find.',
  'Sharing your code with a trusted caller': 'Never share a one-time code with anyone.',
},
}
