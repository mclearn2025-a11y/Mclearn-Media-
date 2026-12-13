import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('cs_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L; H = _h

UNIT = {
"title": "How government hiring works",
"summary": "What civil service is, how federal, Postal Service, state, county and city hiring differ, how eligible lists and the rule of three work, and how veterans' preference changes the order.",
"lessons": [

L("What civil service is and why there are exams",
  "Explain what a civil service (merit) system is, why governments test applicants, and how competitive, non-competitive, exempt and labor jobs differ.",
  """
Civil service is the system most governments in the United States use to hire workers on merit: what you know and can do, not who you know. The idea took hold after President James Garfield was assassinated in 1881 by a man who had been refused a government job he believed he was owed. Two years later, Congress passed the Pendleton Civil Service Reform Act of 1883, which required many federal jobs to be filled through open, competitive examinations. States, counties and cities later built their own merit systems on the same idea.

Why tests? A merit system has to treat applicants fairly and be able to prove it. A written test, a rating of training and experience, or a skills test gives every applicant the same chance and produces a score that can be ranked. Federal law lists merit system principles (5 U.S.C. 2301), including that selection should be based on "relative ability, knowledge, and skills, after fair and open competition." Most state civil service laws say something similar.

There is no single civil service exam. This is the most important fact in this course. The federal government, the Postal Service, every state, and thousands of counties, cities, school districts, transit authorities and public hospitals each run their own hiring. A clerk exam in one county can look nothing like a clerk exam in the next state. What they share are the skills they test: reading and understanding written material, English usage, arithmetic, clerical speed and accuracy, reasoning, and judgment. This course teaches those shared skills, then shows you how to find the exact exam your job uses.

Kinds of government jobs. Merit systems usually sort jobs into classes. Names differ by state, but the ideas are common:
- Competitive class: you must compete, usually by taking an exam or having your training and experience rated. Most office, technical, social services and public safety jobs fall here.
- Non-competitive class: you must meet the minimum qualifications (a license, a degree or experience), but there is no ranking exam.
- Exempt or unclassified: policy-making and confidential jobs, such as a governor's staff, that sit outside the merit rules.
- Labor class: some unskilled or semi-skilled jobs filled without an exam, sometimes in order of application.
Each job announcement tells you which rules apply.

What an exam can look like. A "test" is not always a paper-and-pencil exam. Agencies use written multiple-choice tests (the most common), training and experience evaluations where you answer questions about your background, typing or keyboarding tests, physical ability tests for public safety jobs, structured oral interviews, and online assessments taken at home. Some jobs use several parts, each weighted.

Scores and ranking. In many systems, everyone who passes is placed on a ranked list called an eligible list. Agencies hire from the top of the list. That is why a higher score matters even after you pass: it can move you closer to an interview.

What this means for you:
1. Find the job announcement first. It lists the exam's subjects, the date, the minimum qualifications and how to apply.
2. Study the skills, not a rumored copy of the test. Real exams are secure, and anyone selling "the actual test" is not telling the truth.
3. Apply widely. Because each government hires on its own, you can be on several lists at once: city, county, state and federal.
4. Keep your contact information current. Lists can last a year or more, and a missed letter can cost you a job offer.

McLearn is independent. This course is not connected with any government agency, it does not give you a score that any employer accepts, and it cannot promise a job. It gives you skills and a plan.
""",
  """
Dana wants a county office job. She finds three openings: a Clerk with the county (written test of spelling, alphabetizing, record keeping and reading), an Office Assistant with the state (training and experience rating, no written test), and a Mail Processing Clerk with the Postal Service (online assessment). She sees three different tests, but the same skills keep showing up, so she studies reading, English and clerical skills first and applies to all three.
""",
  [("Civil service (merit system)", "A way of hiring public workers based on ability, measured fairly and openly, often by exams."),
   ("Competitive class", "Jobs filled by ranking applicants, usually through an exam or a training and experience rating."),
   ("Eligible list", "A ranked list of people who passed an exam; agencies hire from the top of it.")],
  "Search for two government jobs near you: one federal (USAJOBS) and one state, county or city. For each, write down the job title, how applicants are tested, and the closing date.",
  [("What does a civil service (merit) system mainly try to do?",
    ["Hire people based on ability measured in a fair, open way", "Give jobs to people who supported the winning candidates", "Fill every job with the first person who applies", "Let each manager hire anyone without rules"], 0,
    "Merit systems hire on relative ability, knowledge and skills after fair and open competition."),
   ("Why does this course say there is no single civil service exam?",
    ["Each government (federal, state, county, city) runs its own hiring and tests", "The federal government gives one test that every state uses", "Exams were ended in 1883", "Only police officers take exams"], 0,
    "Every jurisdiction writes or chooses its own exams, though the skills they test overlap."),
   ("In many merit systems, what happens after you pass a competitive exam?",
    ["You are placed on a ranked eligible list, and agencies hire from the top", "You are hired the same day", "Your score is erased and you start over", "You must retake the exam every month"], 0,
    "Passing usually places you on an eligible list ranked by score.")],
  [("Name the four common job classes in many merit systems and one example of each.", "Competitive (an office clerk chosen by exam), non-competitive (a nurse who must hold a license but takes no ranking exam), exempt or unclassified (a governor's policy adviser), labor (a seasonal groundskeeper hired without an exam). Names differ by state."),
   ("Why does a higher score still matter after you pass?", "Because many lists are ranked by score and agencies interview from the top, a higher score can put you in line for an interview sooner.")],
  [H.MSPB, H.USAGOV_JOBS, H.NYCS_HOW]),

L("Federal jobs: USAJOBS, grades and assessments",
  "Describe how federal hiring works on USAJOBS, read a job announcement's qualifications, and explain how federal applicants are assessed and ranked.",
  """
Federal jobs are posted on USAJOBS.gov, the official site run by the U.S. Office of Personnel Management (OPM). You create one account, build a resume, and apply to as many announcements as you like. Most federal jobs do not use a single written civil service test anymore. Instead, each announcement says how applicants will be assessed.

Reading an announcement. Every USAJOBS announcement has the same parts. Learn to find them quickly:
- Pay scale and grade: most white-collar jobs use the General Schedule (GS), with grades from GS-1 to GS-15. A posting may say "GS-5/7," meaning you can qualify at either grade.
- Who may apply: some jobs are open to the public, others only to current federal employees, veterans, or other special groups. Read this first; applying to a job you are not eligible for wastes your time.
- Qualifications: the minimum experience or education needed. Starting around GS-5, many jobs require one year of "specialized experience" equivalent to the next lower grade. Education can substitute at some lower grades. Paid and unpaid experience (including volunteer work) can count, if your resume shows it clearly.
- How you will be evaluated: the assessment the agency uses.
- Required documents: transcripts, a DD-214 for veterans, licenses, and so on. Missing documents are a common reason applicants are screened out.

How applicants are assessed. Common federal assessments include:
- An assessment questionnaire: questions about your experience, often "Yes/No" or "rate your level from 1 to 5." Answer honestly and make sure your resume backs up every rating; claims are checked.
- USA Hire: OPM's online assessment platform used by many agencies. It measures general job-related skills and may include reasoning, judgment, interactive scenarios, or a writing exercise. You usually get an invitation after you apply and take it online by a deadline. Scores are automatic.
- Subject-matter expert reviews of your resume, structured interviews, and job-specific tests (for example, a typing test or a writing sample).

Ranking. Many agencies use category rating: applicants are placed into groups such as Best Qualified, Well Qualified and Qualified, and the hiring manager may pick anyone from the top group. Veterans' preference applies inside these categories (lesson 5 covers how).

Resume rules. Federal resumes must show, for each job, your dates (month and year), hours per week and what you did. Since September 2025, OPM limits resumes submitted through USAJOBS to two pages, so choose the experience that matches the announcement and cut the rest. Check the announcement for current rules, because federal hiring guidance changes.

After you apply, USAJOBS shows your application status. If you are referred, the hiring manager may call you for an interview. A tentative offer usually depends on a background check, and some jobs require a security clearance, a drug test or a medical exam.

Postal Service jobs are different. The U.S. Postal Service is an independent federal agency with its own hiring system and its own entry assessments. Lesson 3 covers them.

A study plan for federal jobs: practice reading, writing and judgment questions (units 2, 3 and 6 of this course), match your resume to each announcement, and keep a file of your documents ready to upload.
""",
  """
Marcus sees a GS-5/6 Program Support Assistant job. Under "Who may apply" it says "U.S. citizens." Under qualifications, GS-5 needs one year of experience equal to GS-4 or a four-year degree; GS-6 needs one year equal to GS-5. Marcus has two years as an office lead at a clinic. He rewrites his resume so his clinic duties (scheduling, records, customer questions) use the same words as the announcement, lists hours per week, and keeps it to two pages. When the USA Hire invitation arrives, he takes it in a quiet room the next morning, not at the deadline.
""",
  [("USAJOBS", "The official website for federal job announcements and applications, run by OPM."),
   ("General Schedule (GS)", "The main federal pay system for white-collar jobs, with grades from GS-1 to GS-15."),
   ("Specialized experience", "Experience that taught the specific skills a job needs, usually at least one year at the next lower grade.")],
  "Open one USAJOBS announcement in a field you like. Copy the 'Who may apply' line, the qualifications for the lowest grade, and the list of required documents. Highlight three words from the duties that your resume should repeat.",
  [("On USAJOBS, which section should you read first to avoid applying to a job you can't get?",
    ["Who may apply", "Benefits", "Agency mission", "Travel required"], 0,
    "'Who may apply' says whether the public, current employees, veterans or another group can apply."),
   ("What is USA Hire?",
    ["OPM's online assessment platform that many agencies use to test applicants", "A private company that writes federal resumes", "The Postal Service's entry exam", "A list of open jobs in each state"], 0,
    "USA Hire is OPM's online assessment system for federal applicants."),
   ("Under category rating, how does a hiring manager usually choose?",
    ["From the applicants in the highest quality category", "Only the single top score", "By drawing names at random", "In the order applications arrived"], 0,
    "Applicants are grouped (for example, Best Qualified), and the manager selects from the top group.")],
  [("A GS-7 announcement asks for one year of specialized experience equal to GS-5. What does that mean in plain words?", "You need about a year of work that used the job's specific skills at a level of responsibility like a GS-5 job, shown clearly in your resume."),
   ("Why should every 'expert' rating on a questionnaire be backed up in your resume?", "Because claims are checked against the resume. An unsupported high rating can drop you from consideration.")],
  [H.USAJOBS, H.USAJOBS_HELP, H.OPM_HIRE, H.OPM_QUAL]),

L("Postal Service jobs and the Virtual Entry Assessment",
  "Identify the four Postal Service entry assessments and the jobs each covers, and plan how to prepare for them.",
  """
The U.S. Postal Service hires for its own jobs through its careers site, not through state civil service. Many entry-level postal jobs (carriers, mail handlers, processing clerks and retail clerks) require an online assessment that USPS calls the Virtual Entry Assessment, or VEA. It replaced the older Postal Exam 473 several years ago, so study guides that only describe the 473 are out of date.

The four assessments. USPS's own guide to the VEA lists four, each tied to a group of jobs:
- 474: Mail Carrier (for example, City Carrier Assistant and Rural Carrier Associate)
- 475: Mail Handler
- 476: Mail Processing (for example, Mail Processing Clerk)
- 477: Customer Service (for example, retail and window clerks)

How it works. You apply to a specific posting on the USPS careers site. If the posting needs an assessment, it says so under the examination requirements. Invitations are sent by email from USPS's application system, and each posting invites a set number of applicants. You have a limited time to finish, which USPS's guide gives as 72 hours, so check your email (and spam folder) every day after you apply. USPS does not charge for applying or for its exams. Anyone who asks you to pay for a "postal exam registration" is not USPS.

What the VEA measures. Unlike a school test, much of the VEA asks about how you work. Prep guides describe parts that present work scenarios and ask what you would do, ask about your work history and approach, and check how carefully you compare information such as addresses. The customer service assessment is reported to include a cash-handling task. USPS does not publish the exact items, and the parts differ by assessment, so treat any outside description as a guide, not a guarantee.

How to prepare:
1. Situational judgment. Postal work rewards safety, reliability, following procedures, courtesy, and asking a supervisor when unsure. Unit 6 teaches you how to pick the best response in work scenarios.
2. Accuracy. Address and number checking is the same skill as name and number comparison in unit 5. Practice spotting one wrong digit in a ZIP+4 code or a street number.
3. Honest self-description. Questions about your work style often ask the same thing in different ways. Answer as you really work on a good day; inconsistent answers can hurt more than modest ones.
4. Money skills. For retail jobs, practice making change and simple totals (unit 4).
5. Logistics. Take it on a computer in a quiet place, with a steady internet connection, when you are rested. Don't leave it to the last hour of the window.

After the assessment, USPS reviews eligible applicants for each posting. Many postal jobs also need a valid driver's license with a safe driving record (for carriers), a background check, a drug screening and a medical assessment for some roles. Read the posting's requirements before you apply.

Veterans. USPS applies veterans' preference to its assessments. If you are a veteran, have your DD-214 ready when you apply.

Where to look: the USPS careers site and its exam page are the only official sources. This lesson describes the process as USPS presents it in its guide; check the current posting, because USPS updates its hiring steps.
""",
  """
Keisha applies to a City Carrier Assistant posting on a Monday night. Tuesday at noon, an email arrives with her 474 assessment link. She reads the instructions that evening, takes the assessment Wednesday morning at home on a laptop, and answers each work-style question the way she really works. She also checks that her driver's license and driving record meet the posting's requirements, because carriers drive postal vehicles.
""",
  [("Virtual Entry Assessment (VEA)", "The online Postal Service assessment for many entry-level jobs, with versions 474, 475, 476 and 477."),
   ("474", "The VEA for mail carrier jobs."),
   ("477", "The VEA for customer service (retail and window clerk) jobs.")],
  "Find one Postal Service posting near you. Write down the job, which assessment (474 to 477) it needs, the driving or other requirements, and the posting's closing date.",
  [("Which Virtual Entry Assessment goes with mail carrier jobs?",
    ["474", "475", "476", "477"], 0,
    "USPS lists 474 for mail carriers, 475 mail handlers, 476 mail processing and 477 customer service."),
   ("A website asks you to pay a fee to 'register for the postal exam.' What should you conclude?",
    ["It is not USPS, because USPS does not charge for applying or exams", "It is the official way to get an earlier test date", "The fee is required for carrier jobs only", "It is a normal state civil service fee"], 0,
    "USPS states it does not charge for employment information, applying or exams."),
   ("After applying to a posting that needs the VEA, what is the most important thing to do?",
    ["Watch your email daily and finish the assessment well before the time limit", "Wait for a paper letter in the mail", "Call the post office every day", "Study only the old Postal Exam 473"], 0,
    "The invitation comes by email and has a limited window, so check email (and spam) and finish early.")],
  [("Match each assessment to its job group: 475, 476, 477.", "475 Mail Handler, 476 Mail Processing, 477 Customer Service."),
   ("Why should you answer work-style questions as you really work?", "These questions often repeat ideas in different words; inconsistent or exaggerated answers can lower your result, while honest answers about good work habits fit what the job needs.")],
  [H.USPS, H.USPS_EXAMS]),

L("State, county and city exams: announcements, lists and the rule of three",
  "Read a state or local exam announcement, and explain eligible lists, open competitive and promotional exams, canvass letters and the rule of three.",
  """
Most civil service exams are given by state, county and city governments. Each has a civil service commission, a personnel department, or a human resources office that announces exams, scores them, and keeps the lists. Large cities and many counties run their own exams separate from the state.

The exam announcement. This is the most important document you will read. It usually lists:
- The title (for example, Clerk 1 or Office Assistant), the salary range and where the jobs are.
- Minimum qualifications: education, experience, licenses, residency rules, age limits for some public safety jobs.
- The subjects of examination: for instance "spelling, alphabetizing, office record keeping, operations with letters and numbers." Study exactly these.
- The test date, location, length, and whether calculators are allowed.
- How to apply, the deadline, and any fee (and how to ask for a fee waiver if one exists).
- Whether the exam is open competitive (open to the public) or promotional (only for current employees in certain titles).

Some governments test continuously: you can apply and test at any time, often online, and your score goes on a continuous list.

Eligible lists. After scoring, everyone who passes goes on a list in score order. In New York State, for example, a list generally lasts at least one year and can be extended up to four. Promotional lists are usually used before open competitive lists for the same title.

Canvass letters. When an agency has an opening, it may send a canvass letter (or email) to people near the top of the list, asking whether they are interested in a specific location, schedule and pay. A canvass is not a job offer, but not answering usually counts as declining. Many people lose their place this way. Answer every canvass, even to say "not interested in this location."

The rule of three. Many systems limit hiring to the top of the list. Under a rule of three, the appointing officer must choose from the three highest-ranked people who are willing to accept the job. People tied at the same score count together, so a tie can make the group larger. Some states use a rule of one, rule of five, or "bands" of scores instead. The announcement or the civil service rules say which applies.

Provisional and temporary appointments. When no list exists, an agency may hire someone provisionally. A provisional employee usually must take the next exam for that title and reach a reachable rank to stay. If you are hired provisionally, ask when the exam will be held.

Exam waivers. Some governments waive written exams for certain titles during shortages. New York's NY HELPS program, for example, has temporarily removed the exam requirement for many state jobs. Programs like this change, so always check the announcement.

Local differences you will meet:
- Residency: some cities require you to live in the city or county, or give residency credit.
- Fees: some exams charge a fee; others are free.
- Scores: many lists use a 70 passing point on a 100-point scale, but not all. The announcement says how the exam is scored.

How to keep track: make a simple table of every exam you take, with the title, date, score, list number, and the date the list expires. Update your address with each civil service office when you move.
""",
  """
Luis takes a county Clerk exam and scores 92. He is ranked 7th. The county canvasses the top 10 for two openings across town; Luis answers that he wants one of them. Under the rule of three, as people ahead of him decline or are hired, Luis moves into the top three and is interviewed. Because he answered the canvass, he stays on the list for future openings too.
""",
  [("Exam announcement", "The official notice that lists a test's subjects, qualifications, date, fee and how to apply."),
   ("Canvass letter", "A notice asking people on a list whether they want a specific opening; not answering often counts as declining."),
   ("Rule of three", "A rule that the hiring officer choose from the three highest-ranked people willing to accept the job.")],
  "Find a state, county or city exam announcement near you. Copy its subjects of examination, minimum qualifications, the test date and the deadline. Then list which units of this course match its subjects.",
  [("Where do you find the exact subjects a state or local exam will cover?",
    ["In the exam announcement", "On a social media post about the test", "In a federal USAJOBS posting", "Only by calling the agency after the test"], 0,
    "The announcement lists the subjects of examination; study exactly those."),
   ("A canvass letter asks if you want an opening across the county. You don't want that location. What should you do?",
    ["Answer and say you are not interested in that location", "Ignore it, since it isn't a job offer", "Withdraw from the whole list", "Retake the exam"], 0,
    "Not answering usually counts as declining; answering keeps your standing for other openings."),
   ("Under a rule of three, who can the hiring officer choose?",
    ["Any of the three highest-ranked people willing to accept the job", "Only the single top scorer", "Anyone who passed, in any order", "Only current employees"], 0,
    "The choice is among the top three willing eligibles (ties at a score count together).")],
  [("What is the difference between open competitive and promotional exams?", "Open competitive exams are open to anyone who meets the minimum qualifications; promotional exams are only for current employees in certain titles and status."),
   ("You were hired provisionally. What should you ask?", "When the civil service exam for your title will be held, because provisional employees usually must take it and rank high enough to stay.")],
  [H.NYCS, H.NJCSC, H.CALHR, H.PA]),

L("Veterans' preference and other hiring preferences",
  "Explain how federal veterans' preference works under numerical scoring and category rating, and where to check state and local preference rules.",
  """
Veterans' preference is a legal advantage in government hiring for many people who served in the U.S. armed forces, and in some cases for their spouses, widows or widowers, and mothers. It does not guarantee a job, and it does not apply to every kind of hiring, but it can change your place on a list a great deal.

Federal veterans' preference. Under federal law (title 5 of the U.S. Code), preference works in two ways, depending on how an agency ranks applicants.

1. Numerical scoring and the rule of three. When applicants get numeric scores, preference eligibles have points added to a passing score:
- 5 points (often written TP) for many veterans who served during a war or certain other qualifying periods or campaigns.
- 10 points for veterans with a service-connected disability and certain others. Applicants claiming 10-point preference generally fill out Standard Form 15 (SF-15) and attach proof.
- A 0-point sole survivorship preference gives no points but lists the person ahead of non-preference applicants with the same score.
Selection then comes from the top under the rule of three, and an agency cannot pass over a preference eligible to pick a lower-ranked non-veteran without approval.

2. Category rating. Many agencies now place applicants in quality categories (such as Best Qualified) instead of using points. Veterans' preference then works by placement: preference eligibles are listed ahead of non-preference applicants in the same category. Veterans with a compensable service-connected disability of 10 percent or more go to the top of the highest category, except for certain scientific and professional jobs at GS-9 and above.

Proof. Most veterans upload a DD-214 (member 4 copy or another copy that shows the character of service) and, for disability preference, a letter from the Department of Veterans Affairs. Read the announcement's list of documents; missing proof is a common reason preference is not applied.

State and local preference. Most states also give veterans' preference for state jobs, and many counties and cities do as well. The rules differ: some add points to passing scores (often 5 or 10, sometimes more for disabled veterans), some give preference only once in a lifetime, and some apply it only to the first appointment, not to promotions. A few states give absolute preference in limited cases. Your state's civil service rules or the exam announcement explain it, and you usually must claim it in writing by a deadline.

Other preferences and programs you may see:
- Military spouse and family programs in federal hiring.
- Disability hiring paths, such as the federal Schedule A authority for people with disabilities, which lets agencies hire without the usual competition. Check current OPM guidance for the documents needed.
- Residency credit in some cities and counties.
- Former employees who were laid off, who may get reinstatement or layoff-list priority.

These are hiring authorities, not tests, so the exam skills in this course still matter: you usually must pass the exam or be found qualified before any preference is applied.

Fairness note. Preference is the law, set by elected officials to recognize service. Whether or not you are a veteran, you compete best by scoring as high as you can and applying to many lists.
""",
  """
Two applicants pass a city exam with scores of 86. Alicia is a veteran who served during a qualifying period, and the city adds 5 points for veterans on open competitive lists. She claimed it on time with her DD-214, so her final score is 91. Ben has no preference, so he stays at 86. If Alicia had forgotten to claim preference before the list was set, the city might not have added the points.
""",
  [("Veterans' preference", "A legal hiring advantage for many veterans (and some family members), applied as points or as placement in a category."),
   ("SF-15", "The federal form used to claim 10-point veterans' preference, filed with proof."),
   ("DD-214", "The military discharge document most veterans use to prove service and character of discharge.")],
  "Look up your state's veterans' preference rule for civil service (search your state civil service or personnel site for 'veterans credit'). Write down how many points it adds, when you must claim it, and whether it applies to promotions.",
  [("Under federal numerical scoring, how many points are generally added for a veteran with a service-connected disability?",
    ["10 points", "5 points", "15 points", "No points; the veteran is hired automatically"], 0,
    "Disabled veterans generally receive 10 points; many other veterans receive 5."),
   ("How does federal veterans' preference work under category rating?",
    ["Preference eligibles are listed ahead of non-preference applicants in the same category", "Veterans skip the qualifications review", "Ten points are added to every applicant", "Veterans are placed in the lowest category"], 0,
    "Under category rating, preference is applied by placing preference eligibles first within their category."),
   ("Which document do most veterans use to prove their service?",
    ["DD-214", "SF-50", "W-2", "I-9"], 0,
    "The DD-214 shows dates and character of service.")],
  [("Name one way state preference rules may differ from federal rules.", "Examples: different point amounts, preference used only once, preference for the first appointment but not promotions, or a deadline for claiming it."),
   ("Does veterans' preference replace passing the exam?", "No. In most systems you must pass the exam or be found qualified first; preference then adds points or changes placement.")],
  [H.OPM_VET, H.FEDSHIREVETS, H.USAJOBS_HELP]),

]}
