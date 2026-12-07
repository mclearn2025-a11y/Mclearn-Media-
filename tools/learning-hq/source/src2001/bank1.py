# Entrepreneurship practice bank, part 1. Answer index is the position of the correct choice (merge.py reshuffles).
CAT = "Opportunity and validation"
Q = [
("Which statement best describes entrepreneurship?", ["Inventing new technology only", "Creating value by solving a problem people will pay to solve", "Working for a large company", "Getting rich quickly"], 1, "Entrepreneurship is about solving a problem customers will pay for."),
("Which business typically needs the most money for inventory?", ["A tutoring service", "A clothing boutique", "A freelance writer", "An online course creator"], 1, "Product businesses must buy stock before selling it."),
("Effectuation encourages founders to", ["Raise as much money as possible first", "Start with their existing means and limit losses to what they can afford", "Wait until they have a perfect plan", "Copy the largest competitor"], 1, "Effectuation starts from means and affordable loss."),
("Which is the best source of a business opportunity?", ["A product you like with no known buyers", "A frequent, painful problem a specific group already spends money on", "A trend everyone is talking about", "A random idea from a dream"], 1, "Painful, frequent problems with spending signal opportunity."),
("A good customer interview question is", ["Would you buy this if I made it?", "What did you do the last time this problem came up?", "Don't you think this is clever?", "How much would you pay someday?"], 1, "Past behavior gives reliable information."),
("After ten interviews, almost no one cares about the problem. The best response is", ["Build the product anyway", "Treat it as valuable learning and test a different problem or segment", "Raise prices", "Interview only family members"], 1, "Learning early saves time and money."),
("A landing page with a pre-order button mainly tests", ["Whether people will actually commit to buying", "The tax rate", "Your logo quality", "Employee morale"], 0, "It measures real commitment."),
("A riskiest assumption is", ["The least important belief", "The belief that would most threaten the business if wrong", "A legal requirement", "Your break-even point"], 1, "Test the riskiest assumption first."),
("Serviceable obtainable market refers to", ["Everyone in the world", "The share of the market you can realistically win soon", "Your competitors' customers only", "Government buyers"], 1, "SOM is the realistic near-term share."),
("Which result is the strongest validation?", ["500 likes on a post", "Twelve strangers paid deposits", "Your best friend loves it", "A long business plan"], 1, "Payment from strangers is strong evidence."),
("When people say 'I'd probably use that,' this is", ["A strong commitment", "A weak signal", "A legal contract", "A pre-sale"], 1, "Vague interest is a weak signal."),
("Starting a business as a side project mainly helps by", ["Avoiding all taxes", "Lowering risk while you test the idea", "Guaranteeing success", "Removing the need for customers"], 1, "Keeping income while testing reduces risk."),
]
CAT2 = "Business model and pricing"
Q2 = [
("Save two hours every week on scheduling is a", ["Feature", "Benefit", "Cost", "Channel"], 1, "It describes the outcome for the customer."),
("Which customer segment is most useful?", ["All adults", "New landlords managing one or two rental units who struggle with tenant screening", "People who like things", "Everyone online"], 1, "It's defined by shared needs."),
("In the business model canvas, a delivery van would be a", ["Customer segment", "Key resource", "Revenue stream", "Channel only"], 1, "Physical assets needed to deliver are key resources."),
("A free basic app with paid upgrades uses which revenue model?", ["Licensing", "Freemium", "Retainer", "Commission"], 1, "Freemium offers free basics and paid premium features."),
("A product costs $8 and sells for $20. What is the markup?", ["60%", "150%", "40%", "250%"], 1, "(20 − 8) ÷ 8 = 150%."),
("A product costs $8 and sells for $20. What is the gross margin?", ["60%", "150%", "40%", "12%"], 0, "(20 − 8) ÷ 20 = 60%."),
("Which pricing approach usually supports the highest prices?", ["Cost-plus", "Value-based", "Lowest competitor price", "Random pricing"], 1, "Value-based pricing reflects customer outcomes."),
("A freelancer wants $50,000 income, has $10,000 expenses and 1,000 billable hours. Minimum hourly rate?", ["$50", "$60", "$40", "$100"], 1, "(50,000 + 10,000) ÷ 1,000 = $60."),
("Offering basic, standard and premium packages often leads customers to", ["Leave", "Choose the middle option", "Always choose basic", "Ask for discounts"], 1, "Tiered pricing often steers buyers to the middle."),
("A food delivery app is what kind of competitor for a sit-down restaurant?", ["Supplier", "Indirect competitor", "Key partner", "Not a competitor"], 1, "It meets the same need differently."),
("Which is a durable competitive advantage for a small business?", ["Being slightly cheaper this month", "A strong reputation and loyal community", "A temporary sale", "Copying a competitor's ad"], 1, "Reputation and community are hard to copy."),
("In a SWOT analysis, your team's deep industry experience is a", ["Strength", "Weakness", "Opportunity", "Threat"], 0, "Internal advantages are strengths."),
]
CAT3 = "Legal and setup"
Q3 = [
("Which structure is formed automatically when two people start a business together without filing anything?", ["LLC", "General partnership", "C corporation", "S corporation"], 1, "A general partnership forms by default."),
("By default, a single-member LLC is taxed", ["Like a C corporation", "Like a sole proprietorship", "Not at all", "Like a nonprofit"], 1, "It is a disregarded entity for tax by default."),
("Which business structure is most common for companies seeking venture capital?", ["Sole proprietorship", "C corporation", "General partnership", "DBA"], 1, "Investors typically require a C corporation."),
("Self-employment tax pays for", ["Sales tax", "Social Security and Medicare", "Property tax", "Business licenses"], 1, "It covers Social Security and Medicare."),
("South Dakota v. Wayfair (2018) allowed states to", ["Ban online sales", "Require online sellers to collect sales tax even without physical presence", "Eliminate sales tax", "Require all businesses to be corporations"], 1, "It permits economic-nexus sales tax rules."),
("A unique recipe a bakery keeps confidential is best protected as a", ["Patent", "Trade secret", "Trademark", "Copyright"], 1, "Confidential valuable information is a trade secret."),
("Copyright protects", ["Ideas", "Original creative expression fixed in tangible form", "Business names", "Inventions"], 1, "Copyright protects expression, not ideas."),
("Work growing beyond what was agreed in a contract is called", ["Consideration", "Scope creep", "Equity", "Liability"], 1, "Scope creep is unplanned expansion of work."),
("The ® symbol may be used only when", ["You think of a name", "The trademark is federally registered", "You file a DBA", "You form an LLC"], 1, "® signals federal registration."),
("A customer trips over a cord in your shop. Which insurance responds?", ["Professional liability", "General liability", "Cyber liability", "Key person"], 1, "General liability covers third-party injuries."),
("A business owner's policy (BOP) typically bundles", ["Health and life insurance", "General liability and property coverage", "Auto and workers' comp", "Cyber and payroll"], 1, "A BOP combines liability and property coverage."),
("Many homeowner's insurance policies", ["Fully cover business equipment", "Exclude or limit business property", "Cover professional errors", "Replace workers' comp"], 1, "Home-based businesses often need separate coverage."),
]
