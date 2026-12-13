import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('cs_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L; H = _h

UNIT = {
"title": "Certifications, your state's system and test day",
"summary": "The licenses and certifications government jobs commonly require, how to find your own state's civil service exams and job site, applications and training-and-experience ratings, oral boards, and a test-day and after-the-test plan.",
"lessons": [

L("Licenses and certifications government jobs ask for",
  "Identify the licenses and certifications common in government jobs, who issues each, and how to check what a specific job requires.",
  """
Many government jobs require a license or certification on top of (or instead of) a written exam. The job announcement lists them under minimum qualifications, sometimes with a deadline ("must obtain within 6 months of hire"). Knowing who issues each one, and how long it takes, helps you plan. This lesson describes the most common ones. Requirements change and differ by state, so always confirm with the issuing agency.

Commercial driver's license (CDL). Needed for driving buses, snowplows, garbage trucks, dump trucks and other large vehicles, a big share of public works and transit jobs. States issue CDLs under federal rules from the Federal Motor Carrier Safety Administration (FMCSA). Since February 7, 2022, people getting a Class A or Class B CDL for the first time, upgrading from B to A, or getting a first-time passenger (P), school bus (S) or hazardous materials (H) endorsement must complete entry-level driver training (ELDT) from a provider listed on FMCSA's Training Provider Registry before taking the relevant skills or knowledge test. Drivers who held those credentials before that date aren't covered. Some public employers pay for CDL training for new hires; read the announcement.

EMT and paramedic. Fire departments, ambulance services and some police and corrections jobs require emergency medical technician (EMT) certification. Most states use the National Registry of Emergency Medical Technicians (NREMT) exam as part of licensing. The EMT cognitive exam is computer-adaptive (prep sources and county EMS offices describe it as 70 to 120 questions in up to 2 hours), and candidates must also pass a state-approved psychomotor (skills) exam. The state EMS office issues the license.

Certified nursing assistant (CNA). Public hospitals, state veterans' homes and county nursing homes hire CNAs. Federal rules (42 CFR 483.152) require state-approved training programs of at least 75 clock hours, including at least 16 hours of supervised practical training, followed by a competency evaluation. Passing puts you on your state's nurse aide registry.

Peace officer (POST) certification. Sworn law enforcement officers must complete an academy approved by their state's POST agency (unit 6). Some agencies hire recruits and send them to the academy; others prefer candidates who are already certified.

Water and wastewater operator certification. Public water systems must use operators certified by the state under rules guided by the U.S. EPA. Certification usually has levels (grades) based on system size and complexity, with experience requirements and an exam at each level.

Other common ones:
- Notary public: commissioned by the state (often the secretary of state); helpful for clerical and court jobs.
- Food safety: school cafeteria and institutional food jobs often need a food handler card or a food protection manager certificate, as state or local health rules require.
- Pesticide applicator, building inspector, plumbing and electrical licenses: required for parks, inspections and facilities jobs; issued by state agencies or code organizations.
- OSHA Outreach (10-hour and 30-hour) cards: voluntary safety training that many construction and maintenance employers ask for. They're training cards, not licenses.
- Teaching licenses: issued by the state education agency (see McLearn's Praxis and teacher courses).
- IT and cybersecurity certifications: some federal and state IT jobs ask for industry certifications for certain security roles. The announcement names them.
- Typing or keyboarding certificates: some agencies accept a certificate of words per minute from an approved site.

How to check requirements:
1. Read the announcement's minimum qualifications and "special requirements."
2. Use CareerOneStop's License Finder and Certification Finder (U.S. Department of Labor) to see what your state requires and who issues it.
3. Check the issuing agency's own site for fees, exams, and renewal rules.
4. Ask the hiring agency whether it pays for training or lets you earn the credential after hire.

Free or low-cost paths. Workforce programs at American Job Centers, community colleges and some employers can cover training costs for CDLs, CNAs and other credentials. Ask before paying out of pocket.
""",
  """
Tasha wants a city transit bus operator job. The announcement requires a Class B CDL with a passenger (P) endorsement within 90 days of hire, and says the city provides training. Because she has never held a CDL, she'll need entry-level driver training from a provider on FMCSA's Training Provider Registry before her skills test. She confirms the city's program is on the registry, applies, and studies her state's CDL manual for the knowledge test.
""",
  [("Entry-level driver training (ELDT)", "Required CDL training, since February 7, 2022, from a provider on FMCSA's Training Provider Registry."),
   ("NREMT", "The National Registry of Emergency Medical Technicians, whose exams most states use for EMT licensing."),
   ("Nurse aide registry", "The state list of people who completed approved CNA training and passed the competency evaluation.")],
  "Pick three government jobs you might want. For each, list every license or certification the announcement asks for, who issues it, how long it takes to get, and whether the employer pays for training.",
  [("Since February 7, 2022, a first-time Class A CDL applicant must first complete training from",
    ["a provider listed on FMCSA's Training Provider Registry", "any driving school of their choice", "the Postal Service", "an OSHA Outreach trainer"], 0,
    "ELDT must come from a registered provider on FMCSA's Training Provider Registry."),
   ("Under federal rules, state-approved nurse aide training must include at least",
    ["75 clock hours, with at least 16 hours of supervised practical training", "10 hours online", "300 hours in a hospital", "One week of observation only"], 0,
    "42 CFR 483.152 sets a 75-hour minimum with 16 supervised practical hours."),
   ("Which tool lists the occupational licenses each state requires?",
    ["CareerOneStop's License Finder", "USAJOBS resume builder", "The USPS Virtual Entry Assessment", "A typing test"], 0,
    "CareerOneStop's License Finder (U.S. Department of Labor) lists licenses by state.")],
  [("Which certifications might a firefighter applicant need besides passing the written and physical tests?", "Often EMT certification (state license, frequently through the NREMT exam), and sometimes a driver's license class or endorsement; check the department's requirements."),
   ("Is an OSHA 10-hour card a license?", "No. It's a voluntary safety training card; some employers ask for it.")],
  [H.FMCSA_TPR, H.FMCSA_CDL, H.NREMT, H.CFR_CNA, H.CAREER_LIC, H.CAREER_CERT, H.OSHA_OUT, H.EPA_OPS]),

L("Your state's civil service system: finding your exams",
  "Find your state's official jobs site and exam announcements, and the county and city systems near you.",
  """
Every state runs its own hiring system, and the names differ: a civil service commission, a state personnel board, a department of administrative services, a human resources division. Some states give many written exams (New York, New Jersey and Pennsylvania are well known for it); others mostly rate training and experience or hire through structured interviews. This lesson shows you how to find your state's system, and McLearn's state guide (the "Government jobs in my state" page) links each state's official jobs site.

Step 1: Find the state's official jobs site. Every state has one. Examples checked for this course: New York posts state jobs at StateJobsNY and exams through the Department of Civil Service; California uses CalCareers; Pennsylvania uses employment.pa.gov for both civil service and non-civil service jobs; Florida uses People First (jobs.myflorida.com); Mississippi uses the State Personnel Board (mspb.ms.gov); Texas agencies post through the state's CAPPS Recruit system or their own career pages. Make sure the site ends in .gov or is linked from your state's .gov site. Third-party job boards copy postings, sometimes out of date, and some charge fees the state doesn't.

Step 2: Learn how your state tests. On the state site, look for "exams," "how to apply," or "civil service." Find out:
- Whether exams are scheduled (given on set dates) or continuous (apply and test any time).
- Whether you test once for a whole series of titles. New York, for example, notes that one clerical test can cover many titles.
- How scores and lists work, and how long lists last.
- Whether some jobs skip the exam (temporary waivers, non-competitive titles, training-and-experience ratings).
- Veterans' credit rules.
- Residency requirements.

Step 3: Check counties, cities and other public employers. Local governments often hire more people than the state in your area: county clerks, sheriff's offices, city water departments, school districts, transit authorities, public hospitals, housing authorities. Each may have its own civil service commission or human resources office. Some states run exams for local governments (New Jersey's Civil Service Commission covers state, county and municipal titles); others leave it to each local government. Search "[your county] civil service exams" and "[your city] jobs," and look for .gov sites. Many local governments post on governmentjobs.com (NEOGOV), which is a real platform used by many agencies; apply only through links from the government's own site.

Step 4: Federal and postal jobs in your area. USAJOBS lets you search by city and state; many federal jobs are outside Washington, D.C. USPS posts local jobs on its careers site.

Step 5: Sign up for alerts. Most state, county and federal job sites offer email alerts for new postings and exam announcements. Because some exams are given only once every year or two, an alert can be the difference between testing and missing it.

Step 6: Keep a tracker. List each exam: title, jurisdiction, date, score, rank, list expiration, and contact. Update your address with each office if you move.

Using McLearn's state guide. Set your state in McLearn (Settings or the My state page), then open "Government jobs in my state." It shows your state's official jobs site, USAJOBS, USPS careers and the main certification links, and reminds you which questions to ask. McLearn checked each state's link by search on the date shown, but agencies move pages, so if a link fails, go to your state's main .gov site and look for "jobs" or "careers," as USA.gov advises.

One honest caution: the exact rules for every state, county and city can't fit in one course, and they change. The announcement and the official site always win over any study guide, including this one.
""",
  """
Aaliyah lives in Ohio. On careers.ohio.gov she sets alerts for administrative jobs. She learns some state positions use exams while others rely on resumes and interviews. Her county's site shows a civil service exam for Account Clerk in March, and her city's site posts 311 call-center jobs. She also searches USAJOBS for federal jobs in Columbus. Her tracker now has five openings, each with a date.
""",
  [("State jobs site", "The official .gov website where a state posts its job openings and exam announcements."),
   ("Continuous recruitment", "An exam or job posting that accepts applications at any time instead of on a fixed date."),
   ("Job alert", "An email notice a jobs site sends when a new posting matches your saved search.")],
  "Set your state in McLearn and open the Government jobs in my state page. Then find your state's jobs site, your county's civil service or HR page, and your city's jobs page. Sign up for at least two job alerts and start your exam tracker.",
  [("How can you check that a state jobs site is official?",
    ["It ends in .gov or is linked from the state's .gov website", "It has the most job listings", "It appears first in a search ad", "It charges an application fee"], 0,
    "Official state sites end in .gov or are linked from the state's .gov site."),
   ("Why should you check county and city governments, not just the state?",
    ["They run their own hiring and often have many local jobs", "They use the same exam as the federal government", "State jobs are not available to the public", "Counties do not hire without the state"], 0,
    "Local governments often have their own civil service systems and many openings."),
   ("An exam announcement and a study guide disagree about the test's subjects. Which should you follow?",
    ["The official announcement", "The study guide", "Whichever lists more subjects", "A social media post"], 0,
    "The official announcement always governs.")],
  [("List three things to find out about how your state tests applicants.", "Any three of: scheduled or continuous exams; whether one test covers many titles; how lists work and how long they last; which jobs skip the exam; veterans' credit; residency rules."),
   ("What is governmentjobs.com, and how should you use it safely?", "A hiring platform many governments use; apply through links from the government's own .gov site to be sure the posting is real.")],
  [H.USAGOV_JOBS, H.USAGOV_STATES, H.NYCS, H.CALHR, H.PA, H.USAJOBS]),

L("Applications, minimum qualifications and training-and-experience ratings",
  "Complete government applications that pass the minimum-qualifications review, and answer training-and-experience questions accurately and fully.",
  """
Many applicants never reach the exam because their application doesn't clearly show they meet the minimum qualifications. Others take exams that are really ratings of training and experience (T&E), where the application is the test. This lesson helps you get through both.

Minimum qualifications (MQs). Every announcement lists them: education, experience, licenses, sometimes age or residency. Screeners compare your application to the MQs, often quickly and literally.
- Use the announcement's words. If it asks for "two years of clerical experience including record keeping," your application should say "record keeping" and show dates adding up to two years.
- Show full dates (month and year) and hours per week. Part-time work often counts proportionally: two years at 20 hours a week may count as one year full-time.
- Count everything that qualifies: paid jobs, volunteer work, military service, internships, if the announcement allows.
- Attach required documents: transcripts, license copies, DD-214. "Will provide later" often means "screened out."
- Answer every question. A blank can be read as "no."
- Write "See resume" only if the system says that's acceptable; many government applications require the information in the application itself.

Training-and-experience (T&E) exams. Instead of a written test, you answer questions about your background, and your answers are scored. New York describes T&E exams for some titles that use a "structured resume" asking about professional experience, education and continuing education; some local governments rank applicants for health care, mental health and attorney titles this way. Formats include:
- Checklists: "Which of these tasks have you performed?" with a rating of how often or at what level.
- Experience questions: "How many years of experience do you have supervising staff?"
- Short written descriptions of specific experiences.

How to answer T&E questions:
- Read each statement exactly. "Performed independently" differs from "assisted with."
- Claim every task you've truly done, at the level you did it. Many people underrate themselves out of modesty and lose points.
- Never exaggerate. T&E answers are checked against your application, references and sometimes documents; false claims can disqualify you or lead to firing later.
- Keep your application consistent. If you claim five years of payroll experience, your job history must show it.

Writing a strong work history entry:
- Job title, employer, city and state, dates (month/year), hours per week.
- Duties as action statements with numbers when possible: "Processed about 60 benefit applications a week," "Answered 80 to 100 calls a day," "Maintained files for 400 cases."
- Tools and systems used: spreadsheets, case management systems, cash registers.
- Results: "Cut the filing backlog from 3 weeks to 4 days."

Federal resumes are similar but have their own rules (unit 1): match the specialized experience, show hours per week, and keep to the current page limit.

After you apply. You may get a notice that you qualified, that you were rejected for not meeting MQs, or a test date. If rejected, read why. Many systems allow an appeal or a review within a short deadline, and a clear explanation of how your experience meets the MQs can reverse the decision.

Common mistakes:
- Applying to a title you aren't eligible for (promotional only, or residency required).
- Missing the deadline; many systems close at midnight or at 5 p.m. on the closing date.
- Using a nickname on one application and a legal name on another, so records don't match.
- Not updating your email or address.
""",
  """
The announcement for Senior Clerk asks for "two years of full-time clerical experience, including maintaining financial records." Jordan worked 3 years at 20 hours a week as a bookkeeping assistant (equal to 1.5 years full-time) and 1 year full-time as a receptionist who also kept the petty-cash log. On the application, Jordan lists hours per week for each job and writes "maintained petty-cash and deposit records daily" under the receptionist job. Total: 2.5 years full-time equivalent, with financial records shown in both jobs. Jordan qualifies.
""",
  [("Minimum qualifications (MQs)", "The education, experience and other requirements an applicant must meet to be considered."),
   ("Training and experience (T&E) exam", "An exam that scores your answers about your education and work history instead of a written test."),
   ("Full-time equivalent", "Part-time experience converted to full-time terms, such as two years at half time counting as one year.")],
  "Rewrite one job from your work history as a government application entry: title, employer, dates, hours per week, four action statements with numbers, tools used and one result. Then compare it with the MQs of a real announcement.",
  [("An announcement asks for 'one year of full-time experience.' You worked 24 months at 20 hours a week (full-time is 40). How is this often counted?",
    ["As one year of full-time experience", "As two years of full-time experience", "As six months of full-time experience", "It never counts"], 0,
    "Part-time work is often prorated: 24 months at half time equals 12 months full time."),
   ("On a T&E questionnaire, what should you do with tasks you have actually performed?",
    ["Claim them at the level you really did them", "Leave them off to look modest", "Rate them all at the highest level", "Claim only tasks from your current job"], 0,
    "Accurate, complete claims earn the points you deserve; exaggeration can disqualify you."),
   ("Your application was rejected for not meeting minimum qualifications, but you believe you do. What is the best step?",
    ["Read the reason and request a review or appeal before the deadline, explaining how you qualify", "Apply again next year", "Ignore it", "Call the hiring manager at home"], 0,
    "Many systems allow a review; a clear explanation can reverse a screening decision.")],
  [("Write an action statement with a number for a front-desk job.", "Example: 'Greeted and checked in about 120 visitors a day and scheduled 30 appointments a week.'"),
   ("Why should your name be the same on every application?", "So records, test results, background checks and lists match; mismatches can delay or block hiring.")],
  [H.NYCS, H.USAJOBS_HELP, H.CAREER]),

L("Oral boards and structured interviews",
  "Prepare for and answer structured interview and oral board questions using clear, specific examples.",
  """
After the written test, many government jobs use an oral board (a panel interview) or a structured interview. In some systems, the oral board is scored and counts as part of your final exam score. Public safety agencies almost always use one. The good news: structured interviews are designed to be fair and predictable, so preparation pays off.

What "structured" means. Every candidate gets the same questions, in the same order, scored with the same rating guide. Panelists usually take notes and rate each answer on a scale (for example, 1 to 5) against preset "benchmarks." They may not ask follow-up questions or give feedback. A silent panel is normal; it doesn't mean you're doing badly.

Common question types:
- Behavioral (past): "Tell us about a time you dealt with an angry customer." These assume past behavior predicts future behavior.
- Situational (future): "What would you do if you saw a coworker take money from the cash drawer?" These are spoken situational judgment questions (unit 6).
- Job knowledge: "What are the steps in processing a records request?"
- Motivation and fit: "Why do you want to work for the county?" "What do you know about this department?"

The STAR method for behavioral questions:
- Situation: where and when, briefly.
- Task: what you were responsible for.
- Action: what YOU did, in steps. This is the most important part; panelists score your actions.
- Result: what happened, with numbers if possible, and what you learned.
A good STAR answer takes 1 to 2 minutes.

Situational questions. Use the same values as written SJTs: safety first, follow policy, involve your supervisor when appropriate, treat people fairly, be honest, document. Think aloud: "First I would make sure no one was in danger. Then..." Panelists often score whether you covered key points, so a complete, organized answer beats a clever short one.

Preparing:
1. Study the job description and the agency's mission. Note the main duties and skills.
2. Write 8 to 10 STAR stories from work, school, volunteering, military or family life that show customer service, teamwork, handling conflict, solving a problem, a mistake you fixed, following a rule you disagreed with, working under pressure, and leadership.
3. Practice aloud with a timer, ideally with someone playing a silent panel.
4. Prepare a 1-minute introduction ("Tell us about yourself") focused on experience related to the job.
5. Prepare two questions to ask if invited, about training or what success looks like in the first year.

On the day:
- Arrive early, dressed in business or business-casual clothing (public safety boards often expect a suit or equivalent).
- Bring copies of your application and any documents requested.
- Greet each panelist, sit upright, and make eye contact with the whole panel as you speak.
- If you don't understand a question, ask to have it repeated. If you go blank, it's acceptable to pause and say, "Let me think for a moment."
- Don't criticize past employers, and don't guess wildly at job knowledge. "I'm not sure of the exact procedure; I would check the policy manual and ask my supervisor" is a reasonable answer.

Accommodations. If you have a disability, you can ask for reasonable accommodations in the interview, as in the written test (lesson 5). Ask early, through the contact on the notice.

After the board. Send a short thank-you if the agency allows contact; some public safety processes don't. Your score may combine with the written test to set your list rank.
""",
  """
Question: "Tell us about a time you had to deal with an upset customer."
Answer (STAR): "At the pharmacy where I worked (S), a customer's prescription wasn't ready after two visits, and I was at the counter (T). I apologized, listened without interrupting, and checked the system; the insurance claim had been rejected. I called the insurer with him at the counter, fixed a coding error, and had the pharmacist fill it while he waited (A). He left with his medicine in 20 minutes and later filed a compliment. I learned to check the whole process, not just the counter (R)."
""",
  [("Oral board", "A panel interview, often scored, used in government hiring, especially for public safety jobs."),
   ("Structured interview", "An interview where every candidate gets the same questions, scored with the same rating guide."),
   ("STAR method", "A way to answer behavioral questions: Situation, Task, Action, Result.")],
  "Write five STAR stories using the topics in this lesson. Record yourself answering three of them aloud, and check each answer for a clear action and a result in under 2 minutes.",
  [("In a structured interview, the panel takes notes and asks no follow-up questions. What does this most likely mean?",
    ["It is the normal structured format, not a sign of how you're doing", "You are failing the interview", "The panel didn't hear you", "The interview is over"], 0,
    "Structured panels often stay neutral and follow the same script with every candidate."),
   ("In the STAR method, which part do panelists usually score most heavily?",
    ["Action: what you did", "Situation: the setting", "The length of the story", "Your job title at the time"], 0,
    "Your specific actions show the skills the board rates."),
   ("You're asked a job-knowledge question and don't know the exact procedure. What is the best answer?",
    ["Say you'd check the policy and ask your supervisor, and explain your general approach", "Make up a detailed procedure", "Refuse to answer", "Change the subject to your strengths"], 0,
    "Honest, responsible answers score better than guesses.")],
  [("Write a 1-minute introduction for a county clerk interview.", "Example: name, 3 to 4 years of relevant experience (records, customer service, data entry), one result with a number, and why you want public service in this county."),
   ("List four topics your STAR stories should cover.", "Any four: customer service, teamwork, conflict, a problem solved, a mistake fixed, following a rule you disagreed with, pressure, leadership.")],
  [H.OPM, H.USAJOBS_HELP, H.ADA]),

L("Test day, accommodations and what happens after",
  "Prepare a test-day plan, request testing accommodations, and follow up on scores, lists and background steps after the exam.",
  """
Good preparation can be lost to a missed admission notice, the wrong ID or a late arrival. This lesson turns everything into a checklist, then explains what happens after the test.

Two weeks before:
- Read the admission notice or test confirmation. Note the date, time, address, room, what to bring and what's banned (phones, smartwatches, calculators unless allowed).
- Check that your name on the notice matches your ID exactly.
- Take at least one full-length timed practice exam in this course under test conditions. Review every wrong answer and its why-not note.
- If you need accommodations and haven't requested them, do it now (see below), though many agencies want requests much earlier, often with the application.

The week before:
- Shift your sleep toward the test time if the test is early.
- Light review only: your own list of missed spelling words, coding tips, and the rules you keep forgetting.
- Do a trial trip to the test site at the same time of day, if you can, to check traffic, parking and the entrance.

The day before:
- Pack: admission notice (printed if required), government photo ID, allowed pencils (often No. 2) and eraser, an allowed calculator if permitted, a watch without smart features if allowed, water and a snack for breaks if permitted, and layers for a cold or warm room.
- No all-night studying. Sleep helps memory and attention more than one more hour of review.

Test day:
- Eat a normal meal. Arrive 30 minutes early; many sites close the doors at the start time.
- Listen to and read every direction. Scoring rules, time per section and answer-marking rules are in the directions.
- For online tests at home (USA Hire, USPS VEA and others): use a reliable computer and connection, close other programs, silence your phone, and follow the proctoring rules exactly.
- Use your pacing plan (unit 5). Answer everything if blanks earn nothing.
- If something goes wrong (a misprinted page, a broken calculator, illness), tell the proctor immediately; problems reported afterward are harder to fix.

Testing accommodations. Under the Americans with Disabilities Act and related laws, people with disabilities can request reasonable testing accommodations, such as extra time, a separate room, large print, a reader, breaks, or assistive technology. Federal applicants request them through the process in the job announcement or the assessment invitation. Steps:
1. Find the accommodation instructions in the announcement or notice; there's usually a deadline.
2. Submit the request with the documentation asked for (often a recent letter from a qualified professional describing the disability and the needed accommodation).
3. Keep copies and confirm the approval before test day.
Religious observances that conflict with the test date can also lead to an alternate date in many systems; ask early.

After the test:
- Scores. You'll get a score notice by mail or online, sometimes weeks or months later for large exams. It may show your score and rank or list number.
- Appeals or key review. Some systems let you review the answer key or appeal specific items, with short deadlines. Check the notice.
- Lists. If you passed, you're on an eligible list. Watch for canvass letters and answer every one (unit 1).
- Next steps. Interviews, background checks, medical or physical tests, and references can follow. Keep your documents ready.
- If you didn't pass or ranked low: most exams are given again. Use your category results to plan study, and apply to other titles and jurisdictions in the meantime.

Protect yourself from scams. Government agencies don't sell guaranteed test answers or guaranteed jobs, and federal and postal applications are free. Be wary of anyone asking for money to "secure a spot," or emails from free email accounts claiming to be the government. When in doubt, contact the agency using information from its official .gov site.

Finally, remember the purpose. Civil service exams exist so that people are hired fairly for skills they can show. You've built those skills. Plan, rest, and show them.
""",
  """
Ray's county exam is Saturday at 9 a.m. On Monday he rereads the admission notice: photo ID, No. 2 pencils, no calculators, doors close at 9:00. He notices the notice says "Raymond" while his license says "Ray," and he calls the county, which confirms a note on his file. On Thursday he drives to the site at 8:15 a.m. to check parking. Friday he reviews his spelling list for 30 minutes and goes to bed early. Saturday he arrives at 8:25.
""",
  [("Admission notice", "The official notice that gives your test date, time, place and what to bring."),
   ("Testing accommodation", "A change to how a test is given, such as extra time or a separate room, for a person with a disability."),
   ("Key review", "A chance some systems give to review the answer key and challenge specific items after the test.")],
  "Write your own test-day checklist for an exam you plan to take: the documents to bring, banned items, travel plan, arrival time, and a pacing plan for each section. If you need accommodations, write down the deadline and the documents you'll request.",
  [("Your admission notice name doesn't match your ID exactly. What should you do?",
    ["Contact the testing agency before test day to fix or confirm it", "Ignore it", "Bring a friend to vouch for you", "Use a different ID with a nickname"], 0,
    "Mismatched names can keep you out of the test; resolve it with the agency before test day."),
   ("When should you usually request testing accommodations?",
    ["As early as the announcement allows, often with the application, by the stated deadline", "On the morning of the test", "After you get your score", "Only if the test is online"], 0,
    "Requests usually have deadlines and need documentation, so ask early."),
   ("Someone offers to guarantee you a place on a civil service list for a fee. What should you conclude?",
    ["It is likely a scam; agencies don't sell list placement", "It is an official fast-track program", "It is required for state jobs", "It is how veterans' preference is applied"], 0,
    "Government agencies don't sell guaranteed placement or jobs.")],
  [("List five items to bring to a paper-based civil service exam.", "Admission notice, photo ID, allowed pencils, eraser, allowed watch or calculator if permitted (plus water and layers if allowed)."),
   ("You didn't pass this year. Name two useful next steps.", "Use category results to plan study for the next exam; apply to other titles and jurisdictions meanwhile.")],
  [H.ADA, H.NYCS_HOW, H.USAJOBS_HELP, ["FTC: job scams", "https://consumer.ftc.gov/articles/job-scams"]]),

]}
