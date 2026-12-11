# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'How Taxes Work'
Q = [
('Which tax takes a higher percentage as income rises?', ['A progressive tax, such as the federal income tax', 'A sales tax', 'A flat tax', 'An excise tax on gasoline'], 0, 'Federal rates run from 10 to 37 percent.'),
("A $45 purchase is taxed at Mississippi's 7 percent general rate. What is the tax?", ['$3.15', '$0.45', '$2.25', '$31.50'], 0, '$45 x 0.07 = $3.15.'),
('What is the 2026 standard deduction for a single filer?', ['$16,100', '$15,750', '$24,150', '$32,200'], 0, 'The amount is adjusted for inflation each year.'),
('Gross income is $52,000 and adjustments are $2,000. What is AGI?', ['$50,000', '$54,000', '$33,900', '$52,000'], 0, 'AGI = gross income - adjustments.'),
('A single filer has $40,000 of wages in 2026 and takes the standard deduction. What is taxable income?', ['$23,900', '$40,000', '$7,800', '$15,850'], 0, '$40,000 - $16,100 = $23,900.'),
('A single filer has $23,900 of taxable income in 2026. What is the federal income tax?', ['$2,620', '$2,390', '$2,868', '$1,240'], 0, '$1,240 + ($23,900 - $12,400) x 0.12 = $1,240 + $1,380 = $2,620.'),
("A single filer's taxable income is $60,000 in 2026. What is the marginal tax rate?", ['22 percent', '12 percent', '10 percent', '24 percent'], 0, '$60,000 falls in the 22 percent bracket.'),
('Total federal tax is $3,000 on $50,000 of wages. What is the effective rate on wages?', ['6 percent', '12 percent', '16.7 percent', '3 percent'], 0, '$3,000 / $50,000 = 0.06.'),
('In the 22 percent bracket, about how much federal tax does a $1,500 deduction save?', ['$330', '$1,500', '$180', '$150'], 0, '$1,500 x 0.22 = $330.'),
('A single Mississippi resident has $30,000 of wages in 2026. What is the Mississippi income tax?', ['$468', '$1,200', '$800', '$0'], 0, 'Taxable: $30,000 - $2,300 - $6,000 = $21,700. Tax: ($21,700 - $10,000) x 0.04 = $468.'),
("What is Mississippi's state sales tax rate on groceries since July 1, 2025?", ['5 percent', '7 percent', '0 percent', '4 percent'], 0, 'The reduced grocery rate helps lower-income families.'),
('How does a Mississippi homeowner get the homestead exemption?', ['By living in the home and filing with the county by the deadline', 'Automatically when buying a house', 'By paying a fee to the IRS', 'By renting the home to others'], 0, 'The deadline is generally April 1.'),
]
CAT2 = 'Taxes on Your Paycheck'
Q2 = [
('What is the 2026 Social Security wage base?', ['$184,500', '$176,100', '$200,000', 'No limit'], 0, 'Medicare tax has no wage base.'),
('Biweekly gross pay is $1,400. How much Social Security and Medicare are withheld?', ['$107.10', '$86.80', '$20.30', '$214.20'], 0, '$1,400 x 0.0765 = $107.10.'),
('A worker paid $16 an hour works 45 hours in a week. With time and a half for overtime, what is gross pay?', ['$760', '$720', '$640', '$1,080'], 0, '40 x $16 = $640; 5 x $24 = $120; total $760.'),
('Traditional 401(k) contributions are', ['Pre-tax for income tax but still subject to Social Security and Medicare', 'Free of all taxes', 'Taxed twice', 'After-tax'], 0, 'They lower taxable wages for income tax only.'),
('Which W-4 steps must every employee complete?', ['Steps 1 and 5', 'Step 2 only', 'Steps 3 and 4', 'None'], 0, 'Other steps depend on your situation.'),
('Who may claim exempt from federal income tax withholding?', ['Someone with no federal income tax liability last year who expects none this year', 'Anyone under 18', 'Anyone who wants larger paychecks', 'Only seniors'], 0, 'Exempt status must be renewed by February 15 each year.'),
('A worker adds $20 of extra withholding to each biweekly paycheck. How much extra is withheld in a year?', ['$520', '$240', '$480', '$1,040'], 0, '$20 x 26 = $520.'),
('By what date must employers send Form W-2?', ['January 31', 'December 31', 'April 15', 'February 15'], 0, 'Wait for every W-2 before filing.'),
('A teen earned $5,000 and had $180 of federal income tax withheld but owes no tax. Why file?', ['To get the $180 refunded', 'To pay more tax', 'To get FICA refunded', 'It changes her SSN'], 0, 'Filing is the only way to recover withholding.'),
('What is the yearly limit on the 2025-2028 qualified tips deduction?', ['$25,000', '$12,500', '$10,000', '$6,000'], 0, 'It phases out above $150,000 of modified AGI ($300,000 joint).'),
('A worker paid $22 an hour works 100 overtime hours at time and a half. What is the qualified overtime deduction?', ['$1,100', '$3,300', '$2,200', '$550'], 0, 'Premium: $22 x 0.5 = $11; $11 x 100 = $1,100.'),
('Do the new tips and overtime deductions reduce Social Security and Medicare taxes?', ['No; they reduce federal income tax only', 'Yes, both', 'Only Medicare', 'Only in Mississippi'], 0, 'Check Mississippi rules separately.'),
]
CAT3 = 'Filing Your Return'
Q3 = [
('What date decides marital status for the whole tax year?', ['December 31', 'January 1', 'April 15', 'The wedding anniversary'], 0, 'Married on December 31 means married for the year.'),
('Which filing status has a $24,150 standard deduction in 2026?', ['Head of household', 'Single', 'Married filing jointly', 'Married filing separately'], 0, 'Head of household requires paying over half the cost of a home for a qualifying person.'),
('Generally, a qualifying child must be under what age at year-end, unless a full-time student or disabled?', ['19', '17', '21', '24'], 0, 'The child must also be younger than the taxpayer.'),
('You should itemize deductions when', ['Itemized deductions exceed the standard deduction', 'You own any property', 'You are under 25', 'You have a W-2'], 0, 'Take whichever is larger.'),
('AGI is $60,000 and medical expenses are $7,000. How much is deductible if itemizing?', ['$2,500', '$7,000', '$4,500', '$0'], 0, '7.5 percent of $60,000 = $4,500; $7,000 - $4,500 = $2,500.'),
('What is the 2026 SALT deduction cap for most filers?', ['$40,400', '$10,000', '$20,200', 'No cap'], 0, 'It is reduced for modified AGI above $505,000.'),
('What is the AGI limit for IRS Free File in the 2026 filing season?', ['$89,000', '$69,000', '$100,000', 'No limit'], 0, 'Start at IRS.gov to be sure the service is free.'),
('An extension (Form 4868) gives more time to', ['File, but not to pay', 'Pay', 'Both file and pay', 'Skip filing'], 0, 'Extended returns are due October 15.'),
('Which is a warning sign about a paid tax preparer?', ['Refusing to sign the return or include a PTIN', 'Having a PTIN', 'Asking for all your income forms', 'Explaining the return to you'], 0, 'These are sometimes called ghost preparers.'),
('Most e-filed refunds with direct deposit are issued within', ['21 days', '2 days', '6 months', '1 year'], 0, 'Refunds with EITC or ACTC cannot be issued before mid-February.'),
('On Form 1040, what is AGI minus deductions?', ['Taxable income', 'Total tax', 'Gross income', 'Refund'], 0, 'Brackets apply to taxable income.'),
('Total tax is $2,600. Withholding is $2,200 and refundable credits are $700. What is the result?', ['A $300 refund', '$400 owed', 'A $2,900 refund', '$1,100 owed'], 0, 'Payments $2,900 - tax $2,600 = $300 refund.'),
]
