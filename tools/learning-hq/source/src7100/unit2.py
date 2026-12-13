import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('cs_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L; H = _h

UNIT = {
"title": "Reading and written material",
"summary": "Understanding and interpreting written material the way civil service tests ask for it: answering only from the passage, finding main ideas and details, applying rules and procedures, and preparing clear written material.",
"lessons": [

L("Understanding written material: answer only from the passage",
  "Answer reading questions using only what a passage states or clearly supports, and avoid the traps that come from outside knowledge.",
  """
Almost every civil service written test includes reading. New York State calls it "understanding and interpreting written material," and its exam descriptions say something that is true of almost every government reading test: base your answers only on what the passage says, not on what you happen to know about the topic. That one rule explains most wrong answers.

Why the rule matters. Government work runs on written rules: policies, laws, procedures, memos. An employee who follows what the rule actually says, instead of what they think it should say, makes fewer costly mistakes. Reading questions test exactly that habit.

The four kinds of reading questions you will meet:
1. Stated detail: "According to the passage, when must the form be filed?" The answer is in the text, often in different words.
2. Main idea: "Which best states the main point of the passage?" The answer covers the whole passage, not one sentence.
3. Inference: "The passage suggests that..." The answer is not written word for word, but it must follow from the text with no extra assumptions.
4. Application: "Based on the policy, what should the clerk do in this case?" You apply the passage's rule to a new situation.

A reliable method:
1. Read the question first, so you know what to look for.
2. Read the passage once, steadily. Notice the topic sentence, numbers, dates, conditions (if, unless, only, except) and lists.
3. Before you look at the choices, say the answer in your own words.
4. Find the choice that matches your answer, then check it against the exact sentence in the passage.
5. Eliminate choices that are true in real life but not stated, that go further than the passage, or that twist a detail.

Common traps:
- The outside-knowledge trap. A choice sounds correct because it is true in general. If the passage doesn't say it or support it, it is wrong for this question.
- The too-far trap. The passage says "many applicants," and a choice says "all applicants." Strong words such as always, never, all, only and must are fine only when the passage uses them.
- The half-right trap. The first half of a choice matches the passage, and the second half changes it. Read every word of a choice.
- The swapped-detail trap. The right numbers or names appear, but attached to the wrong thing, for example the 10-day deadline that belongs to appeals, offered as the deadline for applications.
- The reversed cause trap. The passage says A leads to B; the choice says B leads to A.

Qualifier words carry meaning. "Unless," "except," "only if" and "at least" often decide the answer. When a policy says "Requests must be submitted at least 5 business days before the event, unless the event is an emergency," a request submitted 2 days before an emergency event is acceptable.

Timing. Reading questions take longer than clerical ones. On a mixed test, do not reread a whole passage for every question. For a detail question, scan for a key word from the question (a date, a form number, a name) and read the sentences around it.

Practice approach for this unit: for each practice passage, underline the qualifier words before you look at the questions. Then, for every wrong answer you choose, write which trap caught you. Within a week you will see your own pattern, and that pattern is what to fix.
""",
  """
Passage: "Employees who work more than 40 hours in a workweek are paid overtime. Overtime must be approved in advance by a supervisor, except when an employee is held over because a replacement has not arrived."
Question: Jo was held over 2 hours because the night clerk was late. She did not get approval in advance. Is the overtime allowed?
Method: the rule says advance approval is required, except when held over because a replacement has not arrived. Jo's case fits the exception, so yes, as long as the hours push her past 40 for the week. A choice that says "No, all overtime needs advance approval" ignores the word except.
""",
  [("Stated detail", "A fact the passage gives directly, often in different words in the answer choice."),
   ("Inference", "A conclusion that must follow from the passage without adding outside facts."),
   ("Qualifier", "A word such as unless, except, only or at least that limits or changes a rule.")],
  "Take any one-page public notice (a library policy, a parking rule, a bill insert). Underline every qualifier word, then write two questions about it, one stated detail and one application, with answers.",
  [("On a civil service reading test, what should your answers be based on?",
    ["Only what the passage states or clearly supports", "What you know about the topic from work", "What most people believe is true", "The longest answer choice"], 0,
    "Government reading questions ask you to answer only from the passage."),
   ("A passage says 'many requests are approved within a week.' Which answer choice goes too far?",
    ["All requests are approved within a week", "Some requests are approved within a week", "Requests can be approved within a week", "A number of requests are approved within a week"], 0,
    "'All' goes beyond 'many.'"),
   ("Which word in a rule most often creates an exception you must notice?",
    ["Unless", "The", "Department", "Form"], 0,
    "'Unless' (like except and only if) changes when a rule applies.")],
  [("A rule says forms are due 'no later than 5 business days after the hearing.' The hearing is on a Monday, with no holidays that week or the next. What is the last day?", "The following Monday (business days: Tue, Wed, Thu, Fri, Mon)."),
   ("Write the name of the trap: the passage says 'the fee may be waived for seniors,' and a choice says 'seniors never pay the fee.'", "The too-far trap: 'may be waived' does not mean 'never pay.'")],
  [H.NYCS_HOW, H.PLAIN]),

L("Main idea, details and inference",
  "Identify the main idea of a passage, separate supporting details from the main point, and draw only the inferences the text supports.",
  """
Civil service passages are usually short: a paragraph or two from a policy, a training manual, a report or a public notice. Three question types come from them again and again: main idea, supporting detail, and inference.

Main idea. The main idea is what the whole passage is about and what it says about it. A good main-idea answer has two parts: the topic (for example, "the new records retention schedule") and the point ("shortens how long routine emails must be kept"). Wrong choices are usually:
- Too narrow: one detail from the passage, such as one example or one date.
- Too broad: a statement about the whole subject that the passage never covers, such as "Government records are important."
- Off target: a point that is mentioned but isn't what the passage is about.
Test each choice by asking: could this be the title of the whole passage?

Where main ideas hide. In many government passages the main idea is the first sentence. But watch for a turn: "Some managers believe X. However, a review of last year's data shows Y." The main idea is Y, after the turn word (however, but, yet, in fact, nevertheless).

Supporting details. Details are examples, numbers, reasons and steps that back up the main idea. Detail questions ask what the passage says, so scan for the key word and read around it. Pay attention to which detail goes with which item. In a passage that compares two programs, it is easy to give one program's deadline to the other.

Inference. An inference is a conclusion the passage supports but doesn't state. On a test, a valid inference must be almost certain from the text. Use a two-step check:
1. Find the sentence or sentences that support the choice.
2. Ask whether you had to add any outside fact to reach it. If yes, it is not a valid inference.

Example: "Since the office began offering online appointments, walk-in wait times have dropped by half." A safe inference is that some people who used to walk in now book online. An unsafe one is that online appointments are better than walk-ins, or that the office will end walk-in service; the passage says neither.

Tone and purpose questions. Some tests ask why a passage was written: to instruct, to warn, to explain a change, to persuade. Look at the verbs. "Employees must" and "do not" instruct; "beginning July 1" announces a change; "studies show" and "we recommend" persuade.

Vocabulary in context. A reading question may ask what a word means "as used in the passage." The common meaning may be wrong. In "the agency will waive the fee," waive means set aside, not wave a hand. Replace the word with each choice and see which keeps the sentence's meaning.

Speed tip. If a set has several questions about one passage, answer the detail questions first (they are quick to check), then main idea, then inference. By then you know the passage well.

Building the skill outside the test. Read government notices you already receive (a utility bill insert, a school district letter, a city news release). After each, say the main idea in one sentence and name one detail and one inference. Ten minutes a day for two weeks builds the habit.
""",
  """
Passage: "The county will replace paper parking permits with license-plate registration on March 1. Residents will register their plates online or at the clerk's office. Enforcement officers will scan plates instead of checking windshields. Paper permits issued before March 1 remain valid until they expire."
Main idea: the county is switching from paper permits to plate registration. Too narrow: "Officers will scan plates." Too broad: "Parking rules are changing everywhere." Valid inference: a resident with a paper permit expiring in June does not need to register before June. Invalid inference: "Paper permits caused too many tickets." Nothing says why the change was made.
""",
  [("Main idea", "The topic of a passage plus what the passage says about it."),
   ("Supporting detail", "A fact, example, number or reason that backs up the main idea."),
   ("Turn word", "A word such as however or but that often signals the writer's real point.")],
  "Pick a short government news release. Write its main idea in one sentence, list two supporting details, and write one valid and one invalid inference with a reason for each.",
  [("A main-idea choice that names only one example from the passage is usually wrong because it is",
    ["too narrow", "too broad", "an inference", "a turn word"], 0,
    "A single detail is too narrow to be the main idea."),
   ("In 'Some staff prefer paper forms. However, the audit found online forms cut errors by 30 percent,' where is the main point?",
    ["After 'However': online forms cut errors", "In the first sentence about paper", "In the word 'staff'", "Nowhere; there is no point"], 0,
    "The turn word 'however' introduces the writer's main point."),
   ("Which test shows that a choice is NOT a valid inference?",
    ["You had to add an outside fact to reach it", "It uses a word from the passage", "It is shorter than the other choices", "It is about the same topic"], 0,
    "A valid inference follows from the passage alone.")],
  [("Passage: 'Applications received after 5 p.m. Friday are processed the next week.' Is it a valid inference that an application received at 6 p.m. Friday is processed the next week?", "Yes. It follows directly from the stated rule."),
   ("Same passage: is it valid to infer that the office is closed on weekends?", "No. The passage doesn't say so; that would add an outside assumption.")],
  [H.NYCS_HOW, H.PLAIN, H.OWL]),

L("Rules, policies and procedures: applying them to cases",
  "Apply a written rule, policy or procedure to a specific case, including conditions, exceptions and steps in order.",
  """
Many government reading questions give you a rule and a situation, and ask what should happen. Police, corrections, eligibility and clerical exams all use this format, because applying written rules correctly is the core of the job. The skill is close to deductive reasoning (unit 6), but the focus here is reading the rule precisely.

Break the rule into parts. Most rules have four kinds of parts:
- Who it covers: "full-time employees," "applicants over 18," "vehicles with commercial plates."
- What it requires or allows: "must submit Form 12," "may receive a fee waiver."
- When or under what conditions: "within 10 days," "if the request is in writing."
- Exceptions: "except during a declared emergency," "unless the supervisor approves."

Turn the rule into a quick checklist, then run the case through it one line at a time. If the case fails any required condition, the rule does not apply, or the request is denied, depending on the question.

Watch these words:
- And versus or. "Applicants must be 18 and hold a driver's license" needs both. "Proof of address may be a utility bill or a lease" needs only one.
- Must, shall, will versus may, should. Must and shall are required. May is allowed but not required. Should is a recommendation.
- Before, after, within, no later than. Count carefully. "Within 30 days of hire" includes day 30 in most rules. "Business days" skip weekends and holidays.
- At least versus more than. At least 21 includes 21. More than 21 starts at 22.

Procedures in order. Questions often ask, "What is the NEXT step?" or "What should the officer do FIRST?" Read the procedure as a numbered list, even if it's written as a paragraph, and find where the case is now. A common wrong choice is a later step that sounds important (for example, filing the report before securing the scene).

Conflicts between rules. Sometimes a passage gives a general rule and a specific rule. The specific rule usually controls the case it describes. "All visitors must sign in. Contractors on the approved list sign in at the loading dock instead of the lobby." A contractor on the list signs in at the loading dock.

Missing information. If the passage doesn't give enough information to decide, a choice such as "it cannot be determined from the passage" may be right, but choose it only after checking. Test writers include it both as a correct answer and as a trap.

A worked rule. "A parking ticket may be appealed within 21 days of issue. Appeals must be made in writing. Late appeals are accepted only if the driver was hospitalized during the appeal period." Checklist: (1) within 21 days? (2) in writing? (3) if late, was the driver hospitalized? A driver who calls on day 10 fails condition 2. A driver who writes on day 25 after a hospital stay meets the exception.

Exam habit. When you get a rule-application question wrong, write down which part of the rule you missed: who, what, when or the exception. Most people miss the same part again and again until they name it.
""",
  """
Policy: "Employees may take up to 3 days of bereavement leave for the death of an immediate family member (spouse, child, parent, sibling). Leave must be taken within 30 days of the death. Supervisors may approve 2 more days when travel of over 300 miles is needed."
Case: Rosa's grandmother died. She asks for 3 days. Checklist: who is covered? Immediate family is defined as spouse, child, parent or sibling, and a grandparent is not on the list. So this policy does not cover her request; she would need to use other leave. Many test-takers choose "approved" because 3 days is within the limit and miss the definition.
""",
  [("Condition", "A part of a rule that must be true for the rule to apply."),
   ("Exception", "A stated case in which the general rule does not apply."),
   ("Business day", "A working day, usually Monday to Friday, not counting holidays.")],
  "Find a written procedure at your work, school or a government website (for example, how to request a public record). Rewrite it as a numbered checklist with who, what, when and exceptions. Then invent one case that passes and one that fails.",
  [("A rule says applicants 'must be at least 21 and have a valid license.' A 21-year-old with an expired license applies. What is the result?",
    ["Not eligible, because both conditions must be met", "Eligible, because the age condition is met", "Eligible if the license expired recently", "It cannot be determined"], 0,
    "'And' means both conditions are required; the license condition fails."),
   ("In a written rule, which word makes an action optional rather than required?",
    ["May", "Must", "Shall", "Will"], 0,
    "'May' allows an action; must, shall and will require it."),
   ("A general rule says all visitors sign in at the lobby; a specific rule says approved contractors sign in at the loading dock. Where does an approved contractor sign in?",
    ["At the loading dock", "At the lobby", "At both places", "Contractors don't sign in"], 0,
    "The specific rule controls the case it describes.")],
  [("'Requests must be filed more than 10 days before the event.' Is a request filed exactly 10 days before acceptable?", "No. 'More than 10' means 11 or more days."),
   ("A procedure lists: 1 secure the area, 2 give first aid, 3 call the supervisor, 4 write the report. An officer has secured the area. What is next?", "Give first aid (step 2).")],
  [H.NYCS_HOW, H.PLAIN, H.POST_GUIDE]),

L("Preparing written material: clear, accurate restatements",
  "Choose the clearest and most accurate restatement of given information, and spot restatements that change the meaning.",
  """
Many civil service tests include a section New York State calls "preparing written material." Its exam descriptions say these questions test your ability to present information clearly and accurately. One common format gives you two or three sentences of information and four restatements; you choose the one that is both clearest and accurate. A second format gives scrambled sentences that you put into the best order (lesson 5).

Accuracy comes first. A restatement can be beautifully written and still wrong. Before judging style, check every fact against the original:
- Who did what to whom? "The supervisor told the clerk" is not "The clerk told the supervisor."
- Numbers, dates, times and places. A choice that changes Tuesday to Thursday is out, however clear it is.
- Conditions and limits. "Some reports" is not "reports." "Up to $500" is not "$500."
- Cause and effect. "Because the road was closed, the bus was late" is not "The bus was late, so the road was closed."
- Nothing added. A choice that includes a reason or a detail not in the original is wrong, even if it seems likely.

Then judge clarity. Among accurate choices, the best one:
- Is complete, so the reader doesn't have to guess what is missing.
- Has clear pronouns. "Mr. Lee told Mr. Park that he was late" is unclear: who was late?
- Puts modifiers next to what they describe. "The officer found a wallet walking down Main Street" suggests the wallet was walking. Better: "Walking down Main Street, the officer found a wallet."
- Keeps the order of events clear, usually in time order.
- Avoids extra words. "At this point in time" means now; "due to the fact that" means because.
- Is one or two well-built sentences, not a run-on and not fragments.

A process that works:
1. Read the original information and list the facts in your head: who, what, when, where, how many, why.
2. Cross out every choice that drops, adds or changes a fact.
3. Of the choices left, pick the one a stranger could read once and understand.

Why this matters on the job. Incident reports, case notes, letters to the public and memos become records. An unclear or inaccurate sentence can cause a wrong decision, a complaint or a problem in court. Police and corrections exams weight this skill heavily; California's PELLETB, for example, includes a clarity section in its writing portion.

Plain language. Federal agencies follow plain language guidelines: use the active voice ("The clerk mailed the notice," not "The notice was mailed by the clerk") when the actor matters, use short sentences, put the main point first, and use "you" when speaking to the public. Exam writers often reward these habits.

Practice drill. Take any three-fact situation (for example: "Ms. Ortiz reported a broken streetlight. The light is at Oak and 5th. She called on Monday at 9 a.m."). Write four versions: one correct and clear, one accurate but unclear, one clear but missing a fact, and one with a changed fact. Writing wrong answers on purpose teaches you to spot them.
""",
  """
Information: "Officer Grant stopped a blue sedan on Route 9 at 2:15 a.m. The driver, Ms. Hall, had no license. Officer Grant issued a summons."
A) "At 2:15 a.m., Officer Grant stopped a blue sedan on Route 9 and issued a summons to the driver, Ms. Hall, who had no license." Accurate and clear.
B) "Ms. Hall stopped Officer Grant's blue sedan on Route 9 at 2:15 a.m." Wrong: reverses who stopped whom.
C) "Officer Grant issued a summons on Route 9 because Ms. Hall was speeding." Wrong: adds speeding.
D) "Having no license, a summons was issued on Route 9 to a blue sedan at 2:15." Unclear and drops who.
Answer: A.
""",
  [("Restatement", "The same information said in different words, which must keep every fact the same."),
   ("Misplaced modifier", "A describing phrase placed next to the wrong word, so the sentence says something unintended."),
   ("Active voice", "A sentence in which the subject does the action, such as 'The clerk mailed the notice.'")],
  "Write three facts about something that happened at your work or home this week. Then write the four versions from the practice drill: correct, unclear, missing a fact and changed fact. Swap with a study partner and spot each one.",
  [("What should you check FIRST when choosing the best restatement?",
    ["That it keeps every fact accurate, adding and dropping nothing", "That it is the shortest choice", "That it uses the most formal words", "That it is in passive voice"], 0,
    "Accuracy comes first; a clear sentence with a changed fact is wrong."),
   ("Which sentence has a misplaced modifier?",
    ["The officer found a wallet walking down Main Street.", "Walking down Main Street, the officer found a wallet.", "The officer, walking down Main Street, found a wallet.", "The officer found a wallet while walking down Main Street."], 0,
    "The wallet was not walking; the modifier is next to the wrong word."),
   ("The original says the meeting moved 'from Tuesday to Thursday.' A restatement says it moved to Tuesday. What is wrong with it?",
    ["It changes a fact", "It is too short", "It is in active voice", "Nothing is wrong"], 0,
    "Changing a date makes a restatement inaccurate.")],
  [("Rewrite in plain, active language: 'It has been determined by the department that the application was not received in a timely manner.'", "Example: 'The department found that your application arrived late.'"),
   ("What is unclear in 'Mr. Lee told Mr. Park that he had won the award,' and how do you fix it?", "'He' could mean either man. Fix: 'Mr. Lee told Mr. Park, \"You won the award.\"' or name the winner.")],
  [H.PLAIN, H.NYCS_HOW, H.POST_CA]),

L("Ordering information and writing clear reports",
  "Put sentences and events into a logical order, and write a short, complete, factual report.",
  """
The second "preparing written material" format gives you four or five sentences that belong in one paragraph, out of order, and asks which order is best. Police, corrections and many clerical exams use it. Some public safety tests also ask you to choose the best report sentence or the information that belongs in a report. This lesson covers both.

Ordering sentences. Look for these clues:
- The opener introduces the topic and doesn't depend on anything earlier. A sentence that starts with "This," "These," "However," "Also" or "He" usually can't come first, because it points back to something.
- Pronouns point back. "She called the supervisor" comes after the sentence that names "she."
- Time words set order: first, then, next, after that, finally, later that day, at 3:15 p.m.
- Cause before effect: the reason comes before the result, unless a word like "because" ties them in one sentence.
- General before specific: a general statement, then the details or examples that support it.
- The closer often sums up, gives a result, or says what happens next.

A fast method: find the first sentence, then find the sentence that must come right after it (pairs). Most answer choices share the first sentence, so the pair test does most of the work. Check the last sentence only if two orders remain.

Information ordering in public safety tests. A related task gives steps from a procedure, or events from a witness, and asks which came third, or which order is correct. Put events on a timeline using every time clue. When times are missing, use logic: a suspect can't drive away before getting into the car.

Writing a clear report. Even when the test is multiple choice, report-writing questions reward the same rules:
- Facts, not opinions. "The man was shouting and waving his arms" is a fact. "The man was crazy" is an opinion.
- Who, what, when, where, how, and why if known. Leave out guesses; if something is unknown, say so.
- Time order, with times when you have them.
- First person and past tense are standard in many agencies: "I arrived at 3:10 p.m."
- Specific words: "a red 2015 pickup truck," not "a vehicle." Exact quotes in quotation marks.
- Complete but brief: every needed fact, no padding.

Choosing what belongs. Some items list ten facts and ask which one is least relevant to the report. The weather may matter in a car crash report and not in a lost-property report. Ask: would the reader of this report need this fact to understand or act on what happened?

Memory and observation. Some public safety exams show a picture or a written scene, take it away, then ask questions. Practice by studying a busy photo for two minutes, then writing everything you remember in the categories people, vehicles, numbers, places and actions. Practicing in categories is far more effective than trying to remember everything at once. (In this course, scenes stay on the screen; the drill above is for practice at home.)

On the job: your report may be read by a supervisor, a lawyer, a judge or a member of the public months later. Write it so someone who wasn't there can understand exactly what happened.
""",
  """
Sentences: (1) She then called 911 and waited with the victim. (2) At 7:40 p.m., Ms. Diaz heard a crash outside her home. (3) Officers arrived at 7:52 p.m. (4) Looking out, she saw a car against a utility pole.
Opener: (2), because it gives the time and introduces Ms. Diaz. "She" in (1) and (4) points back, so they follow. (4) must come before (1), because she saw the crash before calling. (3) is last by time. Order: 2, 4, 1, 3.
""",
  [("Pronoun clue", "A pronoun such as she or this, which shows a sentence comes after the one that names what it refers to."),
   ("Chronological order", "Arranging events in the order they happened."),
   ("Objective language", "Words that report facts that can be observed, not opinions or guesses.")],
  "Write a five-sentence factual report of something you saw today (a delivery, a traffic stop, a store return). Use times, specific descriptions and no opinions. Then scramble the sentences and ask someone to put them back in order.",
  [("Which sentence is LEAST likely to be the first sentence of a paragraph?",
    ["However, the supervisor denied the request.", "On May 3, Mr. Cole requested a schedule change.", "The county opened a new office on Elm Street in June.", "At 9:15 a.m., a resident reported a water leak."], 0,
    "'However' points back to something earlier, so it can't open the paragraph."),
   ("Which statement belongs in a factual report?",
    ["The driver's speech was slurred and he leaned on the car.", "The driver was obviously a bad person.", "The driver must have been drinking all day.", "I think the driver didn't care about anyone."], 0,
    "Report observable facts, not opinions or guesses."),
   ("A witness says a suspect ran from the store, got into a gray van, and drove north. Which event happened second?",
    ["The suspect got into a gray van", "The suspect ran from the store", "The suspect drove north", "The suspect entered the store"], 0,
    "Running from the store is first, getting into the van is second, driving north is third.")],
  [("Order these: (a) He then filed the form. (b) Mr. Ruiz came to the counter at 10 a.m. (c) The clerk gave him Form 7. (d) He asked how to renew a permit.", "b, d, c, a."),
   ("Rewrite as a fact: 'The tenant was rude.'", "Example: 'The tenant raised his voice and said, \"Get out of my apartment.\"'")],
  [H.POST_GUIDE, H.PLAIN, H.NYCS_HOW]),

]}
