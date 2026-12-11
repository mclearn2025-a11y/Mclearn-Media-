# Worked, step-by-step solutions for money math questions, matched to questions by their exact text.
# merge.py attaches each list to the question as "steps". Keep each step short: one move per step.
STEPS = {
    'COA is $28,000. Grants and scholarships total $11,500. What is the net price?': [
        'Net price = cost of attendance - grants and scholarships.', '$28,000 - $11,500 = $16,500.'],
    'A program\'s graduates earn about $38,000 in their first year. Under the debt guideline in this course, total borrowing should be at most about': [
        'Guideline: total borrowing at or below expected first-year pay.', 'First-year pay is about $38,000.', 'So borrow no more than about $38,000 in total.'],
    'A family saves $50 a month in a 529 plan for 10 years. How much have they contributed, before any growth?': [
        'Months: 12 x 10 = 120.', 'Contributions: $50 x 120 = $6,000.'],
    'A student earns 12 college credits through dual enrollment at $100 per credit. A university charges $350 per credit. How much did the student save on those credits?': [
        'Dual enrollment cost: 12 x $100 = $1,200.', 'University cost: 12 x $350 = $4,200.', 'Savings: $4,200 - $1,200 = $3,000.'],
    'Path A costs $9,000 a year for 4 years. Path B costs $21,000 a year for 4 years. How much more does Path B cost in total?': [
        'Yearly difference: $21,000 - $9,000 = $12,000.', 'Four years: $12,000 x 4 = $48,000.'],
    'COA is $24,000 and the SAI is $3,000. What is financial need?': [
        'Need = COA - SAI.', '$24,000 - $3,000 = $21,000.'],
    'COA is $30,000, the SAI is $8,000, and the student has $5,000 of other aid. How much need remains?': [
        'Need = COA - SAI - other aid.', '$30,000 - $8,000 = $22,000.', '$22,000 - $5,000 = $17,000.'],
    'COA $22,000, SAI $5,000. What is need?': [
        'Need = COA - SAI.', '$22,000 - $5,000 = $17,000.'],
    'A student eligible for a $6,000 full-time Pell Grant enrolls half time. About how much Pell does the student receive?': [
        'Half-time enrollment is about 50 percent of full time.', '$6,000 x 0.50 = $3,000.'],
    'A student wins $500, $1,000 and $2,500 in local scholarships. What is the total?': [
        '$500 + $1,000 = $1,500.', '$1,500 + $2,500 = $4,000.'],
    'A work-study job pays $11 an hour for 12 hours a week over 15 weeks. How much is earned before taxes?': [
        'Weekly pay: $11 x 12 = $132.', 'Term pay: $132 x 15 = $1,980.'],
    'A student borrows a $5,500 Direct Loan with a 1.057 percent fee. About how much is disbursed?': [
        'Fee: $5,500 x 0.01057 = about $58.', 'Disbursed: $5,500 - $58 = about $5,442.', 'The student still owes the full $5,500.'],
    'A $4,000 unsubsidized loan at 6.52 percent builds simple interest for 4.5 years. About how much interest builds?': [
        'Interest per year: $4,000 x 0.0652 = $260.80.', 'For 4.5 years: $260.80 x 4.5 = about $1,174.'],
    'A $10,000 Parent PLUS loan has a 4.228 percent fee. About how much is the fee?': [
        'Fee = amount x fee rate.', '$10,000 x 0.04228 = about $423.'],
    'COA $32,000. Gift aid $14,000. Student loans $5,500. Parent PLUS $6,000. What is the net price?': [
        'Net price subtracts gift aid only, not loans.', '$32,000 - $14,000 = $18,000.', 'Loans ($11,500) are ways to pay the net price, not reductions of it.'],
    'Under the Tiered Standard plan, a $40,000 balance is repaid over': [
        'Tiers: under $25,000 = 10 years; $25,000 to $49,999 = 15; $50,000 to $99,999 = 20; $100,000 or more = 25.', '$40,000 is in the $25,000 to $49,999 tier.', 'Term: 15 years.'],
    'Under the Tiered Standard plan, a $60,000 balance is repaid over how long?': [
        '$60,000 is in the $50,000 to $99,999 tier.', 'Term: 20 years.'],
    'Under RAP, a borrower with $52,000 AGI and no dependents pays what percent of AGI?': [
        'RAP rises one point for each $10,000: $10,001 to $20,000 = 1 percent, and so on.', '$50,001 to $60,000 = 5 percent.', '$52,000 falls in that bracket: 5 percent.'],
    'Under RAP, a borrower has $45,000 AGI and one dependent. What is the monthly payment?': [
        '$45,000 is in the $40,001 to $50,000 bracket: 4 percent.', 'Yearly: $45,000 x 0.04 = $1,800.', 'Monthly: $1,800 / 12 = $150.', 'Dependent reduction: $150 - $50 = $100.'],
    'A borrower has made 84 qualifying PSLF payments. How many more are needed?': [
        'PSLF requires 120 qualifying payments.', '120 - 84 = 36 payments.', '36 payments = 3 years.'],
    "A borrower's disposable pay is $2,000 a month. What is the most administrative wage garnishment can take for a defaulted federal student loan?": [
        'Limit: 15 percent of disposable pay.', '$2,000 x 0.15 = $300.'],
    'A $2,400 aid refund must last four months. How much can be spent each month?': [
        '$2,400 / 4 = $600 a month.'],
    'A $2,000 refund must last four months. How much can be spent each month?': [
        '$2,000 / 4 = $500 a month.'],
    'Ana has $1,080 a month and spends $650. How much is left each month?': [
        '$1,080 - $650 = $430.'],
    'A student attempted 24 credits and completed 15. Does this meet a 67 percent pace requirement?': [
        'Pace = completed / attempted.', '15 / 24 = 0.625 = about 63 percent.', '63 percent is below 67 percent, so it does not meet the requirement.'],
    'A 120-credit degree has a 150 percent maximum time frame. What is the attempted-credit limit?': [
        '150 percent = 1.5.', '120 x 1.5 = 180 attempted credits.'],
    'How many credits a term finish a 120-credit degree in eight terms?': [
        '120 / 8 = 15 credits a term.'],
    'How many credits a term finish a 120-credit degree in four years (eight terms)?': [
        'Four years = eight terms.', '120 / 8 = 15 credits a term.'],
    'A student withdraws after completing 35 percent of the term. About what share of federal aid is unearned?': [
        'Earned share = share of the term completed = 35 percent.', 'Unearned = 100 - 35 = 65 percent.'],
    'A student withdraws after 40 percent of the term. About what share of federal aid is unearned?': [
        'Earned share = 40 percent.', 'Unearned = 100 - 40 = 60 percent.'],
    'Cost is $22,000. Gift aid $9,000, savings $2,000, work $3,000 and student loans $5,500. What is the remaining gap?': [
        'Total sources: $9,000 + $2,000 + $3,000 + $5,500 = $19,500.', 'Gap: $22,000 - $19,500 = $2,500.'],
}
