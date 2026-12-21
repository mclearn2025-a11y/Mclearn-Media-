/* ===================== Real-exam simulation, readiness and study plans ===================== */
/* Exam specs: the Praxis entries were checked against the official ETS Study Companions (2026-12-10); FoR 890 against
   Pearson's official practice test, ACT against "Preparing for the ACT Test 2026-2027", the SAT against College Board's
   Assessment Framework v4 (Sept 2026) and WorkKeys against ACT's WorkKeys pages and practice scoring key (2026-12-10).
   Each section lists [label shown to learners, real question count, bank categories that feed it]. */
/* Digital SAT content domains per module (College Board Assessment Framework v4): shares and Reading and Writing order. */
const RW_ORDER = ['Reading and Writing: Craft and Structure', 'Reading and Writing: Information and Ideas', 'Reading and Writing: Standard English Conventions', 'Reading and Writing: Expression of Ideas'];
const RW_RCS = [['Reading and Writing: Craft and Structure', 7.5], ['Reading and Writing: Information and Ideas', 7], ['Reading and Writing: Standard English Conventions', 7], ['Reading and Writing: Expression of Ideas', 5.5]];
const MATH_RCS = [['Math: Algebra', 8], ['Math: Advanced Math', 8], ['Math: Problem-Solving and Data Analysis', 3], ['Math: Geometry and Trigonometry', 3]];
const EXAMS = {
  /* 5358: count, time, category order and counts checked against the official ETS Study Companion PDF on 2026-12-10. */
  praxis5358:{name:'Praxis Gifted Education (5358)', scale:'Scaled score from 100 to 200', pass:'Each state sets its own passing score. Check the ETS score requirements page for your state.',
    sections:[{name:'Gifted Education', count:120, minutes:120, cats:[
      ['Development and Characteristics', 25, ['Development and Characteristics']],
      ['Learning Environment', 23, ['Learning Environment']],
      ['Instruction of Gifted Students', 33, ['Instruction']],
      ['Identification and Assessment', 22, ['Identification and Assessment']],
      ['Professionalism', 17, ['Professionalism']]]}]},
  /* 5412: count, time and category counts checked against the official ETS Study Companion PDF on 2026-12-10. */
  praxis5412:{name:'Praxis Educational Leadership: Administration and Supervision (5412)', scale:'Scaled score from 100 to 200', pass:'Each state sets its own passing score. Check the ETS score requirements page for your state.',
    sections:[{name:'Educational Leadership', count:120, minutes:165, cats:[
      ['Strategic Leadership', 20, ['Strategic leadership']],
      ['Instructional Leadership', 27, ['Instructional leadership']],
      ['Climate and Cultural Leadership', 22, ['Climate and cultural leadership']],
      ['Ethical Leadership', 19, ['Ethical leadership']],
      ['Organizational Leadership', 16, ['Organizational leadership']],
      ['Community Engagement Leadership', 16, ['Community engagement']]]}]},
  /* 5362: count, time and category counts checked against the official ETS Study Companion PDF on 2026-12-10. */
  praxis5362:{name:'Praxis English to Speakers of Other Languages (5362)', scale:'Scaled score from 100 to 200', pass:'Each state sets its own passing score. Check the ETS score requirements page for your state.',
    sections:[{name:'ESOL', count:120, minutes:120, cats:[
      ['Foundations of Linguistics', 22, ['Foundations of Linguistics']],
      ['Foundations of Language Learning', 26, ['Foundations of Language Learning']],
      ['Planning and Implementing Instruction', 28, ['Planning and Implementing Instruction']],
      ['Assessment and Evaluation', 18, ['Assessment and Evaluation']],
      ['Culture', 13, ['Culture']],
      ['Professionalism and Advocacy', 13, ['Professionalism and Advocacy']]]}], note:'The real test includes questions with an audio component. Listening questions here play a recording with your device\'s read-aloud voice, and each has a transcript if you can\'t use audio.'},
  /* 5355: count, time and category counts checked against the official ETS Study Companion PDF on 2026-12-10. */
  praxis5355:{name:'Praxis Special Education: Foundational Knowledge (5355)', scale:'Scaled score from 100 to 200', pass:'Each state sets its own passing score. Check the ETS score requirements page for your state.',
    sections:[{name:'Special Education Foundations', count:120, minutes:120, cats:[
      ['Human Development and Individual Learning Differences', 32, ['Human Development and Individual Learning Differences']],
      ['Effective Planning and Instruction and Productive Learning Environments', 38, ['Planning, Instruction and Learning Environments']],
      ['Assessment', 27, ['Assessment']],
      ['Professional Learning, Practice, and Collaboration', 23, ['Professional Learning, Practice and Collaboration']]]}]},
  praxis_plt:{name:'Praxis Principles of Learning and Teaching (5621, 5622, 5623, 5624)', scale:'Scaled score from 100 to 200', pass:'Each state sets its own passing score, and it differs by grade band. Look up yours on the ETS score requirements page.',
    sections:[{name:'Selected response', count:70, minutes:70, cats:[
      ['Students as Learners', 21, ['Students as Learners']],
      ['Instructional Process', 21, ['Instructional Process']],
      ['Assessment', 14, ['Assessment']],
      ['Professional Development, Leadership and Community', 14, ['Professional Development, Leadership and Community']]]}],
    written:{name:'Constructed response: case histories', minutes:50, slots:[['Case history 1', 'case'], ['Case history 2', 'case']], weight:.25,
      note:'Each practice case asks two questions, like the real test, where each answer is scored 0, 1 or 2. On the real test, all 70 selected-response questions and 4 constructed responses share one 2-hour block and you manage your own time; this practice follows the Study Companion advice of about 70 minutes for selected response and about 50 minutes for the two case histories.'},
    official:[['ETS test page: PLT Grades K-6 (5622)', 'https://praxis.ets.org/test/5622.html', 'Official format, content outline and registration. Pages also exist for Early Childhood (5621), Grades 5-9 (5623) and Grades 7-12 (5624). When you register, ETS includes one free interactive practice test.'],
      ['Official PLT K-6 Study Companion (PDF)', 'https://praxis.ets.org/on/demandware.static/-/Library-Sites-ets-praxisLibrary/default/pdfs/5622.pdf', 'Free. The topic list, sample questions and a sample case history with scored responses. The 5623 and 5624 companions follow the same pattern (replace 5622 in the link).'],
      ['ETS score requirements by state', 'https://praxis.ets.org/scores', 'Look up the passing score your state requires for your grade band.']],
    note:'Selected response is about 75% of the score and the four constructed responses about 25%. Format, category counts and shares were checked against the official Grades K-6 (5622) Study Companion on 2026-12-10.'},
  /* 5205: format, counts and CR scoring checked against the official ETS Study Companion PDF on 2026-12-10. */
  praxis5205:{name:'Praxis Teaching Reading: Elementary (5205)', scale:'Scaled score from 100 to 200', pass:'Each state sets its own passing score. Look up yours on the ETS score requirements page.',
    sections:[{name:'Selected response', count:90, minutes:120, cats:[
      ['Phonological and Phonemic Awareness and Emergent Literacy', 14, ['Phonological and Phonemic Awareness and Emergent Literacy']],
      ['Phonics and Decoding', 18, ['Phonics and Decoding']],
      ['Vocabulary and Fluency', 21, ['Vocabulary and Fluency']],
      ['Comprehension of Literary and Informational Text', 21, ['Comprehension of Literary and Informational Text']],
      ['Written Expression', 16, ['Written Expression']]]}],
    written:{name:'Constructed response: assessment and instructional decision making', minutes:30, slots:[['Foundational skills task', 'foundational'], ['Comprehension task', 'comprehension'], ['Writing task', 'writing']], weight:.25,
      note:'Three tasks based on student data. ETS suggests about 10 minutes for each and scores each from 0 to 3; score yourself with the practice guide, which follows the ETS general scoring guide. On the real test, the 90 selected-response questions and 3 constructed responses share one 150-minute session and you manage your own time; this practice gives 120 minutes for selected response and 30 for the written tasks.'},
    note:'Selected response is about 75% of the score and the three constructed responses about 25%. Format, category counts and shares were checked against the official ETS Study Companion on 2026-12-10.'},
  /* Praxis Elementary Education: Multiple Subjects (5001): four separately timed subtests, counts and categories checked
     against the official ETS Study Companion (5001) on 2026-12-12. E.subtests offers each subtest on its own. */
  praxis5001:{name:'Praxis Elementary Education: Multiple Subjects (5001)', subtests:true, scale:'Each subtest (5002, 5003, 5004, 5005) has its own scaled score from 100 to 200', pass:'Each state sets its own passing score for each of the four subtests, and you must pass every subtest your state requires. Look up yours on the ETS score requirements page.',
    sections:[{name:'Reading and Language Arts (5002)', count:80, minutes:90, cats:[
      ['Reading', 38, ['Reading and Language Arts: Reading']],
      ['Writing, Speaking and Listening', 42, ['Reading and Language Arts: Writing, Speaking and Listening']]]},
      {name:'Mathematics (5003)', count:50, minutes:65, cats:[
      ['Numbers and Operations', 20, ['Mathematics: Numbers and Operations']],
      ['Algebraic Thinking', 15, ['Mathematics: Algebraic Thinking']],
      ['Geometry and Measurement, Data, Statistics and Probability', 15, ['Mathematics: Geometry and Measurement, Data, Statistics and Probability']]]},
      {name:'Social Studies (5004)', count:60, minutes:60, cats:[
      ['United States History, Government and Citizenship', 27, ['Social Studies: United States History, Government and Citizenship']],
      ['Geography, Anthropology and Sociology', 18, ['Social Studies: Geography, Anthropology and Sociology']],
      ['World History and Economics', 15, ['Social Studies: World History and Economics']]]},
      {name:'Science (5005)', count:55, minutes:60, cats:[
      ['Earth Science', 18, ['Science: Earth and Space Science']],
      ['Life Science', 19, ['Science: Life Science']],
      ['Physical Science', 18, ['Science: Physical Science']]]}],
    official:[['ETS test page: Praxis Elementary Education: Multiple Subjects (5001)', 'https://praxis.ets.org/test/5001.html', 'Official format, subtests, registration and the free interactive practice test ETS includes when you register.'],
      ['ETS Study Companion for 5001 (PDF)', 'https://praxis.ets.org/on/demandware.static/-/Library-Sites-ets-praxisLibrary/default/pdfs/5001.pdf', 'The official content topics for all four subtests, sample questions and the calculator rules.']],
    note:'The real test is 4 hours 35 minutes in four separately timed subtests, and you can take them on the same day or separately. Mathematics has selected-response and numeric-entry questions, and Mathematics and Science both provide an on-screen scientific calculator; this practice uses selected-response questions only. Some real questions are unscored pretest items. Format, subtest lengths and category counts were checked against the official ETS Study Companion on 2026-12-12.'},
  /* NBPTS Exceptional Needs Component 1: format, standard groups, timing and scoring checked against the NBPTS Component 1
     materials, the Assessment Center Policies and Guidelines and the Scoring Guide on 2026-12-10. */
  nbpts_ens:{name:'National Board Exceptional Needs Specialist: Component 1', scale:'Each part is scored 0.75 to 4.25; selected response and constructed response each count for half of the component', pass:'There is no pass mark for one component. Certification needs a total weighted score of at least 110 across all four components, with minimum averages set by NBPTS. Check the current Scoring Guide on nbpts.org.',
    sections:[{name:'Selected response', count:45, minutes:60, cats:[
      ['Standards I and II: Students; Philosophy, History and Law', 9, ['Knowledge of Students and Knowledge of Philosophy, History, and Law']],
      ['Standards III and IV: Diversity; Family Partnerships', 9, ['Diversity and Family Partnerships']],
      ['Standards VI and VII: Communication; Social Development and Behavior', 14, ['Communication and Social Development and Behavior']],
      ['Standards V and VIII: Assessment; Curriculum and Instruction', 13, ['Assessment and Curriculum and Instruction']]]}],
    written:{name:'Constructed response: Numeracy, Assessment and Collaboration', minutes:90, slots:[['Exercise 1: Numeracy', 'numeracy'], ['Exercise 2: Assessment', 'assessment'], ['Exercise 3: Collaboration', 'collaboration']], weight:.5,
      note:'Three exercises, 30 minutes each. On the real test each exercise has its own 30-minute timer; here you manage 90 minutes across all three. Score yourself from 4 to 1 with the practice guide, a McLearn paraphrase of the NBPTS scoring idea.'},
    official:[['NBPTS: Component 1 and the other components', 'https://www.nbpts.org/certification/components/', 'Official description of Component 1. Candidate resources on nbpts.org include the instructions, sample items and scoring rubrics for Exceptional Needs.'], ['NBPTS: Candidate resources', 'https://www.nbpts.org/certification/candidate-center/first-time-and-returning-candidate-resources/', 'Assessment Center Policies and Guidelines, the Scoring Guide and certificate-specific instructions.']],
    note:'About 45 selected-response items (40 are scored) in 60 minutes, then three 30-minute written exercises. Shares by standard group: I-II about 20%, III-IV about 20%, VI-VII about 30%, V and VIII about 30%. The specialty area you choose sets part of the selected-response content; this practice emphasizes the Gifted area. Checked against official NBPTS documents on 2026-12-10.'},
  /* Core 5713/5723/5733: formats and categories checked against the official ETS Study Companion PDFs on 2026-12-10. */
  praxis5752:{name:'Praxis Core Academic Skills for Educators (Reading 5713, Writing 5723, Mathematics 5733)', scale:'Each test has its own scaled score from 100 to 200', pass:'Each state or program sets its own passing score for each of the three tests. Look up yours on the ETS score requirements page.',
    sections:[{name:'Reading (5713)', count:56, minutes:85, cats:[
      ['Key Ideas and Details', 20, ['Reading: Key Ideas and Details']],
      ['Craft, Structure and Language Skills', 17, ['Reading: Craft, Structure and Language Skills']],
      ['Integration of Knowledge and Ideas', 19, ['Reading: Integration of Knowledge and Ideas']]]},
      {name:'Writing (5723): selected response', count:40, minutes:40, cats:[
      ['Text Types, Purposes and Production', 9, ['Writing: Text Types, Purposes and Production']],
      ['Language and Research Skills for Writing', 31, ['Writing: Language and Research Skills']]]},
      {name:'Mathematics (5733)', count:56, minutes:90, cats:[
      ['Number and Quantity', 20, ['Math: Number and Quantity']],
      ['Data Interpretation, Statistics and Probability', 18, ['Math: Data Interpretation, Statistics and Probability']],
      ['Algebra and Geometry', 18, ['Math: Algebra and Geometry']]]}],
    written:{name:'Writing (5723): essays', minutes:60, slots:[['Argumentative essay', 'argument'], ['Source-based essay', 'source']], weight:.15,
      note:'Two 30-minute essays, each scored 1 to 6 with the guide. On the real Writing test the essays and the 40 selected-response questions together make one score; here the combined result weights the essays at about 15% of the whole three-test exam. Real tests are taken separately or together, and each gets its own score.'},
    official:[['ETS test page: Praxis Core Reading (5713)', 'https://praxis.ets.org/test/5713.html', 'Official format, content outline and registration. When you register for a test, ETS includes one free interactive practice test for it.'],
      ['ETS test page: Praxis Core Writing (5723)', 'https://praxis.ets.org/test/5723.html', 'Includes the essay types and how they are scored.'],
      ['ETS test page: Praxis Core Mathematics (5733)', 'https://praxis.ets.org/test/5733.html', 'Includes the on-screen calculator and the question types.'],
      ['Official Study Companions (PDF): Reading, Writing, Math', 'https://www.ets.org/pdfs/praxis/5713.pdf', 'Free. Sample questions with answers and, for Writing, scored sample essays. For Writing and Math, replace 5713 in the link with 5723 or 5733.'],
      ['ETS score requirements by state', 'https://praxis.ets.org/scores', 'Look up the passing score your state or program requires for each test.']],
    note:'Category counts are approximate. The full-length practice runs Reading, then Writing, then Math, then the two essays, about 4 hours 35 minutes in all; a half-length version is shorter.'},
  for890:{name:'Foundations of Reading (890)', scale:'Scaled score from 100 to 300', pass:'Each state sets its own passing score. Pearson\'s score reports call 240 the Foundations of Reading benchmark and say it does not necessarily decide whether you pass, so check your state\'s requirement on its NES or Pearson testing site.',
    sections:[{name:'Multiple choice', count:100, minutes:180, cats:[
      ['Subarea I: Foundations of Reading Development', 45, ['Foundations of Reading Development']],
      ['Subarea II: Development of Reading Comprehension', 33, ['Development of Reading Comprehension']],
      ['Subarea III: Reading Assessment and Instruction', 22, ['Reading Assessment and Instruction']]]}],
    written:{name:'Open-response assignments', minutes:60, slots:[['Foundational reading skills', 'foundational'], ['Reading comprehension', 'comprehension']], weight:.2,
      note:'Write about 150 to 300 words for each. On the real test you get one 4-hour session for everything and manage your own time; this practice gives 3 hours for multiple choice and 1 hour for the two open responses.'},
    official:[['Official Foundations of Reading (890) practice test (PDF)', 'https://docs.nesinc.com/SA/NT890_FOR_PT.pdf', 'Free, from the test maker: a full-length practice test with multiple-choice questions, two open-response assignments, answer explanations and sample scored responses. Take it under timed conditions near the end of your study.'],
      ['Official test framework and open-response scoring (NES study guide)', 'https://www.il.nesinc.com/Content/StudyGuide/SA_SG_CRI_890.htm', 'How the open responses are scored: the 4-point scale and the four performance characteristics.'],
      ['Pearson Evaluation Systems: find your state\'s testing site', 'https://www.evaluationsystems.pearson.com/', 'Registration, testing policies and your state\'s passing score.']],
    note:'Multiple choice is about 80% of the score and the two open-response assignments about 20%. The 45, 33 and 22 questions per subarea match Pearson\'s official full-length practice test (objectives 0001-0004, 0005-0007 and 0008-0009); a real form can differ by a question or two.'},
  workkeys:{name:'ACT WorkKeys NCRC tests (Applied Math, Graphic Literacy, Workplace Documents)', scale:'Each test reports a level score from 3 to 7 (or below 3) plus a scale score', pass:'There is no pass mark. The lowest of your three level scores sets your NCRC level: 3 Bronze, 4 Silver, 5 Gold, 6 Platinum. Employers and programs set the levels they want.', noPass:true,
    sections:[{name:'Applied Math', count:34, minutes:55, cats:[['Applied Math', 34, ['Applied Math']]]},
      {name:'Graphic Literacy', count:38, minutes:55, cats:[['Graphic Literacy', 38, ['Graphic Literacy']]]},
      {name:'Workplace Documents', count:35, minutes:55, cats:[['Workplace Documents', 35, ['Workplace Documents']]]}],
    /* Trainers for the other WorkKeys tests: practice by category, not part of the timed NCRC exam. */
    extraCats:[['Workplace Observation (trainer)', 0, ['Workplace Observation']], ['Applied Technology (trainer)', 0, ['Applied Technology']]],
    levels:{range:[3, 4, 5, 6, 7], cut:.75, floor:.6, tiers:[['Platinum', 6], ['Gold', 5], ['Silver', 4], ['Bronze', 3]],
      note:'Your certificate level is set by your LOWEST test: Platinum needs level 6 or higher on all three, Gold 5, Silver 4, Bronze 3. Raise your weakest test first.',
      how:'How the estimate works: each practice question is tagged with the WorkKeys level its skills match (McLearn\'s own tagging from ACT\'s published skill descriptions). You reach a level when you get at least 75% of the questions from level 3 up to that level right, and at least 60% of that level\'s own questions. ACT scores the real test differently, so treat this as a rough guide, never a promise of a level or certificate.'},
    official:[['ACT WorkKeys: information for examinees', 'https://www.act.org/content/act/en/products-and-services/act-workkeys/workkeys-info-for-examinees.html', 'Official test lengths, what to bring, accommodations and how to find a test site. Testing is usually arranged through a school, college, workforce center or employer.'],
      ['ACT WorkKeys assessments (all tests)', 'https://www.act.org/content/act/en/products-and-services/act-workkeys/act-workkeys-assessments.html', 'ACT\'s list of current WorkKeys assessments and what each measures.'],
      ['National Career Readiness Certificate (NCRC)', 'https://www.act.org/content/act/en/products-and-services/act-workkeys/act-workkeys-ncrc.html', 'How the Bronze, Silver, Gold and Platinum levels are earned, plus the certificate FAQ and how to verify or share a certificate.'],
      ['ACT WorkKeys NCRC levels graphic (PDF)', 'https://act.org/content/dam/act/unsecured/documents/ACT-WorkKeys-NCRC-Levels-Graphic.pdf', 'One-page summary of the certificate levels.'],
      ['ACT WorkKeys online practice test scoring key (PDF)', 'https://www.act.org/content/dam/act/unsecured/documents/WorkKeys-Online-Practice-Test-Scoring-Key.pdf', 'Goes with ACT\'s free online practice tests. Ask your test site or workforce center how to open them.']],
    note:'Real WorkKeys tests are taken one at a time, 55 minutes each in English (70 minutes for the Spanish versions), online or on paper, with a calculator and the built-in formula sheet allowed on Applied Math. You can take them on different days. On ACT\'s official practice forms, Applied Math and Workplace Documents questions have five answer choices and Graphic Literacy questions four; most questions here have four, and the newest Applied Math set has five. This practice runs all three back to back; take a break between sections if you like.'},
  /* general:true = no single official test exists; the practice exam is McLearn's own format and is labeled so. */
  civil_service:{general:true, name:'Civil service general practice exam (McLearn format)', scale:'Percent correct. Real civil service exams usually report a score out of 100 and rank everyone who passes on an eligible list.', pass:'There is no single passing score. Each agency sets its own (many use 70 out of 100), and higher scores rank higher on the list. Read your exam announcement.', noPass:true,
    sections:[{name:'Civil service skills', count:100, minutes:150, cats:[
      ['Reading and Written Material', 20, ['Reading and Written Material']],
      ['English Usage', 20, ['English Usage']],
      ['Arithmetic and Record Keeping', 15, ['Arithmetic and Record Keeping']],
      ['Clerical Speed and Accuracy', 20, ['Clerical Speed and Accuracy']],
      ['Reasoning', 15, ['Reasoning']],
      ['Judgment and Public Service', 10, ['Judgment and Public Service']]]}],
    extraCats:[['Government Hiring and Certifications (practice)', 0, ['Government Hiring and Certifications']]],
    official:[['USAJOBS', 'https://www.usajobs.gov/', 'Every federal civilian job announcement, with who may apply, the qualifications and how applicants are assessed (often OPM\'s USA Hire).'],
      ['U.S. Postal Service careers', 'https://about.usps.com/careers/', 'Apply for Postal Service jobs; many entry-level jobs then send a Virtual Entry Assessment link (474, 475, 476 or 477).'],
      ['USA.gov: state and local government websites', 'https://www.usa.gov/states', 'Find your state, county and city governments. Their human resources or civil service pages post local exam announcements.']],
    note:'No single civil service exam exists. Federal agencies, the Postal Service, every state and many counties and cities write or buy their own tests with their own subjects, length, time limits and passing points. This practice exam is a McLearn general format built from the subjects announcements commonly name: 100 questions in 150 minutes. It is not any agency\'s test, and your score here is not an official score. See Government jobs in my state (#govjobs) for your own state\'s official site.'},
  tech_plus:{name:'CompTIA Tech+ (FC0-U71) style practice exam', scale:'CompTIA reports Tech+ on a scale of 100 to 900', pass:'CompTIA lists a passing score of 650 on the 100 to 900 scale. McLearn shows a percent correct only, which is an estimate and not a CompTIA score.',
    sections:[{name:'Tech+ practice exam', count:70, minutes:60, cats:[
      ['IT Concepts and Terminology', 9, ['IT Concepts and Terminology']],
      ['Infrastructure', 17, ['Infrastructure']],
      ['Applications and Software', 13, ['Applications and Software']],
      ['Software Development Concepts', 9, ['Software Development Concepts']],
      ['Data and Database Fundamentals', 9, ['Data and Database Fundamentals']],
      ['Security', 13, ['Security']]]}],
    official:[['CompTIA Tech+ certification', 'https://www.comptia.org/en-us/certifications/tech/', 'The official exam objectives, current exam code, price and how to schedule with Pearson VUE. Check here before you book: details change.']],
    note:'Built on the CompTIA Tech+ FC0-U71 exam objectives as described publicly: up to 70 questions in 60 minutes, with six domains weighted about 13%, 24%, 18%, 13%, 13% and 19%. The real exam can include performance-based tasks that this practice can\'t copy. McLearn is independent and is not affiliated with or endorsed by CompTIA.'},
  cna:{name:'Nurse aide (CNA) written exam, NNAAP-style', scale:'Most states report pass or fail for the written (or oral) exam and the skills evaluation separately', pass:'Each state and its testing company set the passing standard, and you must pass both the knowledge exam and the skills evaluation to be listed on the nurse aide registry. Check your state\'s candidate handbook.',
    sections:[{name:'Written exam', count:70, minutes:120, cats:[
      ['Physical Care: Activities of Daily Living', 15, ['Activities of Daily Living']],
      ['Physical Care: Basic Nursing Skills', 25, ['Basic Nursing Skills']],
      ['Physical Care: Self-Care and Independence', 5, ['Self-Care and Independence']],
      ['Psychosocial Care Skills', 7, ['Psychosocial Care Skills']],
      ['Role of the Nurse Aide: Communication', 5, ['Communication']],
      ['Role of the Nurse Aide: Client Rights', 6, ['Client Rights']],
      ['Role of the Nurse Aide: Legal and Ethical Behavior', 3, ['Legal and Ethical Behavior']],
      ['Role of the Nurse Aide: Member of the Health Care Team', 4, ['Member of the Health Care Team']]]}],
    official:[['Credentia: NNAAP nurse aide exam and state candidate handbooks', 'https://credentia.com/test-takers/nnaap', 'The National Nurse Aide Assessment Program (NNAAP) written exam content outline, the skills list and each state\'s candidate handbook. Many states use NNAAP; others use Prometric, Pearson VUE, Headmaster or their own test, so start from your state\'s nurse aide registry.'],
      ['42 CFR 483.154: Nurse aide competency evaluation', 'https://www.law.cornell.edu/cfr/text/42/483.154', 'The federal rule every state follows: a written or oral exam plus a skills demonstration, given by the state or an approved testing company.'],
      ['42 CFR 483.152: Nurse aide training programs', 'https://www.law.cornell.edu/cfr/text/42/483.152', 'The federal minimum for approved training: at least 75 hours, including at least 16 hours of supervised practical training. Many states require more.']],
    note:'Built on the 2024 NNAAP written exam content outline: 70 multiple-choice questions in 2 hours, with Physical Care about 64%, Psychosocial Care about 10% and the Role of the Nurse Aide about 26%. On the real NNAAP exam 10 of the 70 questions are unscored pretest items you can\'t pick out, so treat every question as counting, as this practice does. Other states\' exams differ in length and time. The skills evaluation is hands-on and can\'t be practiced here: see the lesson "The skills test, step by step" and practice with your instructor.'},
  act:{name:'ACT (enhanced format)', scale:'Composite score from 1 to 36 (the average of English, Math and Reading)', pass:'There is no pass mark. Colleges publish the score ranges they look for.', noPass:true,
    sections:[{name:'English', count:50, minutes:35, match:['English'], rcs:[['English: Production of Writing', 20], ['English: Knowledge of Language', 10], ['English: Conventions of Standard English', 20]]},
      {name:'Math', count:45, minutes:50, match:['Math'], rcs:[['Math: Number and Quantity', 5], ['Math: Algebra', 9], ['Math: Functions', 8], ['Math: Geometry', 8], ['Math: Statistics and Probability', 6], ['Math: Integrating Essential Skills', 9]]},
      {name:'Reading', count:36, minutes:40, match:['Reading'], rcs:[['Reading: Key Ideas and Details', 17], ['Reading: Craft and Structure', 11], ['Reading: Integration of Knowledge and Ideas', 8]]},
      {name:'Science (optional)', count:40, minutes:40, match:['Science'], optional:true, rcs:[['Science: Interpretation of Data', 18], ['Science: Scientific Investigation', 10], ['Science: Evaluation of Scientific Arguments and Models with Evidence', 12]]}],
    official:[['Preparing for the ACT Test 2026-2027 (PDF)', 'https://www.act.org/content/dam/act/secured/documents/Preparing-for-the-ACT.pdf', 'Free, from ACT: a full-length retired practice test (English, math, reading, optional science and writing) with answer keys, reporting-category tags and scale-score tables. Take it timed near the end of your study.'],
      ['ACT online practice test (screen-reader accessible)', 'https://practice.actdigitalservices.org/', 'ACT\'s free online practice in the format used for online testing.']],
    note:'Same counts and times as the real ACT: English 50 in 35 minutes, Math 45 in 50, Reading 36 in 40, and optional Science 40 in 40. On the real test some questions in each section are unscored field-test items (ACT scores 40 English, 41 Math, 27 Reading and 34 Science); you cannot tell which, so treat every question as counting, as this practice does. Each section is drawn in ACT\'s published reporting-category shares: English and Reading come mostly as whole passages, topped up with single questions where a category runs short. The composite averages English, Math and Reading; Science and the optional 40-minute Writing essay are reported separately.'},
  sat:{name:'Digital SAT', scale:'Total score from 400 to 1600 (two section scores from 200 to 800)', pass:'There is no pass mark. Colleges publish the score ranges they look for.', noPass:true,
    sections:[{name:'Reading and Writing, module 1', count:27, minutes:32, match:['Reading and Writing'], rcs:RW_RCS, order:RW_ORDER}, {name:'Reading and Writing, module 2', count:27, minutes:32, match:['Reading and Writing'], rcs:RW_RCS, order:RW_ORDER},
      {name:'Math, module 1', count:22, minutes:35, match:['Math'], rcs:MATH_RCS}, {name:'Math, module 2', count:22, minutes:35, match:['Math'], rcs:MATH_RCS}],
    adaptive:true, official:[['Assessment Framework for the Digital SAT Suite (PDF, version 4, September 2026)', 'https://satsuite.collegeboard.org/media/pdf/assessment-framework-for-digital-sat-suite.pdf', 'College Board\'s full test specifications: module lengths and times, content domains and their shares, skills tested and sample questions.'],
      ['Bluebook full-length practice tests', 'https://satsuite.collegeboard.org/practice/practice-tests', 'Free official adaptive practice tests in the Bluebook app, scored on the real 400 to 1600 scale.']],
    note:'Same shape as the real SAT (College Board Assessment Framework, version 4): Reading and Writing is two 32-minute modules of 27 questions and Math two 35-minute modules of 22 questions, with a 10-minute break between sections. On the real test 2 questions in each module are unscored pretest items, so 50 Reading and Writing and 40 Math questions count. Questions follow College Board\'s domain shares, and Reading and Writing questions come in College Board\'s order: Craft and Structure, Information and Ideas, Standard English Conventions, then Expression of Ideas. About a quarter of Math questions ask you to type your own answer, as on the real test. The second module of each section adapts: do well on module 1 and module 2 is harder; otherwise it is easier. Difficulty levels here are McLearn estimates, not College Board ratings, and this practice exam reports a percent correct, not a 400 to 1600 score.'}
};
const TARGET = 70, CLOSE = 60, CAT_MIN = 10, READY_MIN = 40;
const examQ = E => E.sections.filter(s => !s.optional).reduce((n, s) => n + s.count, 0);
const examMin = E => E.sections.filter(s => !s.optional).reduce((n, s) => n + s.minutes, 0) + (E.written ? E.written.minutes : 0);
const lc = s => String(s || '').toLowerCase();
const inCat = (q, names) => names.some(n => lc(q.category) === lc(n));
const inMatch = (q, names) => !names || names.some(n => lc(q.category).includes(lc(n)));

