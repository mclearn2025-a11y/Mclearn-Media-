/* ===================== Meet this course: a spoken intro for every course (intro.js) =====================
   Each course page opens with a 1 to 2 minute intro: what the course covers, who it is for, how it helps,
   and how to use it. It plays right away in the device's own free text-to-speech voice (no paid voice service).

   HOW TO EDIT AN INTRO: change its text in INTROS below, rebuild index.html (buildpage.py) and push.
   Keep it accurate: say "independent study", never that McLearn gives a license, certificate, score or credit.
   "es" is the Spanish version, used when the app is in Spanish and the course has Spanish content (ES_COURSES).
   A course with no entry here (for example one made in Instructor Studio) gets an intro written from its own
   description and objectives.

   HOW TO USE YOUR OWN VOICE (free, no rebuild):
   1. Open the Video studio (#studio), pick the course, read the intro script and press "Record my voice"
      (or record it on your phone). Download the file.
   2. On GitHub, open learn/media/intros/, choose "Add file", "Upload files", and upload it (for example act-intro.m4a).
   3. In the Video studio, type media/intros/act-intro.m4a in the course's "Intro recording" box (a full https link to an
      .mp3/.m4a also works, and so does a YouTube link for a video intro), press "Copy media file", and paste it into
      learn/media.json on GitHub. Learners then hear your recording, with the device voice still offered as a backup.
      For a Spanish recording use the "Spanish intro recording" box. */
