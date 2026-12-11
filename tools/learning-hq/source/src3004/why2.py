# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'Who pays interest on a Direct Subsidized Loan while the student is enrolled at least half time?': {
  'The student': 'That is true for unsubsidized loans.',
  'The college': 'Colleges do not pay federal loan interest.',
  'The parent': "Parents are not responsible for a student's subsidized loan.",
},
'What is the 2026-27 interest rate on Direct Loans for undergraduates?': {
  '8.07 percent': 'That is the graduate rate.',
  '9.07 percent': 'That is the PLUS rate.',
  'A variable rate that changes monthly': 'Federal Direct Loan rates are fixed for the life of the loan.',
},
'A student borrows a $5,500 Direct Loan with a 1.057 percent fee. About how much is disbursed?': {
  '$5,500': 'The fee is subtracted from each disbursement.',
  'About $5,558': 'That adds the fee instead of subtracting it.',
  'About $5,000': 'The fee is about $58, not $500.',
},
'What is the annual Direct Loan limit for a dependent first-year student?': {
  '$3,500': 'That is the subsidized portion limit.',
  '$7,500': 'That is the third-year limit.',
  '$9,500': 'That is the first-year limit for independent students.',
},
'A $4,000 unsubsidized loan at 6.52 percent builds simple interest for 4.5 years. About how much interest builds?': {
  'About $261': 'That is one year of interest.',
  'About $1,043': 'That uses 4 years instead of 4.5.',
  'About $4,000': 'Interest is far less than the loan amount.',
},
'For new loans after July 1, 2026, what is the Parent PLUS limit per dependent student?': {
  'Cost of attendance minus other aid': 'That was the rule before July 1, 2026.',
  '$5,500 a year': 'That is a student loan limit.',
  '$100,000 total': 'That is the graduate unsubsidized total.',
},
'A $10,000 Parent PLUS loan has a 4.228 percent fee. About how much is the fee?': {
  'About $106': 'That uses the Direct Loan fee rate.',
  'About $907': 'That uses the 9.07 percent interest rate.',
  '$42': 'That moves the decimal one place too far.',
},
'Which is true of most private student loans compared with federal loans?': {
  'They always have lower rates': 'Rates depend on credit and can be much higher.',
  'They offer Public Service Loan Forgiveness': 'PSLF applies only to federal Direct Loans.',
  'They never need a cosigner': 'Most undergraduates need a cosigner.',
},
'Refinancing federal student loans into a private loan': {
  'Keeps all federal protections': 'Once private, federal protections are gone.',
  'Is required after graduation': 'Refinancing is optional.',
  'Turns the loan into a grant': 'Refinanced debt still must be repaid.',
},
'COA $32,000. Gift aid $14,000. Student loans $5,500. Parent PLUS $6,000. What is the net price?': {
  '$6,500': 'That subtracts loans as if they were gift aid.',
  '$12,500': 'That subtracts the parent loan as if it were gift aid.',
  '$32,000': 'That ignores the gift aid.',
},
'In what order should aid usually be accepted?': {
  'Private loans first because they are fastest': 'Private loans should come last.',
  'Parent PLUS first': 'Parent loans come after student aid.',
  'Unsubsidized loans before subsidized': 'Subsidized loans cost less, so accept them first.',
},
'An aid offer lists a large first-year grant. What is the most important follow-up question?': {
  'Is it a loan?': 'Grants are not loans, though offers should be checked carefully.',
  'Can I spend it on anything?': 'Grants are applied to school costs first.',
  'Is it taxed in another country?': 'That is not relevant to most students.',
},
'How long is the grace period on most federal student loans?': {
  '30 days': 'The grace period is longer.',
  'One year': 'It is usually six months.',
  'There is no grace period': 'Most Direct Loans have a six-month grace period.',
},
'What does capitalization of unpaid interest do?': {
  'Lowers the interest rate': 'Capitalization does not change the rate.',
  'Cancels the interest': 'Capitalized interest is still owed.',
  'Ends repayment early': 'It increases the balance.',
},
'Under the Tiered Standard plan, a $40,000 balance is repaid over': {
  '10 years': '10 years is for balances under $25,000.',
  '20 years': '20 years is for $50,000 to $99,999.',
  '25 years': '25 years is for $100,000 or more.',
},
'Under RAP, a borrower with $52,000 AGI and no dependents pays what percent of AGI?': {
  '1 percent': '1 percent applies to $10,001 to $20,000.',
  '10 percent': '10 percent applies at $100,000 or more.',
  '4 percent': '4 percent applies to $40,001 to $50,000.',
},
'Under RAP, a borrower has $45,000 AGI and one dependent. What is the monthly payment?': {
  '$150': 'That does not subtract the $50 dependent reduction.',
  '$187.50': 'That uses 5 percent instead of 4 percent.',
  '$10': 'The minimum applies only when the formula is lower.',
},
'What happens under RAP if the monthly payment is less than the interest charged?': {
  'The unpaid interest is capitalized': 'RAP waives the unpaid interest.',
  'The borrower goes into default': 'Making the RAP payment is on time.',
  'The loan is forgiven immediately': 'Forgiveness comes after 30 years.',
},
'How many qualifying payments does Public Service Loan Forgiveness require?': {
  '60': '60 payments is five years.',
  '240': '240 payments is 20 years.',
  '360': '360 is the RAP forgiveness count.',
},
'What is the maximum Teacher Loan Forgiveness for a qualified secondary math teacher?': {
  '$5,000': 'That is the amount for other eligible teachers.',
  '$10,000': 'That is not a Teacher Loan Forgiveness amount.',
  'The full balance': 'Teacher Loan Forgiveness has a cap.',
},
'A borrower has made 84 qualifying PSLF payments. How many more are needed?': {
  '120': 'That ignores the payments already made.',
  '84': 'That repeats the payments made.',
  '26': '120 - 84 is 36, not 26.',
},
'After about how long do most federal student loans default?': {
  '30 days': 'Loans are delinquent after one missed payment, not in default.',
  '90 days': 'That is when late payments can be reported to credit bureaus.',
  'Five years': 'Default comes much sooner.',
},
"A borrower's disposable pay is $2,000 a month. What is the most administrative wage garnishment can take for a defaulted federal student loan?": {
  '$500': 'That is 25 percent, the limit for many other consumer debts.',
  '$200': 'That is 10 percent.',
  '$2,000': 'Garnishment takes only part of pay.',
},
'How does loan rehabilitation get a federal loan out of default?': {
  'One large payment of half the balance': 'Rehabilitation uses nine affordable payments.',
  'Filing a new FAFSA': 'The FAFSA does not cure default.',
  'Paying a debt relief company': 'Rehabilitation is free through the government.',
},
'A $2,400 aid refund must last four months. How much can be spent each month?': {
  '$2,400': 'That spends the whole refund in one month.',
  '$800': 'That spreads it over three months.',
  '$480': 'That spreads it over five months.',
},
'Ana has $1,080 a month and spends $650. How much is left each month?': {
  '$1,730': 'That adds spending instead of subtracting it.',
  '$650': 'That is her spending.',
  '$330': 'That is a subtraction error.',
},
'Scholarships used for tuition, required fees and required books are generally': {
  'Always taxable': 'Amounts used for qualified costs are generally not taxable.',
  'Taxable only for students under 18': 'Age does not decide this.',
  'A loan': 'Scholarships are not loans.',
},
'A text says it is from the Department of Education and asks you to log in through a link to keep your aid. What should you do?': {
  'Click and log in quickly': 'This is a phishing pattern.',
  'Reply with your FSA ID': 'Never share your FSA ID.',
  'Forward it to friends': 'That spreads the scam.',
},
'Which is a costly mistake rather than a scam?': {
  'Paying a fee to file the FAFSA': 'Paid FAFSA filing is a scam pattern.',
  'Paying a fee to receive a scholarship': 'That is a scholarship scam.',
  'Sharing your FSA ID with a forgiveness company': 'That is a forgiveness scam.',
},
'Satisfactory Academic Progress usually includes': {
  'Only attendance': 'SAP measures grades, pace and time frame.',
  'A credit score requirement': 'Credit is not part of SAP.',
  'A minimum family income': 'Income is not part of SAP.',
},
'A student attempted 24 credits and completed 15. Does this meet a 67 percent pace requirement?': {
  'Yes; 15 / 24 is about 75 percent': '15 / 24 is 62.5 percent.',
  'Yes; any completed credits count': 'Pace compares completed with attempted credits.',
  'No; pace must be 100 percent': 'Most schools require about 67 percent, not 100.',
},
'A 120-credit degree has a 150 percent maximum time frame. What is the attempted-credit limit?': {
  '120 credits': 'That is the program length.',
  '150 credits': 'That adds 30 instead of multiplying by 1.5.',
  '240 credits': 'That is 200 percent.',
},
'How many credits a term finish a 120-credit degree in eight terms?': {
  '12': '12 credits a term takes ten terms.',
  '18': 'That finishes in about seven terms.',
  '10': 'That takes twelve terms.',
},
'A student withdraws after completing 35 percent of the term. About what share of federal aid is unearned?': {
  '35 percent': 'That is the earned share.',
  '0 percent': 'Aid is unearned before 60 percent of the term.',
  '100 percent': 'Part of the aid was earned.',
},
'In a college funding plan, which source should come first?': {
  'Private loans': 'Private loans come last.',
  'Parent PLUS loans': 'Parent loans come after student aid.',
  'Credit cards': 'Credit cards are not a funding plan source.',
},
'Cost is $22,000. Gift aid $9,000, savings $2,000, work $3,000 and student loans $5,500. What is the remaining gap?': {
  '$8,000': 'That leaves out the loans.',
  '$13,000': 'That subtracts only the gift aid.',
  '$0': 'The sources total $19,500, not $22,000.',
},
}
