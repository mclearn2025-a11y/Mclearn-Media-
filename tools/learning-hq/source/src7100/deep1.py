"""Go deeper sections for Civil Service Exam Prep (src7100). Keys match lesson titles exactly.
Independent prep, not affiliated with or endorsed by any government agency. General guidance only:
each jurisdiction sets its own rules, so learners are always told to check the official announcement."""

USAJOBS = "https://www.usajobs.gov/"
OPM = "https://www.opm.gov/"
USPS = "https://about.usps.com/careers/"
USAGOV = "https://www.usa.gov/job-help"
FTC = "https://consumer.ftc.gov/articles/job-scams"
DOL = "https://www.dol.gov/agencies/whd/overtime"
PLAIN = "https://www.plainlanguage.gov/"
OWL = "https://owl.purdue.edu/"
KHAN = "https://www.khanacademy.org/math/arithmetic"
EEOC = "https://www.eeoc.gov/"
OGE = "https://www.oge.gov/"
CAREER = "https://www.careeronestop.org/"
ADA = "https://www.ada.gov/"
FEDVETS = "https://www.fedshirevets.gov/"


def D(deeper, task, answer, sources):
    # sources are kept here for editors; the lesson's own source list stays the one shown.
    return {"deeper": deeper, "practice": [{"task": task, "answer": answer}]}


