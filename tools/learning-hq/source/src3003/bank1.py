# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'How Credit Works'
Q = [
('Which is an example of installment credit?', ['A 60-month car loan', 'A credit card', 'A home equity line of credit', 'A monthly phone bill'], 0, 'Installment credit is borrowed once and repaid in set payments.'),
('Which is NOT included in a credit report?', ['Your income', 'Your payment history', 'Hard inquiries', 'Collection accounts'], 0, 'Reports do not include income, savings or protected traits.'),
('How long can most late payments stay on a credit report?', ['Up to 7 years', 'Up to 2 years', 'Up to 10 years', 'Forever'], 0, 'Most negative information can be reported for up to 7 years.'),
('Which FICO factor is about 30 percent of the score?', ['Amounts owed, including utilization', 'Payment history', 'Credit mix', 'Length of credit history'], 0, 'Amounts owed is about 30 percent.'),
('Cards: $600 of a $2,000 limit and $200 of a $2,000 limit. What is overall utilization?', ['20 percent', '30 percent', '10 percent', '40 percent'], 0, '($600 + $200) / ($2,000 + $2,000) = $800 / $4,000 = 20 percent.'),
('You close a no-balance card with a $4,000 limit. Your other card shows $1,200 of a $4,000 limit. What happens to overall utilization?', ['It rises from 15 percent to 30 percent', 'It falls to 0 percent', 'It stays at 15 percent', 'It rises to 60 percent'], 0, 'Before: $1,200 / $8,000 = 15 percent. After: $1,200 / $4,000 = 30 percent.'),
('Does checking your own credit score lower it?', ['No; it is a soft inquiry', 'Yes, by about 10 points', 'Only if you check weekly', 'Only on free sites'], 0, 'Self-checks are soft inquiries.'),
('Several car loan applications within a short shopping window usually count as', ['One inquiry for scoring', 'Separate inquiries that each lower the score', 'No inquiries at all', 'A late payment'], 0, 'Rate shopping within the window is treated as one inquiry.'),
('How long does a bureau generally have to investigate a dispute?', ['30 days', '7 days', '6 months', 'There is no limit'], 0, 'Investigations generally must finish within 30 days, sometimes 45.'),
('What does a credit freeze cost?', ['Nothing', '$10 per bureau', 'A monthly subscription', 'It depends on your score'], 0, 'Federal law makes freezes free.'),
('A lender denies you credit because of your report. What must it give you?', ['An adverse action notice explaining your rights to a free report and to dispute', 'Nothing', 'A new credit score', 'A loan at a higher rate'], 0, 'Adverse action notices tell you where the report came from and your rights.'),
('Which medical debts do the three bureaus no longer report?', ['Paid medical collections and medical collections under $500', 'All medical debt of any size', 'Only medical debt over $5,000', 'None'], 0, 'Paid medical collections, those under $500 and those under a year old are not reported.'),
]
CAT2 = 'Building Credit From Scratch'
Q2 = [
('Under the CARD Act, what does a 19-year-old need to open a credit card?', ['Independent income or a cosigner', "A parent's signature on any form", 'A score of 700', 'Nothing'], 0, 'The CARD Act requires independent ability to pay or a cosigner.'),
('What usually sets the limit on a secured credit card?', ['The refundable deposit', 'Your income alone', 'Your age', 'Your checking balance'], 0, 'A $300 deposit usually means a $300 limit.'),
('A secured card has a $400 limit. What statement balance keeps utilization at 10 percent?', ['$40', '$4', '$120', '$400'], 0, '$400 x 0.10 = $40.'),
('A credit-builder loan of $500 has 12 payments of $44. What is the total cost of borrowing?', ['$28', '$44', '$528', '$0'], 0, '12 x $44 = $528; $528 - $500 = $28.'),
('When do you receive the money from a credit-builder loan?', ['After you finish making the payments', 'At the start, like a normal loan', 'Never', 'Halfway through'], 0, 'Credit-builder loans release the funds after repayment.'),
('Which card feature matters most for building credit?', ['Reporting to all three credit bureaus', 'A high rewards rate', 'A high credit limit', 'A metal card'], 0, 'Unreported accounts do not build credit.'),
("Someone sells a 'CPN' to use instead of your Social Security number on credit applications. This is", ['Illegal', 'A legal fresh start', 'A government program', 'Required for new immigrants'], 0, 'CPN schemes often use stolen numbers.'),
('Who is legally responsible for charges an authorized user makes?', ['The primary cardholder', 'The authorized user', 'The card network', 'No one'], 0, 'The account holder owes the whole balance.'),
('You cosign a loan and the borrower misses payments. What happens?', ['The late payments appear on your report and you can be asked to pay', 'Nothing happens to you', 'Only the borrower is affected', 'The loan is forgiven'], 0, 'Cosigning means taking on the debt.'),
('Does divorce remove a spouse from a joint credit card?', ['No; both stay responsible until the account is closed or paid', 'Yes, automatically', 'Only if the judge says so', 'After 30 days'], 0, 'Joint account holders remain liable to the lender.'),
('When do most lenders report a late payment to the credit bureaus?', ['Once it is 30 days past due', 'One day late', 'After one year', 'Never'], 0, 'Most lenders report at 30 days past due.'),
('A card with a $2,000 limit closes on the 15th. You spent $500. How much should you pay before the 15th to report a 10 percent balance?', ['$300', '$200', '$500', '$50'], 0, '10 percent of $2,000 is $200; $500 - $200 = $300.'),
]
CAT3 = 'Credit Cards'
Q3 = [
("Where do you find a card's APRs and fees in standard form?", ['The pricing table (Schumer box)', 'The rewards brochure', 'Your credit report', "The card's back"], 0, 'Issuers must show terms in a standard table.'),
('You usually carry a balance. Which card feature matters most?', ['A low APR', 'A big sign-up bonus', 'Travel points', 'Card design'], 0, 'APR drives the cost of a carried balance.'),
('What is the daily periodic rate on a 18.25 percent APR (365 days)?', ['0.05 percent', '1.52 percent', '18.25 percent', '0.5 percent'], 0, '0.1825 / 365 = 0.0005 = 0.05 percent.'),
('Estimate one month of interest on $2,400 at 21 percent APR.', ['$42', '$504', '$4.20', '$21'], 0, '$2,400 x 0.21 / 12 = $42.'),
('You carried a balance last month. When do new purchases start collecting interest?', ['Usually right away, because the grace period is lost', 'After 21 days', 'Never', 'Only after a year'], 0, 'Carrying a balance usually ends the grace period until you pay in full.'),
('Under the CARD Act, money paid above the minimum goes first to', ['The balance with the highest APR', 'The lowest APR balance', 'Fees', 'The newest purchase'], 0, 'The CARD Act requires excess payments to go to the highest-rate balance.'),
('You transfer $3,000 with a 3 percent fee to a 0 percent card for 15 months. What monthly payment clears it in time?', ['$206', '$200', '$250', '$90'], 0, '$3,000 x 1.03 = $3,090; $3,090 / 15 = $206.'),
('A $300 cash advance has a fee of 5 percent or $10, whichever is greater. What is the fee?', ['$15', '$10', '$30', '$5'], 0, '$300 x 0.05 = $15, which is greater than $10.'),
('Which is true of most cash advances?', ['Interest starts the same day, often at a higher APR', 'They have a 21-day grace period', 'They are fee-free', 'They help utilization'], 0, 'Cash advances are among the most expensive ways to borrow.'),
('What is your maximum federal liability for unauthorized credit card charges?', ['$50', '$500', 'Unlimited', '$0 by law in every case'], 0, 'Federal law caps credit card liability at $50.'),
('A wrong charge appears on your statement. Your written dispute must arrive within', ['60 days after the statement was sent', '7 days', '1 year', 'Any time'], 0, 'The Fair Credit Billing Act sets a 60-day window.'),
('How much notice must an issuer give before most rate increases?', ['45 days', '7 days', '21 days', 'None'], 0, "The CARD Act requires 45 days' notice."),
]
