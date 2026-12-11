# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'What is the Social Security tax on a $1,000 paycheck?': {
  '$14.50': 'That is the Medicare tax.',
  '$76.50': 'That is total FICA.',
  '$6.20': 'That misplaces the decimal.',
},
'What is the Medicare tax on a $2,400 monthly paycheck?': {
  '$148.80': 'That is the Social Security tax.',
  '$183.60': 'That is total FICA.',
  '$3.48': 'That misplaces the decimal.',
},
'A raise moves part of your income into the 22 percent bracket. What happens?': {
  'All your income is taxed at 22 percent': 'Brackets apply to slices of income.',
  'Your take-home pay drops': 'A raise always increases take-home pay under brackets.',
  'You stop paying lower rates': 'Lower slices keep their lower rates.',
},
'For 2026, a single filer has $30,000 of wages and takes the $16,100 standard deduction. What is taxable income?': {
  '$30,000': 'That ignores the deduction.',
  '$46,100': 'That adds the deduction instead of subtracting.',
  '$16,100': 'That is the deduction itself.',
},
'Using 2026 single brackets (10% to $12,400, then 12%), what is the tax on $13,900 of taxable income?': {
  '$1,390': 'That taxes all $13,900 at 10 percent.',
  '$1,668': 'That taxes all $13,900 at 12 percent.',
  '$180': 'That counts only the 12 percent slice.',
},
'A $1,000 tax credit saves how much tax?': {
  '$120 for someone in the 12 percent bracket': 'That is the value of a $1,000 deduction.',
  '$100': 'Credits are not reduced by a rate.',
  'Nothing unless you itemize': 'Credits do not require itemizing.',
},
'What does a tax filing extension give you?': {
  'More time to pay': 'Tax owed is still due by the April deadline.',
  'A smaller tax bill': 'An extension does not change the tax.',
  'Automatic penalty forgiveness': 'Interest and penalties can still apply to unpaid tax.',
},
'Which form tells your employer how much federal income tax to withhold?': {
  'Form W-2': "The W-2 reports the year's wages and withholding.",
  'Form 1040': 'That is the tax return.',
  'Form 1099-NEC': 'That reports contractor payments.',
},
'Your return shows $2,750 of tax, and $3,100 was withheld. What is the result?': {
  'You owe $350': 'More was withheld than owed, so you get money back.',
  'A $3,100 refund': 'Only the overpayment is refunded.',
  'You owe $2,750': 'Withholding already paid more than that.',
},
'A plan has a $1,500 deductible and 20 percent coinsurance. A covered bill is $4,000. What do you pay, if the out-of-pocket maximum is not reached?': {
  '$1,500': 'That ignores your 20 percent share after the deductible.',
  '$800': 'That ignores the deductible.',
  '$4,000': 'Insurance pays 80 percent after the deductible.',
},
'Salary is $40,000. The employer matches 50 percent of contributions up to 6 percent of pay. You contribute 6 percent. What is the yearly match?': {
  '$2,400': 'That is your own 6 percent contribution.',
  '$3,600': 'That adds both and more.',
  '$600': 'That is a 50 percent match on only 3 percent.',
},
'What is the full Social Security retirement age for people born in 1960 or later?': {
  '62': '62 is the earliest age, with a permanent reduction.',
  '65': '65 is the Medicare age, not full retirement age for this group.',
  '70': '70 is when delayed retirement credits stop.',
},
'Which statement about risk and return is accurate?': {
  'High return with no risk is common': 'Promises like that are fraud red flags.',
  'Bonds can never lose value': 'Bond prices can fall, especially when rates rise.',
  'Stocks rise every year': 'Stocks have down years.',
},
'What does diversification do?': {
  'Guarantees a profit': 'No strategy guarantees profit.',
  'Removes all market risk': 'Whole markets can still fall.',
  'Raises the expense ratio': 'Diversification is not a fee.',
},
'A fund has a 0.20 percent expense ratio. What is the yearly cost on $15,000?': {
  '$300': 'That uses 2 percent.',
  '$3': 'That uses 0.02 percent.',
  '$20': 'That uses $10,000.',
},
'Which goal best fits insured savings rather than stocks?': {
  'Retirement in 35 years': 'Long horizons can ride out stock swings.',
  "A child's college in 17 years": 'Long horizons often use invested 529 plans.',
  'Financial independence in 25 years': 'That is long-term money.',
},
'What is the 2026 401(k) employee contribution limit for a worker under 50?': {
  '$7,500': 'That is the 2026 IRA limit.',
  '$23,000': 'That is an older limit.',
  '$32,500': 'That includes the age-50 catch-up.',
},
'A 19-year-old earned $2,600 in 2026. What is the most they can contribute to an IRA for 2026?': {
  '$7,500': 'IRA contributions cannot exceed earned income.',
  '$0': 'Teens with earned income can contribute.',
  '$24,500': 'That is the 401(k) limit.',
},
'Which is true of Roth IRA contributions?': {
  'They are tax-deductible': 'Roth contributions are after-tax.',
  'They are required to be withdrawn at 73': 'Roth IRAs have no lifetime required withdrawals.',
  'Anyone can contribute regardless of income': 'Eligibility phases out at higher incomes.',
},
'Cashing out a 401(k) at age 30 usually leads to': {
  'No tax because it is your money': 'Pre-tax savings are taxed when withdrawn.',
  'A larger employer match': 'Withdrawals do not increase the match.',
  'A tax credit': 'Early withdrawals are penalized, not rewarded.',
},
"Which free tool checks a broker's registration and disciplinary history?": {
  "The broker's social media page": 'Self-published pages are not official records.',
  'A search ad': 'Ads are paid placements.',
  'A testimonial video': 'Testimonials can be faked.',
},
"A trading platform says you must pay a 'tax' before withdrawing profits. This is": {
  'Normal for all brokerages': 'Real brokers do not hold withdrawals for upfront fees.',
  'Required by the IRS': 'The IRS does not collect taxes through trading platforms this way.',
  'SIPC protection': 'SIPC does not charge investors.',
},
'Which account is designed for education savings with tax-free qualified withdrawals?': {
  'A health savings account': 'HSAs are for medical costs.',
  'A Roth 401(k)': 'That is a retirement account.',
  'A checking account': 'Checking has no tax advantage.',
},
'You need $10,800 for a home down payment in 3 years. How much must you save monthly, ignoring interest?': {
  '$3,600': 'That is the yearly amount.',
  '$900': 'That divides by 12 months, not 36.',
  '$270': 'That divides by 40 months.',
},
'What should you do with an unexpected message asking for a one-time banking code?': {
  'Send the code quickly': 'Banks do not ask for one-time codes this way.',
  'Reply asking if it is real': 'Replying engages the scammer.',
  'Click the link to check': 'Links in suspicious messages can steal information.',
},
"A caller says your account is under attack and tells you to move savings to a 'safe account' by payment app. You should": {
  'Move the money right away': 'Banks never ask you to move money to protect it.',
  'Trust the caller ID': 'Caller ID can be faked.',
  'Give the caller your login to help': 'Never share login details.',
},
'Which defense best protects against a SIM swap account takeover?': {
  'Using the same strong password everywhere': 'Reused passwords are a main cause of takeovers.',
  'Turning off account alerts': 'Alerts help you spot takeovers.',
  'Text-message codes only': 'SIM swaps steal text codes.',
},
'What does a credit freeze do?': {
  'Closes your accounts': 'Existing accounts keep working.',
  'Lowers your credit score': 'Freezes do not affect scores.',
  'Costs a monthly fee': 'Freezes are free by law.',
},
'Which website gives an official identity theft recovery plan?': {
  'A recovery service charging upfront fees': 'Upfront-fee recovery offers are often scams.',
  'A random search result': 'Look for the official .gov site.',
  'A social media group': 'Groups are not official recovery sources.',
},
"Under Mississippi's minimum auto liability (25/50/25), the most paid for injuries to all people in one accident is": {
  '$25,000': 'That is the per-person or property limit.',
  '$100,000': 'That is not the state minimum.',
  '$75,000': 'That adds two limits that do not combine.',
},
'A renters policy has a $500 deductible. A covered theft costs $1,900. How much does the insurer pay?': {
  '$1,900': 'The deductible is paid by you first.',
  '$500': 'That is your share.',
  '$2,400': 'The deductible is subtracted, not added.',
},
'Does a standard homeowners or renters policy cover flood damage?': {
  'Yes, always': 'Flood is a standard exclusion.',
  'Only for renters': 'Neither policy covers flood.',
  'Only in coastal counties': 'The exclusion applies everywhere.',
},
'Who usually needs life insurance most?': {
  'A single person with no dependents': 'No one relies on their income.',
  'A young child': 'Children rarely provide income others depend on.',
  'Everyone equally': 'Need depends on who depends on your income.',
},
'Where would you file a complaint about a debt collector or bank?': {
  'The DMV': 'The DMV handles vehicles and licenses.',
  'A review website only': 'Reviews do not require a company response.',
  'The National Weather Service': 'That agency is unrelated.',
},
'Assets are $9,000 and liabilities are $6,500. What is net worth?': {
  '$15,500': 'That adds instead of subtracting.',
  '-$2,500': 'Assets are larger, so net worth is positive.',
  '$9,000': 'That ignores liabilities.',
},
'Which belongs in the capstone action plan?': {
  'Full account numbers': 'Never include account numbers.',
  'Passwords for your accounts': 'Never include passwords.',
  'Your Social Security number': 'Never include it.',
},
}
