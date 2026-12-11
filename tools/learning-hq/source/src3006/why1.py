# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'Which tax takes a higher percentage as income rises?': {
  'A sales tax': 'Sales taxes are often regressive.',
  'A flat tax': 'A flat tax uses one rate.',
  'An excise tax on gasoline': 'Excise taxes are charged per item.',
},
"A $45 purchase is taxed at Mississippi's 7 percent general rate. What is the tax?": {
  '$0.45': 'That is 1 percent.',
  '$2.25': 'That is the 5 percent grocery rate.',
  '$31.50': 'That misplaces the decimal.',
},
'What is the 2026 standard deduction for a single filer?': {
  '$15,750': 'That was the 2025 amount.',
  '$24,150': 'That is head of household.',
  '$32,200': 'That is married filing jointly.',
},
'Gross income is $52,000 and adjustments are $2,000. What is AGI?': {
  '$54,000': 'That adds adjustments instead of subtracting.',
  '$33,900': 'That also subtracts the standard deduction.',
  '$52,000': 'That ignores adjustments.',
},
'A single filer has $40,000 of wages in 2026 and takes the standard deduction. What is taxable income?': {
  '$40,000': 'That ignores the standard deduction.',
  '$7,800': 'That subtracts the joint standard deduction.',
  '$15,850': 'That subtracts the head of household deduction.',
},
'A single filer has $23,900 of taxable income in 2026. What is the federal income tax?': {
  '$2,390': 'That applies 10 percent to everything.',
  '$2,868': 'That applies 12 percent to everything.',
  '$1,240': 'That counts only the 10 percent bracket.',
},
"A single filer's taxable income is $60,000 in 2026. What is the marginal tax rate?": {
  '12 percent': 'The 12 percent bracket ends at $50,400.',
  '10 percent': 'That is the lowest bracket.',
  '24 percent': '24 percent starts at $105,700.',
},
'Total federal tax is $3,000 on $50,000 of wages. What is the effective rate on wages?': {
  '12 percent': 'That is likely the marginal rate.',
  '16.7 percent': 'That divides wages by tax and misreads it.',
  '3 percent': 'That divides by $100,000.',
},
'In the 22 percent bracket, about how much federal tax does a $1,500 deduction save?': {
  '$1,500': 'That is the value of a $1,500 credit.',
  '$180': 'That uses 12 percent.',
  '$150': 'That uses 10 percent.',
},
'A single Mississippi resident has $30,000 of wages in 2026. What is the Mississippi income tax?': {
  '$1,200': 'That taxes all $30,000 at 4 percent.',
  '$800': 'That ignores the standard deduction and exemption.',
  '$0': 'Taxable income is above $10,000.',
},
"What is Mississippi's state sales tax rate on groceries since July 1, 2025?": {
  '7 percent': 'That is the general rate.',
  '0 percent': 'Groceries are still taxed.',
  '4 percent': 'That is the income tax rate.',
},
'How does a Mississippi homeowner get the homestead exemption?': {
  'Automatically when buying a house': 'You must file.',
  'By paying a fee to the IRS': 'Homestead is a county property tax program.',
  'By renting the home to others': 'The home must be your residence.',
},
'What is the 2026 Social Security wage base?': {
  '$176,100': 'That was the 2025 wage base.',
  '$200,000': 'That is the additional Medicare threshold.',
  'No limit': 'Social Security tax stops at the wage base.',
},
'Biweekly gross pay is $1,400. How much Social Security and Medicare are withheld?': {
  '$86.80': 'That is Social Security only.',
  '$20.30': 'That is Medicare only.',
  '$214.20': 'That uses the combined 15.3 percent rate.',
},
'A worker paid $16 an hour works 45 hours in a week. With time and a half for overtime, what is gross pay?': {
  '$720': 'That pays overtime at the regular rate.',
  '$640': 'That ignores the overtime hours.',
  '$1,080': 'That pays all hours at time and a half.',
},
'Traditional 401(k) contributions are': {
  'Free of all taxes': 'FICA still applies.',
  'Taxed twice': 'They are not taxed twice.',
  'After-tax': 'That describes Roth contributions.',
},
'Which W-4 steps must every employee complete?': {
  'Step 2 only': 'Step 2 is for multiple jobs.',
  'Steps 3 and 4': 'Those are for dependents and adjustments.',
  'None': 'Steps 1 and 5 are required.',
},
'Who may claim exempt from federal income tax withholding?': {
  'Anyone under 18': 'Age alone does not qualify.',
  'Anyone who wants larger paychecks': 'Exempt status has strict rules.',
  'Only seniors': 'Age is not the test.',
},
'A worker adds $20 of extra withholding to each biweekly paycheck. How much extra is withheld in a year?': {
  '$240': 'That uses 12 paychecks.',
  '$480': 'That uses 24 paychecks.',
  '$1,040': 'That uses 52 paychecks.',
},
'By what date must employers send Form W-2?': {
  'December 31': 'W-2s cover the full year and come after it ends.',
  'April 15': 'That is the filing deadline.',
  'February 15': 'That is the deadline to renew exempt status.',
},
'A teen earned $5,000 and had $180 of federal income tax withheld but owes no tax. Why file?': {
  'To pay more tax': 'She owes no income tax.',
  'To get FICA refunded': 'Social Security and Medicare are not refunded.',
  'It changes her SSN': 'Filing does not affect the SSN.',
},
'What is the yearly limit on the 2025-2028 qualified tips deduction?': {
  '$12,500': 'That is the overtime limit for single filers.',
  '$10,000': 'That is the car loan interest limit.',
  '$6,000': 'That is the senior deduction.',
},
'A worker paid $22 an hour works 100 overtime hours at time and a half. What is the qualified overtime deduction?': {
  '$3,300': 'That is the full overtime pay.',
  '$2,200': 'That is regular pay for the hours.',
  '$550': 'That uses a quarter of the rate.',
},
'Do the new tips and overtime deductions reduce Social Security and Medicare taxes?': {
  'Yes, both': 'FICA still applies to all wages and tips.',
  'Only Medicare': 'Neither payroll tax is reduced.',
  'Only in Mississippi': 'They are federal income tax deductions.',
},
'What date decides marital status for the whole tax year?': {
  'January 1': 'The last day of the year decides.',
  'April 15': 'That is the filing deadline.',
  'The wedding anniversary': 'Only December 31 matters.',
},
'Which filing status has a $24,150 standard deduction in 2026?': {
  'Single': 'Single is $16,100.',
  'Married filing jointly': 'Joint is $32,200.',
  'Married filing separately': 'Separate is $16,100.',
},
'Generally, a qualifying child must be under what age at year-end, unless a full-time student or disabled?': {
  '17': '17 is the Child Tax Credit age limit.',
  '21': '21 is not the test.',
  '24': '24 applies to full-time students.',
},
'You should itemize deductions when': {
  'You own any property': 'Owning property alone does not decide it.',
  'You are under 25': 'Age does not decide it.',
  'You have a W-2': 'Most W-2 workers take the standard deduction.',
},
'AGI is $60,000 and medical expenses are $7,000. How much is deductible if itemizing?': {
  '$7,000': 'Only the amount above 7.5 percent of AGI counts.',
  '$4,500': 'That is 7.5 percent of AGI.',
  '$0': 'Expenses exceed the floor.',
},
'What is the 2026 SALT deduction cap for most filers?': {
  '$10,000': 'That was the cap before 2025 and returns in 2030.',
  '$20,200': 'That is for married filing separately.',
  'No cap': 'There is a cap.',
},
'What is the AGI limit for IRS Free File in the 2026 filing season?': {
  '$69,000': 'That is not the Free File limit.',
  '$100,000': 'The limit is lower.',
  'No limit': 'Free File Fillable Forms have no limit, but Free File software does.',
},
'An extension (Form 4868) gives more time to': {
  'Pay': 'Payment is still due in April.',
  'Both file and pay': 'Only filing is extended.',
  'Skip filing': 'You must still file.',
},
'Which is a warning sign about a paid tax preparer?': {
  'Having a PTIN': 'Every paid preparer must have one.',
  'Asking for all your income forms': 'That is normal.',
  'Explaining the return to you': 'That is good practice.',
},
'Most e-filed refunds with direct deposit are issued within': {
  '2 days': 'That is too fast.',
  '6 months': 'Most are much faster.',
  '1 year': 'That is far too long.',
},
'On Form 1040, what is AGI minus deductions?': {
  'Total tax': 'Tax is figured from taxable income.',
  'Gross income': 'Gross income comes before adjustments.',
  'Refund': 'The refund compares payments with tax.',
},
'Total tax is $2,600. Withholding is $2,200 and refundable credits are $700. What is the result?': {
  '$400 owed': 'That ignores refundable credits.',
  'A $2,900 refund': 'That adds instead of comparing.',
  '$1,100 owed': 'That subtracts the credit instead of adding it.',
},
}
