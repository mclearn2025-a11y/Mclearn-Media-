# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Credits and Refunds'
Q = [
('A $1,000 tax credit is worth how much to someone in the 12 percent bracket?', ['$1,000', '$120', '$880', '$12'], 0, 'Credits reduce tax dollar for dollar.'),
('Tax is $400 and a nonrefundable credit is $650. What is the result?', ['Tax becomes $0; $250 of the credit is unused', 'A $250 refund', 'Tax becomes $650', 'Tax stays $400'], 0, 'Nonrefundable credits stop at zero.'),
('Tax is $400 and a refundable credit is $650, with no withholding. What is the result?', ['A $250 refund', 'Tax becomes $0 and nothing more', '$250 owed', 'A $650 refund'], 0, '$650 - $400 = $250.'),
('What is the 2026 Child Tax Credit per qualifying child?', ['$2,200', '$2,000', '$1,700', '$500'], 0, 'The child must be under 17 at year-end.'),
('A family has two qualifying children under 17. What is the maximum 2026 Child Tax Credit?', ['$4,400', '$2,200', '$3,400', '$1,000'], 0, '$2,200 x 2 = $4,400.'),
('A 17-year-old dependent may qualify the parent for which credit?', ['The $500 credit for other dependents', 'The full Child Tax Credit', 'The EITC only', 'No credit at all'], 0, 'It is nonrefundable.'),
('A parent pays $9,000 for care for two children. What is the most that counts for the child care credit?', ['$6,000', '$9,000', '$3,000', '$7,500'], 0, 'Two or more qualifying persons: up to $6,000.'),
('What is the 2026 maximum EITC for a worker with one qualifying child?', ['$4,427', '$664', '$7,316', '$8,231'], 0, 'Amounts are adjusted each year.'),
('A worker has $13,000 of investment income in 2026. Can she claim the EITC?', ['No; investment income must be $12,200 or less', 'Yes, any amount is fine', 'Yes, if she has children', 'Only half of it'], 0, 'The limit is adjusted yearly.'),
('A student has $3,200 of qualified expenses. What is the American Opportunity Tax Credit?', ['$2,300', '$2,500', '$3,200', '$640'], 0, '$2,000 + 25 percent of $1,200 = $2,000 + $300 = $2,300.'),
('An adult pays $4,500 for job-skills courses. What is the Lifetime Learning Credit?', ['$900', '$2,000', '$4,500', '$2,500'], 0, '20 percent of $4,500 = $900.'),
('What does Form 8888 let you do?', ['Split a refund among up to three accounts', 'File an extension', 'Amend a return', 'Report identity theft'], 0, 'It helps automate saving from a refund.'),
]
CAT2 = 'Self-Employment and Side Income'
Q2 = [
('Starting with 2026 payments, a 1099-NEC is required for payments to a contractor of', ['$2,000 or more', '$600 or more', '$400 or more', '$20,000 or more'], 0, 'All income is reportable either way.'),
('Must you report $900 of tutoring income paid by payment app with no tax form?', ['Yes; all business income must be reported', 'No; there was no form', 'Only if over $2,000', 'Only if paid in cash'], 0, 'Report it on Schedule C.'),
('What is the self-employment tax rate?', ['15.3 percent', '7.65 percent', '12.4 percent', '2.9 percent'], 0, 'Applied to 92.35 percent of net earnings.'),
('Net self-employment profit is $8,000. What is the self-employment tax?', ['About $1,130', 'About $1,224', 'About $612', 'About $565'], 0, '$8,000 x 0.9235 x 0.153 = about $1,130.'),
('At what net self-employment earnings must you file and pay SE tax?', ['$400 or more', '$600 or more', '$2,000 or more', '$16,100 or more'], 0, 'Even teens with small businesses may need to file.'),
('The deduction for half of self-employment tax reduces', ['Income tax, by lowering AGI', 'SE tax itself', 'Sales tax', 'Property tax'], 0, 'It is an adjustment to income.'),
('A driver logs 6,000 business miles in 2026. What is the standard mileage deduction?', ['$4,350', '$4,200', '$3,930', '$6,000'], 0, '6,000 x $0.725 = $4,350.'),
('A 250-square-foot room is used only for business. What is the simplified home office deduction?', ['$1,250', '$1,500', '$2,500', '$500'], 0, '250 x $5 = $1,250.'),
('A phone is used 25 percent for business. How much of a $960 yearly bill is deductible?', ['$240', '$960', '$720', '$96'], 0, '$960 x 0.25 = $240.'),
('Estimated tax payments are generally required if you expect to owe at least', ['$1,000 after withholding and refundable credits', '$100', '$400', '$10,000'], 0, 'Many self-employed people must pay quarterly.'),
('When is the fourth estimated tax payment for 2026 due?', ['January 15, 2027', 'December 31, 2026', 'April 15, 2027', 'September 15, 2026'], 0, 'The others are April 15, June 15 and September 15.'),
("Last year's total tax was $3,600 and AGI was under $150,000. Under the 100 percent safe harbor, what is each quarterly payment?", ['$900', '$990', '$810', '$3,600'], 0, '$3,600 / 4 = $900.'),
]
CAT3 = 'Tax Problems and Planning'
Q3 = [
('If you cannot pay your tax bill, what should you do first?', ['File on time and set up a payment plan', 'Skip filing until you can pay', 'Ignore IRS letters', 'Pay a company that promises pennies on the dollar'], 0, 'Filing on time keeps penalties smaller.'),
('What is the failure-to-file penalty per month?', ['5 percent of unpaid tax, up to 25 percent', '0.5 percent', '10 percent', '25 percent each month'], 0, 'File even if you cannot pay.'),
('A taxpayer owes $2,400 and files on time but pays 2 months late. About how much is the failure-to-pay penalty?', ['$24', '$240', '$12', '$120'], 0, '0.5 percent x 2 = 1 percent; $2,400 x 0.01 = $24.'),
('What is an IRS short-term payment plan?', ['Up to 180 days to pay a balance', 'A plan that cancels the debt', 'A 10-year loan from a bank', 'A refund advance'], 0, 'Penalties and interest continue but the plan avoids collection.'),
('How does the IRS usually first contact a taxpayer?', ['By mail', 'By text message', 'By social media', 'By a call demanding gift cards'], 0, 'Check notices in your IRS Online Account.'),
('What does a CP2000 notice mean?', ['Income reported to the IRS does not match your return', 'You are under arrest', 'You won a prize', 'Your refund was approved'], 0, 'Agree or disagree with documents by the deadline.'),
('A CP2000 adds $800 of unreported income for a taxpayer in the 12 percent bracket. About how much tax is proposed?', ['$96', '$800', '$176', '$80'], 0, '$800 x 0.12 = $96, plus interest.'),
('Which office helps taxpayers who cannot solve IRS problems through normal channels?', ['The Taxpayer Advocate Service', 'The FDIC', 'The SEC', 'The Social Security Administration'], 0, 'There is a TAS office in Jackson, Mississippi.'),
('What is an Identity Protection PIN?', ['A six-digit number that must be on returns filed with your SSN', 'Your bank PIN', 'Your Social Security number', 'A preparer license'], 0, 'Returns without it are rejected.'),
('A text says your refund is on hold and asks you to verify at a link. What should you do?', ['Do not click; check your IRS Online Account directly and report the text', 'Click and verify quickly', 'Reply with your SSN', 'Forward it to friends'], 0, 'The IRS does not start contact by text.'),
('Your e-filed return is rejected because one was already filed with your SSN. What should you do?', ['File a paper return with Form 14039 and visit IdentityTheft.gov', 'Ignore it', 'File electronically again every day', 'Pay a recovery company'], 0, 'Then request an IP PIN.'),
('How long should you generally keep tax records?', ['At least three years after filing', 'One month', 'Until you get your refund', 'Never; throw them out'], 0, 'Keep some records longer, such as for property.'),
]