const INTROS = {
  citizenship:{en:`Welcome to U.S. Citizenship and Green Card Prep, a McLearn Media course in the School of Humanities and Life.
It is for permanent residents getting ready to naturalize, people working toward a green card, and the families and friends who help them.
Six units take you from naturalization eligibility, Form N-400 and finding honest legal help, through the green card paths, American government and history for the civics test, and the English speaking, reading and writing tests, to the interview, the oath ceremony and your first steps as a citizen.
Every lesson has a worked example, practice questions with answers, a quick check and a task for your portfolio. The capstone asks you to build your own citizenship readiness plan and rehearse a full mock interview.
One honest note: this course is education, not legal advice, and McLearn is not part of USCIS. Check uscis.gov before you file, and for your own case talk to a licensed immigration attorney or an accredited representative. Never pay a notario. Finishing the course earns a McLearn Course Completion Record.`},

  ministry:{en:`Welcome to Ministry and Preaching, a McLearn Media course in the School of Humanities and Life.
It is for anyone sensing a call to ministry, licensed and lay ministers, deacons, chaplains in training and people preparing for their church's licensing or ordination process.
Six units take you from testing your call, ordination paths and theological education, through reading and interpreting Scripture, writing and delivering sermons, and pastoral care in illness, grief and crisis, to leading worship and a congregation, church money and the law, ethics, safeguarding and caring for yourself.
Every lesson has a worked example, practice questions with answers, a quick check and a task for your portfolio. The capstone asks you to build a ministry portfolio with a full sermon, a pastoral care plan and your development plan.
The course respects every Christian tradition and describes differences fairly. One honest note: this course is study, not ordination. Only your church or religious body can license or ordain you. Finishing the course earns a McLearn Course Completion Record.`},

  carpentry:{en:`Welcome to Carpentry and Construction Training, a McLearn Media course in the School of Skilled Trades.
It is for future carpenters, construction apprentices, career changers and homeowners who want to build things right.
Six units take you from tools, safety and lumber, through construction math, drawings, codes and layout, foundations and floor framing, walls, roofs, stairs and flashing, to roofing, insulation, drywall, trim, cabinets, remodeling and decks, and finally estimating, contracts, licensing and exam prep.
Every lesson has a worked example, practice problems with answers, a quick check and a task for your portfolio. The capstone asks you to plan a backyard shed the way a working carpenter would.
One honest note: this course is training. It does not give you an NCCER credential, apprenticeship hours or a contractor license, and code values are examples you confirm with your local code. Finishing the course earns a McLearn Course Completion Record.`},

  jobsite_safety:{en:`Welcome to Jobsite Safety, a McLearn Media course in the School of Skilled Trades.
It is for construction workers, apprentices, new and future supervisors, career changers and anyone getting ready for an OSHA 10- or 30-hour construction class.
Six units take you from how OSHA works and your rights, through falls, ladders and scaffolds, struck-by, trenching and electrical hazards, chemicals, dust, noise, heat and confined spaces, to PPE, tools, fire, emergencies and leading safety as a supervisor.
Every lesson has a worked example, practice problems with answers, a quick check and a task for your portfolio. The capstone asks you to write a site-specific safety plan for a real or realistic project.
One honest note: McLearn is not an OSHA-authorized trainer, so this course cannot give you an OSHA 10 or 30 card. It prepares you to get the most from an authorized class and to work more safely. Finishing the course earns a McLearn Course Completion Record.`},

  hvac:{en:`Welcome to HVAC Training, a McLearn Media course in the School of Skilled Trades.
It is for future heating and air technicians, helpers, career changers and anyone getting ready for the EPA Section 608 exam or a state HVAC license.
Six units take you from safety and the science of comfort, through the refrigeration cycle and the EPA 608 rules, electrical controls, furnaces and heat pumps, airflow, indoor air quality and installation, to service calls, commercial systems and the business side of the trade.
Every lesson has a worked example, practice problems with answers, a quick check and a task for your portfolio. The capstone asks you to plan a complete heat pump replacement the way a working technician would.
One honest note: this course prepares you, but it cannot certify or license you. EPA 608 certification comes from an EPA-approved testing organization, licenses come from your state or city, and hands-on skills must be learned under supervision. Finishing the course earns a McLearn Course Completion Record.`},

  plumbing:{en:`Welcome to Plumbing Training, a McLearn Media course in the School of Skilled Trades.
It is for future plumbers, apprentices, career changers and anyone getting ready for a journeyman plumbing exam.
Six units take you from safety, codes, materials and plumbing math, through water supply, water heaters, backflow and water quality, to drainage and venting, fixtures and fuel gas, service and troubleshooting, and finally licensing exams, specialty credentials and the business side of the trade.
Every lesson has a worked example, practice problems with answers, a quick check and a task for your portfolio. The capstone asks you to plan the complete plumbing for a bathroom addition the way a licensed plumber would.
One honest note: this course prepares you, but it cannot license you. Licenses come from your state or city after supervised work hours and an exam, and hands-on skills must be learned under a licensed plumber. Finishing the course earns a McLearn Course Completion Record.`},

  electrician:{en:`Welcome to Electrician Training, a McLearn Media course in the School of Skilled Trades.
It is for future electricians, apprentices, career changers and anyone getting ready for a journeyman licensing exam.
Six units take you from safety and the path to a license, through electrical theory, materials, grounding and protection, to real wiring practice in homes and businesses, troubleshooting, solar, EV charging and generators, and finally licensing exams, load calculations and the business side of the trade.
Every lesson has a worked example, practice problems with answers, a quick check and a task for your portfolio. The capstone asks you to plan a complete workshop installation the way a licensed electrician would.
One honest note: this course prepares you, but it cannot license you. Licenses come from your state or city after supervised work hours and an exam, and hands-on skills must be learned under a licensed electrician. Finishing the course earns a McLearn Course Completion Record.`},

  management:{en:`Welcome to the Advanced Management Accelerator, a McLearn Media original.
It is for experienced managers, supervisors who lead other supervisors, department heads, and anyone getting ready for a general management role.
Six units cover how the parts of a business connect and how to read the financial statements, strategy and the economics of pricing and investment, processes, Lean improvement, performance measures and budgets, leading managers, psychological safety and decisions under pressure, leading change, digital tools and AI, remote teams and partnerships, and a manager-as-coach practice track.
The last unit puts it all together: a business case, a quarter-long management simulation, and a capstone project on a real challenge you choose.
Every lesson has a worked example, practice exercises with model answers, a quick check and a task you can use at work. If you are new to leading people, start with the McLearn Leadership course first.
This is an original McLearn course. It is not academic credit or an executive education credential, and no university or business school has reviewed or endorsed it. Finishing it earns a McLearn Course Completion Record. Let's begin.`},

  small_biz_money:{en:`Welcome to Money for Small Business: Start, Price, Fund and Protect, a McLearn Media Financial Literacy course.
It is for teens and adults who want to start a business, or who already run one, and want the money side to work.
Six units cover testing an idea and startup costs, business structures and registrations in Mississippi, pricing and break-even, managing cash, funding a business, business taxes and payroll, and protecting what you build.
Every lesson has a worked example with real numbers, a quick check and a task that builds your own business financial plan. Money math questions show step-by-step solutions.
Use estimates if you like, and never type account numbers, passwords or Social Security numbers into the app.
This course is education, not financial, tax or legal advice. It does not recommend or connect you with any lender, investor or product. Finishing it is a McLearn learning record, not academic credit. Let's begin.`},

  taxes101:{en:`Welcome to Taxes 101: Understand, File and Plan Your Taxes, a McLearn Media Financial Literacy course.
It is for teens and adults who want to understand their paychecks, file their own returns with confidence, and keep more of what they earn, legally.
Six units cover how federal and Mississippi taxes work, taxes on your paycheck and your first job, filing a return and finding free help, credits and refunds, side and gig income, and what to do about tax bills, IRS letters and scams.
Every lesson has a worked example with real 2026 numbers, a quick check and a task that builds your own year-round tax plan. Money math questions show step-by-step solutions.
Use estimates if you like, and never type Social Security numbers, account numbers, IP PINs or passwords into the app.
This course is education, not tax advice. It does not recommend any preparer or software. Finishing it is a McLearn learning record, not academic credit. Let's begin.`},

  investing_basics:{en:`Welcome to Investing Basics: Grow Your Money for the Long Term, a McLearn Media Financial Literacy course.
It is for teens and adults who want to understand how investing works, from your first dollar to a retirement plan, without hype or sales pitches.
Six units cover getting ready to invest, how stocks, bonds and funds work, building a diversified portfolio and keeping fees low, retirement accounts with 2026 limits, brokerage accounts, investment taxes and choosing help, and how to protect yourself from fraud and speculation.
Every lesson has a worked example with real numbers, a quick check and a task that builds your own investment plan. Money math questions show step-by-step solutions, and the compound interest tool lets you try your own numbers, which never leave your device.
Use estimates if you like, and never type account numbers, passwords or your Social Security number into the app.
This course is education, not financial advice. It never recommends a specific investment, fund, company, app or provider, and investing always involves risk. Finishing it is a McLearn learning record, not academic credit. Let's begin.`},

  college_pay:{en:`Welcome to Paying for College: Aid, Scholarships and Smart Borrowing, a McLearn Media Financial Literacy course.
It is for high school students, families and adults heading back to school who want to pay for college or career training without taking on more debt than they can handle.
Six units cover the real cost of college, the FAFSA, federal grants, Mississippi state aid and scholarships, federal and private student loans after the July 2026 changes, repayment plans and forgiveness, and how to budget, avoid scams and finish on time.
Every lesson has a worked example with real numbers, a quick check and a task that builds your own college funding plan. Money math questions show step-by-step solutions, and the free aid finder and loan tools let you try your own numbers, which never leave your device.
Use estimates if you like, and never type account numbers, passwords, your FSA ID or your Social Security number into the app.
This course is education, not financial advice. It does not recommend schools or lenders or match you with loans. Finishing it is a McLearn learning record, not academic credit. Let's begin.`},

  credit_debt:{en:`Welcome to Credit and Debt: Build Credit, Borrow Wisely, Get Out of Debt, a McLearn Media Financial Literacy course.
It is for anyone who wants to understand credit scores, avoid expensive borrowing, or get out of debt, whether you are starting with no credit or rebuilding after a setback.
Six units cover how credit reports and scores work and your rights, building credit from scratch, credit cards and how their interest is figured, loans for cars, homes and emergencies, paying off debt with a plan, and dealing with collectors, lawsuits and recovery.
Every lesson has a worked example with real numbers, a quick check and a task that builds your own credit and debt plan. Money math questions show step-by-step solutions, and the loan and debt payoff tools let you try your own numbers, which never leave your device.
Use estimates if you like, and never type account numbers, passwords or your Social Security number into the app.
This course is education, not financial or legal advice. It does not recommend lenders, match you with loans, or repair credit. Finishing it is a McLearn learning record, not academic credit. Let's begin.`},

  financial_literacy:{en:`Welcome to Financial Literacy: Build, Manage and Protect Your Money, the foundation course of the McLearn Media Financial Literacy division.
It is for teens, college students, parents, workers and anyone who wants a complete picture of how money works in the United States, whatever your income.
Six units take you through income and budgeting, money habits, banking and saving, credit and borrowing, taxes and workplace benefits, investing and retirement basics, and protecting your money from fraud, with insurance and your consumer rights.
Every lesson has a worked example with real numbers, key terms, a quick check and an Apply it task. Money math questions come with step-by-step solutions, and the free money tools let you try every idea with your own numbers, which never leave your device.
The course ends with your personal financial action plan. Use estimates or a sample household, and never type account numbers or passwords into the app.
This course is education, not financial advice. It does not recommend products, and finishing it is a McLearn learning record, not academic credit. Let's begin.`},

  money_basics:{en:`Welcome to Money Basics: Budgeting and Saving, a McLearn Media Financial Literacy course.
This course is for teens, young adults, parents and anyone who wants to feel in control of their money, whatever your income.
Six units take you from how money flows and how to read a paycheck, through three ways to budget (including on tips, gig or seasonal pay), checking and savings accounts and how deposit insurance works, emergency funds and compound interest, smart spending, scams and your consumer rights, to insurance, net worth and planning for life events.
Here is how it helps. Every lesson has a worked example with real numbers, a quick check and a task that adds one piece to your own one-page money plan. The free money tools in this app let you try every idea with your own numbers, and those numbers never leave your device.
How to use it: go in order, about two lessons a week. Estimates are fine in every task, and never type account numbers or passwords into the app.
This course is education, not financial advice. It explains how money works and does not recommend products. Finishing it is a McLearn learning record, not academic credit. Let's begin.`},

  praxis5358:{en:`Welcome to Praxis 5358, Gifted Education, from McLearn Media.
This course is for teachers who want to add gifted education to their license, and for anyone who wants to understand how gifted learners think, grow and get identified. Many states use the Praxis Gifted Education test for a gifted endorsement or add-on, so check your own state's requirement first.
Here is what you will cover. Seven units walk through how giftedness is defined, how gifted learners develop, how students are identified and assessed, learning environments and service models, curriculum and instruction, serving underrepresented and twice-exceptional learners, and the laws, ethics and advocacy that come with the job.
The real test has 120 selected-response questions in two hours. This course mirrors that: a large practice bank tagged by the official content categories, and a timed, full-length practice exam.
How to use it: start with the diagnostic to see where you stand. Then work through the lessons in order. Each one has a worked example, a quick check and a task you can use in your own classroom. Use daily review a few minutes at a time, and take the full practice exam when your scores are steady.
One honest note: this is independent study material. It is not made by or connected to ETS, and finishing it is not a license or a score. Let's get started.`},

  praxis5412:{en:`Welcome to Praxis 5412, Educational Leadership: Administration and Supervision, from McLearn Media.
This course is for teachers and coaches moving into leadership: aspiring assistant principals, principals and district leaders. Many states use the 5412 as part of their school administrator license, so confirm what your state asks for.
You will study seven units built around the national standards for school leaders: strategic leadership and school improvement, instructional leadership, climate and culture, ethics and professional norms, organizational management, community engagement, and the laws and policies schools operate under. The test is built on real school situations, so the lessons are too. You will work through budget decisions, teacher evaluation, discipline cases, family partnerships and more.
The real test has 120 selected-response questions in two hours and forty-five minutes. Here you get a large practice bank sorted by the official categories, and a timed, full-length practice exam.
How to use it: take the diagnostic first, then follow the lessons in order. Each one has a worked scenario, a quick check and a task you can apply in your own building. Review missed questions every day, and set your test date so the study coach can pace you.
This is independent study material, not made by or connected to ETS, and it does not grant a license or score. Let's lead.`},

  praxis5362:{en:`Welcome to Praxis 5362, English to Speakers of Other Languages, from McLearn Media.
This course is for teachers who serve English learners: ESOL and ESL teachers, classroom teachers adding an ESOL endorsement, and anyone who wants to help multilingual students thrive. Many states use the 5362 for ESOL licensure, so check your state's rules.
Seven units cover how English works, from sounds to sentences, how second languages are learned, program models and sheltered instruction, teaching listening, speaking, reading and writing across the content areas, assessment and identification, culture and families, and the legal and professional duties of an ESOL teacher.
The real test has 120 questions in two hours, and part of it asks you to listen to recordings. This course includes listening practice that your device reads aloud, with a transcript, alongside a large practice bank and a timed, full-length practice exam.
How to use it: begin with the diagnostic. Then move through the lessons in order. Each one has a classroom example, a quick check and a task you can try with real students. Use headphones for the listening items, review a little every day, and take the full practice exam when you feel ready.
This is independent study material. It is not made by or connected to ETS, and finishing it is not a license or score. Let's begin.`},

  praxis5355:{en:`Welcome to Praxis 5355, Special Education: Foundational Knowledge, from McLearn Media.
This course is for future and current special education teachers, and for general educators who want to serve students with disabilities well. Many states use the 5355 for special education licensure, so check your state's requirement.
Across seven units you will learn human development and the disability categories, learning differences across cultures and abilities, IEP planning, placement and accommodations, evidence-based instruction, behavior and learning environments, assessment and eligibility, and the laws, rights, collaboration and ethics that guide the work.
The real test has 120 selected-response questions in two hours. Here you get a large practice bank organized by the official content categories, plus a timed, full-length practice exam that runs like the real thing.
How to use it: take the diagnostic to find your starting point. Then follow the lessons in order. Each one has a classroom example, a quick check and an applied task. Review the questions you miss every day, because a few minutes of steady review beats one long cram session. When your practice scores are steady, take the full exam.
This is independent study material, not made by or connected to ETS, and it does not grant a license or an official score. Let's get started.`},

  praxis_plt:{en:`Welcome to Praxis Principles of Learning and Teaching, often called the PLT, from McLearn Media.
This course is for future teachers who need the PLT for their first license. There are four versions: Early Childhood, Grades K to 6, Grades 5 to 9, and Grades 7 to 12. Your state and grade level decide which one you take, and this course prepares you for all four.
Seven units cover how students develop and learn, learner differences and special needs, building a strong classroom environment, planning, teaching strategies and questioning, assessment, and professional practice and family partnerships.
The real test has 70 selected-response questions and four short written answers based on two case histories, all in two hours. This course gives you a large practice bank, practice case histories with a scoring guide, and a timed, full-length practice exam.
How to use it: start with the diagnostic. Work through the lessons in order. Each one has a classroom example, a quick check and an applied task. Practice the case histories early, because many people lose points there by writing too much or too little. Review a few minutes each day, then take the full practice exam.
This is independent study material, not made by or connected to ETS, and finishing it is not a license or a score. Let's begin.`},

  praxis5001:{en:`Welcome to Praxis 5001, Elementary Education: Multiple Subjects, from McLearn Media.
This course is for future elementary teachers. Praxis 5001 is four subtests, each timed and scored on its own: Reading and Language Arts, Mathematics, Social Studies and Science, about four and a half hours in all.
Eight units follow the official content outline: foundational reading skills, literature and informational text, writing and language, numbers and operations, algebra, geometry and data, social studies, and Earth, life and physical science.
You get lessons with worked examples, a practice bank of nearly 500 questions that explains every wrong answer, and timed practice exams. You can take the whole test or any one subtest by itself.
How to use it: take the diagnostic, study the units for the subtest you will take first, then take that subtest timed. Check your state's passing score for each subtest on the ETS website.
This is independent study material, not made by or connected to ETS, and practice scores are not official scores. Let's begin.`},
  praxis5205:{en:`Welcome to Praxis 5205, Teaching Reading: Elementary, from McLearn Media.
This course is for elementary teachers and teacher candidates who need the 5205 for their license, and for anyone who wants to teach reading the way the research says children learn. Many states require or accept it, so check yours.
Seven units follow the test: phonological and phonemic awareness and early literacy, phonics, decoding and spelling, fluency, vocabulary, comprehension of literary and informational text, written expression, and using assessment data to make instructional decisions.
The real test has 90 selected-response questions and three written responses in two and a half hours. The written tasks ask you to look at student data and decide what to teach next. This course gives you a large practice bank, practice written tasks with a McLearn scoring guide, and a timed, full-length practice exam.
How to use it: take the diagnostic, then follow the lessons in order. Each one has a classroom example, a quick check and a task you can use with real readers. Practice the written tasks before test day, review what you miss every day, and take the full practice exam when your scores are steady.
This is independent study material, not made by or connected to ETS, and it does not grant a license or an official score. Let's get reading.`},

  nbpts_gifted:{en:`Welcome to National Board for Gifted, Part 3: Gifted Education Mastery, from McLearn Media.
This course is for teachers of gifted and talented students working toward National Board Certification. There is no separate National Board gifted certificate: gifted teachers earn the Exceptional Needs Specialist certificate, and this path focuses on the gifted and talented specialty area.
Part 1 prepares you for Component 1 and Part 2 guides the portfolio. Part 3 builds the knowledge underneath both, in six units: how gifted learners develop, law, privacy and ethics, fair identification and how to read test scores, curriculum and acceleration, social and emotional growth, twice-exceptional students and families, and a written-response lab with original practice prompts.
Every lesson has examples, practice tasks and a quick check, and there is a 184-question review bank that explains every wrong answer.
This is independent study material, not made by or connected to the National Board for Professional Teaching Standards, the National Association for Gifted Children or ETS, and it does not grant certification or an official score. Let's begin.`},
  nbpts_ens_portfolio:{en:`Welcome to the National Board Exceptional Needs portfolio guide, Components 2, 3 and 4, from McLearn Media.
This course is for teachers working toward National Board Certification in Exceptional Needs, with examples from the Gifted and Talented specialty area. Together, the three portfolio components count for 60 percent of your score, and Component 3 alone counts for 30 percent.
Eight units walk you through how the portfolio is scored, Component 2 on differentiating for one featured student, Component 3 on your two classroom videos, Component 4 on assessment, learning communities and reflection, and a plan for the whole year.
Every lesson has examples, practice tasks and a quick check, and there is a 120-question review bank that explains every wrong answer.
One rule matters a lot: the National Board does not let AI tools draft, translate or give feedback on your submissions. Use this course to learn the requirements, then write every word yourself, and never paste your drafts into McLearn's help chat or any other AI tool.
This is independent study material, not made by or connected to the National Board for Professional Teaching Standards, and it does not grant certification or an official score. Let's begin.`},
  nbpts_ens:{en:`Welcome to National Board Exceptional Needs Specialist, Component 1, from McLearn Media.
This course is for special educators and gifted education teachers working toward National Board Certification in Exceptional Needs. Component 1 is the content knowledge part, taken at a testing center.
Eight units follow the twelve Exceptional Needs Standards: knowing your students, history and law, diversity and families, communication, social development and behavior, assessment, curriculum and numeracy, and collaboration and reflective practice.
The real component has about 45 selected-response questions in an hour, then three 30-minute written exercises: Numeracy, Assessment and Collaboration. This course gives you a practice bank that explains every wrong answer, practice exercises with a scoring guide and a model answer, and a timed practice exam in the same format. The practice questions emphasize the Gifted specialty area.
How to use it: take the diagnostic, follow the lessons in order, and write each type of exercise at least twice before test day. For every exercise, answer every bullet and explain why each choice fits your student.
This is independent study material, not made by or connected to the National Board for Professional Teaching Standards, and it does not grant certification or an official score. Let's begin.`},

  praxis5752:{en:`Welcome to Praxis Core Academic Skills for Educators, from McLearn Media.
This course is for people entering a teacher preparation program or working toward a first teaching license. Many programs and states use the Praxis Core to check reading, writing and math skills. Some accept other scores instead, so ask your program what it needs.
The course covers all three Core tests. Three units teach Reading: key ideas, craft and structure, and putting ideas together. Two units teach Writing: grammar and usage, revision, research skills and both essays. Two units teach Math: number and algebra, then geometry, data, statistics and probability.
On the real tests, Reading has 56 questions in 85 minutes, Writing has 40 questions plus two essays in 100 minutes, and Math has 56 questions in 90 minutes. You can take them together or one at a time. This course gives you a large practice bank, essay practice with scoring guides, and a timed practice exam you can take in full or in parts.
How to use it: take the diagnostic, then start with your weakest subject. Each lesson has a worked example, a quick check and a practice task. Write at least one practice essay each week, and review missed questions every day.
This is independent study material, not made by or connected to ETS, and it is not an official score. Let's start.`},

  for890:{en:`Welcome to Foundations of Reading, test 890, from McLearn Media.
This course is for elementary, early childhood and special education teachers and candidates who need the Foundations of Reading test for licensure. It is given by Pearson in many states, and each state sets its own passing score, so check yours.
Seven units follow the science of how children learn to read: oral language, phonemic awareness and print concepts, phonics, high-frequency words and spelling, word analysis and fluency, vocabulary and academic language, comprehension of literary and informational text, and the assessment and teaching decisions the test asks you to write about.
The real test has 100 multiple-choice questions and two open-response assignments in one four-hour session. In the open responses, you look at a student's work, name a need, and describe how you would teach it. This course gives you a large practice bank, open-response practice with a scoring guide, and a timed, full-length practice exam.
How to use it: start with the diagnostic. Then follow the lessons in order. Each one has a classroom example, a quick check and an applied task. Write practice open responses early and often, and review what you miss every day.
This is independent study material. It is not made by or connected to Pearson, and finishing it is not a license or score. Let's begin.`},

  act:{en:`Welcome to ACT Preparation from McLearn Media.
This course is for high school students getting ready for the ACT, and for the parents, tutors and teachers who help them. Many colleges and scholarship programs look at ACT scores, so a stronger score can open doors.
Seven units cover how the enhanced ACT works and how to plan your prep, the grammar and punctuation the English test checks, writing style and organization, math from pre-algebra through trigonometry and statistics, reading strategies for every passage type, the data and experiment skills behind the optional Science test, and test-day planning.
The enhanced ACT has English, 50 questions in 35 minutes; Math, 45 questions in 50 minutes; and Reading, 36 questions in 40 minutes. Science is optional, 40 questions in 40 minutes. Your composite score, from 1 to 36, comes from English, Math and Reading. This course gives you a large practice bank with full passages, and a timed practice exam that runs section by section.
How to use it: take the diagnostic first. Then focus on your weakest section, a little every day. Each lesson has a worked example, a quick check and a practice task. Take a timed practice exam every couple of weeks to track your growth.
This is independent study material. It is not made by or connected to ACT, and practice scores are estimates, not official scores. Let's go.`},

  sat:{en:`Welcome to Digital SAT Preparation from McLearn Media.
This course is for high school students preparing for the digital SAT, and for the families and teachers who support them. Many colleges and scholarship programs consider SAT scores, so a stronger score can widen your choices.
Seven units cover how the adaptive test works and how to plan, the Information and Ideas and Craft and Structure questions in Reading and Writing, grammar and expression of ideas, algebra, advanced math, problem solving and data analysis, and geometry and trigonometry, ending with test-day planning.
The digital SAT has two sections, Reading and Writing, then Math. Each section has two modules, and how you do on the first module decides whether the second is easier or harder. Testing time is about two hours and fourteen minutes, plus a short break, and scores run from 400 to 1600. This course gives you a large practice bank and a timed practice exam that adapts the second module, like the real test.
How to use it: take the diagnostic, then work on your weakest areas first. Each lesson has a worked example, a quick check and a practice task. Practice a little every day, and take a timed practice test every couple of weeks.
This is independent study material. It is not made by or connected to College Board, and practice scores are estimates, not official scores. Let's begin.`},

  workkeys:{en:`Welcome to the ACT WorkKeys Trainer from McLearn Media.
This course is for job seekers, career changers, high school and college students, and anyone who wants to show employers real workplace skills. Many employers, workforce centers and schools use ACT WorkKeys, and three of its tests lead to the National Career Readiness Certificate.
The course teaches those three tests. Applied Math covers workplace math from level 3 to level 7. Graphic Literacy covers reading charts, tables, diagrams and floor plans. Workplace Documents covers reading memos, policies and instructions. You will also find trainers for Workplace Observation and Applied Technology.
Each real test takes 55 minutes. Your certificate level, Bronze, Silver, Gold or Platinum, is set by your lowest of the three scores, so the smartest plan is to raise your weakest test first. This course gives you a practice bank tagged by level, a timed practice exam, and an estimate of the level you are working at.
How to use it: start with the diagnostic. Then study your weakest test first, lesson by lesson. Each lesson has a worked example, a quick check and a practice task. When your estimate is where you want it, ask your local workforce center or school how to take the official tests.
One honest note: the certificate comes only from ACT, after you take the official tests. This trainer is independent and not connected to ACT. Let's get to work.`},

  entrepreneurship:{en:`Welcome to Entrepreneurship and Small Business, a McLearn Media original.
This course is for anyone who wants to start or grow a small business: a side hustle, a first storefront, a service business, or an idea you have been carrying for years. No business background is needed.
Over six units you will find a problem worth solving and test it with real customers, design your business model and set your prices, learn the legal and tax basics, manage money and cash flow, market and sell, and build the systems that let a business grow without burning you out.
Here is how it helps. Every lesson ends with a task that builds your own business plan, one piece at a time. By the end you have a plan you can show a partner, a lender or a mentor, saved in your portfolio.
How to use it: go in order, about one unit a week. Each lesson has a worked example, a quick check and an applied task. Use the practice questions to lock in the key ideas, finish the capstone project with its rubric, and take the 30-question final review.
This course is practical education, not legal, tax or financial advice. For your exact situation, check with your state, the IRS or a licensed professional. And finishing it is a McLearn learning record, not a license or academic credit. Let's build something.`,
    es:`Bienvenido a Emprendimiento y pequeños negocios, un curso original de McLearn Media.
Este curso es para cualquier persona que quiera iniciar o hacer crecer un pequeño negocio: un trabajo extra, una primera tienda, un negocio de servicios o esa idea que llevas años pensando. No necesitas experiencia en negocios.
En seis unidades vas a encontrar un problema que valga la pena resolver y probarlo con clientes reales, diseñar tu modelo de negocio y fijar tus precios, aprender lo básico de lo legal y los impuestos, manejar el dinero y el flujo de caja, hacer mercadeo y vender, y crear los sistemas que permiten que un negocio crezca sin agotarte.
Así te ayuda: cada lección termina con una tarea que construye tu propio plan de negocio, pieza por pieza. Al final tendrás un plan que puedes mostrar a un socio, a un prestamista o a un mentor, guardado en tu portafolio.
Cómo usarlo: avanza en orden, más o menos una unidad por semana. Cada lección tiene un ejemplo resuelto, una comprobación rápida y una tarea práctica. Usa las preguntas de práctica para fijar las ideas clave, termina el proyecto final con su rúbrica y haz el repaso final de 30 preguntas.
Este curso es educación práctica, no asesoría legal, fiscal ni financiera. Para tu caso concreto, consulta con tu estado, con el IRS o con un profesional con licencia. Terminarlo es un registro de aprendizaje de McLearn, no una licencia ni crédito académico. ¡Manos a la obra!`},

  filmmaking:{en:`Welcome to Filmmaking and Screenwriting, a McLearn Media original.
This course is for storytellers who want to make their own films: beginners with a phone, students, content creators, and anyone with a story they need to see on screen. You do not need expensive gear to start.
Six units take you from idea to finished short film. You will develop characters and structure, write in professional screenplay format, plan and budget a shoot, direct actors and the camera, light your scenes and record clean sound, then edit, mix, color and share your film.
Here is how it helps. Every lesson moves your own short film forward. By the end you will have a script, a production plan and a cut you can show, which is exactly what festivals, film programs and collaborators ask to see.
How to use it: go in order, one unit a week if you can. Each lesson has a worked example, a quick check and a task for your film. Save your work to your portfolio, use the practice questions to remember the craft terms, finish the capstone with its rubric, and take the 30-question final review.
Finishing this course is a McLearn learning record, not a degree, license or academic credit. What it gives you is a finished film and the skills to make the next one. Roll camera.`,
    es:`Bienvenido a Cine y escritura de guion, un curso original de McLearn Media.
Este curso es para narradores que quieren hacer sus propias películas: principiantes con un teléfono, estudiantes, creadores de contenido y cualquier persona con una historia que quiere ver en pantalla. No necesitas equipo caro para empezar.
Seis unidades te llevan de la idea al cortometraje terminado. Vas a desarrollar personajes y estructura, escribir en formato profesional de guion, planear y presupuestar un rodaje, dirigir a los actores y la cámara, iluminar tus escenas y grabar sonido limpio, y luego editar, mezclar, corregir el color y compartir tu película.
Así te ayuda: cada lección hace avanzar tu propio cortometraje. Al final tendrás un guion, un plan de producción y un montaje que puedes mostrar, que es justo lo que piden los festivales, los programas de cine y los colaboradores.
Cómo usarlo: avanza en orden, una unidad por semana si puedes. Cada lección tiene un ejemplo resuelto, una comprobación rápida y una tarea para tu película. Guarda tu trabajo en tu portafolio, usa las preguntas de práctica para recordar los términos del oficio, termina el proyecto final con su rúbrica y haz el repaso final de 30 preguntas.
Terminar este curso es un registro de aprendizaje de McLearn, no un título, una licencia ni crédito académico. Lo que te da es una película terminada y las habilidades para hacer la siguiente. ¡Cámara, acción!`},

  music:{en:`Welcome to Music Production and Creative Business, a McLearn Media original.
This course is for independent musicians, producers, songwriters and beatmakers who want to make better music and understand the business behind it. You can start with a laptop and headphones.
Six units cover the music theory songwriters actually use, writing songs with strong hooks, setting up a home studio and recording, mixing and mastering, the rights and royalties every release creates, and a plan to release, promote and earn from your music.
Here is how it helps. Too many artists lose money because they never learned who owns what. This course teaches the craft and the business side by side, and every lesson moves your own release forward, from the first idea to a release plan.
How to use it: go in order, about one unit a week. Each lesson has a worked example, a quick check and a task for your own music. Save your work to your portfolio, use the practice questions to remember key terms, finish the capstone with its rubric, and take the 30-question final review.
This course is education, not legal advice. For contracts and registrations, check with the official organizations named in the lessons or an entertainment lawyer. Finishing it is a McLearn learning record, not a license or academic credit. Let's make some music.`,
    es:`Bienvenido a Producción musical y negocio creativo, un curso original de McLearn Media.
Este curso es para músicos independientes, productores, compositores y creadores de beats que quieren hacer mejor música y entender el negocio que hay detrás. Puedes empezar con una computadora portátil y audífonos.
Seis unidades cubren la teoría musical que de verdad usan los compositores, cómo escribir canciones con ganchos fuertes, cómo armar un estudio en casa y grabar, la mezcla y la masterización, los derechos y las regalías que crea cada lanzamiento, y un plan para lanzar, promocionar y ganar dinero con tu música.
Así te ayuda: muchos artistas pierden dinero porque nunca aprendieron quién es dueño de qué. Este curso enseña el oficio y el negocio lado a lado, y cada lección hace avanzar tu propio lanzamiento, desde la primera idea hasta el plan de lanzamiento.
Cómo usarlo: avanza en orden, más o menos una unidad por semana. Cada lección tiene un ejemplo resuelto, una comprobación rápida y una tarea para tu propia música. Guarda tu trabajo en tu portafolio, usa las preguntas de práctica para recordar los términos clave, termina el proyecto final con su rúbrica y haz el repaso final de 30 preguntas.
Este curso es educación, no asesoría legal. Para contratos y registros, consulta con las organizaciones oficiales que se nombran en las lecciones o con un abogado del entretenimiento. Terminarlo es un registro de aprendizaje de McLearn, no una licencia ni crédito académico. ¡A hacer música!`},

  publishing:{en:`Welcome to Writing, Publishing and Storytelling, a McLearn Media original.
This course is for writers of fiction, memoir and nonfiction who want to finish a book and get it into readers' hands. Whether you have a rough idea or a half-finished draft, you are in the right place.
Six units cover the craft of story, character, voice and structure, building a writing habit and finishing a draft, revising and polishing your manuscript, the traditional path of querying agents and publishers, the self-publishing path in ebook, print and audio, and building an author platform, launching your book and planning a writing career.
Here is how it helps. Every lesson moves your own book forward. By the end you will have a revised manuscript plan, a clear publishing path, and a launch plan, all saved in your portfolio.
How to use it: go in order and write a little every day, even fifteen minutes. Each lesson has a worked example, a quick check and a writing task. Use the practice questions to remember publishing terms, finish the capstone with its rubric, and take the 30-question final review.
Finishing this course is a McLearn learning record, not a degree, license or academic credit. What it gives you is momentum, a finished draft, and a path to publication. Let's write.`,
    es:`Bienvenido a Escritura, publicación y narración, un curso original de McLearn Media.
Este curso es para escritores de ficción, memorias y no ficción que quieren terminar un libro y ponerlo en manos de sus lectores. Ya sea que tengas una idea a medias o un borrador sin terminar, estás en el lugar correcto.
Seis unidades cubren el oficio de la historia, los personajes, la voz y la estructura; crear el hábito de escribir y terminar un borrador; revisar y pulir tu manuscrito; el camino tradicional de escribir a agentes y editoriales; el camino de la autopublicación en libro electrónico, impreso y audio; y construir tu plataforma de autor, lanzar tu libro y planear una carrera de escritor.
Así te ayuda: cada lección hace avanzar tu propio libro. Al final tendrás un plan de manuscrito revisado, un camino claro de publicación y un plan de lanzamiento, todo guardado en tu portafolio.
Cómo usarlo: avanza en orden y escribe un poco cada día, aunque sean quince minutos. Cada lección tiene un ejemplo resuelto, una comprobación rápida y una tarea de escritura. Usa las preguntas de práctica para recordar los términos de la industria editorial, termina el proyecto final con su rúbrica y haz el repaso final de 30 preguntas.
Terminar este curso es un registro de aprendizaje de McLearn, no un título, una licencia ni crédito académico. Lo que te da es impulso, un borrador terminado y un camino hacia la publicación. ¡A escribir!`},

  thinking:{en:`Welcome to Thinking Skills, a McLearn Media original.
This course helps you think things through, one clear step at a time. You will practice paying attention, finding patterns, reasoning from facts, remembering what matters, putting steps in order and solving problems.
There are six units and 30 short lessons. Each one has a talk, a real example, something to try and a quick check. If you miss a question, you will see why your choice was wrong and why the right one works.
You will also use the Thinking Gym. It has five stations with short games for patterns, logic, memory, order and finding a fault. There is no clock.
This is practice. It is not an official IQ test, and it is not a memory or health check. No score here says how smart you are. It shows how you did today, and what to practice next.
How to use it: do one or two lessons at a time, a few days a week. Try each problem before you read the answer. At the end, you will build your own Thinking Playbook. Let's get started.`,
    es:`Bienvenido a Habilidades de pensamiento, un curso original de McLearn Media.
Este curso te ayuda a pensar paso a paso: prestar atención, encontrar patrones, razonar con hechos, recordar lo importante, poner pasos en orden y resolver problemas.
Hay seis unidades y 30 lecciones cortas. Cada una tiene un ejemplo, una práctica y una comprobación rápida que explica cada respuesta. En el Thinking Gym practicas con juegos cortos y sin reloj. Las lecciones están en inglés.
Es práctica educativa. No es una prueba oficial de coeficiente intelectual ni un examen de memoria o de salud. ¡Empecemos!`},
  prompting:{en:`Welcome to The Complete Guide to Prompting, a McLearn Media original.
A prompt is what you type or say to an AI. This course teaches you how to ask so that you get what you need. You do not need any tech skills.
There are eight units. First, how AI reads your words. Then the six-part recipe for a strong prompt, techniques that lift your results, ways to save time and tokens, how to fix a prompt that went wrong, and how to stay safe and honest. The last two units show prompts for every kind of task and for every kind of course and job.
You will learn by doing. Each lesson has examples, practice and a quick check. In the Prompt Lab, you build prompts, fix weak ones, trim long ones and decide what is safe to share. The library has ready-to-use prompts for every course in this app.
How to use it: go in order, one or two lessons at a time. Keep your ten best prompts in your portfolio. That is your final project, your own Prompt Playbook. Then take the 40-question review.
AI tools change often and can be wrong, so always check what matters. Finishing this course is a McLearn learning record, not a license or academic credit. Let's get started.`,
    es:`Bienvenido a La guía completa de los prompts, un curso original de McLearn Media.
Un prompt es lo que le escribes o le dices a una IA. Este curso te enseña a pedir las cosas para recibir lo que necesitas. No hace falta saber de tecnología.
Hay ocho unidades: cómo lee la IA tus palabras, la receta de seis partes, técnicas que mejoran los resultados, cómo ahorrar tiempo y tokens, cómo arreglar un prompt que salió mal, cómo usar la IA con seguridad y honestidad, y prompts para cada tarea, curso y trabajo.
Aprendes practicando. Cada lección tiene ejemplos, práctica y una comprobación rápida. En el Prompt Lab creas prompts, arreglas los débiles, recortas los largos y decides qué es seguro compartir. Las lecciones están en inglés.
La IA puede equivocarse, así que revisa siempre lo importante. Terminar este curso es un registro de aprendizaje de McLearn, no una licencia ni crédito académico. ¡Empecemos!`},

  ai:{en:`Welcome to AI and Digital Productivity, a McLearn Media original.
This course is for students, workers, business owners and anyone who wants to get more done with digital tools and artificial intelligence, safely and responsibly. No technical background is needed.
Six units cover building a personal productivity system for your files, email and calendar, understanding how AI tools work and where they fail, writing prompts that get useful results, using AI for writing, research, data and creative work, using it responsibly, privately and securely, and automating routine tasks.
Here is how it helps. Employers increasingly expect people to use these tools well, and to know when not to trust them. You will learn to check AI output instead of copying it, protect private information, and save real hours every week.
How to use it: go in order, about one unit a week. Each lesson has a worked example, a quick check and a task you apply to your own work or studies. Save your work to your portfolio, use the practice questions to lock in key ideas, finish the capstone with its rubric, and take the 30-question final review.
Tools change fast, so always check a tool's current terms and features before you rely on it. Finishing this course is a McLearn learning record, not a license or academic credit. Let's get started.`,
    es:`Bienvenido a IA y productividad digital, un curso original de McLearn Media.
Este curso es para estudiantes, trabajadores, dueños de negocios y cualquier persona que quiera lograr más con las herramientas digitales y la inteligencia artificial, con seguridad y responsabilidad. No necesitas experiencia técnica.
Seis unidades cubren cómo crear un sistema personal de productividad para tus archivos, tu correo y tu calendario; cómo funcionan las herramientas de IA y dónde fallan; cómo escribir instrucciones que den resultados útiles; cómo usar la IA para escribir, investigar, trabajar con datos y crear; cómo usarla de forma responsable, privada y segura; y cómo automatizar tareas de rutina.
Así te ayuda: cada vez más empleadores esperan que la gente use bien estas herramientas y que sepa cuándo no confiar en ellas. Vas a aprender a revisar lo que produce la IA en vez de copiarlo, a proteger la información privada y a ahorrar horas reales cada semana.
Cómo usarlo: avanza en orden, más o menos una unidad por semana. Cada lección tiene un ejemplo resuelto, una comprobación rápida y una tarea que aplicas a tu propio trabajo o estudios. Guarda tu trabajo en tu portafolio, usa las preguntas de práctica para fijar las ideas clave, termina el proyecto final con su rúbrica y haz el repaso final de 30 preguntas.
Las herramientas cambian rápido, así que revisa siempre los términos y funciones actuales de una herramienta antes de depender de ella. Terminar este curso es un registro de aprendizaje de McLearn, no una licencia ni crédito académico. ¡Empecemos!`},

  civil_service:{en:`Welcome to Civil Service Exam Prep from McLearn Media.
This course is for anyone who wants a government job: federal, Postal Service, state, county or city, in an office, on a public works crew, or in police, fire or corrections.
There is no single civil service exam. Each agency writes its own test, but most test the same skills, and that is what you will practice: reading and written material, spelling and grammar, arithmetic and record keeping, clerical speed and accuracy, reasoning and judgment.
The first unit explains how government hiring works, from USAJOBS and the Postal Service assessments to eligible lists and veterans' preference. The last unit covers the licenses and certifications many government jobs require, how to find your own state's exams, applications, oral boards and test day.
How to use it: work through one unit a week, practice by category, and take the timed general practice exam near the end. Open Government jobs in my state to find your state's official jobs site.
McLearn is independent and not affiliated with any government agency. It can't certify you or promise a job, and your practice score is not an official score. Let's begin.`},

  medterm:{en:`Welcome to Medical Terminology and the Human Body from McLearn Media.
This is the foundation course of the Healthcare and Nursing Academy. It's for anyone starting in health care: future nurse aides, medical assistants, phlebotomists, pharmacy technicians and coders, and students exploring health careers.
Six units teach you how medical words are built from roots, prefixes and suffixes, how to avoid sound-alike and abbreviation mistakes, how to describe locations on the body, and the words for every body system, from the skin to the reproductive organs. The last unit puts it to work with medication, lab, imaging and surgery terms, and with turning a real-style chart note into plain language.
Here is how it helps. Once you know the word parts, you can decode words you have never seen, and every other health course gets easier.
How to use it: go in order, about one unit a week or two. Every lesson has a worked example, exercises, a quick check and a task. Finish with the Medical Language Field Guide capstone and the 40-question final review.
This course is education, not medical advice, and finishing it is a McLearn learning record, not a license or credential. Let's begin.`},

  cna:{en:`Welcome to Nurse Aide Exam and Career Prep from McLearn Media.
This course is for anyone training to become a certified nurse aide, sometimes called a CNA or state-tested nursing assistant, and for anyone thinking about a first job in healthcare.
Seven units follow the official nurse aide exam: your role and how certification works, residents' rights and the law, communication and psychosocial care, infection control and safety, daily living care, vital signs and common conditions, and moving clients safely, plus a step-by-step look at the skills test.
Here is how it helps. Every practice question is sorted into the eight categories of the national nurse aide exam outline, and the 70-question practice exam follows its shares, so you know what to expect on test day.
How to use it: study alongside your state-approved training program. Read a lesson, try the quick check, then practice by category, and take the timed practice exam near the end.
McLearn can't certify you. You need a state-approved training program with supervised hands-on practice, and you must pass your state's knowledge exam and skills test to be listed on the nurse aide registry. This course is education, not medical advice, and finishing it is a McLearn learning record, not a license. Let's begin.`},

  mental_wellness:{en:`Welcome to Mental Health and Wellness, a McLearn Media original.
This course talks about mental health the way a good friend would: plainly, kindly and with facts. There are eight units and 32 lessons. You will learn what mental health is, what wears a mind out, what common conditions look like, skills for hard days, how to find care, how to support someone you love, mental health at home and at work, and what to do in a crisis.
You never have to share anything private. What you write in the Wellness Center stays on your own device.
Please know what this is not. It is education. It is not therapy, a diagnosis or a crisis service. If you are in crisis in the United States, call or text 988 now. If a life is in danger, call 911. The lessons about getting help and crisis are always open, so you can go to them first.
Take it slowly. One lesson a day is plenty. Let's get started.`,
    es:`Bienvenido a Salud mental y bienestar, un curso original de McLearn Media.
Ocho unidades y 32 lecciones explican qué es la salud mental, qué agota la mente, cómo afrontar días difíciles, cómo encontrar atención y cómo apoyar a alguien. Las lecciones están en inglés.
Es educación. No es terapia, diagnóstico ni un servicio de crisis. Si estás en crisis en Estados Unidos, llama al 988 y oprime 2, o envía AYUDA al 988. Si hay peligro de vida, llama al 911.`},
  substance_recovery:{en:`Welcome to Substance Use, Addiction and Recovery, a McLearn Media original.
This course is for anyone who uses, anyone who used to, and anyone who loves someone who does. There are seven units and 35 lessons. You will learn what addiction is, what the main drugs do, how to spot the signs, what to do in an overdose, how treatment works, how to cope, how to live with a mental health condition and a substance problem at the same time, and how to help someone get help.
There are no scare stories here, and there is no shame.
This is education, not medical care. One safety rule before we begin. If a person drinks heavily every day, or takes calming pills every day, they should not stop all at once without a doctor. It can be deadly.
For free, private help finding treatment in the United States, call 1-800-662-4357, day or night. In a crisis, call or text 988. In an emergency, call 911. The overdose lesson is always open. Let's begin.`,
    es:`Bienvenido a Uso de sustancias, adicción y recuperación, un curso original de McLearn Media.
Siete unidades y 35 lecciones explican la adicción, las señales, qué hacer en una sobredosis, el tratamiento, cómo afrontar y cómo ayudar. Las lecciones están en inglés.
Es educación, no atención médica. Quien bebe mucho a diario o toma calmantes a diario no debe dejarlos de golpe sin un médico. Para encontrar tratamiento gratis y en privado, llama al 1-800-662-4357. En una crisis, llama al 988. En una emergencia, llama al 911.`},
  autism:{en:`Welcome to Understanding and Living with Autism, a McLearn Media original.
This course is for parents and families, teachers and caregivers, autistic teens and adults, and anyone who wants to understand autism accurately and support autistic people well.
Six units cover what autism is and how it is diagnosed, its history and the myths that still spread, sensory needs, meltdowns and health, girls, women and masking, communication and AAC, friendship and bullying, supports and treatments, school rights under IDEA and Section 504, and adult life: work, benefits, independent living and family support.
Here is how it helps. You will learn what most people don't know about autism, from the evidence and from autistic people themselves. Where experts disagree, such as the debate over ABA, the lesson shows both sides and what the research says.
How to use it: go in order, about two weeks per unit. Each lesson has a worked example, exercises, a quick check and a task you can use with a real person. Finish the Autism Support Guide capstone with its rubric, and take the 30-question final review.
This course is education, not diagnosis or medical advice, and finishing it is a McLearn learning record, not credit or a credential. If you are worried about yourself or someone you love, the lessons explain how to get a proper evaluation. Let's begin.`},

  black_history:{en:`Welcome to Black History: Before Adam, Beyond the Chains, a McLearn Media original built from the book by Michael Shun McLaurin.
This course is for high school students, homeschool families and adult learners who want the full story of African peoples and the diaspora, told with evidence.
Ten units follow the book: human origins in Africa and the Nile kingdoms, African science and technology, kings, queens and empires, Africans in Europe and the medieval world, the Americas and Afro-Indigenous history, the laws behind the slave trade and colonization, hard truths and the wider diaspora, freedom won by Maroons, Haiti and Ethiopia, Reconstruction and Mississippi, and Pan-Africanism to today.
Here is how it helps. You will learn the achievements that textbooks often skip, and you will learn to check every claim: who said it, when, and what the evidence shows. Where historians disagree, the lesson says so and shows both sides.
How to use it: go in order, about three weeks per unit over a school year. Each lesson has a worked example, a quick check and an applied task, and each unit ends with an essay. Use the practice questions to lock in key facts, finish the Local-to-Global Archive Exhibit with its rubric, and take the 30-question final review.
Finishing this course is a McLearn learning record, not a state-approved course or academic credit. A school or homeschool family can decide how to count it. Let's begin.`},

  leadership:{en:`Welcome to Leadership and Communication, a McLearn Media original.
This course is for new and growing leaders in any setting: work, school, church, community and family. If people look to you, or you want them to, this course is for you. You do not need a title to lead.
Six units cover leading yourself with self-awareness and accountability, communicating and presenting with clarity, giving and receiving feedback and coaching others, building teams people trust, making decisions and resolving conflict, and leading change ethically and inclusively.
Here is how it helps. Employers rank communication and leadership among the skills they want most, and they are skills you can practice. Every lesson gives you a tool you can use the same day, and the course ends with your own leadership development plan, saved in your portfolio.
How to use it: go in order, about one unit a week. Each lesson has a worked example, a quick check and a practice task. Try each tool with a real person or team, then write down what happened. Use the practice questions to lock in key ideas, finish the capstone with its rubric, and take the 30-question final review.
Finishing this course is a McLearn learning record, not a license or academic credit. What it gives you is a plan and the habits to grow as a leader. Let's lead.`,
    es:`Bienvenido a Liderazgo y comunicación, un curso original de McLearn Media.
Este curso es para líderes nuevos y en crecimiento en cualquier ámbito: el trabajo, la escuela, la iglesia, la comunidad y la familia. Si la gente te busca como guía, o quieres que lo haga, este curso es para ti. No necesitas un cargo para liderar.
Seis unidades cubren cómo liderarte a ti mismo con conciencia de ti y responsabilidad, comunicarte y presentar con claridad, dar y recibir retroalimentación y entrenar a otros, formar equipos en los que la gente confía, tomar decisiones y resolver conflictos, y liderar el cambio con ética e inclusión.
Así te ayuda: los empleadores ponen la comunicación y el liderazgo entre las habilidades que más buscan, y son habilidades que se pueden practicar. Cada lección te da una herramienta que puedes usar el mismo día, y el curso termina con tu propio plan de desarrollo como líder, guardado en tu portafolio.
Cómo usarlo: avanza en orden, más o menos una unidad por semana. Cada lección tiene un ejemplo resuelto, una comprobación rápida y una tarea práctica. Prueba cada herramienta con una persona o un equipo real y luego anota qué pasó. Usa las preguntas de práctica para fijar las ideas clave, termina el proyecto final con su rúbrica y haz el repaso final de 30 preguntas.
Terminar este curso es un registro de aprendizaje de McLearn, no una licencia ni crédito académico. Lo que te da es un plan y los hábitos para crecer como líder. ¡A liderar!`}
};

