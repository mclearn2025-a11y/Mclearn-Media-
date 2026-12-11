# Practice bank part 2. Answer index = position of the correct choice (merge.py reshuffles).
CAT = 'Funding a Business'
Q = [
('What is bootstrapping?', ['Funding a business with personal savings and the cash it earns', 'Selling shares to venture capital firms', 'Taking a merchant cash advance', 'Applying for a large bank loan'], 0, 'Owners keep full ownership.'),
('Which money should a new owner keep separate and not risk in the business?', ['Their personal emergency fund', 'Customer deposits for orders', 'Early sales', 'Presale payments'], 0, 'Set personal risk limits before starting.'),
('A 40-year-old withdraws $20,000 early from a retirement account in the 22 percent bracket. What is the estimated federal tax plus the 10 percent penalty?', ['$6,400', '$2,000', '$4,400', '$22,000'], 0, '$4,400 tax + $2,000 penalty = $6,400, before any state tax.'),
('How should an owner record money they personally put into the business?', ['As an owner contribution (capital)', 'As sales revenue', 'As an operating expense', 'As cost of goods sold'], 0, 'Recording it as sales would overstate profit.'),
('Do federal agencies usually give grants to start an ordinary for-profit small business?', ['Rarely; most federal grants go to organizations and research', 'Yes, every new business qualifies', 'Yes, if you pay a processing fee', 'Only if you have perfect credit'], 0, 'SBIR and STTR fund small business research.'),
('A caller says you qualify for a $10,000 grant once you pay a $250 fee by gift card. This is', ['A grant scam', 'A normal government process', 'A required tax payment', 'A pitch competition prize'], 0, 'Report it at ReportFraud.ftc.gov.'),
('A grant requires $1 of matching funds for every $2 awarded. For an $8,000 grant, how much must the business provide?', ['$4,000', '$16,000', '$8,000', '$2,000'], 0, '$8,000 / 2 = $4,000.'),
('In the SBA 7(a) program, the SBA usually', ['Guarantees part of a loan made by an approved lender', 'Lends money directly to every applicant', 'Gives grants that need no repayment', 'Buys a share of future card sales'], 0, 'The guarantee makes lending easier for small businesses.'),
('A personal guarantee on a business loan means', ['The owner must repay personally if the business cannot', 'The loan has no interest', 'The government will repay it', 'The lender cannot collect'], 0, "It puts the owner's personal assets at risk."),
('A merchant cash advance of $15,000 has a factor rate of 1.4. How much will be repaid?', ['$21,000', '$15,600', '$6,000', '$16,400'], 0, '$15,000 x 1.4 = $21,000, a $6,000 cost.'),
('An investor pays $25,000 for 20 percent of a business. What is the post-money valuation?', ['$125,000', '$5,000', '$45,000', '$100,000'], 0, '$25,000 / 0.20 = $125,000.'),
('A rewards crowdfunding campaign raises $10,000 with 8 percent total fees. How much does the business receive?', ['$9,200', '$10,800', '$800', '$9,920'], 0, '$10,000 x 0.92 = $9,200.'),
]
CAT2 = 'Business Taxes and Records'
Q2 = [
('Where does a sole proprietor report business profit?', ['Schedule C of Form 1040', 'Form 1120', 'Form 1065', 'Form W-2'], 0, "Profit flows to the owner's personal return."),
('Net self-employment profit is $20,000. About how much self-employment tax is owed?', ['$2,826', '$3,060', '$1,530', '$1,413'], 0, '$20,000 x 0.9235 x 0.153 = about $2,826.'),
('When is the first federal estimated tax payment for a year usually due?', ['April 15', 'January 1', 'March 1', 'December 31'], 0, 'Then June 15, September 15 and January 15.'),
("A taxable sale is $180 at Mississippi's 7 percent general rate. What is the total charged?", ['$192.60', '$187.00', '$12.60', '$189.00'], 0, '$180 x 0.07 = $12.60; total $192.60.'),
("An employee earns $800 gross this week. What is the employer's matching FICA?", ['$61.20', '$122.40', '$49.60', '$11.60'], 0, '$800 x 0.0765 = $61.20.'),
('Which form does an employer file each quarter for federal payroll taxes?', ['Form 941', 'Form W-9', 'Schedule C', 'Form 1040-ES'], 0, 'Form 940 is the yearly FUTA return.'),
('Starting with 2026 payments, a business generally files Form 1099-NEC for a contractor paid at least', ['$2,000', '$600', '$20,000', '$400'], 0, 'Collect a W-9 before paying.'),
('Which factor points toward a worker being an employee rather than a contractor?', ['The business controls how, when and where the work is done', 'The worker uses their own tools and sets their own hours', 'The worker can make a profit or loss on jobs', 'The worker serves many clients'], 0, 'The IRS looks at behavioral, financial and relationship factors.'),
('An owner drives 5,000 business miles in 2026. What is the standard mileage deduction?', ['$3,625', '$3,500', '$362.50', '$5,000'], 0, '5,000 x $0.725 = $3,625.'),
('A home office of 220 square feet qualifies. What is the simplified method deduction?', ['$1,100', '$1,500', '$220', '$2,200'], 0, '220 x $5 = $1,100.'),
('What is the 2026 SIMPLE IRA employee deferral limit (before catch-ups)?', ['$17,000', '$24,500', '$72,000', '$7,500'], 0, 'Catch-ups add $4,000 at 50, or $5,250 at ages 60 to 63.'),
('A SEP IRA owner contributes 12 percent of pay for herself. An eligible employee earns $35,000. How much must she contribute for the employee?', ['$4,200', '$0', '$3,500', '$12,000'], 0, '$35,000 x 0.12 = $4,200.'),
]
CAT3 = 'Protecting and Growing'
Q3 = [
('Which insurance covers a customer who slips and falls in your shop?', ['General liability', "Workers' compensation", 'Cyber insurance', 'Commercial auto'], 0, "Many small businesses get it in a business owner's policy."),
("Mississippi generally requires workers' compensation insurance for employers with at least how many employees?", ['Five', 'One', 'Fifty', 'It is never required'], 0, 'Check rules for your industry.'),
('Buying insurance is an example of which risk strategy?', ['Transfer', 'Avoid', 'Reduce', 'Accept'], 0, 'The insurer takes on the financial risk.'),
('A policy has a $1,000 deductible. A covered loss is $6,500. How much does insurance pay?', ['$5,500', '$6,500', '$1,000', '$7,500'], 0, '$6,500 - $1,000 = $5,500.'),
("A supplier's email asks you to send payments to a new bank account. What should you do?", ['Confirm by phone using a number you already have', 'Pay the new account right away', 'Reply to the email to confirm', 'Call the number in the email'], 0, 'Require two people to approve payment changes.'),
("Why sign contracts as 'Owner, Rivera Cleaning LLC'?", ['It shows the LLC, not you personally, is the party', 'It lowers the price', 'It is required to get an EIN', 'It makes the contract tax-free'], 0, 'It helps keep the liability shield.'),
('A $4,000 job requires a 35 percent deposit. How much is due at completion?', ['$2,600', '$1,400', '$3,650', '$4,000'], 0, 'Deposit $1,400; balance $4,000 - $1,400 = $2,600.'),
('Which control reduces internal fraud?', ['Separating money duties among different people', 'Letting one person handle all cash, checks and reconciliations', 'Never reviewing bank statements', 'Sharing one password among all staff'], 0, "Different people check each other's work."),
("Total assets are $85,000 and total liabilities are $30,000. What is owner's equity?", ['$55,000', '$115,000', '$30,000', '$2.83'], 0, 'Assets - liabilities = $55,000.'),
('Current assets are $24,000 and current liabilities are $16,000. What is the current ratio?', ['1.5', '0.67', '8,000', '40,000'], 0, '$24,000 / $16,000 = 1.5.'),
('The quick ratio leaves out which current asset?', ['Inventory', 'Cash', 'Accounts receivable', 'All assets'], 0, 'Inventory may take time to turn into cash.'),
('If a business plan shows the numbers do not work, the owner should', ['Change the plan before losing money', 'Raise the sales forecast until it works', 'Borrow more to cover the gap', 'Ignore the plan and open anyway'], 0, 'A plan is a decision tool.'),
]
