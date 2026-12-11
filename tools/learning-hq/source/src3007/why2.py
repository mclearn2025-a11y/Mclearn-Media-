# Why-not rationales for bank2.py: every wrong choice of every question.
WHY = {
'What is bootstrapping?': {
  'Selling shares to venture capital firms': 'That is equity funding.',
  'Taking a merchant cash advance': 'That is outside financing.',
  'Applying for a large bank loan': 'That is debt funding.',
},
'Which money should a new owner keep separate and not risk in the business?': {
  'Customer deposits for orders': "Deposits are meant for the business's orders.",
  'Early sales': 'Sales are business income.',
  'Presale payments': 'Presales fund production.',
},
'A 40-year-old withdraws $20,000 early from a retirement account in the 22 percent bracket. What is the estimated federal tax plus the 10 percent penalty?': {
  '$2,000': 'That is only the penalty.',
  '$4,400': 'That is only the income tax.',
  '$22,000': 'That adds the penalty to the withdrawal.',
},
'How should an owner record money they personally put into the business?': {
  'As sales revenue': 'It was not earned from customers.',
  'As an operating expense': 'It is money in, not money spent.',
  'As cost of goods sold': 'It is not a product cost.',
},
'Do federal agencies usually give grants to start an ordinary for-profit small business?': {
  'Yes, every new business qualifies': 'That is a common myth used by scammers.',
  'Yes, if you pay a processing fee': 'Agencies never charge to receive a grant.',
  'Only if you have perfect credit': 'Credit does not create grant eligibility.',
},
'A caller says you qualify for a $10,000 grant once you pay a $250 fee by gift card. This is': {
  'A normal government process': 'Agencies do not charge fees to release grants.',
  'A required tax payment': 'Taxes are never paid by gift card.',
  'A pitch competition prize': 'Real prizes do not require payment.',
},
'A grant requires $1 of matching funds for every $2 awarded. For an $8,000 grant, how much must the business provide?': {
  '$16,000': 'That doubles instead of halving.',
  '$8,000': 'That matches dollar for dollar.',
  '$2,000': 'That is one quarter.',
},
'In the SBA 7(a) program, the SBA usually': {
  'Lends money directly to every applicant': 'Approved lenders make the loans.',
  'Gives grants that need no repayment': '7(a) loans must be repaid.',
  'Buys a share of future card sales': 'That describes a merchant cash advance.',
},
'A personal guarantee on a business loan means': {
  'The loan has no interest': 'Interest still applies.',
  'The government will repay it': 'The owner is responsible.',
  'The lender cannot collect': 'It gives the lender more ways to collect.',
},
'A merchant cash advance of $15,000 has a factor rate of 1.4. How much will be repaid?': {
  '$15,600': 'That treats 1.4 as 4 percent.',
  '$6,000': 'That is only the cost.',
  '$16,400': 'That adds $1,400.',
},
'An investor pays $25,000 for 20 percent of a business. What is the post-money valuation?': {
  '$5,000': 'That multiplies instead of dividing.',
  '$45,000': 'That adds 20,000.',
  '$100,000': 'That is the pre-money valuation.',
},
'A rewards crowdfunding campaign raises $10,000 with 8 percent total fees. How much does the business receive?': {
  '$10,800': 'That adds the fees.',
  '$800': 'That is only the fees.',
  '$9,920': 'That uses 0.8 percent.',
},
'Where does a sole proprietor report business profit?': {
  'Form 1120': 'That is the C corporation return.',
  'Form 1065': 'That is the partnership return.',
  'Form W-2': 'W-2s report employee wages.',
},
'Net self-employment profit is $20,000. About how much self-employment tax is owed?': {
  '$3,060': 'That skips the 92.35 percent step.',
  '$1,530': 'That uses 7.65 percent.',
  '$1,413': 'That is half of the tax.',
},
'When is the first federal estimated tax payment for a year usually due?': {
  'January 1': 'No payment is due then.',
  'March 1': 'That is not a due date.',
  'December 31': 'The last payment is January 15 of the next year.',
},
"A taxable sale is $180 at Mississippi's 7 percent general rate. What is the total charged?": {
  '$187.00': 'That adds $7 instead of 7 percent.',
  '$12.60': 'That is only the tax.',
  '$189.00': 'That uses the 5 percent grocery rate.',
},
"An employee earns $800 gross this week. What is the employer's matching FICA?": {
  '$122.40': 'That is employee and employer combined.',
  '$49.60': 'That is only Social Security.',
  '$11.60': 'That is only Medicare.',
},
'Which form does an employer file each quarter for federal payroll taxes?': {
  'Form W-9': "That collects a contractor's taxpayer information.",
  'Schedule C': "That reports a sole proprietor's profit.",
  'Form 1040-ES': 'That is for individual estimated taxes.',
},
'Starting with 2026 payments, a business generally files Form 1099-NEC for a contractor paid at least': {
  '$600': 'That was the threshold through 2025.',
  '$20,000': 'That is the 1099-K payment platform threshold.',
  '$400': 'That is the self-employment tax filing threshold.',
},
'Which factor points toward a worker being an employee rather than a contractor?': {
  'The worker uses their own tools and sets their own hours': 'That points to a contractor.',
  'The worker can make a profit or loss on jobs': 'That points to a contractor.',
  'The worker serves many clients': 'That points to a contractor.',
},
'An owner drives 5,000 business miles in 2026. What is the standard mileage deduction?': {
  '$3,500': 'That uses 70 cents.',
  '$362.50': 'That misplaces the decimal.',
  '$5,000': 'That uses $1 a mile.',
},
'A home office of 220 square feet qualifies. What is the simplified method deduction?': {
  '$1,500': 'That is the maximum for 300 square feet.',
  '$220': 'That uses $1 a square foot.',
  '$2,200': 'That uses $10 a square foot.',
},
'What is the 2026 SIMPLE IRA employee deferral limit (before catch-ups)?': {
  '$24,500': 'That is the 401(k) deferral limit.',
  '$72,000': 'That is the SEP and total defined contribution limit.',
  '$7,500': 'That is the IRA limit.',
},
'A SEP IRA owner contributes 12 percent of pay for herself. An eligible employee earns $35,000. How much must she contribute for the employee?': {
  '$0': 'SEP contributions must be uniform for eligible employees.',
  '$3,500': 'That uses 10 percent.',
  '$12,000': 'That confuses the rate with dollars.',
},
'Which insurance covers a customer who slips and falls in your shop?': {
  "Workers' compensation": 'That covers employees.',
  'Cyber insurance': 'That covers data breaches.',
  'Commercial auto': 'That covers vehicles.',
},
"Mississippi generally requires workers' compensation insurance for employers with at least how many employees?": {
  'One': 'The requirement starts at five.',
  'Fifty': 'That is far too high.',
  'It is never required': 'It is required at five or more for most employers.',
},
'Buying insurance is an example of which risk strategy?': {
  'Avoid': 'Avoiding means not doing the risky activity.',
  'Reduce': 'Reducing means safety steps that lower risk.',
  'Accept': 'Accepting means paying small losses yourself.',
},
'A policy has a $1,000 deductible. A covered loss is $6,500. How much does insurance pay?': {
  '$6,500': 'That ignores the deductible.',
  '$1,000': 'That is what the owner pays.',
  '$7,500': 'That adds the deductible.',
},
"A supplier's email asks you to send payments to a new bank account. What should you do?": {
  'Pay the new account right away': 'This is a common business email compromise scam.',
  'Reply to the email to confirm': 'The reply may go to the criminal.',
  'Call the number in the email': 'The scammer controls that number.',
},
"Why sign contracts as 'Owner, Rivera Cleaning LLC'?": {
  'It lowers the price': 'Signature style does not affect price.',
  'It is required to get an EIN': 'EINs are not tied to signatures.',
  'It makes the contract tax-free': 'Taxes are unaffected.',
},
'A $4,000 job requires a 35 percent deposit. How much is due at completion?': {
  '$1,400': 'That is the deposit.',
  '$3,650': 'That subtracts $350.',
  '$4,000': 'That ignores the deposit.',
},
'Which control reduces internal fraud?': {
  'Letting one person handle all cash, checks and reconciliations': 'That removes any check on errors or theft.',
  'Never reviewing bank statements': 'Monthly review catches problems.',
  'Sharing one password among all staff': 'Shared logins hide who did what.',
},
"Total assets are $85,000 and total liabilities are $30,000. What is owner's equity?": {
  '$115,000': 'That adds instead of subtracting.',
  '$30,000': 'That is the liabilities.',
  '$2.83': 'That divides the two.',
},
'Current assets are $24,000 and current liabilities are $16,000. What is the current ratio?': {
  '0.67': 'That divides the other way.',
  '8,000': 'That is working capital in dollars.',
  '40,000': 'That adds the two.',
},
'The quick ratio leaves out which current asset?': {
  'Cash': 'Cash is the most liquid asset.',
  'Accounts receivable': 'Receivables are included.',
  'All assets': 'It leaves out only slower assets like inventory.',
},
'If a business plan shows the numbers do not work, the owner should': {
  'Raise the sales forecast until it works': 'Inflating numbers hides the problem and can be fraud if shown to lenders.',
  'Borrow more to cover the gap': 'Borrowing does not fix a plan that loses money.',
  'Ignore the plan and open anyway': 'That risks savings on a plan known to fail.',
},
}
