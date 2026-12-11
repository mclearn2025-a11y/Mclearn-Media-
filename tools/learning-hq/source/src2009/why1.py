# Why-not rationales for bank1.py: every wrong choice of every question.
WHY = {
'A manager writes a decision in the middle of a page and notes its likely effects on customers, operations, money and people. What is this McLearn tool called?': {
  'A balance sheet': "A balance sheet lists assets, liabilities and equity on one date; it does not map a decision's effects.",
  'A value stream map': 'A value stream map follows process steps for a product or service, not the effects of one decision.',
  'A stakeholder map': 'A stakeholder map plots people by influence and support; the four-box decision map traces effects across functions.',
},
'Cutting the training budget saves money this quarter, but new hires then make more errors. The extra errors are best described as what?': {
  'A sunk cost': 'A sunk cost is money already spent; the errors are a later consequence of the decision.',
  'A first-order effect': 'The first-order effect is the money saved, the intended result.',
  'A fixed cost': 'A fixed cost does not change with volume; the errors are a consequence, not a cost category.',
},
'Revenue is $800,000, cost of goods sold is $520,000 and operating expenses are $200,000. What is the operating margin?': {
  '35%': '35% is the gross margin (280,000 / 800,000); operating expenses still need to be subtracted.',
  '25%': 'This misreads the numbers; operating income is 280,000 - 200,000 = 80,000, which is 10% of revenue.',
  '65%': '65% is cost of goods sold as a share of revenue, not a margin.',
},
'Which section of the cash flow statement shows money from borrowing and repaying loans?': {
  'Operating activities': 'Operating activities cover cash from running the business day to day.',
  'Investing activities': 'Investing activities cover buying or selling long-term assets such as equipment.',
  'Gross profit': 'Gross profit is an income statement line, not a cash flow section.',
},
'Current assets are $300,000 and current liabilities are $250,000. What is the current ratio?': {
  '0.83': '0.83 divides liabilities by assets; the current ratio is current assets divided by current liabilities.',
  '50,000': '$50,000 is the difference (working capital), not the ratio.',
  '5.5': 'This does not follow from the figures; 300,000 / 250,000 = 1.2.',
},
'Accounts receivable are $120,000 and annual revenue is $1,460,000. About how many days do customers take to pay (DSO)?': {
  '12 days': 'This divides revenue by receivables (about 12); DSO divides receivables by daily sales.',
  '82 days': 'This misplaces the calculation; daily sales are 1,460,000 / 365 = 4,000, and 120,000 / 4,000 = 30.',
  '365 days': 'That would mean customers take a full year to pay; the figures give 30 days.',
},
'According to Michael Porter, why does strategy require trade-offs?': {
  'Trade-offs lower every cost at once': 'Trade-offs mean giving some things up; they do not lower every cost.',
  'Trade-offs let a company serve every customer equally': 'Porter argued that trying to be everything to everyone usually makes a company ordinary.',
  'Trade-offs are required by accounting rules': 'Trade-offs are a strategic choice, not an accounting requirement.',
},
'Large insurers set most of the prices a home health agency can charge. Which of the five forces is strong?': {
  'Threat of new entrants': 'New entrants are about how easily rivals can start up; payment rates set by insurers reflect buyer power.',
  'Threat of substitutes': 'Substitutes are different products meeting the same need; insurers setting prices is buyer power.',
  'Supplier power': 'Suppliers sell to the agency; insurers pay the agency, so they are buyers.',
},
"A regional bakery wins customers because its bread is fresher and more distinctive than chain bakeries' bread, and customers pay more for it. Which source of advantage is this?": {
  'Cost advantage': 'Cost advantage means offering acceptable value at lower cost; these customers pay more.',
  'Operational effectiveness': 'Operational effectiveness is doing similar things better; here the product itself is distinct.',
  'Buyer power': "Buyer power is a force acting on the industry, not a source of the bakery's advantage.",
},
'Price is $60, variable cost is $36 and fixed costs are $48,000 a month. How many units are needed for $24,000 monthly profit?': {
  '2,000 units': '2,000 units is break-even (48,000 / 24); the target profit must be added to fixed costs.',
  '1,000 units': 'This divides only the target profit by the contribution margin and ignores fixed costs.',
  '1,200 units': 'This divides by the price instead of the contribution margin of $24.',
},
'A manager says, "We already paid $80,000 for this software, so we must keep using it." What error is this?': {
  'Opportunity cost': 'Opportunity cost is the value of the best alternative given up; the error here is letting past spending drive the choice.',
  'Marginal thinking': 'Marginal thinking looks at the next unit and is a good practice, not this error.',
  'Anchoring on price': 'Anchoring is being pulled toward a first number; this is about money already spent.',
},
'A project costs $50,000 and returns $20,000 a year. What is its simple payback period?': {
  '4 years': 'This divides the wrong way; 50,000 / 20,000 = 2.5 years.',
  '0.4 years': '0.4 is 20,000 / 50,000, the yearly return as a share of cost, not years to payback.',
  '5 years': 'Five years would mean $10,000 a year; at $20,000 a year it takes 2.5 years.',
},
"An office has 45 applications in progress and finishes 15 a day. Using Little's Law, what is the average flow time?": {
  '675 days': 'This multiplies WIP by throughput; flow time is WIP divided by throughput.',
  '0.33 days': 'This divides throughput by WIP; flow time = 45 / 15 = 3 days.',
  '30 days': "This subtracts throughput from WIP; Little's Law divides.",
},
'A process has steps with capacities of 30, 12 and 25 orders per hour. Where should a manager add capacity first?': {
  'The step with capacity 30': 'The fastest step is not the constraint; speeding it up only lengthens the line before the bottleneck.',
  'The step with capacity 25': 'This step can already handle more than the bottleneck sends it.',
  'All steps equally': 'Spending on non-bottleneck steps does not raise the output of the whole process.',
},
'Demand at a step averages 9 jobs an hour and its capacity is 10 jobs an hour. What is its utilization?': {
  '111%': 'This divides capacity by demand; utilization is demand divided by capacity.',
  '10%': 'This is the unused share (slack), not utilization.',
  '19%': 'This adds the numbers; utilization = 9 / 10 = 90%.',
},
'Retail sales dip slightly, but the distributor cuts orders sharply and the factory cuts production even more. What is this pattern called?': {
  "Little's Law": "Little's Law links WIP, throughput and flow time, not the amplification of orders upstream.",
  "Goodhart's law": "Goodhart's law is about measures losing meaning when they become targets.",
  'The theory of constraints': 'The theory of constraints focuses on the bottleneck, not on demand swings along a chain.',
},
'Staff re-enter the same customer data into three different systems. Which Lean waste is this?': {
  'Transportation': 'Transportation is moving items unnecessarily; this is duplicated work.',
  'Inventory': 'Inventory is excess stock or work in progress, not repeated data entry.',
  'Overproduction': 'Overproduction is making more or earlier than needed; this is doing more work than the customer values.',
},
"Which is the first of Womack and Jones's five Lean principles?": {
  'Create pull': 'Pull is the fourth principle.',
  'Pursue perfection': 'Perfection is the fifth principle.',
  'Make work flow': 'Flow is the third principle, after value and the value stream.',
},
'In a PDSA cycle, what happens in the Study step?': {
  'The change is rolled out to the whole organization': 'Wider rollout comes in Act, after results are studied.',
  'The problem is first defined': 'The problem and prediction are written in Plan.',
  'The change is tried on a small scale': 'Trying the change happens in Do.',
},
"A supervisor finds that defects come from a confusing work instruction. According to Deming's view, where do most problems come from?": {
  'Individual workers who do not care': 'Deming argued that most problems come from the system rather than individuals.',
  'Customers who complain too much': 'Customers point out problems; they are not usually their source.',
  'Bad luck that cannot be studied': 'PDSA and root cause analysis assume problems can be studied and improved.',
},
'Which is a lagging measure for a sales team?': {
  'Discovery calls held this week': 'Calls held now predict future sales; that is a leading measure.',
  'Proposals sent this month': 'Proposals predict future wins; that is a leading measure.',
  'Demos scheduled for next week': 'Scheduled demos are an early indicator, so they are leading.',
},
'Which pair of measures best guards against gaming in a warehouse rewarded for speed?': {
  'Orders shipped per hour paired with orders shipped per day': 'Both measures reward speed, so neither reveals rushed errors.',
  'Order accuracy paired with error rate': 'These measure the same thing; neither checks productivity.',
  'Revenue paired with profit': 'These do not reveal rushed picking or packing errors.',
},
'Budget: 3,000 units at $10 of materials each. Actual: 2,500 units used $26,000 of materials. What is the flexible budget spending variance?': {
  '$4,000 favorable': 'This compares actual cost with the static budget ($30,000), which mixes in the volume effect.',
  '$1,000 favorable': 'Actual cost is above the flexible budget of $25,000, which is unfavorable.',
  '$5,000 favorable': 'This is the volume effect (30,000 - 25,000), not the spending variance.',
},
'Which budgeting approach justifies every line from zero each cycle?': {
  'Incremental budgeting': 'Incremental budgeting starts from last year and adjusts.',
  'Flexible budgeting': 'A flexible budget restates costs for actual volume; it is not a way of building lines from zero.',
  'Capital budgeting': 'Capital budgeting covers long-term asset spending, not justifying every line from zero.',
},
"Linda Hill's research on new managers found that they often expected authority and control. What did they discover instead?": {
  'The job was mainly technical work': 'Hill found that the work shifts away from doing the technical work yourself.',
  'Authority alone gets results': 'New managers learned that formal authority is a weak source of results.',
  'Managers should avoid relationships with their team': 'Hill highlighted building trust and relationships.',
},
'A leader says, "Recommend what you think we should do, and I will decide." Which delegation level is this?': {
  'Level 1': 'Level 1 is "tell me the facts; I will decide," with no recommendation.',
  'Level 4': 'Level 4 is "decide and act; tell me afterward."',
  'Level 5': 'Level 5 is "decide and act; no need to tell me."',
},
'Which practice makes a skip-level meeting fair to the managers in between?': {
  'Keeping the meeting secret from the managers': 'Secrecy damages trust with the managers in between.',
  'Overruling managers in front of their teams': "This undermines managers' authority and the team's trust.",
  'Collecting individual complaints to act on immediately': 'Themes, not individual complaints, should go back to the manager, except safety, legal or ethics concerns.',
},
'Richard Hackman identified conditions for effective teams. Which is one of them?': {
  'The largest possible team': 'Hackman did not recommend large teams; he stressed a real, bounded team.',
  'Minimal coaching': 'Expert coaching was one of his conditions.',
  'Competition among members for resources': 'Internal competition undermines a team; his conditions focus on direction, structure and support.',
},
'Which message best manages up?': {
  '"The vendor is late. What should I do?"': 'This brings only a problem and asks the manager to do the thinking.',
  'Saying nothing until the deadline passes': 'Hiding bad news creates surprises and damages trust.',
  "Sending the manager the vendor's full email chain without comment": 'This adds work for the manager instead of offering a clear view and options.',
},
'You helped a peer meet a deadline last month, and today she agrees to support your proposal. Which influence principle does this show?': {
  'Scarcity': 'Scarcity is valuing what is rare or limited.',
  'Social proof': 'Social proof is following what similar others do.',
  'Authority': 'Authority is deferring to expertise or position.',
},
'On a stakeholder map, how should you treat a group with low influence and high support?': {
  'Meet them first to win them over': 'They already support the initiative; early one-on-ones are for high-influence skeptics.',
  'Ignore them': 'Supporters can influence peers and should stay engaged.',
  'Make them the decision-makers': 'They have low formal influence over the outcome.',
},
"Amy Edmondson's 1999 study of 51 work teams found psychological safety associated with what?": {
  'Lower performance standards': 'Psychological safety does not mean lower standards.',
  'Fewer meetings': 'The study linked safety to learning behavior, not meeting frequency.',
  'Higher pay': 'Pay was not the finding; learning behavior was.',
},
"A team feels very safe but has low standards. What does Edmondson's model predict?": {
  'A high-performing learning team': 'High performance needs both safety and high standards.',
  'An anxious team hiding problems': 'Anxiety comes from low safety with high standards.',
  'An apathetic team with low safety': 'This team is safe; the issue is low standards.',
},
'Which leader response to bad news best supports psychological safety?': {
  '"Who is responsible for this?"': 'Starting with blame teaches people to hide problems.',
  '"Why didn\'t you see this coming?"': 'This sounds like blame and discourages speaking up.',
  '"Let\'s not mention this to anyone."': 'Hiding problems undermines learning and trust.',
},
'In the Cynefin framework, what approach fits a clear (simple) situation?': {
  'Probe, sense, respond': 'This is for complex situations.',
  'Act, sense, respond': 'This is for chaotic situations.',
  'Sense, analyze, respond': 'This is for complicated situations.',
},
"Team members write their estimates before anyone speaks, so the senior leader's number does not sway the group. Which bias does this reduce?": {
  'Sunk-cost thinking': 'Sunk-cost thinking is about past spending, not first numbers.',
  'Availability': 'Availability is judging likelihood by how easily examples come to mind.',
  'Proximity bias': 'Proximity bias is favoring people who are physically close.',
},
}
