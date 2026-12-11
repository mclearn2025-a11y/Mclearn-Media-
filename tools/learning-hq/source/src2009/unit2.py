UNIT = {
"title": "Operations and performance management",
"summary": "How work flows through processes and supply chains, how to find and relieve bottlenecks, how Lean continuous improvement removes waste, how to design measures that fit the strategy, and how to budget and allocate scarce resources.",
"lessons": [
{
"title": "Process flow, capacity and supply chains",
"objective": "Map a process, find its bottleneck, use Little's Law to connect work in progress, throughput and flow time, and explain how supply-chain choices trade cost against resilience.",
"content": """Strategy becomes real through processes: the repeated steps that turn requests into delivered value. A process might be admitting a patient, approving a loan, building a cabinet or answering a support ticket. Managers who understand process flow can often improve results more than managers who push people to work harder.

Map it before you fix it. A process map shows each step, who does it, how long it takes and where work waits. Walk the process yourself and follow one real item from start to finish. You will almost always find that the item spends far more time waiting than being worked on.

Three numbers describe any process.
- Throughput: how many units finish per period (patients per hour, orders per day).
- Work in progress (WIP), also called inventory: how many units are inside the process at a moment, started but not finished.
- Flow time: how long one unit takes from start to finish, including waiting.
Little's Law links them for a stable process: WIP = throughput x flow time. So flow time = WIP divided by throughput. If a clinic has 12 patients in the building and sees 4 per hour, the average patient spends 3 hours there. To cut that time, you must either raise throughput or reduce the number of patients inside the process at once.

Capacity and the bottleneck. Each step has a capacity: the most it can handle per period. The step with the lowest capacity is the bottleneck, and it sets the capacity of the whole process. If intake handles 20 patients per hour, assessment 8 and checkout 15, the clinic can serve only 8 per hour no matter how fast intake works. Speeding up a non-bottleneck step just makes the line in front of the bottleneck longer.
This is the core insight of the theory of constraints, popularized by Eliyahu Goldratt: find the constraint, make sure it never sits idle, subordinate everything else to it, then add capacity there, and then look for the next constraint.

Utilization and waiting. Utilization = demand divided by capacity. It is tempting to want every resource busy 100 percent of the time. But when demand varies, waiting times rise sharply as utilization approaches 100 percent. A step running at 95 percent has almost no slack to absorb a surge, so lines build quickly. Planning some slack at the bottleneck is not waste; it is what keeps flow time predictable.

Variability is the enemy of flow. Uneven arrivals, uneven task times and rework all create queues. Ways to reduce variability include scheduled appointments, standard work, checklists, cross-trained staff who can flex to the bottleneck, and fixing the causes of rework.

Supply chains. Few organizations make everything themselves. A supply chain links suppliers, producers, distributors and customers. Key choices:
- Make or buy: do it in-house for control and learning, or outsource for cost and flexibility.
- Inventory: holding stock protects against delays but ties up cash and space. Lean, just-in-time systems hold little stock and depend on reliable suppliers.
- Sourcing: a single low-cost supplier saves money; multiple suppliers or nearer suppliers add resilience. The supply shocks of 2020 to 2022 taught many firms that the cheapest chain is not always the safest.
- Information sharing: when each link orders based only on the orders it receives, small changes in customer demand grow into large swings upstream. This is the bullwhip effect. Sharing real demand data with suppliers reduces it.

A manager's process routine. Once a quarter, walk one key process end to end. Measure throughput, WIP and flow time. Name the bottleneck. Ask the people who do the work where things wait and why. Pick one change at the bottleneck, try it, and measure again.""",
"example": """Show me: finding the bottleneck at a permit office (illustrative).

Steps and capacity per day:
1. Intake and completeness check: 60 applications
2. Plan review: 25 applications
3. Fee calculation and payment: 50 applications
4. Permit issue: 70 applications

Bottleneck: plan review at 25 per day, so the office can issue at most 25 permits a day.
Demand: about 22 applications a day, so plan review runs at 22 / 25 = 88% utilization. When a busy week brings 30 a day, the queue grows by 5 a day.

Little's Law check: there are 220 applications in progress and throughput is 22 a day, so average flow time = 220 / 22 = 10 working days.

Changes aimed at the bottleneck:
- Intake sends back incomplete files before they reach reviewers (less rework at review).
- Simple residential permits get a checklist review by a trained technician, freeing senior reviewers.
- Reviewers stop covering the front counter during peak hours.

If review capacity rises to 30 a day and WIP falls to 150, flow time drops to 150 / 22 = about 7 days.""",
"terms": [
{"t": "Bottleneck", "d": "The process step with the lowest capacity; it limits the output of the whole process."},
{"t": "Little's Law", "d": "In a stable process, work in progress = throughput x flow time."},
{"t": "Utilization", "d": "Demand divided by capacity; as it nears 100 percent with variable demand, waiting rises sharply."},
{"t": "Bullwhip effect", "d": "Small changes in customer demand growing into large swings in orders further up the supply chain."},
{"t": "Throughput", "d": "The number of units a process completes per period."},
],
"apply": "Map one process you manage or use. List each step with its capacity per day, name the bottleneck, and use Little's Law to estimate flow time from current work in progress and throughput. Propose one change at the bottleneck.",
"practice": [
{"task": "A help desk has 60 open tickets and closes 20 a day. What is the average flow time?", "answer": "Flow time = WIP / throughput = 60 / 20 = 3 days."},
{"task": "Steps can handle 40, 15 and 30 orders per hour. What is the process capacity, and where should improvement go first?", "answer": "15 orders per hour, set by the second step (the bottleneck). Improve that step first; speeding up the others adds nothing."},
{"task": "Why might a manager deliberately keep a bottleneck below 100 percent utilization?", "answer": "Demand and task times vary; slack lets the bottleneck absorb surges so queues and waiting times do not explode."},
],
"quiz": [
{"q": "A clinic has 18 patients in the building and sees 6 per hour. Using Little's Law, how long is the average visit?", "choices": ["1 hour", "3 hours", "6 hours", "108 hours"], "answer": 1, "explanation": "Flow time = WIP / throughput = 18 / 6 = 3 hours."},
{"q": "Which step sets a process's capacity?", "choices": ["The first step", "The step with the most staff", "The step with the lowest capacity", "The last step"], "answer": 2, "explanation": "The bottleneck, the lowest-capacity step, limits the whole process."},
{"q": "What is the bullwhip effect?", "choices": ["Managers pushing teams harder", "Small changes in customer demand growing into large order swings upstream", "A sudden price rise from one supplier", "Inventory shrinking because of theft"], "answer": 1, "explanation": "Each link reacts to the orders it sees; sharing real demand data reduces the swings."},
],
"sources": [
["Lean Enterprise Institute", "https://www.lean.org/"],
["U.S. Small Business Administration: Manage your business", "https://www.sba.gov/business-guide/manage-your-business"],
["NIST Manufacturing Extension Partnership", "https://www.nist.gov/mep"],
],
},
{
"title": "Lean and continuous improvement",
"objective": "Apply the five Lean principles and the eight wastes to a real process, and run a small Plan-Do-Study-Act improvement cycle with the people who do the work.",
"content": """Lean thinking grew out of the Toyota Production System and was described for Western managers by James Womack and Daniel Jones in Lean Thinking (1996). It is now used far beyond factories: in hospitals, government offices, software teams and restaurants. At its heart, Lean is about delivering what customers value with less waste, and about building a team that improves the work every day.

The five Lean principles (Womack and Jones):
1. Value: define value from the customer's point of view. What would they pay for, or notice if it were missing?
2. Value stream: map every step that delivers that value, and mark each as value-adding, necessary but not value-adding (such as a legal check), or pure waste.
3. Flow: make the remaining steps flow without stops, batches and waiting.
4. Pull: produce or act only when the next step or customer signals a need, instead of pushing work forward on a forecast.
5. Perfection: keep improving; there is always more waste to remove.

The eight wastes. Lean practitioners commonly list eight kinds of waste, often remembered as DOWNTIME:
- Defects: errors and rework.
- Overproduction: making more, or earlier, than needed.
- Waiting: people or items idle between steps.
- Non-used talent: not using people's ideas and skills.
- Transportation: moving items unnecessarily.
- Inventory: more stock or work in progress than needed.
- Motion: people moving more than needed (searching, walking, reaching).
- Extra processing: doing more than the customer values (extra signatures, duplicate data entry).
The original Toyota list had seven; "non-used talent" was added later by Western practitioners. Overproduction is often called the worst waste because it hides the others.

Go and see. Lean managers go to the place where the work happens (in Japanese, the gemba) and watch. Reports and dashboards tell you that something is wrong; only the work itself tells you why.

Plan-Do-Study-Act (PDSA). Improvement happens in small, testable cycles. The cycle comes from W. Edwards Deming, who preferred "Study" to the older "Check":
- Plan: state the problem, the change, and what you predict will happen and how you will measure it.
- Do: try the change on a small scale.
- Study: compare results with your prediction.
- Act: adopt, adapt or abandon the change, then plan the next cycle.
Small tests are cheap, fast and safe to fail. Large, untested rollouts are not.

Root cause, not blame. When something goes wrong, ask "why?" several times (the "5 whys") to move from the symptom to a cause in the process. Most problems come from the system people work in, not from individuals who do not care. Deming argued that most problems come from the system, which management controls.

Visual management. Lean teams make the state of the work visible at a glance: a whiteboard showing today's jobs and where each one is stuck, a simple chart of yesterday's results against the target, colored cards for problems waiting to be solved. When everyone can see the same picture, problems surface early, and huddles take minutes instead of an hour.

Standard work. Once a better way is found, write it down simply so everyone does it the same way, and treat the standard as the baseline for the next improvement, not as a rule that can never change.

What Lean is not. Lean is not a cost-cutting program or a reason for layoffs. When organizations use "Lean" as a cover for cutting jobs, people stop sharing ideas, and improvement stops. Many Lean organizations commit that no one will lose their job because of an improvement they suggest; freed time goes to growth or other work.

The manager's role. Ask good questions, remove obstacles, protect time for improvement, and celebrate learning from failed tests as much as successful ones. Your team knows where the waste is. Your job is to make it safe and normal to fix it.""",
"example": """Show me: a PDSA cycle in a hospital pharmacy (illustrative).

Problem: discharge medications are often late, so patients wait hours to go home.
Go and see: the pharmacy lead follows ten discharge orders. Average 95 minutes from order to medications ready. Only 20 minutes is actual work; the rest is waiting. Two wastes stand out: waiting (orders sit until a batch is printed every hour) and defects (one in four orders needs a phone call to clarify a dose).

Plan: print discharge orders as they arrive (flow instead of batches), and add a dose-clarity check to the discharge order template. Prediction: average time falls below 60 minutes and clarification calls fall by half. Measure for two weeks on one unit.
Do: test on the orthopedic unit only.
Study: average time 58 minutes; clarification calls fell from 25% to 10% of orders.
Act: adopt for orthopedics; adapt the template for the medical unit, whose orders differ, and test there next.

5 whys on the clarification calls: the dose is unclear because the template has a free-text field, because the old system had no dose picker, because the upgrade was postponed. The fix is in the system, not in blaming prescribers.""",
"terms": [
{"t": "Lean", "d": "A management approach, rooted in the Toyota Production System, that delivers customer value with less waste through continuous improvement."},
{"t": "Value stream", "d": "All the steps that deliver a product or service to a customer, sorted into value-adding, necessary and waste."},
{"t": "Eight wastes (DOWNTIME)", "d": "Defects, overproduction, waiting, non-used talent, transportation, inventory, motion and extra processing."},
{"t": "PDSA cycle", "d": "Plan, Do, Study, Act: a small, testable improvement cycle associated with W. Edwards Deming."},
{"t": "Gemba", "d": "The place where the work is done; Lean managers go there to observe."},
],
"apply": "Go and see one process for 30 minutes. List every waste you observe using DOWNTIME. Choose one, and write a one-page PDSA plan: problem, change, prediction, measure, small test, and what you will do if it works or fails.",
"practice": [
{"task": "An office requires four signatures on every purchase under $100. Which waste is this, and what would you test?", "answer": "Extra processing (and waiting). Test one signature for purchases under $100 for a month and measure approval time and any misuse."},
{"task": "Why is overproduction often called the worst waste?", "answer": "Making too much or too early creates extra inventory, motion, transportation and waiting, and it hides problems such as defects and unreliable steps."},
{"task": "A manager announces a Lean program in the same meeting as job cuts. What is the likely effect on improvement, and why?", "answer": "Improvement will stall: people will stop suggesting changes if they believe improvements will cost them or coworkers their jobs."},
],
"quiz": [
{"q": "In Lean thinking, who defines value?", "choices": ["The finance department", "The customer", "The most senior manager", "The supplier"], "answer": 1, "explanation": "The first Lean principle defines value from the customer's point of view."},
{"q": "What does the S stand for in PDSA?", "choices": ["Standardize", "Study", "Schedule", "Sustain"], "answer": 1, "explanation": "Plan, Do, Study, Act; Deming preferred Study to the older Check."},
{"q": "Which is one of the eight wastes?", "choices": ["Training", "Waiting", "Customer feedback", "Planning"], "answer": 1, "explanation": "Waiting is the W in DOWNTIME: people or items idle between steps."},
],
"sources": [
["Lean Enterprise Institute", "https://www.lean.org/"],
["Institute for Healthcare Improvement: Plan-Do-Study-Act worksheet", "https://www.ihi.org/resources/tools/plan-do-study-act-pdsa-worksheet"],
["The W. Edwards Deming Institute: PDSA cycle", "https://deming.org/explore/pdsa/"],
],
},
{
"title": "Designing performance measures that fit the strategy",
"objective": "Design a small set of leading and lagging measures linked to strategy, balance financial and non-financial views, and spot measures that invite gaming.",
"content": """What gets measured shapes what people do. That is the power of measurement, and its danger. A well-designed set of measures points every team toward the strategy. A poorly designed set rewards behavior that looks good on a report and hurts the business.

Start from the strategy, not the data. The question is not "what can we measure?" but "what must go right for our strategy to work, and how would we know?" If the home health agency in Unit 1 wins on reliability and stable caregivers, its key measures should include missed visits and caregiver retention, not just visits per day.

Lagging and leading measures. Lagging measures report results after the fact: revenue, profit, customer churn, injury rate. They matter, but by the time they move, it is too late to act. Leading measures predict results and can be influenced now: sales calls booked, first-time-fix rate, training hours completed, safety near-misses reported. A good set pairs each important lagging result with one or two leading drivers.

The balanced scorecard. In a 1992 Harvard Business Review article, Robert Kaplan and David Norton argued that financial measures alone look backward and can push short-term thinking. Their balanced scorecard adds three more views:
- Customer: how do customers see us? (satisfaction, retention, on-time delivery)
- Internal process: what must we excel at? (cycle time, quality, cost per unit)
- Learning and growth: how do we keep improving? (skills, systems, engagement)
- Financial: how do we look to owners or funders? (margin, cash flow, cost per outcome)
The four views are linked in a cause-and-effect chain: capable people improve processes, better processes please customers, and pleased customers drive financial results.

Good measure design. For each measure, write a short definition sheet:
- Name and purpose: why it matters to the strategy.
- Exact definition and formula, including what counts and what does not.
- Data source and how often it is updated.
- Owner: who acts on it.
- Target and the basis for the target (past performance, benchmark, customer need).
Keep the set small: a team can actually manage about three to seven measures. A dashboard with forty measures is a report, not a management tool.

Goodhart's law and gaming. The economist Charles Goodhart observed a pattern often summarized as: when a measure becomes a target, it ceases to be a good measure. People find ways to hit the number without achieving the purpose. Examples:
- A call center measured on average call length rushes customers off the phone, so they call back.
- A school measured only on test pass rates focuses on students just below the pass line.
- A sales team measured on bookings offers discounts that destroy margin.
Defenses: pair measures that pull against each other (call length with first-call resolution; bookings with margin), watch for sudden jumps, talk with the people doing the work, and treat measures as signals for conversation, not as automatic triggers for reward or punishment.

Cascading goals. Company goals should connect to department and individual goals so people can see how their work contributes. Some organizations use objectives and key results (OKRs): an objective is a qualitative goal; key results are a few measurable outcomes that show progress. Whatever system you use, the test is the same: could a frontline employee explain how their daily work moves one of the organization's key measures?

Reviewing performance. A measure is only useful if someone looks at it and acts. Hold a short, regular review (weekly for leading measures, monthly or quarterly for lagging ones). For each measure off target, ask: what happened, why, and what will we try next? Keep the tone about learning. If reviews become blame sessions, people will start managing the numbers instead of the work.""",
"example": """Show me: a small scorecard for a regional auto repair chain that competes on "fixed right the first time" (illustrative).

Financial: gross margin per repair order (lagging); target 52%.
Customer: comebacks within 30 days, as a percentage of repairs (lagging); target under 3%. Paired with customer review score.
Internal process: first-time diagnosis accuracy (leading), checked by a lead technician on a sample of 20 jobs a week; target 95%.
Learning and growth: technicians with a current certification in the systems they repair (leading); target 90%.

Gaming check: if shops are rewarded only on margin, they may skip a needed test drive to save time, raising comebacks. Pairing margin with comebacks makes that trade-off visible.

Definition sheet for comebacks: a repeat visit within 30 days for the same complaint on the same vehicle. Excludes new, unrelated problems. Source: repair order system, weekly. Owner: each shop manager. Target based on last year's best-performing shop.""",
"terms": [
{"t": "Lagging measure", "d": "A result measured after the fact, such as profit or customer churn."},
{"t": "Leading measure", "d": "A predictor of future results that can be influenced now, such as first-time-fix rate."},
{"t": "Balanced scorecard", "d": "Kaplan and Norton's framework that adds customer, internal process, and learning and growth views to financial measures."},
{"t": "Goodhart's law", "d": "The pattern that when a measure becomes a target, people find ways to hit it that defeat its purpose."},
{"t": "Objectives and key results (OKRs)", "d": "A goal system pairing a qualitative objective with a few measurable key results."},
],
"apply": "Build a balanced scorecard for your team with one or two measures in each of the four views. Write a definition sheet for your most important measure, and name one way it could be gamed and the paired measure that would reveal it.",
"practice": [
{"task": "A warehouse is measured only on orders shipped per hour. Name a likely gaming behavior and a paired measure.", "answer": "Rushing picks and packing, causing errors and damage. Pair it with order accuracy or returns due to picking errors."},
{"task": "Classify: (a) customer renewals last year, (b) number of product demos given this week.", "answer": "(a) lagging; (b) leading."},
{"task": "Write a leading measure for a goal of reducing workplace injuries.", "answer": "Examples: near-misses reported per month, safety walk-throughs completed, or percentage of staff trained on the new lifting procedure."},
],
"quiz": [
{"q": "Which is a leading measure?", "choices": ["Last year's profit", "Customer churn last quarter", "Sales calls booked this week", "Annual injury rate"], "answer": 2, "explanation": "Leading measures predict future results and can be influenced now."},
{"q": "Kaplan and Norton's balanced scorecard adds which views to the financial view?", "choices": ["Customer, internal process, and learning and growth", "Marketing, legal and IT", "Competitors, suppliers and regulators", "Board, investors and lenders"], "answer": 0, "explanation": "The four views are financial, customer, internal process, and learning and growth."},
{"q": "A call center rewarded only for short calls sees more repeat calls. Which idea explains this?", "choices": ["Little's Law", "Goodhart's law", "The bullwhip effect", "Sunk cost"], "answer": 1, "explanation": "When a measure becomes a target, people hit the number in ways that defeat its purpose."},
],
"sources": [
["ICAEW: The balanced scorecard (Kaplan and Norton, 1992)", "https://www.icaew.com/technical/business/business-performance-management/balanced-scorecard"],
["Balanced Scorecard Institute", "https://balancedscorecard.org/"],
["U.S. Office of Personnel Management: Performance management", "https://www.opm.gov/policy-data-oversight/performance-management/"],
],
},
{
"title": "Budgeting and resource allocation",
"objective": "Build and read a budget, use a flexible budget to explain variances fairly, and allocate limited money, people and time using clear criteria.",
"content": """A budget is a plan written in money. It turns the strategy and operating plan into numbers so leaders can check whether the plan is affordable and track whether it is working. For an advanced manager, the budget is less about filling in a spreadsheet and more about making and defending choices.

Kinds of budgets.
- Operating budget: expected revenue and expenses for the year, usually by month.
- Capital budget: planned spending on long-term assets such as equipment, buildings and major software, usually justified with the NPV and payback tools from Unit 1.
- Cash budget: when cash will come in and go out, so the organization can plan borrowing or timing.

Ways to build a budget.
- Incremental: start from last year and adjust up or down. Fast, but it carries forward old habits and spending nobody questions.
- Zero-based: justify every line from zero each cycle. Thorough, but time-consuming; many organizations use it every few years or for selected areas.
- Activity-based: start from the volume of work expected (cases, orders, patients) and the cost per unit of work. This links the budget directly to operations.
Most organizations mix these. Whatever the method, write down the assumptions: volume, prices, wage rates, hiring dates. When results differ from the budget, the assumptions tell you why.

Variance analysis: compare fairly. A variance is the difference between budget and actual. A static budget compares actual results with the original plan regardless of volume. That can mislead: if volume falls, costs fall too, and a manager looks good for spending less without being more efficient. A flexible budget restates what costs should have been at the actual volume. Comparing actual costs with the flexible budget shows true efficiency; comparing the flexible budget with the static budget shows the effect of volume.
Label variances as favorable (better for profit than planned) or unfavorable (worse), and always ask why. A favorable variance can be bad news: underspending on maintenance or training may cost more later.

Resource allocation: the real decisions. Money is only one scarce resource. Managers also allocate people, equipment and their own attention. Useful practices:
- Tie allocation to strategy. Ask of every request: which strategic priority does this serve, and what measure will it move?
- Use clear criteria and a simple scoring grid: strategic fit, expected return, risk, urgency, and capacity to deliver. Score each request openly so choices are explainable.
- Fund the bottleneck. From Unit 2, spending at the constraint raises the output of the whole process; spending elsewhere may not.
- Stage big bets. Release money in stages tied to milestones, so a project that is not working can be stopped before all the money is spent.
- Keep a small reserve for surprises and opportunities rather than allocating every dollar in January.
- Stop things. The hardest and most valuable allocation decision is ending work that no longer fits. Every new priority needs time and money that must come from somewhere.

The politics of budgets. Budgets are where priorities become real, so they draw conflict. Some managers pad requests because they expect cuts; others spend everything by year end so their budget will not shrink ("use it or lose it"). Leaders reduce these games by explaining criteria openly, rewarding honest estimates, and allowing teams to keep part of the savings they find for improvement work.

Rolling forecasts. Because the world changes after January, many organizations add a rolling forecast: every month or quarter, they update the expected results for the next 12 to 18 months using the latest information. The annual budget stays as the commitment, and the forecast shows where things are actually heading, so managers can adjust spending and staffing early instead of discovering a gap in November.

Talking about the budget with your team. Share the parts that affect them: what is funded, what is not, and why. People accept a "no" more readily when they understand the criteria and see them applied fairly.""",
"example": """Show me: a flexible budget variance for packaging materials (illustrative).

Budget: 10,000 units at $4.00 of packaging per unit = $40,000 (static budget).
Actual: 9,000 units were produced, and packaging cost $38,700.

Static budget comparison: 40,000 - 38,700 = $1,300 favorable. It looks like good cost control.
Flexible budget: 9,000 units x $4.00 = $36,000 is what packaging should have cost at actual volume.
Spending variance: 38,700 - 36,000 = $2,700 unfavorable. Packaging cost per unit was actually 38,700 / 9,000 = $4.30, not $4.00.
Volume effect: 40,000 - 36,000 = $4,000 favorable, simply because fewer units were made.

Manager's reading: the team did not control costs better. Volume fell, and packaging cost 30 cents more per unit. Next question: why? A supplier price change, more damaged packaging, or a design change? The flexible budget points the conversation to the right issue.""",
"terms": [
{"t": "Operating budget", "d": "Planned revenue and expenses for a period, usually by month."},
{"t": "Capital budget", "d": "Planned spending on long-term assets such as equipment and buildings."},
{"t": "Flexible budget", "d": "A budget restated for the actual volume of activity, used to judge efficiency fairly."},
{"t": "Variance", "d": "The difference between budgeted and actual results, labeled favorable or unfavorable."},
{"t": "Zero-based budgeting", "d": "Building a budget by justifying every line from zero instead of adjusting last year's figures."},
],
"apply": "Take one budget line you control or know well. Write its key assumptions (volume, price, rate). If you have actual figures, calculate the static and flexible budget variances. Then build a five-criterion scoring grid and use it to rank three competing requests for your team's resources.",
"practice": [
{"task": "Budget: 2,000 service calls at $50 labor each. Actual: 2,400 calls, labor cost $115,200. Find the flexible budget and the spending variance.", "answer": "Flexible budget = 2,400 x 50 = $120,000. Spending variance = 120,000 - 115,200 = $4,800 favorable (actual $48 per call)."},
{"task": "Why might a favorable maintenance variance be bad news?", "answer": "Underspending on maintenance can lead to breakdowns, safety risks and larger repair costs later."},
{"task": "Name two ways leaders can reduce \"use it or lose it\" spending.", "answer": "Let teams keep part of verified savings for improvement work; judge budgets by criteria and results rather than last year's spending; allow approved carry-forward for planned projects."},
],
"quiz": [
{"q": "Budget: 5,000 units at $2 each = $10,000. Actual: 4,000 units cost $8,800. What is the flexible budget spending variance?", "choices": ["$1,200 favorable", "$800 unfavorable", "$2,000 favorable", "$800 favorable"], "answer": 1, "explanation": "Flexible budget = 4,000 x 2 = 8,000; actual 8,800 is $800 over, an unfavorable spending variance."},
{"q": "What is the main weakness of incremental budgeting?", "choices": ["It is too slow", "It carries forward past spending without questioning it", "It ignores volume entirely", "It requires NPV analysis"], "answer": 1, "explanation": "Starting from last year is fast but tends to preserve old habits and unexamined spending."},
{"q": "Why release money for a large project in stages?", "choices": ["To hide the total cost", "So a project that is not working can be stopped before all the money is spent", "Because accounting rules require it", "To avoid measuring results"], "answer": 1, "explanation": "Staged funding tied to milestones limits losses and forces regular review."},
],
"sources": [
["U.S. Small Business Administration: Manage your finances", "https://www.sba.gov/business-guide/manage-your-business/manage-your-finances"],
["U.S. Government Accountability Office: Cost Estimating and Assessment Guide", "https://www.gao.gov/products/gao-20-195g"],
["U.S. Securities and Exchange Commission: Beginners' Guide to Financial Statements", "https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements"],
],
},
],
}
