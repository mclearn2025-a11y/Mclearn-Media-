# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
"Which is part of a college's cost of attendance?": {
  'Only tuition': 'Tuition is one part; COA also includes housing, food, books, transportation and personal costs.',
  'Only tuition and fees': 'Fees are included, but so are living and indirect costs.',
  'Only the costs billed by the school': 'Indirect costs that are not billed are also part of COA.',
},
'COA is $28,000. Grants and scholarships total $11,500. What is the net price?': {
  '$28,000': 'That is the sticker price before any gift aid.',
  '$39,500': 'That adds aid to the cost instead of subtracting it.',
  '$11,500': 'That is the gift aid, not what remains.',
},
'Why compare colleges by net price instead of sticker price?': {
  'Sticker price is never published': "Sticker prices are published on every school's website.",
  'Net price includes loans as income': 'Loans are not subtracted in net price; they must be repaid.',
  'Net price is always the same at every school': 'Net prices vary widely by school and family.',
},
"Where can families estimate a specific college's net price before applying?": {
  'The FAFSA Submission Summary only': "The summary shows the SAI, not each college's grants.",
  'A credit report': 'Credit reports have nothing to do with college aid.',
  'A loan servicer': 'Servicers handle loans after they are made.',
},
"A program's graduates earn about $38,000 in their first year. Under the debt guideline in this course, total borrowing should be at most about": {
  '$76,000': 'That is twice first-year pay.',
  '$3,800': "That is far below the guideline's limit.",
  'No limit if the school is well known': 'The guideline applies to every school.',
},
'Which free federal tool shows completion rates, typical debt and typical earnings for colleges?': {
  'CSS Profile': 'The CSS Profile is an extra aid application some private colleges use.',
  'AnnualCreditReport.com': 'That provides free credit reports.',
  'The Loan Simulator': 'The Loan Simulator compares repayment plans.',
},
'A family saves $50 a month in a 529 plan for 10 years. How much have they contributed, before any growth?': {
  '$500': 'That is 10 months of saving.',
  '$5,000': 'That multiplies $50 by 100 instead of 120 months.',
  '$60,000': 'That multiplies by 1,200 months.',
},
'What is a main tax benefit of a 529 plan?': {
  'Contributions are refunded by the IRS': 'The IRS does not refund contributions.',
  'It guarantees admission': 'Savings plans have no effect on admission.',
  'Withdrawals for any purpose are tax-free': 'Non-qualified withdrawals pay income tax and a 10 percent additional tax on earnings.',
},
'A student earns 12 college credits through dual enrollment at $100 per credit. A university charges $350 per credit. How much did the student save on those credits?': {
  '$1,200': 'That is the dual enrollment cost, not the savings.',
  '$4,200': 'That is the university cost, not the savings.',
  '$250': 'That is the savings for one credit only.',
},
"What is 'summer melt'?": {
  'When tuition drops in the summer': 'Summer melt is about students not enrolling, not prices.',
  'When aid refunds arrive in the summer': 'Refunds come after the term starts.',
  'When summer courses are free': 'Summer courses usually charge tuition.',
},
'Which credit option lets a student earn college credit by passing an exam?': {
  'FAFSA': 'The FAFSA is an aid application.',
  'MTAG': 'MTAG is a Mississippi grant.',
  'A 529 plan': 'A 529 is a savings account.',
},
'Path A costs $9,000 a year for 4 years. Path B costs $21,000 a year for 4 years. How much more does Path B cost in total?': {
  '$12,000': 'That is the yearly difference, not the four-year total.',
  '$84,000': "That is Path B's total cost.",
  '$36,000': "That is Path A's total cost.",
},
'How much does it cost to file the FAFSA?': {
  '$25': 'There is no fee to file the FAFSA.',
  '$49 through approved sites': 'Sites that charge are not required and should be avoided.',
  'It depends on family income': 'The FAFSA is free for everyone.',
},
"Which year's tax information does the 2027-28 FAFSA use?": {
  '2027': 'That year has not ended when the FAFSA opens.',
  '2026': 'The FAFSA uses prior-prior year information.',
  '2024': 'That is one year too early.',
},
'What is the Student Aid Index (SAI)?': {
  'The exact amount the family must pay': 'The SAI is not a bill.',
  'A credit score for parents': 'The SAI is not based on credit.',
  "The college's tuition price": 'Tuition is set by the college.',
},
'COA is $24,000 and the SAI is $3,000. What is financial need?': {
  '$27,000': 'That adds the SAI instead of subtracting it.',
  '$3,000': 'That is the SAI, not need.',
  '$24,000': 'That ignores the SAI.',
},
'Who is a contributor on the FAFSA?': {
  'Any relative who gives money for college': 'Giving money does not make someone a contributor.',
  "The college's aid officer": 'The aid officer is not a contributor.',
  "The student's employer": 'Employers are not FAFSA contributors.',
},
'What happens if a contributor does not give consent to transfer federal tax information?': {
  'The FAFSA is processed normally': 'Consent is required for eligibility.',
  'The student automatically gets the maximum Pell Grant': 'Missing consent blocks aid, not increases it.',
  'The college fills it in': 'Schools cannot give consent for contributors.',
},
'Which student is generally independent on the FAFSA?': {
  'A 19-year-old who lives in a dorm': 'Living away from home does not make a student independent.',
  'A student whose parents do not want to help pay': "Parents' unwillingness alone does not make a student independent.",
  'A student who files their own tax return': 'Filing a tax return does not change dependency.',
},
"A family's income dropped after the tax year the FAFSA used. What should they do?": {
  'Nothing; aid cannot change': 'Aid offices can adjust for special circumstances.',
  'Enter made-up numbers on the FAFSA': 'False information on the FAFSA is illegal.',
  'Pay a company to appeal': 'Appeals are free through the aid office.',
},
'What is verification?': {
  "A test of the student's knowledge": 'Verification is about financial information.',
  'Approval of a private loan': 'Private loans are separate.',
  'A credit check for Pell Grants': 'Pell has no credit check.',
},
'A student with an SAI of -1,500 likely has': {
  'No financial need': 'A negative SAI shows very high need.',
  'Too much income for aid': 'High income would produce a high SAI.',
  'An error on the FAFSA': 'Negative SAIs are normal for many families.',
},
'Why should a student file the FAFSA even if they think they will not qualify for a Pell Grant?': {
  "It raises the student's GPA": 'The FAFSA has no effect on GPA.',
  'It is required for admission everywhere': 'Admission and aid are separate.',
  'It guarantees a scholarship': 'No form guarantees a scholarship.',
},
'COA is $30,000, the SAI is $8,000, and the student has $5,000 of other aid. How much need remains?': {
  '$22,000': 'That ignores the other aid.',
  '$25,000': 'That subtracts only the other aid.',
  '$5,000': 'That is the other aid, not the remaining need.',
},
'What is the maximum Pell Grant for 2026-27?': {
  '$5,500': 'That is the first-year Direct Loan limit for dependent students.',
  '$6,500': 'That is the second-year Direct Loan limit.',
  '$10,000': 'Pell is not that high.',
},
'What is the Pell Grant lifetime limit?': {
  '4 semesters': 'The limit is much higher than 4 semesters.',
  '8 semesters exactly': 'The limit is 12 full-time semesters, or 600 percent.',
  'There is no limit': 'Pell has a lifetime limit.',
},
'A student eligible for a $6,000 full-time Pell Grant enrolls half time. About how much Pell does the student receive?': {
  '$6,000': 'Pell is reduced for less than full-time enrollment.',
  '$0': 'Half-time students can receive Pell.',
  '$4,500': 'That is the three-quarter-time amount.',
},
'What happens if a TEACH Grant recipient does not complete the teaching service requirement?': {
  'Nothing': 'The service requirement is a condition of the grant.',
  'The college repays it': 'The recipient owes it.',
  'It becomes a Pell Grant': 'TEACH does not convert to Pell.',
},
'Workforce Pell, starting July 1, 2026, can pay for': {
  'Graduate school': 'Pell is for undergraduates and eligible job training.',
  'Private loan payments': 'Grants do not pay loans.',
  'Any purchase the student chooses': 'Workforce Pell pays for eligible programs.',
},
'Which Mississippi program can cover tuition for eligible students who apply by the March 31 deadline?': {
  'MTAG': 'MTAG is a smaller grant with a fall deadline.',
  'MESG': 'MESG is a merit grant up to $2,500 with a fall deadline.',
  'FSEOG': 'FSEOG is a federal grant.',
},
'MESG generally requires which ACT score?': {
  '15': '15 is the MTAG ACT requirement.',
  '20': '20 is the HELP ACT requirement.',
  '36': '36 is the highest possible ACT score.',
},
'A scholarship letter says you must pay a $75 fee to receive your award. What is this most likely?': {
  'A normal processing fee': 'Real scholarships do not charge fees to receive money.',
  'A tax': 'Taxes are not paid this way.',
  'A federal requirement': 'No federal rule requires scholarship fees.',
},
'What is scholarship displacement?': {
  'When a scholarship moves to another student': "Displacement is about the school's aid package.",
  'When a scholarship is taxed': 'Taxes are a different issue.',
  'When a student transfers schools': 'Transfer is a different issue.',
},
'A student wins $500, $1,000 and $2,500 in local scholarships. What is the total?': {
  '$3,500': 'That leaves out the $500.',
  '$2,500': 'That is only the largest award.',
  '$1,500': 'That adds only the two smaller awards.',
},
'How is Federal Work-Study different from a grant?': {
  'It must be repaid with interest': 'Work-study is not a loan.',
  'It is given without any work': 'Work-study requires work.',
  'It is only for graduate students': 'Undergraduates can receive work-study.',
},
'A work-study job pays $11 an hour for 12 hours a week over 15 weeks. How much is earned before taxes?': {
  '$132': "That is one week's pay.",
  '$1,650': 'That multiplies 11 by 150 instead of 180 hours.',
  '$2,640': 'That uses 20 weeks.',
},
}
