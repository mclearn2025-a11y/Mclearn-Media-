# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Taxes, Paychecks and Benefits'
Q = [
('What is the Social Security tax on a $1,000 paycheck?', ['$62.00', '$14.50', '$76.50', '$6.20'], 0, '$1,000 x 0.062 = $62.00.'),
('What is the Medicare tax on a $2,400 monthly paycheck?', ['$34.80', '$148.80', '$183.60', '$3.48'], 0, '$2,400 x 0.0145 = $34.80.'),
('A raise moves part of your income into the 22 percent bracket. What happens?', ['Only the dollars above the bracket line are taxed at 22 percent', 'All your income is taxed at 22 percent', 'Your take-home pay drops', 'You stop paying lower rates'], 0, 'Progressive brackets tax each slice at its own rate.'),
('For 2026, a single filer has $30,000 of wages and takes the $16,100 standard deduction. What is taxable income?', ['$13,900', '$30,000', '$46,100', '$16,100'], 0, '$30,000 - $16,100 = $13,900.'),
('Using 2026 single brackets (10% to $12,400, then 12%), what is the tax on $13,900 of taxable income?', ['$1,420', '$1,390', '$1,668', '$180'], 0, '10% x $12,400 = $1,240; 12% x $1,500 = $180; total $1,420.'),
('A $1,000 tax credit saves how much tax?', ['$1,000', '$120 for someone in the 12 percent bracket', '$100', 'Nothing unless you itemize'], 0, 'Credits reduce tax dollar for dollar.'),
('What does a tax filing extension give you?', ['More time to file, but not more time to pay', 'More time to pay', 'A smaller tax bill', 'Automatic penalty forgiveness'], 0, 'An extension moves the filing deadline only.'),
('Which form tells your employer how much federal income tax to withhold?', ['Form W-4', 'Form W-2', 'Form 1040', 'Form 1099-NEC'], 0, 'The W-4 sets withholding.'),
('Your return shows $2,750 of tax, and $3,100 was withheld. What is the result?', ['A $350 refund', 'You owe $350', 'A $3,100 refund', 'You owe $2,750'], 0, '$3,100 - $2,750 = $350 refund.'),
('A plan has a $1,500 deductible and 20 percent coinsurance. A covered bill is $4,000. What do you pay, if the out-of-pocket maximum is not reached?', ['$2,000', '$1,500', '$800', '$4,000'], 0, '$1,500 + 20% of $2,500 ($500) = $2,000.'),
('Salary is $40,000. The employer matches 50 percent of contributions up to 6 percent of pay. You contribute 6 percent. What is the yearly match?', ['$1,200', '$2,400', '$3,600', '$600'], 0, '6% x $40,000 = $2,400; 50% of $2,400 = $1,200.'),
('What is the full Social Security retirement age for people born in 1960 or later?', ['67', '62', '65', '70'], 0, 'Full retirement age is 67 for people born in 1960 or later.'),
]
CAT2 = 'Investing and Retirement'
Q2 = [
('Which statement about risk and return is accurate?', ['Higher potential return usually comes with higher risk', 'High return with no risk is common', 'Bonds can never lose value', 'Stocks rise every year'], 0, 'Risk and potential return generally rise together.'),
('What does diversification do?', ["Reduces the impact of any single investment's loss", 'Guarantees a profit', 'Removes all market risk', 'Raises the expense ratio'], 0, 'Spreading money across many holdings limits the damage one can do.'),
('A fund has a 0.20 percent expense ratio. What is the yearly cost on $15,000?', ['$30', '$300', '$3', '$20'], 0, '$15,000 x 0.002 = $30.'),
('Which goal best fits insured savings rather than stocks?', ['A security deposit needed in 8 months', 'Retirement in 35 years', "A child's college in 17 years", 'Financial independence in 25 years'], 0, 'Money needed soon should not be exposed to market drops.'),
('What is the 2026 401(k) employee contribution limit for a worker under 50?', ['$24,500', '$7,500', '$23,000', '$32,500'], 0, 'The IRS set the 2026 401(k) limit at $24,500.'),
('A 19-year-old earned $2,600 in 2026. What is the most they can contribute to an IRA for 2026?', ['$2,600', '$7,500', '$0', '$24,500'], 0, 'The limit is the lesser of $7,500 or earned income.'),
('Which is true of Roth IRA contributions?', ['They can be withdrawn at any time without tax or penalty', 'They are tax-deductible', 'They are required to be withdrawn at 73', 'Anyone can contribute regardless of income'], 0, 'Contributions (not earnings) can come out any time.'),
('Cashing out a 401(k) at age 30 usually leads to', ['Income tax, generally a 10 percent additional tax, and lost growth', 'No tax because it is your money', 'A larger employer match', 'A tax credit'], 0, 'Early withdrawals are taxed, usually penalized, and lose decades of compounding.'),
("Which free tool checks a broker's registration and disciplinary history?", ['FINRA BrokerCheck', "The broker's social media page", 'A search ad', 'A testimonial video'], 0, 'BrokerCheck and Investor.gov show official records.'),
("A trading platform says you must pay a 'tax' before withdrawing profits. This is", ['A common sign of investment fraud', 'Normal for all brokerages', 'Required by the IRS', 'SIPC protection'], 0, 'Fake platforms invent fees to take more money.'),
('Which account is designed for education savings with tax-free qualified withdrawals?', ['A 529 plan', 'A health savings account', 'A Roth 401(k)', 'A checking account'], 0, '529 plans grow tax-free for qualified education expenses.'),
('You need $10,800 for a home down payment in 3 years. How much must you save monthly, ignoring interest?', ['$300', '$3,600', '$900', '$270'], 0, '$10,800 / 36 = $300.'),
]
CAT3 = 'Protecting Your Money and Your Plan'
Q3 = [
('What should you do with an unexpected message asking for a one-time banking code?', ['Do not share it; contact the bank through a trusted channel', 'Send the code quickly', 'Reply asking if it is real', 'Click the link to check'], 0, 'Unexpected requests for codes are a warning sign.'),
("A caller says your account is under attack and tells you to move savings to a 'safe account' by payment app. You should", ['Hang up and call the number on your card', 'Move the money right away', 'Trust the caller ID', 'Give the caller your login to help'], 0, 'Contact the bank yourself through a trusted number.'),
('Which defense best protects against a SIM swap account takeover?', ['A carrier port-out PIN and app-based multifactor authentication', 'Using the same strong password everywhere', 'Turning off account alerts', 'Text-message codes only'], 0, 'Lock your number and use an authenticator app or key.'),
('What does a credit freeze do?', ['Blocks most new credit in your name until you lift it', 'Closes your accounts', 'Lowers your credit score', 'Costs a monthly fee'], 0, 'Freezes are free at each bureau.'),
('Which website gives an official identity theft recovery plan?', ['IdentityTheft.gov', 'A recovery service charging upfront fees', 'A random search result', 'A social media group'], 0, 'IdentityTheft.gov is run by the FTC.'),
("Under Mississippi's minimum auto liability (25/50/25), the most paid for injuries to all people in one accident is", ['$50,000', '$25,000', '$100,000', '$75,000'], 0, '25/50/25 means $25,000 per person, $50,000 per accident for injuries, $25,000 property.'),
('A renters policy has a $500 deductible. A covered theft costs $1,900. How much does the insurer pay?', ['$1,400', '$1,900', '$500', '$2,400'], 0, '$1,900 - $500 = $1,400.'),
('Does a standard homeowners or renters policy cover flood damage?', ['No; flood coverage requires a separate policy', 'Yes, always', 'Only for renters', 'Only in coastal counties'], 0, 'Flood insurance comes from the NFIP or private insurers.'),
('Who usually needs life insurance most?', ['A parent whose income supports children', 'A single person with no dependents', 'A young child', 'Everyone equally'], 0, 'Life insurance replaces income others rely on.'),
('Where would you file a complaint about a debt collector or bank?', ['The Consumer Financial Protection Bureau', 'The DMV', 'A review website only', 'The National Weather Service'], 0, 'The CFPB sends complaints to companies, which must respond.'),
('Assets are $9,000 and liabilities are $6,500. What is net worth?', ['$2,500', '$15,500', '-$2,500', '$9,000'], 0, '$9,000 - $6,500 = $2,500.'),
('Which belongs in the capstone action plan?', ['Labeled estimates with supporting calculations', 'Full account numbers', 'Passwords for your accounts', 'Your Social Security number'], 0, 'Use labeled estimates, and keep identifiers out of the plan.'),
]