DEEP = {

"What civil service is and why there are exams": D(
"""Why the system still matters to you. Civil service rules exist so that two applicants with the same skills get the same chance, whoever they know. That protects you as an applicant, and it also protects you later as an employee: in most merit systems, permanent employees can be disciplined or removed only for stated reasons and with a process. Those protections usually start after a probationary period, often six months to a year, during which you can be let go more easily. Many systems also divide jobs into classes. A "competitive" or "classified" job is filled through an exam or a ranking process; an "exempt", "unclassified" or "at-will" job (such as many top policy posts) is not. The job announcement tells you which kind of job you are applying for. Read that line first, because it tells you whether a test, a list and a probation period are part of the path.""",
"A posting says the job is \"noncompetitive\" and \"at will.\" What does that suggest about the hiring process?",
"It is probably filled without a ranked exam list, and the employee may serve at the pleasure of the appointing official without the usual civil service job protections. Read the posting's details and ask HR if unsure.",
[["USA.gov: Help with your job search", USAGOV], ["U.S. Office of Personnel Management", OPM]]),

"Federal jobs: USAJOBS, grades and assessments": D(
"""Reading a USAJOBS announcement efficiently. Start with four parts. "This job is open to" tells you whether you can apply at all (the public, current federal employees, veterans, or other groups). "Qualifications" lists the specialized experience for each grade; match your resume to those words with dates, hours per week and results. "How you will be evaluated" names the assessment, such as USA Hire or a questionnaire, and whether category rating is used. "Required documents" lists what must be attached, such as transcripts, an SF-50 for current employees, or a DD-214 or SF-15 for veterans' preference. A missing document is one of the most common reasons qualified people are screened out. Save each announcement as a PDF, because it may be removed from the site after it closes and you may need it to prepare for an interview.""",
"An announcement is open to \"Federal employees - competitive service\" only. You have never worked for the federal government. What should you do?",
"Do not apply to that announcement, because you are not in the eligible group. Search for announcements open to \"U.S. citizens\" or \"the public\", or to a special group you belong to (for example, veterans).",
[["USAJOBS", USAJOBS], ["OPM", OPM]]),

"Postal Service jobs and the Virtual Entry Assessment": D(
"""Getting ready for the VEA. Much of the Postal Service assessment asks how you would work, so answer honestly and consistently: if you say you always follow safety rules in one place, do not say you would skip a step to save time in another. Many items ask you to rate statements, so read each one closely, especially words such as "always", "never" and "sometimes". Some versions include a memory or checking section where speed and accuracy both count, which the clerical unit of this course practices. Take the assessment in a quiet place, at a time you will not be interrupted, using a reliable computer. Results are generally applied to other jobs that use the same assessment for a period, so one careful attempt can count for several applications; check USPS's current guidance on how long results last before you apply again.""",
"An applicant gets a 474 link at 9 p.m. Friday and works a double shift Saturday. When should they take the assessment?",
"Within USPS's stated window (the guide gives 72 hours), at the first quiet time with a reliable computer, such as Sunday morning. They should not rush it late Friday night when tired, and should not let the window close.",
[["USPS Careers", USPS], ["FTC: Job scams", FTC]]),

"State, county and city exams: announcements, lists and the rule of three": D(
"""Keeping your place on a list. Being on an eligible list is only the start. Agencies contact people by mail or email in list order, and many systems remove you from consideration if you do not reply by the stated date, so keep your contact information current with the civil service office and check your spam folder. You may decline an offer, but some systems limit how many times you can decline before your name is set aside. Lists expire, often after one to four years, and when a new exam is given a new list replaces the old one. Some jurisdictions also run "continuous" or "walk-in" testing for jobs that are always hiring, such as correction officers or bus drivers, where you can test and be placed on a list at any time. Ask the HR office whether the job you want uses a fixed exam date or continuous testing.""",
"Your list number is 212 and the agency has hired from numbers 1 to 150 so far. What does that tell you?",
"You are still waiting your turn. Hiring is going in list order and has reached about 150, so you may be reached if more openings occur before the list expires. Keep your contact information current and reply quickly to any canvass letter.",
[["USA.gov: State government websites", "https://www.usa.gov/states"], ["USA.gov: Help with your job search", USAGOV]]),

"Veterans' preference and other hiring preferences": D(
"""Other preferences to know about. Beyond veterans' preference, some jurisdictions give credit or special consideration to other groups, such as residents of the city or county, children or spouses of first responders who died in the line of duty, or people with disabilities through special hiring programs. At the federal level, Schedule A hiring authority lets agencies appoint qualified people with certain disabilities without the usual competition. Military spouses may also have a special hiring authority. Every preference has its own proof and deadline: many systems require you to claim it before the list is set, and points are usually added only to passing scores. Because rules differ so much, find the preference section in your own announcement and the HR office's guide, and keep copies of every document you submit.""",
"A city adds 5 points for residents to passing scores. You score 68 and the pass mark is 70. Do you pass with the residency credit?",
"Usually not. When credit is added only to passing scores, a 68 stays a failing score and the credit is not applied. Check the announcement, because a few systems word their rules differently.",
[["FedsHireVets", FEDVETS], ["OPM", OPM]]),

"Understanding written material: answer only from the passage": D(
"""Why outside knowledge hurts. Test writers often build a wrong choice that is true in real life but not stated in the passage, because it catches people who read quickly and answer from memory. Agencies care about this skill because public employees must apply the policy as written, not the policy they wish existed or the one they used at another job. A quick check works on every item: point to the sentence that proves your choice. If you cannot point to it, or you need to add facts the passage did not give, choose again. Watch for choices that are almost right but change a small detail such as a date, a number, "may" versus "must", or "all" versus "some". Those small changes are the most common traps on civil service reading tests.""",
"A passage says permits \"may be renewed online.\" A choice says \"permits must be renewed online.\" Is it supported?",
"No. \"May\" means online renewal is allowed, not required; other ways may exist. The choice changes \"may\" to \"must\", which the passage does not support.",
[["Plain language guidelines (plainlanguage.gov)", PLAIN], ["Purdue OWL", OWL]]),

"Main idea, details and inference": D(
"""Telling a main idea from a detail. A main idea covers the whole passage; a detail supports one part of it. One test is to ask whether the choice would make a good title for the passage. A title that fits only one paragraph is probably a detail, and a title that goes beyond the passage is too broad. Inferences are similar: a good inference is the smallest step from the text, something that must or almost must be true given what is written. If a choice requires a chain of guesses, or depends on the writer's feelings you cannot see, it is probably too far. On timed tests, read the question first so you know what to look for, then read the passage once carefully rather than twice quickly.""",
"A memo describes a new filing system, lists three benefits and ends with a training date. Which is the main idea: \"Training is on May 3\" or \"The office is adopting a new filing system\"?",
"\"The office is adopting a new filing system.\" The training date is a supporting detail; the main idea covers the whole memo.",
[["Purdue OWL", OWL], ["Plain language guidelines (plainlanguage.gov)", PLAIN]]),

"Rules, policies and procedures: applying them to cases": D(
"""A method for rule questions. First, list the conditions in the rule (who, what, when, how much). Second, check each condition against the facts in the case, one at a time. Third, look for exceptions, which often start with "unless", "except" or "however", and may appear in a later sentence. Fourth, choose the answer that follows when every condition is checked. Pay attention to boundary words: "more than 5" does not include 5, while "5 or more" does. "Within 10 days" usually counts from a stated starting event, so find that event. When two rules seem to conflict, the more specific rule or the later-dated memo usually controls, but on a test, follow what the passage itself says about which rule applies.""",
"Rule: a supervisor must approve leave requests of more than 3 days. An employee asks for exactly 3 days. Is approval required under this rule?",
"No. \"More than 3 days\" starts at 4; exactly 3 days does not meet the condition. (Other office rules might still apply.)",
[["Plain language guidelines (plainlanguage.gov)", PLAIN], ["USA.gov: Help with your job search", USAGOV]]),

"Preparing written material: clear, accurate restatements": D(
"""What graders look for. On "preparing written material" items, the best answer keeps every fact, adds none, and reads clearly. Check four things in each choice: Are all the facts there (names, numbers, dates, who did what)? Are any facts added or changed? Is the order logical, usually the order events happened? Is the sentence clear and grammatical, with no unclear "he" or "it"? A shorter answer is better only if it keeps every fact. On the job, the same habits make reports useful: a supervisor, a court or a member of the public may read your writing months later and must understand it without asking you. Write the who, what, when and where first, then the details, and avoid guesses or opinions unless the form asks for them.""",
"Notes: \"10:15 a.m. - Mr. Diaz - called - water leak - 14 Elm St. - basement.\" Write one clear sentence.",
"At 10:15 a.m., Mr. Diaz called to report a water leak in the basement at 14 Elm St. (Every fact is kept, none is added, and the order is clear.)",
[["Plain language guidelines (plainlanguage.gov)", PLAIN], ["Purdue OWL", OWL]]),

"Ordering information and writing clear reports": D(
"""Using clue words. Ordering items hide their sequence in small words: "first", "then", "after", "before", "while", "finally", and times or dates. Make a quick timeline in the margin or on scratch paper, placing each event as you read. When an item asks which sentence should come first in a paragraph, look for the one that introduces the topic without referring back to anything ("this problem", "he" or "the second step" all refer back). When it asks what comes last, look for a result or conclusion. In real reports, chronological order is usually clearest for incidents, and step-by-step order for procedures. Keep facts separate from opinions, and if you include an opinion, label it, such as "In my judgment, the ladder appeared unsafe because the rung was cracked." """,
"Put in order: (A) The crew arrived. (B) A resident reported the outage. (C) Power was restored. (D) The crew found a downed line.",
"B, A, D, C. The report comes first, then the crew arrives, finds the cause, and restores power.",
[["Plain language guidelines (plainlanguage.gov)", PLAIN], ["Purdue OWL", OWL]]),

"Spelling: rules and commonly misspelled words": D(
"""Studying spelling efficiently. Spelling tests on civil service exams draw from words common in office and public safety writing: accommodate, receive, separate, necessary, occurred, license, maintenance, personnel and similar words. Rather than memorizing thousands of words, keep a personal list of the words you miss on practice items, and review it for a few minutes each day. Break long words into parts (ac-com-mo-date, main-ten-ance), say them slowly in syllables, and look for a smaller word inside (there is "a rat" in "separate"). Learn the confusing pairs too, since tests like them: principal and principle, stationary and stationery, affect and effect, council and counsel, complement and compliment. On the job, use spell check, but do not trust it with sound-alike words, because it will not flag a correctly spelled wrong word.""",
"Spell check accepted \"The city counsel meets Tuesday.\" Is the sentence correct?",
"No. The governing body is the city council. \"Counsel\" (advice, or a lawyer) is spelled correctly, so spell check missed it.",
[["Purdue OWL", OWL], ["Plain language guidelines (plainlanguage.gov)", PLAIN]]),

"Grammar: agreement, pronouns and verb tense": D(
"""Three quick tests that solve most grammar items. For subject-verb agreement, cross out phrases between the subject and verb ("of the employees", "along with the manager") and match the verb to what is left. For pronouns, remove the other person in a pair: "Give it to Ms. Lee and me" becomes "Give it to me", which sounds right, so "me" is correct. For tense, find the time clue ("yesterday", "next week", "has been") and keep every verb in that time unless the meaning changes. Indefinite pronouns such as each, every, either, neither, anyone and everyone are singular. Collective nouns such as committee, staff and department are usually singular in American English when the group acts as one: "The committee has voted." """,
"Choose: \"The staff (has/have) approved the new schedule.\"",
"\"Has.\" The staff acts as one group here, and in American English a collective noun acting as one takes a singular verb.",
[["Purdue OWL: Grammar", OWL], ["Plain language guidelines (plainlanguage.gov)", PLAIN]]),

"Punctuation and sentence structure": D(
"""Commas that change meaning. Commas set off information that is not needed to identify something: "My supervisor, who works nights, approved it" (I have one supervisor) versus "The supervisor who works nights approved it" (the one on nights, not another). In official writing, that difference can matter. Use a comma after an introductory word group ("After the meeting, ..."), between items in a series, and before a joining word that links two complete sentences. Do not put a comma between a subject and its verb, or between a verb and its object. Semicolons join two complete, related sentences, or separate list items that already contain commas: "Offices are in Jackson, Mississippi; Mobile, Alabama; and Baton Rouge, Louisiana." """,
"Punctuate: \"Applicants who arrive late will not be admitted.\" Should commas go around \"who arrive late\"?",
"No. The clause tells which applicants will not be admitted, so it is needed and takes no commas. With commas, the sentence would say all applicants arrive late.",
[["Purdue OWL: Punctuation", OWL], ["Plain language guidelines (plainlanguage.gov)", PLAIN]]),

"Vocabulary in context and word parts": D(
"""Using the sentence to find the meaning. Context clues come in a few types. A definition clue explains the word directly ("The fee was waived, meaning no one had to pay it"). A contrast clue uses words like "but", "although" or "unlike" to show the opposite ("Unlike the brief memo, the report was verbose"). An example clue lists cases ("hazards such as loose wires, wet floors and blocked exits"). On a test, try each choice in the sentence in place of the word; the right one keeps the meaning. Then check word parts: prefixes such as re- (again), pre- (before), post- (after), in-/im-/un-/non- (not), mis- (wrongly), and roots such as "dict" (say), "spect" (look) and "port" (carry) help you decode unfamiliar words.""",
"\"Unlike his predecessor, who was lenient, the new chief is strict.\" What does \"lenient\" most nearly mean?",
"Not strict, or tolerant. The contrast word \"unlike\" shows lenient is the opposite of strict.",
[["Purdue OWL", OWL], ["Plain language guidelines (plainlanguage.gov)", PLAIN]]),

"Capitalization, word choice and plain language": D(
"""Plain language is a public service skill. Federal agencies are required by the Plain Writing Act of 2010 to write many public documents clearly, and many states and cities follow similar guidance. Plain language means using common words, short sentences, active voice ("We will mail your card") and "you" for the reader. It does not mean leaving out facts or being casual. On tests, plain-language items usually ask you to choose the clearest version of a wordy sentence that keeps the same meaning. Replace long phrases with short ones: "in order to" becomes "to", "at this point in time" becomes "now", "pursuant to" becomes "under", and "prior to" becomes "before". Capitalize a title only when it comes before a name or replaces the name in direct address.""",
"Rewrite in plain language: \"At this point in time, it is required that all applicants submit documentation prior to the deadline.\"",
"\"Applicants must send their documents before the deadline.\" (Same meaning, fewer and more common words.)",
[["Plain language guidelines (plainlanguage.gov)", PLAIN], ["Purdue OWL", OWL]]),

"Whole numbers, decimals and money": D(
"""Estimating to catch mistakes. On a timed test without a calculator, round first to see about what the answer should be, then work exactly and compare. If 4 boxes cost $19.85 each, the total should be close to 4 x $20 = $80, so an answer of $7.94 or $794.00 must be wrong. Line up decimal points when adding or subtracting money, and count decimal places when multiplying. When dividing money, carry the answer to cents and round only at the end. Many tests ask for change from a bill: count up from the cost to the amount paid, the way a cashier does. Some exams allow a basic calculator and some do not, so the announcement is your guide; practice both ways.""",
"Six supply kits cost $12.95 each. Estimate first, then find the exact total.",
"Estimate: 6 x $13 = $78. Exact: 6 x $12.95 = $77.70, which is close to the estimate.",
[["Khan Academy: Arithmetic", KHAN], ["USA.gov: Help with your job search", USAGOV]]),

"Fractions, ratios and proportions": D(
"""Setting up proportions correctly. A proportion compares two equal ratios, so the labels must match on both sides: miles over hours equals miles over hours. Write the labels next to the numbers before you solve. To solve, cross-multiply and divide. For example, if 3 clerks process 120 forms in a day, how many forms do 5 clerks process at the same rate? 3/120 = 5/x, so 3x = 600 and x = 200. Fractions of a group also appear often: if 2/5 of 45 applicants passed, multiply 45 by 2 and divide by 5 to get 18. When a ratio must be split, add the parts: a 2:3 split of $500 has 5 parts of $100 each, so $200 and $300.""",
"A crew patches 18 potholes in 4 hours. At that rate, how many in 10 hours?",
"18/4 = x/10, so 4x = 180 and x = 45 potholes.",
[["Khan Academy: Arithmetic", KHAN], ["USA.gov: Help with your job search", USAGOV]]),

"Percents: discounts, increases, rates and tax": D(
"""Percent change and the "base" trap. Percent change always divides by the starting amount: (new minus old) divided by old. If calls rose from 80 to 100, the change is 20/80 = 25 percent, not 20/100 = 20 percent. Going back down from 100 to 80 is a 20 percent decrease, because the base is now 100. That is why a 10 percent raise followed by a 10 percent cut does not return to the start. To find an original price before a discount, divide: if $72 is the price after 10 percent off, the original is $72 / 0.90 = $80, not $72 + $7.20. Tax and tip work like increases: multiply by 1 plus the rate.""",
"A budget grew from $40,000 to $46,000. What is the percent increase?",
"($46,000 - $40,000) / $40,000 = $6,000 / $40,000 = 15 percent.",
[["Khan Academy: Arithmetic", KHAN], ["USA.gov: Help with your job search", USAGOV]]),

"Office record keeping: tables, totals and averages": D(
"""Reading tables carefully. Before calculating, read the title, the column headings and any notes under the table, which may say "in thousands" or "excludes weekends". Put a finger or cursor on the row and column you need so you do not read the line above or below. For averages, add the values and divide by how many there are; to find a missing value that gives a target average, multiply the target by the count to get the needed total, then subtract the known values. For running balances, add deposits and subtract payments in order. Many record-keeping items ask you to fill in a summary table from a longer list: tally carefully, then check that your category totals add up to the grand total.""",
"Four weekly totals are 52, 47, 61 and 40 forms. What fifth week total would make the five-week average 50?",
"Needed total = 5 x 50 = 250. Known = 52 + 47 + 61 + 40 = 200. Fifth week = 250 - 200 = 50 forms.",
[["Khan Academy: Arithmetic", KHAN], ["USA.gov: Help with your job search", USAGOV]]),

"Word problems: time, rates, measurement and schedules": D(
"""Overtime and time math. Under the federal Fair Labor Standards Act, covered nonexempt employees generally earn at least one and a half times their regular rate for hours over 40 in a workweek; public employers have some special rules, such as compensatory time in some cases, so check your employer's policy. On a test, separate regular and overtime hours first: 46 hours at $18 is 40 x $18 = $720 plus 6 x $27 = $162, for $882. For elapsed time, count to the next full hour, then add whole hours, then the rest. In 24-hour time, subtract 12 from hours after 12 to get p.m. time (1630 is 4:30 p.m.). For unit changes, write the conversion as a fraction that cancels the unit you do not want.""",
"An employee works 44 hours at $20 an hour, with time and a half after 40. What is the gross pay?",
"40 x $20 = $800 plus 4 x $30 = $120, total $920.",
[["U.S. Department of Labor: Overtime pay", DOL], ["Khan Academy: Arithmetic", KHAN]]),

"Name and number checking": D(
"""Building a checking routine. Errors hide in a few places: transposed digits (4381 versus 4318), doubled or missing letters (Mcallister versus McAllister), swapped initials, and look-alike characters (O and 0, l and 1, S and 5). Compare in small chunks of two to four characters, moving left to right on both lines at the same pace. Check names first by first letter and length, then letter by letter. Many people are faster if they say the chunks silently ("four-three, eight-one"). Speed comes from a steady rhythm, not from rushing: a small number of careful practice sets each day for a week usually improves both speed and accuracy more than one long session.""",
"Are these alike? \"Gonzalez, R. T. 40-1187\" and \"Gonzales, R. T. 40-1187\"",
"No. The last letter of the name differs (z versus s). The initials and numbers match.",
[["USA.gov: Help with your job search", USAGOV], ["CareerOneStop", CAREER]]),

"Alphabetizing and filing rules": D(
"""Rules that settle tricky cases. Most filing systems file "nothing before something": Smith comes before Smithers, and Smith, J. comes before Smith, John. Prefixes such as Mc, Mac, O' and De are usually filed as written, letter by letter, so MacDonald comes before McAdams (a comes before c). Titles and suffixes (Dr., Jr., Sr., III) are usually ignored for order, or used only to break a tie, depending on the system. Business names are filed as written, word by word, but words like "the" are usually moved to the end. Numbers in names are often filed as if spelled out, or before all letters, depending on the office. Because offices differ, a test will usually give its rules: read them first and follow them even if your workplace does it differently.""",
"File in order: McNeil, MacNeil, Mack, Mace.",
"Mace, Mack, MacNeil, McNeil. Letter by letter: M-a-c-e, M-a-c-k, M-a-c-N, then M-c-N.",
[["USA.gov: Help with your job search", USAGOV], ["CareerOneStop", CAREER]]),

"Coding and decoding": D(
"""Working with a code table. Coding items give you a table that matches letters, numbers or ranges to codes, then ask you to code or check entries quickly. Keep your eyes on the table only as long as you need: read one entry, find its row, write or choose the code, and move on. Do not memorize the whole table unless the test separates the table from the questions, as some memory tests do. For range tables, check both ends of the range ("1500-1749") and pay attention to whether a boundary number belongs to the lower or upper range. In "how many are correct" items, check every part of each line, because one wrong character makes the whole line wrong.""",
"Code table: 1000-1499 = A, 1500-1999 = B, 2000-2499 = C. What is the code for 1999? For 2000?",
"1999 is in 1500-1999, so B. 2000 is in 2000-2499, so C.",
[["USA.gov: Help with your job search", USAGOV], ["CareerOneStop", CAREER]]),

"Using a directory and keeping records current": D(
"""Keeping records current is part of the job. A directory is only useful if it is accurate, so many offices assign one person to update it and record the date of each change. When a record changes, update every place it appears, such as the printed list, the shared file and the phone tree, and note the old information in a change log if your office requires one. Some records must be kept for a set time under a records retention schedule, even after they are replaced; destroying them early can break the law. On tests, directory items check whether you can find the right listing quickly and whether you notice details such as a department name change or an extension that moved.""",
"A coworker's extension changes from 2210 to 2245. What should you update?",
"Every place the old extension appears (the directory, shared contact file and any phone tree), with the change date noted if the office keeps a log.",
[["USA.gov: Help with your job search", USAGOV], ["CareerOneStop", CAREER]]),

"Speed with accuracy: timing strategy and keyboarding tests": D(
"""Pacing a timed section. Divide the time by the number of questions to know your average time per item, and check your progress at the halfway point. If you are behind, speed up on easy items rather than skipping careful reading. Find out how the test is scored before test day: some clerical tests subtract points for wrong answers, so blind guessing can hurt, while many tests count only right answers, so you should answer every item. On keyboarding tests, accuracy usually matters more than raw speed, because errors are subtracted to give net words per minute. Practice with the same kind of text you will see, such as a business letter, and keep your eyes on the copy, not your hands.""",
"A test has 120 items in 15 minutes. About how many should you have done at the 7-minute mark to stay on pace?",
"120 / 15 = 8 items per minute, so about 56 items at 7 minutes.",
[["USA.gov: Help with your job search", USAGOV], ["CareerOneStop", CAREER]]),

"Deductive reasoning: applying rules and definitions": D(
"""Common deductive traps. The most common error is reversing a rule. "All supervisors must attend training" does not mean everyone who attends training is a supervisor. Likewise, "If it rains, the game is canceled" does not mean that a canceled game proves it rained. A valid conclusion must be forced by the statements: if you can imagine a case where the statements are true and the conclusion is false, the conclusion is not valid. "Some" means at least one, possibly all; "most" means more than half; "none" means zero. Drawing a quick circle diagram (one circle inside another for "all", overlapping circles for "some") helps when a question mixes these words.""",
"All officers carry radios. Pat carries a radio. Must Pat be an officer?",
"No. The rule says officers carry radios; others may carry radios too. Pat could be a dispatcher or a supervisor.",
[["USA.gov: Help with your job search", USAGOV], ["CareerOneStop", CAREER]]),

"Inductive reasoning and information ordering": D(
"""Finding the pattern. For number series, write the difference between each pair of numbers under the series. If the differences are equal, add the same amount. If the differences change by a steady amount, the pattern is in the differences. If neither works, try ratios (each number times 2 or 3), or two patterns that alternate. For letter series, change letters to numbers (A=1, B=2). In public safety work, inductive reasoning means noticing a pattern across reports, such as several break-ins at the same time of night, and forming a reasonable but not certain conclusion. Information ordering means putting steps or events in the right sequence by following given rules, such as a procedure that says which check comes first.""",
"What comes next? 2, 3, 5, 8, 12, ...",
"The differences are 1, 2, 3, 4, so the next difference is 5: 12 + 5 = 17.",
[["USA.gov: Help with your job search", USAGOV], ["CareerOneStop", CAREER]]),

"Situational judgment and customer service": D(
"""How situational tests are scored. Situational judgment tests describe a work problem and ask for the best (and sometimes the worst) response. Agencies build the scoring key from what experienced, high-performing employees and supervisors say is effective, so the best answer usually solves the problem, follows policy, treats people with respect and involves a supervisor when the issue is beyond your authority. Common wrong-answer patterns are: doing nothing, passing the problem on without helping, breaking a rule to be kind, arguing, and acting alone in a situation that calls for help. Read every choice before picking, because two may look good and the better one usually addresses the cause of the problem, not just the symptom.""",
"A resident has waited 40 minutes because of a computer outage and is getting angry. Which response is best: apologize, explain the outage and give a realistic time or option, or tell them the computers are not your fault?",
"Apologize, explain the outage briefly and give a realistic time or another option (such as an appointment). It is respectful, honest and solves the problem.",
[["USA.gov: Help with your job search", USAGOV], ["EEOC", EEOC]]),

"Ethics, confidentiality and working in public service": D(
"""Where to get ethics answers. Every level of government has ethics rules, and most have an ethics office or counsel who answers questions before you act. Federal employees follow the Standards of Ethical Conduct, explained by the U.S. Office of Government Ethics; many states have an ethics commission, and large cities often have a conflicts-of-interest board. When in doubt, ask first and keep a written record of the answer. The safest habits are simple: do not accept gifts from people who do business with your agency, do not use your position or agency information for private gain, keep confidential records private, report conflicts of interest, and keep political activity separate from work time and resources.""",
"A relative's company bids on a contract your unit will review. What should you do?",
"Tell your supervisor or ethics office about the conflict and step away from reviewing that bid, following the agency's recusal rules.",
[["U.S. Office of Government Ethics", OGE], ["USA.gov: Help with your job search", USAGOV]]),

"Police, fire and corrections entry tests": D(
"""The whole process, not just the test. Public safety hiring usually has many steps after the written test: a physical ability test, a background investigation, a polygraph or integrity interview in some agencies, an oral board, a medical exam and a psychological evaluation, followed by academy training. Being honest and complete on the background form matters as much as any test score, because a hidden problem that comes out later is often treated more harshly than one disclosed up front. Start getting physically ready months ahead, practicing the actual events if possible. Each department sets its own process, minimum age, residency and education rules, so read the announcement and any candidate guide, and attend an orientation if one is offered.""",
"A candidate had a minor arrest at 19 that was dismissed. Should they leave it off the background form?",
"No. Answer exactly what the form asks, and if it asks about arrests, list it with the outcome. Leaving off required information is often disqualifying.",
[["USA.gov: Help with your job search", USAGOV], ["CareerOneStop", CAREER]]),

"Licenses and certifications government jobs ask for": D(
"""Timing your credentials. Some credentials must be held when you apply, some by the time you are hired, and some may be earned during probation with the employer's help. The announcement usually says which, with words like "at time of application", "at time of appointment" or "within 12 months of hire". Some employers pay for training such as a CDL or EMT course, sometimes in exchange for a service commitment. Keep copies of every license and card, track expiration dates and continuing education requirements, and renew early, because a lapsed license can mean being taken off duty. Use CareerOneStop's license and certification finders to see what your state requires for a given job.""",
"A posting says \"Class B CDL required within 6 months of appointment.\" Do you need the CDL to apply?",
"No. You can apply without it, but you must earn it within 6 months after you are hired. Ask whether the employer provides or pays for the training.",
[["CareerOneStop: License finder", CAREER], ["USA.gov: Help with your job search", USAGOV]]),

"Your state's civil service system: finding your exams": D(
"""Making a simple job search plan. Pick the governments you could work for: federal (USAJOBS), Postal Service, your state, your county, your city, the school district, and special districts such as transit or water authorities. Each may have its own website and test schedule. Bookmark each site, sign up for job alerts where offered, and check weekly, because some exams are open for only a few weeks. Keep a tracking sheet with the job title, exam number, application deadline, test date, your score and list number, and any reply deadline. Use the "Government jobs in my state" page in McLearn to find your state's official site, and USA.gov's state pages to find county and city governments.""",
"List three government employers a job seeker in one county could check besides USAJOBS.",
"Examples: the state's civil service or jobs site, the county human resources office, and the city's jobs page (also the school district and the local transit authority).",
[["USA.gov: State government websites", "https://www.usa.gov/states"], ["USA.gov: Help with your job search", USAGOV]]),

"Applications, minimum qualifications and training-and-experience ratings": D(
"""Writing experience so it counts. Screeners compare your application with the announcement, often line by line, and may not give credit for anything you did not write down. For each job, list the title, employer, dates (month and year), hours per week, and duties that match the announcement's words, with numbers where possible ("processed about 60 permit applications a week"). On training-and-experience questionnaires, rate yourself honestly and be ready to back up each claim, because answers are often checked against your resume and references, and inflated ratings can lead to removal from the list. Volunteer work and part-time work usually count if you show the hours.""",
"Rewrite to show experience clearly: \"Helped in the office.\"",
"Example: \"Office assistant (volunteer), Westside Community Center, Jan 2024 - present, 15 hours/week: answered about 40 calls a day, scheduled appointments and kept sign-in records.\"",
[["USAJOBS", USAJOBS], ["CareerOneStop", CAREER]]),

"Oral boards and structured interviews": D(
"""How panels score you. In a structured interview, every candidate gets the same questions, and panel members rate each answer against a guide that lists what a strong answer includes, often on a numeric scale. They cannot give credit for what you do not say, so state your actions and results out loud, even if they seem obvious. Use STAR: describe the Situation and Task briefly, spend most of your time on the Actions you took, and end with the Result and what you learned. Prepare five or six stories from work, school or volunteering that show teamwork, handling a conflict, following a rule under pressure, a mistake you fixed, and serving the public. Practice them aloud, timed to about two minutes each.""",
"Turn this into a STAR answer: \"I'm good with angry customers.\"",
"Example: \"At the pharmacy (S), a customer was upset about a delayed prescription (T). I listened, apologized, checked the system, called the doctor's office and offered a partial fill (A). He left with his medicine that day and thanked the manager (R).\"",
[["USA.gov: Help with your job search", USAGOV], ["CareerOneStop", CAREER]]),

"Test day, accommodations and what happens after": D(
"""Protecting yourself from scams and mistakes. Government agencies post exams on their own official sites, which for U.S. governments usually end in .gov (some states and cities use other addresses, so start from your state's official site or USA.gov). Be wary of anyone who charges to "guarantee" a test date, a passing score or a job, sells "official" study guides with a promise of a job, or asks for your bank details or Social Security number by text or social media before you have applied through an official site. Report job scams to the Federal Trade Commission. After the test, keep your admission notice, note your score and list number, and mark every reply deadline on your calendar.""",
"A text says you qualified for a postal job and asks for a $95 \"placement fee.\" What should you do?",
"Do not pay. The Postal Service does not charge for its assessments or jobs. Apply only through the official USPS careers site and report the text to the FTC.",
[["FTC: Job scams", FTC], ["ADA.gov", ADA]]),
}