/* Build a timed exam from the bank, in the real proportions. Returns null when the bank is too small. */
/* only: index of one section to run alone (E.subtests: real tests whose subtests are taken and scored separately). */
function buildExam(c, half, only){
  const E = EXAMS[c.id], f = half ? .5 : 1, used = new Set(), list = [], secs = [];
  /* Passage sets come whole, like the real test: fit as many complete sets as the section holds, then fill with single questions. */
  const take = (pred, k, label) => { const idx = c.questions.map((q, i) => i).filter(i => !used.has(i) && pred(c.questions[i])), sets = {}, one = [], out = [];
    idx.forEach(i => { const p = c.questions[i].p; if (p) (sets[p] = sets[p] || []).push(i); else one.push(i); });
    for (const s of shuffle(Object.values(sets))) if (out.length + s.length <= k) out.push(...s.sort((a, b) => c.questions[a].pn - c.questions[b].pn));
    for (const i of shuffle(one)) if (out.length < k) out.push(i);
    /* Still short (every item belongs to a set, e.g. WorkKeys Graphic Literacy): finish with the first questions of an unused set, in order. */
    for (const st of shuffle(Object.values(sets))) { if (out.length >= k) break; if (st.some(i => out.includes(i))) continue; out.push(...st.sort((a, b) => c.questions[a].pn - c.questions[b].pn).slice(0, k - out.length)); }
    return out.map(i => { used.add(i); return {c:c.id, qi:i, cat:label || c.questions[i].category || ''}; }); };
  /* Passage-based sections with official reporting-category targets (ACT English, Reading, Science): try many mixes
     of whole passage sets, top up with single questions where a category is short, and keep the mix closest to
     the official shares (a small cost per single question keeps the section mostly passages, like the real test). */
  const takeBalanced = (s, want) => {
    const tot = s.rcs.reduce((a, x) => a + x[1], 0), goal = {}, lab = s.name.replace(/, module \d/, ''), sets = {}, one = {};
    s.rcs.forEach(([rc, k]) => goal[rc] = k * want / tot);
    c.questions.forEach((q, i) => { if (used.has(i) || !inMatch(q, s.match)) return; if (q.p) (sets[q.p] = sets[q.p] || []).push(i); else if (q.rc in goal) (one[q.rc] = one[q.rc] || []).push(i); });
    const all = Object.values(sets); let best = null;
    for (let t = 0; t < 120; t++) {
      const pick = []; let n = 0;
      for (const st of shuffle(all.slice())) if (n + st.length <= want) { pick.push(st); n += st.length; }
      for (let k = pick.length; k >= 0; k--) {
        const chosen = pick.slice(0, k), cur = {}, fill = {}; let m = 0;
        chosen.forEach(st => st.forEach(i => { const r = c.questions[i].rc; cur[r] = (cur[r] || 0) + 1; m++; }));
        let left = want - m;
        while (left > 0) { let br = null, bd = -Infinity; for (const r in goal) { if ((one[r] || []).length - (fill[r] || 0) <= 0) continue; const d = goal[r] - (cur[r] || 0); if (d > bd) { bd = d; br = r; } } if (!br) break; fill[br] = (fill[br] || 0) + 1; cur[br] = (cur[br] || 0) + 1; left--; }
        if (left > 0) continue;
        const err = Object.keys(goal).reduce((a, r) => a + Math.abs((cur[r] || 0) - goal[r]), 0) + 0.15 * (want - m);
        if (!best || err < best.err) best = {err, chosen, fill};
      }
    }
    if (!best) return [];
    const out = [];
    best.chosen.forEach(st => out.push(...st.slice().sort((a, b) => c.questions[a].pn - c.questions[b].pn)));
    Object.entries(best.fill).forEach(([r, k]) => out.push(...shuffle(one[r].slice()).slice(0, k)));
    return out.map(i => { used.add(i); return {c:c.id, qi:i, cat:lab}; });
  };
  for (const s of (only !== undefined && only !== null && E.sections[only] ? [E.sections[only]] : E.sections)) {
    if (s.optional && half) continue;
    const want = Math.round(s.count * f), from = list.length;
    let got;
    if (s.rcs && c.questions.some((q, i) => q.p && !used.has(i) && inMatch(q, s.match))) got = takeBalanced(s, want);
    else if (s.rcs) { const tot = s.rcs.reduce((a, x) => a + x[1], 0), lab = s.name.replace(/, module \d/, ''); got = s.rcs.flatMap(([rc, k]) => take(q => q.rc === rc && inMatch(q, s.match), Math.max(1, Math.round(k * want / tot)), lab));
      if (got.length < want) got.push(...take(q => inMatch(q, s.match), want - got.length, lab)); got = shuffle(got).slice(0, want); if (s.order) got = rcOrder(got, s.order, c); }
    else if (s.cats) { const tot = s.cats.reduce((a, x) => a + x[1], 0); got = s.cats.flatMap(([label, k, names]) => take(q => inCat(q, names), Math.max(1, Math.round(k * want / tot)), label)); got = keepSets(shuffle(got).slice(0, want), c); }
    else got = take(q => inMatch(q, s.match), want, s.name.replace(/, module \d/, ''));
    if (got.length < want) return null;
    list.push(...got);
    secs.push({name:s.name, from, to:list.length, minutes:Math.max(1, Math.round(s.minutes * f))});
  }
  /* Written responses (open response, constructed response, essays) come last, one task per slot, drawn from c.written. */
  const W = E.written, wr = [];
  if (W && (c.written || []).length && (only === undefined || only === null)) {
    const slots = half ? W.slots.slice(0, Math.ceil(W.slots.length / 2)) : W.slots;
    for (const [, kind] of slots) { const pool = shuffle(c.written.map((t, i) => i).filter(i => c.written[i].kind === kind && !wr.includes(i))); if (!pool.length) return null; wr.push(pool[0]); }
    secs.push({name:W.name, from:list.length, to:list.length, minutes:Math.max(1, Math.round(W.minutes * (half ? slots.length / W.slots.length : 1))), wr:true});
  }
  return {list:list.map(x => ({...x, order:choiceOrder(c.questions[x.qi])})), secs, wr};
}
/* SAT Reading and Writing: questions appear grouped by content domain in College Board's order (s.order). */
const rcOrder = (got, order, c) => got.map((x, n) => [x, n]).sort((a, b) => (order.indexOf(c.questions[a[0].qi].rc) - order.indexOf(c.questions[b[0].qi].rc)) || a[1] - b[1]).map(a => a[0]);
const examAvailable = c => !!(EXAMS[c.id] && (c.full || !FULL[c.id]) && buildExam(c, false));

