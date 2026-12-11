# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'Which number best compares two loans with the same term?': {
  'Monthly payment': 'Payments can hide fees and differences.',
  "Lender's ad slogan": 'Ads are not standardized disclosures.',
  'Down payment': "That is your money, not the loan's cost.",
},
'A $9,000 loan has a 5 percent origination fee subtracted from the proceeds. How much do you receive?': {
  '$9,000': 'The fee is taken out of the proceeds.',
  '$9,450': 'The fee is subtracted, not added.',
  '$450': 'That is the fee itself.',
},
'A loan balance is $12,000 at 6 percent APR. How much of the next payment is interest?': {
  '$720': 'That is a full year of interest.',
  '$600': 'That uses 5 percent a month.',
  '$6': 'That misplaces the decimal.',
},
'Extra payments toward principal on a loan without a prepayment penalty': {
  'Increase total interest': 'A smaller balance means less interest.',
  'Raise the APR': 'Extra payments do not change the rate.',
  'Are always refused': 'Most loans accept extra principal payments.',
},
'A dealer asks what monthly payment you want. The best response focuses on': {
  'The lowest payment possible': 'Payments can be lowered by stretching the term.',
  'The longest term': 'Longer terms raise total interest.',
  'Which add-ons are included': 'Add-ons should be negotiated separately, if at all.',
},
'You owe $16,000 on a car worth $13,000. What is your negative equity?': {
  '$13,000': "That is the car's value.",
  '$29,000': 'That adds instead of subtracting.',
  '$0': 'You owe more than the car is worth.',
},
'Are GAP coverage and extended warranties required to get a car loan?': {
  'Yes, always': 'Lenders cannot require optional products.',
  'Only for new cars': 'They are optional for all cars.',
  'Only in Mississippi': 'No state rule makes them required for the loan.',
},
'Which mortgage form must arrive within three business days of applying?': {
  'Closing Disclosure': 'That arrives at least three business days before closing.',
  'Deed': 'The deed transfers ownership at closing.',
  'W-2': 'That is a tax form.',
},
'One discount point costs $2,000 and saves $40 a month. What is the break-even time?': {
  '20 months': 'That divides by $100.',
  '40 months': 'That confuses the savings with months.',
  '80 months': 'That uses $25 a month.',
},
'Using a HELOC to pay off credit cards changes the debt how?': {
  'It disappears': 'The debt moves; it does not vanish.',
  'It becomes tax-free': 'Tax treatment is not the main change.',
  'It can no longer be collected': 'Lenders can foreclose on a defaulted HELOC.',
},
'A payday loan charges $15 per $100 for 14 days. About what is the APR?': {
  '15 percent': 'That is the two-week fee rate, not yearly.',
  'About 36 percent': 'That is the Military Lending Act cap.',
  'About 180 percent': 'That annualizes over too few periods.',
},
'What is the APR cap on federal credit union payday alternative loans?': {
  '18 percent': '18 percent is the general cap on most federal credit union loans.',
  '36 percent': '36 percent is the Military Lending Act cap.',
  'There is no cap': 'PALs are capped.',
},
'Gross monthly income is $4,000. Debt payments total $1,200. What is the debt-to-income ratio?': {
  '3.3 percent': 'That divides the wrong way and misplaces the decimal.',
  '40 percent': 'That would be $1,600 of payments.',
  '12 percent': 'That misreads $1,200 as 12 percent.',
},
'Which is usually the highest-priority debt when money is short?': {
  'A store credit card': 'Unsecured cards come after essentials.',
  'A medical collection': 'Medical collections are unsecured.',
  'A personal loan from a friend': 'Housing comes first.',
},
'Which method targets the highest interest rate first?': {
  'Snowball': 'Snowball targets the smallest balance.',
  'Minimum-only': 'Minimum-only has no target.',
  'Rollover': 'Rollover is the step of moving a paid-off payment to the next debt.',
},
'Debts: $700 at 15 percent, $2,000 at 25 percent, $4,000 at 8 percent. Which is first under the snowball method?': {
  'The $2,000 debt': 'That is first under the avalanche.',
  'The $4,000 debt': 'That is the largest balance.',
  'All at once equally': 'Snowball targets one debt at a time.',
},
'Your cards average 24 percent on $6,000. A consolidation loan offers 11 percent. About how much interest is saved in the first year if the balance stays near $6,000?': {
  'About $1,440': 'That is the card interest, not the savings.',
  'About $660': 'That is the loan interest.',
  'About $130': 'That divides the savings by 6.',
},
'What is the most common way debt consolidation fails?': {
  'The new rate is too low': 'A lower rate helps.',
  'Paying the loan too quickly': 'Fast payoff saves money.',
  'Using a credit union': 'Credit unions often have low rates.',
},
'Before paying under a new agreement with a creditor, you should get': {
  'Nothing; a phone promise is enough': 'Verbal promises are hard to prove.',
  'A gift card receipt': 'Never pay debts with gift cards.',
  'A new credit card': 'New credit is not part of a hardship plan.',
},
'Which hospitals must have financial assistance policies?': {
  'No hospitals': 'Federal tax rules require them at nonprofit hospitals.',
  'Only veterans hospitals': 'The rule covers nonprofit hospitals broadly.',
  'Only private for-profit clinics': 'For-profit providers are not covered by this rule.',
},
'A card balance of $4,000 moves from 27 percent APR to a hardship rate of 9 percent. About how much interest is saved in one year if the balance stays near $4,000?': {
  '$1,080': 'That is the interest at 27 percent.',
  '$360': 'That is the interest at 9 percent.',
  '$180': 'That uses one quarter of the difference.',
},
'What happens to most collection actions when a bankruptcy is filed?': {
  'They continue as usual': 'The automatic stay halts most collections.',
  'They double': 'Bankruptcy does not increase debts.',
  'They move to state court': 'Collection is paused, not moved.',
},
'Which debt is usually NOT discharged in bankruptcy?': {
  'Credit card debt': 'Card debt is usually dischargeable.',
  'Medical bills': 'Medical debt is usually dischargeable.',
  'Personal loans': 'Unsecured personal loans are usually dischargeable.',
},
'A settlement company charges 20 percent of $10,000 enrolled and settles the debt for $5,000. What is the total paid before taxes?': {
  '$5,000': 'That ignores the $2,000 fee.',
  '$2,000': 'That is only the fee.',
  '$10,000': 'That is the original debt.',
},
'A collector threatens arrest for an unpaid credit card. This is': {
  'Legal if the debt is large': 'Size does not make the threat legal.',
  'Required by Regulation F': 'Regulation F prohibits such threats.',
  'Normal practice': 'It is a prohibited practice.',
},
'Calling more than seven times in seven days about one debt is': {
  'Always allowed': 'Regulation F limits call frequency.',
  'Required to collect': 'No law requires frequent calls.',
  'Only illegal on Sundays': 'The limit applies every day.',
},
'You do not recognize a debt in a collection letter. What should you do?': {
  'Pay it to make the calls stop': 'Paying an unverified debt can mean paying the wrong party.',
  'Give the collector your bank login': 'Never share bank logins.',
  'Ignore all letters': 'Ignoring can lead to a lawsuit you do not know about.',
},
'You tell a collector in writing to stop contacting you. What happens to the debt?': {
  'It is erased': 'Stopping contact does not cancel the debt.',
  'It doubles': 'Requests do not change the balance.',
  'It moves to your employer': 'Collectors cannot transfer debts to employers.',
},
'What usually happens if you ignore a debt lawsuit?': {
  'The case is dismissed': 'Not responding usually means the creditor wins.',
  'The debt is forgiven': 'A judgment makes collection easier.',
  'Nothing': 'Default judgments are the usual result.',
},
'Weekly disposable earnings are $500. Under federal limits, what is the most that can be garnished for a consumer debt?': {
  '$282.50': 'That is the amount above $217.50; the lesser amount applies.',
  '$250': 'That uses 50 percent.',
  '$500': 'Only part of pay can be garnished.',
},
'Weekly disposable earnings are $240. What is the most that can be garnished for a consumer debt?': {
  '$60': 'That is 25 percent, but the lesser amount applies.',
  '$240': 'Only part of pay can be garnished.',
  '$0': 'Earnings above $217.50 can be partly garnished.',
},
'Which income is generally protected from garnishment by private creditors?': {
  'Overtime pay': 'Wages, including overtime, can be garnished within limits.',
  'Bonuses': 'Bonuses are earnings.',
  'Tips': 'Tips are earnings.',
},
'Can anyone legally remove accurate, timely negative information from your credit report?': {
  'Yes, for a monthly fee': 'Fees do not change the law.',
  'Yes, a lawyer can': 'Accurate, timely items stay for the legal period.',
  'Yes, after 30 days': 'The reporting periods are years, not days.',
},
'Under the Credit Repair Organizations Act, when may a credit repair company charge you?': {
  'Before any work begins': 'Advance fees are prohibited.',
  'Weekly in advance': 'Advance fees are prohibited.',
  'Only in cash': 'Payment method is not the rule; timing is.',
},
'A credit repair company charges $79 a month for 9 months. What is the total?': {
  '$79': 'That is one month.',
  '$790': 'That is 10 months.',
  '$632': 'That is 8 months.',
},
'After bankruptcy, which first step usually rebuilds credit safely?': {
  'A payday loan': 'High-cost loans add risk and rarely build credit.',
  'Several store cards at once': 'Many new accounts add inquiries and risk.',
  'A credit repair subscription': 'You can rebuild without paying for repair services.',
},
}
