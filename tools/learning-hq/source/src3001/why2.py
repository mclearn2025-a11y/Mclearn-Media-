# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'Which expense is a true emergency fund expense?': {
  'A holiday sale': 'Sales are planned wants, not emergencies.',
  'A vacation': 'Vacations belong in a sinking fund.',
  'Yearly car registration': 'A known yearly cost belongs in a sinking fund.',
},
'Essential expenses are $1,500 a month. What is a six-month emergency fund?': {
  '$1,500': 'That is one month.',
  '$4,500': 'That is three months.',
  '$18,000': 'That is twelve months.',
},
'Many educators recommend starting with a starter emergency fund of about': {
  '$50': 'That is too small to cover most common surprises.',
  'One year of income': 'That is far beyond a starter goal.',
  '$100,000': 'That is not a starter goal for most people.',
},
'$1,000 earns 3 percent simple interest for 4 years. How much interest?': {
  '$30': 'That is one year.',
  '$125.51': 'That is compound interest, not simple.',
  '$1,120': 'That is the total balance, not the interest.',
},
'$1,000 at 10 percent compounded yearly for 2 years grows to': {
  '$1,200': 'That is simple interest; compounding adds $10 of interest on interest.',
  '$1,100': 'That is only one year.',
  '$2,000': 'Doubling at 10 percent takes about 7 years.',
},
'Using the rule of 72, money earning 4 percent doubles in about': {
  '4 years': 'That would require about 18 percent.',
  '12 years': 'That fits 6 percent.',
  '28.8 years': 'This multiplies instead of dividing.',
},
'Credit card debt at 24 percent with no payments doubles in about': {
  '24 years': 'That would be at 3 percent.',
  '12 years': 'That would be at 6 percent.',
  '6 years': 'That would be at 12 percent.',
},
'Which number should you compare between savings accounts?': {
  'Routing number': 'The routing number identifies the bank.',
  "The bank's age": 'Age does not tell you what you earn.',
  'The number of branches': 'Branches matter for access, not for what you earn.',
},
'Which is best for a car purchase in exactly 12 months that you will not need sooner?': {
  'Stocks': 'Stocks can fall right when you need the money.',
  'A 5-year CD': 'You would pay a penalty to withdraw early.',
  'Cash under a mattress': 'Cash at home can be lost or stolen and earns nothing.',
},
'Series I savings bonds are sold directly by': {
  'Credit card companies': 'Card companies do not sell savings bonds.',
  'The FDIC': 'The FDIC insures deposits; it does not sell bonds.',
  'Payday lenders': 'Payday lenders make loans.',
},
'A 52-week savings challenge saves $1 in week 1 up to $52 in week 52. The total is': {
  '$52': 'That is only the last week.',
  '$2,704': 'That counts every week as $52.',
  '$1,352': 'This forgets that the weekly amounts add up to 52 x 53 / 2.',
},
'Which habit makes saving most automatic?': {
  "Saving whatever is left at month's end": 'There is often nothing left.',
  'Deciding each month whether to save': 'Monthly decisions invite skipping.',
  'Keeping savings in checking': 'Mixing savings with spending money makes it easy to spend.',
},
'A 40-ounce box costs $6.00 and a 25-ounce box costs $4.25. Which has the lower unit price?': {
  'The 25-ounce box, at 15 cents an ounce': '$4.25 / 25 = 17 cents an ounce.',
  'They cost the same per ounce': '15 cents and 17 cents are different.',
  'The 25-ounce box, because it costs less': 'A lower total price does not mean a lower unit price.',
},
'A $60 pair of shoes is worn 150 times. What is the cost per use?': {
  '$2.50': 'This divides 150 by 60.',
  '$60': 'That is the price, not the cost per use.',
  '4 cents': 'This misplaces the decimal.',
},
"A 'was $199, now $99' tag uses which tactic?": {
  'Unit pricing': 'Unit pricing shows price per ounce or item.',
  'Cost per use': 'Cost per use divides price by uses.',
  'A cooling-off period': 'A cooling-off period is a right to cancel.',
},
'Which car loan choice usually costs the most total interest?': {
  'A 36-month loan': 'Shorter terms charge interest for fewer years.',
  'A 48-month loan': '48 months is shorter than 84.',
  'Paying cash': 'Paying cash costs no interest.',
},
'Owing more on a car loan than the car is worth is called': {
  'Preapproval': "Preapproval is a lender's offer before you shop.",
  'Depreciation': 'Depreciation is the loss in value that can cause being upside down.',
  'A cooling-off period': 'That is a right to cancel some sales.',
},
'Which costs belong in the full monthly cost of renting?': {
  'Rent only': 'Utilities, insurance and fees are part of housing cost.',
  'The security deposit every month': 'The deposit is paid once at move-in.',
  "The landlord's property taxes": "Those are the landlord's costs.",
},
'A caller says your grandson is in jail and needs bail money sent by gift card today. This is most likely': {
  'A normal court process': 'Courts do not take bail in gift cards from phone calls.',
  'A credit freeze': 'A freeze blocks new credit accounts.',
  'A refund': 'Nothing is being refunded.',
},
'Placing a credit freeze at the three nationwide credit bureaus costs': {
  '$10 per bureau': 'Freezes have been free nationwide since 2018.',
  'A monthly subscription': 'No subscription is needed.',
  'It requires a lawyer': 'You can place it yourself online or by phone.',
},
'Where do you report identity theft and get a recovery plan?': {
  'A social media page': 'Social media is not an official reporting site.',
  'The company that called you': 'If a caller is the scammer, reporting to them helps the scam.',
  'A credit repair company': 'Credit repair firms charge for steps you can take free.',
},
'Under the Fair Credit Billing Act, how long do you have to dispute a credit card billing error in writing?': {
  '3 days': 'That is the cooling-off period for some sales.',
  '2 business days': 'That is a debit card reporting window for the $50 limit.',
  '5 years': 'The window is 60 days.',
},
'A $75 fee on a $500 two-week payday loan equals an APR of about': {
  '15 percent': 'That is the fee as a share of the loan for two weeks, not a yearly rate.',
  '39 percent': 'This misplaces the decimal.',
  '75 percent': 'That confuses the dollar fee with a rate.',
},
'Which is usually the lowest-cost choice for a small emergency loan?': {
  'A payday loan rolled over three times': 'Rollovers multiply very high fees.',
  'A car title loan': 'Title loans carry high costs and risk your car.',
  'Rent-to-own': 'Rent-to-own often costs two to three times the store price.',
},
'The amount you pay regularly to keep insurance is the': {
  'Deductible': 'The deductible is paid when you have a claim.',
  'Claim': 'A claim is a request for payment.',
  'Copay': 'A copay is a fixed charge for a health service.',
},
'A health plan has a $1,000 deductible and 20 percent coinsurance. A covered bill is $3,000 and the deductible has not been met. What do you pay?': {
  '$1,000': 'This forgets 20 percent of the remaining $2,000.',
  '$600': 'This forgets the deductible.',
  '$3,000': 'The plan pays its share after the deductible.',
},
'Insurance is best used for': {
  'Every small cost, like a $40 repair': 'Small losses are usually cheaper to pay from savings.',
  'Guaranteed investment returns': 'Insurance protects against loss; it is not a guaranteed investment.',
  'Avoiding all budgeting': 'Insurance is one part of a budget.',
},
"Which car coverage pays for damage you cause to another person's car?": {
  'Collision': 'Collision repairs your own car after a crash.',
  'Comprehensive': 'Comprehensive covers theft, hail, flood and similar events to your car.',
  'Uninsured motorist': 'That covers you when the other driver lacks insurance.',
},
'Which coverage pays for your injuries if the driver who hit you has no insurance?': {
  'Liability': 'Liability pays others when you are at fault.',
  'Renters insurance': 'Renters insurance covers belongings and liability at home.',
  'Comprehensive': 'Comprehensive covers non-crash damage to your car.',
},
"Young adults can generally stay on a parent's health plan until age": {
  '18': 'The federal rule extends coverage beyond 18.',
  '21': 'The federal rule goes to age 26.',
  '30': 'The general rule ends at 26.',
},
"Which policy is usually the least expensive way to replace a parent's income while children are young?": {
  'Whole life insurance': 'Permanent coverage costs much more for the same death benefit.',
  'Collision insurance': 'Collision covers car damage.',
  'Pet insurance': 'Pet insurance covers veterinary bills.',
},
'Flood damage to your belongings in a rented apartment is': {
  'Always covered by the landlord': "The landlord's policy covers the building, not your things.",
  'Covered by liability insurance': 'Liability covers harm you cause to others.',
  'Covered by your car insurance': 'Car policies cover vehicles.',
},
'Assets are $20,000 and liabilities are $8,500. What is net worth?': {
  '$28,500': 'This adds liabilities instead of subtracting.',
  '-$11,500': 'Assets are larger, so net worth is positive.',
  '$8,500': 'That is the liabilities.',
},
'Monthly debt payments are $900 and gross monthly income is $3,000. What is the debt-to-income ratio?': {
  '3.3 percent': 'This divides the wrong way or misplaces the decimal.',
  '9 percent': 'This misreads $900 as $270.',
  '33 percent': 'That would be $1,000 of payments.',
},
'You save $250 a month (including retirement) from a $2,500 gross monthly income. Your savings rate is': {
  '25 percent': 'That would be $625 a month.',
  '1 percent': 'That misplaces the decimal.',
  '2.5 percent': 'That would be about $62 a month.',
},
'After a job loss, why avoid cashing out a retirement account if possible?': {
  'It is illegal to touch retirement money': 'Withdrawals are allowed but often taxed and penalized.',
  'It lowers your credit score': 'Withdrawals do not appear on credit reports.',
  'Banks will close your checking account': 'Retirement withdrawals do not affect checking.',
},
}
