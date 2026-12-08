"""Expert depth for Entrepreneurship units 4-6: a Go deeper section, practice exercises
with model answers, and sources for each lesson. Keys must match lesson titles exactly.
Edit freely; merge.py checks every key, exercise and link when you rebuild."""

SBA = "https://www.sba.gov/business-guide/"

DEEP = {

"Startup costs and funding options": {
"deeper": """Experts separate startup money into three buckets, because each has a different source and risk.

1. One-time costs: equipment, deposits, initial inventory, licenses, legal setup, a website.
2. Operating runway: the monthly costs (rent, software, insurance, your minimum pay) for the months before revenue covers them. Underestimating runway is the most common reason a viable business runs out of money.
3. Contingency: the SBA suggests a cushion of about 10 percent for costs you cannot predict; many advisers use 15 to 20 percent for first-time founders.

Runway in months = cash available ÷ monthly net burn (costs minus revenue). Plan for revenue to arrive later and slower than you hope, and for costs to arrive sooner.

The funding ladder, roughly in order of cost and control:
- Bootstrapping and customer funding. Personal savings, revenue, deposits and preorders. You keep full control and discipline. Customer prepayment is the cheapest capital there is.
- Friends and family. Put every arrangement in writing (a loan with an interest rate and schedule, or equity with documents), and only accept money they can afford to lose.
- Microloans. The SBA Microloan program provides loans up to $50,000 through nonprofit intermediaries, often with training and mentoring included. Community development financial institutions (CDFIs) serve similar borrowers.
- SBA-guaranteed bank loans. The SBA does not lend directly in its main 7(a) program; it guarantees part of a lender's loan, which makes banks willing to lend to smaller firms. 7(a) loans go up to $5 million. Lenders look at the "five Cs": character (credit history), capacity (cash flow to repay), capital (your own investment), collateral and conditions. Expect a personal guarantee.
- Grants. Small business grants are rare and competitive; federal grants mostly go to research (the SBIR and STTR programs) and some state or local economic development programs. Be wary of anyone charging a fee for "free grant money."
- Crowdfunding. Rewards crowdfunding (presales) is not a security. Equity crowdfunding under the SEC's Regulation Crowdfunding lets businesses raise up to $5 million in 12 months from the public through a registered portal, with disclosure requirements.
- Angel investors and venture capital. Equity in exchange for ownership and influence. Venture capital fits only businesses that could plausibly grow very large, quickly; most small businesses are not, and should not be, venture-backed.

Debt versus equity. Debt must be repaid with interest whether or not the business succeeds, but you keep ownership. Equity does not have to be repaid, but it is usually the most expensive capital if the business does well, because investors own part of all future profits.

Tax note. The IRS lets a business deduct up to $5,000 of startup costs and $5,000 of organizational costs in the first year, reduced dollar for dollar once each category exceeds $50,000; the rest is amortized over 180 months.""",
"practice": [
{"task": """Build a startup budget for a mobile coffee cart: list one-time costs, monthly costs, and calculate the total needed for six months of runway plus a 15 percent contingency, assuming revenue covers half of monthly costs during that time.""",
"answer": """Example: one-time costs of $18,000 (cart $12,000, espresso machine and grinder $4,000, permits and health inspection $800, initial supplies $700, website and signage $500). Monthly costs of $3,000 (commissary kitchen $600, insurance $150, ingredients $1,200, phone and software $100, owner draw $950). Net burn at 50 percent coverage = $1,500 a month, so six months = $9,000. Subtotal $27,000, plus 15 percent contingency of $4,050 = $31,050. A strong answer shows every line and states the revenue assumption explicitly."""},
{"task": """Compare two offers for $40,000: a five-year loan at 10 percent interest, or an investor who wants 20 percent of the business. If profit reaches $100,000 a year by year five, which costs more?""",
"answer": """The loan's monthly payment is about $850, for total payments of about $51,000, so interest costs roughly $11,000 over five years. The investor's 20 percent of $100,000 of annual profit is $20,000 a year, every year, plus a share of the sale value. If the business succeeds, equity is far more expensive. If it fails, the loan still has to be repaid (often personally guaranteed), while the investor shares the loss. The right choice depends on how confident you are in the cash flow to make payments."""},
{"task": """Prepare answers to the "five Cs" a lender will ask about for your own idea.""",
"answer": """A strong preparation states: Character: credit score, any past problems and how they were resolved, industry experience. Capacity: projected monthly cash flow and how many times it covers the loan payment (lenders often look for a debt service coverage ratio of about 1.25 or higher). Capital: how much of your own money you are investing. Collateral: equipment, vehicles or other assets that can secure the loan. Conditions: the purpose of the loan and the state of the local market. Bringing this in writing shows the lender you understand the risk."""}
],
"sources": [
["SBA: Calculate your startup costs", SBA + "plan-your-business/calculate-your-startup-costs"],
["SBA: Fund your business", SBA + "plan-your-business/fund-your-business"],
["SBA: Microloans", "https://www.sba.gov/funding-programs/loans/microloans"],
["SEC: Regulation Crowdfunding", "https://www.sec.gov/resources-small-businesses/exempt-offerings/regulation-crowdfunding"],
["IRS: Deducting business expenses (including startup costs)", "https://www.irs.gov/businesses/small-businesses-self-employed/deducting-business-expenses"]
]
},

"Bookkeeping and financial statements": {
"deeper": """Bookkeeping is the daily recording of transactions; accounting turns those records into statements and decisions. Experts set up the system so that the statements nearly produce themselves.

Cash or accrual. Cash-basis accounting records income when money arrives and expenses when they are paid; it is simple and most small businesses use it for taxes. Accrual accounting records income when it is earned and expenses when they are incurred, matching them to the same period, which gives a truer picture of profit. Larger businesses (generally those with average annual receipts above an inflation-adjusted threshold of about $30 million) and most with inventory face rules about which method they may use for taxes. Many owners keep their management reports on an accrual basis even when filing on a cash basis.

Double-entry logic. Every transaction affects at least two accounts, and the accounting equation always balances: assets = liabilities + owner's equity. Buying a $2,000 laptop with cash lowers cash and raises equipment; borrowing $10,000 raises cash and raises a loan liability. If the equation does not balance, there is an error.

How the three statements connect:
- The income statement (profit and loss) shows revenue minus cost of goods sold equals gross profit, minus operating expenses equals operating profit, then interest and taxes to net income, for a period of time.
- The balance sheet shows assets, liabilities and equity at a single point in time.
- The cash flow statement explains why cash changed during the period, through operating, investing and financing activities.
Net income flows into equity on the balance sheet. The cash flow statement starts from net income and adjusts for non-cash items (such as depreciation) and changes in working capital (receivables, inventory and payables) to explain the ending cash balance.

The monthly close. Once a month: categorize every transaction, reconcile every bank and card account to the statement, review unpaid invoices and bills, record any accruals you track, and produce the three statements. Then compare them with last month and your budget. A business that closes its books monthly catches errors, theft and trends while they are still small.

Records the IRS expects. Keep supporting documents (receipts, invoices, bank statements, mileage logs) that show the amount, date, payee and business purpose. The general rule is to keep records for three years after filing, longer in some cases (for example, four years for employment tax records and seven years for a bad-debt deduction or worthless securities). Records supporting the cost of property are kept until the property is disposed of, plus the limitation period.

Key ratios to watch: gross margin, net margin, current ratio (current assets ÷ current liabilities, with above 1 meaning short-term obligations are covered) and days sales outstanding (how long customers take to pay).""",
"practice": [
{"task": """Record these transactions with their effect on the accounting equation: (1) owner invests $5,000 cash; (2) buy a $1,200 printer on credit; (3) earn $800 from a client who pays immediately; (4) pay $300 rent.""",
"answer": """(1) Assets (cash) +$5,000; equity +$5,000. (2) Assets (equipment) +$1,200; liabilities (accounts payable) +$1,200. (3) Assets (cash) +$800; equity (revenue increases retained earnings) +$800. (4) Assets (cash) −$300; equity (rent expense) −$300. Totals: assets $6,700 = liabilities $1,200 + equity $5,500. The equation balances after every step."""},
{"task": """Build an income statement from these annual figures: sales $180,000; cost of goods sold $72,000; rent $18,000; wages $40,000; marketing $9,000; software $3,000; interest $2,000. Calculate gross margin and net margin before taxes.""",
"answer": """Gross profit = $180,000 − $72,000 = $108,000, a 60 percent gross margin. Operating expenses = $18,000 + $40,000 + $9,000 + $3,000 = $70,000. Operating profit = $38,000. After $2,000 interest, profit before tax = $36,000, a 20 percent net margin. A strong answer shows the statement in order and labels each subtotal."""},
{"task": """Your income statement shows $30,000 profit this year, but cash fell by $5,000. Give three possible explanations.""",
"answer": """1) Customers owe more: accounts receivable grew, so earned revenue has not arrived as cash. 2) Inventory increased, using cash that is not yet an expense. 3) You repaid loan principal or bought equipment, which uses cash but is not an expense on the income statement (equipment is depreciated over time). Owner draws, which reduce cash but not profit, are another common reason. The cash flow statement reconciles exactly which one it was."""}
],
"sources": [
["SBA: Manage your finances", SBA + "manage-your-business/manage-your-finances"],
["IRS Publication 583: Starting a business and keeping records", "https://www.irs.gov/publications/p583"],
["IRS: How long should I keep records?", "https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records"],
["SCORE: Free financial templates and mentoring", "https://www.score.org/"]
]
},

"Managing cash flow": {
"deeper": """Profit is an opinion; cash is a fact. A profitable business can still fail if cash arrives after the bills are due. Experts manage cash on a rolling forecast and through the working capital cycle.

The cash conversion cycle (CCC) measures how many days cash is tied up between paying suppliers and collecting from customers:
CCC = days inventory outstanding + days sales outstanding − days payables outstanding.
- Days inventory outstanding = average inventory ÷ cost of goods sold × 365.
- Days sales outstanding = average accounts receivable ÷ revenue × 365.
- Days payables outstanding = average accounts payable ÷ cost of goods sold × 365.
A shorter cycle frees cash. Subscription and prepaid businesses can have a negative cycle, meaning customers fund the business.

The 13-week cash flow forecast. Lenders and turnaround specialists use a week-by-week forecast covering roughly one quarter. List the opening cash balance, expected receipts by source, expected payments by category, and the closing balance for each week. Update it every week, comparing forecast with actual. Its value is seeing a shortfall six or eight weeks ahead, when you still have choices.

Levers that improve cash, from fastest to slowest:
- Collect faster: deposits, upfront or milestone billing, invoices sent the same day the work is done, card or ACH payment options, clear due dates and a written follow-up process for late accounts.
- Pay strategically: use the full payment terms suppliers give (without paying late), negotiate longer terms, and spread large purchases.
- Hold less inventory: order more often in smaller amounts, drop slow-moving items, and use preorders.
- Finance with care: a business line of credit is best arranged before you need it, because banks lend most readily to businesses that do not urgently need money. Avoid using expensive short-term products, such as merchant cash advances, whose effective annual cost can be very high, to cover ongoing losses.

Seasonality. Many businesses earn most of their cash in a few months. Build the forecast by month for a full year, save a reserve during strong months, and line up credit before the slow months.

Reserves. A common guideline is a reserve equal to three to six months of operating expenses. Set aside tax money in a separate account as you earn it, so quarterly estimated taxes never become a cash crisis.

Warning signs: regularly paying bills late, using personal cards to cover payroll, growing receivables, falling cash despite rising sales, and a lack of forecast. Rapid growth itself consumes cash, because you pay for inventory and staff before customers pay you.""",
"practice": [
{"task": """Calculate the cash conversion cycle: annual revenue $600,000; cost of goods sold $360,000; average inventory $60,000; average receivables $75,000; average payables $30,000.""",
"answer": """Days inventory = 60,000 ÷ 360,000 × 365 ≈ 61 days. Days sales outstanding = 75,000 ÷ 600,000 × 365 ≈ 46 days. Days payables = 30,000 ÷ 360,000 × 365 ≈ 30 days. CCC ≈ 61 + 46 − 30 = 77 days. Cash is tied up for about 77 days. Cutting receivables to 30 days, for example with deposits and faster invoicing, would free about 16 days of revenue, roughly $26,000."""},
{"task": """Build a four-week cash forecast: opening cash $8,000; weekly sales receipts of $5,000, $4,000, $6,000 and $3,000; weekly costs of $4,500 plus rent of $3,000 in week 1 and payroll of $2,500 in weeks 2 and 4. When is cash lowest, and what would you do?""",
"answer": """Week 1: 8,000 + 5,000 − 4,500 − 3,000 = 5,500. Week 2: 5,500 + 4,000 − 4,500 − 2,500 = 2,500. Week 3: 2,500 + 6,000 − 4,500 = 4,000. Week 4: 4,000 + 3,000 − 4,500 − 2,500 = 0. Cash reaches zero at the end of week 4. Actions now: collect overdue invoices, ask for deposits on new orders, move a supplier payment within its terms, delay a non-essential purchase, or draw on a line of credit arranged in advance."""},
{"task": """Write a polite three-step collection process for invoices that become overdue.""",
"answer": """Day 1 overdue: a friendly email reminder with the invoice attached and a payment link. Day 10: a phone call to the person who approves payment, asking whether anything is preventing payment and agreeing on a date. Day 30: a formal written notice of the balance, any late fee allowed under your contract, and that new work is paused until the account is current. After that, consider a payment plan, a collection agency or small claims court. A strong answer keeps records of every contact and stays factual; debt collection by third parties is also governed by consumer protection laws."""}
],
"sources": [
["SBA: Manage your finances", SBA + "manage-your-business/manage-your-finances"],
["SBA: Fund your business (loans and lines of credit)", SBA + "plan-your-business/fund-your-business"],
["SCORE: Cash flow resources", "https://www.score.org/"],
["IRS: Estimated taxes", "https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes"]
]
},

"Break-even analysis and financial goals": {
"deeper": """Break-even analysis rests on one idea: contribution margin. Each sale contributes the price minus its variable cost toward paying fixed costs. Once fixed costs are covered, contribution becomes profit.

The formulas:
- Contribution margin per unit = price − variable cost per unit.
- Contribution margin ratio = contribution margin ÷ price.
- Break-even units = fixed costs ÷ contribution margin per unit (the SBA guide gives this formula).
- Break-even sales dollars = fixed costs ÷ contribution margin ratio.
- Units for a profit target = (fixed costs + target profit) ÷ contribution margin per unit.

Classify costs honestly. Fixed costs stay the same within a range of activity (rent, insurance, salaries, software). Variable costs change with each unit (materials, packaging, payment fees, commissions, shipping). Some costs are semi-variable, such as a phone plan with overages; split them into fixed and variable parts. Forgetting payment-processing fees and returns is a common mistake that makes break-even look better than it is.

Margin of safety = (actual or forecast sales − break-even sales) ÷ actual sales. A 30 percent margin of safety means sales can fall 30 percent before you lose money. It is one of the most useful single numbers for judging risk.

Operating leverage. Businesses with high fixed costs and low variable costs (software, gyms) have high operating leverage: profits rise fast once sales pass break-even, and fall fast below it. Businesses with low fixed costs (consultants, resellers) are safer but profit grows more slowly. Choosing to lease instead of buy, or use contractors instead of staff, moves costs from fixed to variable and lowers break-even.

Multi-product break-even. With several products, use a weighted average contribution margin based on the expected sales mix. If the mix shifts toward lower-margin products, the break-even point rises even when total sales stay the same.

Sensitivity analysis. Experts test what happens if price falls 10 percent, variable cost rises 10 percent or fixed costs rise. The variable your break-even is most sensitive to is the one to manage most closely.

Setting financial goals. Turn break-even into SMART goals (specific, measurable, achievable, relevant, time-bound) and work backward to activities: monthly profit target, then units needed, then customers needed, then leads needed at your conversion rate, then weekly outreach. That chain connects a financial goal to what you do on Monday morning.""",
"practice": [
{"task": """A food truck sells meals for $12 with variable costs of $4.50 (ingredients, packaging, card fees). Fixed costs are $9,000 a month. Calculate break-even meals, break-even sales, and meals needed for $4,500 monthly profit.""",
"answer": """Contribution margin = $12 − $4.50 = $7.50; ratio = 62.5 percent. Break-even = 9,000 ÷ 7.50 = 1,200 meals a month (about 46 a day over 26 operating days). Break-even sales = 9,000 ÷ 0.625 = $14,400. For $4,500 profit: (9,000 + 4,500) ÷ 7.50 = 1,800 meals, about 69 a day."""},
{"task": """The same truck forecasts 1,500 meals a month. Calculate the margin of safety. Then calculate break-even if ingredient costs rise $1 per meal.""",
"answer": """Margin of safety = (1,500 − 1,200) ÷ 1,500 = 20 percent. With variable cost at $5.50, contribution margin = $6.50, and break-even = 9,000 ÷ 6.50 ≈ 1,385 meals. The margin of safety drops to about 8 percent. A strong answer recommends a response, such as a small price increase (to $13, restoring a $7.50 margin) or a cheaper menu mix."""},
{"task": """Work backward from a goal of $6,000 monthly profit for a coaching business: fixed costs $2,000, packages sell for $1,000 with $100 variable cost, 1 in 5 consultations becomes a client, and 1 in 10 people contacted books a consultation. How many people must you contact each week?""",
"answer": """Contribution per package = $900. Packages needed = (2,000 + 6,000) ÷ 900 ≈ 8.9, so 9 clients a month. Consultations needed = 9 × 5 = 45. Contacts needed = 45 × 10 = 450 a month, about 104 a week (about 21 a day across five days). This shows whether the goal is realistic and which conversion rate to improve first."""}
],
"sources": [
["SBA: Calculate your startup costs (break-even formula)", SBA + "plan-your-business/calculate-your-startup-costs"],
["SBA: Write your business plan (financial projections)", SBA + "plan-your-business/write-your-business-plan"],
["SCORE: Free templates, including break-even analysis", "https://www.score.org/"],
["SBA: Manage your finances", SBA + "manage-your-business/manage-your-finances"]
]
},

"Brand identity and messaging": {
"deeper": """A brand is what people say about you when you are not in the room. Identity (name, logo, colors) is only the visible part; the brand is built from every experience a customer has.

The brand platform, built in this order:
1. Purpose: why the business exists beyond profit.
2. Positioning: who it is for, what category it competes in and why it is different (from the positioning lesson).
3. Promise: the specific outcome customers can count on every time.
4. Personality: three to five traits, written as "this, not that" pairs, such as "confident, not arrogant" and "plain-spoken, not slangy."
5. Proof: reasons to believe, such as results, reviews, credentials and guarantees.
6. Expression: name, visual identity, voice and messaging.

Messaging architecture. Write one core message (a single sentence promise), then three to four supporting pillars, each backed by proof. A cleaning company: core message "A spotless home every visit, without you lifting a finger." Pillars: "vetted, insured cleaners," "the same team every visit," "a 24-hour re-clean guarantee." Every webpage, social post and sales conversation draws from this one source, which creates consistency.

Visual identity basics. Choose a primary color and one or two accents, one or two typefaces, a simple logo that works in one color and at very small sizes, and rules for photography style. Check color contrast for accessibility: the Web Content Accessibility Guidelines call for a contrast ratio of at least 4.5 to 1 for normal body text. Put the rules in a one-page brand guide so anyone who designs for you stays consistent.

Naming. Strong names are distinctive, easy to say and spell, and available as a domain, social handles and, ideally, a trademark. Descriptive names ("Quality Roofing") are easy to understand but weak legally and hard to stand out with. Suggestive or invented names are stronger. Search the USPTO trademark database and state business records before you commit, and avoid names close to an existing brand in a related field.

Write in the customer's words. The language you collected in interviews is the best source of headlines. Lead with the outcome the customer wants, then explain how. Use the "so what?" test: after every feature, ask "so what?" until you reach a benefit the customer cares about.

Consistency compounds. Repeating the same core message and look across every touchpoint, for years, is what makes a small brand recognizable. Changing slogans every few months resets recognition to zero.""",
"practice": [
{"task": """Write a brand platform for a business you choose: purpose, promise, four personality traits as "this, not that," and three proof points.""",
"answer": """Example, a family-run auto repair shop. Purpose: keep families safely on the road without being taken advantage of. Promise: an honest diagnosis, shown with photos, before any work starts. Personality: honest, not salesy; expert, not condescending; warm, not casual; fast, not rushed. Proof: photo and video inspection reports, ASE-certified technicians, a 2-year/24,000-mile warranty, and over 400 reviews averaging 4.8 stars. A strong answer makes each element specific enough to guide decisions."""},
{"task": """Apply the "so what?" test to three features of a product you know, reaching a benefit each time.""",
"answer": """Example, a scheduling app. "Text reminders" → so what? Fewer missed appointments → so what? About the same revenue with less wasted time, and a calmer front desk. "Online booking at any hour" → so what? Clients book while they think of it → more bookings outside business hours. "Automatic waitlist" → so what? Cancellations are filled → fewer empty slots and more income. The final benefits become headlines."""},
{"task": """Check a business name idea: list five checks you would run before choosing it and where you would run each.""",
"answer": """1) The USPTO trademark search system for identical or confusingly similar marks in related classes. 2) Your secretary of state's business entity database. 3) A domain registrar for the .com or a suitable alternative. 4) Social media platforms for available handles. 5) A general web and app store search for businesses using similar names in your field. Also say the name aloud to several people to test spelling and meaning, and consider an attorney's clearance search before major investment."""}
],
"sources": [
["SBA: Marketing and sales", SBA + "manage-your-business/marketing-sales"],
["USPTO: Trademark basics", "https://www.uspto.gov/trademarks/basics"],
["W3C: Understanding WCAG contrast (minimum)", "https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html"],
["FTC: Advertising and marketing basics", "https://www.ftc.gov/business-guidance/advertising-marketing"]
]
},

"Low-cost marketing channels": {
"deeper": """Peter Thiel and others have observed that most businesses get nearly all their customers from one dominant channel. The expert approach is to test several channels cheaply, measure them honestly, then concentrate on the one or two that work.

A testing method (sometimes called the "bullseye" approach in Traction by Gabriel Weinberg and Justin Mares): brainstorm every possible channel, pick the three most promising, run small, cheap tests of each for a few weeks, measure cost per customer, then focus on the winner while continuing to test.

Channels that cost time more than money:
- Search and local listings. A complete, accurate Google Business Profile (and Bing and Apple equivalents) with categories, hours, photos and steady reviews is one of the highest-return activities for a local business. Consistent name, address and phone across directories helps.
- Search engine optimization. Write genuinely helpful pages that answer the questions customers type, one main topic per page, with descriptive titles. Google's own guidance emphasizes helpful, reliable, people-first content.
- Email. You own the list, unlike social followers. Offer something useful in exchange for a sign-up, send consistently and measure clicks and sales rather than opens.
- Referrals and partnerships. Formal referral programs and partnerships with businesses that serve the same customers (a wedding photographer and a florist) borrow trust.
- Content and social media. Choose one or two platforms where your customers actually spend time, and post consistently in a format that suits the platform.
- Community and events. Workshops, sponsorships and volunteering build relationships in local markets.

The rules you must follow:
- CAN-SPAM Act. Commercial email must not use false or misleading header information or deceptive subject lines, must identify itself as an ad where required, must include a valid physical postal address, must give a clear way to opt out, and must honor opt-outs within 10 business days. Penalties can exceed $50,000 per violating email.
- FTC Endorsement Guides. Influencers and anyone with a material connection to you (payment, free product, a family tie) must clearly disclose it. You cannot write fake reviews or selectively suppress negative ones, and the FTC's 2024 rule on consumer reviews and testimonials allows civil penalties for fake reviews.
- Texting. The Telephone Consumer Protection Act requires prior express written consent for marketing texts sent with automated systems; violations carry steep per-message damages.

Measure what matters. Track for each channel: cost (including your hours at a value), leads, customers, and cost per acquired customer. Use UTM tags on links and a "how did you hear about us?" question at checkout. Compare cost per customer with the customer's lifetime value.""",
"practice": [
{"task": """Choose three channels for a business you pick, and design a four-week test for each, with a budget and a success measure.""",
"answer": """Example, a new pilates studio. Google Business Profile: complete it, add 20 photos, ask the first 15 clients for reviews; success = 10 calls or bookings from the profile in four weeks; cost: time only. Partnership: free class for staff at two nearby physical therapy clinics; success = 5 trial sign-ups; cost $100. Instagram reels: three short videos a week; success = 8 trial sign-ups attributed via a link; cost: time. A strong design makes each test comparable by cost per trial and per paying member."""},
{"task": """Review this email for CAN-SPAM problems: subject "Re: your order" (no order exists), no address in the footer, unsubscribe link "coming soon." """,
"answer": """Three problems: 1) "Re: your order" is a deceptive subject line implying an existing transaction. 2) It lacks a valid physical postal address. 3) It has no working opt-out mechanism; one must work and be honored within 10 business days. Fix: an honest subject such as "Spring sale: 20 percent off classes," the business's mailing address (a registered post office box is acceptable), and a working one-click unsubscribe link."""},
{"task": """Calculate cost per customer: you spent $600 on ads and 10 hours (valued at $30 an hour) on social posts, generating 40 leads and 8 customers. Average customer lifetime value is $400. Is this channel worth continuing?""",
"answer": """Total cost = $600 + (10 × $30) = $900. Cost per lead = $22.50. Cost per customer = $900 ÷ 8 = $112.50. LTV:CAC = 400 ÷ 112.50 ≈ 3.6, which is healthy. Continue, and test improvements to the lead-to-customer rate (currently 20 percent), which is often cheaper than buying more leads."""}
],
"sources": [
["FTC: CAN-SPAM Act, a compliance guide for business", "https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business"],
["FTC: Endorsement guides, what people are asking", "https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking"],
["Google Search Central: Creating helpful, reliable, people-first content", "https://developers.google.com/search/docs/fundamentals/creating-helpful-content"],
["Google Business Profile help", "https://support.google.com/business/"],
["SBA: Marketing and sales", SBA + "manage-your-business/marketing-sales"]
]
},

"Selling and closing deals": {
"deeper": """Expert selling is diagnosis, not persuasion. The seller's job is to find out whether there is a real problem, whether solving it is worth the cost, and whether the buyer can decide, and to walk away politely when the answer is no.

Consultative discovery. Neil Rackham's research on thousands of sales calls, published as SPIN Selling, found that successful sellers in larger sales asked more questions of four kinds:
- Situation: facts about the buyer's current state ("How do you schedule staff now?"). Use sparingly; do your homework first.
- Problem: difficulties and dissatisfactions ("Where does that process break down?").
- Implication: the consequences of the problem ("What happens when a shift goes uncovered? What does that cost you?"). These build urgency.
- Need-payoff: the value of solving it, in the buyer's own words ("If shifts filled automatically, what would that free you to do?").

Qualification. Many sales teams use a checklist such as BANT (budget, authority, need, timeline) to decide where to spend time. For complex business sales, identify the economic buyer (who signs), the champion (who wants you to win) and the decision process and criteria. Disqualifying early is a skill; every hour on a deal that will never close is an hour stolen from one that will.

A simple sales process:
1. Prospect: build a list of people who match your best customers.
2. Connect: a short, relevant first message.
3. Discover: ask, listen and summarize the problem back.
4. Propose: a written proposal that restates the problem in their words, gives options and shows the return on investment.
5. Handle concerns: listen fully, acknowledge, ask a clarifying question ("When you say it's expensive, compared with what?"), then answer with evidence.
6. Ask for the decision and agree on a clear next step with a date.
7. Follow up: most sales take several contacts; persistence with useful information is professional, nagging is not.

Pipeline math. Track deals by stage. If 20 percent of qualified prospects become customers and you need 5 new customers a month, you need 25 qualified prospects a month. Your pipeline value weighted by stage probability forecasts future revenue.

Ethics and law. Do not invent urgency or misstate facts. The FTC's Cooling-Off Rule gives consumers three days to cancel many sales of $25 or more made at their home (or $130 or more at temporary locations such as hotel rooms or fairgrounds), and requires the seller to give a cancellation notice. Long-term trust and referrals are worth more than any single sale.""",
"practice": [
{"task": """Write two questions of each SPIN type for selling a website redesign to a dental office.""",
"answer": """Situation: "How do new patients usually find you?" "Who updates the website now?" Problem: "How often do people call asking things the site should answer?" "How does the site look on a phone?" Implication: "If a new patient is worth about $1,500 a year to the practice, what does losing a few each month to a competitor's easier booking cost?" "How much front-desk time goes to calls the site could handle?" Need-payoff: "If patients could book online at night, how would that change your schedule?" "What would ten more new patients a month mean for the practice?" Good implication questions connect the problem to money or time."""},
{"task": """A prospect says, "It's too expensive." Write a response that follows listen, acknowledge, clarify, answer.""",
"answer": """"I appreciate you telling me directly. Price matters. Can I ask: too expensive compared with what you're doing now, or compared with another quote?" (Listen.) If compared with doing nothing: "You mentioned missing about 15 calls a week. If even two of those become patients, that's about $3,000 a year each against a $4,800 project, so it pays for itself in a few months. Would a payment plan over three months help?" The strong response clarifies the real concern before answering, and answers with the buyer's own numbers."""},
{"task": """You need $20,000 of new revenue a month. The average deal is $2,500, 25 percent of proposals close, and 40 percent of discovery calls lead to a proposal. How many discovery calls do you need each month?""",
"answer": """Deals needed = 20,000 ÷ 2,500 = 8. Proposals needed = 8 ÷ 0.25 = 32. Discovery calls needed = 32 ÷ 0.40 = 80 a month, about 20 a week. If that is unrealistic, raise the deal size, improve the close rate or qualify more strictly so more calls turn into proposals."""}
],
"sources": [
["Neil Rackham, SPIN Selling (Huthwaite International)", "https://www.huthwaiteinternational.com/"],
["FTC: Cooling-Off Rule (buyer's right to cancel)", "https://consumer.ftc.gov/articles/buyers-remorse-ftcs-cooling-rule-may-help"],
["SBA: Marketing and sales", SBA + "manage-your-business/marketing-sales"],
["SCORE: Sales mentoring and resources", "https://www.score.org/"]
]
},

"Customer experience and retention": {
"deeper": """Retention is where small businesses quietly make or lose most of their money. Frederick Reichheld's research, published in Harvard Business Review, found that in the businesses he studied a 5 percent increase in customer retention increased profits by 25 to 95 percent, because loyal customers buy more over time, cost less to serve and refer others. The exact figure varies by industry, but the direction holds broadly.

Map the customer journey. List every stage (discover, consider, buy, receive or onboard, use, get support, renew or repurchase, refer) and every touchpoint in each. For each touchpoint, ask what the customer is trying to do, what they feel, and where friction appears. Fixing the worst moment usually matters more than polishing many good ones.

Moments that matter most:
- Onboarding. The first experience after purchase shapes everything. Define the customer's first success (the "aha moment") and guide them to it quickly with a welcome message, a checklist and a check-in.
- The peak-end rule. Research by Daniel Kahneman and colleagues shows that people judge an experience largely by its most intense moment and its end. Design a memorable high point and a strong finish, such as a handwritten note or a follow-up call.
- Service recovery. When something goes wrong, a fast, generous fix often leaves the customer more loyal than if nothing had gone wrong. Give front-line staff authority to solve common problems on the spot.

Measure loyalty:
- Retention rate = (customers at end of period − new customers in period) ÷ customers at start of period.
- Churn rate = 1 − retention rate, for subscriptions.
- Repeat purchase rate = customers who bought more than once ÷ all customers.
- Net Promoter Score asks how likely customers are to recommend you on a 0 to 10 scale: the percentage of promoters (9 to 10) minus the percentage of detractors (0 to 6). Its real value is the follow-up question, "What is the main reason for your score?" and acting on the answers.
- Customer Satisfaction (CSAT) after specific interactions, and Customer Effort Score ("How easy was it to get your issue resolved?").

Close the loop. Read every complaint and low score, contact the customer, fix the root cause and tell them what changed. Track the top reasons customers leave, with an exit survey or a short call, and address the biggest one each quarter.

Loyalty programs work best when they reward the behavior you want (frequency, referrals) and feel attainable. Many firms find a simple "visit 9, get the 10th free" card or a members-only benefit outperforms complex point systems.""",
"practice": [
{"task": """Calculate retention and churn: you started the quarter with 200 subscribers, gained 50 and ended with 220.""",
"answer": """Retention = (220 − 50) ÷ 200 = 170 ÷ 200 = 85 percent. Churn = 15 percent for the quarter, so 30 subscribers left. If churn stayed at 15 percent a quarter, the average customer would stay about 1 ÷ 0.15 ≈ 6.7 quarters (about 20 months). Reducing quarterly churn to 10 percent would extend that to 10 quarters, a 50 percent increase in lifetime value."""},
{"task": """Calculate NPS from 100 survey responses: 52 scored 9 or 10, 30 scored 7 or 8, and 18 scored 0 to 6. What would you do with the results?""",
"answer": """NPS = 52 percent promoters − 18 percent detractors = +34. Passives (30 percent) do not count in the score. Actions: read every detractor's reason and contact them personally; group reasons into themes and fix the most common; ask promoters for reviews and referrals; and ask passives what would make the experience a 10."""},
{"task": """Map five touchpoints in the customer journey for a hair salon and name one improvement at the weakest point.""",
"answer": """Touchpoints: finding the salon online, booking, arrival and wait, the service, checkout and rebooking. A common weak point is the wait at arrival. Improvement: text reminders the day before with a "running late?" link, a guaranteed start time, and a beverage on arrival. For the peak-end rule, end with a styling tip card and an easy rebooking offer at checkout."""}
],
"sources": [
["Harvard Business Review: The Value of Keeping the Right Customers (Gallo, 2014)", "https://hbr.org/2014/10/the-value-of-keeping-the-right-customers"],
["Bain & Company: Net Promoter System", "https://www.netpromotersystem.com/about/"],
["SBA: Marketing and sales", SBA + "manage-your-business/marketing-sales"],
["Harvard Business Review: Stop Trying to Delight Your Customers (Dixon, Freeman, Toman, 2010)", "https://hbr.org/2010/07/stop-trying-to-delight-your-customers"]
]
},

"Operations, systems and tools": {
"deeper": """Michael Gerber's The E-Myth Revisited argues that most small businesses are founded by technicians who know how to do the work but get trapped doing all of it. His remedy is to work on the business, not only in it: design it as a system that produces consistent results whoever is doing the work.

Document processes as standard operating procedures (SOPs). A useful SOP has a title, the trigger that starts it, the result it produces, the owner, step-by-step instructions with screenshots or photos, quality checks and the tools used. Start with the tasks you repeat most and the ones that hurt most when done wrong. Write them while you do the task, then have someone else follow the document and fix wherever they get stuck.

Checklists. Atul Gawande's The Checklist Manifesto describes how simple checklists reduced complications and deaths in a World Health Organization surgical study across eight hospitals. Checklists work in small businesses for the same reason: they catch the steps experts skip when busy. Keep them short and focused on the critical, easily missed items.

Flow and bottlenecks. Eliyahu Goldratt's theory of constraints says every system has one constraint that limits output. Improving anything else does not increase output. Find the step where work piles up, keep it busy, remove work from it and only then expand it. For a one-person business, the constraint is usually the owner's time, so systems should remove low-value work from the owner.

Lean thinking, adapted from the Toyota Production System, targets waste: waiting, rework, extra steps, excess inventory, unnecessary motion and overproduction. Map one process, mark each step as value-adding or not, and remove or shorten the rest.

Choosing tools. Before buying software, define the process on paper. Then choose tools that integrate (or connect through automation services), export your data, fit your budget at your expected size and are secure. A common small business stack: accounting, payments, scheduling or booking, a customer relationship manager, email marketing, file storage, password management and a project tracker. Many have free tiers that are adequate at the start.

Security basics are part of operations. CISA and the FTC recommend multi-factor authentication on every account, a password manager, automatic updates, regular backups kept separately, least-privilege access, and training staff to spot phishing. A two-person rule for payment changes (verified by phone, using a known number) stops most business email compromise fraud.""",
"practice": [
{"task": """Write an SOP for a task you repeat in your work or home life, using the elements in this lesson.""",
"answer": """Example: "New client onboarding. Trigger: signed contract received. Result: client set up and first session booked within 2 business days. Owner: office manager. Steps: 1) Create a client record in the CRM using the template. 2) Send the welcome email template with the intake form link. 3) Create a shared folder named Client - Last name. 4) When the intake form arrives, book the kickoff call and send a calendar invite. 5) Add the first invoice in the accounting software. Quality check: client record complete, kickoff booked, invoice sent. Tools: CRM, email, file storage, accounting." A strong SOP could be followed by someone new without asking questions."""},
{"task": """A bakery's orders pile up at decorating while baking and packaging wait. Using the theory of constraints, suggest four actions.""",
"answer": """Decorating is the constraint. 1) Keep the decorator constantly supplied, with cakes baked and cooled ahead of time. 2) Move non-decorating tasks (boxing, labeling, cleanup) away from the decorator. 3) Standardize popular designs and pre-make components such as flowers during quiet periods. 4) Only then add capacity: train a second decorator or add a part-time shift. Also manage demand by setting lead times for custom designs."""},
{"task": """List eight security controls you would put in place in a five-person business, in priority order.""",
"answer": """1) Multi-factor authentication on email, banking and all key accounts. 2) A password manager with unique passwords. 3) Automatic updates on all devices and software. 4) Automatic backups, with one copy offline or separate and regularly test-restored. 5) Verification by phone, using a known number, for any change to payment details. 6) Phishing awareness training. 7) Least-privilege access and prompt removal of departed staff. 8) Device encryption and screen locks. A strong answer puts multi-factor authentication and backups first because they stop the most common serious losses."""}
],
"sources": [
["The E-Myth (Michael Gerber)", "https://www.emyth.com/"],
["CISA: Cyber essentials for small businesses", "https://www.cisa.gov/cyber-essentials"],
["FTC: Cybersecurity for small business", "https://www.ftc.gov/business-guidance/small-businesses/cybersecurity"],
["Lean Enterprise Institute: What is lean?", "https://www.lean.org/explore-lean/what-is-lean/"]
]
},

"Measuring performance with KPIs": {
"deeper": """A key performance indicator (KPI) is a number that tells you whether you are moving toward a goal and that you will act on. If a number would not change any decision, it is a report, not a KPI.

Leading and lagging indicators. Lagging indicators report results after the fact: revenue, profit, churn. Leading indicators predict them and can be influenced now: sales calls made, proposals sent, trial sign-ups, on-time delivery rate. A good dashboard pairs each lagging goal with one or two leading drivers. If revenue is the goal, the driver might be qualified leads per week times close rate.

Choose a small set. Most small businesses need five to eight KPIs across:
- Financial: revenue, gross margin, net cash flow, months of cash runway.
- Customer: new customers, retention or churn, Net Promoter Score, average order value.
- Sales and marketing: leads, conversion rate, cost per customer.
- Operations: on-time delivery, error or rework rate, capacity used.
- People: hours worked per owner, employee turnover.
Some teams choose a "north star metric" that best captures the value customers receive, such as weekly active users for an app or nights booked for a rental marketplace.

Define each KPI precisely. Write the formula, data source, owner, frequency, target and threshold for action. "Retention" means nothing until you specify which customers, over what period and calculated how. Inconsistent definitions cause more bad decisions than bad data.

Goodhart's law. When a measure becomes a target, it tends to stop being a good measure. If support staff are rewarded for short call times, they may rush customers off the phone. Balance each KPI with a quality counterpart: speed with satisfaction, volume with error rate, sales with refunds.

OKRs. Many organizations set objectives and key results each quarter: an inspiring qualitative objective with three to five measurable key results. "Make our studio the neighborhood's favorite" with key results such as "raise NPS from 32 to 45," "increase member retention from 80 to 88 percent" and "get 60 new Google reviews."

Reading trends. Look at a number against its own history, a target and, where possible, a benchmark. Seasonality makes month-to-month comparisons misleading, so compare with the same month last year or use a rolling 12-month total. Investigate any large change before reacting, because data errors are common.

Review rhythm: a weekly 30-minute review of leading indicators, a monthly review of financials, and a quarterly review of strategy and OKRs.""",
"practice": [
{"task": """Choose six KPIs for a business you pick. For each, give the formula, frequency, target and whether it is leading or lagging.""",
"answer": """Example, an online plant shop. Revenue (sum of orders, weekly, $8,000 a week, lagging). Gross margin ((revenue − cost of goods) ÷ revenue, monthly, 55 percent, lagging). Conversion rate (orders ÷ site sessions, weekly, 2.5 percent, leading). Average order value (revenue ÷ orders, weekly, $48, leading). Repeat purchase rate within 90 days (repeat customers ÷ all customers, monthly, 25 percent, lagging). Plants arriving damaged (damaged orders ÷ total orders, weekly, under 1 percent, leading for reviews and retention). Strong answers include a quality counterweight."""},
{"task": """A call center rewards staff for calls handled per hour. Explain the Goodhart's law risk and design a balanced pair of KPIs.""",
"answer": """Staff may rush or transfer customers to keep numbers up, so problems go unsolved and callers ring back. Balance it with first-contact resolution rate (issues solved on the first call ÷ total issues) and customer satisfaction after the call. Rewarding a combination, or setting a minimum on resolution and satisfaction before speed counts, keeps the measure honest."""},
{"task": """Write one quarterly objective with three key results for a business or club you are part of.""",
"answer": """Objective: "Make our Saturday market the best morning out in town." Key results: 1) Increase average Saturday attendance from 900 to 1,200. 2) Raise vendor retention from 70 to 85 percent for the next season. 3) Get the market's Google rating from 4.3 to 4.6 with at least 50 new reviews. Each key result is a measurable outcome, not a task such as "post more on social media." """}
],
"sources": [
["SBA: Manage your business", "https://www.sba.gov/business-guide/manage-your-business"],
["What Matters: OKR resources (John Doerr)", "https://www.whatmatters.com/"],
["Harvard Business Review: The Balanced Scorecard, Measures That Drive Performance (Kaplan and Norton)", "https://hbr.org/1992/01/the-balanced-scorecard-measures-that-drive-performance-2"],
["SCORE: Business planning and metrics templates", "https://www.score.org/"]
]
},

"Hiring and leading a team": {
"deeper": """Your first hires shape the culture more than any value statement. Experts treat hiring as a structured process, not a conversation about whether they like someone.

Employee or contractor. The Department of Labor's 2024 rule under the Fair Labor Standards Act uses an "economic reality" test that weighs six factors as a whole: opportunity for profit or loss from managerial skill, investments by the worker and the business, permanence of the relationship, the nature and degree of control, whether the work is integral to the business, and the worker's skill and initiative. In 2025 the Department announced it would no longer apply that rule in its own enforcement and would use earlier guidance while it reconsiders the rule, so check the current position. The IRS uses its own common-law test (behavioral control, financial control and the relationship of the parties), and many states use a stricter "ABC test." Misclassification can lead to back wages, back taxes and penalties, so when in doubt, get advice.

Before the first employee, the SBA's checklist includes: get an EIN, set up federal and state tax withholding (Form W-4), verify work eligibility with Form I-9 (section 2 must generally be completed within three business days of the start date), report new hires to your state, register for state unemployment insurance, get workers' compensation insurance, set up payroll, and display required labor law posters. Federal law sets a minimum wage of $7.25 an hour and overtime at 1.5 times regular pay for non-exempt employees over 40 hours in a workweek; many states and cities set higher minimums.

Structured hiring. Google's research on its own hiring, and decades of academic studies, find that structured interviews predict job performance better than unstructured chats. Steps:
1. Write a scorecard: the job's mission, three to five measurable outcomes for the first year, and the competencies needed.
2. Ask every candidate the same questions, including behavioral ones ("Tell me about a time when...").
3. Use a work sample or paid trial task that mirrors the real job.
4. Score each answer against the scorecard independently before discussing.
5. Check references with specific questions.
Avoid questions about protected characteristics such as age, religion, disability, pregnancy or national origin; the EEOC enforces federal anti-discrimination laws for employers that meet its employee-count thresholds, and state laws often cover smaller employers.

Leading a small team. Clear expectations, regular one-on-one meetings, timely specific feedback and recognition do more than perks. Amy Edmondson's research on psychological safety, the shared belief that it is safe to speak up and admit mistakes, found that it is a feature of high-learning teams. Delegate outcomes, not just tasks, using a written definition of "done." Onboard deliberately: a first-week plan, a buddy and 30-60-90-day goals.""",
"practice": [
{"task": """Write a hiring scorecard for a first part-time hire of your choice: mission, three outcomes for the first year, and four competencies.""",
"answer": """Example, a part-time customer success assistant for an online store. Mission: make every customer feel looked after so they buy again. Outcomes: answer 95 percent of messages within 4 business hours; keep CSAT at or above 4.6 out of 5; document 20 help articles that reduce repeat questions by 25 percent. Competencies: clear, warm writing; organization; problem-solving within policy; comfort with the help desk software. A strong scorecard has measurable outcomes the candidate can be judged against."""},
{"task": """Decide whether each worker is more likely an employee or a contractor, and explain: (a) a web developer who sets her own hours, has 12 clients and uses her own equipment; (b) a person who works 9 to 5 at your shop, uses your register, and follows your scripts.""",
"answer": """(a) More likely an independent contractor: she controls how and when she works, invests in her own tools, serves many clients and can profit from her own business skill. (b) Almost certainly an employee: you control the hours and methods, provide the tools, the work is integral to your business and the relationship is ongoing. Classification depends on the full facts and the test that applies (DOL, IRS or state), so document the relationship and get advice for borderline cases."""},
{"task": """Write three structured behavioral interview questions for a team lead role, with what a strong answer includes.""",
"answer": """1) "Tell me about a time a team member was not meeting expectations. What did you do, and what happened?" Strong: specific situation, a private conversation early, clear expectations, support offered, documented follow-up and an outcome. 2) "Describe a decision you made that the team disagreed with." Strong: listened, explained the reasoning, stayed open to evidence. 3) "Tell me about a mistake you made at work." Strong: owns it, fixes it, explains the change made to prevent a repeat. Score each answer against the same rubric for every candidate."""}
],
"sources": [
["SBA: Hire and manage employees", SBA + "manage-your-business/hire-manage-employees"],
["U.S. Department of Labor: Fair Labor Standards Act and employee classification", "https://www.dol.gov/agencies/whd/flsa/misclassification"],
["IRS: Independent contractor (self-employed) or employee?", "https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee"],
["USCIS: I-9, Employment Eligibility Verification", "https://www.uscis.gov/i-9"],
["U.S. EEOC: Small business resource center", "https://www.eeoc.gov/employers/small-business"]
]
},

"Growth strategy and your business plan": {
"deeper": """Igor Ansoff's growth matrix organizes the options by product and market, from lowest to highest risk:
- Market penetration: sell more of existing products to existing markets (raise frequency, win competitors' customers, increase prices). Lowest risk.
- Product development: new products for existing customers, who already trust you.
- Market development: existing products to new markets, such as a new city, segment or channel.
- Diversification: new products for new markets. Highest risk, because you lack knowledge of both.
Most small businesses should exhaust penetration and adjacent moves before diversifying.

Growth levers. Revenue = customers × transactions per customer × average transaction value. Small improvements multiply: a 10 percent improvement in each of the three increases revenue by about 33 percent. Each lever has its own tactics: referrals and new channels for customers; subscriptions and reminders for frequency; bundles, upgrades and pricing for value.

Scale versus growth. Growth adds revenue by adding resources in proportion. Scaling adds revenue faster than costs, through systems, technology, pricing power and leverage. Before scaling, confirm that unit economics are positive and that processes are documented; growing a business that loses money on each customer only loses money faster.

Options for expanding: hiring, new locations, licensing, franchising (heavily regulated; the FTC Franchise Rule requires a Franchise Disclosure Document), wholesale, e-commerce, strategic partnerships and acquisitions of smaller competitors. Each has a different capital and control trade-off.

The business plan. The SBA describes two formats. A traditional plan is detailed and is often required by lenders and investors: executive summary, company description, market analysis, organization and management, products or services, marketing and sales, funding request and financial projections. A lean startup plan fits on a page, often a Business Model Canvas, and is updated as you learn. Experts keep a lean plan for steering the business and produce a traditional plan when someone else's money is involved.

Projections that lenders trust are built bottom-up from drivers (leads, conversion, price, capacity), tie together across income statement, balance sheet and cash flow, include a monthly view for the first year, state every assumption, and show a downside case. Round, hockey-stick numbers without drivers are a red flag.

Use free expert help. SCORE offers free mentoring by experienced business people; Small Business Development Centers (SBDCs) provide free advising, often hosted by universities; Women's Business Centers and Veterans Business Outreach Centers serve specific communities. Libraries offer free business databases. A mentor who reviews your plan before a lender does is one of the best free investments available.""",
"practice": [
{"task": """Place four growth ideas for a local bakery in the Ansoff matrix and rank them by risk: (a) a weekly bread subscription for current customers; (b) wholesale to cafes in a neighboring town; (c) catering for corporate events; (d) opening a cooking-supply store.""",
"answer": """(a) A subscription is market penetration (existing products, existing customers), lowest risk. (b) Wholesale to new cafes is market development. (c) Corporate catering is mostly product development (new offerings to a related market), possibly diversification if corporate clients are entirely new. (d) A cooking-supply store is diversification, highest risk. A reasoned plan starts with (a), then tests (b) with two or three cafes before committing."""},
{"task": """Revenue is $200,000 from 1,000 customers making 4 purchases a year at $50. Calculate revenue if each lever improves by 10 percent, and name a tactic for each lever.""",
"answer": """1,100 customers × 4.4 purchases × $55 = $266,200, a 33 percent increase. Customers: a referral reward ("give $10, get $10"). Frequency: a monthly reminder email with a seasonal item. Value: a bundle or upgrade at checkout. This shows why small improvements across all three levers often beat one big push on new customers alone."""},
{"task": """Outline the sections of a traditional business plan for a lender and write the one-paragraph executive summary for your idea.""",
"answer": """Sections: executive summary; company description; market analysis; organization and management; products or services; marketing and sales; funding request; financial projections; appendix. A strong executive summary states, in about 150 words: what the business does and for whom, the problem and evidence of demand (for example, preorders or pilot results), the business model and competitive advantage, the team's relevant experience, the amount requested and its use, and the key financial outcomes such as projected revenue, break-even month and how the loan will be repaid."""}
],
"sources": [
["SBA: Write your business plan", SBA + "plan-your-business/write-your-business-plan"],
["SCORE: Free business mentoring", "https://www.score.org/"],
["SBA: Small Business Development Centers", "https://www.sba.gov/local-assistance/resource-partners/small-business-development-centers-sbdc"],
["FTC: Franchise Rule compliance guide", "https://www.ftc.gov/business-guidance/resources/franchise-rule-compliance-guide"],
["Ansoff matrix overview, from Ansoff, Strategies for Diversification (Harvard Business Review, 1957)", "https://en.wikipedia.org/wiki/Ansoff_matrix"]
]
},

}
