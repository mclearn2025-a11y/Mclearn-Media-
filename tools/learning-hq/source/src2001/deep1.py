"""Expert depth for Entrepreneurship units 1-3: a Go deeper section, practice exercises
with model answers, and sources for each lesson. Keys must match lesson titles exactly.
Edit freely; merge.py checks every key, exercise and link when you rebuild."""

SBA = "https://www.sba.gov/business-guide/"

DEEP = {

"The entrepreneurial mindset and kinds of businesses": {
"deeper": """Two schools of thought explain how founders actually act, and an expert uses both.

Causal reasoning starts with a goal and works backward: pick a market, research it, write a plan, raise the money, execute. It works well when the future is predictable, as with a franchise in a proven location. Effectual reasoning, documented by Saras Sarasvathy in her studies of expert entrepreneurs, starts from what you already have: who you are, what you know and whom you know. You then ask what you could build with those means, cap the downside at an affordable loss and let committed partners shape the goal. Expert founders lean effectual when uncertainty is high and switch to causal planning once the market is known.

Read the survival data correctly. The SBA Office of Advocacy's 2026 summary of Bureau of Labor Statistics data reports that, on average from 1994 to 2022, about 68 percent of new employer establishments survived two years, 49 percent five years and 34 percent ten years. Two things follow. First, failure is common, so the goal is to fail small and early, not never. Second, survival improves with age: about 70 percent of businesses that reach year five also reach year ten. The early years are when experiments, cost control and cash discipline matter most. Note that "closing" is not always failure; some owners sell, retire or close a profitable business for personal reasons.

Choose your business model on purpose. Every model trades off along four dials:
- Capital needed to start (low for services, high for storefronts and inventory).
- Scalability, or how revenue grows relative to your hours (low for services, high for digital products).
- Time to first dollar (fast for services, slow for software and physical products).
- Defensibility, or how hard you are to copy (relationships, brand, location, licenses, data).

A common expert sequence is to start with a service that earns cash quickly and teaches you the customer's problem, then build a product that packages what you learned. The photographer who notices every client asks the same editing questions, and later sells an editing course, followed this path.

Finally, separate identity from idea. Founders who treat an idea as a hypothesis can drop it cheaply when evidence turns against it. Founders who treat it as part of who they are tend to keep spending after the evidence says stop. That sunk cost trap is the most expensive mindset error in small business.""",
"practice": [
{"task": """Score three of your business ideas from 1 (low) to 5 (high) on capital needed, scalability, time to first dollar and defensibility. Which idea would you test first, and why?""",
"answer": """A strong answer shows a clear trade-off, not a perfect idea. For example, weekend mobile car detailing: capital 2, scalability 2, time to first dollar 5, defensibility 2. An online detailing course: capital 1, scalability 5, time to first dollar 1, defensibility 2. A reasoned choice is to start detailing to earn cash and learn customers' real questions, then turn those lessons into the course. The key skill is naming why the first test is cheap and fast."""},
{"task": """Write your affordable loss: the most money, hours per week and months you will invest before you either see evidence to continue or stop. Then name one signal that would make you stop early.""",
"answer": """A good affordable loss is specific and written before you start, such as "$1,500, 10 hours a week, 4 months." A good stop signal is observable, such as "fewer than 5 paying customers after 60 days of active outreach." Vague limits like "until it works" fail because they invite the sunk cost trap."""},
{"task": """Using the survival figures in this lesson, explain to a friend why "half of businesses fail" is both true and misleading.""",
"answer": """It is roughly true that about half of new employer establishments are gone by year five. It is misleading because closure is not always failure (some owners sell or retire), survival odds improve sharply with age, and the statistic averages careless and careful founders together. Testing cheaply, controlling costs and managing cash move your own odds."""}
],
"sources": [
["SBA Office of Advocacy, Frequently Asked Questions About Small Business (Feb 2026)", "https://advocacy.sba.gov/wp-content/uploads/2026/02/FINAL_FAQsAboutSmallBusiness_2026_012826.pdf"],
["U.S. Bureau of Labor Statistics, Business Employment Dynamics", "https://www.bls.gov/bdm/"],
["Society for Effectual Action (Saras Sarasvathy's research on effectuation)", "https://www.effectuation.org/"],
["SBA Business Guide: Plan your business", "https://www.sba.gov/business-guide/plan-your-business"]
]
},

"Finding problems worth solving": {
"deeper": """Experts judge a problem on four tests before they judge any solution.

1. Frequency. How often does the problem happen? A daily annoyance creates more willingness to pay than a yearly one.
2. Intensity. How much does it hurt in money, time, risk or emotion? A problem that costs a business $500 a month is easier to sell against than one that costs $5.
3. Willingness to pay. Is the person feeling the pain also the person who controls a budget? In a company, the user and the buyer are often different people.
4. Current workaround. What do people do today? A messy spreadsheet, a hired helper or a patched-together set of apps is good news: it proves the pain is real and that people already spend effort on it. "Nothing, it's fine" is a warning sign.

Jobs to be done. Clayton Christensen's jobs-to-be-done theory says customers "hire" a product to make progress in a particular circumstance. The job has functional, emotional and social sides. A parent who buys a tutoring package is hiring for better grades (functional), less evening conflict over homework (emotional) and looking like an engaged parent (social). Write the job as: "When [situation], I want to [motivation], so I can [expected outcome]." Products that serve the whole job beat products that only serve the feature list.

Where good problems hide:
- Your own work history. Experts see broken processes outsiders miss.
- Complaints and one-star reviews of existing products, which list unmet needs in customers' own words.
- Changes: a new law, technology, demographic shift or price change creates new problems before competitors notice.
- "Unsexy" industries such as cleaning, logistics, compliance and trades, where competition from venture-funded startups is lighter.

Estimate market size bottom-up, not top-down. Top-down ("the pet market is $150 billion, if we get 1 percent...") tells you nothing about whether anyone will buy from you. Bottom-up counts real buyers: the number of reachable customers times how many might buy times what they would pay per year. For a mobile dog groomer: 9,000 dog-owning households within a 20-minute drive, perhaps 5 percent who use mobile grooming, times $80 every six weeks (about $690 a year) gives roughly 450 customers and $310,000 of local demand. That number is small enough to be believable and large enough to support one or two vans.""",
"practice": [
{"task": """Pick a problem you have noticed. Score it 1 to 5 on frequency, intensity, willingness to pay and evidence of a current workaround. Add the scores and explain whether it is worth testing.""",
"answer": """A score of about 14 or higher out of 20, with no 1s, usually justifies a cheap test. For example, "small landlords tracking repair requests by text message" might score frequency 4, intensity 3, willingness to pay 3, workaround 5 (they use texts and spreadsheets) for 15. A low willingness-to-pay score is the most common reason to drop an idea, because an intense problem with no budget still produces no revenue."""},
{"task": """Write a job statement in the form "When..., I want to..., so I can..." for a customer of a business you know well. Then list the functional, emotional and social parts of the job.""",
"answer": """Example for a meal-kit customer: "When I get home tired on a weeknight, I want to cook a real dinner in 30 minutes without planning, so I can feed my family well without stress." Functional: a fast, complete meal. Emotional: relief from decision fatigue and guilt. Social: being seen as a parent who cooks real food. A strong answer names a specific situation, because the circumstance is what defines the job."""},
{"task": """Do a bottom-up market estimate for a local service of your choice. Show each number and where you would check it.""",
"answer": """A good estimate multiplies reachable customers by the share likely to buy by annual spend, and names a source for each: Census Business Builder or the Census QuickFacts page for households or businesses, a trade association for usage rates, and competitor price lists for spending. The answer matters less than the habit: every number should be checkable, and the final figure should be compared with the revenue you need to survive."""}
],
"sources": [
["Christensen Institute: Jobs to Be Done theory", "https://www.christenseninstitute.org/theory/jobs-to-be-done/"],
["SBA: Market research and competitive analysis", SBA + "plan-your-business/market-research-competitive-analysis"],
["U.S. Census Bureau: Census Business Builder", "https://www.census.gov/data/data-tools/cbb.html"],
["Harvard Business Review: Know Your Customers' Jobs to Be Done (Christensen et al., 2016)", "https://hbr.org/2016/09/know-your-customers-jobs-to-be-done"]
]
},

"Customer discovery interviews": {
"deeper": """Most failed interviews fail for one reason: the founder asks people to predict the future or judge an idea, and people are polite. Rob Fitzpatrick's The Mom Test gives three rules that fix this:
1. Talk about their life, not your idea.
2. Ask about specifics in the past, not generics or opinions about the future.
3. Talk less and listen more.

Compare the questions:
- Bad: "Would you use an app that reminds you to water plants?" (Everyone says yes.)
- Good: "When did a plant last die on you? What happened? What did you try?"
- Bad: "How much would you pay for this?"
- Good: "What do you spend on this problem now? Walk me through the last time you bought something to fix it."

Steve Blank, who created the customer development method, makes a related point: there are no facts inside your building, so get out and test your guesses with real customers. Treat every belief about your customer as a hypothesis to confirm or reject.

Running the interview. Aim for 20 to 40 minutes. Open with their role and context, ask them to tell the story of the last time the problem happened, then dig with "why?" and "what did you do next?" Ask what they have already tried and what it cost. Close with two questions: "Who else should I talk to?" and, if it fits, a request for commitment.

Commitment is the real signal. Compliments ("great idea!") are worthless data. Useful signals cost the person something: time (a second meeting, a trial), reputation (an introduction to their boss or a friend) or money (a preorder or deposit). If an interview ends with no commitment and no next step, treat it as a polite no.

How many interviews? Patterns often appear after 10 to 15 interviews within one narrow segment. If you hear completely different stories, your segment is too broad; narrow it (from "small businesses" to "two-chair hair salons") and restart.

Record and synthesize. Take notes in the customer's exact words, because their language becomes your marketing copy later. After each batch, tag recurring problems, workarounds and spending, then update your hypotheses in writing. Bias is the enemy: have a partner review your notes, and count how often a pain appears rather than remembering the most vivid story.""",
"practice": [
{"task": """Rewrite these questions so they pass the Mom Test: (a) "Would you buy a healthier vending machine snack?" (b) "Do you think busy parents need a meal planner?" (c) "How much would you pay for faster invoicing?" """,
"answer": """(a) "What did you last buy from a vending machine, and why that item? When did you last skip one, and what did you eat instead?" (b) "Tell me about last week's dinners. How did you decide what to cook? What happened on the hardest night?" (c) "How do you send invoices now? How long does it take each month? What have you paid for tools or help with it?" Each version asks about past behavior and real spending instead of opinions about the future."""},
{"task": """Write a five-question interview guide for your own idea, plus the commitment you will ask for at the end.""",
"answer": """A strong guide moves from context to story to workaround to cost to referral. For example: 1) "Tell me about your role and a typical week." 2) "When did [problem] last happen? Walk me through it." 3) "What did you do about it?" 4) "What has that cost you in time or money?" 5) "Who else deals with this that I should talk to?" Commitment: "We're running a small pilot next month. Can I put you down for a 30-minute trial?" Good guides never mention the solution until the end, if at all."""},
{"task": """You interviewed 12 people. Eight described the problem, two had paid for a workaround and none agreed to a pilot. What do you conclude and do next?""",
"answer": """The problem exists but is probably not painful enough, or you are talking to people without a budget. Only 2 of 12 paid for a workaround and nobody committed, so willingness to pay is unproven. Next steps: focus on the two who paid and find more people like them, check whether the buyer is someone other than the person you interviewed, and test a stronger commitment such as a paid pilot with that narrower segment."""}
],
"sources": [
["Rob Fitzpatrick, The Mom Test (official site)", "https://www.momtestbook.com/"],
["Steve Blank: Customer development and the lean startup", "https://steveblank.com/"],
["SBA: Market research and competitive analysis", SBA + "plan-your-business/market-research-competitive-analysis"],
["Harvard Business Review: Why the Lean Start-Up Changes Everything (Blank, 2013)", "https://hbr.org/2013/05/why-the-lean-start-up-changes-everything"]
]
},

"Testing with a minimum viable offer": {
"deeper": """Eric Ries defines a minimum viable product as the version of a new product that lets a team collect the most validated learning about customers with the least effort. The key word is learning. An MVP is an experiment, not a cheap first version you hope will succeed.

Design each test like a scientist:
1. Write the riskiest assumption. Usually it is "enough of the right people will pay enough," not "we can build it."
2. State a falsifiable hypothesis with a number and a deadline: "At least 10 of 200 salon owners we contact will pay a $50 deposit within 3 weeks."
3. Choose the cheapest test that could prove it wrong.
4. Decide in advance what result means continue, change or stop.

Common MVP types, from cheapest to most expensive:
- Landing page or "smoke test": a page describing the offer with a signup or preorder button. Measures interest, not real buying, unless money changes hands.
- Preorder or deposit: the strongest early signal, because it costs the customer money.
- Concierge MVP: you deliver the service by hand to a few customers. A meal-planning app starts as you texting weekly plans to 10 families.
- Wizard of Oz: the customer sees an automated product, but a person does the work behind the scenes.
- Single-feature product: builds only the one feature that addresses the core job.

Ries's build, measure, learn loop and his idea of a pivot follow from this. After each test you either persevere, pivot (change one major element such as the customer segment, channel or pricing) or stop.

Metrics that matter versus vanity metrics. Page views, followers and signups that cost nothing are vanity metrics: they go up and to the right without telling you whether the business works. Actionable metrics tie to a decision: conversion rate from visit to paid order, repeat-purchase rate, cost to acquire one paying customer. Ries suggests looking at cohorts (groups of customers who started in the same week) so that you can see whether changes actually improve behavior.

Rules of honest testing. Advertise only what you can deliver; if a test takes deposits, refund promptly when you cannot fulfill. The Federal Trade Commission requires that advertising be truthful and not misleading, and its mail, internet or telephone order rule requires sellers to ship within the stated time (or within 30 days if no time is stated) or offer customers the option to cancel for a refund. Testing demand is legal; taking money for something you never intend to make is not.""",
"practice": [
{"task": """Write a falsifiable hypothesis for your idea's riskiest assumption, including the number, the deadline and what you will do if it fails.""",
"answer": """Example: "Of 150 dog owners we reach through two local Facebook groups and the vet's front desk, at least 12 will book and prepay a $60 first mobile grooming within 21 days. If fewer than 6 book, we stop or change the segment. If 6 to 11 book, we test a lower introductory price." A good hypothesis can clearly fail, sets a decision in advance and measures paying behavior, not opinions."""},
{"task": """Design a concierge MVP for an app idea of your choice. Describe what you will do by hand, for how many customers, and what you will learn.""",
"answer": """Example: for a homework-planning app for middle schoolers, take 8 families, collect each week's assignments by photo, and text each student a daily plan for four weeks, charging $20 a month. You learn whether families pay, which features matter (reminders, parent summaries), how long planning takes and where students drop off, all before writing code. A strong answer keeps the group small enough to serve personally."""},
{"task": """Your landing page had 2,000 visits, 300 email signups and 9 preorders at $40. Which numbers are vanity metrics, and what is your conversion rate to paid?""",
"answer": """Visits and free signups are mostly vanity metrics because they cost the visitor nothing. The decision metric is paid conversion: 9 ÷ 2,000 = 0.45 percent of visits, or 9 ÷ 300 = 3 percent of signups. Whether that is enough depends on the cost of getting each visit; if a visit costs $0.50 in ads, each preorder cost about $111 in ad spend against $40 of revenue, so the offer or the channel needs work."""}
],
"sources": [
["Eric Ries, The Lean Startup: principles", "https://theleanstartup.com/principles"],
["FTC: Advertising and marketing basics", "https://www.ftc.gov/business-guidance/advertising-marketing"],
["FTC: Business guide to the Mail, Internet, or Telephone Order Merchandise Rule", "https://www.ftc.gov/business-guidance/resources/business-guide-ftcs-mail-internet-or-telephone-order-merchandise-rule"],
["Steve Blank: Customer development", "https://steveblank.com/"]
]
},

"Value propositions and customer segments": {
"deeper": """A value proposition is a promise of a specific outcome to a specific customer, made more convincing than the alternatives. Strategyzer's Value Proposition Canvas, from the same team that created the Business Model Canvas, splits it into two halves that must fit.

Customer profile (what you observe):
- Jobs: the tasks and progress the customer is trying to make.
- Pains: risks, obstacles and bad outcomes linked to those jobs.
- Gains: outcomes and benefits they want, including ones they would not think to ask for.

Value map (what you design):
- Products and services you offer.
- Pain relievers: exactly how you reduce each pain.
- Gain creators: exactly how you produce each gain.

Fit happens when your pain relievers and gain creators address the jobs, pains and gains that matter most to the customer. Rank pains by severity; a product that relieves the top two pains beats one that addresses ten minor ones.

Segmenting like an expert. Demographics (age, income, location) are easy to find but often weak predictors. Stronger segments group people by the job and situation: "first-time landlords with one to three units who self-manage" is more useful than "adults 35 to 54 with property." Test each candidate segment on whether you can identify them, reach them through a channel you can afford, and whether they share the same pain and buying process. Start with a beachhead: the narrowest segment where you can win quickly and earn references, then expand to neighbors.

Writing the statement. A practical template: "For [segment] who [job or pain], [offer] is a [category] that [key benefit]. Unlike [main alternative], we [key difference]." Then make it concrete. Numbers, time frames and proof beat adjectives: "Your bookkeeping done by the 5th of every month, or that month is free" is stronger than "fast, reliable bookkeeping."

Remember the real alternative. Your main competitor is often not another company but the customer doing nothing, doing it themselves or using a spreadsheet. Your value proposition must beat the cost and effort of switching from that habit, which is why early offers often include setup help, guarantees or free migration.

Proof makes promises believable: testimonials with specific results, case studies, guarantees, credentials and free trials. A promise without proof is a claim; under FTC rules, objective claims about results also need reasonable evidence before you make them.""",
"practice": [
{"task": """Fill in a Value Proposition Canvas for one segment: three jobs, three pains ranked by severity, three gains, and the pain reliever or gain creator for each.""",
"answer": """Example for independent wedding photographers: Jobs: deliver galleries, book next year's clients, manage contracts. Pains (ranked): late gallery delivery causing complaints, chasing unpaid balances, editing taking evenings. Gains: referrals, predictable income, free weekends. Offer: an editing and delivery service. Pain relievers: 7-day gallery turnaround, automated balance reminders. Gain creators: a referral card included with each gallery. A strong canvas links every reliever to a named pain and puts the most severe pain first."""},
{"task": """Write a value proposition using the template "For... who..., [offer] is a... that.... Unlike..., we...." Then rewrite it with a number and a proof point.""",
"answer": """First draft: "For busy restaurant owners who hate scheduling staff, ShiftEase is a scheduling service that builds your weekly rota. Unlike spreadsheets, we handle swaps automatically." Stronger: "Your weekly staff schedule built in 10 minutes, with shift swaps handled by text. Owners using our pilot saved an average of 3 hours a week (12 restaurants, spring pilot)." The stronger version is specific and checkable; the proof must be real and documented."""},
{"task": """Describe a beachhead segment for your idea and explain how you will find the first 20 customers in it.""",
"answer": """A good beachhead is narrow, reachable and connected. Example: "home daycares licensed in our county" for a parent-communication tool. The state licensing database lists them by name and address, the county child care association runs monthly meetings, and owners refer each other. A strong answer names the actual list, event or community through which the 20 customers can be reached, not "social media." """}
],
"sources": [
["Strategyzer: The Value Proposition Canvas", "https://www.strategyzer.com/library/the-value-proposition-canvas"],
["SBA: Market research and competitive analysis", SBA + "plan-your-business/market-research-competitive-analysis"],
["FTC: Advertising FAQs, a guide for small business", "https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business"],
["Christensen Institute: Jobs to Be Done theory", "https://www.christenseninstitute.org/theory/jobs-to-be-done/"]
]
},

"The business model canvas": {
"deeper": """Alexander Osterwalder and Yves Pigneur's Business Model Canvas fits a whole business on one page in nine blocks. Experts read it as two halves joined by the value proposition.

Right side, the market (where value is created for customers): customer segments, value propositions, channels, customer relationships and revenue streams.
Left side, the engine (how you deliver it efficiently): key activities, key resources, key partnerships and cost structure.

The canvas becomes powerful when you treat every sticky note as an untested assumption and look at how the blocks depend on each other. A premium value proposition demands high-touch relationships, which drives costs. A low-price proposition needs efficient channels and low-cost activities. If the blocks contradict each other, the business will not work, however good each block looks alone.

Recognizable patterns. Most successful models are variations of a few patterns:
- Subscription: recurring revenue for continued access (software, memberships, boxes). Strength: predictable income. Risk: cancellations.
- Freemium: a free tier attracts many users while a small share pays. It works only when serving free users is cheap.
- Razor and blade: a low-margin base product locks in repeat purchases of high-margin consumables.
- Marketplace: connects buyers and sellers and takes a fee. Hard to start because both sides must arrive together.
- Direct-to-consumer: sells without retailers to keep margin and customer data, but must pay for its own marketing.
- Licensing: earns from intellectual property that others use.

The unit economics test. Every model must eventually show that one customer is worth more than it costs to win and serve them. Customer lifetime value (LTV) is average revenue per period times gross margin percentage times expected number of periods. Customer acquisition cost (CAC) is total sales and marketing spending divided by new customers won. Many operators look for LTV of at least three times CAC and for CAC to be recovered within about a year, though these are rules of thumb, not laws.

Use versions. Keep each canvas dated. When interviews or tests change a block, create a new version rather than erasing the old one, so you can see what you learned. Compare two alternative canvases for the same idea (for example, a service model and a subscription model) and decide which to test first.""",
"practice": [
{"task": """Complete a Business Model Canvas for a business you know (a local gym, a barber or a streaming service). Then name one pair of blocks that depend on each other.""",
"answer": """Example, a neighborhood gym. Segments: local adults 25 to 55. Value: convenient, friendly fitness with classes. Channels: walk-ins, referrals, social media. Relationships: personal, coaches know members by name. Revenue: monthly memberships, personal training. Activities: classes, cleaning, sales. Resources: space, equipment, coaches. Partners: equipment lessor, local physical therapists. Costs: rent, payroll, equipment. Dependency: the personal relationship drives retention, which justifies coach payroll, the largest cost. A strong answer shows that changing one block forces changes in another."""},
{"task": """Calculate LTV and the LTV:CAC ratio: a subscription costs $30 a month, gross margin is 70 percent, the average customer stays 14 months, and you spent $4,200 on marketing to win 60 customers.""",
"answer": """LTV = $30 × 0.70 × 14 = $294. CAC = $4,200 ÷ 60 = $70. LTV:CAC = 294 ÷ 70 = 4.2, above the common 3:1 rule of thumb. Monthly gross profit per customer is $21, so CAC is recovered in about 3.3 months. This looks healthy; the next question is whether the 14-month retention figure is measured or assumed."""},
{"task": """Sketch two different business models for the same skill (for example, graphic design): one service and one product. Which would you test first?""",
"answer": """Service: custom brand design for local businesses, priced per project, sold by referral, with high-touch relationships and costs mostly your time. Product: a library of editable social media templates sold by subscription, with automated relationships, marketing as the main cost and high scalability. A reasoned answer usually tests the service first for cash and customer insight, then uses repeated client requests to design the template product."""}
],
"sources": [
["Strategyzer: The Business Model Canvas", "https://www.strategyzer.com/library/the-business-model-canvas"],
["SBA: Write your business plan", SBA + "plan-your-business/write-your-business-plan"],
["Harvard Business Review: Reinventing Your Business Model (Johnson, Christensen, Kagermann, 2008)", "https://hbr.org/2008/12/reinventing-your-business-model"],
["Eric Ries, The Lean Startup: principles", "https://theleanstartup.com/principles"]
]
},

"Pricing your product or service": {
"deeper": """Price is set between two boundaries. Your cost is the floor: below it you lose money on every sale. The customer's perceived value is the ceiling: above it they do not buy. Competitor prices are a reference point in the middle. Experts price from value and check against cost, rather than the reverse.

Know the math cold. Markup and margin are different:
- Markup = (price − cost) ÷ cost.
- Gross margin = (price − cost) ÷ price.
An item that costs $40 and sells for $60 has a 50 percent markup but only a 33 percent margin. Confusing the two is one of the most common small business pricing errors.

For services, build a loaded hourly rate. Start with the income you need, add business costs and self-employment taxes, then divide by billable hours, not total hours. A freelancer who wants $60,000, has $12,000 of annual costs and sets aside about 25 percent for taxes needs roughly $96,000 in revenue. At 1,000 billable hours a year (about 20 a week once admin and marketing are subtracted), that is $96 an hour, much higher than most beginners charge.

Price small changes carefully. A 5 percent price increase on a 30 percent margin business raises profit per sale by about 17 percent, because the whole increase falls to the bottom line. A 10 percent discount on that same business requires about 50 percent more sales to earn the same gross profit. That asymmetry is why experts protect price and add value rather than cut.

Tools that shape perceived value:
- Good, better, best tiers. Most buyers choose the middle; the top tier anchors expectations and captures customers who want the most.
- Anchoring. Showing the full value or a premium option first makes the main offer look reasonable.
- Value metrics. Charge by the unit that grows with customer value: per project, per seat, per location.
- Packaging. Bundling a setup fee, support or guarantee changes the comparison away from a simple hourly rate.

Testing price. Van Westendorp's price sensitivity questions ask customers at what price the offer would be too cheap to trust, a bargain, getting expensive and too expensive. Better still, test real prices: quote different prices to similar prospects, or start higher with early customers (you can always offer a discount; raising prices later is harder).

Stay legal and transparent. Federal and state laws prohibit agreeing on prices with competitors, and the FTC treats deceptive "former price" comparisons and hidden fees as unfair practices. Display the total price clearly.""",
"practice": [
{"task": """A candle costs $8 to make and sells for $20. Calculate the markup and the gross margin. What price gives a 70 percent gross margin?""",
"answer": """Markup = (20 − 8) ÷ 8 = 150 percent. Gross margin = (20 − 8) ÷ 20 = 60 percent. For a 70 percent margin, price = cost ÷ (1 − margin) = 8 ÷ 0.30 ≈ $26.67, so about $26.99 at retail."""},
{"task": """Calculate a freelance hourly rate: target income $55,000, business costs $9,000 a year, 25 percent set aside for taxes, 22 billable hours a week for 46 weeks.""",
"answer": """Revenue needed before taxes: ($55,000 + $9,000) ÷ (1 − 0.25) ≈ $85,333. Billable hours: 22 × 46 = 1,012. Rate ≈ $85,333 ÷ 1,012 ≈ $84 an hour. A strong answer notes that the 25 percent tax set-aside is an estimate and should be checked against IRS self-employment tax and income tax rules for the person's situation."""},
{"task": """Your product has a 40 percent gross margin. You are considering a 15 percent discount. How much must sales volume increase to earn the same gross profit?""",
"answer": """Take a $100 price: gross profit is $40 and cost is $60. After a 15 percent discount the price is $85 and gross profit is $25. To match $40 you need 40 ÷ 25 = 1.6 times the volume, a 60 percent increase. The lesson: discounts are expensive unless they bring a large, profitable increase in volume or retention."""}
],
"sources": [
["SBA: Calculate your startup costs (pricing and break-even)", SBA + "plan-your-business/calculate-your-startup-costs"],
["FTC: Guides against deceptive pricing (16 CFR Part 233)", "https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-233"],
["FTC: Guide to antitrust laws, price fixing", "https://www.ftc.gov/advice-guidance/competition-guidance/guide-antitrust-laws/dealings-competitors/price-fixing"],
["IRS: Self-employment tax", "https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes"]
]
},

"Competition and positioning": {
"deeper": """Michael Porter's work gives two lenses that experts apply to any market.

The five forces explain how profitable an industry is likely to be:
1. Rivalry among existing competitors. Many similar rivals push prices down.
2. Threat of new entrants. If it is cheap and easy to start, profits attract copycats.
3. Bargaining power of buyers. Large or concentrated customers demand discounts.
4. Bargaining power of suppliers. A key supplier with no substitutes can raise your costs.
5. Threat of substitutes. A different way of getting the job done (a video call instead of a business trip) caps what you can charge.
A small business cannot change an industry, but it can choose a niche where the forces are weaker, such as a segment big competitors ignore or a service with high switching costs.

Generic strategies. Porter argued that a business must choose how it will win: cost leadership (lowest cost), differentiation (unique value customers pay more for) or focus (serving a narrow segment with either low cost or differentiation). Small businesses rarely win on lowest cost against large firms, so most succeed through focused differentiation. Being "stuck in the middle," neither cheapest nor distinctive, is the danger.

Positioning. April Dunford's practical method starts with the alternatives customers would use if you did not exist, then identifies the unique attributes you have that those alternatives lack, the value those attributes create, the customers who care most about that value, and the market category that makes the value obvious. Positioning is a choice of context: the same scheduling software looks expensive as "an app" and cheap as "a replacement for a part-time office manager."

A competitive analysis that is actually useful:
- List direct competitors (same offer), indirect competitors (different offer, same job) and the do-nothing option.
- Compare on the criteria customers use to decide, not on your feature list. Learn those criteria from interviews and reviews.
- Read competitors' one-star and five-star reviews. Repeated complaints are gaps you can fill; repeated praise is the minimum you must match.
- Mystery-shop: buy from them, call them, try their onboarding.

Sustainable advantages for small firms include specialized expertise, relationships and reputation in a community, speed and personal service, a location, proprietary processes or data, and brand. Price alone is rarely sustainable, because anyone can match it.""",
"practice": [
{"task": """Apply the five forces to a local coffee shop. Rate each force high, medium or low and explain one way the shop could weaken the strongest force.""",
"answer": """Rivalry: high (chains and independents nearby). New entrants: medium (moderate start-up costs). Buyers: low individually but price-sensitive. Suppliers: low to medium (many bean roasters). Substitutes: high (home coffee, energy drinks, office coffee). The strongest forces are rivalry and substitutes. The shop can weaken them through focused differentiation: become the neighborhood's remote-work hub with reliable Wi-Fi, outlets and a membership plan, creating habits and switching costs a home kitchen cannot match."""},
{"task": """Build a competitor comparison table for your idea with three competitors (including "do nothing") on the four criteria customers care most about.""",
"answer": """A strong table uses customer criteria, such as price, speed, trust and convenience, rather than your features. Example for a mobile bike repair: Bike shop (price medium, speed slow, trust high, convenience low); YouTube do-it-yourself (price free, speed slow, trust low, convenience medium); Do nothing (price free, convenience high until the bike breaks). The gap is fast, trusted repair at home. The best answers cite where each criterion came from, such as interviews or reviews."""},
{"task": """Write a positioning statement using Dunford's elements: alternatives, unique attributes, value, best-fit customers and market category.""",
"answer": """Example: "Alternatives: hiring a bookkeeper or doing it yourself in a spreadsheet. Unique attributes: certified bookkeepers who specialize in hair and beauty salons, with booth-rent tracking built in. Value: monthly books that match how salons actually earn, ready for tax time. Best-fit customers: salon owners with 3 to 15 stylists. Category: industry-specialist bookkeeping." A good answer chooses a category that makes the strength obvious."""}
],
"sources": [
["Harvard Business Review: The Five Competitive Forces That Shape Strategy (Porter, 2008)", "https://hbr.org/2008/01/the-five-competitive-forces-that-shape-strategy"],
["April Dunford, Obviously Awesome (positioning)", "https://www.aprildunford.com/books"],
["SBA: Market research and competitive analysis", SBA + "plan-your-business/market-research-competitive-analysis"]
]
},

"Choosing a legal structure": {
"deeper": """Choosing a structure means balancing four factors: personal liability, taxes, administrative burden and plans for raising money. Experts also remember that the structure can change as the business grows.

How the common structures compare:
- Sole proprietorship. Automatic when you do business alone without registering an entity. No liability protection: business debts and lawsuits can reach personal assets. Profit is reported on Schedule C, and net earnings are subject to self-employment tax.
- General partnership. Automatic when two or more people go into business together. Each partner can be personally liable for the partnership's debts, including those created by the other partner. A written partnership agreement is essential.
- Limited liability company (LLC). A state-registered entity that generally shields owners' personal assets from business debts. By default, a single-member LLC is taxed like a sole proprietorship and a multi-member LLC like a partnership, but an LLC can elect to be taxed as a corporation or S corporation.
- S corporation. A tax election, not a separate type of entity under state law. Profits pass through to owners, but owner-employees must pay themselves a reasonable salary subject to payroll taxes, and only the remaining profit avoids self-employment tax. Limits include at most 100 shareholders and only one class of stock.
- C corporation. A separate taxpayer paying the federal corporate rate (21 percent), with dividends taxed again to shareholders. Preferred by venture investors because of stock classes and options, and eligible for the qualified small business stock exclusion in some cases.
- Nonprofit corporation. Formed under state law; federal tax exemption (such as 501(c)(3)) is a separate IRS application. No owners; assets are dedicated to the mission.

Liability protection has limits. Owners remain personally liable for their own negligence, for debts they personally guarantee (most small business loans and leases require a guarantee) and for unpaid payroll taxes withheld from employees. Courts can "pierce the veil" when owners mix personal and business money, ignore formalities or underfund the business. Separate bank accounts, signed contracts in the company's name and good records keep protection intact. Insurance matters even with an LLC.

When does an S corporation election pay off? The saving comes from self-employment tax on profit above a reasonable salary. On $100,000 of profit with a $60,000 salary, roughly $40,000 avoids the 15.3 percent combined Social Security and Medicare tax, about $6,100, before the cost of payroll services, extra tax returns and state fees. Many advisers suggest evaluating it once net profit is reliably well above a reasonable salary for the work. Get advice from a CPA or enrolled agent, because state taxes and the qualified business income deduction change the math.""",
"practice": [
{"task": """For each situation, recommend a structure and explain why: (a) a solo tutor testing demand for three months; (b) two friends opening a food truck with a loan; (c) a software startup planning to raise venture capital.""",
"answer": """(a) A sole proprietorship is reasonable for a low-risk test, with liability insurance; form an LLC once it continues. (b) A multi-member LLC with a written operating agreement: it separates personal assets from business risks such as vehicle accidents (with insurance), and the agreement defines contributions, roles and exits. Both will likely still personally guarantee the loan. (c) A C corporation, usually in a state investors know, because venture funds expect preferred stock, option plans and a standard corporate structure."""},
{"task": """Estimate the self-employment tax savings of an S corporation election: net profit $90,000, reasonable salary $55,000. What other costs should you weigh?""",
"answer": """Profit above salary is $35,000. At 15.3 percent, self-employment tax on that amount would be about $5,355, so that is the approximate saving. (A precise calculation applies the 92.35 percent net earnings adjustment and Social Security wage base, which lowers it slightly.) Weigh payroll service fees, a separate corporate tax return (Form 1120-S) and preparer costs, state franchise or minimum taxes, unemployment insurance on the salary, and effects on the qualified business income deduction and retirement contributions."""},
{"task": """List five habits that protect an LLC's liability shield.""",
"answer": """1) A separate business bank account and card, with no personal spending from them. 2) Contracts, invoices and leases signed in the LLC's name with your title. 3) A written operating agreement, followed in practice. 4) Adequate capital and insurance for the risks of the business. 5) Required state annual reports and fees filed on time, keeping the LLC in good standing. Also document major decisions and loans between owner and company."""}
],
"sources": [
["SBA: Choose a business structure", SBA + "launch-your-business/choose-business-structure"],
["IRS: Business structures", "https://www.irs.gov/businesses/small-businesses-self-employed/business-structures"],
["IRS: S corporations", "https://www.irs.gov/businesses/small-businesses-self-employed/s-corporations"],
["IRS: Limited liability company (LLC)", "https://www.irs.gov/businesses/small-businesses-self-employed/limited-liability-company-llc"]
]
},

"Registration, licenses and taxes": {
"deeper": """Getting legal involves four layers of government, and an expert handles them in order.

1. Name. A sole proprietor operating under any name other than their legal name usually files a "doing business as" (DBA, also called assumed or fictitious name) with the county or state. LLCs and corporations register their name when they form with the secretary of state. Search the state database and the USPTO trademark database before choosing; a registered entity name does not give trademark rights.
2. Entity formation and registered agent. File articles of organization (LLC) or incorporation with the state, name a registered agent to receive legal papers, and register as a foreign entity in any other state where you "do business."
3. Federal and state tax IDs. An Employer Identification Number (EIN) is free from the IRS online; beware of sites that charge for it. You need an EIN to hire employees, open most business bank accounts, or operate as a partnership or corporation. States separately require registration for sales tax, employer withholding and unemployment insurance.
4. Licenses and permits. Federal licenses apply to specific activities (alcohol, firearms, aviation, broadcasting, some agriculture). Most businesses need state and local licenses: a general business license, professional licenses (cosmetology, contracting, real estate), health permits for food, zoning and home occupation permits, and signage or fire inspections. Your city or county clerk and your state's business portal are the starting points.

Federal taxes every owner must understand:
- Income tax. Sole proprietors and single-member LLCs report profit on Schedule C with Form 1040.
- Self-employment tax. 15.3 percent on 92.35 percent of net earnings: 12.4 percent Social Security up to the wage base ($184,500 for 2026) and 2.9 percent Medicare on all of it, plus 0.9 percent Additional Medicare Tax above $200,000 for single filers. Half of self-employment tax is deductible.
- Estimated taxes. If you expect to owe $1,000 or more, pay quarterly with Form 1040-ES. The usual due dates are April 15, June 15, September 15 and January 15. Underpaying can trigger a penalty.
- Employment taxes once you hire: withholding, the employer share of Social Security and Medicare, and federal unemployment tax (FUTA).
- Information returns. From payments made in 2026, a business generally files Form 1099-NEC for a contractor paid $2,000 or more for services in the year (it was $600 before); the threshold is indexed for inflation from 2027.

Sales tax. After the Supreme Court's 2018 South Dakota v. Wayfair decision, states may require out-of-state sellers to collect sales tax once they pass an "economic nexus" threshold, commonly $100,000 of sales into the state. Marketplaces such as Etsy and Amazon usually collect for their sellers. Rules differ by state and by product, so check each state's revenue department.

Build a compliance calendar with every renewal and filing date. Most penalties come from missed deadlines, not from complicated law.""",
"practice": [
{"task": """Make a launch checklist, in order, for a single-member LLC selling handmade soap at farmers markets and online in your state.""",
"answer": """A strong list: 1) Search the name in the state business and USPTO databases. 2) File LLC articles with the secretary of state and name a registered agent. 3) Write an operating agreement. 4) Get a free EIN from IRS.gov. 5) Open a business bank account. 6) Register with the state revenue department for a sales tax permit. 7) Check city or county business license and home occupation rules. 8) Check the market's vendor requirements and any state rules for cosmetics; the FDA regulates cosmetics and labeling, while true soap has its own definition. 9) Get product liability insurance. 10) Calendar annual reports, sales tax returns and quarterly estimated taxes."""},
{"task": """Calculate approximate self-employment tax on $50,000 of net profit and the quarterly estimated payment for SE tax alone.""",
"answer": """Net earnings subject to tax = $50,000 × 0.9235 = $46,175. SE tax = $46,175 × 0.153 ≈ $7,065. Quarterly for SE tax alone ≈ $1,766. Income tax is extra, and half the SE tax (about $3,532) is deductible in calculating income tax. A strong answer notes these are estimates and points to IRS Form 1040-ES and its worksheet."""},
{"task": """You paid a freelance designer $2,400 in 2026 and a printing company (a corporation) $3,000. Which payments generally need Form 1099-NEC?""",
"answer": """The designer, because services of $2,000 or more were paid to a non-corporate contractor in 2026. Payments to corporations are generally exempt from 1099-NEC reporting (with exceptions such as attorneys' fees), so the printing company generally does not need one. Collect a Form W-9 from every contractor before paying, so you have the information to decide and file."""}
],
"sources": [
["SBA: Register your business", SBA + "launch-your-business/register-your-business"],
["SBA: Apply for licenses and permits", SBA + "launch-your-business/apply-licenses-permits"],
["IRS: Get an employer identification number", "https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number"],
["IRS: Estimated taxes", "https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes"],
["IRS: Self-employment tax", "https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes"]
]
},

"Contracts and intellectual property": {
"deeper": """A contract is an enforceable promise. It generally needs an offer, acceptance, consideration (something of value exchanged), parties with capacity, and a legal purpose. Some contracts must be in writing, such as real estate deals and, under the Uniform Commercial Code, sales of goods of $500 or more. Even when not required, a written contract prevents most disputes, because the act of writing forces both sides to agree on details.

Clauses every service contract should address:
- Scope of work and deliverables, including what is not included and how many revisions.
- Price, payment schedule, deposits, late fees and what happens to work if payment stops.
- Timeline and what the client must provide, and by when.
- Change orders: extra work is quoted and approved in writing.
- Ownership of work product and when it transfers (often on full payment).
- Confidentiality.
- Limitation of liability, often capped at fees paid.
- Termination, with notice periods and payment for work done.
- Dispute resolution and governing law.

Intellectual property, the four types:
- Copyright protects original works of authorship (text, photos, music, code, designs) from the moment they are fixed in a tangible form. Registration with the U.S. Copyright Office is not required for protection, but registration is generally required before suing over a U.S. work, and timely registration makes statutory damages and attorney's fees available.
- Trademark protects names, logos and slogans that identify the source of goods or services. Rights start with use in commerce in a geographic area; federal registration with the USPTO adds nationwide notice and the right to use the ® symbol. Use ™ for unregistered marks. Descriptive names ("Best Plumbing") are weak; distinctive or invented names are strong.
- Patents protect inventions: utility patents for new and useful processes or machines, design patents for ornamental designs. A U.S. inventor has a one-year grace period after their own public disclosure to file, but many other countries have none, so talk to a patent attorney before publicly showing an invention.
- Trade secrets protect valuable information kept secret through reasonable measures (recipes, customer lists, processes). Protection lasts as long as secrecy lasts, so use NDAs and access limits.

Work for hire. Under U.S. copyright law, work created by an employee within their job belongs to the employer. Work created by an independent contractor belongs to the contractor unless there is a written assignment, or the work falls in specific categories with a signed work-made-for-hire agreement. Every contractor agreement for logos, code or content should include a written assignment of rights to your business.

Using others' work. "Found it on Google" is not a license. Use licensed stock, public-domain works or works with Creative Commons licenses whose conditions you follow, and keep records. Fair use is a narrow, case-by-case defense, not a plan.""",
"practice": [
{"task": """Draft a one-page scope and payment section for a web design project: a five-page site, two revision rounds, $3,000 total.""",
"answer": """A strong draft: "Deliverables: design and build of a five-page website (Home, About, Services, Gallery, Contact) on the client's hosting. Includes two rounds of revisions per page; additional revisions billed at $75 an hour with written approval. Excludes copywriting, photography and ongoing maintenance. Client provides text and images by [date]. Payment: $1,500 deposit to start, $1,500 on launch; invoices due in 14 days; 1.5 percent monthly late fee where permitted by law. Ownership of the final site transfers to the client on full payment; designer may show the work in a portfolio." It defines exclusions and change control, which prevent most disputes."""},
{"task": """Your contractor designed your logo. There is no written agreement. Who owns the copyright, and how do you fix it?""",
"answer": """The contractor likely owns the copyright, because a contractor's work belongs to the creator unless there is a signed written assignment (logos generally are not in the work-made-for-hire categories). You probably have an implied license to use it, but that is uncertain. Fix it with a signed copyright assignment transferring all rights to your business, ideally with a small payment as consideration, before you file a trademark application or invest heavily in the brand."""},
{"task": """Classify each as copyright, trademark, patent or trade secret: (a) your bakery's secret sauce recipe; (b) your podcast's name and logo; (c) a new hinge mechanism; (d) your training manual text.""",
"answer": """(a) Trade secret, if kept confidential with reasonable measures. (b) Trademark for the name and logo as source identifiers; the logo art is also protected by copyright. (c) Utility patent, if new, useful and non-obvious; file before public disclosure. (d) Copyright protects the text as written, though not the underlying ideas or methods."""}
],
"sources": [
["U.S. Copyright Office: What is copyright?", "https://www.copyright.gov/what-is-copyright/"],
["U.S. Copyright Office Circular 30: Works made for hire", "https://www.copyright.gov/circs/circ30.pdf"],
["USPTO: Trademark basics", "https://www.uspto.gov/trademarks/basics"],
["USPTO: Patent basics", "https://www.uspto.gov/patents/basics"],
["USPTO: Trade secret policy", "https://www.uspto.gov/ip-policy/trade-secret-policy"]
]
},

"Insurance, risk and protecting the business": {
"deeper": """Risk managers use a simple sequence: identify, assess, then treat each risk by avoiding, reducing, transferring or accepting it. Insurance is only one tool, the transfer tool.

Identify risks systematically. Walk through categories: people (injury, illness, key person loss, employee error), property (fire, theft, water damage, equipment failure), liability (customer injury, product defects, professional mistakes, advertising claims), cyber (data breach, ransomware, payment fraud), legal and regulatory (fines, lawsuits), financial (a client not paying, cash shortfall) and reputation.

Assess with a risk matrix. Rate each risk's likelihood and impact from 1 to 5 and multiply. A high-impact, low-likelihood risk (a fire) usually gets transferred through insurance; a low-impact, high-likelihood risk (small refunds) is usually accepted and budgeted; high-likelihood, high-impact risks need to be reduced or avoided.

Core coverages and what they actually cover:
- General liability: third-party bodily injury and property damage, plus personal and advertising injury.
- Professional liability, also called errors and omissions: financial losses caused by your advice or services.
- Commercial property: your buildings, equipment and inventory. Home insurance often excludes business property, so home-based owners may need an endorsement or separate policy.
- Business interruption: lost income while you cannot operate after a covered physical loss.
- Business owner's policy (BOP): a bundle of general liability, property and often business interruption, priced for small businesses.
- Commercial auto: personal auto policies may exclude business use.
- Workers' compensation: required for employees in almost every state; rules vary by state and number of employees.
- Cyber liability: breach response, notification costs and some fraud losses.
- Product liability: claims from products you make or sell.

Reading a policy like an expert. Check the limits (per occurrence and aggregate), the deductible, exclusions, whether it is an "occurrence" policy (covers incidents during the policy period whenever claimed) or "claims-made" (covers claims made during the policy period, often used for professional liability), and who is named as insured. Many clients and landlords will require a certificate of insurance and ask to be added as an additional insured.

Reduce risk before you insure it. Written procedures, contracts with liability caps, safety training, multi-factor authentication, offsite backups, two-person approval for payments, and a written continuity plan (how you will serve customers if your location or systems are down) reduce both losses and premiums. FEMA's Ready Business program offers free continuity planning toolkits.""",
"practice": [
{"task": """Build a risk register of six risks for a home-based business you choose. For each, rate likelihood and impact (1 to 5) and choose avoid, reduce, transfer or accept.""",
"answer": """Example, a home-based bookkeeping firm: data breach (3 × 5 = 15, reduce with multi-factor authentication and encryption, transfer with cyber coverage); error in a client's filing (3 × 4 = 12, reduce with review checklists, transfer with errors and omissions insurance); laptop theft (2 × 3 = 6, reduce with encryption and cloud backup, accept the hardware cost); client not paying (3 × 2 = 6, reduce with retainers); owner illness (2 × 4 = 8, reduce with a backup bookkeeper agreement, transfer with disability insurance); house fire (1 × 5 = 5, transfer with property and business interruption coverage). Strong registers name a specific action for each."""},
{"task": """A client contract requires $1 million per occurrence general liability and naming the client as an additional insured. What do you ask your insurance agent for?""",
"answer": """Confirm that your general liability limit is at least $1,000,000 per occurrence (and check the aggregate), ask for an additional insured endorsement naming the client (check whether it is blanket or scheduled), and request a certificate of insurance showing the coverage and endorsement. Also ask whether the contract requires primary and noncontributory wording or a waiver of subrogation, and whether those are included."""},
{"task": """Explain the difference between occurrence and claims-made policies, and the risk of switching from claims-made without "tail" coverage.""",
"answer": """An occurrence policy covers incidents that happen during the policy period, even if the claim is made years later. A claims-made policy covers claims first made while the policy is active, usually for incidents after a retroactive date. If you cancel a claims-made policy (for example when retiring or switching insurers without keeping the retroactive date), a claim made later about past work may be uncovered. An extended reporting period, called tail coverage, closes that gap."""}
],
"sources": [
["SBA: Get business insurance", SBA + "launch-your-business/get-business-insurance"],
["Insurance Information Institute: Business insurance", "https://www.iii.org/insurance-basics/business-insurance"],
["FEMA Ready Business", "https://www.ready.gov/business"],
["U.S. Department of Labor: Workers' compensation", "https://www.dol.gov/general/topic/workcomp"]
]
},

}
