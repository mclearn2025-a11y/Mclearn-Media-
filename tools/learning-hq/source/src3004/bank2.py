# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Student Loans'
Q = [
('Who pays interest on a Direct Subsidized Loan while the student is enrolled at least half time?', ['The U.S. Department of Education', 'The student', 'The college', 'The parent'], 0, 'This is the main benefit of subsidized loans.'),
('What is the 2026-27 interest rate on Direct Loans for undergraduates?', ['6.52 percent, fixed', '8.07 percent', '9.07 percent', 'A variable rate that changes monthly'], 0, 'New rates are set each year for new loans.'),
('A student borrows a $5,500 Direct Loan with a 1.057 percent fee. About how much is disbursed?', ['About $5,442', '$5,500', 'About $5,558', 'About $5,000'], 0, '$5,500 x 0.01057 = about $58; $5,500 - $58 = about $5,442.'),
('What is the annual Direct Loan limit for a dependent first-year student?', ['$5,500', '$3,500', '$7,500', '$9,500'], 0, 'Up to $3,500 of the $5,500 can be subsidized.'),
('A $4,000 unsubsidized loan at 6.52 percent builds simple interest for 4.5 years. About how much interest builds?', ['About $1,174', 'About $261', 'About $1,043', 'About $4,000'], 0, '$4,000 x 0.0652 x 4.5 = about $1,174.'),
('For new loans after July 1, 2026, what is the Parent PLUS limit per dependent student?', ['$20,000 a year and $65,000 total', 'Cost of attendance minus other aid', '$5,500 a year', '$100,000 total'], 0, 'The 2025 law capped Parent PLUS borrowing.'),
('A $10,000 Parent PLUS loan has a 4.228 percent fee. About how much is the fee?', ['About $423', 'About $106', 'About $907', '$42'], 0, '$10,000 x 0.04228 = about $423.'),
('Which is true of most private student loans compared with federal loans?', ['They are credit-based and usually lack income-driven repayment and federal forgiveness', 'They always have lower rates', 'They offer Public Service Loan Forgiveness', 'They never need a cosigner'], 0, 'Borrow federal first.'),
('Refinancing federal student loans into a private loan', ['Permanently gives up federal protections such as income-driven repayment', 'Keeps all federal protections', 'Is required after graduation', 'Turns the loan into a grant'], 0, 'Think carefully before refinancing federal loans.'),
('COA $32,000. Gift aid $14,000. Student loans $5,500. Parent PLUS $6,000. What is the net price?', ['$18,000', '$6,500', '$12,500', '$32,000'], 0, 'Net price = COA - gift aid = $32,000 - $14,000 = $18,000.'),
('In what order should aid usually be accepted?', ['Grants and scholarships, work-study, subsidized loans, unsubsidized loans, then parent or private loans', 'Private loans first because they are fastest', 'Parent PLUS first', 'Unsubsidized loans before subsidized'], 0, 'Accept free money first and the least costly loans next.'),
('An aid offer lists a large first-year grant. What is the most important follow-up question?', ['Is it renewable, and what are the renewal requirements?', 'Is it a loan?', 'Can I spend it on anything?', 'Is it taxed in another country?'], 0, 'Some first-year awards do not renew.'),
]
CAT2 = 'Repaying Student Loans'
Q2 = [
('How long is the grace period on most federal student loans?', ['Six months', '30 days', 'One year', 'There is no grace period'], 0, 'Repayment begins after the grace period.'),
('What does capitalization of unpaid interest do?', ['Adds the interest to the principal, so future interest is charged on a larger balance', 'Lowers the interest rate', 'Cancels the interest', 'Ends repayment early'], 0, 'Paying interest during school prevents capitalization.'),
('Under the Tiered Standard plan, a $40,000 balance is repaid over', ['15 years', '10 years', '20 years', '25 years'], 0, '$25,000 to $49,999 is the 15-year tier.'),
('Under RAP, a borrower with $52,000 AGI and no dependents pays what percent of AGI?', ['5 percent', '1 percent', '10 percent', '4 percent'], 0, '$50,001 to $60,000 is the 5 percent bracket.'),
('Under RAP, a borrower has $45,000 AGI and one dependent. What is the monthly payment?', ['$100', '$150', '$187.50', '$10'], 0, '$45,000 x 0.04 = $1,800 a year; $1,800 / 12 = $150; $150 - $50 = $100.'),
('What happens under RAP if the monthly payment is less than the interest charged?', ['The unpaid interest is not charged, so the balance does not grow', 'The unpaid interest is capitalized', 'The borrower goes into default', 'The loan is forgiven immediately'], 0, 'RAP also matches up to $50 so principal falls.'),
('How many qualifying payments does Public Service Loan Forgiveness require?', ['120', '60', '240', '360'], 0, '120 payments is 10 years of qualifying employment.'),
('What is the maximum Teacher Loan Forgiveness for a qualified secondary math teacher?', ['$17,500', '$5,000', '$10,000', 'The full balance'], 0, 'Teachers must teach five consecutive years in a low-income school.'),
('A borrower has made 84 qualifying PSLF payments. How many more are needed?', ['36', '120', '84', '26'], 0, '120 - 84 = 36 payments, or three years.'),
('After about how long do most federal student loans default?', ['About 270 days of missed payments', '30 days', '90 days', 'Five years'], 0, 'Contact your servicer before you miss payments.'),
("A borrower's disposable pay is $2,000 a month. What is the most administrative wage garnishment can take for a defaulted federal student loan?", ['$300', '$500', '$200', '$2,000'], 0, '15 percent of $2,000 = $300.'),
('How does loan rehabilitation get a federal loan out of default?', ['Nine voluntary, on-time monthly payments within ten consecutive months', 'One large payment of half the balance', 'Filing a new FAFSA', 'Paying a debt relief company'], 0, 'Afterward the default notation is removed from the credit report.'),
]
CAT3 = 'Making College Work'
Q3 = [
('A $2,400 aid refund must last four months. How much can be spent each month?', ['$600', '$2,400', '$800', '$480'], 0, '$2,400 / 4 = $600.'),
('Ana has $1,080 a month and spends $650. How much is left each month?', ['$430', '$1,730', '$650', '$330'], 0, '$1,080 - $650 = $430.'),
('Scholarships used for tuition, required fees and required books are generally', ['Not taxable', 'Always taxable', 'Taxable only for students under 18', 'A loan'], 0, 'Amounts used for housing and meals may be taxable.'),
('A text says it is from the Department of Education and asks you to log in through a link to keep your aid. What should you do?', ['Do not click; go to StudentAid.gov yourself or call the official number', 'Click and log in quickly', 'Reply with your FSA ID', 'Forward it to friends'], 0, 'Type official addresses yourself.'),
('Which is a costly mistake rather than a scam?', ['Dropping below half-time enrollment without checking how it affects aid', 'Paying a fee to file the FAFSA', 'Paying a fee to receive a scholarship', 'Sharing your FSA ID with a forgiveness company'], 0, 'Enrollment changes can reduce aid and start a grace period.'),
('Satisfactory Academic Progress usually includes', ['A minimum GPA, a minimum completion pace and a maximum time frame', 'Only attendance', 'A credit score requirement', 'A minimum family income'], 0, 'Students who fall short may receive a warning and can usually appeal.'),
('A student attempted 24 credits and completed 15. Does this meet a 67 percent pace requirement?', ['No; 15 / 24 is about 63 percent', 'Yes; 15 / 24 is about 75 percent', 'Yes; any completed credits count', 'No; pace must be 100 percent'], 0, '15 / 24 = 0.625, below 0.67.'),
('A 120-credit degree has a 150 percent maximum time frame. What is the attempted-credit limit?', ['180 credits', '120 credits', '150 credits', '240 credits'], 0, '120 x 1.5 = 180.'),
('How many credits a term finish a 120-credit degree in eight terms?', ['15', '12', '18', '10'], 0, '120 / 8 = 15.'),
('A student withdraws after completing 35 percent of the term. About what share of federal aid is unearned?', ['65 percent', '35 percent', '0 percent', '100 percent'], 0, '100 - 35 = 65 percent unearned.'),
('In a college funding plan, which source should come first?', ['Grants and scholarships', 'Private loans', 'Parent PLUS loans', 'Credit cards'], 0, 'Free money first, then savings and work, then federal loans.'),
('Cost is $22,000. Gift aid $9,000, savings $2,000, work $3,000 and student loans $5,500. What is the remaining gap?', ['$2,500', '$8,000', '$13,000', '$0'], 0, '$22,000 - $9,000 - $2,000 - $3,000 - $5,500 = $2,500.'),
]
