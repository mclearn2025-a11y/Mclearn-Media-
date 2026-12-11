# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'Which is an example of installment credit?': {
  'A credit card': 'Cards are revolving credit.',
  'A home equity line of credit': 'A HELOC is revolving credit.',
  'A monthly phone bill': 'That is open (service) credit.',
},
'Which is NOT included in a credit report?': {
  'Your payment history': 'Payment history is a core part of reports.',
  'Hard inquiries': 'Inquiries are listed on reports.',
  'Collection accounts': 'Collections are reported.',
},
'How long can most late payments stay on a credit report?': {
  'Up to 2 years': 'Two years is the period for hard inquiries.',
  'Up to 10 years': 'Ten years applies to Chapter 7 bankruptcy.',
  'Forever': 'Federal law limits reporting periods.',
},
'Which FICO factor is about 30 percent of the score?': {
  'Payment history': 'Payment history is about 35 percent.',
  'Credit mix': 'Credit mix is about 10 percent.',
  'Length of credit history': 'Length is about 15 percent.',
},
'Cards: $600 of a $2,000 limit and $200 of a $2,000 limit. What is overall utilization?': {
  '30 percent': "That is only the first card's utilization.",
  '10 percent': "That is only the second card's utilization.",
  '40 percent': "That divides by one card's limit instead of both.",
},
'You close a no-balance card with a $4,000 limit. Your other card shows $1,200 of a $4,000 limit. What happens to overall utilization?': {
  'It falls to 0 percent': 'The other card still has a balance.',
  'It stays at 15 percent': 'Closing a card removes its limit from the total.',
  'It rises to 60 percent': '$1,200 / $4,000 is 30 percent, not 60.',
},
'Does checking your own credit score lower it?': {
  'Yes, by about 10 points': 'Your own checks do not affect scores.',
  'Only if you check weekly': 'Frequency does not matter for soft inquiries.',
  'Only on free sites': 'No legitimate self-check lowers scores.',
},
'Several car loan applications within a short shopping window usually count as': {
  'Separate inquiries that each lower the score': 'Models group rate shopping for the same loan type.',
  'No inquiries at all': 'Applications still create hard inquiries; they are grouped.',
  'A late payment': 'Inquiries are not payment history.',
},
'How long does a bureau generally have to investigate a dispute?': {
  '7 days': 'Bureaus have longer than a week.',
  '6 months': 'That is far beyond the legal limit.',
  'There is no limit': 'Federal law sets a deadline.',
},
'What does a credit freeze cost?': {
  '$10 per bureau': 'Freezes have been free since 2018.',
  'A monthly subscription': 'Freezes are free; subscriptions are optional products.',
  'It depends on your score': 'Cost does not depend on scores.',
},
'A lender denies you credit because of your report. What must it give you?': {
  'Nothing': 'Adverse action notices are required.',
  'A new credit score': 'It must name the report source; it does not create a score.',
  'A loan at a higher rate': 'A denial is not an offer.',
},
'Which medical debts do the three bureaus no longer report?': {
  'All medical debt of any size': 'A federal rule to remove all medical debt was struck down in 2025.',
  'Only medical debt over $5,000': 'The policy covers small and paid debts, not large ones.',
  'None': 'The bureaus adopted voluntary limits.',
},
'Under the CARD Act, what does a 19-year-old need to open a credit card?': {
  "A parent's signature on any form": 'A cosigner must take responsibility; a signature alone is not enough.',
  'A score of 700': 'No score is required by law.',
  'Nothing': 'Under-21 applicants must show ability to pay or have a cosigner.',
},
'What usually sets the limit on a secured credit card?': {
  'Your income alone': 'The deposit is the usual basis for the limit.',
  'Your age': 'Age does not set limits.',
  'Your checking balance': 'The deposit, not your bank balance, sets the limit.',
},
'A secured card has a $400 limit. What statement balance keeps utilization at 10 percent?': {
  '$4': 'That is 1 percent.',
  '$120': 'That is 30 percent.',
  '$400': 'That is 100 percent.',
},
'A credit-builder loan of $500 has 12 payments of $44. What is the total cost of borrowing?': {
  '$44': 'That is one payment.',
  '$528': 'That is the total paid, not the cost.',
  '$0': 'The payments total more than $500.',
},
'When do you receive the money from a credit-builder loan?': {
  'At the start, like a normal loan': 'The lender holds the money until the end.',
  'Never': 'The money is released when the loan is paid off.',
  'Halfway through': 'It is released after the final payment.',
},
'Which card feature matters most for building credit?': {
  'A high rewards rate': 'Rewards do not build history.',
  'A high credit limit': 'A limit helps utilization only if the account is reported.',
  'A metal card': 'Card material is irrelevant.',
},
"Someone sells a 'CPN' to use instead of your Social Security number on credit applications. This is": {
  'A legal fresh start': 'Using a CPN this way is illegal.',
  'A government program': 'No government program issues CPNs for credit.',
  'Required for new immigrants': 'Immigrants can use an SSN or ITIN with lenders that accept it.',
},
'Who is legally responsible for charges an authorized user makes?': {
  'The authorized user': 'Users can spend but are not legally liable.',
  'The card network': 'Networks process payments; they do not owe the debt.',
  'No one': 'The primary cardholder owes the balance.',
},
'You cosign a loan and the borrower misses payments. What happens?': {
  'Nothing happens to you': 'Cosigners are fully responsible.',
  'Only the borrower is affected': 'The loan is on both reports.',
  'The loan is forgiven': 'Missed payments are not forgiven.',
},
'Does divorce remove a spouse from a joint credit card?': {
  'Yes, automatically': 'Divorce decrees do not change lender contracts.',
  'Only if the judge says so': 'The lender still holds both account holders responsible.',
  'After 30 days': 'There is no automatic removal.',
},
'When do most lenders report a late payment to the credit bureaus?': {
  'One day late': 'A late fee may apply, but reporting usually waits 30 days.',
  'After one year': 'Reporting happens much sooner.',
  'Never': 'Late payments are reported.',
},
'A card with a $2,000 limit closes on the 15th. You spent $500. How much should you pay before the 15th to report a 10 percent balance?': {
  '$200': 'That leaves $300 reported, which is 15 percent.',
  '$500': 'That reports $0, not 10 percent.',
  '$50': 'That leaves $450 reported.',
},
"Where do you find a card's APRs and fees in standard form?": {
  'The rewards brochure': 'Ads may omit key terms.',
  'Your credit report': 'Reports do not list card pricing.',
  "The card's back": 'Terms are in the disclosures and agreement.',
},
'You usually carry a balance. Which card feature matters most?': {
  'A big sign-up bonus': 'Interest on a carried balance outweighs bonuses.',
  'Travel points': 'Points cannot offset high interest.',
  'Card design': 'Design has no financial value.',
},
'What is the daily periodic rate on a 18.25 percent APR (365 days)?': {
  '1.52 percent': 'That is the monthly rate (APR / 12).',
  '18.25 percent': 'That is the yearly rate.',
  '0.5 percent': 'That misplaces the decimal.',
},
'Estimate one month of interest on $2,400 at 21 percent APR.': {
  '$504': 'That is a full year.',
  '$4.20': 'That misplaces the decimal.',
  '$21': 'That uses half the balance.',
},
'You carried a balance last month. When do new purchases start collecting interest?': {
  'After 21 days': 'The grace period applies only when the prior balance was paid in full.',
  'Never': 'Purchases collect interest once the grace period is lost.',
  'Only after a year': 'Interest begins much sooner.',
},
'Under the CARD Act, money paid above the minimum goes first to': {
  'The lowest APR balance': 'That was the old practice the law changed.',
  'Fees': 'Excess payments go to the highest-rate balance.',
  'The newest purchase': 'Allocation is by rate, not date.',
},
'You transfer $3,000 with a 3 percent fee to a 0 percent card for 15 months. What monthly payment clears it in time?': {
  '$200': 'That ignores the $90 fee.',
  '$250': 'That would clear it in about 12 months; it is more than needed.',
  '$90': 'That is the fee, not the payment.',
},
'A $300 cash advance has a fee of 5 percent or $10, whichever is greater. What is the fee?': {
  '$10': '5 percent of $300 is larger than $10.',
  '$30': 'That uses 10 percent.',
  '$5': 'That confuses the percent with dollars.',
},
'Which is true of most cash advances?': {
  'They have a 21-day grace period': 'Cash advances usually have no grace period.',
  'They are fee-free': 'Most charge a fee.',
  'They help utilization': 'They add a high-cost balance.',
},
'What is your maximum federal liability for unauthorized credit card charges?': {
  '$500': 'That figure relates to late-reported debit card losses.',
  'Unlimited': 'Credit card liability is capped.',
  '$0 by law in every case': 'Federal law caps it at $50; many issuers promise $0.',
},
'A wrong charge appears on your statement. Your written dispute must arrive within': {
  '7 days': 'The law allows more time.',
  '1 year': 'The deadline is much shorter.',
  'Any time': 'Missing the deadline can cost you your rights.',
},
'How much notice must an issuer give before most rate increases?': {
  '7 days': 'The CARD Act requires more.',
  '21 days': '21 days is the minimum statement-to-due-date period.',
  'None': 'Notice is required.',
},
}
