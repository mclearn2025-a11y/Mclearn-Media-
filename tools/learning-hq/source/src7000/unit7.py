import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('wk_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L

UNIT = {
"title": "The Other WorkKeys Tests and Using Your Certificate",
"summary": "Trainers for Workplace Observation and Applied Technology, what Talent, Fit, Business Writing and Essential Skills are, how to use and share the NCRC, and a final review plan.",
"lessons": [

L("Workplace Observation trainer",
  "Describe the Workplace Observation test and practice noticing details, sequences, changes and problems in workplace procedures.",
  """
The test. ACT's Workplace Observation page describes a test of 35 items in 55 minutes, delivered online, scored at five levels (level 1 simplest, level 5 most complex). You watch short video scenarios of workplace procedures and answer questions about what you saw. Each scenario appears once, and once you answer an item you cannot go back to it. It does NOT count toward the NCRC.

What it measures. Paying attention to details, remembering steps in order, noticing when something changes or goes wrong, comparing a procedure with how it should be done, and drawing conclusions from what you observe. Higher levels involve longer, more complex scenarios with more details to track, and judging which deviation matters most.

How this trainer works. The real test uses video. This course cannot show ACT's videos, so its practice items describe a scenario in writing, as if you were watching. Read the scenario once, carefully, as if it will disappear, then answer. To build the real skill, cover the scenario after reading and answer from memory.

Observation habits that transfer.
- Know what you are watching for: the purpose of the procedure and its steps.
- Track the sequence: first, next, then, finally. Mentally number the steps.
- Notice the who, what, where and how much: who did each step, which tool or setting, what quantity.
- Compare against the standard: if a job aid is shown first, watch for any step skipped, done out of order, or done differently.
- Watch for safety: gloves, guards, glasses, lifting technique, spills, blocked exits.
- Note changes: what was different the second time a task was done?

Memory techniques. Chunk steps into groups ("prep, do, clean up"), say steps silently as you watch, and link numbers to something memorable. On test day, answer each question before the next scenario, because you cannot return.
""",
  """
Scenario (written): A lab technician puts on gloves, labels three sample tubes A, B and C, pipettes 5 mL of solution into tube A and tube C, and 10 mL into tube B. She caps tubes A and B, places all three in the rack, and records the times. Question: Which tube was left uncapped? Tube C. Question: Which tube received a different volume? Tube B, with 10 mL.
""",
  [("Sequence", "The order in which steps happen."),
   ("Deviation", "A difference between how a procedure was done and how it should be done."),
   ("Chunking", "Grouping several pieces of information into one unit so it is easier to remember.")],
  "Watch someone do a routine task (making coffee, checking out a customer, changing a tire, or a how-to video). Afterward, write every step in order from memory, then rewatch and check what you missed.",
  [("How many items and minutes does ACT list for Workplace Observation?",
    ["35 items in 55 minutes", "34 items in 55 minutes", "38 items in 60 minutes", "50 items in 45 minutes"], 0,
    "ACT's Workplace Observation page lists 35 items in 55 minutes."),
   ("Why is it important to answer as you go on Workplace Observation?",
    ["Questions get easier at the end", "Each scenario appears once and you cannot go back to answered items", "The test is untimed", "Answers are shown after each item"], 1,
    "Scenarios are shown once, and answered items cannot be revisited, so give each your best answer before moving on."),
   ("Does a Workplace Observation score count toward the NCRC?",
    ["Yes, it replaces Graphic Literacy", "Yes, it is required for Platinum", "No, the NCRC uses only Applied Math, Graphic Literacy and Workplace Documents", "Only for health care jobs"], 2,
    "The NCRC is based on the three core tests. Workplace Observation is a separate WorkKeys assessment.")],
  """
Why employers use observation tests. Many jobs require watching and learning procedures: manufacturing, health care, food service, logistics, inspection. Errors often come from missed details or steps done out of order. A worker who notices that a guard was left off or a label was skipped prevents injuries and defects.

Attention and memory research. Working memory can hold only a few items at once. Experts handle more by chunking and by knowing the procedure's structure, so they notice what is unusual. That is why studying a job aid before watching makes observation easier.

Inspection skills. Quality inspectors use checklists and compare work against a standard. Practicing with checklists, as in Unit 5's procedures lesson, builds the comparison habit Workplace Observation rewards.
""",
  [("Read: \"A cook washes his hands, puts on gloves, slices tomatoes, answers the phone, then goes back to slicing onions without changing gloves.\" What food-safety problem did you observe?", "He touched the phone and then handled food without washing his hands and changing gloves."),
   ("Name three things to track while watching a procedure.", "Any three of: the sequence of steps; who did each step; tools and settings; quantities; safety equipment and practices; deviations from the standard; changes between repetitions."),
   ("Explain chunking with an example from a job.", "Grouping steps into phases, such as setup (gather tools, check guard), operation (load, run, unload) and cleanup (power off, wipe, log), makes a 9-step task three chunks to remember.")],
  [_h.ACT_OBS, _h.ACT_TESTS, _h.OSHA]),

L("Applied Technology trainer",
  "Reason about basic electrical, mechanical, fluid and thermal systems to troubleshoot workplace problems.",
  """
The test. Applied Technology is a WorkKeys test of problem-solving with technology: electricity, mechanics, fluid dynamics and thermodynamics. Questions describe equipment and a problem and ask what is happening or what to try. You do not need advanced math or memorized formulas; you need sound reasoning about how systems work. It does not count toward the NCRC. ACT's page (checked 2026-12-10) lists 34 questions in 55 minutes online or 45 minutes on paper, scored at four levels, 3 (least complex) to 6 (most complex); each level expects the basic principles of all four areas.

Electricity basics.
- A circuit needs a complete loop from the power source through the load and back. An open circuit (a break, an open switch, a blown fuse) stops current.
- Series: one path; if one bulb fails, all go out. Parallel: separate paths; if one fails, the others stay on.
- Ohm's law: voltage = current × resistance (V = I × R). More resistance means less current at the same voltage.
- Fuses and breakers protect circuits from too much current. A breaker that trips repeatedly signals a short or overload.

Mechanics basics.
- Levers trade force for distance: a longer handle needs less force.
- Gears: a small gear driving a large gear turns the large one slower with more torque; meshed gears turn in opposite directions.
- Pulleys: more supporting rope segments means less force to lift a load, but you pull more rope.
- Friction causes heat and wear; lubrication reduces it.

Fluid basics.
- Fluids flow from high pressure to low pressure.
- A clog or kink reduces flow downstream and raises pressure upstream.
- Narrower pipes increase speed for the same flow; pumps add pressure.
- Hydraulic systems multiply force: a small piston pushing a large piston lifts heavy loads.

Thermal basics.
- Heat flows from hot to cold.
- Insulation slows heat flow; conductors such as metal speed it.
- Most materials expand when heated and contract when cooled.
- A thermostat turns heating or cooling on and off around a set point.

Troubleshooting routine. 1) What should happen? 2) What is happening instead? 3) What changed or what is the simplest cause? 4) Test one thing at a time, starting with the easiest and safest check (is it plugged in? is the breaker on? is the filter clogged?).
""",
  """
A string of lights wired in series goes completely dark. In a series circuit, one failed bulb opens the whole loop, so check each bulb (or the fuse) for the break. If the lights were wired in parallel, only the failed bulb would go out.
""",
  [("Open circuit", "A circuit with a break in it, so current cannot flow."),
   ("Torque", "Turning force, such as the force a wrench applies to a bolt."),
   ("Pressure", "Force spread over an area; fluids move from high to low pressure.")],
  "Pick a device at home (a lamp, a bicycle, a faucet, a fridge). Explain in writing how it works using this lesson's ideas, and list three things that could go wrong and how you would check each.",
  [("In a parallel circuit with three bulbs, one bulb burns out. What happens to the others?",
    ["They all go out", "They stay lit", "They get dimmer and then go out", "They flicker"], 1, "In parallel, each bulb has its own path, so the others stay lit."),
   ("A small gear drives a larger gear. Compared with the small gear, the large gear turns",
    ["Faster with less torque", "Slower with more torque", "At the same speed", "In the same direction"], 1, "A larger driven gear turns slower and with more torque, in the opposite direction."),
   ("Water pressure is high just before a valve and low just after it, and flow is weak. What is the most likely cause?",
    ["The pump is too strong", "The valve is partly closed or clogged", "The pipe is too wide", "The water is too cold"], 1, "A restriction raises pressure upstream and lowers flow downstream.")],
  """
Ohm's law in practice. A 120-volt heater drawing 10 amps has a resistance of 120 ÷ 10 = 12 ohms. Power (watts) = volts × amps = 1,200 W. If a circuit breaker is rated 15 amps, two such heaters (20 amps) on one circuit will trip it. This is why overloaded power strips are dangerous.

Mechanical advantage. A lever with the effort 3 times farther from the pivot than the load lets 1 pound of effort balance 3 pounds of load. A pulley system with 4 supporting rope segments lets you lift 200 pounds with about 50 pounds of force, ignoring friction, while pulling 4 feet of rope for every foot the load rises.

Safety first. Real troubleshooting of electrical, pressurized or hot systems requires training and lockout/tagout. On the test and on the job, the safe first step (de-energize, depressurize, let cool) is often part of the right answer.
""",
  [("A 120-volt device draws 5 amps. What is its power use?", "P = V × I = 120 × 5 = 600 watts."),
   ("A room heater's thermostat is set to 68°F, but the room stays at 60°F and the heater never turns on. List two things to check, simplest first.", "Check that the heater has power (plugged in, breaker on), then check the thermostat setting and its batteries or wiring. Then check the heater's own switch or fuse."),
   ("Why does a metal lid stuck on a glass jar loosen after running it under hot water?", "The metal lid expands more than the glass when heated, which loosens its grip.")],
  [_h.OS_PHYS, ["U.S. Department of Energy: Energy Saver (how home systems work)", "https://www.energy.gov/energysaver/energy-saver"], _h.OSHA, _h.ACT_TESTS]),

L("Talent, Fit, Business Writing and Essential Skills",
  "Explain what the remaining WorkKeys assessments measure, how to approach each honestly, and which ones you can prepare for.",
  """
Talent. A questionnaire about work-related behaviors, such as discipline, teamwork, customer orientation and managerial potential. Third-party guides describe it as about 165 statements in roughly 30 to 35 minutes, where you agree or disagree with each. There are no right answers. Employers use it to see how your style fits a role.

Fit. A questionnaire about your interests and work values, used to compare you with the interests and values typical of different jobs. Third-party guides describe it as about 100 items in roughly 15 to 20 minutes. Again, there are no right answers.

How to approach Talent and Fit.
- Answer honestly and consistently. These questionnaires often include similar statements in different words; trying to guess the "best" answer can produce an inconsistent, less useful profile.
- Think about your behavior at work or school, not at home.
- Do not overthink; your first honest reaction is usually best.
- You cannot "study" for them. Reflecting on your strengths and the kind of work you enjoy is the useful preparation.

Business Writing. ACT's examinee page (checked 2026-12-10) lists Business Writing as an online test: 1 prompt, 30 minutes. You read a work-related situation and write an original response. A holistic score from 1 to 5 (0 for a blank, off-topic or inappropriate response) is used for matching job requirements, and five analytic scores give feedback: development of content; organization and focus; word choice, tone and style; grammar, usage and word form; and spelling, punctuation and capitalization. Not every test site offers it, so ask yours. To prepare, practice a clear structure: purpose first, supporting points with specific details, a closing action, all in correct, professional English. This course's Written-response practice includes two Business Writing prompts with a scoring guide.

Essential Skills. ACT also lists WorkKeys Essential Skills on its assessments page. Read ACT's current description for its format and purpose before preparing.

What matters most. Many employers look only at the NCRC. Prepare for the extra tests only if a specific employer or program asks for them.
""",
  """
A Talent-style statement: "I like to finish one task before starting another." An honest test taker who juggles tasks well and enjoys variety disagrees. Trying to sound "organized" by agreeing, while answering other items in a multitasking way, creates an inconsistent profile.
""",
  [("Questionnaire", "A set of statements or questions about you, with no right or wrong answers."),
   ("Work values", "What you care about in a job, such as security, independence or helping others."),
   ("Consistency", "Answering similar statements in similar ways, which makes a profile believable.")],
  "Write a one-paragraph description of your work style: how you handle deadlines, teamwork, customers and stress. Then list two jobs that fit that style, using O*NET's interest profiler or a counselor's help.",
  [("How should you approach the Talent assessment?",
    ["Pick the answer that sounds most impressive", "Answer honestly and consistently about how you behave at work", "Skip statements you do not like", "Agree with every statement"], 1,
    "There are no right answers. Honest, consistent responses give the most useful profile."),
   ("Which WorkKeys assessment asks you to write an original response to one workplace prompt in 30 minutes?",
    ["Applied Math", "Business Writing", "Workplace Documents", "Graphic Literacy"], 1,
    "ACT lists Business Writing as an online test with 1 prompt and 30 minutes, scored at levels 1 to 5."),
   ("What does the Fit assessment measure?",
    ["Math skill", "Reading speed", "Interests and work values", "Typing accuracy"], 2, "Fit compares your interests and values with those typical of different jobs.")],
  """
Why employers use behavior and interest measures. Industrial and organizational psychology research shows that skills tests predict job performance, and that measures of conscientiousness and job fit can add to that prediction and to job satisfaction. Responsible employers use them as one input among many and must make sure they are job-related.

Self-knowledge pays off. Free tools such as the O*NET Interest Profiler (from the U.S. Department of Labor) help you match your interests to careers. Knowing your interests makes interviews easier too: you can explain why you want the job.

Business writing as a lifelong skill. Whether or not you take the Business Writing test, short, clear workplace writing (emails, incident reports, shift notes) is valued in nearly every job. Purdue OWL's workplace writing pages are a good free start.
""",
  [("Name the two WorkKeys questionnaires with no right answers.", "Talent and Fit."),
   ("Why might trying to give the \"best\" answers on Talent backfire?", "It can produce inconsistent answers across similar statements and a profile that does not reflect how you actually work."),
   ("Write a three-sentence workplace email asking your supervisor to swap a shift.", "Example: Hi Ms. Lee, I would like to swap my Friday 2-10 shift with Sam Ortiz's Saturday 2-10 shift. Sam has agreed, and neither of us will go over 40 hours. Could you approve the swap by Wednesday? Thank you, Jordan.")],
  [_h.ACT_TESTS, _h.ONET, ["O*NET Interest Profiler (My Next Move)", "https://www.mynextmove.org/explore/ip"], _h.OWL]),

L("Using your NCRC: résumés, applications, credit and retesting",
  "Use your WorkKeys scores and certificate in job and school applications, and plan a retest when needed.",
  """
On your résumé. List the certificate under Certifications or Licenses: "ACT WorkKeys National Career Readiness Certificate (NCRC), Gold, 2026." If your level scores are strong, you may add them: "Applied Math 6, Graphic Literacy 5, Workplace Documents 6." Use the exact name and level on your certificate.

In applications and interviews. If a posting asks for an NCRC level, state your level clearly. In an interview, connect your skills to the job: "My Graphic Literacy level 6 means I can read production charts and dashboards and spot problems."

Verifying and sharing. ACT provides digital access to certificates so employers can confirm them. Follow ACT's certificate site to share or verify yours. Never alter a certificate or claim a level you did not earn; employers can check.

College credit. The American Council on Education (ACE) has made credit recommendations for the NCRC, and some community colleges award credit or waive placement for certain levels. Each college decides, so ask the registrar or the workforce program office.

When to retest. Retest if your certificate level is below what a job or program requires, or if a single low score holds your certificate down. You only need to retest the test you want to raise. Ask your test site about ACT's retest rules, waiting periods and fees.

A retest plan.
1. Look at the level you earned and the next level's skills in this course.
2. Study those lessons and practice 20 to 30 questions a day in that test.
3. Take a timed practice test until your estimate is at least one level above the target.
4. Schedule the retest.

Other uses. Some states use WorkKeys scores in graduation pathways or career and technical education. Workforce programs may require a certificate for training funds. Check with your school counselor or American Job Center.
""",
  """
Résumé entry:
Certifications
ACT WorkKeys National Career Readiness Certificate (NCRC), Silver, 2026
Applied Math 5 · Graphic Literacy 4 · Workplace Documents 5
""",
  [("Credential", "A certificate, license or degree that shows a verified skill or qualification."),
   ("Verification", "An employer's confirmation, through the issuer, that a credential is real."),
   ("Retest", "Taking a test again to try to earn a higher score.")],
  "Update your résumé with a Certifications section (add your NCRC when you earn it). Write one interview sentence connecting each of the three NCRC skills to a job you want.",
  [("Your certificate is Silver because of one level-4 score. A job requires Gold. What should you do?",
    ["Retake all three tests", "Retake only the test with the level-4 score after studying its level 5 skills", "List Gold on your résumé", "Give up on the job"], 1,
    "Only the lowest score holds the certificate down. Study and retake that one test."),
   ("Who decides whether a college awards credit for an NCRC?",
    ["ACT", "The college", "The employer", "The state's department of labor"], 1, "ACE recommends credit, but each college decides."),
   ("Which is the most professional way to list the certificate?",
    ["WorkKeys passed", "ACT WorkKeys National Career Readiness Certificate (NCRC), Gold, 2026", "Gold medal in WorkKeys", "NCRC 5/5/5 approx."], 1,
    "Use the certificate's exact name, level and year.")],
  """
Stackable credentials. Workforce systems talk about "stackable" credentials: a foundational certificate such as the NCRC, then industry certifications (such as OSHA 10, forklift, CNA or IT certifications), then degrees. Each makes the next easier and shows employers a path of growth.

Career pathways. Free tools such as CareerOneStop (U.S. Department of Labor) list training, credentials and wages for occupations in your area. Combine them with your NCRC level to plan your next step.

Honesty and verification. Misrepresenting credentials can lead to firing, even years later. Employers increasingly verify credentials digitally. Accurate listings protect you.
""",
  [("Write a résumé line for a Platinum certificate earned in 2027.", "ACT WorkKeys National Career Readiness Certificate (NCRC), Platinum, 2027."),
   ("Name two places to ask about college credit or training funds tied to the NCRC.", "The college registrar or workforce program office; your local American Job Center or school counselor."),
   ("List the four steps of a retest plan.", "Check your level and the next level's skills; study those lessons with daily practice; take timed practice until your estimate is a level above the target; schedule the retest.")],
  [_h.ACT_NCRC, _h.ACT_NCRC_FAQ, _h.CAREER, ["American Council on Education: college credit recommendations (Learning Evaluations)", "https://www.acenet.edu/"]]),

L("Final review and full-length practice",
  "Review the key skills of all three NCRC tests, take a full-length timed practice exam, and use the results to finish preparing.",
  """
The week before the test.
- Day 1: take the full-length timed practice exam in this course (Applied Math 34 in 55 minutes, Graphic Literacy 38 in 55, Workplace Documents 35 in 55). Take breaks between sections, as you could on the real tests.
- Day 2: review every miss and read the level estimate for each test. Note any test below your target.
- Days 3 to 5: practice your weakest test daily (20 to 30 questions), and reread the lessons for the levels you missed.
- Day 6: a half-length timed exam or 20 mixed questions. Light review only.
- Day 7: rest. Check your ID, the test site address and start time.

Key skills checklist.
Applied Math:
- Choose operations from the situation; handle remainders correctly.
- Convert fractions, decimals and percents; percent change and successive discounts.
- Convert units, including square and cubic units and metric.
- Area, perimeter, volume; unit prices and best deals; finding errors and unknowns.
Graphic Literacy:
- Read titles, labels, units and notes first.
- Read tables, bar, line and pie graphs, flowcharts, floor plans and maps.
- Compare graphics, spot trends, and judge which conclusions are supported.
- Make decisions with conditions: eliminate, then compare.
Workplace Documents:
- Main idea and details; follow procedures and conditions.
- Vocabulary from context; acronyms.
- Apply policies to new situations using wording and purpose.
- Legal and technical signal words; inference without overreach; resolve conflicts (specific, newer, higher authority, safety).

Reading your practice results. After the timed exam, the results page shows how many questions you got right at each level (3 to 7) on each test and a rough level estimate, plus a certificate estimate based on your lowest test. Use it to decide where to spend your last week. It is a McLearn study estimate, not an ACT score.
""",
  """
Practice results: Applied Math right at levels 3 to 5 but 2 of 7 at level 6; Graphic Literacy right through level 6; Workplace Documents 4 of 7 at level 5. Estimates: Applied Math 5, Graphic Literacy 6, Workplace Documents 4. Certificate estimate: Silver. Last-week focus: Workplace Documents (Unit 5 lesson 5 on policies and Unit 6 lesson 1), then Applied Math level 6 (Unit 3 lessons 4 and 5).
""",
  [("Full-length practice", "A timed practice exam with the real number of questions and time limits."),
   ("Level estimate", "This course's rough estimate of your WorkKeys level from your right answers at each level."),
   ("Taper", "Lightening your study in the last day or two so you arrive rested.")],
  "Take the full-length timed practice exam in this course. Write your level estimate for each test, your certificate estimate, and the two lessons you will review before test day.",
  [("Your practice estimates are 6, 6 and 5. What certificate does this suggest, and where should you focus?",
    ["Platinum; no focus needed", "Gold; focus on the test at level 5", "Silver; focus on all three", "Gold; focus on the tests at level 6"], 1,
    "The lowest estimate (5) suggests Gold. Raising that test to 6 would suggest Platinum."),
   ("What should you do the day before the test?",
    ["Take two full-length exams", "Rest and check your ID, test site and start time", "Learn new topics", "Stay up late reviewing"], 1,
    "A taper helps you arrive rested. Practical checks prevent test-day problems."),
   ("On Graphic Literacy, what should you read before answering any question?",
    ["The answer choices", "The title, labels, units and notes", "Only the largest number", "The last question"], 1,
    "Reading the title, labels, units and notes first prevents most graphic-reading errors.")],
  """
The testing effect. Taking practice tests is itself one of the most effective ways to learn, more effective than rereading notes. Full-length timed practice also builds stamina for 55-minute sections and shows you how your pace holds up late in a test.

Reviewing errors well. For each miss, write the type (skill gap, misread, careless, time pressure) and the fix. Patterns matter more than single misses: five misread questions mean you need to slow down on reading the question, not study more math.

After the test. Your results usually arrive through your test site or ACT's online system. If your certificate is lower than you need, use Unit 7's retest plan. If it is where you want it, add it to your résumé the same day.
""",
  [("List the three NCRC tests with their question counts and time limits.", "Applied Math: 34 questions, 55 minutes. Graphic Literacy: 38 questions, 55 minutes. Workplace Documents: 35 questions, 55 minutes."),
   ("Name four error types to use when reviewing practice tests.", "Skill gap, misread question, careless mistake, time pressure."),
   ("Your practice estimates are 4, 7 and 6. What certificate would that suggest, and what is the single most valuable next step?", "Silver. Raise the level-4 test (study its level 5 skills), because the lowest score sets the certificate.")],
  [_h.ACT_EXAMINEE, _h.ACT_NCRC, ["Learning Scientists: retrieval practice", "https://www.learningscientists.org/retrieval-practice"]]),

]}
