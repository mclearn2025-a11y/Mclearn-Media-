import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('cs_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L; H = _h

UNIT = {
"title": "Reasoning, judgment and public safety tests",
"summary": "Deductive and inductive reasoning, information ordering, situational judgment and customer service, ethics and confidentiality in public service, and what police, fire and corrections entry tests include beyond the written exam.",
"lessons": [

L("Deductive reasoning: applying rules and definitions",
  "Apply a given rule, definition or law to facts and reach the only conclusion the rule allows.",
  """
Deductive reasoning means starting from a general rule and applying it to a specific case. Police, corrections, court, eligibility and inspector tests use it heavily, because the job is applying laws, regulations and policies to real situations. A typical item gives a definition (often a made-up law written for the test) and a short scenario, and asks which conclusion follows.

Treat the rule as the whole world. The test's rule may differ from your state's real law. That's on purpose: the item checks whether you apply the rule given, not what you know. If the test defines "burglary" as entering a building at night with intent to steal, then entering in daytime is not burglary on that test, whatever your state says.

Break the definition into elements. Most legal-style definitions are lists of required elements:
"A person commits CRIMINAL TRESPASS when he or she (1) knowingly (2) enters or remains (3) in a building (4) without permission of the owner."
For a person to be guilty, every element must be met. If even one is missing, the answer is no.

Run each element against the facts:
- Knowingly: did the person know they lacked permission? A sign, a warning or a locked door suggests yes.
- Enters or remains: either one is enough (that's an "or").
- Building: a fenced yard may not count, if the rule says building.
- Without permission: a tenant or invited guest has permission, unless it was withdrawn.

Choosing between similar offenses. Many items give two or three definitions and ask which one best fits. Match the distinguishing element: theft versus robbery usually turns on force or threat; robbery versus burglary turns on whether there was a person confronted or a building entered. Look for the element that one definition has and the others don't.

Syllogisms and if-then logic. Some tests use general logic:
- "All licensed inspectors completed the course. Ana is a licensed inspector. Therefore Ana completed the course." Valid.
- "All licensed inspectors completed the course. Ben completed the course. Therefore Ben is a licensed inspector." Not valid: others may have completed the course too.
- "If the alarm sounds, the doors lock. The doors are not locked. Therefore the alarm did not sound." Valid (the contrapositive).
- "If the alarm sounds, the doors lock. The alarm did not sound. Therefore the doors are not locked." Not valid: something else could lock them.
Memorize the two valid forms (affirming the "if" part, and denying the "then" part) and the two invalid ones (affirming the "then," denying the "if").

"Must be true" versus "could be true." Read the question stem. "Which MUST be true?" needs a conclusion that follows in every case. "Which COULD be true?" needs one that doesn't contradict the facts. "Which CANNOT be true?" needs a contradiction.

Exam routine:
1. Read the rule; number its elements.
2. Read the facts; tick each element met.
3. Answer what the question asks (must, could, best fits).
4. Don't add facts. If the scenario doesn't say the person knew, don't assume it.

On the job, deductive reasoning keeps decisions fair: everyone is measured against the same written rule, and anyone reviewing the decision can see why it was made.
""",
  """
Rule (for this test only): "A person commits UNAUTHORIZED USE OF A VEHICLE when he or she takes, operates or rides in a vehicle without the owner's consent."
Facts: Tom borrowed his neighbor's truck with permission to drive to the store. He then drove it to another city for two days without asking.
Elements: takes, operates or rides in (yes, he operated it); a vehicle (yes); without consent: consent covered the store trip only, so the long trip was outside it. Conclusion: under this rule, the two-day trip fits unauthorized use.
""",
  [("Deductive reasoning", "Applying a general rule to a specific case to reach a conclusion that must follow."),
   ("Element", "One required part of a definition; all elements must be met."),
   ("Contrapositive", "From 'if A then B,' the valid conclusion 'if not B, then not A.'")],
  "Find a short rule from your workplace, school or city code (for example, the definition of a 'disorderly' tenant or an 'eligible' applicant). Break it into numbered elements and write three cases: one that meets every element and two that each fail one.",
  [("A rule says: 'If a permit is approved, a sticker is issued.' No sticker was issued. What follows?",
    ["The permit was not approved", "The permit was approved", "A sticker will be issued later", "Nothing can be concluded"], 0,
    "Denying the 'then' part (no sticker) validly denies the 'if' part (not approved)."),
   ("On a test, a definition of an offense differs from your state's real law. Which should you use?",
    ["The definition the test gives", "Your state's real law", "Whichever is stricter", "The federal law"], 0,
    "Deductive items test applying the rule given."),
   ("All shift leads have keys. Kim has keys. What can you conclude?",
    ["Nothing for certain about whether Kim is a shift lead", "Kim is a shift lead", "Kim is not a shift lead", "All key holders are shift leads"], 0,
    "Others may also have keys; affirming the 'then' part is not valid.")],
  [("Rule: 'A permit is required for any fence over 6 feet tall.' A resident builds a 6-foot fence. Is a permit required?", "No. Only fences OVER 6 feet need a permit; exactly 6 feet does not."),
   ("Name the missing element: 'Theft is knowingly taking property of another with intent to keep it.' A man takes a coworker's umbrella by mistake, thinking it's his.", "Knowingly / intent: he did not know it belonged to another, so the definition is not met.")],
  [H.POST_GUIDE, H.NYCS_HOW]),

L("Inductive reasoning and information ordering",
  "Find the rule behind a pattern or set of cases, and put events or steps in the correct order.",
  """
Inductive reasoning is the reverse of deductive: you look at specific cases and work out the general rule or pattern. Information ordering asks you to follow rules or clues to put things in order. Public safety tests use both, and so do many state reasoning sections, because investigators, dispatchers and planners spend their days finding patterns and sequencing events.

Inductive items. Typical formats:
- Crime or incident patterns: a table of incidents with dates, times, places and methods. "Based on the pattern, when and where is the next incident most likely?" Look for what repeats: day of the week, time window, type of location, method.
- Number and letter series: 3, 7, 15, 31, ? (each term doubles and adds 1, so 63). Check differences first (4, 8, 16: doubling), then ratios, then alternating patterns.
- Grouping: four items share a rule, and one doesn't belong.
- Statements: "Three of these residents have something in common the fourth lacks."

A method for patterns:
1. Line up the cases. Read across each feature (time, place, day) separately.
2. Note what is always true, usually true and never true.
3. Choose the answer that fits all or most cases and makes the fewest new assumptions.
4. Beware the single strong detail. One dramatic case doesn't set a pattern; four ordinary ones do.

Example: car break-ins on Tue 10 p.m. (Lot B), Thu 11 p.m. (Lot B), Tue 10:30 p.m. (Lot C), Thu 10:15 p.m. (Lot B). Pattern: Tuesdays and Thursdays, 10 to 11 p.m., mostly Lot B. Best prediction: next Tuesday or Thursday, 10 to 11 p.m., Lot B.

Information ordering. Formats include:
- Procedure order: steps of a written procedure in mixed order; choose the correct sequence or "what comes third."
- Clue ordering: "Ana arrived before Ben. Carl arrived after Ben but before Dee. Who arrived third?" Draw a line and place people as you read: Ana, Ben, Carl, Dee; third is Carl.
- Rule-based ordering: "Respond to calls in this priority: injury, then fire risk, then property damage, then noise. Within the same priority, respond in the order received." You're given five calls and asked which to answer second.

Ordering tips:
- Write it down. A quick line diagram or numbered list beats holding six clues in your head.
- Start with the strongest clue: one that fixes a position ("Dee was last") or links two people directly.
- Watch "immediately before" versus "before." "Immediately" means next to.
- Check every clue against your final order before answering.

Spatial and map orientation (some police and fire tests). You may get a street map and be asked the shortest legal route, or which direction you face after turns. Rules: follow one-way arrows; turning right from north points you east; two rights make you face the opposite direction. Trace with your finger and say each turn.

Flexibility versus speed. Some tests include "selective attention" or "flexibility of closure" items (finding a shape hidden in a pattern). Practice is the only preparation; the best approach is steady scanning in one direction.

Don't overreach. The best answer on a pattern question is supported by the data. "The suspect lives near Lot B" may be true, but nothing in the data shows it.
""",
  """
Calls arrive: (1) 9:02 noise complaint; (2) 9:04 car crash, no injuries; (3) 9:05 smoke from a garage; (4) 9:06 fall with injury; (5) 9:07 second noise complaint. Policy order: injury, fire risk, property damage, noise; ties by time received.
Order: injury first (call 4), then fire risk (call 3), then property damage (call 2), then noise in time order (calls 1 and 5). The second call answered is call 3.
""",
  [("Inductive reasoning", "Finding a general rule or pattern from specific cases."),
   ("Information ordering", "Arranging steps, events or items correctly by following rules or clues."),
   ("Series", "A list of numbers or letters that follows a rule, such as 2, 4, 8, 16.")],
  "Track one pattern in your own life for a week (when your bus is late, when a store is busiest). Write the pattern you see, how confident you are, and one prediction. Check the prediction the next week.",
  [("What comes next: 5, 8, 14, 26, ?",
    ["50", "38", "52", "44"], 0,
    "Each step adds a doubling amount (3, 6, 12, then 24): 26 + 24 = 50."),
   ("Ana finished before Ben. Carl finished after Ben. Dee finished before Ana. Who finished first?",
    ["Dee", "Ana", "Ben", "Carl"], 0,
    "Order: Dee, Ana, Ben, Carl."),
   ("Thefts happened Mon 2 p.m. (Park A), Wed 2:30 p.m. (Park A), Mon 1:45 p.m. (Park A) and Wed 2:15 p.m. (Park B). When is the next theft most likely?",
    ["Monday or Wednesday early afternoon, most likely Park A", "Saturday night at Park B", "Any day in the morning", "Friday at noon at Park C"], 0,
    "The cases share Monday/Wednesday, about 1:45 to 2:30 p.m., mostly Park A.")],
  [("Facing north, you turn right, then right again, then left. Which way are you facing?", "North → east → south → east. You face east."),
   ("Which one doesn't belong: 16, 25, 36, 48, 64?", "48. The others are perfect squares (4², 5², 6², 8²).")],
  [H.POST_GUIDE]),

L("Situational judgment and customer service",
  "Choose the most effective and the least effective responses to workplace situations using public-service values.",
  """
Situational judgment tests (SJTs) describe a work situation and ask what you would do, or which response is most and least effective. Federal USA Hire assessments, the Postal Service entry assessments, many state and city tests and nearly all public safety exams include them. There is no memorized fact to recall; the questions measure whether you choose the responses good public employees choose.

What effective answers usually have in common:
1. Safety first. If anyone could be hurt, protecting people comes before paperwork, speed or convenience.
2. Follow policy and the chain of command. Use the procedure; if it doesn't cover the case, ask your supervisor. Don't invent your own rules, and don't skip levels without a reason (except to report wrongdoing or danger).
3. Act, don't avoid. Ignoring a problem, hoping it goes away, or waiting for someone else is rarely best.
4. Address problems directly and respectfully first. With a coworker conflict, talk privately with the person before going to a supervisor, unless the issue is serious (safety, harassment, theft).
5. Serve the public fairly. Treat everyone with the same courtesy and rules, whoever they are.
6. Take ownership. Admit your own mistake, fix it and tell your supervisor; don't hide it or blame others.
7. Be honest. Never falsify records, even small ones, even if asked.
8. Keep confidences. Share private information only with people who are authorized.

Less effective and least effective answers often:
- Break a rule "to help" a customer, such as skipping a required step.
- React emotionally: arguing, threatening, mocking.
- Do nothing, or pass the problem to someone else without telling anyone.
- Go over the supervisor's head for a minor issue, or gossip.
- Promise things you can't deliver.

Customer service under stress. Many items involve an upset member of the public. A good sequence:
1. Stay calm and listen without interrupting.
2. Acknowledge the feeling ("I understand this delay is frustrating").
3. Explain what you can do and what the rule is, in plain words.
4. Offer the next step: a form, a supervisor, a time frame, a phone number.
5. Follow through, and document if required.
If a person becomes threatening, safety comes first: follow the agency's safety procedure and get help.

Reading the item. Note whether the question asks for the MOST effective, the LEAST effective, or what you would MOST likely and LEAST likely do. Each option should be judged on its own. Two options can both be reasonable; choose the better one, usually the one that solves the problem at the right level with the least harm.

Rating formats. Some SJTs ask you to rate each response (for example, 1 very ineffective to 5 very effective). Use the full scale; a clearly wrong response deserves a 1, not a polite 3.

Be consistent and honest about yourself. Personality-style items ("I prefer to work alone") are often mixed with judgment items. Answer as you really are at your best; extreme or inconsistent answers can count against you.

Practice: for each practice scenario in this course, explain why the best answer beats the second-best. That habit is what raises SJT scores.
""",
  """
Situation: A resident at the permit counter says the website told her no appointment was needed, but office policy now requires one. She has taken time off work and is upset.
Most effective: apologize for the confusion, explain the current rule, check whether a same-day slot or a drop-off option exists, and report the outdated website to your supervisor.
Least effective: tell her the website isn't your problem and call the next person. Also weak: serving her anyway against policy without asking a supervisor, because it treats other residents unequally.
""",
  [("Situational judgment test (SJT)", "A test that asks you to choose effective responses to realistic work situations."),
   ("Chain of command", "The order of authority in an organization; problems usually go to your direct supervisor first."),
   ("De-escalation", "Calming a tense situation through listening, acknowledgment and clear next steps.")],
  "Write three hard situations you've faced at work, school or volunteering. For each, list four responses and rank them from most to least effective using the eight principles. Explain your top choice in two sentences.",
  [("A coworker often leaves 15 minutes early, leaving you with extra work. What is usually the BEST first step?",
    ["Talk with the coworker privately and politely about it", "Report the coworker to the department head immediately", "Leave early yourself to make it fair", "Complain about it to other coworkers"], 0,
    "For a minor issue, address it directly and respectfully before escalating."),
   ("You discover you entered the wrong date on a filed report yesterday. What should you do?",
    ["Correct it following procedure and tell your supervisor", "Leave it, since no one noticed", "Change it quietly without telling anyone", "Wait to see if someone complains"], 0,
    "Taking ownership and correcting the record properly is the most effective response."),
   ("A member of the public asks you to skip a required ID check because they're in a hurry. What is best?",
    ["Politely explain the requirement and help them complete it quickly", "Skip the check to give good service", "Tell them to come back another day without explanation", "Ask a coworker to do it so it isn't your decision"], 0,
    "Follow the rule courteously and help within it; equal treatment matters.")],
  [("Why is 'do nothing and wait' rarely the best answer on an SJT?", "Because public jobs expect you to act within your role: fix what you can, follow policy and tell the right person."),
   ("When is it appropriate to go above your supervisor?", "When the issue involves safety, illegal activity, harassment or wrongdoing by the supervisor, or when policy names another channel.")],
  [H.OPM_HIRE, H.USPS_EXAMS]),

L("Ethics, confidentiality and working in public service",
  "Recognize ethical issues in public jobs, including conflicts of interest, gifts, confidentiality, fairness and reporting wrongdoing, and choose the correct action.",
  """
Public employees are held to higher standards than most workers because they use public money and power on behalf of everyone. Civil service tests, oral boards and background investigations all look for good ethical judgment. This lesson covers the issues that appear most.

The public trust. The core idea is simple: a public job is a public trust. You may not use your position for private gain, and you must treat members of the public impartially. Federal employees follow standards of ethical conduct set by the U.S. Office of Government Ethics; states and cities have their own ethics codes and boards. The details differ, but the principles match.

Conflicts of interest. A conflict exists when your private interest could influence, or look like it influences, your official work. Examples: inspecting your cousin's restaurant, reviewing a contract bid from a company you own stock in, processing your neighbor's permit ahead of others. The right response is usually to disclose the conflict to your supervisor and step away (recuse) from the decision. The appearance of a conflict matters too.

Gifts. Most public employers limit gifts from people who do business with the agency. Some allow only items of very small value; some ban all gifts from certain sources. Cash is almost never allowed. When offered a gift, the safe steps are: politely decline or check the rule, and report it if your agency requires. On tests, accepting a gift in return for speed or a favor is always wrong.

Confidentiality. Public agencies hold private information: tax data, health records, criminal records, children's records, home addresses. Rules include federal laws such as HIPAA (health information) and FERPA (student records), and state privacy laws. Practical rules:
- Access only the records you need for your job, even if your login can open more.
- Share only with people authorized to receive it, after verifying identity.
- Don't discuss cases in public places or on social media.
- Secure paper and screens; lock your computer when you step away.
At the same time, many government records are public under open-records laws (such as the federal Freedom of Information Act and state public records laws). The test answer is usually: follow the agency's procedure for records requests, rather than releasing or refusing on your own.

Fairness and nondiscrimination. Public services must be provided equally. Federal and state laws forbid discrimination based on race, color, religion, sex, national origin, age, disability and other protected traits. Treat everyone by the same rules, provide reasonable accommodations and language access when policy calls for it, and never let personal feelings shape a decision.

Political activity. Many public employees face limits on political activity at work. Federal employees are covered by the Hatch Act; many states have similar laws. The safe rule: no campaigning, fundraising or political messages on duty, in uniform, or with government resources.

Reporting wrongdoing. If you see fraud, waste, abuse, theft or danger, report it through the proper channel: your supervisor, an inspector general, an ethics office or a hotline. Whistleblower laws protect many employees who report in good faith. Covering for a coworker's misconduct is a serious ethical failure, and on tests it is never the best answer.

Use of resources. Government cars, phones, computers, supplies and time are for official use. Small personal use may be allowed by policy; using them for a side business never is.

How tests frame ethics. Most items are clear once you name the issue: conflict, gift, confidentiality, fairness, honesty, resources or reporting. Ask, "Would I be comfortable if this decision were on the front page of the newspaper and in my file?" The best answer passes that test.
""",
  """
Situation: Jamal reviews business license applications. His brother-in-law's application arrives, and his brother-in-law asks him to "move it to the top."
Issue: conflict of interest (family) plus a request for special treatment. Best action: tell his supervisor about the relationship, ask that someone else handle the application, and politely tell his brother-in-law he can't be involved. Least effective: processing it quickly "since it's complete anyway," because the appearance of favoritism remains.
""",
  [("Conflict of interest", "A situation in which a private interest could influence, or seem to influence, official duties."),
   ("Recuse", "To step away from a decision because of a conflict of interest."),
   ("Whistleblower", "An employee who reports fraud, waste, abuse or danger through proper channels.")],
  "Look up the ethics code for your state or city government (search '[your state] ethics commission'). Write down its rule on gifts and on conflicts of interest, and one example of each that could happen in a job you want.",
  [("A contractor whose bid you are reviewing offers you sports tickets. What should you do?",
    ["Decline and follow your agency's rule for reporting the offer", "Accept them if the bid is already the lowest", "Accept and give them to a friend", "Accept and review the bid faster"], 0,
    "Gifts from people doing business with your agency are restricted; decline and report as required."),
   ("You can open any resident's tax file with your login. A friend asks you to check a neighbor's income. What is correct?",
    ["Refuse, because you may access records only for your official work", "Check it, since you have access", "Check it but don't print anything", "Ask the neighbor's permission first, then check"], 0,
    "Access is limited to job needs, regardless of what your login can open."),
   ("You see a coworker taking agency supplies home for a side business. What is the BEST response?",
    ["Report it through the proper channel, such as your supervisor or the inspector general", "Ignore it to avoid trouble", "Take some supplies too", "Warn the coworker and keep it secret"], 0,
    "Misuse of public resources should be reported through proper channels.")],
  [("Name the ethical issue: a clerk processes her own sister's permit.", "Conflict of interest; she should disclose it and let someone else handle it."),
   ("Is a written public records request something a clerk should refuse on their own?", "No. The clerk should follow the agency's records-request procedure, which decides what is released or withheld.")],
  [["U.S. Office of Government Ethics", "https://www.oge.gov/"], ["U.S. Office of Special Counsel: the Hatch Act", "https://osc.gov/Services/Pages/HatchAct.aspx"], ["FOIA.gov: how public records requests work", "https://www.foia.gov/"], H.EEOC]),

L("Police, fire and corrections entry tests",
  "Describe the parts of typical police, firefighter and corrections officer hiring processes, and plan preparation for each part.",
  """
Public safety jobs use the longest hiring processes in government. The written test is only the first step. Knowing every step helps you plan months ahead.

The usual steps (order varies):
1. Application and minimum qualifications: age range (often 21 for police, though some agencies hire at 18 or 20), high school diploma or GED, a valid driver's license, U.S. citizenship or legal work status (rules vary), and no disqualifying criminal history.
2. Written exam.
3. Physical ability test.
4. Oral board or structured interview.
5. Background investigation, including a detailed personal history form, reference checks, credit and driving records, and sometimes a polygraph.
6. Psychological evaluation and medical exam, usually after a conditional job offer.
7. Academy training and certification.

Police written tests. Many departments use a statewide or commercial test. In California, for example, the Commission on Peace Officer Standards and Training (POST) offers the PELLETB. POST's applicant FAQ describes it as a multiple-choice and fill-in-the-blank test of reading and writing ability with a time limit of 2¼ hours, covering spelling, vocabulary, clarity and reading comprehension. POST removed the CLOZE reading sub-test effective January 1, 2025, and limits retaking to once in any 30-day period. New Jersey's Civil Service Commission gives a Law Enforcement Examination (LEE) for many local and state titles. Other states and cities use other tests that add reasoning, memory, judgment and report writing. The units of this course cover those skills.

POST certification. Every state has a Peace Officer Standards and Training agency (names vary) that sets academy requirements and certifies officers. You generally can't work as a sworn officer until you complete an approved academy and earn certification. Corrections officers often have a separate certification track.

Firefighter tests. Written tests cover reading, math, mechanical reasoning, judgment and sometimes spatial skills. The best-known physical test is the Candidate Physical Ability Test (CPAT), developed by the International Association of Fire Fighters and the International Association of Fire Chiefs and used by many departments. Departments that use it describe eight events done in order (stair climb, hose drag, equipment carry, ladder raise and extension, forcible entry, search, rescue drag, and ceiling breach and pull) wearing a 50-pound vest (with 25 more pounds of weight added for the stair climb), with an 85-foot walk between events and a total time limit of 10 minutes 20 seconds. Many fire departments also require EMT certification at hire or within a set time (unit 7).

Corrections officer tests. These often measure reading, writing, judgment, observation and following procedures, sometimes with a state-specific exam. Physical standards are usually less demanding than police or fire, but still exist in many places.

Preparing for the physical test:
- Get the agency's exact standards and video if available; train for those events, not general fitness.
- Build cardio (stairs, intervals), grip strength and core.
- Train with a weighted vest only after building a base, and get medical clearance if needed.
- Practice the events' movements safely, and pace yourself; most failures come from early burnout.

Preparing for the background check:
- Be completely honest. Most disqualifications come from lies or omissions, not from the original problem.
- Gather documents early: addresses for the last 10 years (or the period asked), jobs, references, school records, driving record.
- Clean up your social media; investigators look.

Oral boards are covered in unit 7.

A realistic timeline: from application to academy often takes several months. Apply to more than one department, and keep training and studying while you wait.
""",
  """
Carlos applies to a city police department and a county sheriff's office in California. Both use the PELLETB, so one strong score can serve both if the agencies accept it (he checks each one's rule). He studies spelling, vocabulary, clarity and reading comprehension with units 2 and 3 of this course, trains three days a week for the physical test, and fills out his personal history form honestly, including a speeding ticket from five years ago.
""",
  [("POST", "Peace Officer Standards and Training: the state agency that sets standards for and certifies law enforcement officers."),
   ("PELLETB", "California POST's entry-level law enforcement test of reading and writing ability."),
   ("CPAT", "The Candidate Physical Ability Test used by many fire departments: eight events in order within 10 minutes 20 seconds.")],
  "Choose one police, fire or corrections agency near you. Find its hiring steps on its official site and write a plan with a target date for each step, plus your weekly physical training and study schedule.",
  [("According to California POST, which sections are on the PELLETB?",
    ["Spelling, vocabulary, clarity and reading comprehension", "Algebra, geometry and statistics", "State law, traffic codes and firearms", "Typing, filing and coding"], 0,
    "POST lists spelling, vocabulary, clarity and reading comprehension; the CLOZE sub-test was removed in 2025."),
   ("What is the total time limit departments give for the CPAT?",
    ["10 minutes 20 seconds", "5 minutes", "30 minutes", "There is no time limit"], 0,
    "The CPAT is pass/fail with a 10:20 total time limit."),
   ("In a background investigation, what most often disqualifies candidates?",
    ["Lies or omissions on the personal history forms", "Having a speeding ticket years ago that they disclosed", "Asking questions about the process", "Applying to more than one agency"], 0,
    "Honesty is the key; dishonesty is a leading cause of disqualification.")],
  [("List the usual steps of a police hiring process in order.", "Application, written exam, physical test, oral board, background investigation, conditional offer with psychological and medical exams, academy."),
   ("Why should you train for the agency's specific physical events?", "Because the test measures specific tasks and pacing; general fitness alone may not prepare you for the events and time limits.")],
  [H.POST_CA, H.POST_GUIDE, H.NJCSC, ["International Association of Fire Fighters (IAFF): CPAT information", "https://www.iaff.org/cpat/"]]),

]}
