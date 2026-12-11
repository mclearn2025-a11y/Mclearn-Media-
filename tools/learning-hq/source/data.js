/* ===== Course catalog data =====
   Each course: id, div ('acad' | 'orig'), title, code, level, tagline, desc,
   objectives[], completion, refs[[label,url]], tags[], reviewed, status,
   lessons[{t, min, obj, teach[], show, apply}], quiz[{q, c[], a, why}]
   This structure is what the future Instructor Studio will read and write. */
const REVIEWED = '2026-12-07';
const EXTRAS = [
{
  id:'praxis-5358', div:'acad', code:'Praxis 5358', title:'Gifted Education Prep', level:'Professional',
  tagline:'Identify, serve and advocate for gifted and talented learners.',
  desc:'A structured study program for educators preparing for the Praxis Gifted Education (5358) test. It covers how giftedness is defined, how students are identified, and how schools design programs and differentiate instruction for advanced learners.',
  objectives:['Compare major definitions and models of giftedness','Describe fair, multiple-measure identification practices','Choose acceleration, enrichment and differentiation strategies for a given learner'],
  tags:['teaching','educator'],
  refs:[['ETS Praxis: test overview and current specifications','https://www.ets.org/praxis.html'],['National Association for Gifted Children','https://nagc.org/']],
  lessons:[
    {t:'Who are gifted learners?', min:20, obj:'Explain three widely used ways of defining giftedness.',
     teach:['The U.S. federal definition (from the 1972 Marland Report onward) describes high performance capability in intellectual, creative, artistic, leadership or specific academic areas, which shows that giftedness is broader than an IQ score.','Joseph Renzulli\'s Three-Ring Conception describes gifted behavior as the interaction of above-average ability, creativity and task commitment.','Françoys Gagné\'s Differentiated Model of Giftedness and Talent separates gifts (natural abilities) from talents (developed skills), with environment and personal traits acting as catalysts.'],
     show:'Maya reads two grade levels ahead, invents elaborate board games, and will spend a weekend building a model city. Under Renzulli\'s model, her teacher sees all three rings: above-average ability (reading), creativity (game design) and task commitment (sustained projects).',
     apply:'Write a one-paragraph profile of a real or imagined learner. Name the definition or model that best explains their strengths, and say why.'},
    {t:'Identification and assessment', min:25, obj:'Describe fair identification practices that use multiple measures.',
     teach:['Strong identification uses multiple measures, such as ability tests, achievement data, performance samples and rating scales, instead of a single cutoff score.','Universal screening (testing every student at a grade level) finds more students from underrepresented groups than relying on teacher or parent referral alone.','Nonverbal ability measures and local norms can reduce bias for English learners and students from low-income backgrounds. Twice-exceptional (2e) students are both gifted and have a disability, and their strengths and needs can mask each other.'],
     show:'A district moves from referral-only to screening every second grader with a nonverbal ability test, then reviews portfolios for students near the cutoff. The number of identified English learners triples in one year.',
     apply:'List three pieces of evidence you would collect before recommending a student for gifted services, and one way each could be biased.'},
    {t:'Programming and differentiation', min:25, obj:'Match a learner\'s needs to acceleration, enrichment or differentiation strategies.',
     teach:['Acceleration moves students through content faster: grade skipping, subject acceleration, early entrance and dual enrollment. Research consistently supports its academic benefits when it is well planned.','Curriculum compacting means pre-assessing, skipping material the student has already mastered, and replacing that time with enrichment or deeper study.','Tiered assignments, cluster grouping, independent study and problem-based learning let teachers differentiate content, process and product within the regular classroom.'],
     show:'A fifth grader scores 95% on a fractions pre-test. Her teacher compacts the three-week unit into a few days of review, then she designs a recipe-scaling project for the class bake sale.',
     apply:'Describe a unit you know well. Explain how you would compact it for a student who already knows most of it.'}
  ],
  quiz:[
    {q:'Renzulli\'s Three-Ring Conception of giftedness includes which three components?', c:['IQ, grades and motivation','Above-average ability, creativity and task commitment','Gifts, talents and catalysts','Verbal, quantitative and spatial reasoning'], a:1, why:'Renzulli describes gifted behavior as the overlap of above-average ability, creativity and task commitment. Gifts, talents and catalysts belong to Gagné\'s model.'},
    {q:'What is the main purpose of universal screening in gifted identification?', c:['To reduce testing costs','To replace all other measures','To find capable students who are often missed by referral alone','To rank all students in a school'], a:2, why:'Referral-based systems under-identify students from underrepresented groups. Screening everyone gives every student a chance to be noticed.'},
    {q:'A teacher pre-tests a student, removes content the student has mastered, and replaces it with enrichment. This strategy is called:', c:['Curriculum compacting','Grade skipping','Cluster grouping','Tracking'], a:0, why:'Curriculum compacting has three steps: pre-assess, eliminate mastered material, and replace it with more challenging work.'},
    {q:'A "twice-exceptional" student is one who:', c:['Has been accelerated twice','Is gifted in two subjects','Is gifted and also has a disability','Scores in the top 2% on two tests'], a:2, why:'Twice-exceptional (2e) learners are gifted and have a disability, such as ADHD or a learning disability. Each can mask the other.'}
  ]
},
{
  id:'praxis-5412', div:'acad', code:'Praxis 5412', title:'Educational Leadership Prep', level:'Professional',
  tagline:'Lead schools with vision, instructional focus and integrity.',
  desc:'A study program for aspiring principals and administrators preparing for the Praxis Educational Leadership: Administration and Supervision (5412) test. It covers vision and ethics, instructional leadership, school operations and community engagement.',
  objectives:['Connect leadership decisions to a shared vision and professional standards','Plan instructional improvement using data and collaborative teams','Apply legal, ethical and operational principles to school scenarios'],
  tags:['teaching','educator','leadership'],
  refs:[['ETS Praxis: test overview and current specifications','https://www.ets.org/praxis.html'],['Professional Standards for Educational Leaders (NPBEA)','https://www.npbea.org/psel/']],
  lessons:[
    {t:'Vision, mission and ethics', min:20, obj:'Explain how a shared vision and ethical standards guide school leadership.',
     teach:['The Professional Standards for Educational Leaders (PSEL, 2015) describe ten standards, beginning with mission, vision and core values and ethics and professional norms.','A vision is built with stakeholders, not announced to them. Leaders revisit it when they set priorities, budgets and schedules.','Ethical leadership means putting students\' interests first, acting with transparency, and treating staff, students and families fairly and consistently.'],
     show:'A new principal holds listening sessions with teachers, students and families before rewriting the school\'s mission. The final statement uses phrases from all three groups, and staff refer to it when choosing a new reading program.',
     apply:'Draft a two-sentence vision statement for a school you know, and list the three groups you would ask for input first.'},
    {t:'Instructional leadership', min:25, obj:'Plan an instructional improvement cycle using data and teacher teams.',
     teach:['Instructional leaders spend time in classrooms, give specific and timely feedback, and protect time for teaching and learning.','Professional learning communities (PLCs) focus on four questions: What do we want students to learn? How will we know they learned it? What will we do if they did not? What will we do if they already have?','Effective data use starts with disaggregating results by student group and skill, then choosing a focused goal and monitoring progress.'],
     show:'Eighth-grade math scores drop. Instead of buying a new program, the principal meets the math team to disaggregate the results. They find the drop is concentrated in proportional reasoning and plan a six-week reteach with common checks.',
     apply:'Choose one school data point (attendance, grades or a test). Write the first three questions you would ask a team about it.'},
    {t:'Operations, law and community', min:25, obj:'Apply legal and operational principles to common school situations.',
     teach:['FERPA protects the privacy of student education records and gives parents (and students at 18) rights to review them.','Leaders manage budgets, schedules and facilities so that resources match the school\'s priorities, and they keep safety plans current and practiced.','Family and community engagement works best as two-way communication in families\' languages, with real roles in school decisions.'],
     show:'A community partner asks for a list of students\' names and grades to offer tutoring. The principal explains that FERPA limits sharing education records without consent, and instead sends families an opt-in form.',
     apply:'Write a short note to families announcing a schedule change. Make it clear, friendly and two-way by inviting a response.'}
  ],
  quiz:[
    {q:'PSEL, a common reference for leadership preparation, stands for:', c:['Principal Standards for Effective Learning','Professional Standards for Educational Leaders','Public School Evaluation Law','Performance Standards for Education Licensure'], a:1, why:'The Professional Standards for Educational Leaders (2015) were published by the National Policy Board for Educational Administration.'},
    {q:'Which federal law primarily protects the privacy of student education records?', c:['IDEA','Title IX','FERPA','ESSA'], a:2, why:'The Family Educational Rights and Privacy Act (FERPA) governs access to and disclosure of student education records.'},
    {q:'Test scores fall in one grade. What is the most effective first step for a school leader?', c:['Buy a new curriculum','Analyze disaggregated data with the teacher team','Replace the grade-level teachers','Add more test-prep days'], a:1, why:'Disaggregating the data with the team shows which skills and students are affected, so the response targets the real problem.'},
    {q:'"What will we do if students have already learned it?" is one of the guiding questions of:', c:['Professional learning communities','Site-based budgeting','Teacher evaluation rubrics','Crisis response plans'], a:0, why:'PLCs use four guiding questions about learning, evidence, intervention and extension.'}
  ]
},
{
  id:'praxis-5362', div:'acad', code:'Praxis 5362', title:'ESOL Prep', level:'Professional',
  tagline:'Teach English to speakers of other languages with confidence.',
  desc:'A study program for teachers preparing for the Praxis English to Speakers of Other Languages (5362) test. It covers language acquisition theory, linguistics, instruction, assessment and the legal foundations of English learner services.',
  objectives:['Explain key theories of second language acquisition','Analyze English sounds, word parts and sentence structure','Plan instruction and assessment that build both language and content'],
  tags:['teaching','educator'],
  refs:[['ETS Praxis: test overview and current specifications','https://www.ets.org/praxis.html'],['WIDA English Language Development Standards','https://wida.wisc.edu/']],
  lessons:[
    {t:'How second languages are acquired', min:20, obj:'Explain Krashen\'s and Cummins\'s core ideas and their classroom use.',
     teach:['Krashen\'s input hypothesis says learners acquire language through comprehensible input slightly above their current level (often written i+1).','The affective filter hypothesis says anxiety and low confidence block acquisition, so a low-stress classroom matters. Many beginners go through a silent period, understanding more than they produce.','Cummins distinguished BICS (social language, often developed in about 1 to 3 years) from CALP (academic language, which commonly takes 5 to 7 years or more).'],
     show:'A newcomer chats easily at lunch after a year but struggles with science textbooks. Her teacher recognizes strong BICS but developing CALP, and adds visuals, sentence frames and vocabulary previews to science lessons.',
     apply:'Name one classroom routine you would change to lower the affective filter for new English learners, and explain why.'},
    {t:'Linguistics essentials', min:25, obj:'Analyze words and sentences using basic linguistic terms.',
     teach:['Phonology studies sound systems, morphology studies word parts (morphemes), syntax studies sentence structure, semantics studies meaning, and pragmatics studies language use in social context.','A morpheme is the smallest unit of meaning. "Unhappiness" has three: un + happy + ness.','Learners transfer patterns from their first language (L1). Some transfers help (cognates like "family" and "familia"); others cause predictable errors that teachers can target.'],
     show:'A Spanish-speaking student writes "the car red." Her teacher identifies L1 syntax transfer (adjectives usually follow nouns in Spanish) and plans a short mini-lesson on adjective order.',
     apply:'Pick three multi-part English words and break each into morphemes. Note which parts carry meaning and which change grammar.'},
    {t:'Instruction, assessment and law', min:25, obj:'Plan a lesson with language objectives and appropriate scaffolds.',
     teach:['Sheltered instruction (for example, the SIOP model) pairs content objectives with language objectives and uses visuals, gestures, graphic organizers and structured talk.','WIDA describes six levels of English proficiency, from Entering to Reaching, and its standards help teachers match tasks to what students can do.','Lau v. Nichols (1974) held that schools must take steps so English learners can meaningfully take part in instruction.'],
     show:'A social studies lesson on the water cycle includes the language objective "Students will describe a process using first, next and finally." Students label a diagram, then explain it to a partner with sentence frames.',
     apply:'Write one content objective and one matching language objective for a lesson you might teach.'}
  ],
  quiz:[
    {q:'Academic language needed for reading textbooks and writing essays is called:', c:['BICS','CALP','L1 transfer','The silent period'], a:1, why:'CALP (Cognitive Academic Language Proficiency) is academic language. It usually takes much longer to develop than social language (BICS).'},
    {q:'According to Krashen, a high "affective filter" means:', c:['The student has advanced grammar','Anxiety or low confidence is blocking acquisition','The input is too easy','The student is in the silent period'], a:1, why:'The affective filter describes emotional barriers. When it is high, input does not become acquisition.'},
    {q:'How many morphemes are in the word "unhappiness"?', c:['One','Two','Three','Four'], a:2, why:'un- (not) + happy + -ness (state of) gives three morphemes.'},
    {q:'Which U.S. Supreme Court case held that schools must help English learners take meaningful part in instruction?', c:['Brown v. Board of Education','Plyler v. Doe','Lau v. Nichols','Tinker v. Des Moines'], a:2, why:'Lau v. Nichols (1974) found that equal materials alone did not give English learners equal access to education.'}
  ]
},
{
  id:'praxis-5355', div:'acad', code:'Praxis 5355', title:'Special Education Foundations Prep', level:'Professional',
  tagline:'Know the laws, learners and practices of special education.',
  desc:'A study program for educators preparing for the Praxis Special Education: Foundational Knowledge (5355) test. It covers special education law, learner characteristics, assessment, the IEP process and evidence-based instruction.',
  objectives:['Explain the core rights in IDEA and Section 504','Describe characteristics of learners across disability categories','Use assessment data to plan IEP goals, accommodations and instruction'],
  tags:['teaching','educator'],
  refs:[['ETS Praxis: test overview and current specifications','https://www.ets.org/praxis.html'],['U.S. Department of Education: IDEA','https://sites.ed.gov/idea/']],
  lessons:[
    {t:'Laws and rights', min:25, obj:'Explain FAPE, LRE, the IEP and Section 504.',
     teach:['The Individuals with Disabilities Education Act (IDEA) guarantees eligible students a free appropriate public education (FAPE) in the least restrictive environment (LRE).','LRE means students with disabilities are educated with peers without disabilities to the maximum extent appropriate, with supports, before more separate settings are considered.','Section 504 of the Rehabilitation Act of 1973 prohibits disability discrimination in programs receiving federal funds. A 504 plan provides accommodations for students who may not qualify for IDEA services.'],
     show:'A student with a reading disability is served in a general education class with a co-teacher and audiobooks, instead of a separate classroom. The team chose the least restrictive setting where she can make progress.',
     apply:'In your own words, explain the difference between an IEP and a 504 plan to a parent in three sentences.'},
    {t:'Learner characteristics', min:20, obj:'Describe common characteristics and needs across disability categories.',
     teach:['IDEA lists 13 disability categories, including specific learning disability, autism, emotional disturbance, intellectual disability and other health impairment.','Specific learning disability is the most common category. It affects processes like reading, writing or math and is not primarily the result of other factors such as limited instruction.','Every learner is an individual. Categories determine eligibility, but needs and goals come from each student\'s own data.'],
     show:'Two students share an autism eligibility. One needs support with social communication; the other mainly needs help with sensory regulation and transitions. Their IEPs look very different.',
     apply:'Describe one strength-based way to introduce a student\'s needs to a new teacher.'},
    {t:'Assessment, IEPs and instruction', min:25, obj:'Write a measurable goal and tell accommodations from modifications.',
     teach:['The IEP begins with the present levels of academic achievement and functional performance (PLAAFP), which describe what the student can do now and how the disability affects progress.','Annual goals must be measurable: condition, behavior and criterion (for example, "Given a grade-level passage, Sam will read 90 words per minute with 95% accuracy").','Accommodations change how a student learns or shows learning (extended time, read-aloud). Modifications change what is expected (fewer or simpler standards). MTSS or RTI provide tiered support for all students.'],
     show:'A student takes the same algebra test as classmates with extended time and a quiet room. That is an accommodation. If the test had fewer, simpler problems, it would be a modification.',
     apply:'Rewrite "Jordan will get better at writing" as a measurable annual goal.'}
  ],
  quiz:[
    {q:'Educating students with disabilities alongside peers without disabilities to the maximum extent appropriate describes:', c:['FAPE','LRE','PLAAFP','MTSS'], a:1, why:'The least restrictive environment (LRE) principle favors general education settings with supports.'},
    {q:'Extended time on a test is an example of:', c:['A modification','An accommodation','A related service','An eligibility category'], a:1, why:'Extended time changes how the student shows learning, not what is expected, so it is an accommodation.'},
    {q:'Which IEP section describes what a student can currently do and how the disability affects progress?', c:['Transition plan','Present levels (PLAAFP)','Prior written notice','Manifestation determination'], a:1, why:'Present levels of academic achievement and functional performance are the foundation for goals and services.'},
    {q:'Section 504 is part of which law?', c:['IDEA','The Rehabilitation Act of 1973','ESSA','FERPA'], a:1, why:'Section 504 of the Rehabilitation Act of 1973 prohibits disability discrimination in federally funded programs.'}
  ]
},
{
  id:'act-prep', div:'acad', code:'ACT', title:'ACT Enhanced Preparation', level:'High school',
  tagline:'Build the skills and strategy behind a stronger ACT score.',
  desc:'A preparation program for the enhanced ACT. It covers test strategy and pacing, English and reading skills, and core math. Always check the current format, timing and scoring at ACT\'s official site before test day.',
  objectives:['Plan pacing and guessing strategy for a timed test','Fix common grammar, punctuation and concision errors','Solve core algebra, function and geometry problems'],
  tags:['college'],
  refs:[['ACT: official test information','https://www.act.org/']],
  lessons:[
    {t:'Test format and strategy', min:15, obj:'Build a pacing and guessing plan for test day.',
     teach:['The enhanced ACT, introduced in 2025, is shorter than the earlier version. English, math and reading make up the composite score, and science is optional. Confirm current details at act.org.','There is no penalty for wrong answers, so answer every question, even with an educated guess.','Pace by checkpoints: know roughly where you should be at the halfway mark of each section, and skip and return to time-consuming questions.'],
     show:'Andre marks two hard geometry questions, finishes the easier ones, then returns with four minutes left. He answers both, guessing on one, and leaves nothing blank.',
     apply:'Take a timed set of 10 practice questions. Write down where you lost time and one change for next time.'},
    {t:'English and reading skills', min:25, obj:'Correct sentence boundaries and choose concise wording.',
     teach:['A comma splice joins two complete sentences with only a comma. Fix it with a period, a semicolon, or a comma plus a conjunction (and, but, so).','When two answers are both grammatical, the shortest one that keeps the meaning is usually best. Cut repeated ideas.','In reading, find the main idea of each paragraph before the questions, and support every answer with words from the passage.'],
     show:'"The team practiced daily, they won the title." This is a comma splice. A fix: "The team practiced daily, so they won the title."',
     apply:'Find a paragraph you wrote. Cut it by 20% without losing meaning, and note what you removed.'},
    {t:'Core math', min:25, obj:'Solve linear equations and interpret functions.',
     teach:['Solve linear equations by undoing operations in reverse order on both sides.','Slope is rise over run: (y2 - y1) ÷ (x2 - x1). In y = mx + b, m is the slope and b is the y-intercept.','Know area and perimeter of rectangles, triangles and circles, the Pythagorean theorem, and how to plug in answer choices when algebra is slow.'],
     show:'3x + 7 = 22. Subtract 7 to get 3x = 15, then divide by 3: x = 5. Check: 3(5) + 7 = 22.',
     apply:'Write and solve a real-life linear equation, such as a phone plan with a monthly fee plus a cost per gigabyte.'}
  ],
  quiz:[
    {q:'Which revision correctly fixes this sentence? "The bus was late, we missed the opening."', c:['The bus was late, we, missed the opening.','The bus was late; we missed the opening.','The bus was late we missed the opening.','The bus, was late, we missed the opening.'], a:1, why:'A semicolon can join two complete sentences. The original is a comma splice.'},
    {q:'If 3x + 7 = 22, what is x?', c:['3','5','7','15'], a:1, why:'Subtract 7 (3x = 15), then divide by 3 (x = 5).'},
    {q:'Which choice is most concise without losing meaning? "She returned back to the office again at 3 p.m."', c:['She returned back to the office at 3 p.m.','She returned to the office at 3 p.m.','She went back and returned to the office at 3 p.m.','At 3 p.m., she returned back to the office again.'], a:1, why:'"Returned" already means went back, so "back" and "again" are redundant.'},
    {q:'Because the ACT does not penalize wrong answers, the best strategy is to:', c:['Skip questions you are unsure of','Answer every question','Answer only the first half of each section','Leave hard questions blank'], a:1, why:'A blank earns nothing; a guess has a chance of earning a point.'}
  ]
},
{
  id:'sat-prep', div:'acad', code:'Digital SAT', title:'Digital SAT Preparation', level:'High school',
  tagline:'Prepare for the adaptive, on-screen SAT.',
  desc:'A preparation program for the digital SAT. It covers how the adaptive test works, Reading and Writing skills, and the most tested math. Check the current format and policies at the College Board\'s official site.',
  objectives:['Explain how the adaptive modules work and plan accordingly','Answer words-in-context, transitions and boundaries questions','Solve linear, percent and system problems efficiently'],
  tags:['college'],
  refs:[['College Board SAT Suite','https://satsuite.collegeboard.org/']],
  lessons:[
    {t:'How the digital SAT works', min:15, obj:'Describe the test\'s structure and adaptive design.',
     teach:['The digital SAT is taken in the Bluebook app and has two sections, Reading and Writing, and Math, each split into two modules.','It is multistage adaptive: how you do on the first module of a section decides the difficulty of the second module.','Reading and Writing passages are short, with one question each. A built-in graphing calculator is available for the whole Math section.'],
     show:'Priya practices with the Bluebook full-length tests so the tools, timer and question flagging feel familiar before test day.',
     apply:'Write your test-day checklist: device, app, admission ticket, ID and a plan for the break.'},
    {t:'Reading and Writing skills', min:25, obj:'Choose transitions and words that fit the logic of a passage.',
     teach:['Transitions show relationships: contrast (however, yet), cause (therefore, thus), addition (moreover, also) and example (for instance).','For words in context, predict your own word from the sentence before you look at the choices.','Boundaries questions test punctuation between clauses: periods, semicolons, colons and commas.'],
     show:'"The experiment was expensive. ____, it produced the clearest results yet." The second sentence contrasts with the first, so "However" fits.',
     apply:'Write three pairs of sentences, each joined by a different kind of transition.'},
    {t:'Most-tested math', min:25, obj:'Solve slope, percent and system problems.',
     teach:['Slope through two points: (y2 - y1) ÷ (x2 - x1).','Percent change = (new - old) ÷ old × 100.','Systems of equations can be solved by substitution, elimination, or by graphing both lines and finding where they meet.'],
     show:'A price rises from $40 to $50. Percent change = (50 - 40) ÷ 40 = 0.25, a 25% increase.',
     apply:'Find a real price change (groceries, gas, a game) and calculate its percent change.'}
  ],
  quiz:[
    {q:'"The experiment was expensive. ____, it produced the clearest results yet." Which transition fits best?', c:['Therefore','However','For example','Similarly'], a:1, why:'The second sentence contrasts with the first, so a contrast word like "However" is correct.'},
    {q:'What is the slope of the line through (1, 2) and (3, 8)?', c:['2','3','4','6'], a:1, why:'(8 - 2) ÷ (3 - 1) = 6 ÷ 2 = 3.'},
    {q:'A price increases from $40 to $50. What is the percent increase?', c:['10%','20%','25%','50%'], a:2, why:'(50 - 40) ÷ 40 = 0.25, which is 25%.'},
    {q:'On the digital SAT, what determines the difficulty of the second module in a section?', c:['A random draw','Your performance on the first module','Your PSAT score','The time of day'], a:1, why:'The test is multistage adaptive: first-module performance sets the second module\'s difficulty.'}
  ]
},
{
  id:'entrepreneurship', div:'orig', code:'MM-ENT', title:'Entrepreneurship & Small Business', level:'Beginner',
  tagline:'Turn an idea into a business people will pay for.',
  desc:'A practical McLearn Media original course on starting and growing a small business, from finding a real customer problem to planning, pricing, marketing and operations.',
  objectives:['Validate a business idea through customer conversations','Build a simple business model and break-even estimate','Plan marketing channels and track growth'],
  tags:['business'],
  refs:[['U.S. Small Business Administration: Plan your business','https://www.sba.gov/business-guide/plan-your-business'],['SCORE free small business mentoring','https://www.score.org/']],
  lessons:[
    {t:'Finding a problem worth solving', min:20, obj:'Run a customer discovery interview that reveals real needs.',
     teach:['Businesses succeed by solving a problem that customers already feel and spend time or money on.','In customer interviews, ask about past behavior ("Tell me about the last time…") instead of asking whether people would buy your idea.','Look for patterns across at least 10 conversations before deciding what to build.'],
     show:'Instead of asking "Would you use a meal-prep app?", Tasha asks parents, "Walk me through how you planned dinners last week." She learns the real pain is grocery lists, not recipes.',
     apply:'Write five customer interview questions about a problem you want to solve. Every question should ask about past behavior.'},
    {t:'Business model and planning', min:25, obj:'Estimate costs, pricing and break-even.',
     teach:['A business model answers: who is the customer, what value do you deliver, how do you reach them, and how do you make money?','A minimum viable product (MVP) is the simplest version that lets you learn from real customers.','Break-even units = fixed costs ÷ (price - variable cost per unit).'],
     show:'A candle maker has $1,200 in monthly fixed costs, sells candles for $25, and spends $10 per candle on materials. Break-even is 1,200 ÷ 15 = 80 candles a month.',
     apply:'Estimate the fixed costs, price and variable cost for your idea, and calculate your break-even point.'},
    {t:'Marketing, operations and growth', min:25, obj:'Choose marketing channels and the numbers to track.',
     teach:['Describe your target customer specifically: who they are, where they spend time and what they care about.','Pick one or two channels you can do well (local events, social media, referrals, partnerships) before adding more.','Track a few key numbers: customer acquisition cost, repeat purchase rate, monthly revenue and cash on hand.'],
     show:'A mobile car-detailing business gets most of its customers from referrals. The owner adds a $10 referral credit and tracks how many new customers each month mention a friend.',
     apply:'Write a one-page marketing plan: target customer, message, two channels and one number you will track weekly.'}
  ],
  quiz:[
    {q:'Which customer interview question gives the most reliable information?', c:['Would you buy this?','How much would you pay for my idea?','Tell me about the last time you dealt with this problem.','Don\'t you think this is a great idea?'], a:2, why:'Past behavior is a much better predictor than opinions about a hypothetical product.'},
    {q:'Fixed costs are $1,200 a month, price is $25 and variable cost is $10 per unit. What is the break-even point?', c:['48 units','80 units','120 units','1,200 units'], a:1, why:'1,200 ÷ (25 - 10) = 1,200 ÷ 15 = 80 units.'},
    {q:'A minimum viable product (MVP) is:', c:['The cheapest product on the market','The simplest version that lets you learn from real customers','A finished product with every feature','A product approved by investors'], a:1, why:'An MVP is about learning quickly with the least effort.'},
    {q:'Customer acquisition cost measures:', c:['The cost of making one product','The average cost of gaining one new customer','Total monthly expenses','The price customers pay'], a:1, why:'CAC is marketing and sales spending divided by the number of new customers gained.'}
  ]
},
{
  id:'filmmaking', div:'orig', code:'MM-FILM', title:'Filmmaking & Screenwriting', level:'Beginner',
  tagline:'Develop, write and produce your story for the screen.',
  desc:'A McLearn Media original course that takes you from story idea to screenplay to production plan, with the basics of directing, cinematography and editing.',
  objectives:['Develop a story with a clear logline and structure','Format scenes in standard screenplay style','Plan a shoot and apply core visual storytelling rules'],
  tags:['creative','film'],
  refs:[['Library of Congress: National Screening Room (film history examples)','https://www.loc.gov/collections/national-screening-room/']],
  lessons:[
    {t:'Story development', min:20, obj:'Write a logline and outline a story in three acts.',
     teach:['A logline sums up the story in one or two sentences: a protagonist, their goal, the obstacle and the stakes.','Three-act structure: setup (who and what is normal), confrontation (rising obstacles), resolution (the climax and its result).','Strong characters have a want (an outside goal) and a need (an inner change), and the story tests both.'],
     show:'"A shy food-truck cook must win a city cook-off to save her late father\'s business, but first she has to face the rival who once stole his recipes."',
     apply:'Write a logline for your own film idea, then list one key event for each act.'},
    {t:'Screenplay format', min:25, obj:'Format a scene with sluglines, action and dialogue.',
     teach:['Each scene starts with a slugline: INT. or EXT., the location, and the time of day (for example, INT. KITCHEN - NIGHT).','Action lines are short, present tense and describe only what we can see or hear.','In standard format, one page runs about one minute of screen time.'],
     show:'EXT. FOOD TRUCK - DAY / Rain hammers the awning. DANI flips a tortilla, eyes on the rival truck across the street.',
     apply:'Write a one-page scene in screenplay format with at least two characters.'},
    {t:'Production and post', min:25, obj:'Plan a shoot and apply the 180-degree rule.',
     teach:['Preproduction includes the script breakdown, shot list, schedule, locations, crew and budget.','The 180-degree rule keeps the camera on one side of an imaginary line between two characters, so their screen direction stays consistent.','Editing shapes rhythm and meaning. Get coverage (wide, medium and close shots) so the editor has choices.'],
     show:'For a two-person argument, the director shoots a wide master, then over-the-shoulder shots from the same side of the line, then close-ups for the emotional peak.',
     apply:'Create a shot list of six shots for the scene you wrote.'}
  ],
  quiz:[
    {q:'In standard screenplay format, one page is roughly:', c:['10 seconds','One minute','Five minutes','One scene'], a:1, why:'The page-per-minute guideline helps estimate a film\'s running time.'},
    {q:'"INT. KITCHEN - NIGHT" is an example of a:', c:['Logline','Slugline (scene heading)','Transition','Parenthetical'], a:1, why:'Sluglines open each scene with interior or exterior, location and time of day.'},
    {q:'The 180-degree rule helps to:', c:['Keep screen direction consistent between characters','Limit a film to 180 minutes','Light a scene evenly','Record clean audio'], a:0, why:'Staying on one side of the line keeps characters facing the same way across cuts.'},
    {q:'A logline should include:', c:['The full cast list','The protagonist, goal, obstacle and stakes','The shooting schedule','The ending twist in detail'], a:1, why:'A logline pitches the core dramatic situation in one or two sentences.'}
  ]
},
{
  id:'music', div:'orig', code:'MM-MUSIC', title:'Music Production & Creative Business', level:'Beginner',
  tagline:'Write, record, release and own your music.',
  desc:'A McLearn Media original course covering songwriting, home recording and mixing basics, and the business side of music: rights, royalties, distribution and promotion.',
  objectives:['Structure a song around a strong hook','Apply basic recording and mixing techniques','Explain the rights and royalties a release creates'],
  tags:['creative','music','business'],
  refs:[['U.S. Copyright Office: Music and copyright','https://www.copyright.gov/music-modernization/'],['U.S. ISRC agency','https://usisrc.org/']],
  lessons:[
    {t:'Songwriting', min:20, obj:'Build a song structure around a hook.',
     teach:['Common structure: verse, pre-chorus, chorus, verse, chorus, bridge, chorus.','The hook is the most memorable part, often in the chorus. It can be a lyric, melody or rhythm.','Verses tell the story with details; the chorus states the big idea.'],
     show:'A writer starts with the title line "Keep the porch light on," builds the chorus around it, then writes verses with specific images of home.',
     apply:'Write a chorus of four lines around a hook phrase, plus the first verse.'},
    {t:'Recording and mixing', min:25, obj:'Use gain staging, EQ, compression and panning.',
     teach:['Gain staging means recording at healthy levels with headroom, so nothing clips (distorts).','EQ shapes tone by boosting or cutting frequencies. Compression reduces dynamic range, making loud and soft parts more even.','Panning places sounds left to right. Compare your mix to a commercial reference track at the same volume.'],
     show:'A vocal jumps from whisper to shout. Light compression evens it out, a small EQ cut around muddy low-mids clears space, and it sits centered while guitars are panned left and right.',
     apply:'Mix a short loop or demo. Write down one EQ, one compression and one panning choice and why you made it.'},
    {t:'Rights, release and promotion', min:25, obj:'Explain the two copyrights in a recorded song and how royalties flow.',
     teach:['A recorded song has two copyrights: the composition (music and lyrics) and the sound recording (the master).','Performing rights organizations collect performance royalties for songwriters and publishers. Mechanical royalties are paid for reproducing compositions.','Distributors deliver music to streaming services. An ISRC code identifies a specific recording, and an ISWC identifies a composition.'],
     show:'An artist writes and records her own song. She registers the composition with a performing rights organization, uses a distributor that assigns an ISRC, and plans a four-week promotion calendar.',
     apply:'Make a release checklist for one song: rights, registrations, artwork, distribution and three promotion steps.'}
  ],
  quiz:[
    {q:'A recorded song usually involves which two copyrights?', c:['Lyrics and melody','Composition and sound recording','Radio and streaming','Artist and label'], a:1, why:'The composition (songwriting) and the sound recording (master) are separate copyrights.'},
    {q:'A compressor is mainly used to:', c:['Add reverb','Reduce dynamic range','Change the pitch','Pan a sound left or right'], a:1, why:'Compression narrows the gap between loud and soft parts.'},
    {q:'An ISRC code identifies:', c:['A songwriter','A specific sound recording','A record label','A concert venue'], a:1, why:'The International Standard Recording Code is unique to each recording.'},
    {q:'The most memorable part of a song, often in the chorus, is the:', c:['Bridge','Hook','Outro','Verse'], a:1, why:'The hook is designed to stick in the listener\'s memory.'}
  ]
},
{
  id:'writing', div:'orig', code:'MM-WRITE', title:'Writing, Publishing & Storytelling', level:'Beginner',
  tagline:'Develop your book from first idea to published work.',
  desc:'A McLearn Media original course on developing ideas, drafting, revising and editing, and choosing between traditional and independent publishing.',
  objectives:['Turn an idea into a premise and a working outline','Revise in the right order, from big picture to details','Compare publishing paths and prepare a manuscript'],
  tags:['creative','writing','college'],
  refs:[['U.S. ISBN Agency (Bowker)','https://www.myidentifiers.com/'],['U.S. Copyright Office','https://www.copyright.gov/']],
  lessons:[
    {t:'From idea to draft', min:20, obj:'Write a premise and plan a first draft.',
     teach:['A premise states who the story or book is about, what they want, and what stands in the way (for nonfiction: the reader\'s problem and your promise).','Some writers outline first, others discover the story by drafting. Many use a light outline and adjust.','Consistency beats intensity: a daily or weekly word goal finishes drafts.'],
     show:'A nonfiction premise: "First-time managers learn the ten conversations that build a trusting team in their first 90 days."',
     apply:'Write your premise in one sentence, then a five-point outline.'},
    {t:'Revision and editing', min:25, obj:'Revise in order and use "show, don\'t tell."',
     teach:['Edit in layers: developmental (structure and story), line editing (style and flow), copyediting (grammar and consistency), and proofreading (final typos).','"Show, don\'t tell" means revealing feelings and facts through action, detail and dialogue.','Read your work aloud; awkward sentences stand out.'],
     show:'Tell: "Marcus was nervous." Show: "Marcus wiped his palms on his jeans for the third time and checked the clock again."',
     apply:'Take one "telling" sentence from your draft and rewrite it to show.'},
    {t:'Publishing paths', min:25, obj:'Compare traditional and independent publishing.',
     teach:['Traditional publishing usually requires a query letter to literary agents, who pitch to publishers. Authors receive an advance and royalties.','Self-publishing gives you control and higher royalty rates, but you handle editing, cover, formatting, ISBNs and marketing.','Be careful with companies that charge large upfront fees and promise success; research any publisher before signing.'],
     show:'An author self-publishes a workbook: hires an editor, buys ISBNs, commissions a cover, formats print and ebook editions, and plans a launch email series.',
     apply:'Choose a publishing path for your project and list the next five steps.'}
  ],
  quiz:[
    {q:'What is the usual order of editing layers?', c:['Proofread, copyedit, line edit, developmental','Developmental, line edit, copyedit, proofread','Line edit, proofread, developmental, copyedit','Copyedit, developmental, proofread, line edit'], a:1, why:'Fix the big picture first. Polishing sentences that may be cut later wastes effort.'},
    {q:'A query letter is used to:', c:['Register a copyright','Pitch a book to a literary agent','Order printed copies','Request an ISBN'], a:1, why:'Query letters introduce your book to agents in traditional publishing.'},
    {q:'An ISBN identifies:', c:['An author','A specific edition and format of a book','A publishing contract','A literary agent'], a:1, why:'Each edition and format (hardcover, paperback, ebook) has its own ISBN.'},
    {q:'Which sentence shows rather than tells?', c:['She was angry.','She felt very upset.','She slammed the door so hard the pictures rattled.','She was not happy.'], a:2, why:'Action and concrete detail let readers infer the emotion.'}
  ]
},
{
  id:'ai-productivity', div:'orig', code:'MM-AI', title:'AI & Digital Productivity', level:'Beginner',
  tagline:'Use AI tools well, safely and responsibly.',
  desc:'A McLearn Media original course on AI literacy, effective prompting, responsible use, and simple ways to save time with digital tools.',
  objectives:['Explain what AI language tools do well and where they fail','Write clear prompts and improve results by iterating','Protect privacy and verify AI output before using it'],
  tags:['technology','business','college'],
  refs:[['NIST AI Risk Management Framework','https://www.nist.gov/itl/ai-risk-management-framework']],
  lessons:[
    {t:'AI literacy', min:20, obj:'Describe how AI language tools work and why they can be wrong.',
     teach:['Large language models generate text by predicting likely next words from patterns in their training data.','They can produce confident but false statements, often called hallucinations, including made-up sources.','Treat AI output as a draft from a fast assistant: useful, but something you check.'],
     show:'A student asks an AI tool for three sources on climate policy. One of the citations does not exist. She checks each source in a library database before using it.',
     apply:'Ask an AI tool a factual question you can check. Record what was right, what was wrong and how you verified it.'},
    {t:'Prompting well', min:25, obj:'Write prompts with role, task, context and format.',
     teach:['Good prompts include the task, the context (who it is for, why), constraints and the format you want.','Examples of what you want often improve results more than long instructions.','Iterate: ask for changes, point out what to keep, and request alternatives.'],
     show:'Weak: "Write an email." Better: "Write a friendly 120-word email to parents announcing Friday\'s early dismissal at 1 p.m. Include pickup instructions and end with a contact line."',
     apply:'Rewrite a vague prompt you have used into a specific one, then compare the results.'},
    {t:'Responsible use and automation', min:25, obj:'Use AI safely and set up a simple time-saving routine.',
     teach:['Do not paste private, confidential or personal information into tools unless you know how the data is handled and you are allowed to share it.','Check for bias and accuracy, and follow your school\'s or employer\'s rules on disclosing AI use.','Automate repeated work with templates, saved prompts, checklists and calendar routines before reaching for complex tools.'],
     show:'A small-business owner keeps a document of five tested prompts for product descriptions, plus a checklist to review every output for accuracy before posting.',
     apply:'Pick one weekly task and write a saved prompt or template that would make it faster.'}
  ],
  quiz:[
    {q:'When an AI tool states something false with confidence, it is often called a:', c:['Bug report','Hallucination','Firewall','Prompt injection'], a:1, why:'Hallucinations are fluent but incorrect outputs, including invented facts or sources.'},
    {q:'Which prompt is most likely to get a useful result?', c:['Write something about our sale.','Sale email.','Write a 100-word email to past customers announcing a 20% weekend sale, in a friendly tone, with one call to action.','Make it good.'], a:2, why:'It specifies audience, length, content, tone and the desired action.'},
    {q:'Before pasting a customer\'s personal data into an AI tool, you should:', c:['Do it; it is always safe','Check the tool\'s data policy and whether you are permitted to share it','Remove only the name','Ask the AI if it is safe'], a:1, why:'Privacy depends on the tool\'s data handling and your organization\'s rules.'},
    {q:'An AI tool gives you a citation for a report. What should you do?', c:['Use it as given','Verify the source exists and says what is claimed','Ask the AI to confirm it','Remove the author name'], a:1, why:'AI tools can invent citations, so always check the original source.'}
  ]
},
{
  id:'leadership', div:'orig', code:'MM-LEAD', title:'Leadership & Communication', level:'All levels',
  tagline:'Lead yourself, communicate clearly and build strong teams.',
  desc:'A McLearn Media original course on personal accountability, clear communication, feedback, decision-making and collaboration.',
  objectives:['Practice accountability and clear commitments','Give feedback that is specific and useful','Make decisions and build trust on a team'],
  tags:['leadership','business','educator'],
  refs:[['U.S. Office of Personnel Management: leadership development','https://www.opm.gov/policy-data-oversight/training-and-development/leadership-development/']],
  lessons:[
    {t:'Self-leadership and accountability', min:20, obj:'Make and keep clear commitments.',
     teach:['Leadership starts with managing your own time, energy and promises.','A clear commitment names what, by when and how others will know it is done.','Accountability means owning outcomes, including mistakes, and saying what you will do differently.'],
     show:'A project lead misses a deadline. Instead of blaming the vendor, she tells the team what happened, what she will change in the schedule, and the new delivery date.',
     apply:'List three commitments you have made this week. Rewrite any vague ones as what, by when and how it will be checked.'},
    {t:'Communication and feedback', min:25, obj:'Use active listening and the SBI feedback model.',
     teach:['Active listening means giving full attention, asking clarifying questions and summarizing what you heard before responding.','The Situation-Behavior-Impact (SBI) model keeps feedback specific: describe when and where, what the person did, and its effect.','Make clear requests: who, what and by when.'],
     show:'"In this morning\'s client call (situation), you summarized their concerns before presenting our plan (behavior). They told me afterward they felt heard (impact)."',
     apply:'Write one piece of positive and one piece of constructive feedback using SBI.'},
    {t:'Decisions and collaboration', min:25, obj:'Match decision process to the stakes and build team trust.',
     teach:['Easily reversible decisions can be made quickly; costly, hard-to-reverse ones deserve more input and analysis.','Make roles clear: who decides, who is consulted and who is informed.','Psychological safety is a shared belief that the team is safe for taking interpersonal risks, such as admitting mistakes or raising concerns.'],
     show:'A team leader opens meetings by asking "What is one thing that is not working?" and thanks people for raising problems early. Issues surface weeks sooner.',
     apply:'Think of a team decision coming up. Write who decides, who should be consulted and who needs to be informed.'}
  ],
  quiz:[
    {q:'The SBI feedback model stands for:', c:['Situation, Behavior, Impact','Strength, Balance, Improvement','Summary, Background, Idea','Speak, Brief, Inform'], a:0, why:'Situation-Behavior-Impact keeps feedback specific and focused on observable actions.'},
    {q:'Which is an example of active listening?', c:['Planning your reply while the other person talks','Summarizing what you heard before responding','Checking your phone','Finishing the speaker\'s sentences'], a:1, why:'Summarizing shows understanding and lets the speaker correct misunderstandings.'},
    {q:'Psychological safety on a team means:', c:['No one ever disagrees','People feel safe to take interpersonal risks such as admitting mistakes','Everyone has job security','The leader makes every decision'], a:1, why:'Psychologically safe teams raise problems and ideas without fear of embarrassment or punishment.'},
    {q:'For an easily reversible, low-cost decision, a good leader usually:', c:['Waits for complete information','Decides quickly and adjusts if needed','Holds several meetings','Delegates it to a committee'], a:1, why:'Speed matters more than certainty when a decision is cheap to reverse.'}
  ]
}
];

const INTERESTS = [
  ['teaching','Advance my teaching career'],['college','Prepare for college entrance tests'],
  ['business','Start or grow a business'],['film','Make films'],['music','Make and release music'],
  ['writing','Write and publish a book'],['technology','Use AI and digital tools'],['leadership','Lead people and communicate'],['finance','Manage my money']
];

