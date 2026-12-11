# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Planning for College Costs'
Q = [
("Which is part of a college's cost of attendance?", ['Books, transportation and personal expenses as well as tuition', 'Only tuition', 'Only tuition and fees', 'Only the costs billed by the school'], 0, 'COA includes direct and indirect costs for a year.'),
('COA is $28,000. Grants and scholarships total $11,500. What is the net price?', ['$16,500', '$28,000', '$39,500', '$11,500'], 0, 'Net price = COA - grants and scholarships = $28,000 - $11,500 = $16,500.'),
('Why compare colleges by net price instead of sticker price?', ['Net price subtracts grants and scholarships, so it shows what a year really costs', 'Sticker price is never published', 'Net price includes loans as income', 'Net price is always the same at every school'], 0, 'Two schools with different sticker prices can have similar or reversed net prices.'),
("Where can families estimate a specific college's net price before applying?", ["The college's net price calculator on its website", 'The FAFSA Submission Summary only', 'A credit report', 'A loan servicer'], 0, 'Federal law requires colleges to post a net price calculator.'),
("A program's graduates earn about $38,000 in their first year. Under the debt guideline in this course, total borrowing should be at most about", ['$38,000', '$76,000', '$3,800', 'No limit if the school is well known'], 0, 'Keep total borrowing at or below expected first-year pay.'),
('Which free federal tool shows completion rates, typical debt and typical earnings for colleges?', ['College Scorecard', 'CSS Profile', 'AnnualCreditReport.com', 'The Loan Simulator'], 0, 'College Scorecard is run by the U.S. Department of Education.'),
('A family saves $50 a month in a 529 plan for 10 years. How much have they contributed, before any growth?', ['$6,000', '$500', '$5,000', '$60,000'], 0, '$50 x 12 months x 10 years = $6,000.'),
('What is a main tax benefit of a 529 plan?', ['Earnings grow tax-free when used for qualified education expenses', 'Contributions are refunded by the IRS', 'It guarantees admission', 'Withdrawals for any purpose are tax-free'], 0, 'Qualified withdrawals are free of federal income tax.'),
('A student earns 12 college credits through dual enrollment at $100 per credit. A university charges $350 per credit. How much did the student save on those credits?', ['$3,000', '$1,200', '$4,200', '$250'], 0, 'University cost $4,200 - dual enrollment cost $1,200 = $3,000.'),
("What is 'summer melt'?", ['When admitted students with plans for college do not enroll in the fall', 'When tuition drops in the summer', 'When aid refunds arrive in the summer', 'When summer courses are free'], 0, 'Missed summer steps, such as verification or orientation, are a common cause.'),
('Which credit option lets a student earn college credit by passing an exam?', ['CLEP', 'FAFSA', 'MTAG', 'A 529 plan'], 0, 'CLEP and AP exams can award college credit for passing scores.'),
('Path A costs $9,000 a year for 4 years. Path B costs $21,000 a year for 4 years. How much more does Path B cost in total?', ['$48,000', '$12,000', '$84,000', '$36,000'], 0, '($21,000 - $9,000) x 4 = $48,000.'),
]
CAT2 = 'The FAFSA'
Q2 = [
('How much does it cost to file the FAFSA?', ['Nothing; it is free at StudentAid.gov', '$25', '$49 through approved sites', 'It depends on family income'], 0, 'Never pay to file the FAFSA.'),
("Which year's tax information does the 2027-28 FAFSA use?", ['2025', '2027', '2026', '2024'], 0, 'Prior-prior year: two years before the school year starts.'),
('What is the Student Aid Index (SAI)?', ['An eligibility index used to decide federal aid, not the amount a family will pay', 'The exact amount the family must pay', 'A credit score for parents', "The college's tuition price"], 0, 'The SAI ranges from -1,500 to 999,999.'),
('COA is $24,000 and the SAI is $3,000. What is financial need?', ['$21,000', '$27,000', '$3,000', '$24,000'], 0, 'Need = COA - SAI = $24,000 - $3,000 = $21,000.'),
('Who is a contributor on the FAFSA?', ["Anyone required to provide information, such as a dependent student's parent or a married student's spouse", 'Any relative who gives money for college', "The college's aid officer", "The student's employer"], 0, 'Each contributor needs a StudentAid.gov account and must consent.'),
('What happens if a contributor does not give consent to transfer federal tax information?', ['The student will not be eligible for federal aid on that FAFSA', 'The FAFSA is processed normally', 'The student automatically gets the maximum Pell Grant', 'The college fills it in'], 0, 'Consent and approval are required from each contributor.'),
('Which student is generally independent on the FAFSA?', ['A student who is 24 or older, married, a veteran or has a child they support', 'A 19-year-old who lives in a dorm', 'A student whose parents do not want to help pay', 'A student who files their own tax return'], 0, 'Dependency is based on specific federal questions.'),
("A family's income dropped after the tax year the FAFSA used. What should they do?", ['Contact the college aid office to request a professional judgment review with documents', 'Nothing; aid cannot change', 'Enter made-up numbers on the FAFSA', 'Pay a company to appeal'], 0, 'Aid administrators can use professional judgment for special circumstances.'),
('What is verification?', ['A process where the school checks FAFSA information and asks for documents', "A test of the student's knowledge", 'Approval of a private loan', 'A credit check for Pell Grants'], 0, 'Respond quickly; aid is not paid until verification is complete.'),
('A student with an SAI of -1,500 likely has', ['Very high financial need', 'No financial need', 'Too much income for aid', 'An error on the FAFSA'], 0, 'Lower SAI numbers indicate greater need.'),
('Why should a student file the FAFSA even if they think they will not qualify for a Pell Grant?', ['Many schools, states and scholarships, and federal loans, require it', "It raises the student's GPA", 'It is required for admission everywhere', 'It guarantees a scholarship'], 0, 'Filing keeps every aid option open.'),
('COA is $30,000, the SAI is $8,000, and the student has $5,000 of other aid. How much need remains?', ['$17,000', '$22,000', '$25,000', '$5,000'], 0, '$30,000 - $8,000 - $5,000 = $17,000.'),
]
CAT3 = 'Grants and Scholarships'
Q3 = [
('What is the maximum Pell Grant for 2026-27?', ['$7,395', '$5,500', '$6,500', '$10,000'], 0, 'The 2026-27 maximum is $7,395.'),
('What is the Pell Grant lifetime limit?', ['The equivalent of 12 full-time semesters', '4 semesters', '8 semesters exactly', 'There is no limit'], 0, 'The limit is 600 percent of a full-time award.'),
('A student eligible for a $6,000 full-time Pell Grant enrolls half time. About how much Pell does the student receive?', ['About $3,000', '$6,000', '$0', '$4,500'], 0, 'Half time is about 50 percent of the full-time award: $6,000 x 0.5 = $3,000.'),
('What happens if a TEACH Grant recipient does not complete the teaching service requirement?', ['The grant becomes a loan that must be repaid with interest', 'Nothing', 'The college repays it', 'It becomes a Pell Grant'], 0, 'The conversion is permanent.'),
('Workforce Pell, starting July 1, 2026, can pay for', ['Eligible short-term job training programs', 'Graduate school', 'Private loan payments', 'Any purchase the student chooses'], 0, 'Programs must be 150 to 599 clock hours over 8 to 15 weeks and meet other rules.'),
('Which Mississippi program can cover tuition for eligible students who apply by the March 31 deadline?', ['HELP', 'MTAG', 'MESG', 'FSEOG'], 0, 'HELP requires a 2.5 GPA, a 20 ACT and Pell and income eligibility, among other rules.'),
('MESG generally requires which ACT score?', ['29', '15', '20', '36'], 0, 'MESG awards up to $2,500 a year for high achievers.'),
('A scholarship letter says you must pay a $75 fee to receive your award. What is this most likely?', ['A scam', 'A normal processing fee', 'A tax', 'A federal requirement'], 0, 'Never pay to apply for or receive a scholarship.'),
('What is scholarship displacement?', ['When a school reduces other aid because a student received an outside scholarship', 'When a scholarship moves to another student', 'When a scholarship is taxed', 'When a student transfers schools'], 0, 'Ask each school its policy, and ask that loans be reduced first.'),
('A student wins $500, $1,000 and $2,500 in local scholarships. What is the total?', ['$4,000', '$3,500', '$2,500', '$1,500'], 0, '$500 + $1,000 + $2,500 = $4,000.'),
('How is Federal Work-Study different from a grant?', ['It must be earned through a job and is paid as wages', 'It must be repaid with interest', 'It is given without any work', 'It is only for graduate students'], 0, 'Students earn work-study pay as they work.'),
('A work-study job pays $11 an hour for 12 hours a week over 15 weeks. How much is earned before taxes?', ['$1,980', '$132', '$1,650', '$2,640'], 0, '$11 x 12 x 15 = $1,980.'),
]