function startExam(c, half, only){
  const b = buildExam(c, half, only); if (!b) return null;
  const xt = typeof extTime === 'function' ? extTime() : 1; if (xt !== 1) b.secs.forEach(s => s.minutes = Math.round(s.minutes * xt));
  P = {key:c.slug, exam:{half, only:(only === undefined || only === null) ? null : only, secs:b.secs, sec:0, secStart:Date.now(), started:Date.now(), used:0, timeUp:false}, list:b.list, answers:b.list.map(() => null), flags:[], i:0, done:false, wr:b.wr, wrText:b.wr.map(() => '')};
  S.examLive = P; save(); return P;
}
const secLeft = () => { const x = P.exam, s = x.secs[x.sec]; return Math.max(0, Math.round(s.minutes * 60 - (Date.now() - x.secStart) / 1000)); };
const clock = t => `${Math.floor(t / 3600) ? Math.floor(t / 3600) + ':' : ''}${String(Math.floor(t / 60) % 60).padStart(Math.floor(t / 3600) ? 2 : 1, '0')}:${String(t % 60).padStart(2, '0')}`;

/* Adaptive exams (E.adaptive, questions tagged d: 1 easier, 2 medium, 3 harder): when a "module 2" section starts,
   its questions are chosen from the harder or easier mix, depending on the score on the module before it. */
