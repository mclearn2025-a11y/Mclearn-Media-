import importlib.util as _u, os as _o
_s = _u.spec_from_file_location('wk_lesson', _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'lesson.py')); _h = _u.module_from_spec(_s); _s.loader.exec_module(_h)
L = _h.L

UNIT = {
"title": "WorkKeys and the National Career Readiness Certificate",
"summary": "What ACT WorkKeys is, every current WorkKeys test, how level scores and the Bronze to Platinum certificate work, and a study plan and test-day routine.",
"lessons": [

L("What ACT WorkKeys is and who uses it",
  "Describe the purpose of ACT WorkKeys, name the current WorkKeys tests, and identify the three tests that lead to the NCRC.",
  """
ACT WorkKeys is a set of tests, made by ACT, Inc. (the company behind the ACT college admission test), that measure skills people use at work. Instead of asking about school subjects, WorkKeys questions are set in jobs: a nurse's aide converting a dose, a warehouse lead reading a shipping chart, a cashier following a refund policy. Employers use the scores to screen and place workers, workforce centers use them to show job readiness, and many high schools and community colleges give the tests to students. Some states have given WorkKeys to every high school junior, although several have since dropped that requirement.

The current tests. ACT's WorkKeys assessments page lists these tests:
- Applied Math: workplace math, from simple money problems to multi-step conversions and best-value decisions.
- Graphic Literacy: reading tables, charts, graphs, diagrams, floor plans and dashboards.
- Workplace Documents: reading memos, procedures, policies, contracts and regulations, and applying them.
- Workplace Observation: watching workplace procedures and noticing details, steps and problems.
- Applied Technology: reasoning about basic electrical, mechanical, fluid and thermal systems.
- Business Writing: writing a short business response that is scored on clarity, organization and mechanics.
- Talent and Fit: questionnaires about work behaviors, interests and values. They have no right answers.
- Essential Skills: a newer ACT product listed on the same page. Read ACT's description for its current form.

The certificate. Three of these tests, Applied Math, Graphic Literacy and Workplace Documents, lead to the ACT WorkKeys National Career Readiness Certificate, usually shortened to NCRC. If you score at least level 3 on all three, you earn a certificate at the Bronze, Silver, Gold or Platinum level. That is why this course spends most of its time on those three tests.

What the tests are not. WorkKeys is not an IQ test or a personality test (except Talent and Fit, which are questionnaires), and it is not a pass/fail exam. Each test reports the highest level of skill you showed. Employers decide which levels a job needs, often using ACT's job profiles, which list the skill levels a specific job requires.

Where people take it. You usually test at an approved site: a high school, community college, workforce center or employer. Most testing is online. To find a site, ask your school counselor or your local American Job Center (find one on CareerOneStop), or use the test-site information on ACT's WorkKeys pages. Some sites charge a fee; many workforce programs cover it.
""",
  """
Maria wants a production job that lists "NCRC Silver or higher" in the posting. She learns that Silver means level 4 or higher on all three NCRC tests. She takes a diagnostic: Applied Math level 5, Graphic Literacy level 4, Workplace Documents level 3. Her certificate would be Bronze, because the lowest score sets the level. Her study plan: focus on Workplace Documents until she reaches level 4 or 5, and keep the other two from slipping.
""",
  [("ACT WorkKeys", "ACT's family of workplace skills tests, scored in skill levels rather than pass or fail."),
   ("NCRC", "National Career Readiness Certificate: earned by scoring level 3 or higher on Applied Math, Graphic Literacy and Workplace Documents."),
   ("Job profile", "An analysis of a specific job that lists the WorkKeys skill levels the job requires.")],
  "Find two job postings in your area (on a job board or CareerOneStop) that mention WorkKeys or the NCRC. Write down the level each asks for and which of the three tests would be hardest for you.",
  [("Which three WorkKeys tests lead to the National Career Readiness Certificate?",
    ["Applied Math, Graphic Literacy and Workplace Documents", "Applied Math, Applied Technology and Business Writing", "Workplace Observation, Talent and Fit", "Graphic Literacy, Workplace Observation and Business Writing"], 0,
    "The NCRC is based on Applied Math, Graphic Literacy and Workplace Documents. The other WorkKeys tests are separate."),
   ("How do the Talent and Fit assessments differ from the other WorkKeys tests?",
    ["They are timed math tests", "They are questionnaires with no right or wrong answers", "They are required for the NCRC", "They are only offered on paper"], 1,
    "Talent and Fit ask about behaviors, interests and values. There are no correct answers to study for."),
   ("A job posting asks for an NCRC. Who decides which level the job requires?",
    ["ACT, for every job in the country", "The employer, often using a WorkKeys job profile", "The test site", "The applicant"], 1,
    "Employers set the levels they want, often from ACT job profiles that analyze the skills the job uses.")],
  """
Why skills tests in hiring. Hiring by résumé alone rewards people who write good résumés. Skills tests give everyone a common measure, which can help career changers, people without degrees and people returning to work. The U.S. Department of Labor's O*NET database describes the skills and knowledge for hundreds of occupations, and WorkKeys levels are one way employers connect those skills to a test.

Job profiling. In a WorkKeys job profile, a trained profiler studies a job's real tasks with people who do the job, then sets the level of each WorkKeys skill the job requires. A profile might show that a maintenance technician needs Applied Math level 5 and Workplace Documents level 4. Employers who use profiles can explain why they ask for a level, which matters because hiring tests must be job-related under U.S. equal employment rules.

Certified Work Ready Communities. ACT also runs a program in which counties track how many residents and employers use the NCRC. If your county takes part, local employers are more likely to recognize the certificate. Ask your workforce center.

Keeping it in perspective. A certificate shows a level of foundational skill. It does not replace job-specific training, licenses or experience. Treat it as one strong item in an application, especially for jobs that list it.
""",
  [("Name the three NCRC tests and one thing each measures.", "Applied Math: solving math problems set at work. Graphic Literacy: reading charts, tables, graphs and diagrams. Workplace Documents: reading and applying memos, policies and procedures."),
   ("Your scores are Applied Math 6, Graphic Literacy 5, Workplace Documents 6. What certificate level would you earn, and which test should you study?", "Gold, because the lowest score is 5. Study Graphic Literacy: reaching level 6 there would raise the certificate to Platinum."),
   ("List two places you could ask about taking WorkKeys.", "Any two of: your school counselor, a community college testing center, your local American Job Center or workforce center, an employer that uses WorkKeys, or the test-site information on ACT's WorkKeys pages.")],
  [_h.ACT_TESTS, _h.ACT_NCRC, _h.CAREER, _h.ONET]),

L("The NCRC: Bronze, Silver, Gold and Platinum",
  "Explain how the certificate level is set, compare the four levels, and plan which test to improve first.",
  """
The rule. Each of the three NCRC tests reports a level score. The certificate level depends on the LOWEST of the three:
- Bronze: level 3 or higher on all three tests.
- Silver: level 4 or higher on all three.
- Gold: level 5 or higher on all three.
- Platinum: level 6 or higher on all three.
Level 7 is the top level on each test, but there is no certificate above Platinum.

Below level 3. A score below level 3 on any one of the three means no certificate yet. You can retest that one test; you do not have to retake the others.

Why the lowest score matters. Picture a chain of three links. A Gold certificate tells an employer that you have at least level 5 skills in math, graphics and reading. If one score is a 4, the employer can only rely on 4. So your study time should go first to your weakest test. Raising a 6 to a 7 on your best test changes nothing on the certificate.

What each level says. ACT's levels graphic summarizes how the levels relate to jobs: each higher certificate shows the foundational skills needed for a larger share of the jobs ACT has profiled. Platinum covers nearly all profiled jobs; Bronze covers a much smaller share. The exact percentages ACT has published have changed over time, so read the current levels graphic rather than relying on numbers quoted by third parties.

College credit and other uses. The American Council on Education (ACE) has reviewed the NCRC for college credit recommendations, and some colleges award credit for higher certificate levels. Each college decides for itself, so ask the college's registrar. Some states also use WorkKeys scores in high school graduation pathways or career and technical education programs.

Sharing your certificate. ACT issues certificates digitally. You can share or verify yours through ACT's certificate site, and employers can check that it is real. Put the level and the date on your résumé, for example "ACT WorkKeys NCRC, Gold, 2026."
""",
  """
Scores: Applied Math 7, Graphic Literacy 5, Workplace Documents 4. Lowest score = 4, so the certificate is Silver. To reach Gold, Workplace Documents must reach 5. Graphic Literacy is already 5, so it needs no work for Gold. For Platinum, both Graphic Literacy and Workplace Documents would have to reach 6.
""",
  [("Bronze", "NCRC level for scores of at least 3 on all three tests."),
   ("Silver", "NCRC level for scores of at least 4 on all three tests."),
   ("Gold", "NCRC level for scores of at least 5 on all three tests."),
   ("Platinum", "NCRC level for scores of at least 6 on all three tests; the highest certificate.")],
  "Write your target certificate level and the level each test must reach. If you have taken a diagnostic, write the gap for each test and rank the tests by how much work they need.",
  [("Scores: Applied Math 5, Graphic Literacy 6, Workplace Documents 6. What certificate is earned?",
    ["Bronze", "Gold", "Platinum", "Silver"], 1,
    "The lowest score is 5, so the certificate is Gold."),
   ("Scores: Applied Math 6, Graphic Literacy 2, Workplace Documents 7. What happens?",
    ["Silver, because the average is above 4", "No certificate yet; retest Graphic Literacy", "Bronze, because two scores are high", "Platinum, because one score is 7"], 1,
    "A score below 3 on any one test means no certificate. Retake that test only."),
   ("A learner has scores of 4, 6 and 6. Which change would raise the certificate level?",
    ["Raising a 6 to a 7", "Raising the 4 to a 5", "Retaking all three tests", "Raising both 6s to 7s"], 1,
    "The lowest score sets the level. Raising 4 to 5 moves the certificate from Silver to Gold.")],
  """
Why a "minimum" rule? Certification systems often use a conjunctive rule (you must meet every standard) instead of an average (strengths make up for weaknesses). For job readiness this makes sense: a strong reader who cannot do workplace math will still struggle with a job that needs both. The cost is that a single weak area holds the certificate down, so focused practice on that area has the biggest payoff.

Measurement error. Every test score has some error: on a different day, with a different form, you might score one level higher or lower. That is another reason to aim one level above what a job requires. If a posting says Silver, prepare for Gold so a slightly bad day still clears the bar.

Retesting. Test sites follow ACT's policies on retesting and may set their own waiting periods and fees. Ask before you schedule. Use the time between attempts to study the specific skills of the next level, which this course lists in every lesson.
""",
  [("Scores: 3, 3, 5. What certificate? What is the fastest path to Silver?", "Bronze. Raise both level-3 tests to level 4. The test at 5 already meets Silver."),
   ("Why does this course suggest aiming one level above what a job requires?", "Because scores vary a little from day to day and form to form. Preparing one level higher leaves a safety margin."),
   ("How would you list a Platinum certificate earned in 2026 on a résumé?", "Under Certifications: ACT WorkKeys National Career Readiness Certificate (NCRC), Platinum, 2026. Add a verification link if ACT provides one.")],
  [_h.ACT_NCRC, _h.ACT_NCRC_FAQ, _h.ACT_LEVELS]),

L("How the tests work: format, timing, tools and scoring",
  "Describe the format, timing, permitted tools and level scoring of the three NCRC tests.",
  """
Format and timing. Each NCRC test is a separate, timed test, usually taken online:
- Applied Math: 34 questions in 55 minutes.
- Graphic Literacy: 38 questions in 55 minutes.
- Workplace Documents: 35 questions in 55 minutes.
Spanish versions exist and allow 70 minutes. You may take the three tests on the same day or on different days. Each question is multiple choice.

Tools. On Applied Math a calculator is allowed and a formula sheet with common conversions and formulas is provided. Ask your test site which calculators are allowed and whether an on-screen calculator is used. Scratch paper is usually provided at the site. You cannot bring notes or phones into testing.

How the levels work. Questions are written at levels 3 through 7. A level 3 question uses a single, simple skill in a short, clear situation. A level 7 question has extra information to sort through, several steps, and less familiar wording or formats. Each test reports the highest level at which you showed mastery, along with a scale score. If you do not reach level 3, the report shows a score below level 3.

What this means for you. You do not need to get every question right. You need to be reliable at your target level and the levels below it. Easy questions are worth getting right every time, so do not rush them. Hard questions are worth attempting, because there is no penalty for a wrong answer.

Pacing. With about 1.4 to 1.6 minutes per question, you have time to read carefully, but not to get stuck. A useful rule: if a question takes more than 3 minutes, choose your best answer, flag it if the system allows, and move on. Check the clock at about the halfway mark: half the questions should be done with about 27 minutes left.

Accommodations. ACT offers accommodations for documented disabilities, such as extra time, and English learners can take Spanish versions of the three NCRC tests. Request accommodations through your test site well before test day.
""",
  """
Pacing plan for Graphic Literacy (38 questions, 55 minutes): at 15 minutes, be near question 11; at 30 minutes, near question 21; at 45 minutes, near question 31; use the last few minutes to finish and review flagged items. Never leave a question blank, because a guess can only help.
""",
  [("Level score", "The highest WorkKeys skill level (3 to 7) the test showed you can handle."),
   ("Scale score", "A finer-grained score ACT also reports, useful for tracking growth between levels."),
   ("Formula sheet", "A reference sheet with conversions and formulas provided on the Applied Math test.")],
  "Set a timer for 55 minutes and do 34 mixed Applied Math practice questions in this course. Record how many minutes you had left at the halfway point.",
  [("How many questions and minutes are on the Graphic Literacy test (English version)?",
    ["34 questions in 55 minutes", "35 questions in 60 minutes", "38 questions in 55 minutes", "38 questions in 70 minutes"], 2,
    "Graphic Literacy has 38 questions in 55 minutes. The Spanish version allows 70 minutes."),
   ("Which tool is provided on the Applied Math test?",
    ["A formula sheet", "A dictionary", "Sample answers", "Your own notes"], 0,
    "Applied Math provides a formula sheet with conversions and formulas, and a calculator is allowed."),
   ("You are stuck on a hard question for 4 minutes. What is the best move?",
    ["Keep working until you solve it", "Leave it blank", "Choose your best answer, flag it, and move on", "Skip the rest of the test"], 2,
    "There is no penalty for wrong answers, and later questions may be easier for you. Answer, flag and return if time allows.")],
  """
Why levels instead of percent correct? WorkKeys is criterion-referenced: it compares you to a defined skill standard, not to other test takers. The levels were set by experts who described the skills at each level and wrote questions to match. That makes the score meaningful to an employer: "level 5 Applied Math" means the same thing everywhere.

Why scale scores exist. Two people can both be at level 4, one barely and one almost at level 5. Scale scores show that difference. They are useful for tracking growth, though employers usually look only at the level.

What this course does. Every practice question here carries a McLearn level tag from 3 to 7, based on ACT's published skill descriptions. After a timed practice exam, the results show how many questions you got right at each level and give a rough level estimate. It is a study guide, not ACT's scoring method.
""",
  [("What is the time per question on Applied Math? Round to one decimal place.", "55 ÷ 34 ≈ 1.6 minutes per question."),
   ("Explain in one sentence why you should never leave a WorkKeys question blank.", "Wrong answers carry no penalty, so a guess can only add to your score."),
   ("Who would you contact to request extra time on WorkKeys?", "Your test site, which coordinates accommodation requests under ACT's policies, well before test day.")],
  [_h.ACT_EXAMINEE, _h.ACT_TESTS]),

L("Study plan and test-day strategy",
  "Build a diagnostic-first study plan for the three NCRC tests and use a test-day routine that protects your score.",
  """
Step 1: Diagnose. Take the diagnostic in this course or a half-length timed practice exam. Look at your estimated level on each test, and note which question types you missed.

Step 2: Set a target. Choose the certificate level you need (from the job posting, program or school), then aim one level higher on each test for a safety margin.

Step 3: Study the gap. For each test, study the skills of the levels between where you are and your target. The lessons in this course are arranged by level for exactly this reason:
- Applied Math levels 3 to 4: Unit 2. Levels 5 to 7: Unit 3.
- Graphic Literacy: Unit 4, from simple tables to complex dashboards.
- Workplace Documents levels 3 to 5: Unit 5. Levels 6 to 7: Unit 6.

Step 4: Practice by category, then mixed. Use "Practice one category" on the course page to drill your weakest test. Then mix all three, because the real tests require you to switch skills.

Step 5: Take timed exams. Take at least one full-length timed exam under real conditions about a week before test day, and another three or four days later if you can. Review every miss: was it a skill gap, a misread question, or a careless step?

A four-week plan (about 45 minutes a day):
- Week 1: diagnostic; Unit 1; start the weakest test's lessons.
- Week 2: finish the weakest test; 20 practice questions a day in it.
- Week 3: the other two tests' lessons at your target levels; mixed practice.
- Week 4: two timed exams, review misses, rest the day before.

Test day.
- Bring an approved photo ID and anything your site requires. Ask whether you may bring a calculator.
- Eat, and arrive early.
- On Applied Math, read the formula sheet before you start so you know what is there.
- Read the last sentence of each question first to see what it asks, then read the details.
- Check that your answer makes sense in the situation (a paint job does not need 4,000 gallons).
- Answer every question.
""",
  """
Diagnostic results: Applied Math level 4, Graphic Literacy level 5, Workplace Documents level 5. Target: Gold (5 on all three), aiming for 6. Plan: weeks 1 and 2 on Unit 3 lessons 1 to 4 (multi-step problems, percent, area and volume, rates), week 3 on Units 4 and 6 at level 6, week 4 timed exams.
""",
  [("Diagnostic", "A first test that shows your current level so you can target your study."),
   ("Mixed practice", "Practice that switches between question types, which improves your ability to choose the right method."),
   ("Error log", "A record of each missed question with the reason you missed it and what to do next time.")],
  "Write your own four-week plan with your target certificate, the lessons you will study each week and the dates of two timed practice exams.",
  [("What should you study first?",
    ["Your strongest test", "Your weakest test", "Whatever test comes first alphabetically", "Only Applied Math"], 1,
    "The lowest score sets the certificate level, so the weakest test gives the biggest payoff."),
   ("What is the main purpose of reviewing missed questions?",
    ["To memorize the answers", "To find out whether the miss was a skill gap, a misread or a careless step", "To count your score", "To find trick questions"], 1,
    "Knowing why you missed a question tells you what to fix: study, slower reading or checking."),
   ("Why read the last sentence of a math question first?",
    ["It is always the answer", "It tells you what the question is asking before you sort through the details", "It is the shortest part", "The test requires it"], 1,
    "Knowing the goal helps you pick out the details you need and ignore extra information.")],
  """
What learning research says. Spaced practice (several shorter sessions spread over days) beats cramming for long-term memory, and retrieval practice (answering questions from memory) beats rereading. Mixed (interleaved) practice is harder in the moment but teaches you to choose the right method, which is exactly what a mixed workplace problem demands. This course's flashcards, spaced review and practice sets use these ideas.

Managing test anxiety. A little nervousness helps focus. If it gets in the way, try slow breathing (in for 4 counts, out for 6) before you start and whenever you notice tension. Remind yourself that you can retake one test without retaking the others.

When English is your second language. The Spanish versions of the three NCRC tests allow 70 minutes. If you read English well but slowly, practice with a timer and use the strategies in Units 5 and 6 to find information quickly.
""",
  [("Your target is Silver. What should you aim for on each test, and why?", "Level 5 on each test, one level above Silver's level 4, to leave a safety margin for test-day variation."),
   ("Name two study methods that research shows work better than rereading.", "Retrieval practice (answering questions from memory) and spaced practice (shorter sessions spread over days). Mixed practice also helps."),
   ("Write a three-item test-day checklist.", "Example: approved photo ID and anything the site requires; check the calculator rules; arrive early after eating.")],
  [_h.ACT_EXAMINEE, _h.CAREER, ["Learning Scientists: six strategies for effective learning", "https://www.learningscientists.org/downloadable-materials"]]),

]}
