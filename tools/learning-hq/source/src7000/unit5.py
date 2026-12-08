import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('wk_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L

UNIT = {
"title": "Workplace Documents I: Levels 3 to 5",
"summary": "How the Workplace Documents test works, finding main ideas and details in memos and notices, following procedures, workplace vocabulary and acronyms, and applying clear policies.",
"lessons": [

L("How the Workplace Documents test works",
  "Describe the Workplace Documents test and use a fast, accurate routine for reading workplace texts and answering questions.",
  """
The test. Workplace Documents has 35 questions in 55 minutes (70 minutes in Spanish). Each question is based on a workplace text: emails, memos, notices, procedures, policies, job aids, contracts, safety data and regulations. You read to find information and to apply it, not to analyze literature.

How the levels grow.
- Level 3: short, simple documents in plain language. You find a stated detail or follow one clear step.
- Level 4: slightly longer documents. You find details that are stated but spread out, choose the correct step in a sequence, and figure out a word's meaning from context.
- Level 5: longer, more detailed documents with some jargon. You apply information to a described situation, and follow procedures with conditions ("if... then...").
- Level 6: dense documents such as policies and regulations. You apply them to new situations, figure out the reasons behind a rule, and infer unstated details.
- Level 7: complex documents with legal or technical language and ambiguity. You apply general principles to unusual situations and identify the best course of action.

A reading routine.
1. Skim the document's title and headings for 10 seconds: what kind of document is it and who is it for?
2. Read the question and know what you are looking for: a fact, a step, a meaning, or an action.
3. Scan for the part of the document that answers it (key words, numbers, headings).
4. Read that part carefully, including the sentences just before and after.
5. Choose the answer that matches what the document says, not what seems sensible at your own job.

The golden rule: answer from the document. Workplace questions tempt you to use your own experience. If the memo says returns need a manager's signature, that is the rule for the question, even if your store does it differently.

Pacing. About 1.5 minutes per question. Many documents have several questions; read the document once well, then answer all its questions.
""",
  """
Notice: "Starting Monday, March 4, the north parking lot will close for repaving. Employees should park in the east lot. The north lot will reopen on Friday, March 15." Question: Where should employees park on March 6? Scan for the dates: March 6 falls between March 4 and March 15, so the east lot.
""",
  [("Skim", "Read quickly for the general idea and structure."),
   ("Scan", "Search quickly for a specific word, number or heading."),
   ("Jargon", "Specialized words used in a field, such as PPE for personal protective equipment.")],
  "Collect three real workplace or school documents (a policy, a notice, a set of instructions). For each, write the purpose in one sentence and one rule a reader must follow.",
  [("How many questions and minutes are on Workplace Documents (English)?",
    ["35 questions in 55 minutes", "38 questions in 55 minutes", "34 questions in 55 minutes", "35 questions in 70 minutes"], 0,
    "Workplace Documents has 35 questions in 55 minutes; the Spanish version allows 70 minutes."),
   ("A memo's rule differs from how your own workplace does it. How should you answer?",
    ["Use your workplace's rule", "Use the rule in the memo", "Choose the safest-sounding answer", "Skip the question"], 1,
    "Questions are answered from the document given."),
   ("Which task is typical of level 6 and above?",
    ["Finding a date in a short notice", "Applying a policy to a situation it does not describe directly", "Reading a single-step instruction", "Copying a phone number"], 1,
    "Upper levels ask you to apply dense policies to new situations and infer the reasons behind rules.")],
  """
What "workplace literacy" means. Adult literacy research (for example, the international PIAAC survey of adult skills, reported in the U.S. by the National Center for Education Statistics) distinguishes simple location of information from integrating and evaluating information across texts. WorkKeys levels follow a similar path: from finding to applying to judging.

Plain language helps everyone. Federal plain language guidelines encourage short sentences, active voice, headings and lists. When documents are not written that way, readers must do more work. Practicing with dense documents (Unit 6) makes the clear ones easy.

Reading on screen. WorkKeys is usually taken online. Use the scroll bar and any highlighting tool the test offers, and keep your place by reading heading by heading.
""",
  [("Using the parking notice, can employees use the north lot on March 15?", "Yes. The notice says it reopens on Friday, March 15."),
   ("Name the five steps of the reading routine.", "Skim the title and headings; read the question; scan for the relevant part; read that part carefully with the sentences around it; choose the answer the document supports."),
   ("At roughly what pace should you work on Workplace Documents?", "About 1.5 minutes per question (55 ÷ 35 ≈ 1.6).")],
  [_h.ACT_TESTS, _h.ACT_EXAMINEE, ["NCES: Program for the International Assessment of Adult Competencies (PIAAC)", "https://nces.ed.gov/surveys/piaac/"]]),

L("Main ideas and details in memos, emails and notices (levels 3 and 4)",
  "Identify the main idea of a workplace message and locate stated details such as dates, times, people, amounts and actions.",
  """
The main idea is what the writer most wants the reader to know or do. In workplace messages it is usually in the subject line or the first sentence. Supporting details answer who, what, when, where, how and how much.

# Sample memo

To: All warehouse staff

From: Dana Ortiz, Operations Manager

Date: June 2

Subject: New badge scanners

Beginning Monday, June 9, all staff must scan their ID badges at the new scanners by the north and south doors when they start and end each shift. The old punch clock will be removed on June 6. If your badge does not scan, see your shift supervisor before starting work; do not let a coworker scan for you. Training sessions on the scanners will be held June 4 and June 5 at 7:00 a.m. and 3:00 p.m. in the break room. Questions? Call extension 214.

Main idea: staff must use new badge scanners at the start and end of each shift beginning June 9.
Details:
- Where: scanners at the north and south doors.
- When the punch clock goes away: June 6.
- What to do if a badge fails: see your shift supervisor before starting work.
- Training: June 4 and 5, 7:00 a.m. and 3:00 p.m., break room.

Finding details fast. Scan for the kind of detail the question needs: digits for dates and times, capital letters for names and places, words like "must" and "do not" for rules.

Level 4 details. At level 4 the detail may be stated in different words from the question, or you may need to put together two details (the punch clock is removed June 6, but scanners start June 9: what happens June 7 and 8? The memo does not say, and a level 5 or 6 question might ask what you should do about that gap, such as ask your supervisor).
""",
  """
Question: "An employee's badge will not scan at 6:55 a.m. What should the employee do?" The memo says to see the shift supervisor before starting work, and not to let a coworker scan for them. So: find the supervisor before starting work.
""",
  [("Main idea", "The most important point a writer wants the reader to understand or act on."),
   ("Supporting detail", "A fact that explains or adds to the main idea: who, what, when, where, how."),
   ("Subject line", "The title of an email or memo, often stating the main idea.")],
  "Rewrite a long email you received as a three-line summary: the main idea, the action you must take, and the deadline.",
  [("What is the main idea of the badge scanner memo?",
    ["Training sessions will be held in the break room", "Staff must scan badges at new scanners starting June 9", "The old punch clock is broken", "Extension 214 is the help line"], 1,
    "The memo's purpose is the new badge-scanning requirement starting June 9. The rest are details."),
   ("According to the memo, when will the old punch clock be removed?",
    ["June 2", "June 4", "June 6", "June 9"], 2, "The memo states the punch clock will be removed on June 6."),
   ("Which action does the memo forbid?",
    ["Attending training at 3:00 p.m.", "Letting a coworker scan your badge", "Calling extension 214", "Using the south door scanner"], 1,
    "The memo says not to let a coworker scan for you.")],
  """
How business writers structure messages. Business writing guides recommend putting the main point first (the "bottom line up front" style used in the military and many companies), then the details, then contact information. Knowing this structure tells you where to look.

Dates and deadlines. Notice the difference between "by June 9" (no later than) and "starting June 9" (on and after). Questions often hinge on such words.

The gap problem. Documents sometimes leave a gap, like the two days between the clock's removal and the scanners' start. Level 3 and 4 questions do not ask about gaps; higher levels might ask what the reader should do, and the best answer is usually to ask the person the memo names.
""",
  [("Where are the new scanners located?", "By the north and south doors."),
   ("Who should employees call with questions?", "Extension 214."),
   ("List all four training session times.", "June 4 at 7:00 a.m., June 4 at 3:00 p.m., June 5 at 7:00 a.m., June 5 at 3:00 p.m.")],
  [_h.PLAIN, _h.OWL]),

L("Following procedures and instructions (levels 3 to 5)",
  "Follow a written procedure in order, identify the correct next step, and apply steps that depend on conditions.",
  """
Procedures tell you how to do a task in order. They use numbered steps, verbs at the start of each step, and warnings or notes. Level 3 asks for a single step; level 4 asks which step comes before or after another; level 5 adds conditions and exceptions.

# Procedure: Closing the register

1. At closing time, print the end-of-day report from the register menu.
2. Count the cash in the drawer, leaving the $150 starting bank in the drawer.
3. Compare your cash total to the report's cash sales. If the difference is more than $5.00, recount. If it is still more than $5.00, write the amount on the discrepancy form and notify the manager on duty.
4. Place the cash (minus the starting bank), the report and any discrepancy form in a deposit bag and seal it.
5. Have the manager on duty witness and initial the seal.
6. Drop the sealed bag in the safe and record the bag number in the deposit log.

Note: Never leave an open drawer unattended. If you must step away, lock the drawer and take the key.

Sequence words. "Before," "after," "then," "once," and "until" tell you the order. Step 5 must happen before step 6: the bag is witnessed before it goes into the safe.

Conditions. Step 3 has a condition: IF the difference is more than $5.00 after a recount, THEN fill out the form and notify the manager. If the difference is $3.00, you do not fill out the form.

Warnings and notes apply throughout the procedure, not just to one step. The note about never leaving an open drawer applies whenever you are counting.

Level 5 situations. A level 5 question describes a situation and asks what to do next: "Your count is $7.25 short. You recount and are still $7.25 short. What should you do?" Answer: write $7.25 on the discrepancy form and notify the manager on duty (step 3).
""",
  """
Question: "After sealing the deposit bag, what is the next step?" Find "seal": step 4. The next step is step 5: have the manager on duty witness and initial the seal.
""",
  [("Procedure", "A set of steps that describes how to complete a task in order."),
   ("Condition", "An if-then rule inside a procedure that applies only in certain situations."),
   ("Note or warning", "A statement that applies throughout a procedure, often about safety or security.")],
  "Write a procedure for a task you know well, with numbered steps, at least one if-then condition and one warning. Ask someone to follow it exactly and note where they got confused.",
  [("According to the closing procedure, what should stay in the drawer?",
    ["All cash", "The $150 starting bank", "The end-of-day report", "The deposit log"], 1, "Step 2: leave the $150 starting bank in the drawer."),
   ("Your count is $3.50 over the report after one recount. What should you do?",
    ["Fill out the discrepancy form", "Notify the manager immediately", "Continue with step 4", "Start over from step 1"], 2,
    "The form and manager are needed only if the difference is more than $5.00. $3.50 is not, so continue to step 4."),
   ("What must happen before the bag goes in the safe?",
    ["The manager witnesses and initials the seal", "The bag number is recorded", "The starting bank is removed", "The drawer is unlocked"], 0,
    "Step 5, the manager's witness and initials, comes before step 6, dropping the bag in the safe.")],
  """
Why procedures are written so precisely. In regulated work (food service, health care, manufacturing, banking), procedures protect people and money and are often audited. Standard operating procedures (SOPs) are written so that anyone trained can perform the task the same way. Skipping or reordering steps can cause losses or injuries.

Reading conditions carefully. "More than $5.00" excludes exactly $5.00; "$5.00 or more" includes it. Level 5 and 6 questions test these boundaries.

Checklists. Many workplaces turn procedures into checklists. Research on checklists in surgery and aviation (popularized by Atul Gawande's work) shows they reduce errors in complex tasks. Following written steps exactly is a skill employers value.
""",
  [("Which step comes right after printing the end-of-day report?", "Step 2: count the cash, leaving the $150 starting bank."),
   ("You are exactly $5.00 short after a recount. Do you fill out the discrepancy form? Explain.", "No. The form is required only if the difference is MORE than $5.00. Exactly $5.00 is not more than $5.00."),
   ("You need to step away while counting. What does the procedure say to do?", "Lock the drawer and take the key; never leave an open drawer unattended.")],
  [_h.OSHA, _h.PLAIN]),

L("Workplace vocabulary, acronyms and jargon (levels 4 and 5)",
  "Use context to figure out unfamiliar words, acronyms and jargon in workplace documents.",
  """
Workplace documents are full of specialized words. You are not expected to know them all; you are expected to figure them out from context.

Context clues.
- Definition: the meaning is stated. "Wear PPE (personal protective equipment) in the cutting area."
- Example: examples show the meaning. "Report any near miss, such as a pallet that falls but injures no one."
- Restatement: the idea is said again in other words. "Inventory shrink, the loss of stock to theft, damage or error, rose 2% last year."
- Contrast: an opposite helps. "Unlike exempt employees, nonexempt employees are paid overtime."
- Logic of the sentence: what word would make sense? "The machine must be de-energized, with all power sources disconnected, before maintenance."

Acronyms are usually spelled out the first time they appear, then used alone. Find the first use. Common ones:
- SDS: Safety Data Sheet (information about a chemical's hazards).
- PPE: personal protective equipment.
- SOP: standard operating procedure.
- ETA: estimated time of arrival.
- PTO: paid time off.
- QA: quality assurance.
- LOTO: lockout/tagout (a procedure to keep machines turned off during maintenance).

Words with a workplace meaning. Some ordinary words have special meanings at work. "Expedite" means speed up; "backorder" means an item is out of stock and will ship later; "accrue" means build up over time (PTO accrues each pay period); "rescind" means cancel or take back.

Level 5. Words may have several meanings, and you must choose the meaning that fits the document. "Charge" can mean a price, an accusation, an electrical charge, or a responsibility ("the charge nurse"). Read the whole sentence and the topic of the document.
""",
  """
"All hazardous materials must be stored according to the SDS. Corrosives, such as acids and some cleaners, must be kept below eye level." From context, corrosives are substances like acids that can damage materials or skin, and the SDS tells you how to store each chemical.
""",
  [("Context clue", "Nearby words or sentences that help you figure out a word's meaning."),
   ("Acronym", "A word formed from the first letters of a phrase, such as SDS or PTO."),
   ("Accrue", "To build up over time, as paid time off does each pay period.")],
  "List ten acronyms or jargon words from a job you have or want. Write each meaning and a sentence that uses it correctly.",
  [("\"Orders placed after 2 p.m. will be expedited only if marked RUSH.\" What does expedited mean?",
    ["Canceled", "Sped up", "Delayed", "Returned"], 1, "Marking an order RUSH asks for faster handling, so expedited means sped up."),
   ("\"Employees accrue 4 hours of PTO per pay period.\" What does accrue mean here?",
    ["Lose", "Earn and build up over time", "Spend immediately", "Request"], 1, "PTO accumulates with each pay period, so accrue means build up."),
   ("\"The charge nurse assigns patients to each nurse at the start of the shift.\" In this sentence, charge means",
    ["A fee", "An accusation", "Being in charge (responsible)", "Electrical power"], 2, "The charge nurse is the nurse in charge, responsible for assignments.")],
  """
Why jargon exists. Specialized vocabulary lets experts communicate quickly and precisely. The cost is that newcomers can be confused. Good workplaces define jargon in training and in documents; good employees ask when unsure.

Building vocabulary efficiently. Learn word parts: "pre-" (before), "post-" (after), "re-" (again), "de-" (remove), "-able" (can be), "inter-" (between). "De-energize" means remove energy; "interdepartmental" means between departments.

Safety language. Safety documents use precise terms that matter: "shall" or "must" means required; "should" means recommended; "may" means allowed. OSHA's standards and Safety Data Sheets follow standard section headings, which helps you scan.
""",
  [("Using word parts, what does \"reinstate\" mean?", "To put back into a position or effect again (re- = again)."),
   ("In \"The item is on backorder,\" what is the status of the item?", "It is out of stock and will be shipped when it becomes available."),
   ("What is the difference between \"must\" and \"should\" in a policy?", "\"Must\" is required; \"should\" is recommended but not strictly required.")],
  [_h.OSHA, ["OSHA: Hazard Communication (Safety Data Sheets)", "https://www.osha.gov/hazcom"], _h.PLAIN]),

L("Policies: applying clear rules to situations (level 5)",
  "Read a workplace policy, identify who it applies to and when, and apply it correctly to a described situation.",
  """
Policies set rules for groups of people. To apply one, answer four questions: Who does it cover? What does it require or allow? When or under what conditions? What are the exceptions?

# Sample policy: Shift swaps

Hourly employees may swap scheduled shifts with another employee in the same job classification. Both employees must submit a signed Shift Swap Request to their supervisor at least 48 hours before the earlier of the two shifts. Swaps that would cause either employee to work more than 40 hours in the workweek require the department manager's approval, because they result in overtime. Employees in their first 90 days of employment may not swap shifts. Emergency swaps with less than 48 hours' notice may be approved by the supervisor on duty.

Apply it:
- Who: hourly employees in the same job classification; not employees in their first 90 days.
- What: submit a signed request to the supervisor.
- When: at least 48 hours before the earlier shift.
- Exceptions: overtime swaps need the department manager; emergencies with less notice can be approved by the supervisor on duty.

Situation: Jordan (cashier, employed 6 months) wants to swap a Saturday shift with Lee (cashier, employed 2 years). The request is turned in Wednesday morning for a Thursday shift and the Saturday shift. Neither goes over 40 hours. Is the swap allowed under the normal rule? The earlier shift is Thursday, less than 48 hours away, so the normal rule is not met. It could be approved only as an emergency swap by the supervisor on duty.

Common traps at level 5:
- Measuring the deadline from the wrong shift (it is the EARLIER of the two).
- Missing an exception (the 90-day rule).
- Confusing who approves what (supervisor vs department manager).
""",
  """
Situation: Two stockers want to swap shifts. One has worked 60 days. Can they swap? No. Employees in their first 90 days may not swap shifts, no matter how much notice they give.
""",
  [("Policy", "A written rule that tells a group of people what they must, may or may not do."),
   ("Exception", "A situation in which the general rule does not apply, or a different rule applies."),
   ("Job classification", "A category of jobs with similar duties and pay, such as cashier or stocker.")],
  "Read a real policy (school attendance, a store's return policy, a gym's cancellation policy). Write two situations, one that follows the policy and one that is an exception, and explain each.",
  [("Under the shift swap policy, who must approve a swap that gives one employee 44 hours that week?",
    ["The supervisor on duty", "The department manager", "Human resources", "No one; it is automatic"], 1,
    "Swaps that cause more than 40 hours require the department manager's approval."),
   ("A cook and a dishwasher want to swap shifts. What does the policy say?",
    ["They may swap with 48 hours' notice", "They cannot, because they are not in the same job classification", "Only the manager can approve it", "They may swap only in emergencies"], 1,
    "Swaps are allowed only between employees in the same job classification."),
   ("Two cashiers want to swap a Monday shift and a Friday shift. By when must they submit the request?",
    ["48 hours before Friday's shift", "48 hours before Monday's shift", "One week before Monday", "Any time before Friday"], 1,
    "The deadline is 48 hours before the earlier of the two shifts, which is Monday.")],
  """
Why policies explain reasons. The shift-swap policy says overtime swaps need approval "because they result in overtime." Reasons help readers apply rules to cases the policy did not foresee, which is the heart of level 6 (Unit 6).

Employment law context. Overtime rules in the policy reflect the federal Fair Labor Standards Act, which generally requires time-and-a-half pay for nonexempt employees over 40 hours in a workweek. You do not need to know the law for WorkKeys, but knowing why a rule exists makes it easier to remember.

Reading policies on the job. When a situation is not clearly covered, do not guess. Ask the person the policy names, and keep a written record of the answer.
""",
  [("An employee in week 10 of employment (70 days) wants to swap a shift with 5 days' notice. Allowed?", "No. Employees in their first 90 days may not swap shifts."),
   ("Two eligible cashiers submit a request 3 days ahead; one would work 38 hours and the other 40. Who approves?", "The supervisor, under the normal rule. Neither goes over 40 hours, so no manager approval is needed."),
   ("Why does the policy require the department manager to approve overtime swaps?", "Because overtime costs the company more (overtime pay), so a manager with budget responsibility must approve it.")],
  [["U.S. Department of Labor: overtime pay (FLSA)", "https://www.dol.gov/agencies/whd/overtime"], _h.PLAIN]),

]}