const ADAPT_CUT = 0.6;
function adaptModule(){
  const c = bySlug(P.key), E = EXAMS[c.id], x = P.exam, s = x.secs[x.sec], prev = x.secs[x.sec - 1];
  if (!E.adaptive || !/module 2/.test(s.name) || !prev) return;
  let right = 0; for (let n = prev.from; n < prev.to; n++) if (P.answers[n] === c.questions[P.list[n].qi].answer) right++;
  const hard = right / (prev.to - prev.from) >= ADAPT_CUT, sec = E.sections.find(z => z.name === s.name), want = s.to - s.from;
  const used = new Set(P.list.filter((_, n) => n < s.from || n >= s.to).map(it => it.qi));
  const pool = (lv, rc) => shuffle(c.questions.map((q, i) => i).filter(i => !used.has(i) && inMatch(c.questions[i], sec.match) && (!rc || c.questions[i].rc === rc) && (c.questions[i].d || 2) === lv));
  const mix = hard ? [[3, .6], [2, .4]] : [[1, .5], [2, .5]], got = [];
  /* Fill each official content domain in proportion (sec.rcs), harder or easier mix as routed, then top up. */
  const part = (rc, k) => { const g = []; mix.forEach(([lv, f]) => pool(lv, rc).slice(0, Math.round(k * f)).forEach(i => { if (g.length < k) { g.push(i); used.add(i); } }));
    for (const lv of hard ? [2, 3, 1] : [2, 1, 3]) for (const i of pool(lv, rc)) if (g.length < k) { g.push(i); used.add(i); } got.push(...g); };
  if (sec.rcs) { const tot = sec.rcs.reduce((a, x) => a + x[1], 0); sec.rcs.forEach(([rc, k]) => part(rc, Math.round(k * want / tot))); }
  if (got.length < want) part(null, want - got.length);
  if (got.length < want) return;
  let ord = shuffle(got.slice(0, want));
  if (sec.order) ord = ord.slice().sort((a, b) => (sec.order.indexOf(c.questions[a].rc) - sec.order.indexOf(c.questions[b].rc)));
  ord.forEach((i, k) => { const n = s.from + k; P.list[n] = {c:c.id, qi:i, cat:P.list[n].cat, order:choiceOrder(c.questions[i])}; P.answers[n] = null; });
  P.flags = P.flags.filter(n => n < s.from || n >= s.to);
  x.route = x.route || {}; x.route[s.name.replace(/, module 2/, '')] = {hard, right, of:prev.to - prev.from};
}
function endSection(auto){
  const x = P.exam; P.review = false; x.used += Math.min(x.secs[x.sec].minutes * 60, Math.round((Date.now() - x.secStart) / 1000)); if (auto) x.timeUp = true;
  if (x.sec + 1 < x.secs.length) { x.sec++; adaptModule(); x.secStart = Date.now(); P.i = x.secs[x.sec].from; S.examLive = P; save(); if (auto) toast('Time is up for that section. The next section has started.'); render(); return; }
  finishExam(auto);
}
function finishExam(auto){
  const c = bySlug(P.key), cats = {}, rcs = {};
  let score = 0; P.missed = [];
  P.list.forEach((it, n) => { const q = c.questions[it.qi], ok = P.answers[n] === q.answer; if (ok) score++; else P.missed.push({c:it.c, qi:it.qi, n});
    S.qLast[it.c + ':' + it.qi] = ok ? 1 : 0; const k = it.cat || 'General'; cats[k] = cats[k] || [0, 0]; cats[k][1]++; if (ok) cats[k][0]++;
    if (q.rc) { rcs[q.rc] = rcs[q.rc] || [0, 0]; rcs[q.rc][1]++; if (ok) rcs[q.rc][0]++; } });
  S.questionAttempts += P.list.length; S.correctAnswers += score;
  const rec = {course:c.id, date:new Date().toISOString(), half:P.exam.half, score, total:P.list.length, cats, used:P.exam.used, allowed:P.exam.secs.reduce((n, s) => n + s.minutes * 60, 0), timeUp:P.exam.timeUp, unanswered:P.answers.filter(a => a === null).length, route:P.exam.route || null, rcs:Object.keys(rcs).length ? rcs : null};
  if (P.exam.only !== null && P.exam.only !== undefined && EXAMS[c.id] && EXAMS[c.id].sections[P.exam.only]) rec.sub = EXAMS[c.id].sections[P.exam.only].name;
  if ((P.wr || []).length) { rec.wr = P.wr.map((t, k) => ({t, title:c.written[t].title, words:wordCount(P.wrText[k]), score:null, points:c.written[t].points}));
    /* Keep each timed response in the portfolio so the learner can revise it later. */
    P.wr.forEach((t, k) => { const text = (P.wrText[k] || '').trim(); if (text) S.projects.unshift({id:uid(), course:c.id, title:'Timed written response: ' + c.written[t].title, text, date:rec.date}); }); }
  /* Level-scored tests (WorkKeys): tally right answers by test and by the item's level (q.d, 3 to 7). */
  const EX = EXAMS[c.id]; if (EX && EX.levels) { rec.levels = {}; P.list.forEach((it, n) => { const q = c.questions[it.qi]; if (!q.d) return; const k = it.cat || 'General', t = rec.levels[k] = rec.levels[k] || {}; t[q.d] = t[q.d] || [0, 0]; t[q.d][1]++; if (P.answers[n] === q.answer) t[q.d][0]++; }); }
  S.examHistory.unshift(rec); S.examHistory = S.examHistory.slice(0, 100);
  S.practiceHistory.unshift({course:c.id, date:rec.date, score, total:rec.total}); S.practiceHistory = S.practiceHistory.slice(0, 200);
  S.examLive = null; P.done = true; P.score = score; P.result = rec; startCourse(c);
  log(`${P.exam.only !== null && P.exam.only !== undefined ? 'One-subtest' : P.exam.half ? 'Half-length' : 'Full-length'} timed exam: ${c.title}, ${score}/${rec.total}`);
  save(); if (auto) toast('Time is up. Your exam was submitted.'); render();
}
setInterval(() => {
  if (!P || !P.exam || P.done) return;
  const t = secLeft(), el = document.getElementById('timer');
  if (el) { el.textContent = clock(t); el.classList.toggle('low', t <= 300); }
  if (t <= 0) endSection(true);
}, 1000);

