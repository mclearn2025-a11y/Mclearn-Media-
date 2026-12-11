# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Saving and interest'
Q = [
('Which expense is a true emergency fund expense?', ['An urgent car repair needed to get to work', 'A holiday sale', 'A vacation', 'Yearly car registration'], 0, 'Emergencies are necessary, urgent and unexpected.'),
('Essential expenses are $1,500 a month. What is a six-month emergency fund?', ['$9,000', '$1,500', '$4,500', '$18,000'], 0, '6 x $1,500 = $9,000.'),
('Many educators recommend starting with a starter emergency fund of about', ['$500 to $1,000', '$50', 'One year of income', '$100,000'], 0, 'A starter fund covers common surprises while you work on other goals.'),
('$1,000 earns 3 percent simple interest for 4 years. How much interest?', ['$120', '$30', '$125.51', '$1,120'], 0, '$1,000 x 0.03 x 4 = $120.'),
('$1,000 at 10 percent compounded yearly for 2 years grows to', ['$1,210', '$1,200', '$1,100', '$2,000'], 0, '$1,000 x 1.1 x 1.1 = $1,210.'),
('Using the rule of 72, money earning 4 percent doubles in about', ['18 years', '4 years', '12 years', '28.8 years'], 0, '72 / 4 = 18 years.'),
('Credit card debt at 24 percent with no payments doubles in about', ['3 years', '24 years', '12 years', '6 years'], 0, '72 / 24 = 3 years.'),
('Which number should you compare between savings accounts?', ['APY', 'Routing number', "The bank's age", 'The number of branches'], 0, 'APY includes compounding, so it compares earnings fairly.'),
('Which is best for a car purchase in exactly 12 months that you will not need sooner?', ['A 12-month CD', 'Stocks', 'A 5-year CD', 'Cash under a mattress'], 0, 'A CD that matures when you need the money pays a fixed rate, is insured and avoids penalties.'),
('Series I savings bonds are sold directly by', ['The U.S. Treasury at TreasuryDirect', 'Credit card companies', 'The FDIC', 'Payday lenders'], 0, 'Savings bonds are bought at TreasuryDirect.gov.'),
('A 52-week savings challenge saves $1 in week 1 up to $52 in week 52. The total is', ['$1,378', '$52', '$2,704', '$1,352'], 0, '1 + 2 + ... + 52 = 1,378.'),
('Which habit makes saving most automatic?', ['A scheduled transfer to savings the day after payday', "Saving whatever is left at month's end", 'Deciding each month whether to save', 'Keeping savings in checking'], 0, 'Automatic transfers save before you can spend.'),
]
CAT2 = 'Smart spending and consumer protection'
Q2 = [
('A 40-ounce box costs $6.00 and a 25-ounce box costs $4.25. Which has the lower unit price?', ['The 40-ounce box, at 15 cents an ounce', 'The 25-ounce box, at 15 cents an ounce', 'They cost the same per ounce', 'The 25-ounce box, because it costs less'], 0, '$6.00 / 40 = $0.15; $4.25 / 25 = $0.17.'),
('A $60 pair of shoes is worn 150 times. What is the cost per use?', ['40 cents', '$2.50', '$60', '4 cents'], 0, '$60 / 150 = $0.40.'),
("A 'was $199, now $99' tag uses which tactic?", ['Anchoring', 'Unit pricing', 'Cost per use', 'A cooling-off period'], 0, 'Showing a high reference price makes a sale look like a bargain.'),
('Which car loan choice usually costs the most total interest?', ['An 84-month loan', 'A 36-month loan', 'A 48-month loan', 'Paying cash'], 0, 'Longer terms keep the balance outstanding longer, so more interest is paid.'),
('Owing more on a car loan than the car is worth is called', ['Being upside down', 'Preapproval', 'Depreciation', 'A cooling-off period'], 0, 'Negative equity, or being upside down, is common with long loans and small down payments.'),
('Which costs belong in the full monthly cost of renting?', ['Rent, utilities, renters insurance and fees', 'Rent only', 'The security deposit every month', "The landlord's property taxes"], 0, 'Total housing cost includes everything you pay to live there.'),
('A caller says your grandson is in jail and needs bail money sent by gift card today. This is most likely', ['A scam', 'A normal court process', 'A credit freeze', 'A refund'], 0, 'Urgency, a family emergency story and gift card payment are classic scam signs.'),
('Placing a credit freeze at the three nationwide credit bureaus costs', ['Nothing; it is free by federal law', '$10 per bureau', 'A monthly subscription', 'It requires a lawyer'], 0, 'Credit freezes and unfreezes are free.'),
('Where do you report identity theft and get a recovery plan?', ['IdentityTheft.gov', 'A social media page', 'The company that called you', 'A credit repair company'], 0, "The FTC's IdentityTheft.gov gives a personalized recovery plan."),
('Under the Fair Credit Billing Act, how long do you have to dispute a credit card billing error in writing?', ['60 days after the statement with the error was sent', '3 days', '2 business days', '5 years'], 0, 'Send a written dispute within 60 days after the statement was sent.'),
('A $75 fee on a $500 two-week payday loan equals an APR of about', ['391 percent', '15 percent', '39 percent', '75 percent'], 0, '(75 / 500) / 14 x 365 = about 391 percent.'),
('Which is usually the lowest-cost choice for a small emergency loan?', ['A credit union payday alternative loan', 'A payday loan rolled over three times', 'A car title loan', 'Rent-to-own'], 0, 'Federal credit union PALs have capped rates and longer terms.'),
]
CAT3 = 'Protecting your plan'
Q3 = [
('The amount you pay regularly to keep insurance is the', ['Premium', 'Deductible', 'Claim', 'Copay'], 0, 'Premiums are paid whether or not you file a claim.'),
('A health plan has a $1,000 deductible and 20 percent coinsurance. A covered bill is $3,000 and the deductible has not been met. What do you pay?', ['$1,400', '$1,000', '$600', '$3,000'], 0, '$1,000 deductible + 20% x $2,000 = $1,400.'),
('Insurance is best used for', ['Losses too large to pay from savings', 'Every small cost, like a $40 repair', 'Guaranteed investment returns', 'Avoiding all budgeting'], 0, 'Insurance shares the risk of large, devastating losses.'),
("Which car coverage pays for damage you cause to another person's car?", ['Liability', 'Collision', 'Comprehensive', 'Uninsured motorist'], 0, 'Liability pays for injuries and damage you cause to others.'),
('Which coverage pays for your injuries if the driver who hit you has no insurance?', ['Uninsured motorist coverage', 'Liability', 'Renters insurance', 'Comprehensive'], 0, 'Uninsured and underinsured motorist coverage protects you from other drivers who lack enough insurance.'),
("Young adults can generally stay on a parent's health plan until age", ['26', '18', '21', '30'], 0, "Under the Affordable Care Act, young adults can generally stay on a parent's plan until 26."),
("Which policy is usually the least expensive way to replace a parent's income while children are young?", ['Term life insurance', 'Whole life insurance', 'Collision insurance', 'Pet insurance'], 0, 'Term life covers a set period at a much lower cost than permanent life.'),
('Flood damage to your belongings in a rented apartment is', ['Not covered by a standard renters policy; it needs flood insurance', 'Always covered by the landlord', 'Covered by liability insurance', 'Covered by your car insurance'], 0, 'Flood is excluded from standard home and renters policies.'),
('Assets are $20,000 and liabilities are $8,500. What is net worth?', ['$11,500', '$28,500', '-$11,500', '$8,500'], 0, '$20,000 - $8,500 = $11,500.'),
('Monthly debt payments are $900 and gross monthly income is $3,000. What is the debt-to-income ratio?', ['30 percent', '3.3 percent', '9 percent', '33 percent'], 0, '$900 / $3,000 = 0.30, or 30 percent.'),
('You save $250 a month (including retirement) from a $2,500 gross monthly income. Your savings rate is', ['10 percent', '25 percent', '1 percent', '2.5 percent'], 0, '$250 / $2,500 = 10 percent.'),
('After a job loss, why avoid cashing out a retirement account if possible?', ['Taxes and penalties can take a large share, and it sets back long-term savings', 'It is illegal to touch retirement money', 'It lowers your credit score', 'Banks will close your checking account'], 0, 'Early withdrawals are often taxed and may carry a 10 percent penalty, and the money stops growing.'),
]
