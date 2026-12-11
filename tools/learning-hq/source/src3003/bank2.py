# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Loans and Borrowing'
Q = [
('Which number best compares two loans with the same term?', ['APR', 'Monthly payment', "Lender's ad slogan", 'Down payment'], 0, 'APR includes interest and certain required fees.'),
('A $9,000 loan has a 5 percent origination fee subtracted from the proceeds. How much do you receive?', ['$8,550', '$9,000', '$9,450', '$450'], 0, '$9,000 x 0.05 = $450; $9,000 - $450 = $8,550.'),
('A loan balance is $12,000 at 6 percent APR. How much of the next payment is interest?', ['$60', '$720', '$600', '$6'], 0, '$12,000 x 0.06 / 12 = $60.'),
('Extra payments toward principal on a loan without a prepayment penalty', ['Shorten the loan and reduce total interest', 'Increase total interest', 'Raise the APR', 'Are always refused'], 0, 'Future interest is figured on a smaller balance.'),
('A dealer asks what monthly payment you want. The best response focuses on', ['The out-the-door price', 'The lowest payment possible', 'The longest term', 'Which add-ons are included'], 0, 'Negotiate the total price, not the payment.'),
('You owe $16,000 on a car worth $13,000. What is your negative equity?', ['$3,000', '$13,000', '$29,000', '$0'], 0, '$16,000 - $13,000 = $3,000.'),
('Are GAP coverage and extended warranties required to get a car loan?', ['No; they are optional', 'Yes, always', 'Only for new cars', 'Only in Mississippi'], 0, 'Add-ons are optional and often cheaper elsewhere.'),
('Which mortgage form must arrive within three business days of applying?', ['Loan Estimate', 'Closing Disclosure', 'Deed', 'W-2'], 0, 'The Loan Estimate makes offers easy to compare.'),
('One discount point costs $2,000 and saves $40 a month. What is the break-even time?', ['50 months', '20 months', '40 months', '80 months'], 0, '$2,000 / $40 = 50 months.'),
('Using a HELOC to pay off credit cards changes the debt how?', ['It becomes secured by your home', 'It disappears', 'It becomes tax-free', 'It can no longer be collected'], 0, 'Missed HELOC payments can put the home at risk.'),
('A payday loan charges $15 per $100 for 14 days. About what is the APR?', ['About 391 percent', '15 percent', 'About 36 percent', 'About 180 percent'], 0, '0.15 / 14 x 365 = about 3.91, or about 391 percent.'),
('What is the APR cap on federal credit union payday alternative loans?', ['28 percent', '18 percent', '36 percent', 'There is no cap'], 0, 'PALs are capped at 28 percent APR.'),
]
CAT2 = 'Managing and Paying Off Debt'
Q2 = [
('Gross monthly income is $4,000. Debt payments total $1,200. What is the debt-to-income ratio?', ['30 percent', '3.3 percent', '40 percent', '12 percent'], 0, '$1,200 / $4,000 = 0.30 = 30 percent.'),
('Which is usually the highest-priority debt when money is short?', ['Rent or mortgage', 'A store credit card', 'A medical collection', 'A personal loan from a friend'], 0, 'Protect housing first.'),
('Which method targets the highest interest rate first?', ['Avalanche', 'Snowball', 'Minimum-only', 'Rollover'], 0, 'The avalanche method usually saves the most interest.'),
('Debts: $700 at 15 percent, $2,000 at 25 percent, $4,000 at 8 percent. Which is first under the snowball method?', ['The $700 debt', 'The $2,000 debt', 'The $4,000 debt', 'All at once equally'], 0, 'Snowball pays the smallest balance first.'),
('Your cards average 24 percent on $6,000. A consolidation loan offers 11 percent. About how much interest is saved in the first year if the balance stays near $6,000?', ['About $780', 'About $1,440', 'About $660', 'About $130'], 0, '$6,000 x 0.24 = $1,440; $6,000 x 0.11 = $660; savings about $780.'),
('What is the most common way debt consolidation fails?', ['Running the paid-off cards back up', 'The new rate is too low', 'Paying the loan too quickly', 'Using a credit union'], 0, 'New charges on cleared cards can double the debt.'),
('Before paying under a new agreement with a creditor, you should get', ['Written confirmation of the terms', 'Nothing; a phone promise is enough', 'A gift card receipt', 'A new credit card'], 0, 'Written terms protect you later.'),
('Which hospitals must have financial assistance policies?', ['Nonprofit hospitals', 'No hospitals', 'Only veterans hospitals', 'Only private for-profit clinics'], 0, 'Nonprofit hospitals must offer financial assistance policies.'),
('A card balance of $4,000 moves from 27 percent APR to a hardship rate of 9 percent. About how much interest is saved in one year if the balance stays near $4,000?', ['$720', '$1,080', '$360', '$180'], 0, '$1,080 - $360 = $720.'),
('What happens to most collection actions when a bankruptcy is filed?', ['They are stopped by the automatic stay', 'They continue as usual', 'They double', 'They move to state court'], 0, 'The automatic stay protects the filer.'),
('Which debt is usually NOT discharged in bankruptcy?', ['Child support', 'Credit card debt', 'Medical bills', 'Personal loans'], 0, 'Support obligations survive bankruptcy.'),
('A settlement company charges 20 percent of $10,000 enrolled and settles the debt for $5,000. What is the total paid before taxes?', ['$7,000', '$5,000', '$2,000', '$10,000'], 0, '$5,000 + $2,000 = $7,000.'),
]
CAT3 = 'Collections, Court and Recovery'
Q3 = [
('A collector threatens arrest for an unpaid credit card. This is', ['Illegal; consumer debt is not a crime', 'Legal if the debt is large', 'Required by Regulation F', 'Normal practice'], 0, 'Threatening arrest for consumer debt violates the FDCPA.'),
('Calling more than seven times in seven days about one debt is', ['Presumed harassment under Regulation F', 'Always allowed', 'Required to collect', 'Only illegal on Sundays'], 0, 'The 7-in-7 rule creates a presumption of a violation.'),
('You do not recognize a debt in a collection letter. What should you do?', ['Dispute it in writing within the validation period', 'Pay it to make the calls stop', 'Give the collector your bank login', 'Ignore all letters'], 0, 'A timely dispute requires the collector to verify the debt.'),
('You tell a collector in writing to stop contacting you. What happens to the debt?', ['It still exists; the collector may contact you only to confirm or to notify of a specific action', 'It is erased', 'It doubles', 'It moves to your employer'], 0, 'A cease letter limits contact but not the debt.'),
('What usually happens if you ignore a debt lawsuit?', ['The court may enter a default judgment', 'The case is dismissed', 'The debt is forgiven', 'Nothing'], 0, 'Respond by the deadline to avoid a default judgment.'),
('Weekly disposable earnings are $500. Under federal limits, what is the most that can be garnished for a consumer debt?', ['$125', '$282.50', '$250', '$500'], 0, '25 percent is $125; $500 - $217.50 = $282.50; the lesser is $125.'),
('Weekly disposable earnings are $240. What is the most that can be garnished for a consumer debt?', ['$22.50', '$60', '$240', '$0'], 0, '25 percent is $60; $240 - $217.50 = $22.50; the lesser is $22.50.'),
('Which income is generally protected from garnishment by private creditors?', ['Social Security benefits', 'Overtime pay', 'Bonuses', 'Tips'], 0, 'Social Security, SSI and VA benefits are generally protected.'),
('Can anyone legally remove accurate, timely negative information from your credit report?', ['No', 'Yes, for a monthly fee', 'Yes, a lawyer can', 'Yes, after 30 days'], 0, 'Only inaccurate, incomplete or unverifiable information can be removed.'),
('Under the Credit Repair Organizations Act, when may a credit repair company charge you?', ['Only after the promised services are fully performed', 'Before any work begins', 'Weekly in advance', 'Only in cash'], 0, 'CROA bans advance fees.'),
('A credit repair company charges $79 a month for 9 months. What is the total?', ['$711', '$79', '$790', '$632'], 0, '$79 x 9 = $711.'),
('After bankruptcy, which first step usually rebuilds credit safely?', ['A secured card used lightly and paid on time', 'A payday loan', 'Several store cards at once', 'A credit repair subscription'], 0, 'A secured card adds positive history at low risk.'),
]