V.exam = () => {
  if (P.exam.secs[P.exam.sec].wr) return writtenExamView();
  if (P.review) return examReviewView();
  const c = bySlug(P.key), E = EXAMS[c.id], x = P.exam, s = x.secs[x.sec], it = P.list[P.i], q = c.questions[it.qi], pick = P.answers[P.i];
  const inSec = [...Array(s.to - s.from)].map((_, k) => s.from + k), left = inSec.filter(n => P.answers[n] === null).length, last = x.sec + 1 === x.secs.length;
  return `<div class="band qbox exam"><div class="row" style="justify-content:space-between;align-items:center">
    <div><span class="tag warn">Timed ${x.only !== null && x.only !== undefined ? 'one-subtest' : x.half ? 'half-length' : 'full-length'} practice exam</span><div class="muted small" style="margin-top:6px">${esc(E.name)}${x.secs.length > 1 ? ' · Section ' + (x.sec + 1) + ' of ' + x.secs.length + ': ' + esc(s.name) : ''}</div></div>
    <div class="timer" aria-live="off"><span class="sr">Time left in this section</span><b id="timer">${clock(secLeft())}</b></div></div>
    <div class="row" style="justify-content:space-between;margin-top:10px"><span class="muted small">Question ${P.i - s.from + 1} of ${s.to - s.from}</span><span class="muted small">${left} unanswered in this section</span></div>
    ${meter(pct(P.i - s.from, s.to - s.from))}
    ${psg(c, q)}<h1 class="qtext" tabindex="-1">${esc(q.q)}</h1>
    ${q.spr ? sprBox('exam', (P.typed || {})[P.i], false) + (pick !== null ? '<p class="small" role="status">Answer saved. You can change it until you finish this section.</p>' : '') : `<div class="opts" role="radiogroup" aria-label="Answer choices">${it.order.map((k, n) => `<button class="opt ${pick === k ? 'sel' : ''}" role="radio" aria-checked="${pick === k}" data-act="examPick" data-k="${k}"><span class="k">${'ABCDE'[n]}</span><span>${esc(q.choices[k])}</span></button>`).join('')}</div>`}
    <div class="qbar noprint" role="group" aria-label="${tx('Move between questions', 'Moverse entre preguntas')}"><button class="btn quiet" data-act="examMove" data-d="-1" data-qb="prev" ${P.i === s.from ? 'disabled' : ''}>${tx('Previous', 'Anterior')}</button>
      <button class="btn ghost qflag" data-act="examFlag" aria-pressed="${P.flags.includes(P.i)}">${P.flags.includes(P.i) ? '⚑ ' + tx('Marked for review', 'Marcada para revisar') : tx('Mark for review', 'Marcar para revisar')}</button>
      ${P.i + 1 < s.to ? `<button class="btn" data-act="examMove" data-d="1" data-qb="next">${tx('Next', 'Siguiente')}</button>` : ''}
      <button class="btn ${P.i + 1 < s.to ? 'ghost' : ''}" data-act="examReview" ${P.i + 1 < s.to ? '' : 'data-qb="next"'}>${last ? tx('Review and submit', 'Revisar y entregar') : tx('Review this section', 'Revisar esta sección')}</button></div>
    ${examMap(s)}
    <p class="tiny muted" style="margin-top:12px">Like the real test: no feedback until you submit, and the clock keeps running if you leave this page. Unanswered questions count as wrong, and there is no penalty for guessing. This is independent practice, not an official ${esc(c.publisher || '')} test or score.</p></div>`;
};
/* The section's question navigator: any question in the current section or module, never an earlier one. */
const examMap = s => qbMapHTML({n:s.to - s.from, cur:P.review ? -1 : P.i - s.from, act:'examGo', f:'', st:k => P.answers[s.from + k] !== null ? 'done' : '', flag:k => P.flags.includes(s.from + k), reach:() => true, legend:['done', 'open', 'flag']}).replace(/data-i="(\d+)"/g, (m, k) => `data-i="${s.from + +k}"`);
/* Review screen before a section ends, like the real tests: what is answered, unanswered and marked. */
function examReviewView(){
  const c = bySlug(P.key), E = EXAMS[c.id], x = P.exam, s = x.secs[x.sec], last = x.sec + 1 === x.secs.length, idx = [...Array(s.to - s.from)].map((_, k) => s.from + k);
  const open = idx.filter(n => P.answers[n] === null), fl = idx.filter(n => P.flags.includes(n)), ans = idx.length - open.length;
  const jump = (list, lab) => list.length ? `<p class="small" style="margin:8px 0 4px"><b>${lab}:</b></p><div class="row qjump">${list.map(n => `<button class="btn sm quiet" data-act="examGo" data-i="${n}">${tx('Question', 'Pregunta')} ${n - s.from + 1}</button>`).join('')}</div>` : '';
  const first = open[0] !== undefined ? open[0] : fl[0] !== undefined ? fl[0] : P.i;
  return `<div class="band qbox exam"><div class="row" style="justify-content:space-between;align-items:center">
    <div><span class="tag warn">${tx('Review screen', 'Pantalla de revisión')}</span><div class="muted small" style="margin-top:6px">${esc(E.name)}${x.secs.length > 1 ? ' · ' + tx('Section', 'Sección') + ' ' + (x.sec + 1) + ' ' + tx('of', 'de') + ' ' + x.secs.length + ': ' + esc(s.name) : ''}</div></div>
    <div class="timer" aria-live="off"><span class="sr">${tx('Time left in this section', 'Tiempo restante en esta sección')}</span><b id="timer">${clock(secLeft())}</b></div></div>
    <h1 tabindex="-1" style="margin-top:12px">${last ? tx('Review your answers before you submit', 'Revisa tus respuestas antes de entregar') : tx('Review this section before you move on', 'Revisa esta sección antes de seguir')}</h1>
    <p class="muted">${tx('The clock is still running. Select any number to go back to that question and check or change your answer.', 'El reloj sigue corriendo. Elige cualquier número para volver a esa pregunta y revisar o cambiar tu respuesta.')}${last ? '' : ' ' + tx('Once you finish this section, you cannot come back to it, just as on the real test.', 'Cuando termines esta sección no podrás volver a ella, igual que en el examen real.')}</p>
    ${qbCounts([[ans, tx('Answered', 'Respondidas'), 'done'], [open.length, tx('Not answered', 'Sin responder'), 'open'], [fl.length, tx('Marked for review', 'Marcadas'), 'flag']])}
    ${open.length ? `<p class="small" role="status">${tx('Unanswered questions count as wrong, and there is no penalty for guessing, so answer every question.', 'Las preguntas sin responder cuentan como incorrectas y no hay penalización por adivinar, así que responde todas.')}</p>` : ''}
    <div class="row" style="margin-top:12px">${open.length ? `<button class="btn quiet" data-act="examGo" data-i="${open[0]}">${tx('Go to the first unanswered question', 'Ir a la primera pregunta sin responder')} (${open[0] - s.from + 1})</button>` : ''}<button class="btn quiet" data-act="examGo" data-i="${first}">${tx('Return to the questions', 'Volver a las preguntas')}</button><button class="btn" data-act="examEnd">${last ? tx('Submit exam', 'Entregar examen') : tx('Finish this section', 'Terminar esta sección')}</button></div>
    ${jump(fl, tx('Marked for review', 'Marcadas para revisar'))}
    ${examMap(s)}</div>`;
}
V.examResult = () => {
  const c = bySlug(P.key), r = P.result, p = pct(r.score, r.total), E = EXAMS[c.id], band = p >= TARGET ? 'good' : p >= CLOSE ? 'mid' : 'low';
  return `<p class="small"><a href="#course-${c.slug}">${esc(c.title)}</a></p><div class="band qbox"><h1 tabindex="-1">Practice exam submitted</h1><p class="muted">${esc(E.name)} · ${r.half ? 'half-length' : 'full-length'} · ${r.total} questions</p>
    <div class="score">${r.score}/${r.total}</div><p><b>${p}% correct.</b> ${E.noPass ? '' : band === 'good' ? `That is at or above the ${TARGET}% target this program uses for "on track".` : band === 'mid' ? `That is close. The program target is ${TARGET}%.` : `That is below the ${CLOSE}% "close" line. Use the category results to plan your next week.`}</p>
    ${r.route ? `<p class="small">${Object.entries(r.route).map(([k, v]) => `${esc(k)}: you answered ${v.right} of ${v.of} right in module 1, so module 2 was the <b>${v.hard ? 'harder' : 'easier'}</b> version.`).join(' ')}${Object.values(r.route).some(v => !v.hard) ? ` On the real SAT, the highest scores need the harder second module, which you reach by getting about ${Math.round(ADAPT_CUT * 100)}% or more right in module 1 here.` : ''}</p>` : ''}
    <p class="small">Time used: ${fmtMin(r.used / 60)} of ${fmtMin(r.allowed / 60)}${r.timeUp ? ' (time ran out)' : ''}. ${r.unanswered ? r.unanswered + ' left unanswered.' : 'Every question answered.'}</p>
    <table class="stack"><thead><tr><th>Category</th><th class="num">Right</th><th class="num">Score</th></tr></thead><tbody>${Object.entries(r.cats).map(([k, [a, b]]) => `<tr><td>${esc(k)}</td><td class="num" data-l="Right">${a}/${b}</td><td class="num" data-l="Score">${pct(a, b)}%</td></tr>`).join('')}</tbody></table>
    ${r.rcs ? `<h2 class="h3" style="margin-top:18px">By official reporting category</h2><p class="tiny muted">Each question is tagged with the ${esc(c.publisher || 'test maker')} reporting category it practices (McLearn's best fit). Use the weakest rows to plan practice.</p><table class="stack"><thead><tr><th>Reporting category</th><th class="num">Right</th><th class="num">Score</th></tr></thead><tbody>${Object.entries(r.rcs).sort().map(([k, [a, b]]) => `<tr><td>${esc(k)}</td><td class="num" data-l="Right">${a}/${b}</td><td class="num" data-l="Score">${pct(a, b)}%</td></tr>`).join('')}</tbody></table>` : ''}
    ${r.levels && E.levels ? levelView(r, E) : ''}
    <p class="tiny muted">Practice estimate only. Real exams convert raw points to a scaled score that differs by test form and state. This is not an official score.</p>
    <div class="row">${P.missed.length ? `<button class="btn" data-act="retrySet">Practice the ${P.missed.length} you missed</button>` : ''}<a class="btn quiet" href="#course-${c.slug}">See my readiness</a></div></div>
    ${r.wr ? writtenResultView(c, r) : ''}
    ${P.missed.length ? `<section class="sec qbox"><h2>Review every miss</h2><p class="muted small">For each one, write down why you missed it: you didn't know the content, misread the question, picked a good answer that wasn't the first step, or missed a legal trigger.</p>${P.missed.map(m => { const q = c.questions[m.qi], a = P.answers[m.n]; return `<details><summary>${esc(q.q)}</summary><p style="margin-top:10px"><b>Your answer:</b> ${esc(sprShown(q, a, (P.typed || {})[m.n]))}</p><p><b>Correct answer:</b> ${esc(q.choices[q.answer])}</p><p>${esc(q.explanation)}</p>${solveHTML(q, typeof a === 'number' ? a : null, {c})}</details>`; }).join('')}</section>` : ''}`;
};

/* Readiness: the learner's most recent answer to each bank question, weighted to the real test's categories. */
function readiness(c){
  const E = EXAMS[c.id]; if (!E) return null;
  const qs = c.questions.map((q, i) => ({q, r:S.qLast[c.id + ':' + i]}));
  /* Every scored section's categories count (multi-test exams like Core and WorkKeys), not just the first section's. */
  const sec = E.sections.some(s => s.cats) ? {cats:E.sections.filter(s => s.cats && !s.optional).flatMap(s => s.cats)} : null;
  const groups = sec ? sec.cats.map(([label, w, names]) => ({label, w, rows:qs.filter(x => inCat(x.q, names))}))
    : E.sections.filter(s => !s.optional && !/module 2/.test(s.name)).map(s => ({label:s.name.replace(/, module \d/, ''), w:s.count, rows:qs.filter(x => inMatch(x.q, s.match))}));
  groups.forEach(g => { const a = g.rows.filter(x => x.r !== undefined); g.answered = a.length; g.right = a.filter(x => x.r === 1).length; g.acc = a.length ? pct(g.right, a.length) : null; });
  const counted = groups.filter(g => g.answered >= CAT_MIN), wsum = counted.reduce((n, g) => n + g.w, 0);
  const est = wsum ? Math.round(counted.reduce((n, g) => n + g.w * g.right / g.answered, 0) / wsum * 100) : null;
  const exams = S.examHistory.filter(h => h.course === c.id), full = exams.filter(h => !h.half && !h.sub);
  /* Honest range: no estimate until there is enough evidence (READY_MIN answers and one full-length exam).
     Then blend practice accuracy with the latest full exam and report a 95% interval, widened a little
     because real test forms differ. It is a range, never a single predicted score. */
  const answered = groups.reduce((n, g) => n + g.answered, 0), lastFull = full[0] || null;
  let range = null;
  if (answered >= READY_MIN && lastFull) {
    const pm = lastFull.score / lastFull.total, pp = est === null ? pm : est / 100, mid = (pp + pm) / 2, n = answered + lastFull.total;
    const half = 1.96 * Math.sqrt(mid * (1 - mid) / n) + 0.03;
    range = {lo:Math.max(0, Math.round((mid - half) * 100)), hi:Math.min(100, Math.round((mid + half) * 100)), mid:Math.round(mid * 100)};
  }
  return {E, groups, est, range, answered, covered:counted.length === groups.length, exams, full, bestFull:full.length ? Math.max(...full.map(h => pct(h.score, h.total))) : null};
}
function readinessView(c){
  const R = readiness(c); if (!R) return '';
  const E = R.E, p = prog(c.id), plan = S.plan[c.id] || [], weeks = c.full ? studyPlan(c).length : 0;
  const need = [R.answered < READY_MIN ? `answer ${READY_MIN - R.answered} more practice questions (${R.answered} of ${READY_MIN} so far)` : '', R.full.length ? '' : 'take one timed full-length practice exam'].filter(Boolean);
  const g = R.range;
  const status = !g ? ['No estimate yet', 'low', `An estimate needs enough evidence to mean something. To unlock it, ${need.join(' and ')}.`]
    : g.lo >= TARGET ? [`On track: likely ${g.lo}% to ${g.hi}%`, 'good', '']
    : g.hi < CLOSE ? [`Not yet: likely ${g.lo}% to ${g.hi}%`, 'low', '']
    : [`Close: likely ${g.lo}% to ${g.hi}%`, 'mid', g.lo < CLOSE ? 'The range still crosses the "close" line, so more practice will sharpen it.' : ''];
  const cover = g && !R.covered ? ` Some categories have fewer than ${CAT_MIN} answers, so practice those before trusting the range.` : '';
  const avail = examAvailable(c);
  const checks = [
    [`Finish every lesson (${p.completed.length} of ${c.lessons.length})`, c.lessons.length && p.completed.length === c.lessons.length],
    [`Practice at least ${CAT_MIN} questions in every ${R.groups.length > 1 ? 'category' : 'section'}`, R.groups.every(g => g.answered >= CAT_MIN)],
    [`Reach ${TARGET}% in every ${R.groups.length > 1 ? 'category' : 'section'}`, R.groups.every(g => g.answered >= CAT_MIN && g.acc >= TARGET)],
    ['Take a timed full-length practice exam', R.full.length > 0],
    [`Score ${TARGET}% or better on a full-length exam`, R.bestFull !== null && R.bestFull >= TARGET],
    ['Finish a full-length exam inside the time limit', R.full.some(h => !h.timeUp)],
    ...(weeks ? [[`Complete the study plan (${plan.length} of ${weeks} weeks)`, plan.length >= weeks]] : [])];
  const live = S.examLive && S.examLive.key === c.slug;
  return `<section class="sec band" id="exam"><h2>The real exam, and whether you're ready for it</h2>
    <dl class="facts"><div><dt>Questions</dt><dd>${examQ(E)}${E.sections.some(s => s.optional) ? ' + optional' : ''}${E.written ? ' + ' + E.written.slots.length + ' written' : ''}</dd></div><div><dt>Time</dt><dd>${fmtMin(examMin(E))}</dd></div>
      <div><dt>Sections</dt><dd>${E.sections.length}</dd></div><div><dt>Scoring</dt><dd>${esc(E.scale)}</dd></div></dl>
    ${E.sections.length > 1 ? `<table class="stack"><thead><tr><th>Section</th><th class="num">Questions</th><th class="num">Time</th></tr></thead><tbody>${E.sections.map(s => `<tr><td>${esc(s.name)}</td><td class="num" data-l="Questions">${s.count}</td><td class="num" data-l="Time">${s.minutes} min</td></tr>`).join('')}</tbody></table>` : ''}
    <p class="small">${esc(E.pass)} ${E.note ? esc(E.note) : ''}</p>
    ${/^praxis/.test(c.id) ? passScoreView(c) : ''}
    <p class="tiny muted">${E.general ? 'No single official test exists, so this is a McLearn general practice format. Your own exam announcement gives the real subjects, time and passing score.' : `These details come from public summaries of the official test pages as of December 2026. Confirm them with ${esc(c.publisher || 'the test publisher')} before you register.`}</p>
    ${officialView(c, E)}
    <h3>Timed practice exam</h3>
    ${avail ? `<p>${E.general ? 'A timed mix of the subjects most civil service exams share' : `Same number of questions, same time limit, the same mix of categories${E.sections.length > 1 ? ' and the same sections in order' : ''}`}. No answers are shown until you submit.</p>
      <div class="row">${live ? `<a class="btn" href="#practice-${c.slug}">Resume the exam in progress</a>` : `<button class="btn" data-act="startExam" data-k="${c.slug}">Start the full-length exam (${examQ(E)} questions, ${fmtMin(examMin(E))})</button><button class="btn quiet" data-act="startExam" data-k="${c.slug}" data-half="1">Half-length practice (${Math.round(examQ(E) / 2)} questions, shorter than the real test)</button>`}</div>
      ${E.subtests && !live ? `<p class="small" style="margin-top:12px"><b>Or take one subtest on its own</b>, timed like the real one. Each subtest is scored separately on the real test.</p><div class="row">${E.sections.map((s, k) => `<button class="btn sm quiet" data-act="startExam" data-k="${c.slug}" data-sec="${k}">${esc(s.name)} (${s.count} questions, ${fmtMin(s.minutes)})</button>`).join('')}</div>` : ''}`
      : `<div class="empty">The full-length timed exam opens once the complete version of this course is built, because it needs at least ${examQ(E)} questions in the right mix. This course has ${nQuestions(c)} right now.</div>`}
    <h3>Readiness estimate</h3>
    <div class="ready ${status[1]}"><b>${esc(status[0])}</b>${g ? `<div class="meter" role="img" aria-label="Likely range ${g.lo} to ${g.hi} percent"><i style="margin-left:${g.lo}%;width:${Math.max(2, g.hi - g.lo)}%"></i></div>` : ''}<span class="small">${esc(status[2] + cover)}</span></div>
    <table class="stack"><thead><tr><th>${R.groups.length > 1 ? 'Category on the real test' : 'Section'}</th><th class="num">Real-test questions</th><th class="num">You've answered</th><th class="num">Your accuracy</th></tr></thead><tbody>
    ${R.groups.map(g => `<tr><td>${esc(g.label)}</td><td class="num" data-l="Real-test questions">${g.w}</td><td class="num" data-l="You've answered">${g.answered} of ${g.rows.length}</td><td class="num" data-l="Your accuracy">${g.acc === null ? '–' : g.acc + '%'}</td></tr>`).join('')}</tbody></table>
    <p class="tiny muted">How this works: no estimate appears until you have answered at least ${READY_MIN} practice questions and taken one full-length timed exam. Then it blends your most recent answer to each practice question (weighted by how many questions each category has on the real test) with your latest full-length exam, and shows a likely range rather than one number, because a few dozen answers can't pin down a score exactly. ${E.noPass ? '' : `Testing programs don't publish a fixed percentage needed to pass, and the cut differs by state and test form. For one Praxis test, ETS's recommended cut was about 56% of raw points. This program uses ${TARGET}% as a cautious target and ${CLOSE}% as close, so a range at or above ${TARGET}% leaves a margin for a harder test form.`} It is an estimate, not a predicted official score.</p>
    <h3>Readiness checklist</h3><ul class="checks">${checks.map(([t, ok]) => `<li class="${ok ? 'ok' : ''}"><span aria-hidden="true">${ok ? '✓' : '○'}</span> ${esc(t)}<span class="sr">${ok ? ' (done)' : ' (not yet)'}</span></li>`).join('')}</ul>
    ${R.exams.length ? `<h3>My practice exams</h3><table class="stack"><thead><tr><th>Date</th><th>Length</th><th class="num">Score</th><th class="num">Time used</th></tr></thead><tbody>${R.exams.slice(0, 8).map(h => `<tr><td>${esc(fmtDate(h.date))}</td><td data-l="Length">${h.sub ? esc(h.sub) + (h.half ? ' (half)' : '') : h.half ? 'Half' : 'Full'}</td><td class="num" data-l="Score">${h.score}/${h.total} (${pct(h.score, h.total)}%)</td><td class="num" data-l="Time used">${fmtMin(h.used / 60)}${h.timeUp ? ', ran out' : ''}</td></tr>`).join('')}</tbody></table>` : ''}
  </section>`;
}

/* An eight-week plan sized like real test prep, built from the course's own units. */
function studyPlan(c){
  const units = c.units || [{title:'All lessons', lessons:c.lessons}], E = EXAMS[c.id];
  const hrs = ls => Math.max(1, Math.round((ls.reduce((n, l) => n + (l.min || 10), 0) + 150) / 60 * 2) / 2);
  const rest = units.slice(1), per = Math.ceil(rest.length / 4) || 1, chunks = [];
  for (let k = 0; k < 4; k++) chunks.push(rest.slice(k * per, (k + 1) * per));
  let u = 1; const W = [];
  W.push({t:'Baseline and first unit', tasks:[`Take the half-length timed exam cold, before studying, to see where you stand`, `Unit 1: ${units[0].title}`, 'Do every quick check as you read'], h:hrs(units[0].lessons) + 1.5});
  chunks.forEach(ch => { if (!ch.length) return; W.push({t:ch.map(x => 'Unit ' + (++u)).join(' and '), tasks:[...ch.map((x, k) => `Unit ${u - ch.length + 1 + k}: ${x.title}`), 'Do every quick check, then 25 practice questions from the bank', 'Write your applied task for at least one lesson each week'], h:hrs(ch.flatMap(x => x.lessons))}); });
  while (W.length < 5) W.push({t:'Catch-up and spaced review', tasks:['Finish any unit you fell behind on', 'Retry every question you missed so far'], h:3});
  W.push({t:'Practice every category', tasks:[`Get at least ${CAT_MIN} answers in every category in the readiness table`, 'Retry missed questions until each category is at 70%', 'Build a one-page sheet of the terms and rules you keep forgetting'], h:4});
  W.push({t:'Full-length timed exam', tasks:[`Take the full-length exam under real conditions: ${examQ(E)} questions in ${fmtMin(examMin(E))}, no notes, no breaks you wouldn't get on test day`, 'Review every miss and write why you missed it', 'Re-read the lessons behind your two weakest categories'], h:Math.round(examMin(E) / 60 + 3)});
  W.push({t:'Final review and test week', tasks:['Targeted review of the pattern in your misses', 'Take a second full-length or half-length timed exam', 'Confirm your test date, ID and location with the official registration', 'Rest the day before the test'], h:Math.round(examMin(E) / 60 + 2)});
  return W;
}
function planView(c){
  if (!EXAMS[c.id] || !c.full) return '';
  const W = studyPlan(c), done = S.plan[c.id] || [], total = W.reduce((n, w) => n + w.h, 0);
  return `<section class="sec band" id="plan"><h2>Eight-week study plan</h2><p class="muted">About ${Math.round(total)} hours in all, or ${Math.round(total / 8)} to ${Math.ceil(total / 6)} hours a week. With less time, do two weeks per week and keep the full-length exam. Tick a week when you finish it.</p>
    <ol class="plan">${W.map((w, k) => `<li class="${done.includes(k) ? 'done' : ''}"><label><input type="checkbox" data-act="planWeek" data-c="${c.id}" data-w="${k}" ${done.includes(k) ? 'checked' : ''}> <b>Week ${k + 1}: ${esc(w.t)}</b> <span class="muted small">· about ${w.h} hours</span></label><ul>${w.tasks.map(t => `<li>${esc(t)}</li>`).join('')}</ul></li>`).join('')}</ol></section>`;
}

/* Free official practice from the test makers. Praxis links are built from the test code; E.official adds or
   replaces links for other tests: [[label, https url, note], ...]. Checked by web search, December 2026. */
function officialLinks(c, E){
  if (E.official) return E.official;
  const m = /^praxis(\d{4})$/.exec(c.id);
  if (m) return [[`ETS test page for ${m[1]}`, `https://praxis.ets.org/test/${m[1]}.html`, 'The official content outline, format and registration. When you register for the test, ETS includes one free interactive practice test for that subject.'],
    [`Official Study Companion (PDF)`, `https://www.ets.org/content/dam/ets-org/pdfs/praxis/${m[1]}.pdf`, 'Free. The official topic list and sample questions with answers. Read it before your last two weeks of study.'],
    ['ETS score requirements by state', 'https://praxis.ets.org/scores', 'Look up the passing score your state or agency requires.']];
  if (c.id === 'act') return [['ACT free test prep', 'https://www.act.org/freetestprep', 'Free official full-length practice tests (digital, timed or untimed, or paper) and short QuizMe quizzes. Check that you take the enhanced-format test.']];
  if (c.id === 'sat') return [['Bluebook app', 'https://bluebook.collegeboard.org/', 'Free full-length adaptive practice tests on the same app the real test uses. Take at least two before test day.'],
    ['College Board practice and preparation', 'https://satsuite.collegeboard.org/sat/practice-preparation', 'Official guidance, sample questions and score reports for your practice tests.'],
    ['Official Digital SAT Prep on Khan Academy', 'https://www.khanacademy.org/test-prep/digital-sat', 'Free lessons and practice. Use your Bluebook results to choose what to study.']];
  return [];
}
function officialView(c, E){
  const L = officialLinks(c, E); if (!L.length) return '';
  const r = (S.realScores || {})[c.id];
  return `<div class="band" style="padding:14px 18px;margin:12px 0"><h3 style="margin-top:0">Free official practice</h3>
    <p class="small">Practice here, then also practice with the test maker's own materials: their questions are the closest match to test day. These open on the official sites.</p>
    <ul class="small">${L.map(([t, u, n]) => `<li><a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}</a>. ${esc(n)}</li>`).join('')}</ul>
    <details style="margin-top:8px"><summary>Took the real test? Share your score with McLearn Media (optional)</summary>
      <p class="small">It helps us check how well this course predicts real results. Nothing is sent automatically: your answers are saved on this device, and if you choose to, your own email app opens with a message to McLearn Media that you can edit or delete before sending.</p>
      <form data-form="realscore" data-c="${c.id}" class="row" style="align-items:flex-end">
        <div style="flex:1 1 140px"><label for="rs-d">Test date</label><input id="rs-d" name="date" type="month" value="${esc(r ? r.date : '')}"></div>
        <div style="flex:1 1 120px"><label for="rs-s">Your official score</label><input id="rs-s" name="score" inputmode="numeric" maxlength="12" value="${esc(r ? r.score : '')}" placeholder="${c.id === 'act' ? '1 to 36' : c.id === 'sat' ? '400 to 1600' : '100 to 200'}"></div>
        ${E.noPass ? '' : `<div style="flex:1 1 140px"><label for="rs-p">Result</label><select id="rs-p" name="passed"><option value="">Choose…</option>${['Passed', 'Did not pass', 'Not sure yet'].map(x => `<option ${r && r.passed === x ? 'selected' : ''}>${x}</option>`).join('')}</select></div>`}
        <div style="flex:1 1 100%"><label><input type="checkbox" name="consent" ${r && r.consent ? 'checked' : ''} style="width:auto"> I agree to share this score with McLearn Media to improve the course. My name and email are only included if I add them in my email app.</label></div>
        <div style="flex:1 1 100%"><button class="btn">${typeof REQUEST_EMAIL !== 'undefined' && REQUEST_EMAIL ? 'Save, and open my email to share it' : 'Save on this device'}</button></div></form>
      ${r ? `<p class="small ok" style="margin-top:8px">Saved on this device: ${esc(r.score)}${r.date ? ', ' + esc(r.date) : ''}${r.passed ? ', ' + esc(r.passed) : ''}.</p>` : ''}</details></div>`;
}
document.addEventListener('submit', e => {
  const f = e.target; if (!f.dataset || f.dataset.form !== 'realscore') return; e.preventDefault();
  const d = Object.fromEntries(new FormData(f)), c = byId(f.dataset.c), score = String(d.score || '').trim().slice(0, 12);
  if (!score) { toast('Enter your official score first.'); return; }
  S.realScores = S.realScores || {}; S.realScores[c.id] = {score, date:d.date || '', passed:d.passed || '', consent:!!d.consent, saved:new Date().toISOString()};
  const bestPractice = (S.examHistory || []).filter(h => h.course === c.id && !h.half && !h.sub).map(h => Math.round(h.score / h.total * 100));
  log(`Saved real ${c.title} score`); save(); redraw();
  if (!d.consent) { toast('Saved on this device. Tick the box if you want to share it.'); return; }
  if (typeof REQUEST_EMAIL === 'undefined' || !REQUEST_EMAIL) { toast('Saved on this device.'); return; }
  const body = [`Course: ${c.title}`, `Official score: ${score}`, d.date ? `Test date: ${d.date}` : '', d.passed ? `Result: ${d.passed}` : '',
    `Full-length practice exams taken here: ${bestPractice.length}${bestPractice.length ? ` (best ${Math.max(...bestPractice)}% correct, last ${bestPractice[0]}% correct)` : ''}`,
    '', 'I agree to share this score with McLearn Media to improve the course.'].filter((x, k) => x || k === 5).join('\n');
  location.href = `mailto:${REQUEST_EMAIL}?subject=${encodeURIComponent('Real score report: ' + c.title)}&body=${encodeURIComponent(body)}`;
});

