# Worked, step-by-step solutions for money math questions, matched to questions by their exact text.
# merge.py attaches each list to the question as "steps". Keep each step short: one move per step.
STEPS = {
    "A $45 purchase is taxed at Mississippi's 7 percent general rate. What is the tax?": [
        '7 percent = 0.07.', '$45 x 0.07 = $3.15.'],
    'Gross income is $52,000 and adjustments are $2,000. What is AGI?': [
        'AGI = gross income - adjustments.', '$52,000 - $2,000 = $50,000.'],
    'A single filer has $40,000 of wages in 2026 and takes the standard deduction. What is taxable income?': [
        '2026 single standard deduction: $16,100.', '$40,000 - $16,100 = $23,900.'],
    'A single filer has $23,900 of taxable income in 2026. What is the federal income tax?': [
        '10 percent on the first $12,400: $1,240.', 'Income in the 12 percent bracket: $23,900 - $12,400 = $11,500.', '$11,500 x 0.12 = $1,380.', 'Total: $1,240 + $1,380 = $2,620.'],
    "A single filer's taxable income is $60,000 in 2026. What is the marginal tax rate?": [
        'The 12 percent bracket ends at $50,400.', 'The 22 percent bracket runs from $50,400 to $105,700.', '$60,000 is in the 22 percent bracket.'],
    'Total federal tax is $3,000 on $50,000 of wages. What is the effective rate on wages?': [
        'Effective rate = tax / income.', '$3,000 / $50,000 = 0.06 = 6 percent.'],
    'In the 22 percent bracket, about how much federal tax does a $1,500 deduction save?': [
        'Deduction value = deduction x marginal rate.', '$1,500 x 0.22 = $330.'],
    'A single Mississippi resident has $30,000 of wages in 2026. What is the Mississippi income tax?': [
        'Mississippi standard deduction (single): $2,300. Exemption: $6,000.', 'Taxable: $30,000 - $2,300 - $6,000 = $21,700.', 'First $10,000 at 0 percent; the rest at 4 percent.', '($21,700 - $10,000) x 0.04 = $11,700 x 0.04 = $468.'],
    'Biweekly gross pay is $1,400. How much Social Security and Medicare are withheld?': [
        'Social Security: $1,400 x 0.062 = $86.80.', 'Medicare: $1,400 x 0.0145 = $20.30.', 'Total: $86.80 + $20.30 = $107.10.'],
    'A worker paid $16 an hour works 45 hours in a week. With time and a half for overtime, what is gross pay?': [
        'Regular pay: 40 x $16 = $640.', 'Overtime rate: $16 x 1.5 = $24.', 'Overtime pay: 5 x $24 = $120.', 'Gross pay: $640 + $120 = $760.'],
    'A worker adds $20 of extra withholding to each biweekly paycheck. How much extra is withheld in a year?': [
        'Biweekly = 26 paychecks a year.', '$20 x 26 = $520.'],
    'A worker paid $22 an hour works 100 overtime hours at time and a half. What is the qualified overtime deduction?': [
        'Only the premium (the extra half) counts.', 'Premium per hour: $22 x 0.5 = $11.', '$11 x 100 hours = $1,100.'],
    'AGI is $60,000 and medical expenses are $7,000. How much is deductible if itemizing?': [
        'Floor: 7.5 percent of AGI = $60,000 x 0.075 = $4,500.', 'Deductible: $7,000 - $4,500 = $2,500.'],
    'Total tax is $2,600. Withholding is $2,200 and refundable credits are $700. What is the result?': [
        'Payments: $2,200 + $700 = $2,900.', 'Compare with tax: $2,900 - $2,600 = $300.', 'Payments exceed tax, so it is a $300 refund.'],
    'A $1,000 tax credit is worth how much to someone in the 12 percent bracket?': [
        'A credit reduces tax dollar for dollar.', 'The bracket does not matter: $1,000.'],
    'Is a $1,000 credit or a $1,000 deduction worth more to someone in the 12 percent bracket?': [
        'Deduction: $1,000 x 0.12 = $120 saved.', 'Credit: $1,000 saved.', 'The credit is worth more.'],
    'A $1,000 credit is worth how much to someone in the 22 percent bracket?': [
        'Credits reduce tax dollar for dollar: $1,000.'],
    'Tax is $400 and a nonrefundable credit is $650. What is the result?': [
        'The credit can reduce tax only to $0.', 'Credit used: $400. Unused: $650 - $400 = $250.'],
    'Tax is $400 and a refundable credit is $650, with no withholding. What is the result?': [
        'The credit first pays the $400 of tax.', 'The remaining $650 - $400 = $250 is refunded.'],
    'A family has two qualifying children under 17. What is the maximum 2026 Child Tax Credit?': [
        '$2,200 per child x 2 = $4,400.'],
    'A parent pays $9,000 for care for two children. What is the most that counts for the child care credit?': [
        'Limit for two or more qualifying persons: $6,000.', '$9,000 is more than the limit, so $6,000 counts.'],
    'A student has $3,200 of qualified expenses. What is the American Opportunity Tax Credit?': [
        '100 percent of the first $2,000 = $2,000.', 'Remaining expenses: $3,200 - $2,000 = $1,200.', '25 percent of $1,200 = $300.', 'Total: $2,000 + $300 = $2,300.'],
    'An adult pays $4,500 for job-skills courses. What is the Lifetime Learning Credit?': [
        'Lifetime Learning Credit = 20 percent of expenses (up to $10,000).', '$4,500 x 0.20 = $900.'],
    'Net self-employment profit is $8,000. What is the self-employment tax?': [
        'Net earnings subject to SE tax: $8,000 x 0.9235 = $7,388.', 'SE tax: $7,388 x 0.153 = about $1,130.'],
    'A driver logs 6,000 business miles in 2026. What is the standard mileage deduction?': [
        '2026 rate: 72.5 cents per mile.', '6,000 x $0.725 = $4,350.'],
    'A 250-square-foot room is used only for business. What is the simplified home office deduction?': [
        'Simplified rate: $5 per square foot, up to 300 square feet.', '250 x $5 = $1,250.'],
    'A phone is used 25 percent for business. How much of a $960 yearly bill is deductible?': [
        '$960 x 0.25 = $240.'],
    'A phone used 40 percent for business. How much of a $900 yearly bill is deductible?': [
        '$900 x 0.40 = $360.'],
    "Last year's total tax was $3,600 and AGI was under $150,000. Under the 100 percent safe harbor, what is each quarterly payment?": [
        '100 percent of last year: $3,600.', 'Four payments: $3,600 / 4 = $900.'],
    'A taxpayer owes $2,400 and files on time but pays 2 months late. About how much is the failure-to-pay penalty?': [
        'Failure-to-pay: 0.5 percent per month.', '2 months x 0.5 percent = 1 percent.', '$2,400 x 0.01 = $24 (plus interest).'],
    'A CP2000 adds $800 of unreported income for a taxpayer in the 12 percent bracket. About how much tax is proposed?': [
        '$800 x 0.12 = $96, plus interest.'],
}
