# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'What is the strongest evidence that customers want a new product?': {
  'Friends saying it is a great idea': 'Compliments cost nothing and often come from politeness.',
  'A professional logo': 'A logo does not show demand.',
  'A large startup loan': 'Borrowing money says nothing about customers.',
},
'Startup costs are estimated at $4,000. With a 15 percent cushion, how much should the owner plan for?': {
  '$4,150': 'That adds $150 instead of 15 percent.',
  '$600': 'That is only the cushion.',
  '$4,015': 'That adds 15 dollars instead of 15 percent.',
},
'Which business structure gives the owner no separate protection from business debts and lawsuits?': {
  'Limited liability company': 'An LLC generally protects personal assets when kept separate.',
  'C corporation': 'Shareholders are generally protected.',
  'S corporation election for an LLC': 'The entity still provides liability protection.',
},
'By default, how is a single-member LLC taxed?': {
  'Like a C corporation at 21 percent': 'That requires an election or incorporation.',
  'It pays no tax at all': 'The owner pays tax on the profit.',
  'Like a nonprofit': 'Nonprofits are a different path.',
},
'A C corporation has $60,000 of taxable profit. What is its federal income tax at 21 percent?': {
  '$6,000': 'That uses 10 percent.',
  '$21,000': 'That is 21 percent of $100,000.',
  '$1,260': 'That misplaces the decimal.',
},
'What does an S corporation election require of owners who work in the business?': {
  'Paying 21 percent corporate tax': 'S corporation profits pass through to owners.',
  'Having more than 100 shareholders': 'The limit is 100 shareholders.',
  'Registering as a nonprofit': 'It is a tax election for for-profit businesses.',
},
'How much does the IRS charge for an Employer Identification Number?': {
  '$149': 'That is what some third-party sites charge.',
  '$50 a year': 'There is no yearly fee.',
  '$300 one-time': 'The IRS charges no fee.',
},
'Which Mississippi agency issues sales tax permits?': {
  'The Secretary of State': 'It handles LLC and corporation filings.',
  'The State Department of Health': 'It handles food permits.',
  'MDES': 'It handles unemployment insurance tax.',
},
"A letter demands $95 for a 'required certificate of good standing.' What should you do first?": {
  'Pay it right away to avoid penalties': 'Many such letters come from private companies.',
  'Send your bank login so they can verify you': 'Never share login details.',
  'Dissolve the business': 'That is an extreme and unnecessary step.',
},
'Why should an LLC owner avoid paying personal bills from the business account?': {
  'It is the only way to get an EIN': 'The EIN has nothing to do with it.',
  'It lowers sales tax owed': 'Sales tax is based on taxable sales.',
  'Banks require it': 'The issue is records and liability.',
},
'Monthly profit is $2,500. The owner sets aside 25 percent for taxes and keeps $300 as a cushion. How much can the owner draw?': {
  '$2,200': 'That ignores the tax set-aside.',
  '$1,875': 'That ignores the cushion.',
  '$625': 'That is only the tax set-aside.',
},
'Under the cash method of accounting, income is recorded when': {
  'An invoice is sent': 'That is the accrual method.',
  'A quote is accepted': 'No income has been earned or received yet.',
  'The year ends': 'Income is recorded throughout the year.',
},
'Which is a variable cost for a lawn care business?': {
  'Truck insurance': 'Insurance is a fixed monthly cost.',
  'Phone plan base fee': 'The base fee stays the same each month.',
  'Website hosting': 'Hosting does not change with jobs done.',
},
'Variable cost is $5 per unit. Fixed costs are $1,200 a month and the owner expects to sell 300 units. What is the full cost per unit?': {
  '$5': 'That leaves out the fixed cost share.',
  '$4': 'That is only the fixed cost share.',
  '$1,205': 'That adds total fixed costs to one unit.',
},
'If sales volume drops while fixed costs stay the same, the full cost per unit': {
  'Falls': 'Fixed costs are spread over fewer units.',
  'Stays the same': 'The fixed share per unit changes with volume.',
  'Becomes zero': 'Costs do not disappear.',
},
'An item costs $20 and sells for $30. What is the gross margin?': {
  '50 percent': 'That is the markup on cost.',
  '10 percent': 'That confuses dollars with percent.',
  '66.7 percent': 'That is cost divided by price.',
},
'An item costs $20 and sells for $30. What is the markup?': {
  '33.3 percent': 'That is the margin on price.',
  '150 percent': 'That is price divided by cost.',
  '10 percent': 'That confuses dollars with percent.',
},
'Cost is $24. What price gives a 40 percent gross margin?': {
  '$33.60': 'That adds a 40 percent markup.',
  '$9.60': 'That is only 40 percent of cost.',
  '$60': 'That divides cost by 0.40.',
},
'Price $50, variable cost $20, fixed costs $3,000 a month. What is break-even in units?': {
  '60 units': 'That divides by price.',
  '150 units': 'That divides by variable cost.',
  '43 units': 'That divides by price plus variable cost.',
},
'Price $50, variable cost $20, fixed costs $3,000. How many units earn a $1,500 monthly profit?': {
  '100 units': 'That is break-even with no profit.',
  '50 units': 'That covers only the profit goal.',
  '90 units': 'That divides by price.',
},
'Break-even comes out to 41.2 units. How many must the business sell to break even?': {
  '41': '41 units leave a small loss.',
  '40': 'That rounds the wrong way.',
  '50': 'That is more than needed.',
},
'Raising the price while costs stay the same will': {
  'Raise the break-even point': 'A bigger contribution margin needs fewer sales.',
  'Leave break-even unchanged': 'Contribution margin changes with price.',
  'Eliminate fixed costs': 'Fixed costs remain.',
},
'Revenue $20,000, cost of goods sold $8,000, operating expenses $9,000. What is net profit (no other items)?': {
  '$12,000': 'That is gross profit.',
  '$11,000': 'That subtracts only operating expenses.',
  '$17,000': 'That subtracts the two costs from the wrong total.',
},
'On a profit and loss statement, the principal part of a loan payment is': {
  'An operating expense': 'Principal repays the debt.',
  'Cost of goods sold': 'It is not a direct cost of products.',
  'Revenue': 'Repaying a loan is not income.',
},
'Which uses cash but does not appear as an expense on the P&L?': {
  'Monthly rent': 'Rent is an operating expense.',
  'Advertising': 'Advertising is an operating expense.',
  'Utilities': 'Utilities are an operating expense.',
},
'Starting cash is $6,000. This week the business collects $3,400 and pays $4,100 of bills and a $500 loan payment. What is ending cash?': {
  '$5,300': 'That leaves out the loan payment.',
  '$13,000': 'That adds everything.',
  '$4,300': 'That subtracts the loan payment twice.',
},
'Why is skipping payroll tax deposits to pay other bills especially dangerous?': {
  "It lowers the business's profit": 'The issue is legal liability, not profit.',
  'It raises the sales tax rate': 'It does not change sales tax.',
  'It is allowed for the first year': 'There is no such exception.',
},
'A business has $4,000 of fixed costs a month. What is a three-month cash reserve?': {
  '$4,000': 'That is one month.',
  '$1,333': 'That divides instead of multiplying.',
  '$7,000': 'That adds $3,000 instead of multiplying.',
},
'Which item belongs in a cash flow forecast but not on the P&L?': {
  'Advertising': 'Advertising is on both.',
  'Cost of goods sold': 'COGS is on the P&L.',
  'Rent': 'Rent is on the P&L.',
},
'Budgeted supplies were $800; actual spending was $950. What is the variance?': {
  '$150 under budget': 'Actual spending was higher than planned.',
  '$1,750 over budget': 'That adds the two amounts.',
  '$950 over budget': 'That ignores the budget.',
},
'A $3,000 invoice has terms 2/10 net 30. How much does the customer pay if they pay on day 7?': {
  '$3,000': 'That ignores the early payment discount.',
  '$2,400': 'That takes 20 percent off.',
  '$2,700': 'That takes 10 percent off.',
},
'Card sales are $8,000 a month with a 3 percent processing fee. What are the monthly fees (ignoring fixed fees)?': {
  '$24': 'That uses 0.3 percent.',
  '$2,400': 'That uses 30 percent.',
  '$80': 'That uses 1 percent.',
},
"A 'customer' sends a check for $900 more than the price and asks you to refund the difference. This is most likely": {
  'A generous tip to keep': 'The check often bounces after you send money.',
  'A bank error you should ignore': 'It is a common scam pattern.',
  'Normal business practice': 'Legitimate customers pay the invoice amount.',
},
'In Mississippi, justice courts handle civil claims up to': {
  '$500': 'That is too low.',
  '$35,000': 'That is ten times the limit.',
  'There is no limit': 'Justice courts have a set limit.',
},
'Cost of goods sold is $72,000 a year and average inventory is $12,000. What is inventory turnover?': {
  '0.17': 'That divides inventory by COGS.',
  '60': 'That subtracts and divides by 1,000.',
  '12': 'That is the inventory in thousands.',
},
'Daily use is 6 units, supplier lead time is 7 days and safety stock is 10 units. What is the reorder point?': {
  '42 units': 'That leaves out safety stock.',
  '23 units': 'That adds instead of multiplying.',
  '70 units': 'That multiplies safety stock by lead time.',
},
}