/* Each state sets its own Praxis passing score, and they change. The app shows only the scores ETS itself publishes
   (states.js, refreshed by ets_scores.py), and the learner can save the score their licensing office confirms. */
const US_STATES = ['Alabama','Alaska','Arizona','Arkansas','California','Colorado','Connecticut','Delaware','District of Columbia','Florida','Georgia','Guam','Hawaii','Idaho','Illinois','Indiana','Iowa','Kansas','Kentucky','Louisiana','Maine','Maryland','Massachusetts','Michigan','Minnesota','Mississippi','Missouri','Montana','Nebraska','Nevada','New Hampshire','New Jersey','New Mexico','New York','North Carolina','North Dakota','Ohio','Oklahoma','Oregon','Pennsylvania','Puerto Rico','Rhode Island','South Carolina','South Dakota','Tennessee','Texas','U.S. Virgin Islands','Utah','Vermont','Virginia','Washington','West Virginia','Wisconsin','Wyoming','Department of Defense Education Activity','Other or not sure'];
function passScoreView(c){
  S.passScore = S.passScore || {}; const m = S.passScore[c.id] || {};
  /* ETS publishes each state's passing score (states.js PRAXIS_PASS). Show it for the learner's chosen state; the
     learner's own saved score (confirmed with the licensing office) still wins. */
  const mp = typeof myPlace === 'function' ? myPlace() : null, stName = m.state || (mp && !mp.out ? mp.name : ''), sp = typeof placeFind === 'function' ? placeFind(stName) : null;
  const etsRows = sp && typeof passRows === 'function' ? passRows(c.id, sp.code) : [];
  const etsLine = !etsRows.length ? '' : `<p class="small ok" style="margin:8px 0"><b>${esc(sp.name)}, from ETS:</b> ${etsRows.map(([t, n, s]) => `${esc(n)} (${t}) ${s !== null ? `passing score <b>${s}</b>` : 'no passing score listed for this state'}`).join('; ')}. <span class="tiny muted">${passSource()}</span></p>`;
  if (!m.state && stName) m.state = stName;
  return `<div class="band" style="padding:14px 18px;margin:12px 0"><h3 style="margin-top:0">Your state's passing score</h3>${etsLine}
    <p class="small">Each state or licensing agency sets its own passing score for this test, and scores change. McLearn shows only the scores ETS publishes. Check yours on the official <a href="https://praxis.ets.org/scores" target="_blank" rel="noopener">ETS Passing Score Requirements page</a> (choose this test and your state), confirm it with your state's educator licensing office, then save it here.</p>
    <div class="row"><div style="flex:2 1 200px"><label for="ps-st">State or agency</label><select id="ps-st" data-ps="state" data-c="${c.id}"><option value="">Choose…</option>${US_STATES.map(x => `<option ${m.state === x ? 'selected' : ''}>${esc(x)}</option>`).join('')}</select></div>
      <div style="flex:1 1 120px"><label for="ps-sc">Passing scaled score</label><input id="ps-sc" type="number" min="100" max="200" step="1" inputmode="numeric" data-ps="score" data-c="${c.id}" value="${m.score || ''}" placeholder="100 to 200"></div></div>
    ${m.score ? `<p class="small ok" style="margin-top:10px"><b>Saved:</b> ${esc(m.state || 'your state')} requires a scaled score of ${esc(String(m.score))}. Scaled scores can't be converted exactly from a percent correct, because the conversion differs by test form, so use the readiness range below as your guide and aim for its low end to clear ${TARGET}%.</p>` : ''}</div>`;
}
document.addEventListener('change', e => { const t = e.target, k = t.dataset && t.dataset.ps; if (!k) return;
  S.passScore = S.passScore || {}; const m = S.passScore[t.dataset.c] = S.passScore[t.dataset.c] || {};
  if (k === 'score') { const v = Math.round(+t.value); if (t.value === '') delete m.score; else if (v >= 100 && v <= 200) m.score = v; else { toast('Praxis scaled scores run from 100 to 200.'); return; } }
  else m.state = t.value;
  save(); redraw(); });


