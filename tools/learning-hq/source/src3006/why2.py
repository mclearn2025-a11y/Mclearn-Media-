# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'A $1,000 tax credit is worth how much to someone in the 12 percent bracket?': {
  '$120': 'That is the value of a $1,000 deduction.',
  '$880': 'Credits are not reduced by the bracket.',
  '$12': 'That misplaces the decimal.',
},
'Tax is $400 and a nonrefundable credit is $650. What is the result?': {
  'A $250 refund': 'Nonrefundable credits cannot create refunds.',
  'Tax becomes $650': 'Credits reduce tax.',
  'Tax stays $400': 'The credit applies.',
},
'Tax is $400 and a refundable credit is $650, with no withholding. What is the result?': {
  'Tax becomes $0 and nothing more': 'Refundable credits can create refunds.',
  '$250 owed': 'The credit exceeds the tax.',
  'A $650 refund': 'The credit first pays the $400 of tax.',
},
'What is the 2026 Child Tax Credit per qualifying child?': {
  '$2,000': 'That was the amount before the 2025 law.',
  '$1,700': 'That is the refundable portion.',
  '$500': 'That is the credit for other dependents.',
},
'A family has two qualifying children under 17. What is the maximum 2026 Child Tax Credit?': {
  '$2,200': 'That is for one child.',
  '$3,400': 'That is the maximum refundable amount for two.',
  '$1,000': 'That is two credits for other dependents.',
},
'A 17-year-old dependent may qualify the parent for which credit?': {
  'The full Child Tax Credit': 'The child must be under 17.',
  'The EITC only': 'The question is about dependents credits.',
  'No credit at all': 'The $500 credit may apply.',
},
'A parent pays $9,000 for care for two children. What is the most that counts for the child care credit?': {
  '$9,000': 'Expenses are capped.',
  '$3,000': 'That is the limit for one person.',
  '$7,500': 'That is the 2026 dependent care FSA limit.',
},
'What is the 2026 maximum EITC for a worker with one qualifying child?': {
  '$664': 'That is for no qualifying children.',
  '$7,316': 'That is for two children.',
  '$8,231': 'That is for three or more.',
},
'A worker has $13,000 of investment income in 2026. Can she claim the EITC?': {
  'Yes, any amount is fine': 'There is an investment income limit.',
  'Yes, if she has children': 'The limit applies with or without children.',
  'Only half of it': 'The credit is all or nothing on this test.',
},
'A student has $3,200 of qualified expenses. What is the American Opportunity Tax Credit?': {
  '$2,500': 'The maximum needs $4,000 of expenses.',
  '$3,200': 'The credit is not 100 percent of all expenses.',
  '$640': 'That is 20 percent, the Lifetime Learning rate.',
},
'An adult pays $4,500 for job-skills courses. What is the Lifetime Learning Credit?': {
  '$2,000': 'That is the maximum, which needs $10,000 of expenses.',
  '$4,500': 'The credit is 20 percent.',
  '$2,500': 'That is the AOTC maximum.',
},
'What does Form 8888 let you do?': {
  'File an extension': 'That is Form 4868.',
  'Amend a return': 'That is Form 1040-X.',
  'Report identity theft': 'That is Form 14039.',
},
'Starting with 2026 payments, a 1099-NEC is required for payments to a contractor of': {
  '$600 or more': 'That was the threshold before 2026.',
  '$400 or more': '$400 is the self-employment filing threshold.',
  '$20,000 or more': 'That is the 1099-K threshold.',
},
'Must you report $900 of tutoring income paid by payment app with no tax form?': {
  'No; there was no form': 'Forms are not required for income to be taxable.',
  'Only if over $2,000': 'That is a reporting threshold for payers, not for you.',
  'Only if paid in cash': 'Payment method does not matter.',
},
'What is the self-employment tax rate?': {
  '7.65 percent': 'That is the employee share only.',
  '12.4 percent': 'That is only the Social Security part.',
  '2.9 percent': 'That is only the Medicare part.',
},
'Net self-employment profit is $8,000. What is the self-employment tax?': {
  'About $1,224': 'That skips the 92.35 percent step.',
  'About $612': 'That uses 7.65 percent.',
  'About $565': 'That is half the SE tax.',
},
'At what net self-employment earnings must you file and pay SE tax?': {
  '$600 or more': 'That was the old 1099 threshold.',
  '$2,000 or more': 'That is the new 1099-NEC threshold.',
  '$16,100 or more': 'That is the standard deduction.',
},
'The deduction for half of self-employment tax reduces': {
  'SE tax itself': 'It does not lower SE tax.',
  'Sales tax': 'It has no effect on sales tax.',
  'Property tax': 'It has no effect on property tax.',
},
'A driver logs 6,000 business miles in 2026. What is the standard mileage deduction?': {
  '$4,200': 'That uses 70 cents.',
  '$3,930': 'That uses 65.5 cents.',
  '$6,000': 'That uses $1 per mile.',
},
'A 250-square-foot room is used only for business. What is the simplified home office deduction?': {
  '$1,500': 'That is the maximum for 300 square feet.',
  '$2,500': 'That uses $10 per square foot.',
  '$500': 'That uses $2 per square foot.',
},
'A phone is used 25 percent for business. How much of a $960 yearly bill is deductible?': {
  '$960': 'Only the business share counts.',
  '$720': 'That is the personal share.',
  '$96': 'That uses 10 percent.',
},
'Estimated tax payments are generally required if you expect to owe at least': {
  '$100': 'The threshold is higher.',
  '$400': '$400 is the SE filing threshold.',
  '$10,000': 'The threshold is lower.',
},
'When is the fourth estimated tax payment for 2026 due?': {
  'December 31, 2026': 'It is due in January.',
  'April 15, 2027': 'That is the filing deadline.',
  'September 15, 2026': 'That is the third payment.',
},
"Last year's total tax was $3,600 and AGI was under $150,000. Under the 100 percent safe harbor, what is each quarterly payment?": {
  '$990': 'That uses the 110 percent rule for higher incomes.',
  '$810': 'That uses 90 percent of last year.',
  '$3,600': 'That is the whole year.',
},
'If you cannot pay your tax bill, what should you do first?': {
  'Skip filing until you can pay': 'The failure-to-file penalty is much larger.',
  'Ignore IRS letters': 'Ignoring them leads to liens and levies.',
  'Pay a company that promises pennies on the dollar': 'That is a warning sign.',
},
'What is the failure-to-file penalty per month?': {
  '0.5 percent': 'That is the failure-to-pay penalty.',
  '10 percent': 'The rate is 5 percent.',
  '25 percent each month': '25 percent is the maximum total.',
},
'A taxpayer owes $2,400 and files on time but pays 2 months late. About how much is the failure-to-pay penalty?': {
  '$240': 'That uses 5 percent a month.',
  '$12': 'That uses one month.',
  '$120': 'That uses 5 percent once.',
},
'What is an IRS short-term payment plan?': {
  'A plan that cancels the debt': 'The debt is still owed.',
  'A 10-year loan from a bank': 'It is an IRS plan, not a bank loan.',
  'A refund advance': 'That is a preparer product.',
},
'How does the IRS usually first contact a taxpayer?': {
  'By text message': 'The IRS does not start contact by text.',
  'By social media': 'The IRS does not use social media to contact taxpayers.',
  'By a call demanding gift cards': 'That is always a scam.',
},
'What does a CP2000 notice mean?': {
  'You are under arrest': 'The IRS does not arrest by notice.',
  'You won a prize': 'It is about income.',
  'Your refund was approved': 'It proposes changes.',
},
'A CP2000 adds $800 of unreported income for a taxpayer in the 12 percent bracket. About how much tax is proposed?': {
  '$800': 'That is the income, not the tax.',
  '$176': 'That uses 22 percent.',
  '$80': 'That uses 10 percent.',
},
'Which office helps taxpayers who cannot solve IRS problems through normal channels?': {
  'The FDIC': 'The FDIC insures deposits.',
  'The SEC': 'The SEC regulates securities.',
  'The Social Security Administration': 'SSA handles benefits.',
},
'What is an Identity Protection PIN?': {
  'Your bank PIN': 'It is an IRS number, not a bank PIN.',
  'Your Social Security number': 'It is separate from the SSN.',
  'A preparer license': 'That is a PTIN.',
},
'A text says your refund is on hold and asks you to verify at a link. What should you do?': {
  'Click and verify quickly': 'This is phishing.',
  'Reply with your SSN': 'Never send your SSN by text.',
  'Forward it to friends': 'That spreads the scam.',
},
'Your e-filed return is rejected because one was already filed with your SSN. What should you do?': {
  'Ignore it': 'This is a sign of identity theft.',
  'File electronically again every day': 'It will keep being rejected.',
  'Pay a recovery company': 'Help is free.',
},
'How long should you generally keep tax records?': {
  'One month': 'That is far too short.',
  'Until you get your refund': 'The IRS can usually review returns for three years.',
  'Never; throw them out': 'You may need them for notices or audits.',
},
}