/* An intro for any course without a written one, built from its own description and objectives. */
function introAuto(c){
  const acad = c.division === 'academic', obj = (c.objectives || []).slice(0, 4);
  return [`Welcome to ${c.title}, from McLearn Media.`, c.tagline || '', c.description || '',
    obj.length ? `By the end, you will be able to: ${obj.map(o => String(o).replace(/\.$/, '')).join('; ')}.` : '',
    `How to use it: go through the ${nLessons(c)} lessons in order. Check yourself with the quick checks, then use the practice questions${acad ? ' and the timed practice exam' : ''} to lock it in.`,
    acad ? `This is independent study material, not made by or connected to ${c.publisher || 'the test publisher'}, and it is not an official score or license.` : 'Finishing this course is a McLearn learning record, not a license or academic credit.',
    "Let's begin."].filter(Boolean).join('\n');
}
const introLang = c => (typeof esCourse === 'function' && esCourse(c) && (INTROS[c.id] || {}).es ? 'es' : 'en');
const introText = (c, lang) => { const e = INTROS[c.id] || {}; return (lang || introLang(c)) === 'es' && e.es ? e.es : e.en || introAuto(c); };
const introMin = (t, es) => { const m = Math.round(String(t).split(/\s+/).length / 150 * 2) / 2, n = String(m).replace('.5', '½');
  return es ? (m <= 1 ? 'alrededor de 1 minuto' : `alrededor de ${n} minutos`) : (m <= 1 ? 'about 1 minute' : `about ${n} minutes`); };