/* ===================== Written responses (open response, constructed response, essays) =====================
   A course lists its tasks in meta "written": [{kind, title, prompt, minutes, points, guide:[[points, text]], model, notes}].
   EXAMS[id].written = {name, minutes, slots:[[label, kind]], weight, note} adds a timed written section after the
   multiple-choice sections. Nobody scores the writing automatically: the learner scores it with the official-style
   guide, then compares it with a model response. */
const wordCount = t => (String(t || '').trim().match(/\S+/g) || []).length;
function writtenExamView(){
  const c = bySlug(P.key), E = EXAMS[c.id], x = P.exam, W = E.written;
  return `<div class="band qbox exam"><div class="row" style="justify-content:space-between;align-items:center">
    <div><span class="tag warn">Timed ${x.only !== null && x.only !== undefined ? 'one-subtest' : x.half ? 'half-length' : 'full-length'} practice exam</span><div class="muted small" style="margin-top:6px">${esc(E.name)} · Section ${x.sec + 1} of ${x.secs.length}: ${esc(W.name)}</div></div>
    <div class="timer" aria-live="off"><span class="sr">Time left in this section</span><b id="timer">${clock(secLeft())}</b></div></div>
    <h1 class="qtext" tabindex="-1">${esc(W.name)}</h1>
    <p class="small">${P.wr.length} written ${P.wr.length === 1 ? 'task' : 'tasks'}. Your writing is saved as you type. ${W.note ? esc(W.note) : ''}</p>
    ${P.wr.map((t, k) => { const T = c.written[t]; return `<section class="band" style="box-shadow:none;margin:16px 0"><h2 style="margin-top:0">${esc(T.title)}</h2>${paras(T.prompt)}
      <label for="wr-${k}">Your response</label><textarea id="wr-${k}" rows="14" data-wr="${k}" spellcheck="false">${esc(P.wrText[k] || '')}</textarea>
      <p class="tiny muted" id="wc-${k}">${wordCount(P.wrText[k])} words</p></section>`; }).join('')}
    <div class="row"><button class="btn" data-act="examEnd">Submit exam</button></div>
    <p class="tiny muted" style="margin-top:12px">Spell-check is off, as on the real test. After you submit, you'll score each response yourself with the scoring guide and compare it with a model response. This is independent practice, not an official ${esc(c.publisher || '')} test or score.</p></div>`;
}
function guideTable(T){
  return `<table class="stack"><thead><tr><th class="num">Score</th><th>A response at this level</th></tr></thead><tbody>${T.guide.map(([p, d]) => `<tr><td class="num" data-l="Score">${p}</td><td data-l="Description">${esc(d)}</td></tr>`).join('')}</tbody></table>`;
}
function writtenResultView(c, r){
  const E = EXAMS[c.id], W = E.written, all = r.wr.every(w => w.score !== null);
  const got = r.wr.reduce((n, w) => n + (w.score || 0), 0), max = r.wr.reduce((n, w) => n + w.points, 0);
  const mc = r.score / r.total, comb = all && W.weight ? Math.round(((1 - W.weight) * mc + W.weight * got / max) * 100) : null;
  return `<section class="sec qbox"><h2>Score your written responses</h2>
    <p class="muted small">Read the scoring guide, then give each response the score a strict scorer would. Only then open the model response. Be honest: the score only helps you if it's accurate.</p>
    ${r.wr.map((w, k) => { const T = c.written[w.t]; return `<div class="band" style="box-shadow:none;margin:14px 0"><h3 style="margin-top:0">${esc(T.title)}</h3>
      <details><summary>The task</summary>${paras(T.prompt)}</details>
      <p><b>Your response</b> <span class="muted small">(${w.words} words)</span></p>${P.wrText && P.wrText[k] ? paras(P.wrText[k]) : '<p class="muted">No response was written.</p>'}
      <h4>Scoring guide</h4>${guideTable(T)}
      <label for="wrs-${k}">My score</label><select id="wrs-${k}" data-wrs="${k}"><option value="">Choose…</option>${[...Array(T.points + 1)].map((_, p) => `<option value="${p}" ${w.score === p ? 'selected' : ''}>${p} of ${T.points}</option>`).join('')}</select>
      <details style="margin-top:10px"><summary>Show the model response</summary>${paras(T.model)}${T.notes ? `<p class="small"><b>What scorers look for:</b> ${esc(T.notes)}</p>` : ''}</details></div>`; }).join('')}
    ${all ? `<p><b>Written score: ${got} of ${max}.</b>${comb !== null ? ` Weighting multiple choice at ${Math.round((1 - W.weight) * 100)}% and the written part at ${Math.round(W.weight * 100)}%, as the real test does, your combined practice result is about <b>${comb}%</b>.` : ''}</p>` : ''}
    <p class="tiny muted">Self-scored practice, not an official score.</p></section>`;
}
/* Untimed practice with every written task in the course, shown on the course page. */
function writtenView(c){
  if (!c.full || !(c.written || []).length) return '';
  S.wrDraft = S.wrDraft || {}; S.wrSelf = S.wrSelf || {};
  return `<section class="sec band" id="written"><h2>Written-response practice</h2>
    <p class="muted">${esc(c.writtenIntro || 'The real test includes written responses.')} Practice each one here without a clock or with your own timer: write first, score yourself with the guide, then read the model. Drafts save on this device.</p>
    ${c.written.map((T, i) => { const key = c.id + ':' + i, d = S.wrDraft[key] || '', sc = S.wrSelf[key]; return `<details class="band" style="box-shadow:none;margin:10px 0"><summary><b>${esc(T.title)}</b> <span class="muted small">· about ${T.minutes} minutes${sc !== undefined ? ` · my score ${sc} of ${T.points}` : ''}</span></summary>
      ${paras(T.prompt)}
      <label for="wd-${i}">Your response</label><textarea id="wd-${i}" rows="12" data-wrd="${esc(key)}">${esc(d)}</textarea>
      <p class="tiny muted" id="wdc-${i}">${wordCount(d)} words</p>
      <div class="row"><button class="btn quiet" data-act="saveWritten" data-c="${c.id}" data-i="${i}">Save to my portfolio</button>${typeof sendToTeacher === 'function' ? sendToTeacher(c, i) : ''}</div>
      <h4>Scoring guide</h4>${guideTable(T)}
      <label for="wds-${i}">My score</label><select id="wds-${i}" data-wrself="${esc(key)}"><option value="">Choose…</option>${[...Array(T.points + 1)].map((_, p) => `<option value="${p}" ${sc === p ? 'selected' : ''}>${p} of ${T.points}</option>`).join('')}</select>
      <details style="margin-top:10px"><summary>Show the model response (write yours first)</summary>${paras(T.model)}${T.notes ? `<p class="small"><b>What scorers look for:</b> ${esc(T.notes)}</p>` : ''}</details></details>`; }).join('')}</section>`;
}
document.addEventListener('input', e => { const t = e.target, d = t.dataset || {};
  if (d.wr !== undefined && P && P.exam && !P.done) { P.wrText[+d.wr] = t.value; S.examLive = P; save(); const w = document.getElementById('wc-' + d.wr); if (w) w.textContent = wordCount(t.value) + ' words'; }
  else if (d.wrd) { S.wrDraft = S.wrDraft || {}; S.wrDraft[d.wrd] = t.value; save(); const w = document.getElementById('wdc-' + d.wrd.split(':').pop()); if (w) w.textContent = wordCount(t.value) + ' words'; } });
