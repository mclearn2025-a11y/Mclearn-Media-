# Entrepreneurship practice bank, part 2.
CAT = "Money and cash flow"
Q = [
("Which is an ongoing operating cost rather than a one-time startup cost?", ["Initial equipment purchase", "Monthly software subscription", "Business registration fee", "Opening inventory"], 1, "Subscriptions recur monthly."),
("Taking a bank loan rather than selling equity means you", ["Give up ownership", "Keep ownership but repay with interest", "Never repay", "Must take a board seat"], 1, "Debt is repaid; equity is ownership."),
("Which organization guarantees certain small business loans made by lenders?", ["IRS", "SBA", "FTC", "USPTO"], 1, "The SBA guarantees 7(a) and other loans."),
("Cash basis accounting records income when", ["The invoice is sent", "Money is received", "The order is placed", "The year ends"], 1, "Cash basis follows actual money movement."),
("Accounts payable are", ["Money customers owe you", "Money you owe suppliers", "Your cash balance", "Owner's equity"], 1, "Payables are what the business owes."),
("Revenue $50,000, COGS $20,000, operating expenses $18,000. Operating profit?", ["$30,000", "$12,000", "$32,000", "$38,000"], 1, "50,000 − 20,000 − 18,000 = $12,000."),
("Which statement shows a business's financial position at a single point in time?", ["Income statement", "Balance sheet", "Cash flow statement", "Sales forecast"], 1, "The balance sheet is a snapshot."),
("A fast-growing business runs short of cash mainly because", ["It sells too little", "It pays for materials and staff before customers pay", "Growth reduces costs", "Taxes disappear"], 1, "Growth consumes cash before it returns."),
("Starting cash $3,000, cash in $8,000, cash out $9,500. Ending cash?", ["$1,500", "$2,500", "$4,500", "$500"], 0, "3,000 + 8,000 − 9,500 = $1,500."),
("Price $30, variable cost $12, fixed costs $3,600 per month. Break-even units?", ["120", "200", "300", "100"], 1, "3,600 ÷ 18 = 200."),
("Fixed costs $2,000, contribution margin ratio 40%. Break-even sales dollars?", ["$800", "$5,000", "$2,800", "$4,000"], 1, "2,000 ÷ 0.40 = $5,000."),
("Signing a new, more expensive lease will", ["Lower the break-even point", "Raise the break-even point", "Not affect break-even", "Raise contribution margin"], 1, "Higher fixed costs raise break-even."),
]
CAT2 = "Marketing and sales"
Q2 = [
("Which channel is free and especially important for local service businesses?", ["Television ads", "Google Business Profile", "Billboards", "Trade shows"], 1, "It helps local customers find you in search and maps."),
("The CAN-SPAM Act requires marketing emails to", ["Be sent daily", "Include a way to unsubscribe and a physical address", "Use images", "Offer discounts"], 1, "Unsubscribe options and identification are required."),
("Return on ad spend is calculated as", ["Ad spend ÷ revenue", "Revenue from ads ÷ ad spend", "Customers ÷ visitors", "Profit ÷ assets"], 1, "ROAS = ad revenue ÷ ad spend."),
("200 visitors, 8 buy. Conversion rate?", ["2%", "4%", "8%", "25%"], 1, "8 ÷ 200 = 4%."),
("Which stage of the funnel comes first?", ["Conversion", "Awareness", "Loyalty", "Advocacy"], 1, "Customers must first learn you exist."),
("A one-liner should mainly explain", ["Your full history", "What you do and for whom", "Your tax status", "Your competitors' flaws"], 1, "It's a clear summary of offer and audience."),
("Posting fake reviews of your own business is", ["Good marketing", "Illegal and deceptive", "Required for new businesses", "Allowed if positive"], 1, "The FTC treats fake reviews as deceptive."),
("In sales, the acronym check of need, budget, authority and timeline is used for", ["Closing", "Qualifying leads", "Invoicing", "Branding"], 1, "It determines whether a lead is a good fit."),
("A customer says, 'I need to think about it.' A good response is", ["Pressure them to sign now", "Ask what is still unclear and agree on a follow-up", "Cut the price in half", "End the conversation"], 1, "Clarify concerns and set a next step."),
("A customer buys $40 per order, 10 times a year, for 5 years. Lifetime value?", ["$400", "$2,000", "$200", "$4,000"], 1, "40 × 10 × 5 = $2,000."),
("Net Promoter Score treats customers who answer 9 or 10 as", ["Detractors", "Passives", "Promoters", "Churned"], 2, "9 and 10 are promoters."),
("Which tactic most directly improves retention?", ["Running a new billboard", "Sending reorder reminders and a loyalty program", "Changing the logo", "Raising acquisition spend"], 1, "Reminders and loyalty perks bring customers back."),
]
CAT3 = "Operations, team and growth"
Q3 = [
("A checklist describing exactly how to pack and ship an order is a", ["KPI", "Standard operating procedure", "Trademark", "Balance sheet"], 1, "Documented steps are an SOP."),
("Keeping too much inventory is a problem because it", ["Ties up cash", "Increases sales", "Lowers storage costs", "Is required by law"], 0, "Unsold inventory holds cash you could use elsewhere."),
("Lean thinking focuses on", ["Adding steps", "Removing waste such as waiting and rework", "Hiring more managers", "Increasing inventory"], 1, "Lean removes waste."),
("Which is a leading indicator for an online shop?", ["Last year's profit", "Email sign-ups this week", "Taxes paid last quarter", "Last month's revenue"], 1, "Sign-ups predict future sales."),
("If CLV is $300 and CAC is $350, the business", ["Has healthy unit economics", "Loses money acquiring each customer", "Should spend more on ads", "Has no costs"], 1, "Acquisition costs exceed lifetime value."),
("Misclassifying an employee as a contractor can result in", ["Lower taxes with no risk", "Back taxes and penalties", "A trademark", "Automatic LLC status"], 1, "Misclassification brings penalties."),
("Employees complete Form W-4 to", ["Verify work eligibility", "Set federal income tax withholding", "Register a business", "Claim unemployment"], 1, "The W-4 tells employers how much to withhold."),
("Unpaid internships at for-profit businesses", ["Are always allowed", "Must meet strict legal tests, so paying interns is safer", "Replace employees legally", "Require no rules"], 1, "FLSA tests limit unpaid internships."),
("A hair salon adding a line of shampoo for its clients is", ["Market penetration", "Product development", "Market development", "Diversification"], 1, "New products for existing customers."),
("Scaling differs from simply growing because scaling", ["Adds costs at the same rate as revenue", "Grows revenue faster than costs", "Requires a new building", "Means hiring for every sale"], 1, "Scaling improves the revenue-to-cost ratio."),
("A business gets 60 percent of revenue from one client. The main risk is", ["Too much diversification", "Dependence on a single customer", "Low prices", "High retention"], 1, "Losing that client would be severe."),
("Free business plan reviews and mentoring are offered by", ["SCORE", "The IRS", "The FTC", "Credit card companies"], 0, "SCORE provides free mentoring."),
]
