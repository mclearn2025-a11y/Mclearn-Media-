# Practice bank part 1. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Starting Smart'
Q = [
('What is the strongest evidence that customers want a new product?', ['Customers buying it at full price', 'Friends saying it is a great idea', 'A professional logo', 'A large startup loan'], 0, 'Paid sales are real evidence of demand.'),
('Startup costs are estimated at $4,000. With a 15 percent cushion, how much should the owner plan for?', ['$4,600', '$4,150', '$600', '$4,015'], 0, '$4,000 x 0.15 = $600; $4,000 + $600 = $4,600.'),
('Which business structure gives the owner no separate protection from business debts and lawsuits?', ['Sole proprietorship', 'Limited liability company', 'C corporation', 'S corporation election for an LLC'], 0, 'In a sole proprietorship the owner and the business are the same.'),
('By default, how is a single-member LLC taxed?', ['Like a sole proprietorship, with profit on Schedule C', 'Like a C corporation at 21 percent', 'It pays no tax at all', 'Like a nonprofit'], 0, 'It can elect S corporation treatment instead.'),
('A C corporation has $60,000 of taxable profit. What is its federal income tax at 21 percent?', ['$12,600', '$6,000', '$21,000', '$1,260'], 0, '$60,000 x 0.21 = $12,600.'),
('What does an S corporation election require of owners who work in the business?', ['Paying themselves a reasonable salary through payroll', 'Paying 21 percent corporate tax', 'Having more than 100 shareholders', 'Registering as a nonprofit'], 0, 'Profit above salary is not subject to self-employment tax.'),
('How much does the IRS charge for an Employer Identification Number?', ['Nothing; it is free', '$149', '$50 a year', '$300 one-time'], 0, 'Apply directly at IRS.gov.'),
('Which Mississippi agency issues sales tax permits?', ['The Department of Revenue', 'The Secretary of State', 'The State Department of Health', 'MDES'], 0, 'Register before the first taxable sale.'),
("A letter demands $95 for a 'required certificate of good standing.' What should you do first?", ['Check the requirement directly with the official state agency', 'Pay it right away to avoid penalties', 'Send your bank login so they can verify you', 'Dissolve the business'], 0, 'Compliance scams imitate official notices.'),
('Why should an LLC owner avoid paying personal bills from the business account?', ['Mixing funds confuses records and can weaken liability protection', 'It is the only way to get an EIN', 'It lowers sales tax owed', 'Banks require it'], 0, "Courts may 'pierce the veil' when funds are mixed."),
('Monthly profit is $2,500. The owner sets aside 25 percent for taxes and keeps $300 as a cushion. How much can the owner draw?', ['$1,575', '$2,200', '$1,875', '$625'], 0, '$2,500 x 0.25 = $625; $2,500 - $625 - $300 = $1,575.'),
('Under the cash method of accounting, income is recorded when', ['Payment is received', 'An invoice is sent', 'A quote is accepted', 'The year ends'], 0, 'Expenses are recorded when paid.'),
]
CAT2 = 'Pricing and Profit'
Q2 = [
('Which is a variable cost for a lawn care business?', ['Fuel for the mowers', 'Truck insurance', 'Phone plan base fee', 'Website hosting'], 0, 'Fuel rises with each yard mowed.'),
('Variable cost is $5 per unit. Fixed costs are $1,200 a month and the owner expects to sell 300 units. What is the full cost per unit?', ['$9', '$5', '$4', '$1,205'], 0, '$1,200 / 300 = $4; $5 + $4 = $9.'),
('If sales volume drops while fixed costs stay the same, the full cost per unit', ['Rises', 'Falls', 'Stays the same', 'Becomes zero'], 0, 'Selling more lowers the fixed share per unit.'),
('An item costs $20 and sells for $30. What is the gross margin?', ['33.3 percent', '50 percent', '10 percent', '66.7 percent'], 0, '$10 / $30 = 33.3 percent.'),
('An item costs $20 and sells for $30. What is the markup?', ['50 percent', '33.3 percent', '150 percent', '10 percent'], 0, '$10 / $20 = 50 percent.'),
('Cost is $24. What price gives a 40 percent gross margin?', ['$40', '$33.60', '$9.60', '$60'], 0, '$24 / (1 - 0.40) = $24 / 0.60 = $40.'),
('Price $50, variable cost $20, fixed costs $3,000 a month. What is break-even in units?', ['100 units', '60 units', '150 units', '43 units'], 0, 'Contribution margin $30; $3,000 / $30 = 100.'),
('Price $50, variable cost $20, fixed costs $3,000. How many units earn a $1,500 monthly profit?', ['150 units', '100 units', '50 units', '90 units'], 0, '($3,000 + $1,500) / $30 = 150.'),
('Break-even comes out to 41.2 units. How many must the business sell to break even?', ['42', '41', '40', '50'], 0, 'Always round break-even up.'),
('Raising the price while costs stay the same will', ['Lower the break-even point', 'Raise the break-even point', 'Leave break-even unchanged', 'Eliminate fixed costs'], 0, 'Each sale contributes more to fixed costs.'),
('Revenue $20,000, cost of goods sold $8,000, operating expenses $9,000. What is net profit (no other items)?', ['$3,000', '$12,000', '$11,000', '$17,000'], 0, '$20,000 - $8,000 - $9,000 = $3,000.'),
('On a profit and loss statement, the principal part of a loan payment is', ['Not an expense; only the interest is', 'An operating expense', 'Cost of goods sold', 'Revenue'], 0, 'Principal reduces the loan balance on the balance sheet.'),
]
CAT3 = 'Managing Cash'
Q3 = [
('Which uses cash but does not appear as an expense on the P&L?', ['Buying inventory that has not yet sold', 'Monthly rent', 'Advertising', 'Utilities'], 0, 'Inventory becomes cost of goods sold only when it sells.'),
('Starting cash is $6,000. This week the business collects $3,400 and pays $4,100 of bills and a $500 loan payment. What is ending cash?', ['$4,800', '$5,300', '$13,000', '$4,300'], 0, '$6,000 + $3,400 - $4,100 - $500 = $4,800.'),
('Why is skipping payroll tax deposits to pay other bills especially dangerous?', ['Owners can be held personally liable for unpaid trust fund taxes', "It lowers the business's profit", 'It raises the sales tax rate', 'It is allowed for the first year'], 0, 'Withheld taxes belong to employees and the government.'),
('A business has $4,000 of fixed costs a month. What is a three-month cash reserve?', ['$12,000', '$4,000', '$1,333', '$7,000'], 0, '$4,000 x 3 = $12,000.'),
('Which item belongs in a cash flow forecast but not on the P&L?', ['Owner draws by a sole proprietor', 'Advertising', 'Cost of goods sold', 'Rent'], 0, 'Draws use cash but are not expenses for sole proprietors.'),
('Budgeted supplies were $800; actual spending was $950. What is the variance?', ['$150 over budget', '$150 under budget', '$1,750 over budget', '$950 over budget'], 0, '$950 - $800 = $150 over.'),
('A $3,000 invoice has terms 2/10 net 30. How much does the customer pay if they pay on day 7?', ['$2,940', '$3,000', '$2,400', '$2,700'], 0, '$3,000 x 0.98 = $2,940.'),
('Card sales are $8,000 a month with a 3 percent processing fee. What are the monthly fees (ignoring fixed fees)?', ['$240', '$24', '$2,400', '$80'], 0, '$8,000 x 0.03 = $240.'),
("A 'customer' sends a check for $900 more than the price and asks you to refund the difference. This is most likely", ['An overpayment scam', 'A generous tip to keep', 'A bank error you should ignore', 'Normal business practice'], 0, 'Wait for checks to clear and never refund overpayments.'),
('In Mississippi, justice courts handle civil claims up to', ['$3,500', '$500', '$35,000', 'There is no limit'], 0, 'Larger claims go to county or circuit court.'),
('Cost of goods sold is $72,000 a year and average inventory is $12,000. What is inventory turnover?', ['6', '0.17', '60', '12'], 0, '$72,000 / $12,000 = 6, about every 61 days.'),
('Daily use is 6 units, supplier lead time is 7 days and safety stock is 10 units. What is the reorder point?', ['52 units', '42 units', '23 units', '70 units'], 0, '6 x 7 + 10 = 52.'),
]