document.addEventListener('change', e => { const t = e.target, d = t.dataset || {};
  if (d.wrs !== undefined && P && P.done && P.result && P.result.wr) { const w = P.result.wr[+d.wrs]; w.score = t.value === '' ? null : +t.value; save(); redraw(); }
  else if (d.wrself) { S.wrSelf = S.wrSelf || {}; if (t.value === '') delete S.wrSelf[d.wrself]; else S.wrSelf[d.wrself] = +t.value; save(); } });

/* WorkKeys-style level estimate: the highest level L at which the learner got at least E.levels.cut of all questions at
   levels 3 to L right, and at least E.levels.floor of the level-L questions themselves. A rough McLearn practice rule, not ACT's scoring method. */
function levelEstimate(t, E){ let best = null, r = 0, n = 0; for (const L of E.levels.range) { const x = t[L]; if (!x || !x[1]) continue; r += x[0]; n += x[1]; if (r / n >= E.levels.cut && x[0] / x[1] >= E.levels.floor) best = L; else break; } return best; }
function levelView(r, E){
  const rows = Object.entries(r.levels).map(([k, t]) => ({k, t, est:levelEstimate(t, E)}));
  const low = rows.every(x => x.est !== null) ? Math.min(...rows.map(x => x.est)) : null, tier = E.levels.tiers.find(([, L]) => low !== null && low >= L);
  return `<h2 style="margin-top:18px">Estimated level on each test</h2>
    <table class="stack"><thead><tr><th>Test</th>${E.levels.range.map(L => `<th class="num">Level ${L}</th>`).join('')}<th class="num">Estimate</th></tr></thead><tbody>${rows.map(x => `<tr><td>${esc(x.k)}</td>${E.levels.range.map(L => `<td class="num" data-l="Level ${L}">${x.t[L] ? x.t[L][0] + '/' + x.t[L][1] : '–'}</td>`).join('')}<td class="num" data-l="Estimate"><b>${x.est === null ? 'Below ' + E.levels.range[0] : 'Level ' + x.est}</b></td></tr>`).join('')}</tbody></table>
    ${rows.length === E.sections.filter(s => !s.optional).length ? `<p class="small"><b>${tier ? 'Certificate estimate: ' + esc(tier[0]) : 'Certificate estimate: not yet at Bronze'}.</b> ${esc(E.levels.note)}</p>` : ''}
    <p class="tiny muted">${esc(E.levels.how)}</p>`;
}
