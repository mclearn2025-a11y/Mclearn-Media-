UNIT = {
"title": "Taxes on Your Paycheck",
"summary": "Reading a pay stub, Social Security and Medicare taxes with 2026 limits, filling out Form W-4 and adjusting withholding, first-job tax forms and filing rules for teens, and the new tips, overtime, car loan and senior deductions for 2025 through 2028.",
"lessons": [
{
"title": "Reading a pay stub",
"objective": "Read each part of a pay stub, calculate Social Security and Medicare taxes, and explain the difference between gross pay and net pay.",
"content": """Your pay stub (or earnings statement) shows what you earned and where it went. Checking it every payday helps you catch mistakes and understand your taxes.

Parts of a pay stub:
- Pay period and pay date: the dates worked and the date paid. Common schedules are weekly, every two weeks (biweekly, 26 paychecks a year), twice a month (24) and monthly (12).
- Gross pay: total earnings before anything is taken out: hours x hourly rate, or salary for the period, plus overtime, tips reported through payroll, bonuses and commissions.
- Pre-tax deductions: amounts taken out before income tax is figured, such as traditional 401(k) or 403(b) contributions, health insurance premiums and HSA or FSA contributions. Retirement contributions are pre-tax for income tax but still subject to Social Security and Medicare.
- Taxes withheld: federal income tax, state income tax (Mississippi), Social Security and Medicare.
- After-tax deductions: Roth 401(k) contributions, union dues, garnishments and some insurance.
- Net pay: what is deposited or paid to you ("take-home pay").
- Year-to-date (YTD) totals: running totals for the year, useful for checking withholding and for taxes.

Social Security and Medicare (FICA) for 2026:
- Social Security: 6.2 percent of wages up to the wage base of $184,500. Wages above that amount are not taxed for Social Security that year.
- Medicare: 1.45 percent of all wages, plus an extra 0.9 percent on wages above $200,000 (single).
- Employers pay a matching 6.2 percent and 1.45 percent.
- Total employee FICA for most workers: 7.65 percent of wages.
FICA funds Social Security retirement, disability and survivor benefits and Medicare. Working and paying FICA earns you credits toward future benefits; check your record at SSA.gov.

Federal and Mississippi income tax withholding. Employers withhold income tax from each paycheck based on your Form W-4 (Lesson 2) and Mississippi's withholding form (Form 89-350), using tables from the IRS and DOR. Withholding is an estimate of your yearly tax, spread over the year.

Common pay stub problems to check:
- Wrong hours or rate.
- Missing overtime. Under federal law, most hourly workers must be paid 1.5 times their regular rate for hours over 40 in a workweek.
- Wrong filing status or withholding.
- Deductions you did not authorize.
- Wrong name or Social Security number (which affects your Social Security record).
Report errors to payroll right away and keep copies of your stubs.

Budgeting with net pay. Plan your budget on net pay, not gross. Many first-time workers are surprised that net pay is often 75 to 85 percent of gross pay, or less with benefits.

Pay cards and direct deposit. Employers can pay by direct deposit, check or payroll card, but under federal rules you generally cannot be required to receive wages only on a payroll card with fees. Know your options and the card's fees.

Tips and the pay stub. Tipped workers must report cash tips to their employer (generally by the 10th of the next month if tips are $20 or more in a month). Reported tips appear on the stub and are subject to income tax and FICA. Unreported tips still count as income.""",
"example": """Show me: a biweekly pay stub in Mississippi.

Jasmine earns $1,600 gross every two weeks. She puts 5 percent into a traditional 401(k).
- 401(k): $1,600 x 0.05 = $80 (pre-tax for income tax).
- Social Security: $1,600 x 0.062 = $99.20.
- Medicare: $1,600 x 0.0145 = $23.20.
- Federal income tax withheld: about $99.
- Mississippi income tax withheld: about $33.
- Net pay: $1,600 - $80 - $99.20 - $23.20 - $99 - $33 = $1,265.60, about 79 percent of gross.""",
"terms": [
{"t": "Gross pay", "d": "Total earnings before any deductions or taxes."},
{"t": "Net pay", "d": "Take-home pay after taxes and deductions."},
{"t": "FICA", "d": "Social Security (6.2 percent up to $184,500 in 2026) and Medicare (1.45 percent) payroll taxes."},
{"t": "Year-to-date (YTD)", "d": "Running totals from the start of the year."},
],
"apply": "Using a real pay stub (cover private numbers) or a sample, label every line, recalculate Social Security and Medicare, and find what percent of gross pay is net pay. List one thing you would check with payroll.",
"practice": [
{"task": "Weekly gross pay is $520. How much is withheld for Social Security and Medicare combined?", "answer": "$520 x 0.0765 = $39.78."},
{"task": "A worker earns $15 an hour and works 44 hours in a week, with overtime at 1.5 times. What is gross pay?", "answer": "40 x $15 = $600; 4 x $22.50 = $90; total $690."},
],
"quiz": [
{"q": "What is the 2026 Social Security wage base?", "choices": ["$168,600", "$176,100", "$184,500", "No limit"], "answer": 2, "explanation": "Wages above $184,500 are not taxed for Social Security in 2026."},
{"q": "What is the total employee FICA rate for most workers?", "choices": ["6.2 percent", "1.45 percent", "7.65 percent", "15.3 percent"], "answer": 2, "explanation": "6.2 + 1.45 = 7.65 percent; 15.3 percent includes the employer's share."},
{"q": "Traditional 401(k) contributions are", "choices": ["Free of all taxes", "Pre-tax for income tax but still subject to FICA", "After-tax", "Taxed twice"], "answer": 1, "explanation": "Social Security and Medicare still apply."},
],
"sources": [["SSA: 2026 Social Security changes", "https://www.ssa.gov/news/press/factsheets/colafacts2026.pdf"], ["IRS: Topic 751, Social Security and Medicare withholding rates", "https://www.irs.gov/taxtopics/tc751"], ["U.S. Department of Labor: overtime pay", "https://www.dol.gov/agencies/whd/overtime"]],
},
{
"title": "Form W-4 and withholding",
"objective": "Complete Form W-4 for common situations, decide whether to adjust withholding, and use the IRS Tax Withholding Estimator.",
"content": """When you start a job, you fill out Form W-4, Employee's Withholding Certificate. It tells your employer how much federal income tax to withhold from each paycheck. Mississippi uses its own form (Form 89-350) for state withholding.

Why withholding matters. The U.S. tax system is "pay as you go": tax is collected during the year as you earn. If too little is withheld, you may owe a balance and possibly a penalty at tax time. If too much is withheld, you get a refund, but you have lent the government money without interest all year.

The W-4 has five steps:
1. Personal information and filing status (single or married filing separately, married filing jointly, or head of household). Everyone completes this step.
2. Multiple jobs or spouse works. Complete this if you have more than one job at a time or are married filing jointly and your spouse also works. You can use the IRS estimator, a worksheet, or check a box if there are only two jobs with similar pay.
3. Claim dependents and other credits. If your income is under the limits, enter amounts for qualifying children and other dependents.
4. Other adjustments (optional): (a) other income not from jobs, such as interest, so more is withheld; (b) deductions beyond the standard deduction, so less is withheld; (c) extra withholding per paycheck.
5. Sign and date.
For a single person with one job and no dependents, completing Steps 1 and 5 is usually enough.

Claiming exempt. You can claim exemption from federal income tax withholding only if you had no federal income tax liability last year and expect none this year. Many teens with low summer earnings qualify. Exempt status must be renewed each year by February 15. Claiming exempt does not stop Social Security and Medicare withholding.

When to update your W-4:
- You start a second job or your spouse starts working.
- You marry, divorce or have a child.
- You get a large raise or bonus, or start side work.
- You received a large refund or owed a large balance last year.
- New tax laws change your tax (for example, new deductions for tips or overtime may mean less withholding is needed).

The IRS Tax Withholding Estimator. The free estimator at IRS.gov uses your pay stubs and last year's return to recommend W-4 entries. It is the most accurate way to set withholding. Have your most recent pay stub handy.

Refund or no refund? A big refund feels good, but it means you had less money during the year. Some people prefer it as forced savings. A balanced approach aims for a small refund or small balance due. If you owe more than $1,000 at filing, you may face an underpayment penalty unless your withholding met safe harbor amounts (generally 90 percent of this year's tax or 100 percent of last year's).

Mississippi withholding. Form 89-350 asks for filing status and exemptions under Mississippi's rules. Employees who live in Mississippi and work in another state, or the reverse, may need to look at both states' rules.

Keep copies. Keep a copy of each W-4 you submit and check your next pay stub to confirm the change took effect.

Avoid W-4 scams. Your employer may ask for a W-4, but no legitimate company will ask you to submit a W-4 by text or to a stranger. Phishing emails pretending to be payroll may try to change your direct deposit; verify any request in person or by a known phone number.""",
"example": """Show me: adjusting withholding.

Darnell owed $900 last year because he worked two part-time jobs and each employer withheld as if it were his only job. This year he uses the IRS Tax Withholding Estimator, which recommends checking the Step 2 box on both W-4s. His withholding rises by about $35 a paycheck at each job, and he expects to owe close to $0 next spring.""",
"terms": [
{"t": "Form W-4", "d": "The form telling an employer how much federal income tax to withhold."},
{"t": "Withholding", "d": "Tax taken from each paycheck and sent to the government."},
{"t": "Exempt from withholding", "d": "Status for people with no income tax liability last year and none expected this year; renewed yearly."},
{"t": "Tax Withholding Estimator", "d": "A free IRS tool that recommends W-4 entries."},
],
"apply": "Fill out a blank Form W-4 (from IRS.gov) for two sample people: a single student with one summer job, and a married parent of two with a working spouse. Explain each step you completed. Do not enter real Social Security numbers.",
"practice": [
{"task": "A worker wants $25 extra withheld each biweekly paycheck. How much extra is withheld in a year?", "answer": "$25 x 26 = $650."},
],
"quiz": [
{"q": "Which W-4 steps must everyone complete?", "choices": ["Steps 1 and 5", "Steps 2 and 3", "Step 4 only", "None"], "answer": 0, "explanation": "Other steps apply to specific situations."},
{"q": "Who can claim exempt from federal income tax withholding?", "choices": ["Anyone under 21", "People with no tax liability last year and none expected this year", "Anyone who wants a bigger paycheck", "Only retirees"], "answer": 1, "explanation": "Exempt status must be renewed each year."},
{"q": "A large refund means", "choices": ["You earned interest from the IRS", "Too much was withheld during the year", "You owe a penalty", "You must amend your return"], "answer": 1, "explanation": "It is your own overpaid money returned without interest."},
],
"sources": [["IRS: Form W-4", "https://www.irs.gov/forms-pubs/about-form-w-4"], ["IRS: Tax Withholding Estimator", "https://www.irs.gov/individuals/tax-withholding-estimator"], ["Mississippi DOR: withholding forms", "https://www.dor.ms.gov/business/withholding"]],
},
{
"title": "Your first job: W-2s, teens and filing rules",
"objective": "Explain first-job tax forms, decide when a teen or young adult must or should file, and handle dependency on a parent's return.",
"content": """Your first job brings new tax paperwork. Understanding it early prevents surprises.

Forms you will see:
- Form I-9: proves you are allowed to work in the U.S. (identity and work authorization).
- Form W-4 and Mississippi Form 89-350: for withholding.
- Form W-2, Wage and Tax Statement: sent by your employer by January 31 each year, showing your wages and taxes withheld for the past year. You need it to file your return. Each job gives a separate W-2.
- Form 1099-NEC: sent if you were paid as an independent contractor (not an employee) for $2,000 or more starting with 2026 payments (the threshold was $600 before). You must report all self-employment income, even without a 1099 (Unit 5).

Employee or contractor? Employees have taxes withheld and get W-2s. Independent contractors receive gross pay with nothing withheld and must pay income tax and self-employment tax themselves. Employers must classify workers correctly based on how much control they have over the work; misclassification can cost workers benefits and protections.

Do you have to file? For 2026, a single person under 65 who is not a dependent generally must file if gross income is more than $16,100. Dependents (such as students claimed by parents) generally must file if earned income is more than their standard deduction, which for a dependent is limited (generally to earned income plus a small amount, up to the full standard deduction), or if unearned income such as interest is more than a set amount. Anyone with $400 or more of net self-employment earnings must file.

Should you file even if not required? Often yes:
- To get a refund of federal or Mississippi income tax withheld.
- To claim refundable credits, such as the Earned Income Tax Credit (for those who qualify) or the refundable part of the American Opportunity Credit.
- To start a record and avoid future identity theft issues.

Being a dependent. If your parent can claim you as a dependent, you must check the box saying someone can claim you, and you cannot claim yourself or others. A qualifying child generally must be under 19 at year-end, or under 24 and a full-time student, live with the parent more than half the year and not provide more than half of their own support. Families should agree on who claims whom to avoid rejected returns.

Example filing situations:
- A 16-year-old earns $4,500 at a summer job with $150 of federal income tax withheld. She is not required to file, but filing gets her $150 back.
- A 20-year-old full-time student earns $18,000 in wages. He must file because his wages exceed the standard deduction.
- A 17-year-old earns $1,200 mowing lawns as self-employed. She must file because net self-employment earnings are $400 or more, and she owes self-employment tax.

Mississippi filing. Mississippi residents generally must file a state return if they had Mississippi tax withheld or their gross income exceeds their Mississippi exemption plus standard deduction. Filing gets back any Mississippi tax withheld.

Social Security number and records. Protect your SSN. Give it only to your employer, bank and other trusted parties that need it for tax reporting. Keep W-2s and returns for at least three years.

Free help. Many young people qualify for IRS Free File (for AGI up to $89,000 in the 2026 filing season) or free help from Volunteer Income Tax Assistance (VITA) sites. Unit 3 covers filing options.""",
"example": """Show me: a teen's first return.

Maya, 17, earned $6,200 in wages from a grocery store. Her W-2 shows $210 federal and $85 Mississippi income tax withheld. Her parents claim her as a dependent.
- Federal: her wages are below the dependent standard deduction, so she owes $0 federal income tax. She files to get back $210.
- Mississippi: her Mississippi taxable income is well under the $10,000 that is taxed at 0 percent, so she owes $0 and files to get back $85.
Her Social Security and Medicare ($474.30) are not refunded; they count toward her future benefits.""",
"terms": [
{"t": "Form W-2", "d": "An employer's yearly statement of wages and taxes withheld, due by January 31."},
{"t": "Form 1099-NEC", "d": "A form reporting payments of $2,000 or more (from 2026) to an independent contractor."},
{"t": "Dependent", "d": "A person, such as a child, whom another taxpayer can claim on their return."},
{"t": "Independent contractor", "d": "A self-employed worker paid without tax withholding."},
],
"apply": "For three sample young workers (a teen with a summer job, a student working part time, and a teen with lawn-care income), decide whether each must file, should file, and which forms they need. Explain why.",
"practice": [
{"task": "A teen earns $6,200 in wages. How much Social Security and Medicare are withheld?", "answer": "$6,200 x 0.0765 = $474.30."},
],
"quiz": [
{"q": "By what date must employers send Form W-2?", "choices": ["December 31", "January 31", "April 15", "June 30"], "answer": 1, "explanation": "W-2s are due to employees by January 31."},
{"q": "Starting with 2026 payments, a 1099-NEC is generally required for contractor payments of", "choices": ["$400 or more", "$600 or more", "$2,000 or more", "$20,000 or more"], "answer": 2, "explanation": "The threshold rose from $600 to $2,000 for 2026."},
{"q": "A teen had income tax withheld but is not required to file. Why file anyway?", "choices": ["To pay more tax", "To get the withheld income tax refunded", "It is illegal not to", "To change their SSN"], "answer": 1, "explanation": "Only filing returns the withholding."},
],
"sources": [["IRS: tax tips for students and young workers", "https://www.irs.gov/individuals/students"], ["IRS: Publication 501, dependents, standard deduction and filing information", "https://www.irs.gov/publications/p501"], ["IRS: independent contractor or employee?", "https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee"]],
},
{
"title": "Tips, overtime and other new deductions (2025-2028)",
"objective": "Explain the temporary federal deductions for tips, overtime, car loan interest and seniors, their limits and phase-outs, and calculate their value.",
"content": """The 2025 federal tax law created several new deductions for tax years 2025 through 2028. They can lower federal income tax for many workers. They are available whether or not you itemize, and they are claimed on the federal return. They do not reduce Social Security and Medicare taxes, and state rules may differ, so check the Mississippi DOR for state treatment.

Deduction for qualified tips:
- Workers in occupations that customarily received tips (as listed by the IRS, such as servers, bartenders, hairstylists and delivery drivers) can deduct qualified tips up to $25,000 a year.
- Tips must be voluntary and reported, such as on a W-2 or 1099. Mandatory service charges do not count.
- The deduction phases out for modified AGI above $150,000 ($300,000 married filing jointly).
- Married couples must file jointly to claim it, and you need a valid Social Security number.
- Tips are still subject to Social Security and Medicare taxes.

Deduction for qualified overtime:
- Workers can deduct the "premium" part of overtime pay required by the Fair Labor Standards Act: the extra half in "time and a half," not the whole overtime paycheck.
- Limit: $12,500 a year ($25,000 married filing jointly).
- Phases out above modified AGI of $150,000 ($300,000 joint).
- Employers report qualified overtime; check your W-2 or a separate statement.
Example: a worker paid $20 an hour gets $30 for each overtime hour. The deductible premium is $10 per overtime hour.

Deduction for car loan interest:
- Interest paid on a loan to buy a new personal-use vehicle (car, SUV, truck, van or motorcycle) with final assembly in the United States, for loans made after December 31, 2024.
- Up to $10,000 of interest a year.
- Phases out above modified AGI of $100,000 ($200,000 joint).
- Used cars, leases and business vehicles do not qualify. You must report the vehicle identification number (VIN).

Enhanced deduction for seniors:
- An extra $6,000 deduction for each person age 65 or older (on top of the existing additional standard deduction for age).
- Phases out above modified AGI of $75,000 ($150,000 joint).

Charitable deduction for non-itemizers (starting 2026): people who take the standard deduction can deduct up to $1,000 ($2,000 joint) of cash gifts to qualified charities (not donor-advised funds).

What these deductions are worth. A deduction saves tax equal to the deduction times your marginal rate. A server in the 12 percent bracket with $8,000 of qualified tips saves about $960 in federal income tax.

Records to keep:
- Tip records (daily logs, employer reports).
- Pay stubs showing overtime hours and rates.
- Car purchase contracts and loan interest statements (with the VIN).
- Receipts for charitable gifts.

Withholding. If you will claim these deductions, the IRS estimator may suggest reducing withholding with Step 4(b) on Form W-4, so you get more in each paycheck instead of a large refund.

Temporary rules. Unless Congress extends them, these deductions end after 2028. Plans built on them should note the end date. Details depend on IRS guidance, which continues to be updated.""",
"example": """Show me: a tipped worker's deduction.

Gabriel is a server in Biloxi earning $24,000 in wages plus $14,000 in reported tips (single, 2026). His AGI is $38,000.
- Standard deduction: $16,100.
- Tips deduction: $14,000.
- Taxable income: $38,000 - $16,100 - $14,000 = $7,900.
- Federal income tax: $7,900 x 0.10 = $790.
Without the tips deduction, taxable income would be $21,900 and tax $2,380. The deduction saves him $1,590. He still owes Social Security and Medicare on all $38,000.""",
"terms": [
{"t": "Qualified tips deduction", "d": "A 2025-2028 deduction of up to $25,000 of reported, voluntary tips in tipped occupations."},
{"t": "Qualified overtime deduction", "d": "A 2025-2028 deduction of the overtime premium, up to $12,500 ($25,000 joint)."},
{"t": "Phase-out", "d": "A range of income over which a deduction or credit shrinks to zero."},
{"t": "Modified AGI", "d": "AGI with certain items added back, used to test eligibility."},
],
"apply": "For a sample worker with tips or overtime, calculate federal taxable income and tax with and without the new deduction for 2026. Note which records the worker should keep and the year the deduction is scheduled to end.",
"practice": [
{"task": "A worker paid $18 an hour works 200 overtime hours at time and a half in 2026. What is the qualified overtime deduction?", "answer": "Premium per hour: $18 x 0.5 = $9. $9 x 200 = $1,800."},
{"task": "A single worker in the 12 percent bracket has $5,000 of qualified tips. About how much federal tax does the deduction save?", "answer": "$5,000 x 0.12 = $600."},
],
"quiz": [
{"q": "What is the yearly limit on the qualified tips deduction?", "choices": ["$5,000", "$12,500", "$25,000", "No limit"], "answer": 2, "explanation": "It phases out above $150,000 modified AGI ($300,000 joint)."},
{"q": "Which part of overtime pay is deductible?", "choices": ["The whole overtime paycheck", "The premium (extra half) part", "None", "Only Sunday overtime"], "answer": 1, "explanation": "Up to $12,500 ($25,000 joint)."},
{"q": "Do the tips and overtime deductions reduce Social Security and Medicare taxes?", "choices": ["Yes", "No", "Only for students", "Only in Mississippi"], "answer": 1, "explanation": "They reduce federal income tax only."},
],
"sources": [["IRS: One Big Beautiful Bill provisions", "https://www.irs.gov/newsroom/one-big-beautiful-bill-provisions"], ["IRS: no tax on tips and overtime guidance", "https://www.irs.gov/newsroom/treasury-irs-provide-guidance-for-individuals-who-received-tips-or-overtime-during-tax-year-2025"], ["Mississippi DOR: individual income tax", "https://www.dor.ms.gov/individual"]],
},
]
}