const trI = (en, es) => (typeof uiLang === 'function' && uiLang() === 'es' ? es : en);
/* An owner recording: a https link, or a file uploaded to learn/media/ (for example media/intros/act-intro.m4a). */
const mediaSrc = v => { v = String(v || '').trim(); return /^https:\/\//.test(v) || /^media\/[A-Za-z0-9_\-/]+\.(mp3|m4a|mp4|webm|ogg|wav|aac)$/i.test(v) ? v : ''; };
function introMedia(c, lang){ const m = ((MEDIA.data || {})[c.id] || {}).intro || {}, es = lang === 'es';
  return {audio:mediaSrc(es ? m.audio_es : m.audio), yt:ytId(es ? m.youtube_es : m.youtube)}; }

AFTER.push(() => {
  const m = location.hash.match(/^#course-(.+)$/), head = document.querySelector('#main .chead'); if (!m || !head || document.getElementById('intro')) return;
  const c = bySlug(decodeURIComponent(m[1])); if (!c) return;
  const lang = introLang(c), text = introText(c, lang), md = introMedia(c, lang), es = lang === 'es';
  const paras = text.split('\n').map(t => t.trim()).filter(Boolean).map(t => `<p>${esc(t)}</p>`).join('');
  head.insertAdjacentHTML('afterend', `<section class="band intro noprint" id="intro" aria-labelledby="introh">
    <h2 id="introh">${trI('Meet this course', 'Conoce este curso')}</h2>
    <p class="small muted">${trI('What it covers, who it\'s for, how it helps, and how to use it', 'Qué cubre, para quién es, cómo te ayuda y cómo usarlo')} · ${introMin(text, trI(0, 1))}</p>
    ${md.yt ? `<div class="yt" data-yt="${md.yt}"><button class="ytplay" data-act="ytPlay" data-id="${md.yt}" aria-label="${trI('Play the intro video', 'Ver el video de introducción')}: ${esc(c.title)}"><img src="https://i.ytimg.com/vi/${md.yt}/hqdefault.jpg" alt="" loading="lazy"><span aria-hidden="true">${PLAY}</span></button></div>` : ''}
    ${md.audio ? `<audio controls preload="none" src="${esc(md.audio)}" style="width:100%" title="Course intro: ${esc(c.title)}"></audio>` : ''}
    <div class="row">${DEV.speech ? `<button class="btn ${md.audio || md.yt ? 'sm quiet' : ''}" data-act="introPlay" data-c="${esc(c.slug)}" aria-describedby="introh">${PLAY}<span>${introBtn(!!(md.audio || md.yt), false)}</span></button>` : ''}
      ${DEV.speech || md.audio || md.yt ? '' : `<span class="small muted">${trI('This device cannot read aloud. Read the intro below.', 'Este dispositivo no puede leer en voz alta. Lee la introducción abajo.')}</span>`}</div>
    <details id="introtext"><summary>${trI('Read the intro', 'Leer la introducción')}</summary><div lang="${lang}" data-ct="">${paras}</div></details></section>`);
});
const introBlocks = () => [...document.querySelectorAll('#introtext p')];
Object.assign(A, {
  introPlay(b){ if (SPK.on && SPK.collect === introBlocks) { speakStop(); syncIntro(); return; }
    const d = document.getElementById('introtext'); if (d) d.open = true;
    document.querySelectorAll('#intro audio').forEach(a => a.pause());
    speakStart(introBlocks); syncIntro(); const g = SPK.gen, t = setInterval(() => { if (!SPK.on || SPK.collect !== introBlocks || g > SPK.gen) { clearInterval(t); syncIntro(); } }, 500); }
});
function syncIntro(){ const b = document.querySelector('[data-act=introPlay] span'); if (!b) return; const on = SPK.on && SPK.collect === introBlocks;
  b.textContent = introBtn(!!document.querySelector('#intro audio, #intro .yt'), on); }
const introBtn = (rec, on) => on ? trI('Stop the intro', 'Detener la introducción') : rec ? trI('Or hear it in my device\'s voice', 'O escúchala con la voz de mi dispositivo') : trI('Play the intro', 'Escuchar la introducción');

/* ---------- Video studio: intro script, in-browser voice recording and the recording link ---------- */
const REC = {r:null, chunks:[], url:'', type:'', cid:''};
const introFile = (c, es) => `${c.id}-intro${es ? '-es' : ''}.${/mp4|m4a|aac/.test(REC.type) ? 'm4a' : /ogg/.test(REC.type) ? 'ogg' : 'webm'}`;
AFTER.push(() => {
  if (location.hash !== '#studio' || document.getElementById('studiointro')) return;
  const first = document.querySelector('#main section.band'); if (!first || typeof ST === 'undefined') return;
  const c = byId(ST.cid); if (!c) return;
  const D = MEDIA.draft || {}, cur = (D[c.id] || {}).intro || {}, hasEs = !!(INTROS[c.id] || {}).es, en = introText(c, 'en');
  const canRec = !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
  first.insertAdjacentHTML('afterend', `<section class="band" id="studiointro"><h2>Course intro ("Meet this course")</h2>
    <p class="small">Learners hear this intro at the top of the course page in their device's voice. To use your own voice, record the script, upload the file, and put its path below. ${introMin(en)} at a relaxed pace.</p>
    <details><summary>Intro script (English)</summary><pre class="script">${esc(en)}</pre><button class="btn sm quiet" data-act="introCopy" data-l="en">Copy script</button></details>
    ${hasEs ? `<details><summary>Intro script (Spanish)</summary><pre class="script" lang="es">${esc(introText(c, 'es'))}</pre><button class="btn sm quiet" data-act="introCopy" data-l="es">Copy script</button></details>` : ''}
    <div class="row" style="margin-top:10px">${canRec ? `<button class="btn sm" data-act="introRec">${REC.r ? 'Stop recording' : 'Record my voice'}</button>` : '<span class="small muted">This browser cannot record here. Record on your phone instead.</span>'}
      ${REC.url && REC.cid === c.id ? `<audio controls src="${REC.url}"></audio><button class="btn sm quiet" data-act="introDl" data-l="en">Download English file</button>${hasEs ? '<button class="btn sm ghost" data-act="introDl" data-l="es">Download as Spanish file</button>' : ''}` : ''}</div>
    <p class="tiny muted">Then upload the file on GitHub to <a href="https://github.com/mclearn2025-a11y/Mclearn-Media-/upload/main/learn/media/intros" target="_blank" rel="noopener">learn/media/intros</a> and type its path below, for example media/intros/${esc(c.id)}-intro.m4a. A full https link to an audio file, or a YouTube link for a video intro, also works.</p>
    <div class="form"><div><label for="intA">Intro recording (English)</label><input id="intA" data-intro="audio" value="${esc(cur.audio || '')}" placeholder="media/intros/${esc(c.id)}-intro.m4a"></div>
      <div><label for="intY">Intro video on YouTube (optional)</label><input id="intY" data-intro="youtube" value="${esc(cur.youtube || '')}" placeholder="Paste YouTube link"></div>
      ${hasEs ? `<div><label for="intAe">Spanish intro recording</label><input id="intAe" data-intro="audio_es" value="${esc(cur.audio_es || '')}" placeholder="media/intros/${esc(c.id)}-intro-es.m4a"></div>` : ''}</div>
    <p class="tiny muted">Press "Copy media file" at the bottom of this page when you are done.</p></section>`);
});
document.addEventListener('input', e => { const k = e.target.dataset.intro; if (!k || !MEDIA.draft || typeof ST === 'undefined') return; const D = MEDIA.draft, cid = ST.cid, v = e.target.value.trim();
  const ok = k === 'youtube' ? ytId(v) : mediaSrc(v); D[cid] = D[cid] || {}; const it = D[cid].intro = {...(D[cid].intro || {})};
  if (ok) it[k] = k === 'youtube' ? 'https://youtu.be/' + ok : ok; else delete it[k];
  if (!Object.keys(it).length) delete D[cid].intro;
  e.target.setAttribute('aria-invalid', String(!!v && !ok)); });
Object.assign(A, {
  introCopy(b){ const c = byId(ST.cid); copy(introText(c, b.dataset.l), 'Intro script copied.'); },
  introRec(){ if (REC.r) { REC.r.stop(); return; }
    navigator.mediaDevices.getUserMedia({audio:true}).then(stream => {
      const type = ['audio/mp4', 'audio/webm;codecs=opus', 'audio/webm', 'audio/ogg'].find(t => MediaRecorder.isTypeSupported && MediaRecorder.isTypeSupported(t)) || '';
      const r = new MediaRecorder(stream, type ? {mimeType:type} : undefined); REC.r = r; REC.chunks = []; REC.cid = ST.cid;
      r.ondataavailable = e => e.data.size && REC.chunks.push(e.data);
      r.onstop = () => { stream.getTracks().forEach(t => t.stop()); REC.type = r.mimeType || type || 'audio/webm'; if (REC.url) URL.revokeObjectURL(REC.url);
        REC.url = URL.createObjectURL(new Blob(REC.chunks, {type:REC.type})); REC.r = null; redraw(); toast('Recording ready. Play it back, then download it.'); };
      r.start(); redraw(); toast('Recording. Read the intro script, then press "Stop recording".');
    }, () => toast('The microphone is blocked. Allow it in your browser settings, or record on your phone.')); },
  introDl(b){ const c = byId(REC.cid); if (!REC.url || !c) return; const a = document.createElement('a'); a.href = REC.url; a.download = introFile(c, b.dataset.l === 'es'); document.body.appendChild(a); a.click(); a.remove(); }
});
