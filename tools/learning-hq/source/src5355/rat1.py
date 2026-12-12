# Fuller explanations and why-nots (see merge.py, rat*.py).
RAT = {
 'A student with a learning disability in writing struggles to copy notes from the board during science. Providing a copy of class notes is': ('Giving a copy of class notes changes how the information reaches the student (presentation), while the content and the standard the student must meet stay the same. That makes it an accommodation, and the presentation category fits because it is about how material is delivered.', {
  'A modification': 'A modification lowers or changes what the student must learn or how much. Notes give access to the same content, so nothing about the expectation changes.',
  'A setting accommodation': 'Setting accommodations change where or in what conditions the student works, such as a quiet room. Class notes change the delivery of material, not the location.',
  'A related service': 'Related services, such as speech therapy, OT or transportation, help a student benefit from special education. A copy of notes is a classroom support, not a related service.',
 }),
 'A hearing teacher assumes American Sign Language is just English shown on the hands. A Deaf colleague corrects her. American Sign Language is': ('American Sign Language is a full natural language with its own vocabulary, grammar, word order and facial grammar. It is not English on the hands; it developed in Deaf communities and is as complete as any spoken language.', {
  'Signed English shown word by word': 'Signing English word by word is a manually coded English system (such as SEE). ASL has its own grammar and does not follow English word order.',
  'A code used only in emergencies': 'ASL is used for every topic and setting of daily life, from jokes to science. It is not a limited code reserved for emergencies.',
  'Gestures with no grammar': 'ASL has a rich grammar, including word order, classifiers and facial markers that change meaning. Calling it gestures with no grammar is a common myth.',
 }),
 'A job coach records which of the 12 steps of making a sandwich a student with autism completes without prompts each day. This percentage data is useful for': ('Recording which steps of a task analysis the student completes without prompts gives a percentage of independence over time. That is exactly the data needed to measure progress on a functional or life skill IEP goal, such as making a sandwich.', {
  'Comparing the student with national norms': 'Norm-referenced tests compare a student with a national sample. Daily task-analysis data compare the student only with his own past performance.',
  'Screening the student for reading problems': 'A reading screener checks early literacy skills such as phonics or fluency. Steps of making a sandwich say nothing about reading.',
  "Estimating the student's IQ score": 'IQ is estimated with standardized cognitive tests given by a psychologist. Step-completion data measure a specific skill, not general intelligence.',
 }),
 'A self-regulated strategy development writing lesson includes goal setting, self-instruction and': ('Self-regulated strategy development (SRSD) teaches a writing strategy along with self-regulation tools: goal setting, self-instruction (self-talk), self-monitoring and self-reinforcement. Self-monitoring completes that set.', {
  'Punishment for errors': 'SRSD is a positive, explicit teaching model. Punishing errors is not part of it and would undercut the self-regulation it builds.',
  'Copying model essays': 'SRSD does model good writing, but students learn to plan and write with a strategy. Copying model essays is not one of its self-regulation steps.',
  'Timed spelling tests': 'Timed spelling tests are a drill of a separate skill. SRSD focuses on planning, writing and self-regulation, not spelling quizzes.',
 }),
 'An 8-year-old in a second-grade class substitutes w for r, saying wabbit for rabbit. This is most likely': ('Replacing one speech sound with another (w for r) is a problem producing sounds, which is an articulation (speech sound) disorder. By age 8 most children produce r correctly, so the error is no longer typical development.', {
  'A fluency disorder': 'Fluency disorders, such as stuttering, affect the flow and rhythm of speech. The student speaks smoothly but makes a sound error.',
  'A voice disorder': 'Voice disorders affect pitch, loudness or vocal quality, such as hoarseness. Substituting one sound for another is not a voice problem.',
  'A language disorder': "Language disorders affect understanding or using words, meaning and grammar. The student's words and sentences are fine; only one sound is produced wrongly.",
 }),
 "ABC data show a student's yelling always results in peers laughing and turning to look. The likely function is": ('ABC (antecedent-behavior-consequence) data show what follows the behavior. Here the consistent consequence is peers laughing and turning to look, which is social attention, so attention is the likely function to address in a behavior plan.', {
  'Escape': 'An escape function is shown when the behavior gets the student out of a task or situation. Nothing is removed or avoided here; peers simply react.',
  'Tangible': 'A tangible function is shown when the behavior gets the student an item or activity. The data show no object or privilege being gained.',
  'Sensory': 'A sensory (automatic) function is shown when the behavior feels good in itself and happens even when alone. Here it reliably brings a social reaction, which points to attention.',
 }),
 'A student is excluded from the specific learning disability category if the learning problem is primarily the result of': ('Under IDEA, a specific learning disability cannot be identified if the problem is primarily the result of environmental, cultural or economic disadvantage, or of vision, hearing or motor disabilities, intellectual disability, emotional disturbance or limited English proficiency. Disadvantage is one of those exclusions.', {
  'A weakness in processing skills': 'Weaknesses in processing skills, such as phonological processing, are often part of how an SLD shows up. They do not exclude a student from the category.',
  'Dyslexia': "Dyslexia is a specific learning disability in reading that IDEA's definition names. It is a reason to consider SLD, not an exclusion.",
  'Poor working memory': 'Working-memory weakness is a common cognitive profile in students with SLD. It is not one of the conditions that rule the category out.',
 }),
 'A teacher plots weekly reading scores for a student and draws a line from the starting score to the year-end target. The line on a progress graph connecting baseline to goal is the': ('On a progress-monitoring graph, the aimline (goal line) connects the baseline data point to the goal at the target date. It shows the rate of progress the student needs, so the team can compare actual data against it.', {
  'Trend line': "A trend line is drawn through the student's actual data points to show the real rate of progress. It is compared with the aimline, but it is not the line from baseline to goal.",
  'Phase line': 'A phase line is a vertical line marking a change in instruction or intervention. It separates phases; it does not connect baseline to goal.',
  'Mean line': 'A mean line shows the average of a set of data points. It does not show where the student needs to go by the goal date.',
 }),
 'A fourth grader reads well but writes slowly, with poorly formed letters and many spelling errors. His teacher suspects dysgraphia, which mainly affects': ('Dysgraphia is a specific learning disability in written expression that often affects handwriting, letter formation, spacing and spelling. Slow, poorly formed writing in a student who reads well is a classic picture.', {
  'Math calculation and number sense': 'Trouble with math calculation and number sense describes dyscalculia, a different learning disability.',
  'Hearing and listening skills': 'Hearing and listening problems point to hearing loss or an auditory processing issue. Dysgraphia concerns producing written language.',
  'Social skills with peers': 'Social skills with peers are not part of dysgraphia. Social difficulties are more often linked to conditions such as autism or emotional disturbance.',
 }),
 'Which is NOT an acceptable reason for placing a student in a separate class?': ('IDEA allows removal from general education only when the nature or severity of the disability means education there cannot be achieved satisfactorily, even with supplementary aids and services. Lack of room in a schedule is administrative convenience, which is never a lawful reason.', {
  "The student's IEP needs cannot be met in general education even with supplementary aids and services": 'This is the actual least restrictive environment standard for removal, so it is an acceptable reason, not an unacceptable one.',
  'Data show the student did not progress with supports': 'Data showing the student did not progress even with supports can properly justify a team considering a more restrictive setting.',
  'The team considered the continuum of placements': 'Considering the full continuum of placements is a required part of a placement decision, so it is acceptable practice.',
 }),
 'A sixth grader with an emotional disturbance is pacing, swearing and clenching his fists after a conflict at lunch. Which response is most likely to de-escalate him?': ('A student who is escalating needs a calm, quiet voice, physical space and a few simple choices that let him regain control without a power struggle. These steps lower arousal and reduce the chance of the behavior getting worse.', {
  'Raising your voice to take control': 'Raising your voice adds intensity and can feel like a challenge, which tends to push an escalating student further.',
  'Blocking the exit and arguing': 'Blocking the exit can make a student feel trapped, and arguing invites a power struggle. Both raise the risk of aggression.',
  'Threatening serious consequences': 'Threats during escalation add stress and often provoke defiance. Consequences are addressed later, once the student is calm.',
 }),
 'A team is writing an IEP for a student with a mild reading disability and wonders whether assistive technology must be discussed. An IEP team must consider assistive technology': ('IDEA lists assistive technology as a special factor the IEP team must consider for every child with an IEP. The team decides whether the student needs AT devices or services; the consideration itself is never optional.', {
  'Only for students with physical disabilities': 'Physical disabilities are one reason a student might need AT, but IDEA requires the team to consider it for every student with an IEP.',
  'Only for students who are blind': 'Students who are blind may need AT, but so may students with many other disabilities. The duty to consider AT covers every IEP.',
  'Only when parents request it': 'Parents can ask about AT, but the team must consider it at every IEP meeting whether or not a parent requests it.',
 }),
 'A team decides placement before writing the IEP goals. This is': ('Placement must be based on the IEP. The team first identifies needs, goals and services, then decides the least restrictive placement where that IEP can be carried out. Deciding placement first is backward.', {
  'Best practice for planning': 'Choosing placement first lets the setting drive the services, which is the opposite of individualized planning.',
  'Required by IDEA': 'IDEA requires the reverse order: the IEP is developed first, and placement is based on it.',
  'Allowed if parents agree': 'Parent agreement does not make the order lawful. Placement must still follow from the IEP.',
 }),
 "A special educator hears colleagues discussing a student's disability in the staff lounge with visitors present. The ethical concern is": ("Discussing a student's disability where visitors can hear breaks confidentiality. FERPA and IDEA, and professional ethics codes such as CEC's, limit sharing of student information to people with a legitimate educational interest.", {
  'Grading': 'Grading is about how work is scored. The problem here is who heard private information, not how the student is graded.',
  'Scheduling': 'Scheduling concerns times and services. Nothing in the situation involves when or where the student is served.',
  'Curriculum': 'Curriculum is what is taught. The concern is that private disability information was shared in public.',
 }),
 "A parent asks what her son's stanine scores mean on a national reading test. Stanines of 4, 5 and 6 represent": ('Stanines divide scores into nine bands with a mean of 5. Stanines 4, 5 and 6 are the average band, 1 to 3 are below average and 7 to 9 are above average.', {
  'Below average': 'Below-average stanines are 1, 2 and 3. A 4 is the low end of the average range.',
  'Above average': 'Above-average stanines are 7, 8 and 9. A 6 is the high end of the average range.',
  'Gifted': 'Gifted identification uses several measures and criteria. Stanines 4 to 6 are average, not a gifted range.',
 }),
 'A parent asks what is needed for an ADHD diagnosis. The school psychologist explains the DSM-5 rules. The DSM-5 requires that ADHD symptoms be present in': ('DSM-5 requires several inattentive or hyperactive-impulsive symptoms that were present before age 12, show up in two or more settings (such as home and school) and last at least six months. A school psychologist would point to all three rules.', {
  'One setting, with symptoms starting in the teen years': 'DSM-5 needs symptoms in two or more settings, and several must appear before age 12. Teen-onset symptoms in one place do not meet the criteria.',
  'School only, with symptoms present for at least two weeks': 'Symptoms must last at least six months, not two weeks, and must appear in at least two settings, not only at school.',
  'Home only, as reported by one parent on a rating scale': 'One setting and one rater do not meet the criteria. DSM-5 asks for symptoms across two or more settings, usually confirmed by more than one source.',
 }),
 'A new teacher has two students who use wheelchairs, one with muscular dystrophy and one with cerebral palsy. Muscular dystrophy differs from cerebral palsy because it involves': ('Muscular dystrophies are a group of genetic disorders in which muscles weaken and break down over time, so they are progressive. Cerebral palsy comes from early brain damage and is nonprogressive, though its effects can change as a child grows.', {
  'Nonprogressive brain damage': 'Nonprogressive brain damage describes cerebral palsy, not muscular dystrophy. MD is a muscle disease that worsens over time.',
  'A learning disability': 'Muscular dystrophy is a physical, genetic condition. It is not a learning disability, though a student may have both.',
  'Caused by a head injury': 'Muscular dystrophy is inherited or genetic, not caused by a head injury. A head injury could lead to a traumatic brain injury instead.',
 }),
 'A teacher refers a second grader for a possible learning disability, and the team agrees testing is needed. Before any testing can begin, the district must obtain': ("Under IDEA, the district must have the parent's informed written consent before conducting an initial evaluation. Consent for the evaluation is separate from later consent for services.", {
  'Written consent from the student': 'Parents give consent for children under the age of majority. A second grader does not sign consent for an evaluation.',
  'Approval from the principal alone': 'A principal can support a referral, but cannot replace parent consent for an initial evaluation.',
  "A note from the child's doctor": "IDEA does not require a doctor's note to evaluate. The parent's informed written consent is what the law requires.",
 }),
 'Which is a high-tech assistive technology?': ('A speech-generating device is electronic and programmable, which places it at the high-tech end of the assistive technology range. It speaks aloud for a student who uses augmentative and alternative communication (AAC).', {
  'A slant board for writing': 'A slant board is a simple, non-electronic tool, so it is low-tech AT.',
  'Highlighter tape on a page': 'Highlighter tape is an inexpensive, non-electronic support, so it is low-tech AT.',
  'A rubber pencil grip': 'A rubber pencil grip is a simple, non-electronic aid, so it is low-tech AT.',
 }),
 'A teacher gives students books at three reading levels, all about the water cycle. In differentiated instruction, using texts at different reading levels on the same topic differentiates': ("In Tomlinson's model, teachers differentiate content, process, product and learning environment. Offering texts at different reading levels on the same topic changes how students access the content, so it differentiates content.", {
  'Product': 'Product is what students make to show learning, such as a poster or a report. The texts are inputs, not the product.',
  'Environment': 'Learning environment is the classroom setting and climate, such as seating or quiet areas. Leveled texts do not change the setting.',
  'Grading': 'Grading is not one of the four elements of differentiation. Differentiation concerns teaching and learning, not the grading scale.',
 }),
 'Which person is required on the IEP team if the child is or may be in general education?': ('IDEA requires at least one regular education teacher of the child on the IEP team if the child is, or may be, participating in the regular education environment. That teacher brings knowledge of the general curriculum and classroom.', {
  'The school nurse': 'A school nurse may attend when health needs matter, but IDEA does not list the nurse as a required member.',
  'The district superintendent': 'The district must send a representative who can commit resources, but that does not have to be the superintendent.',
  'A lawyer for the district': 'IDEA does not require a district lawyer on the IEP team, and having one can make meetings adversarial.',
 }),
 'A teacher gives quick checks during a fractions unit and a graded test at the end. An end-of-unit test that counts toward the grade is': ('A summative assessment evaluates learning at the end of a unit or course and usually counts toward a grade. An end-of-unit test that counts is summative.', {
  'Formative': 'Formative assessment happens during learning to guide teaching, such as exit tickets. It usually does not count as a final grade.',
  'Screening': 'Screening is a brief check to flag students who may be at risk. It is not an end-of-unit graded test.',
  'Dynamic': 'Dynamic assessment uses a test-teach-retest approach to see how a student learns. An end-of-unit graded test does not include teaching during the test.',
 }),
 'A sixth grader reads at grade level but cannot tell which of two numbers is larger or estimate amounts. This suggests dyscalculia, which mainly affects': ('Dyscalculia is a specific learning disability in math that affects number sense, such as comparing quantities, estimating and learning math facts. A student who reads well but cannot judge which number is larger fits this pattern.', {
  'Reading fluency and decoding': 'Reading fluency and decoding problems describe dyslexia. This student reads at grade level.',
  'Speech and articulation': 'Speech and articulation are speech-language areas. Dyscalculia is about numbers and math.',
  'Vision and eye tracking': 'Vision and eye tracking are sensory or visual issues. Dyscalculia is a learning disability in understanding numbers.',
 }),
 "A school psychologist explains a student's test results using a bell curve. About what percentage of scores in a normal distribution fall within one standard deviation of the mean?": ('In a normal distribution, about 68 percent of scores fall within one standard deviation above or below the mean, about 95 percent within two and about 99.7 percent within three.', {
  '34 percent': 'About 34 percent fall between the mean and one standard deviation on one side. Both sides together make about 68 percent.',
  '50 percent': 'Half of the scores fall below the mean, but the range within one standard deviation on both sides holds about 68 percent.',
  '95 percent': 'About 95 percent of scores fall within two standard deviations of the mean, not one.',
 }),
 'A student often calls out answers. The teacher praises him each time he raises his hand instead. Reinforcing a specific appropriate alternative behavior like this is': ('Differential reinforcement of an alternative behavior (DRA) rewards a specific, appropriate replacement behavior, here working quietly instead of calling out, while the problem behavior is not reinforced.', {
  'Extinction': 'Extinction withholds the reinforcer that kept the problem behavior going. It does not reinforce a specific replacement.',
  'DRO': 'DRO (differential reinforcement of other behavior) rewards the absence of the problem behavior for a time, not a specific alternative.',
  'DRL': 'DRL (differential reinforcement of lower rates) rewards the behavior happening less often, not a replacement behavior.',
 }),
 'A cochlear implant is excluded from the IDEA definition of assistive technology device because it is': ("IDEA's definition of an assistive technology device excludes medical devices that are surgically implanted, including cochlear implants, and their replacement. Schools still must check that the external parts of the device are working.", {
  'Too expensive for districts': 'Cost is not the reason. IDEA excludes the device because it is surgically implanted.',
  'Not useful in school': 'A cochlear implant can be very useful in school. The exclusion is about its surgical, medical nature, not its usefulness.',
  'Bought by parents': 'Who bought a device does not decide whether it fits the AT definition. The surgical implant is the reason.',
 }),
 'A student with a learning disability in reading uses text-to-speech daily. On a state math test, this accommodation is': ('Text-to-speech removes a reading barrier without changing the math skills the test measures. Many states allow it on math tests as an accommodation when the student uses it routinely in class and state policy permits it.', {
  'Never allowed on any state test': 'Many states allow text-to-speech on math tests for students who need it. Saying it is never allowed is false.',
  'A modification that changes what is measured': 'On a math test, reading the words aloud does not change the math being measured, so it is usually an accommodation, not a modification.',
  'Required for all students taking the test': 'Accommodations are for students whose IEP or 504 plan lists them. Other students do not need, and are not required to use, text-to-speech.',
 }),
 "A parent brings a doctor's letter stating her son has autism and asks that he get an IEP right away. Under IDEA, a medical diagnosis of autism": ("Schools decide IDEA eligibility using the law's educational definition of autism and their own evaluation. A doctor's diagnosis is useful information, but it is not required and does not by itself make a student eligible.", {
  'Is required for eligibility': 'IDEA does not require a medical diagnosis. The school team determines eligibility through its own evaluation.',
  'Guarantees a separate placement': 'No diagnosis guarantees a separate placement. Placement is decided by the IEP team in the least restrictive environment.',
  'Ends eligibility': 'A medical diagnosis never ends eligibility. It is simply information the team considers.',
 }),
 "A special educator works with a third grader who is discouraged when he can't finish work like his peers. Erikson's stage for elementary-school children is": ("In Erikson's theory, children of elementary-school age (about 6 to 12) face industry versus inferiority. Success with schoolwork and skills builds competence; repeated failure can lead to feelings of inferiority.", {
  'Trust versus mistrust': 'Trust versus mistrust is the first stage, in infancy, when babies learn whether caregivers meet their needs.',
  'Intimacy versus isolation': 'Intimacy versus isolation belongs to young adulthood, when people form close relationships.',
  'Identity versus role confusion': 'Identity versus role confusion belongs to adolescence, when teens explore who they are.',
 }),
 "A parent asks what caused her daughter's cerebral palsy, which was diagnosed in infancy. Cerebral palsy is caused by": ('Cerebral palsy is caused by damage to, or abnormal development of, the brain before, during or soon after birth. It is a nonprogressive disorder of movement and posture.', {
  'A progressive muscle disease': 'A progressive muscle disease describes muscular dystrophy. CP comes from the brain, and the brain damage does not worsen.',
  'A vision problem': 'CP can occur alongside vision problems, but a vision problem does not cause it.',
  'A learning disability': 'A learning disability can co-occur with CP, but it is not the cause. CP results from early brain damage.',
 }),
 'A family and a district disagree about the amount of speech services in an IEP. Both are considering mediation. Mediation under IDEA is': ('IDEA mediation must be voluntary for both sides, led by a qualified and impartial mediator, kept confidential, and paid for by the state, not the parents. If the parties reach agreement, it is written down and is legally binding and enforceable in court.', {
  'Mandatory for parents': 'Mediation cannot be required of parents, and it cannot be used to delay or deny a due process hearing.',
  'Conducted by the principal': 'The mediator must be qualified, trained and impartial. A principal is an employee of the district, so cannot serve as the mediator.',
  'Only available after a hearing': 'Mediation is available whenever a dispute arises, including before or instead of a due process hearing, not only afterward.',
 }),
 'A fourth grader often loses materials, forgets directions and drifts off, but stays seated and calm. Which ADHD presentation describes this student?': ('DSM-5 lists three ADHD presentations: predominantly inattentive, predominantly hyperactive-impulsive, and combined. A student who is mainly distractible and forgetful, without notable hyperactivity, fits the predominantly inattentive presentation.', {
  'Predominantly hyperactive-impulsive': 'The hyperactive-impulsive presentation is marked by fidgeting, restlessness and acting without thinking. This student is not hyperactive.',
  'Combined': 'The combined presentation includes both inattention and hyperactivity-impulsivity. Without hyperactivity, combined does not fit.',
  'Oppositional': 'Oppositional defiant disorder is a separate diagnosis about angry, defiant behavior. It is not one of the ADHD presentations.',
 }),
 'A student with a disability has been suspended for 10 days this year. The school wants to suspend for 5 more for similar behavior. The school must consider whether this is': ('Under IDEA, removals that total more than 10 school days in a year can be a change of placement when they form a pattern, such as similar behavior and similar lengths of removal. A change of placement brings protections, including a manifestation determination.', {
  'Allowed without question': "Once removals pass 10 days, IDEA's discipline protections apply. The school cannot simply add days without considering them.",
  'Required by law': 'IDEA does not require a further suspension. It requires the school to consider whether the extra removal changes placement.',
  'A related service': 'Related services, such as counseling or OT, help a student benefit from special education. A suspension is a disciplinary removal, not a service.',
 }),
 "A gifted student's intellectual ability is far ahead of her emotional maturity. This is called": ("Asynchronous development means a child's abilities grow at different rates across areas. A gifted student may reason like a much older child while her emotional or social maturity matches her age, which can cause frustration.", {
  'Regression': 'Regression means losing skills one had before. This student has not gone backward; her areas are simply uneven.',
  'Learned helplessness': 'Learned helplessness is giving up after repeated failure, believing effort does not matter. It does not describe uneven development.',
  'Overgeneralization': 'Overgeneralization is applying a rule too widely, such as saying "goed." It is a language or thinking error, not a developmental pattern.',
 }),
 "A new special educator is reading her professional association's ethics code. The CEC Code of Ethics commits special educators to": ("The Council for Exceptional Children's ethical principles include basing practice on evidence and data, protecting students' safety and well-being, keeping high expectations, partnering with families and taking part in professional growth.", {
  'Avoiding families': "CEC's principles call for respectful partnerships with families. Avoiding families goes against them.",
  'Avoiding professional organizations': 'CEC encourages active involvement in professional organizations and ongoing learning, not avoiding them.',
  'Using only one teaching method': 'CEC asks educators to choose evidence-based practices that fit each student, not to rely on a single method for everyone.',
 }),
 'A team is evaluating a fourth grader for a specific learning disability in reading. Along with test scores, the evaluation must include': ('IDEA requires that an evaluation for a specific learning disability include an observation of the student in the learning setting, such as the regular classroom, to document academic performance and behavior in areas of difficulty.', {
  'A full medical exam by a physician': "A physician's medical exam is not required to identify an SLD. Educational evaluation drives eligibility.",
  'An IQ test showing a score above 100': 'IDEA sets no rule that IQ must be above 100. Many states do not require an IQ-achievement gap at all.',
  'A parent interview and nothing more': 'Parent input matters, but an evaluation must use a variety of tools. A parent interview alone is far too narrow.',
 }),
 'Positively stated classroom expectations should be': ('In schoolwide PBIS (Tier 1), a small number (often three to five) of positively stated expectations are explicitly taught, practiced and acknowledged. Few clear expectations are easier for students to remember and use.', {
  'Posted but never taught': 'Expectations that are posted but never taught are rarely followed. PBIS teaches them like any academic skill.',
  'Long lists of rules': 'Long lists of rules are hard to remember and enforce. PBIS keeps expectations few and broad.',
  'Changed every day': 'Changing expectations daily confuses students. Stable, consistent expectations build predictable routines.',
 }),
 "A fifth grader's report shows a grade equivalent of 7.3 on a 5th-grade math computation test. Her mother asks what that number means. It means": ('A grade equivalent of 7.3 on a 5th-grade test means she scored about as well as a typical seventh grader would on that same fifth-grade test. It shows strong performance on fifth-grade work, not mastery of seventh-grade math.', {
  'She can do seventh-grade math independently': 'The test never tested seventh-grade skills, so the score cannot show she can do seventh-grade math on her own.',
  'She should skip ahead two grades in math': 'Grade equivalents are not placement guides. Skipping grades would need much more evidence than one score.',
  'The test result is invalid and should be ignored': 'The score is valid; it is just easy to misread. It shows she did very well on fifth-grade computation.',
 }),
 'A student with a learning disability says, "Why try? I always fail." His teacher wants to change this belief. Learned helplessness is best addressed by': ('Learned helplessness is the belief that effort does not change outcomes. Teaching specific strategies and pointing out that success came from using them (attribution retraining) shows the student that his actions make a difference.', {
  'Lowering all expectations': 'Lowering all expectations sends the message that he cannot succeed, which strengthens the helpless belief.',
  'Removing challenges entirely': 'Removing every challenge denies him chances to see that effort and strategies lead to success.',
  'Comparing students publicly': 'Public comparison embarrasses students and reinforces feelings of failure. It does not build a sense of control.',
 }),
 "A student with diabetes needs snacks, blood sugar checks and a nurse's plan but no special instruction. The appropriate plan is most likely": ("A student whose disability needs accommodations and health services, but no specially designed instruction, is usually served under a Section 504 plan. Diabetes care such as snacks, checks and a nurse's plan fits that.", {
  'An IEP under other health impairment': 'An IEP requires that the disability cause a need for specially designed instruction. This student needs health supports, not special instruction.',
  'A BIP': 'A behavior intervention plan addresses problem behavior. Nothing in the situation describes a behavior concern.',
  'No plan': 'The student does need supports at school, so having no plan would leave his health needs unmet and risk discrimination.',
 }),
 'A team reviews the continuum of placements for a student with significant needs. Which is the most restrictive placement on the continuum?': ('On the IDEA continuum, placements move from general education toward separate settings. Residential facilities, along with home or hospital instruction, are the most restrictive because the student is removed from the regular school entirely.', {
  'Resource room': 'A resource room pulls the student out for part of the day, but he still spends most of the day in a regular school setting.',
  'General education with co-teaching': 'General education with co-teaching keeps the student in the regular class with two teachers, which is much less restrictive.',
  'General education with consultation': 'General education with consultation is the least restrictive option listed, because the student receives only indirect support.',
 }),
 "A student with autism now waits for a teacher's verbal prompt before starting every task. To reduce prompt dependence, a teacher should": ('Prompt dependence develops when prompts stay in place too long. Planning from the start to fade prompts systematically, for example with most-to-least or least-to-most hierarchies or time delay, moves the student toward independence.', {
  'Never prompt': 'Prompts are a powerful teaching tool for new skills. Avoiding them entirely can lead to errors and frustration.',
  'Always use full physical prompts': 'Full physical prompts are the most intrusive. Using them all the time keeps the student relying on adult help.',
  'Prompt more over time': 'Adding more prompts over time does the opposite of fading and makes dependence worse.',
 }),
 'A team discusses grading for a student who is working on different, simpler goals than her classmates. Grading a student on a different, lower-level standard than classmates is a': ('Holding a student to a different, lower-level standard changes what the student is expected to learn, so it is a modification. Accommodations change how a student learns or shows learning but keep the same standard.', {
  'Accommodation': 'Accommodations, such as extra time, keep the grade-level standard the same. Lowering the standard is not an accommodation.',
  'Related service': 'Related services are supports such as speech, OT or counseling that help a student benefit from instruction. Grading standards are not a related service.',
  'Setting change': 'A setting change alters where a student works, such as a small group room. It does not change the grading standard.',
 }),
 "A teacher keeps samples of a student's writing from September to May to show growth. This is": ("Portfolio assessment collects samples of a student's work over time, such as writing from September to May, to show growth and progress toward goals in an authentic way.", {
  'Screening': 'Screening is a brief, broad check to flag students at risk. A year of writing samples is not a screener.',
  'Norm-referenced testing': 'Norm-referenced tests compare a student with a national sample. A portfolio compares the student with his own earlier work.',
  'An IQ test': 'An IQ test is a standardized measure of cognitive ability given by a psychologist. Work samples are classroom evidence of learning.',
 }),
 "A teacher completes a behavior rating scale on a student, where high scores show concern. The student's T-score is 72. This score is": ('T-scores have a mean of 50 and a standard deviation of 10. A score of 72 is more than two standard deviations above the mean (70), and on a scale where high scores show concern, that is usually in the clinically significant range.', {
  "In the average range for the student's age": 'The average range on T-scores is about 40 to 60. A 72 is well above that range.',
  'Below average compared with peers': 'On this scale, higher scores show more concern. A 72 is far above, not below, the average of peers.',
  'Invalid, since the scale only goes to 70': 'T-scores can go above 70. Scores above 70 are exactly the ones flagged as clinically significant.',
 }),
 'Which is a properly written postsecondary goal?': ('A postsecondary goal names a measurable outcome the student will reach after leaving high school, in education or training, employment, or independent living. "After high school, Jon will work full time as a mechanic\'s helper" names such an outcome.', {
  'Jon will take a career class in the 11th grade this year': 'Taking a career class in 11th grade is a transition activity or course of study, not an outcome after high school.',
  'Jon will improve his job skills over the next school year': '"Improve his job skills" is vague and happens during school. A postsecondary goal names a measurable result after graduation.',
  'Jon will attend his IEP meeting and share his interests': 'Attending his IEP meeting is a valuable self-advocacy activity during school. It is not an outcome after high school.',
 }),
 'A student solves math facts correctly but slowly. The most appropriate instruction is': ('In the instructional hierarchy, a student who is accurate but slow has moved past acquisition and needs to build fluency. Short, frequent practice, such as timed drills or flashcards, makes correct answers faster and more automatic.', {
  'Reteaching the concept of addition': 'Her correct answers show she already understands addition. Reteaching the concept would waste time she needs for fluency.',
  'Removing math facts': 'Math facts stay important because fluent recall frees attention for harder problems. Removing them would leave a gap.',
  'Moving to new skills immediately': 'Moving on before facts are fluent can make later skills, such as multi-digit work, slow and error prone.',
 }),
 'An infant in an early intervention program searches for a toy after it is hidden under a blanket. The child has developed': ('Object permanence is the understanding that objects still exist when out of sight. Piaget placed its development in the sensorimotor stage, roughly the first two years of life.', {
  'Conservation': 'Conservation is knowing that an amount stays the same when its shape changes, which develops in the concrete operational stage.',
  'Abstract reasoning': 'Abstract reasoning about hypothetical ideas develops in the formal operational stage, in adolescence.',
  'Theory of mind': 'Theory of mind is understanding that other people have their own thoughts and beliefs, usually around age 4. Searching for a hidden toy is about objects.',
 }),
 "A third grader is reading below grade level, and the teacher wants to know exactly which phonics patterns he hasn't mastered. An in-depth assessment for this purpose is": ('A diagnostic assessment is an in-depth tool used to pinpoint specific skill gaps, such as which phonics patterns a student has not mastered, so teaching can target them.', {
  'Screening': 'Screening is quick and broad, used to flag students at risk. It does not break skills down pattern by pattern.',
  'Summative': 'Summative assessment checks learning at the end of a unit or year. It does not usually pinpoint specific phonics gaps.',
  'Norm-referenced': 'Norm-referenced tests compare a student with peers. They rank performance rather than showing which patterns are missing.',
 }),
 'A sixth grader was found eligible for special education in third grade. His parents ask how often he must be fully reevaluated. A reevaluation must occur at least every': ('IDEA requires a reevaluation at least once every three years unless the parent and the district agree it is unnecessary. A reevaluation also cannot happen more than once a year unless both agree.', {
  'Year, without exception': 'IDEA does not require yearly reevaluation; in fact, it limits reevaluations to once a year unless both sides agree. The IEP, not the evaluation, is reviewed yearly.',
  'Two years, by federal law': 'Federal law sets three years, not two, as the maximum time between reevaluations.',
  'Five years, under most state plans': 'IDEA sets three years as the maximum. States cannot stretch it to five years.',
 }),
 "A teacher interprets a family's disagreement with the IEP team as denial. This is a concern because": ('Families are equal members of the IEP team. Labeling disagreement as "denial" dismisses their knowledge and concerns, harms trust and can lead to decisions without real family input. Disagreement may point to valid issues worth hearing.', {
  'Families never disagree with schools': 'Families often disagree with schools, and that is their right under IDEA. The statement is simply false.',
  'It is required by IDEA': 'IDEA does not require labeling families. It requires meaningful parent participation in decisions.',
  'It speeds up the meeting': "Even if it shortened a meeting, ignoring families' views would be a serious problem, not a benefit.",
 }),
 "A student with an IEP has made strong progress, and her parents want to end special education. Before ending a student's eligibility because she no longer needs services, the district must generally": ('Under IDEA, a district must reevaluate a student before deciding she is no longer eligible. The exceptions are graduation with a regular diploma or aging out of eligibility, which need a summary of performance instead.', {
  'Simply stop services': "Stopping services without a reevaluation would violate IDEA's procedures for ending eligibility.",
  'Wait until graduation': 'Eligibility can end before graduation if a reevaluation shows the student no longer needs special education.',
  'Get a court order': 'No court order is needed. The team ends eligibility through a reevaluation with proper notice.',
 }),
 'In a manifestation determination, the team asks whether the conduct was caused by or directly and substantially related to the disability, or': ("In a manifestation determination, the team asks two questions: was the conduct caused by, or directly and substantially related to, the disability, and was it the direct result of the school's failure to implement the IEP? A yes to either means it is a manifestation.", {
  'Whether the parent attended the meeting': 'Parents must be invited, but whether a parent attended is not one of the two questions the team answers.',
  'Whether the student apologized': 'An apology may matter for school climate, but it is not part of the legal test.',
  'Whether the student passed classes': 'Passing classes is not part of the test. The questions focus on the disability and IEP implementation.',
 }),
 'A student has difficulty understanding directions and formulating sentences, though her speech sounds are clear. This suggests': ('A language disorder affects understanding language (receptive) or putting thoughts into words and sentences (expressive). Trouble following directions and forming sentences, with clear speech sounds, points to a language disorder.', {
  'An articulation disorder': 'An articulation disorder affects producing speech sounds. Her sounds are clear, so articulation is not the issue.',
  'Stuttering': 'Stuttering is a fluency disorder with repetitions or blocks. No disfluency is described here.',
  'A hearing impairment only': 'A hearing loss could affect language, but nothing here shows a hearing problem, and the pattern fits a language disorder. Hearing would be checked, not assumed.',
 }),
 'A teacher wants to report a student\'s "average percentile" across four subtests by adding the percentiles and dividing by four. Why is this a mistake?': ('Percentiles are ranks, not equal-interval units. The distance between the 50th and 60th percentiles is much smaller in raw score terms than between the 90th and 99th. Averaging them gives a misleading result; standard scores should be used instead.', {
  'Percentiles are usually calculated wrong': 'Percentile ranks from a standardized test are accurate. The problem is the math done with them.',
  'Percentiles are too small to add together': 'Percentiles can be large numbers. The problem is that their units are unequal, not their size.',
  "Percentiles are confidential and can't be shared": 'Scores can be shared with the right people. Confidentiality is not why averaging them is wrong.',
 }),
 'A kindergarten teacher plans a short daily routine to build early reading skills. Which activity builds phonemic awareness?': ('Phonemic awareness is the ability to hear and work with individual sounds in spoken words. It is oral, with no letters involved, so saying the separate sounds /m/ /a/ /t/ out loud builds it.', {
  'Matching letters to sounds on cards': 'Matching letters to sounds connects print to speech, which is phonics, not phonemic awareness.',
  'Reading a decodable book': 'Reading a decodable book practices phonics and fluency with printed words.',
  'Copying spelling words': 'Copying spelling words practices spelling and handwriting with print, not the oral sound skills of phonemic awareness.',
 }),
 'A special educator is designing a new unit on money skills for her students. Backward design begins with': ("In Wiggins and McTighe's backward design, teachers first identify the desired results (goals and understandings), then decide what evidence will show learning, and only then plan the learning activities.", {
  'Activities': 'Activities come last in backward design, after goals and assessment evidence are set.',
  'Seating charts': 'Seating charts are classroom management details, not a stage of backward design.',
  'Textbook chapters': 'Starting with textbook chapters lets materials drive planning, which backward design is meant to avoid.',
 }),
 "Two co-teachers notice that a few students missed key ideas from yesterday's lesson. In co-teaching, the model in which one teacher works with a small group for reteaching while the other teaches the rest is": ('In alternative teaching, one teacher takes a small group for a specific purpose, such as reteaching or enrichment, while the other teacher works with the larger group.', {
  'Station teaching': 'Station teaching divides content into stations that groups rotate through, with each teacher leading one.',
  'Parallel teaching': 'Parallel teaching splits the class into two similar groups, and each teacher teaches the same lesson to one half.',
  'Team teaching': 'Team teaching has both teachers delivering one lesson to the whole class together.',
 }),
 'A teacher of students with visual impairments teaches the expanded core curriculum, which includes': ('The expanded core curriculum covers skills sighted students usually learn incidentally by watching, such as braille, orientation and mobility, assistive technology, independent living, social interaction, career education and self-determination.', {
  'Braille reading and nothing else': 'Braille is one part of the expanded core curriculum, which also includes O&M, technology, daily living and more.',
  'Calculus and advanced math': 'Advanced math belongs to the general curriculum. The expanded core curriculum covers disability-specific skills.',
  'Sign language': 'Sign language is used by many people who are Deaf. It is not part of the expanded core curriculum for visual impairment.',
 }),
 'An English learner is referred for a reading disability after one year in U.S. schools. The team should first consider': ('For an English learner, the team must first rule out lack of English proficiency and lack of appropriate instruction as the cause. Comparing her with "true peers" (students with similar language background and schooling) helps tell language acquisition from a disability.', {
  'Immediate placement in special education': 'Placing her before ruling out language and schooling factors risks misidentifying a normal stage of learning English as a disability.',
  'Retention in her grade': 'Retention does not address the reason for her difficulty, and research shows it usually does not help.',
  'An IQ test in English only': 'An IQ test given only in English would mostly measure her English, not her ability, which makes it biased.',
 }),
 'A teacher studying special education law reads about a California case on testing and placement. Larry P. v. Riles addressed': ("Larry P. v. Riles (1979) found that California's use of certain IQ tests to place Black students in classes for students with intellectual disabilities was racially discriminatory, leading to limits on such testing.", {
  'Private schools': 'The case was about IQ testing bias in public school placement, not private schools.',
  'Speech therapy': 'The case did not address speech therapy. It addressed biased IQ tests for special education placement.',
  'Gifted education': 'The case concerned placement in classes for intellectual disability, not gifted education.',
 }),
 'The ADA extended disability protections to': ('The ADA (1990) extended disability rights beyond federally funded programs to employment, state and local government services, public accommodations such as stores and restaurants, transportation and telecommunications.', {
  'Federal agencies and contractors that receive federal funds': 'Section 504 covers programs that receive federal money. The ADA went further, reaching private businesses and governments regardless of federal funding.',
  'Employers with 500 or more workers and federal offices': 'ADA employment rules apply to employers with 15 or more workers, not 500.',
  'Public schools and colleges, but not private businesses': 'Title III of the ADA covers many private businesses, so the ADA is not limited to schools and colleges.',
 }),
 'The first step of a functional behavioral assessment is to': ('A functional behavioral assessment starts by defining the target behavior in observable, measurable terms. A clear operational definition lets everyone collect consistent data on the same behavior.', {
  'Write a behavior intervention plan': 'The behavior intervention plan is written after the FBA identifies the function of the behavior.',
  'Suspend the student': 'Suspension is a disciplinary action, not a step in the assessment process.',
  'Choose a reinforcer': "Choosing reinforcers comes later, when the plan is designed to match the behavior's function.",
 }),
 'An IEP team discusses services a student needs to benefit from special education. Which is a related service under IDEA?': ('IDEA lists occupational therapy as a related service, along with speech-language services, physical therapy, counseling, transportation and others that help a child benefit from special education.', {
  'Private tutoring': "Private tutoring is not one of IDEA's related services. Academic help is provided as part of special education itself.",
  'Summer camp': 'Summer camp is not a related service. Extended school year services are a separate, IEP-based decision.',
  'A personal car': 'Transportation can be a related service, but IDEA does not provide a personal car.',
 }),
 "A parent asks whether her son's diagnosis is one of the IDEA categories. Which of these is NOT one of the 13 IDEA disability categories?": ("ADHD is not one of IDEA's 13 categories. A student with ADHD who needs special education is usually served under other health impairment, or sometimes another category such as SLD.", {
  'Other health impairment': "Other health impairment is one of IDEA's 13 categories and is where ADHD is often served.",
  'Traumatic brain injury': "Traumatic brain injury is one of IDEA's 13 categories.",
  'Deaf-blindness': "Deaf-blindness is one of IDEA's 13 categories.",
 }),
 'Parents move their son to a private school after a dispute and ask the district to pay. Parents may be reimbursed for a private school placement when': ('Under Burlington (1985), Carter (1993) and Forest Grove (2009), parents can be reimbursed for a private placement when the district failed to offer FAPE and the private placement is appropriate. Courts can also weigh equitable factors such as notice.', {
  'They prefer private school': 'Preference alone is not enough. Parents must show the district failed to offer FAPE.',
  'The private school is cheaper': 'Cost is not the legal test. Reimbursement depends on whether FAPE was denied and the private placement is appropriate.',
  'The student is gifted': 'Giftedness is not an IDEA category, and it does not by itself support reimbursement.',
 }),
 'A district wants to serve a young child with delays in several areas without naming a specific disability. The optional IDEA category of developmental delay may be used for children ages': ('IDEA lets states use developmental delay for children ages 3 through 9, or a subset of that range, who show delays in physical, cognitive, communication, social-emotional or adaptive development.', {
  'Birth to 2': 'Infants and toddlers from birth to age 2 are served under Part C, which has its own eligibility rules.',
  '5 through 12': "IDEA's age range for developmental delay is 3 through 9, not 5 through 12.",
  'Any age': 'The category has a set age range; it cannot be used at any age.',
 }),
 'A kindergarten teacher checks whether each student can identify all 26 letter sounds. A test like this is': ('A criterion-referenced assessment compares performance with a defined set of skills, such as all 26 letter sounds. It shows which skills are mastered, not how the student ranks among peers.', {
  'Norm-referenced': 'A norm-referenced test compares a student with a national sample. This check looks only at which sounds she knows.',
  'An IQ test': 'An IQ test measures general cognitive ability. Checking letter sounds is a skill check.',
  'Dynamic assessment': 'Dynamic assessment includes teaching during the test to see how a student learns. No teaching happens in this check.',
 }),
 "A team reviews a student's records and finds a diagnosis of Fragile X syndrome. A new aide asks what that is. Fragile X syndrome is a": ('Fragile X syndrome is the most common inherited cause of intellectual disability. It is caused by a change in a gene on the X chromosome, so it usually affects males more severely than females.', {
  'A vision impairment': 'Fragile X is a genetic condition affecting development and learning, not a vision impairment.',
  'Caused by a head injury': 'Fragile X is inherited, not caused by a head injury. An injury could cause a traumatic brain injury instead.',
  'A form of ADHD': 'Attention problems are common in Fragile X, but it is a genetic syndrome, not a form of ADHD.',
 }),
 'Just before her class lines up for lunch, a teacher reminds students to walk quietly in the hall. Giving a reminder like this before the behavior is expected is': ('Precorrection is a proactive strategy: the teacher reminds students of the expected behavior just before a situation where errors are likely, such as lining up. It prevents problems before they happen.', {
  'Punishment': 'Punishment adds or removes something after a behavior to reduce it. A reminder before lining up comes first, not after.',
  'Negative reinforcement': 'Negative reinforcement removes something unpleasant after a behavior to increase it. A reminder removes nothing.',
  'Extinction': 'Extinction withholds the reinforcer that maintained a behavior. A reminder before lining up is not extinction.',
 }),
 'A child is not combining two words by age 2 and a half and uses few single words. This most suggests': ('Most children combine two words by about 18 to 24 months and use dozens of words by age 2. A child of two and a half who does not combine words and has few single words is behind those milestones, so a speech-language screening is warranted.', {
  'Typical development for age': 'By two and a half, most children use many words and short phrases. This child is clearly below typical milestones.',
  'An early sign of giftedness': 'Nothing here suggests giftedness. Late talking with few words is a reason to screen for a delay, not a sign of advanced ability.',
  'A delay in motor skills': 'Combining words and vocabulary size are language milestones. Nothing in the description is about movement or motor skills.',
 }),
 'A special educator is planning an explicit lesson on a new math procedure. Which explicit instruction sequence is correct?': ('Explicit instruction follows a gradual release: the teacher models the skill (I do), then guides students as they practice with support (we do), then students practice on their own (you do). Modeling first prevents students from practicing errors.', {
  'Independent practice, model, guided practice': 'Starting with independent practice asks students to use a skill they have not yet seen modeled, which invites errors.',
  'Guided practice, independent practice, model': 'Modeling must come first. Guided practice before any demonstration leaves students without a clear example to follow.',
  'Independent practice only': 'Independent practice alone skips modeling and guided practice, which are the heart of explicit instruction.',
 }),
 'Two co-teachers set up three groups, and students move between them during the period. In which co-teaching model do students rotate among groups taught by each teacher?': ('In station teaching, the lesson is split into parts at different stations. Small groups rotate through them, and each teacher leads a station, so every student works with both teachers.', {
  'Parallel teaching': 'In parallel teaching, the class is split into two groups, and each group stays with one teacher for the same lesson. There is no rotation.',
  'Team teaching': 'In team teaching, both teachers deliver one lesson to the whole class together. Students do not rotate.',
  'One teach, one observe': 'In one teach, one observe, one teacher leads the whole class while the other collects data. There are no rotating groups.',
 }),
 'In September, every first grader in a school takes a short reading screener. The principal asks what the results will be used for. The screener is used to': ('A universal screener is a brief test given to all students to flag those who may be at risk for reading difficulty. Flagged students then get closer monitoring or further assessment; the screener itself does not diagnose.', {
  'Decide special education eligibility': 'A screener is too brief to decide eligibility. Eligibility needs a full, individual evaluation with parent consent.',
  'Assign report card grades': 'Screening data are used to guide support, not to give report card grades.',
  'Rate teacher performance': 'Screeners measure student risk, not teacher quality, and are not meant for teacher evaluations.',
 }),
 'A team wants to find a student eligible based on one low IQ score alone. The team leader objects. Under IDEA, eligibility may not be based on': ('IDEA forbids using any single measure or assessment as the sole criterion for deciding eligibility or the right program. The team must use a variety of tools and sources, including parent information and observations.', {
  'Multiple measures from several sources': 'Using multiple measures from several sources is exactly what IDEA requires, so it is allowed.',
  'Information provided by the parents': 'Information from parents is a required part of the evaluation, not a forbidden basis.',
  'Observations in the classroom': 'Classroom observations are a valuable, and for SLD a required, source of evaluation data.',
 }),
 "A parent signs consent for her son's initial special education evaluation on March 1. Under IDEA, a district has 60 days to complete an initial evaluation counting from": ("IDEA requires the initial evaluation to be completed within 60 days of receiving parental consent for it, or within the state's own timeline if the state sets one.", {
  'The referral date': 'The clock starts when the district receives consent, not on the referral date.',
  'The IEP meeting': 'The IEP meeting comes after the evaluation, so it cannot start the evaluation clock.',
  'The first day of school': 'The timeline is tied to parental consent, not the start of the school year.',
 }),
 "Offering students a choice between a written report, a video and a model to show learning applies UDL's principle of": ("UDL's principle of action and expression gives learners options for how they show what they know, such as writing, video or a model. Choice of product is a classic example.", {
  'Engagement of learners': 'Engagement is about interest, motivation and persistence (the why of learning). Choosing how to show learning is action and expression.',
  'Representation of content': 'Representation is about how content is presented to learners, such as text, audio or visuals. This choice concerns how students respond.',
  'Assessment of learning': "Assessment is not one of UDL's three principles, which are engagement, representation, and action and expression.",
 }),
 'A team is assessing a recent immigrant whose test scores may reflect limited schooling. They test, teach a skill briefly, then retest. Dynamic assessment is especially useful for': ('Dynamic assessment uses a test, teach, retest approach to see how quickly a student learns with support. It reduces bias from limited prior schooling or exposure, so it suits diverse learners, such as recent immigrants.', {
  'Ranking students against national norms': "Ranking students against national norms is what norm-referenced tests do. Dynamic assessment looks at an individual's learning potential.",
  'Assigning grades for a marking period': 'Dynamic assessment is a diagnostic tool, not a way to give marking-period grades.',
  "Screening students' vision": 'Vision screening checks eyesight. Dynamic assessment looks at learning and responsiveness to teaching.',
 }),
 'A student earns a standard score of 115 on a test with a mean of 100 and standard deviation of 15. A standard score of 115 is about the': ('On a scale with a mean of 100 and SD of 15, a score of 115 is one standard deviation above the mean. About 34 percent of scores lie between the mean and +1 SD, so 50 + 34 puts the score at about the 84th percentile.', {
  '50th percentile': 'The 50th percentile is the mean, a score of 100. A 115 is one SD higher.',
  '98th percentile': 'About the 98th percentile is two SDs above the mean, a score of 130.',
  '16th percentile': 'About the 16th percentile is one SD below the mean, a score of 85.',
 }),
 'A student with social anxiety knows how to ask peers to play but rarely does so at recess. This is': ('A performance deficit means the student has the skill but does not use it, here because of anxiety. A skill deficit means the student has not learned the skill. The difference guides the intervention: motivation and support versus direct teaching.', {
  'A skill deficit': 'A skill deficit means the student does not know how to do it. This student knows how to ask but rarely does.',
  'A learning disability': 'A learning disability affects academic skills such as reading or math. This is a social behavior problem tied to anxiety.',
  'A language disorder': 'A language disorder affects understanding or using language. The student is able to ask; anxiety stops her.',
 }),
 'The section of the IEP that describes how the disability affects involvement in the general curriculum is the': ("The present levels of academic achievement and functional performance (PLAAFP) must describe how the disability affects the child's involvement and progress in the general education curriculum. It is the baseline for goals.", {
  'Transition plan': "The transition plan covers postsecondary goals and services, starting by age 16. It does not describe the disability's effect on the curriculum.",
  'Behavior plan': 'A behavior intervention plan addresses specific problem behaviors. It is not where the effect on the curriculum is described.',
  'Prior written notice': 'Prior written notice explains a decision the district proposes or refuses. It is a separate notice, not part of present levels.',
 }),
 'A district assigns a full-time one-to-one aide to every student with significant needs. Research warns that heavy reliance on one-to-one paraprofessionals can': ("Research on one-to-one paraprofessionals shows that constant adult proximity can reduce peer interaction, create dependence on the adult and sometimes separate the student from the teacher's instruction. Teams should plan for fading and independence.", {
  'Always improve outcomes': 'Research does not show automatic gains; it warns of risks such as dependence and isolation when paras are relied on heavily.',
  'Eliminate the need for IEPs': 'A paraprofessional is a support written into an IEP. It does not remove the need for the IEP itself.',
  'Replace teachers': "Paraprofessionals work under a teacher's direction. They do not replace the certified teacher's role in instruction.",
 }),
 'A principal asks whether students with disabilities must take the state tests. ESSA requires states to': ('ESSA (2015) requires states to test students in grades 3 to 8 and once in high school in reading and math, include students with disabilities in those assessments (with accommodations or alternate tests as needed), and report their results as a subgroup.', {
  'Exempt students with disabilities from testing': 'ESSA requires students with disabilities to take part in state assessments. It does not exempt them.',
  'Test only in high school': 'Testing covers grades 3 through 8 and once in high school, not only high school.',
  'End special education': 'ESSA is the main K-12 education law. It works alongside IDEA and does not end special education.',
 }),
 'A team is evaluating a student for intellectual disability and has her IQ scores. Intellectual disability requires deficits in intellectual functioning and in': ('Intellectual disability requires significant limits in intellectual functioning and in adaptive behavior (conceptual, social and practical skills), with onset during the developmental period.', {
  'Reading only': 'Adaptive behavior covers many daily skills, such as communication, self-care and social skills. It is not limited to reading.',
  'Vision': 'Vision is not part of the definition of intellectual disability.',
  'Motor skills only': 'Motor skills may be affected, but the second criterion is adaptive behavior across conceptual, social and practical areas.',
 }),
 "Two paraprofessionals count a student's call-outs during the same lesson. Their counts are 14 and 15. This shows": ('When two observers record the same behavior and get similar counts (14 and 15), that agreement is interobserver reliability. High agreement shows the behavior definition and data are dependable.', {
  'Content validity of the items': "Content validity is about whether a test's items cover the content it should. It is not about two observers agreeing.",
  'Predictive validity of the measure': 'Predictive validity is about how well a measure forecasts later outcomes. Agreement on call-outs says nothing about prediction.',
  'Bias in how one rater scores': 'Close agreement between observers suggests consistent scoring, which is the opposite of one rater being biased.',
 }),
 "A parent writes to the school asking to see her daughter's special education records. Under IDEA, a district must respond to a parent's request to review records within no more than": ("IDEA requires districts to let parents inspect and review their child's records without unnecessary delay, before any IEP meeting or hearing, and in no case more than 45 days after the request.", {
  '10 days': "IDEA's outer limit is 45 days, not 10, though districts should respond sooner when possible.",
  '30 days': 'IDEA allows up to 45 days, not 30. (FERPA also uses 45 days.)',
  'One year': 'A year would be far too long. The limit is 45 days, and sooner before a meeting or hearing.',
 }),
 "A school uses a test that gives consistent scores but doesn't measure the skill it claims to. Which statement is true?": ('Reliability is consistency; validity is whether a test measures what it claims for its intended use. A test can give consistent scores and still measure the wrong thing, so it can be reliable without being valid.', {
  'A test can be valid without being reliable': 'A test cannot be valid if its scores are inconsistent. Reliability is necessary, though not enough, for validity.',
  'Reliability and validity are the same': 'Reliability and validity are different qualities: one is consistency, the other is accuracy for a purpose.',
  'Validity does not depend on use': 'Validity is judged for a specific use. A test valid for one purpose may not be valid for another.',
 }),
 'A student reads words slowly and inaccurately but understands well when text is read aloud. This profile most suggests': ('Slow, inaccurate word reading with strong listening comprehension is the classic profile of dyslexia. The problem is decoding print, not understanding language.', {
  'Intellectual disability': 'Strong listening comprehension makes intellectual disability unlikely, since ID affects understanding across areas.',
  'A language comprehension disorder': 'A language comprehension disorder would affect understanding spoken text too. This student understands well when text is read aloud.',
  'A hearing impairment': 'The student understands spoken text well, so a hearing impairment does not explain the reading problem.',
 }),
 'At an IEP meeting, a parent looks confused as the psychologist reads off standard scores and subtest names. When explaining results, the teacher should': ("Families understand results best when educators use plain language, start with the child's strengths, and connect each result to what will be taught and how. Jargon and bare scores confuse parents and shut them out of decisions.", {
  'Use technical terms so the report sounds precise': 'Technical terms make results harder for families to follow. Precision should come with plain explanations.',
  'Send home the score sheet without discussion': 'Score sheets without discussion leave families to interpret numbers alone, which can confuse or alarm them.',
  "Avoid discussing the child's needs": "Families need to hear about their child's needs to take part in planning. Avoiding them undermines the partnership.",
 }),
 'A team wants detailed data on how often a student is off task during whole-group lessons. Which co-teaching model is best for collecting focused data on student behavior during a lesson?': ("In one teach, one observe, one teacher leads the lesson while the other watches and records data, such as a student's behavior. It is the model designed for focused data collection.", {
  'Team teaching': 'In team teaching, both teachers lead instruction together, leaving neither free to observe closely.',
  'Station teaching': 'In station teaching, both teachers lead a station, so neither is free to collect focused data.',
  'Parallel teaching': 'In parallel teaching, each teacher teaches half the class, so neither can observe closely.',
 }),
 "A student with autism interprets It's raining cats and dogs literally. This reflects difficulty with": ('Understanding idioms such as "raining cats and dogs" requires nonliteral (figurative) language and pragmatic skills, using context to work out meaning. Many autistic students interpret such phrases literally.', {
  'Phonology and speech sounds': 'Phonology is about speech sounds. Taking an idiom literally is a problem with meaning, not sounds.',
  'Motor planning for speech': 'Motor planning for speech, as in apraxia, affects producing words. The student said nothing wrong; he understood the phrase literally.',
  'Vision and visual tracking': 'Vision and visual tracking concern seeing and following print. The idiom was understood literally, which is a language issue.',
 }),
 "A teacher graphs a student's weekly fluency scores. When she switches to a new intervention, she draws a vertical line on the graph. This line is a": ('On a single-subject graph, a phase change line is a vertical line drawn where the intervention changes. It separates the data before and after the change so the team can compare them.', {
  'Trend line of actual growth': 'A trend line runs through the data points to show the rate of growth. It is not vertical.',
  'Aimline toward the goal': 'The aimline connects baseline to the goal. It slopes across the graph rather than marking a change.',
  'Baseline before teaching': 'Baseline is the data collected before intervention begins. The vertical line marks a change in instruction, not the baseline itself.',
 }),
 'Which goal component is missing in: Given 20 sight words, Ava will read them aloud by June?': ('A measurable goal needs a condition, a behavior, a criterion and a timeline. "Given 20 sight words" (condition), "read them aloud" (behavior) and "by June" (timeline) are present, but no criterion says how many words or what accuracy shows mastery.', {
  'Condition (given 20 words)': 'The condition is stated: "Given 20 sight words."',
  'Behavior (read them aloud)': 'The behavior is stated: "read them aloud."',
  'Timeline (by June)': 'The timeline is stated: "by June."',
 }),
 "A parent asks what rights she has to her child's school records. FERPA gives parents the right to": ("FERPA gives parents the right to inspect and review their child's education records, ask for corrections, and limit disclosure of those records without consent. Rights pass to the student at age 18 or college entry.", {
  "Choose their child's teacher": "FERPA concerns education records. It does not let parents choose their child's teacher.",
  'Set the school budget': 'School budgets are set by boards and districts. FERPA has nothing to do with budgets.',
  'Select tests': 'FERPA does not let parents choose tests. Its rights concern access to and privacy of records.',
 }),
 "A third grader's correct digits per minute rise by 0.5 each week, while his peers gain 1.5 per week. The team meets to review the data. This suggests": ("The student's weekly growth (0.5 digits) is one-third of his peers' (1.5), so the gap is widening. In an RTI or MTSS model, that signals an inadequate response, and the team should intensify or change the intervention.", {
  'Adequate response to the current intervention': 'Growth far below peers shows the current intervention is not working well enough. It is not an adequate response.',
  'A broken or invalid measure': 'Nothing suggests the measure is broken. Consistent weekly data show a real, slow growth pattern.',
  'A sign of giftedness in math': 'Slow growth relative to peers is the opposite of the pattern that would suggest giftedness.',
 }),
 'A student hits peers often. The teacher reinforces him at the end of each 10-minute interval with no hitting. This is': ('Differential reinforcement of other behavior (DRO) gives reinforcement when the problem behavior does not occur during a set interval, here 10 minutes with no hitting.', {
  'DRI': 'DRI reinforces a behavior that cannot happen at the same time as the problem behavior, such as keeping hands in pockets. It names a specific incompatible behavior.',
  'DRA': 'DRA reinforces a specific appropriate replacement behavior. Here the reinforcement depends only on hitting not occurring.',
  'DRL': 'DRL reinforces lower rates of a behavior that is acceptable in small amounts. Hitting is not acceptable at any rate.',
 }),
 'A 19-year-old with an IEP is about to graduate. His parents ask what happens to his services. Graduating with a regular high school diploma': ("Graduation with a regular high school diploma ends a student's eligibility under IDEA. A certificate of completion or other non-regular credential does not end eligibility, which can continue until the state's age limit.", {
  'Has no effect on IDEA eligibility': 'A regular diploma does affect eligibility: it ends IDEA services.',
  'Extends services to age 26': 'IDEA does not extend services to age 26. Eligibility ends with a regular diploma or at the state age limit, usually 21 or 22.',
  'Requires reevaluation first': 'No reevaluation is needed for graduation with a regular diploma. The district must give a summary of performance instead.',
 }),
 'A student with a writing disability is allowed to answer test questions orally. Allowing a student to answer orally instead of in writing is a': ('A response accommodation changes how a student answers or shows learning, such as answering orally instead of writing. The content and standard stay the same.', {
  'Presentation accommodation': 'Presentation accommodations change how information is given to the student, such as read-aloud or large print.',
  'Timing accommodation': 'Timing accommodations change how long the student has, such as extended time or breaks.',
  'Modification': 'A modification changes what is measured or expected. Answering orally keeps the same content.',
 }),
 'Significant disproportionality refers to': ('Significant disproportionality is when students of a racial or ethnic group are identified, placed or disciplined in special education at markedly higher or lower rates than others. IDEA requires states to monitor it and districts to address it.', {
  'Equal identification across groups': 'Equal identification across groups is the opposite of disproportionality.',
  'The size of classes': 'Class size is not what the term refers to. It concerns how groups are represented in special education.',
  'Shortages of teachers': 'Teacher shortages are a different issue. The term concerns over- or underrepresentation of student groups.',
 }),
 'A team is considering the emotional disturbance category for a student who has seemed deeply unhappy for most of the year. Which is one of the IDEA characteristics?': ('IDEA lists five characteristics of emotional disturbance, including "a general pervasive mood of unhappiness or depression." The characteristic must last a long time, be marked, and adversely affect educational performance.', {
  'A low IQ score': 'A low IQ score is related to intellectual disability. It is not one of the emotional disturbance characteristics; in fact, ED requires that problems are not explained by intellectual factors.',
  'Poor handwriting': 'Poor handwriting may relate to dysgraphia or motor issues. It is not one of the ED characteristics.',
  'Speaking a language other than English': 'Speaking another language is not a disability characteristic of any kind.',
 }),
 "A psychologist reports a student's behavior rating as a T-score of 70. T-scores have a mean of": ('T-scores are standard scores with a mean of 50 and a standard deviation of 10. They are common on behavior and personality rating scales.', {
  '10': 'Ten is the standard deviation of T-scores, not the mean.',
  '0': 'Zero is the mean of z-scores, not T-scores.',
  '100': 'One hundred is the mean of standard scores used on IQ and achievement tests.',
 }),
 "A parent files a state complaint saying the district hasn't provided IEP services. A state complaint alleging an IDEA violation must generally be resolved within": ('Under IDEA, a state education agency must resolve a written state complaint within 60 calendar days, with extensions allowed only in exceptional circumstances or when the parties agree to mediation.', {
  '10 days': 'Ten days is too short. IDEA sets 60 days for state complaints.',
  'One year': 'One year is the limit for filing a complaint about a violation, not for resolving it. Resolution must come within 60 days.',
  'Two years': 'Two years is the usual window for filing a due process complaint, not the time to resolve a state complaint.',
 }),
 'A report says a student scored at the 25th percentile compared with same-age peers nationwide. Reporting scores this way is typical of': ('Norm-referenced tests compare a student with a norm group of same-age or same-grade peers. Reporting a percentile, such as the 25th, shows where the student ranks in that group.', {
  'Criterion-referenced tests': 'Criterion-referenced tests compare performance with a set standard or skill list, not with peers.',
  'Checklists': 'Checklists track whether specific skills or behaviors are present. They do not produce percentile ranks.',
  'Portfolios': 'Portfolios show collections of student work over time, not ranks against peers.',
 }),
 'A teacher has a second grader read a passage aloud for one minute as a weekly check. Oral reading fluency is measured as': ('Oral reading fluency, a curriculum-based measure, is scored as words read correctly per minute (WCPM) on a short, grade-level passage, usually in a one-minute timing.', {
  'Pages read per day': 'Pages per day reflects reading volume, not fluency. ORF uses a timed one-minute sample.',
  'Books read per month': 'Books per month measures reading habits, not fluency.',
  'Percent of words spelled correctly': 'Spelling accuracy is a writing measure. Oral reading fluency is about reading aloud accurately and quickly.',
 }),
 'In reciprocal teaching, students take turns leading': ('In reciprocal teaching, students take turns leading the group through four strategies: predicting, questioning, clarifying and summarizing. The teacher models first, then gradually hands leadership to students.', {
  'Spelling and grammar review': 'Spelling and grammar review is not part of reciprocal teaching, which is a reading comprehension routine.',
  'Phonics drills with partners': 'Phonics drills build decoding. Reciprocal teaching builds comprehension through discussion strategies.',
  'Timed tests on passages': 'Timed passage tests measure fluency or comprehension. Reciprocal teaching is a cooperative learning routine, not a test.',
 }),
 "A teacher lets students choose topics tied to their interests for a writing project. Connecting a lesson to students' interests and offering choices applies UDL's principle of": ('UDL\'s engagement principle addresses the "why" of learning: interest, motivation and persistence. Connecting lessons to students\' interests and offering choices builds engagement.', {
  'Representation': 'Representation is about the "what" of learning: presenting content in several ways, such as text, audio or visuals.',
  'Action and expression': 'Action and expression is about the "how": giving students options to show what they know.',
  'Modification': "Modification is a special education term for changing expectations. It is not one of UDL's three principles.",
 }),
 'A student who moved from Vietnam last year is referred for a special education evaluation. She speaks mostly Vietnamese at home. The evaluation should be': ("IDEA requires evaluations to be given in the child's native language or other mode of communication, and in the form most likely to give accurate information about what the child knows and can do, unless that is clearly not feasible.", {
  "In English only, as the school's language": 'Testing only in English would largely measure her English proficiency, not her abilities, which risks misidentification.',
  'Delayed until she is fully fluent in English': 'IDEA does not require waiting for full English fluency. Students can be evaluated with appropriate language and tools.',
  'Skipped until she exits ESL services': 'Being in ESL services does not prevent a special education evaluation when a disability is suspected.',
 }),
 "A student's test result is reported as a z-score of minus 2. A z-score of minus 2 corresponds to a standard score (mean 100, SD 15) of": ('A z-score tells how many standard deviations a score is from the mean. A z of -2 is two SDs below 100, so 100 - (2 x 15) = 70.', {
  '130': 'A score of 130 is two SDs above the mean, which is z = +2.',
  '85': 'A score of 85 is one SD below the mean, which is z = -1.',
  '100': 'A score of 100 is the mean, which is z = 0.',
 }),
 "A parent argues that her son's IEP aims for too little progress. Endrew F. v. Douglas County (2017) held that IEPs must be": ("In Endrew F. v. Douglas County (2017), the Supreme Court held that an IEP must be reasonably calculated to enable a child to make progress appropriate in light of the child's circumstances. It rejected a standard of merely more than trivial (de minimis) progress.", {
  'Designed for minimal progress': 'The Court rejected an IEP aimed only at minimal progress. It required appropriately ambitious goals.',
  'Written by lawyers': 'The ruling set a standard for IEP content. It did not require lawyers to write IEPs.',
  'Identical for students in the same category': 'IEPs must be individualized. Students in the same category can have very different needs.',
 }),
 "A parent of a new kindergartner explains that her son has Down syndrome. A classmate's parent asks what causes it. Down syndrome is": ('Down syndrome is a genetic condition, most often caused by an extra copy of chromosome 21 (trisomy 21). It is the most common genetic cause of intellectual disability.', {
  'Caused by poor parenting': 'Down syndrome is caused by a chromosome difference present from conception. Parenting has nothing to do with it.',
  'A learning disability': 'A learning disability affects specific academic skills. Down syndrome is a genetic condition usually linked to intellectual disability.',
  'An emotional disturbance': 'Emotional disturbance is an IDEA category about emotional and behavioral problems. Down syndrome is a genetic condition.',
 }),
 'A student who uses a ventilator needs a nurse with him all day to attend school. Cedar Rapids v. Garret F. held that schools must provide': ('In Cedar Rapids v. Garret F. (1999), the Supreme Court held that continuous nursing services a student needs to attend school are related services the district must provide, as long as they do not require a physician. The cost of the services was not a valid defense.', {
  'Only services under $10,000': 'The Court set no dollar cap. It held that cost does not excuse a school from providing required health services.',
  'Private school tuition': 'The case was about school nursing services for a student who used a ventilator, not private school tuition.',
  'Transportation only': 'The case concerned continuous nursing care during the school day, not only transportation.',
 }),
 'A teacher studying discipline law reads about a 1988 Supreme Court case involving two students. Honig v. Doe concerned': ('In Honig v. Doe (1988), the Supreme Court held that schools cannot unilaterally expel or exclude students with disabilities for disability-related behavior for more than 10 days. The stay-put rule keeps the student in the current placement during disputes.', {
  'Related services': 'Related-services cases include Irving ISD v. Tatro and Cedar Rapids v. Garret F., not Honig.',
  'Biased testing': 'Biased testing for placement was the issue in Larry P. v. Riles, not Honig.',
  'Tuition reimbursement': 'Tuition reimbursement for private placements was decided in Burlington and Carter, not Honig.',
 }),
 'A first-grade teacher shows students that the letters ph make the /f/ sound in phone. Teaching this letter-sound pattern is': ('Phonics teaches the relationships between letters (or letter combinations) and the sounds they make. Teaching that "ph" spells /f/ is a phonics skill.', {
  'Phonemic awareness': 'Phonemic awareness is purely oral work with sounds, with no letters. Once letters are involved, it is phonics.',
  'Fluency': 'Fluency is reading with accuracy, speed and expression. Learning a letter-sound pattern is a decoding skill.',
  'Comprehension': 'Comprehension is understanding meaning. Learning what sound "ph" makes is about decoding words.',
 }),
 'A student reads accurately but very slowly and without expression. The best intervention focus is': ('A student who reads accurately but slowly and without expression has a fluency need. Repeated reading, reading the same passage several times with feedback, is a proven way to build rate and prosody.', {
  'Phonemic awareness drills': 'Phonemic awareness supports early decoding. This student already reads words accurately, so sound drills miss the need.',
  'Learning letter names': 'Accurate reading shows the student already knows letter names and sounds.',
  'Handwriting practice': 'Handwriting practice builds writing, not reading fluency.',
 }),
 "A teacher notices that a student often comes to school hungry and in dirty clothes and suspects neglect. The teacher's legal duty is to": ('Teachers are mandated reporters. When they have reasonable suspicion of abuse or neglect, they must report promptly to child protective services or law enforcement, following state law and school procedure. Proof is not required.', {
  'Gather proof first': 'Reporters need only reasonable suspicion. Investigating is the job of child protective services, and waiting to gather proof can put the child at risk.',
  'Discuss with other parents': 'Sharing suspicions with other parents breaks confidentiality and could harm the child and family.',
  'Wait until the end of the year': 'Reports must be made promptly, often within 24 to 48 hours under state law. Waiting months is a violation.',
 }),
 "A student's grades suddenly drop, she stops talking to friends, and she gives away belongings. The teacher should first": ("A sudden drop in grades, withdrawal from friends and giving away belongings can be warning signs of suicide risk. The teacher should act right away by bringing in the counselor or the school's crisis team, following school protocol, and not leave the student alone if risk seems immediate.", {
  'Wait to see if it passes': 'Warning signs of suicide need immediate action. Waiting could cost a life.',
  'Lower her grades': 'Grades are not the concern here. The pattern points to a possible crisis that needs adult help.',
  'Call the police only': 'Police may be part of an emergency response, but school protocol starts with the counselor or crisis team, who assess risk and contact family.',
 }),
 'A teacher reinforces any vocal sound, then only sounds like ba, then only the word ball. This is': ('Shaping reinforces successive approximations of a target behavior: first any sound, then sounds closer to "ball," then only the word. Each step raises the standard for reinforcement.', {
  'Chaining': 'Chaining teaches the steps of a task in order, such as hand washing. Shaping builds one behavior closer and closer to a target.',
  'Fading': 'Fading gradually removes prompts. Here the teacher changes what gets reinforced, not how much help is given.',
  'Modeling': 'Modeling shows the behavior for the student to imitate. Shaping reinforces closer attempts over time.',
 }),
 "A student's trend line is steeper than the aimline after eight data points. The teacher should": ("When a student's trend line is steeper than the aimline over enough data points (often six to eight), the student is progressing faster than expected. The usual decision rule is to raise the goal so it stays ambitious.", {
  'Change the intervention': 'The current intervention is working better than planned, so there is no reason to change it.',
  'Stop monitoring': 'Monitoring should continue so the team can keep checking progress toward the higher goal.',
  'Lower the goal': 'Progress is faster than expected. Lowering the goal would make expectations less ambitious, not more.',
 }),
 'A student turns 18 and IDEA rights transfer. Who must now receive notices and consent to changes?': ('When a student reaches the age of majority (often 18), IDEA rights transfer to the student unless a court has found the student incompetent under state law. The student now consents to changes; the district still sends notices to both the student and the parents.', {
  'Still only the parents': 'Under IDEA, rights transfer to the adult student. Parents still get notices but no longer hold the consent rights.',
  'The principal': 'Principals never hold IDEA parental rights. The rights go to the student.',
  'No one': 'Notices are still required; they go to the student and the parents.',
 }),
 'A student with a learning disability fails a quiz and says, "I\'m just dumb." His teacher wants to respond in a helpful way. The most helpful response is to': ('When a student blames failure on low ability ("I\'m dumb"), attribution retraining helps: the teacher links success to things he controls, such as effort and using a specific strategy. This builds persistence and a sense of control.', {
  'Agree to lower expectations': 'Lowering expectations confirms his belief that he cannot succeed.',
  'Ignore the comment': 'Ignoring the comment misses a chance to challenge a harmful belief about his ability.',
  'Give easier grades': 'Easier grades hide the problem and do not teach him that strategies lead to success.',
 }),
 "A special educator is planning hands-on math for a ten-year-old student. In Piaget's theory, a typical ten-year-old is in which stage?": ("Piaget's concrete operational stage runs from about age 7 to 11. Children reason logically about concrete objects and understand conservation but still struggle with abstract ideas.", {
  'Sensorimotor': 'The sensorimotor stage covers birth to about age 2, when infants learn through senses and movement.',
  'Preoperational': 'The preoperational stage covers about ages 2 to 7, marked by symbolic play and egocentric thinking.',
  'Formal operational': 'The formal operational stage begins around 11 or 12, when abstract and hypothetical reasoning develops.',
 }),
 'A teacher is studying the first Supreme Court case to interpret FAPE. Board of Education v. Rowley held that FAPE requires': ("Board of Education v. Rowley (1982) held that FAPE requires an IEP reasonably calculated to enable the child to receive educational benefit, along with following IDEA's procedures. Endrew F. (2017) later clarified that the benefit must be appropriately ambitious.", {
  "Maximizing each child's potential": "Rowley rejected the idea that schools must maximize each child's potential.",
  'A private school placement': 'FAPE does not require private school placement. Most students receive FAPE in public schools.',
  'A one-to-one aide': 'A one-to-one aide is provided only when the IEP team decides the student needs one. Rowley did not require it.',
 }),
 'A teacher has students use blocks to build numbers before writing equations with symbols. Teaching with concrete materials before abstract symbols is most consistent with': ("Piaget's theory holds that children reason best with concrete objects before they can handle abstract symbols. Using blocks before written equations follows that idea, and it also matches the concrete-representational-abstract (CRA) sequence.", {
  "Erikson's stages": "Erikson's stages describe psychosocial conflicts, such as industry versus inferiority, not how to move from objects to symbols.",
  'Operant conditioning': 'Operant conditioning uses reinforcement to change behavior. It does not explain teaching concrete before abstract.',
  "Maslow's hierarchy": "Maslow's hierarchy describes human needs, from safety to self-actualization, not stages of thinking.",
 }),
 'A team is evaluating a preschooler for autism spectrum disorder. The DSM-5 names two core areas. They are social communication and': ('DSM-5 defines autism spectrum disorder by two core areas: persistent deficits in social communication and interaction, and restricted, repetitive patterns of behavior, interests or activities (including sensory differences).', {
  'Motor coordination problems': 'Motor coordination problems can occur with autism, but they are not one of the two core areas.',
  'Reading ability': 'Reading ability varies widely among autistic children and is not part of the diagnosis.',
  'Hearing differences': 'Hearing should be checked during evaluation, but hearing differences are not a core area of autism.',
 }),
 'A district decides to move a student to a more restrictive setting. Prior written notice is required when the district': ("IDEA requires prior written notice whenever the district proposes or refuses to start or change a child's identification, evaluation, educational placement or provision of FAPE. The notice explains what and why.", {
  'Changes the lunch menu': 'Lunch menus are not IDEA actions, so no prior written notice is required.',
  'Schedules a field trip': 'A routine field trip is not a change in identification, evaluation, placement or FAPE.',
  'Hires a teacher': 'Hiring staff is an employment decision, not an IDEA action about a child.',
 }),
 'A teacher checks whether a new reading test covers the skills her class was actually taught. A test whose items match the skills taught in the curriculum shows strong': ("Content validity is how well a test's items represent the skills or knowledge in the domain it covers. A test that matches what was taught in the curriculum shows strong content validity.", {
  'Predictive validity': 'Predictive validity is how well a test forecasts future performance, such as later grades.',
  'Test-retest reliability': 'Test-retest reliability is whether scores stay stable when a test is given twice. It is about consistency, not item match.',
  'Interrater reliability': 'Interrater reliability is how well different scorers agree. It says nothing about matching the curriculum.',
 }),
 'Guided notes are': ('Guided notes are teacher-made handouts that outline a lesson with blanks for key points. Students fill them in during the lesson, which improves note accuracy, attention and active responding.', {
  'Notes written by a peer': 'Peer-written notes are a different support (a note-taker). Guided notes are teacher-prepared outlines with blanks.',
  'Notes copied from the board': 'Copying notes from the board is full note-taking with no structure. Guided notes give students an outline.',
  'A change to the content': 'Guided notes keep the same content and standard, so they are an accommodation, not a change to the content.',
 }),
 'An audiologist reports that a student has a 75-decibel hearing loss. A hearing loss of 75 decibels is generally classified as': ('Hearing loss is classified by the softest sound a person can hear. Roughly: mild 26 to 40 dB, moderate 41 to 55, moderately severe 56 to 70, severe 71 to 90 and profound 91 or more. A 75 dB loss is severe.', {
  'Mild': 'Mild hearing loss is about 26 to 40 dB. A 75 dB loss is much greater.',
  'Moderate': 'Moderate hearing loss is about 41 to 55 dB. A 75 dB loss falls in the severe range.',
  'Normal': 'Typical hearing is up to about 15 to 25 dB. A 75 dB loss is far beyond normal.',
 }),
 'LRE requirements apply to': ("IDEA's least restrictive environment rules cover nonacademic and extracurricular activities, such as meals, recess, clubs and sports, as well as academic classes. Students with disabilities must have an equal chance to take part.", {
  'Academic classes and nothing else': 'LRE also covers nonacademic and extracurricular activities, not only academic classes.',
  'High school students only': 'LRE applies to students of all ages served under IDEA, including preschool.',
  'Students with mild disabilities only': 'LRE applies to every student with a disability, whatever the severity.',
 }),
 'A first grader has frequent ear infections and fluid behind her eardrums, and her hearing drops. A conductive hearing loss involves': ('A conductive hearing loss happens when sound cannot pass well through the outer or middle ear, as with ear infections or fluid. It is often medically treatable, for example with tubes, and is frequently temporary.', {
  'The inner ear or the auditory nerve': 'Inner ear or auditory nerve damage causes sensorineural hearing loss, which is usually permanent.',
  "The brain's language areas": "The brain's language areas are not part of the ear's sound pathway. Conductive loss is in the outer or middle ear.",
  'Only one sound frequency range': 'Conductive loss can affect many frequencies. Its definition is about where the problem is, not one frequency range.',
 }),
 'A teacher notices one student has become very quiet and withdrawn for several weeks. Which is an internalizing behavior?': ('Internalizing behaviors are directed inward, such as anxiety, sadness, depression and withdrawal. They are easy to overlook because they do not disrupt class, so persistent withdrawal needs attention.', {
  'Hitting peers at recess': 'Hitting peers is directed outward at others, so it is an externalizing behavior.',
  'Throwing materials when upset': 'Throwing materials is an outward, disruptive behavior, so it is externalizing.',
  'Shouting at teachers in class': 'Shouting at teachers is an outward, disruptive behavior, so it is externalizing.',
 }),
 'A foster parent shares that a new student was exposed to alcohol before birth and has learning and behavior needs. Fetal alcohol spectrum disorders are': ('Fetal alcohol spectrum disorders (FASD) are caused by alcohol exposure before birth. Effects can include learning problems, attention and memory difficulties, and behavior challenges. FASD is fully preventable.', {
  'Genetic in origin, like Down syndrome': 'FASD is not genetic. It results from prenatal alcohol exposure, unlike Down syndrome, which is a chromosome difference.',
  'Caused by an injury after birth': 'The exposure happens before birth, not from an injury after birth.',
  'A type of autism spectrum disorder': 'FASD and autism are different conditions with different causes, though some behaviors can look similar.',
 }),
 'A teacher is asked to give a cognitive test she has not been trained to administer. She should': ('Professional ethics and test publishers require that assessments be given only by people trained and qualified to administer them. A teacher without training should decline and refer the request to a qualified examiner, such as a school psychologist.', {
  'Give it anyway': 'Giving a test without training risks invalid results that could lead to wrong decisions about the student.',
  'Guess at the scoring': 'Guessing at scoring makes the results meaningless and could harm the student.',
  'Have a paraprofessional give it': 'A paraprofessional is not qualified to give cognitive tests either. The test must go to a trained professional.',
 }),
 'A family says a private after-school program that gets federal funds turned their child away because of a disability. Which law prohibits disability discrimination in programs receiving federal funds?': ('Section 504 of the Rehabilitation Act of 1973 is a civil rights law that bans disability discrimination in any program or activity receiving federal funds, including public schools.', {
  'FERPA': 'FERPA protects the privacy of education records. It does not address disability discrimination.',
  'ESSA': 'ESSA is the main K-12 accountability law. It is not the law that bans disability discrimination.',
  'IDEA Part C': 'IDEA Part C funds early intervention services for infants and toddlers. It is not a civil rights law.',
 }),
 'A behavior intervention plan should always include': ('A behavior intervention plan should teach a replacement behavior that serves the same function as the problem behavior (functionally equivalent), so the student can get the same result in an acceptable way.', {
  'Consequences and nothing else': 'Consequences alone do not teach the student what to do instead, so the problem often returns.',
  'Suspension as a step': 'Suspension is a disciplinary action. It is not a core part of a BIP and does not teach new skills.',
  'Restraint procedures': 'Restraint is an emergency safety step, not a planned teaching strategy, and many states restrict its use.',
 }),
 'A student reads far above grade level but has severe difficulty with writing because of dysgraphia. A twice-exceptional student is one who': ('A twice-exceptional (2e) student is gifted and also has a disability, such as a learning disability, ADHD or autism. Each can mask the other, so 2e students are often missed.', {
  'Has two disabilities': 'Twice-exceptional means gifted plus a disability, not two disabilities.',
  'Repeated a grade twice': 'Repeating a grade is unrelated to the term twice-exceptional.',
  'Receives two related services': 'Receiving related services has nothing to do with the term; 2e describes giftedness plus a disability.',
 }),
 "A parent files a due process complaint about her son's placement. After a parent files a due process complaint, the district must hold a resolution meeting within": ('Under IDEA, after a parent files a due process complaint, the district must convene a resolution meeting within 15 days, unless both sides agree in writing to waive it or use mediation instead.', {
  '45 days': 'Forty-five days is the timeline for the hearing decision after the resolution period ends, not for the meeting.',
  '30 days': 'Thirty days is the full resolution period. The meeting itself must happen within the first 15 days.',
  '60 days': 'Sixty days is not the resolution meeting deadline. The meeting must be held within 15 days.',
 }),
 'Which is a Tier 3 behavior support?': ('In PBIS, Tier 3 supports are intensive and individualized, such as a behavior plan built from a functional behavioral assessment. They serve the few students who need more than Tier 1 and Tier 2.', {
  'Schoolwide expectations': 'Schoolwide expectations apply to all students, so they are Tier 1.',
  'Check-In/Check-Out': 'Check-In/Check-Out is a standard small-group support for students at risk, which is Tier 2.',
  'Hallway supervision': 'Hallway supervision is a universal, schoolwide practice, which is Tier 1.',
 }),
 'Schema-based instruction for word problems teaches students to': ('Schema-based instruction teaches students to identify the underlying structure of a word problem (such as change, group or compare) and represent it with a diagram before solving. This works better than looking for keywords.', {
  'Look for keywords in the problem': 'Keywords can mislead; for example, "more" does not always mean add. Schema instruction teaches students to look at structure instead.',
  'Guess and check every time': 'Guess and check is a trial-and-error strategy, not schema-based instruction.',
  'Skip the hardest word problems': 'Skipping hard problems avoids the skill. Schema instruction gives students a way to tackle them.',
 }),
 'A team is assessing adaptive behavior for a 12-year-old. Money skills, telling time and reading are part of which adaptive behavior domain?': ('The AAIDD groups adaptive behavior into conceptual, social and practical skills. Conceptual skills include language, reading and writing, money, time and number concepts.', {
  'Social': 'Social skills include relationships, responsibility, following rules and avoiding being victimized.',
  'Practical': 'Practical skills include daily living tasks, such as personal care, job skills, safety and using transportation.',
  'Sensory': 'Sensory is not one of the three adaptive behavior domains.',
 }),
 'A teacher uses response cards so every student answers each question. This increases': ('Response cards let every student answer every question at once, which greatly increases opportunities to respond. More responding raises engagement, gives more practice and gives the teacher quick data on understanding.', {
  'Downtime between activities': 'Response cards keep students active, so they reduce downtime instead of adding to it.',
  'Extinction of a behavior': 'Extinction withholds reinforcement for a behavior. Response cards are an engagement strategy.',
  'Modifications to content': 'Response cards change how students answer, not the content, so no modification is made.',
 }),
 'A paraprofessional asks whether she should plan the lessons for a student with an IEP. Who is responsible for planning instruction for a student with an IEP?': ("Certified teachers are responsible for planning and directing instruction for students with IEPs. Paraprofessionals help carry out plans under a teacher's supervision.", {
  'The paraprofessional': 'Paraprofessionals support instruction under supervision. They do not have responsibility for planning it.',
  'The bus driver': 'A bus driver has no instructional role, though transportation may be part of the IEP.',
  'The student': 'Students can share goals and preferences, but teachers are responsible for planning instruction.',
 }),
 'A tenth grader with a profound intellectual disability cannot take the regular state test even with accommodations. Under the law, she may take': ('Students with the most significant cognitive disabilities may take an alternate assessment aligned with alternate academic achievement standards (AA-AAAS). ESSA caps its use at about 1 percent of all students tested in each subject statewide.', {
  'No state assessments at all': 'All students must be included in state assessments. Students who cannot take the regular test take an alternate.',
  'Classroom tests only': 'Classroom tests are not state assessments and do not meet the requirement.',
  'The test for a lower grade': 'Testing a student at a lower grade level (out-of-level testing) is not allowed in place of the state assessment.',
 }),
 'A teacher uses concrete-representational-abstract teaching for fractions. Using fraction tiles to show that two fourths equals one half is which stage of CRA?': ('In the concrete-representational-abstract (CRA) sequence, the concrete stage uses physical objects, such as fraction tiles. Students then move to drawings (representational) and finally to numbers and symbols (abstract).', {
  'Representational': 'The representational stage uses pictures or drawings, such as sketching fraction bars.',
  'Abstract': 'The abstract stage uses only numbers and symbols, such as writing 2/4 = 1/2.',
  'Fluency': 'Fluency is not a CRA stage. CRA has three stages: concrete, representational and abstract.',
 }),
 'Postsecondary goals in an IEP must address education or training, employment and, where appropriate,': ('IDEA requires measurable postsecondary goals in education or training and employment, and, where appropriate, independent living skills.', {
  'Sports participation': 'Sports participation is not one of the required postsecondary goal areas.',
  'Driving a car': 'Driving may be part of a plan, but it is not a required goal area.',
  'Marriage and family': 'Marriage and family are not required postsecondary goal areas.',
 }),
 'A special educator wants to stay current on evidence-based practices for reading. A good source is': ('The What Works Clearinghouse reviews research on education practices, and professional groups such as CEC and its divisions publish reviewed guidance. These are reliable sources for evidence-based practices.', {
  'Social media posts': 'Social media posts are not reviewed for quality and can spread popular but unsupported ideas.',
  'Advertisements': 'Advertisements are written to sell products, so they are biased sources of evidence.',
  'Unreviewed blogs only': 'Unreviewed blogs may be helpful, but relying on them alone risks using practices that lack evidence.',
 }),
 'Parents revoke consent in writing for all special education services for their son. The district must': ('Under IDEA, when parents revoke consent in writing for all special education services, the district must stop services after giving prior written notice. It may not use due process or mediation to override the revocation.', {
  'Continue services anyway': 'The district must honor the written revocation; continuing services would violate IDEA.',
  'Expel the student': 'Revoking consent has nothing to do with discipline. Expelling a student for it would be unlawful.',
  'File for due process': "Districts may not file for due process to override a parent's revocation of consent for services.",
 }),
 'A team watches how a student with autism functions in the classroom, cafeteria and community and notes the demands of each setting. This is': ("Ecological assessment looks at how a student functions across real settings, such as the classroom, cafeteria and community, and what each setting demands. It helps teams plan supports that fit the student's actual environments.", {
  'Norm-referenced testing': 'Norm-referenced tests compare the student with peers. Ecological assessment looks at settings and their demands.',
  'Screening': 'Screening is brief and broad. Ecological assessment is a detailed look at real environments.',
  'Summative assessment': 'Summative assessment measures learning at the end of a unit. Ecological assessment looks at how a student functions across settings.',
 }),
 'A school pairs a general and a special educator in a co-taught class for the first time. Effective co-teaching requires': ('Successful co-teaching depends on shared planning time and parity, where both teachers share instruction, responsibility and authority as equal partners in the classroom.', {
  'One teacher always leading': 'When one teacher always leads, the other becomes an assistant, which loses the value of two experts.',
  'Separate grading': 'Co-teachers share responsibility for all students, including grading, rather than splitting it.',
  'Different classrooms': 'Co-teaching means teaching together in the same classroom.',
 }),
 'A teacher plans vocabulary instruction and chooses words students will meet in many subjects. Words such as analyze and evidence, used across subjects, are': ("Beck's three tiers of vocabulary: Tier 1 is everyday words, Tier 2 is high-use academic words used across subjects (such as analyze and evidence), and Tier 3 is subject-specific terms. Tier 2 words are usually the best targets for teaching.", {
  'Tier 1 words': 'Tier 1 words are everyday words most students already know, such as dog or happy.',
  'Sight words only': 'Sight words are high-frequency words read automatically. Analyze and evidence are academic vocabulary.',
  'Tier 3 words': 'Tier 3 words are specific to one subject, such as photosynthesis. Analyze and evidence are used across subjects.',
 }),
 'A team finds a student eligible for special education on October 1. An IEP must be developed within how many days of a determination of eligibility?': ('IDEA requires the IEP team to meet and develop the IEP within 30 calendar days of determining that a child is eligible. Services then begin as soon as possible after the IEP is written.', {
  '10 school days': 'The federal timeline is 30 calendar days, not 10 school days, though states may set shorter timelines.',
  '60 days': 'Sixty days is the federal timeline for completing the initial evaluation after consent, not for writing the IEP.',
  'One year': 'One year is how often the IEP must be reviewed, not the time to write the first one.',
 }),
 'Since starting a new medication, a third grader with ADHD has been falling asleep during morning lessons. The teacher should': ('Teachers observe and share information; they do not make medical decisions. Telling the family and school nurse about the new sleepiness lets the family and doctor decide whether to adjust the medication.', {
  'Adjust the dose at school': 'Teachers have no authority to change a dose. Only the prescriber can, working with the family.',
  'Tell her to stop taking it': 'Telling a student to stop a prescribed medication is a medical decision teachers must never make, and it could be unsafe.',
  'Ignore it for now': 'A change in alertness after starting medication is important information. Ignoring it delays help for the student.',
 }),
 'A student forgets the first step of a direction by the time the teacher finishes the third. Holding information in mind while using it, like a phone number while dialing, uses': ('Working memory holds information briefly while you use it, such as keeping a phone number in mind as you dial. It is limited in capacity and is often weak in students with learning disabilities and ADHD.', {
  'Long-term memory': 'Long-term memory stores information for a long time. Holding a number just long enough to dial it is working memory.',
  'Procedural memory only': 'Procedural memory stores how to do skills, such as riding a bike. Holding a number in mind is a working memory task.',
  'Sensory memory only': 'Sensory memory lasts only a moment, about a second or two. Holding a number while dialing lasts longer and involves active use.',
 }),
 'A teacher gives a token each time a student raises her hand, and later only occasionally. The shift is': ('Thinning reinforcement means moving from continuous reinforcement (every time) to intermittent reinforcement (only some of the time). It keeps the behavior going and makes it more resistant to fading once rewards become less frequent.', {
  'Extinction of the behavior': 'Extinction withholds all reinforcement for a behavior. Here the behavior is still reinforced, just less often.',
  'Punishment of the behavior': 'Punishment is meant to reduce a behavior. Here the teacher still rewards hand raising.',
  'Shaping a new behavior': 'Shaping reinforces closer and closer approximations of a new behavior. Hand raising is already happening; only the schedule changes.',
 }),
 "A teacher notices that a student's siblings and parents have all changed their routines since his diagnosis. Family systems theory suggests that a child's disability": ("Family systems theory sees a family as a connected system, so a change for one member affects everyone. A child's disability can change routines, roles, finances and emotions for parents and siblings.", {
  'Affects only the child': "Family systems theory holds that one member's needs affect the whole family, not only the child.",
  'Should be hidden from siblings': 'Hiding a disability from siblings is not supported. Honest, age-appropriate information usually helps siblings cope.',
  "Is only the school's concern": "A child's disability affects family life at home, so it is not only the school's concern.",
 }),
 'A ninth grader is returning to school after a car crash caused a traumatic brain injury. She forgets material quickly. A student with a TBI may need': ('Recovery from a traumatic brain injury is often uneven and unpredictable, and memory problems are common. Students with TBI may need frequent review of material, and their plans should be revisited often as needs change.', {
  'A plan that never changes': 'TBI needs change during recovery, so a plan that never changes would quickly stop fitting the student.',
  'No services at all': 'A student with TBI may need many services, such as memory supports, counseling or therapy, not none.',
  'An ID diagnosis': 'TBI is its own IDEA category. Memory problems after an injury do not imply an intellectual disability.',
 }),
 'A principal asks which disability category has the most students nationwide. The largest IDEA disability category by number of students served is': ('Specific learning disability is the largest IDEA category, serving roughly a third of students who receive special education, according to federal data.', {
  'Autism': 'Autism has grown in recent years, but it still serves fewer students than SLD.',
  'Intellectual disability': 'Intellectual disability serves far fewer students than SLD.',
  'Emotional disturbance': 'Emotional disturbance serves a much smaller share of students than SLD.',
 }),
 'A teacher is studying the history of special education law. Public Law 94-142, passed in 1975, was the': ('Public Law 94-142, the Education for All Handicapped Children Act of 1975, was the first federal law guaranteeing a free appropriate public education to children with disabilities. It was renamed IDEA in 1990.', {
  'Americans with Disabilities Act': 'The Americans with Disabilities Act was passed in 1990, not 1975.',
  'Every Student Succeeds Act': 'The Every Student Succeeds Act was passed in 2015, not 1975.',
  'Rehabilitation Act': 'The Rehabilitation Act, including Section 504, was passed in 1973.',
 }),
 "A district says a student's needs are too severe for it to serve him at all. Which principle of IDEA means no child with a disability may be excluded from education?": ('Zero reject means no child with a disability may be excluded from a free appropriate public education, no matter how severe the disability.', {
  'Least restrictive environment': 'Least restrictive environment is about where a child is educated, ideally alongside peers without disabilities.',
  'Procedural due process': "Procedural due process is the set of safeguards that protect families' rights in disputes.",
  'Parent participation': 'Parent participation is the principle that parents take part in decisions about their child.',
 }),
 'If behavior is found to be a manifestation of the disability, generally the team must': ('If the behavior is a manifestation of the disability, the team must conduct an FBA and put in place a behavior plan (or review the existing one) and return the student to the prior placement. Exceptions are when the parent and district agree to a change or special circumstances apply (weapons, drugs, serious bodily injury).', {
  'Expel the student from school': 'A student whose behavior is a manifestation of the disability cannot be expelled for it.',
  'Place the student in a 45-day setting': 'A 45-school-day interim setting is allowed only for special circumstances, such as weapons, drugs or serious bodily injury.',
  'End special education services': 'The student remains eligible. A manifestation finding does not end special education services.',
 }),
 'A student loses five points for throwing materials. This is': ('Response cost takes away something the student has, such as points, after a behavior to make it less likely. Removing something to decrease behavior is negative punishment.', {
  'Positive reinforcement of behavior': 'Positive reinforcement adds something pleasant to increase a behavior. Losing points is meant to decrease behavior.',
  'Negative reinforcement of behavior': 'Negative reinforcement removes something unpleasant to increase a behavior. Here something valued is removed to decrease behavior.',
  'Extinction of the behavior': 'Extinction withholds the reinforcer that maintained the behavior. Here points are actively taken away.',
 }),
 'A student scores 88 on a reading test. The psychologist reports the score as a range from 83 to 93. The standard error of measurement is used to': ("Every test score includes some measurement error. The standard error of measurement (SEM) is used to build a confidence interval, such as 83 to 93, a range where the student's true score likely falls.", {
  'Rank students in order of scores': "Ranking students uses the scores themselves. The SEM describes uncertainty around one student's score.",
  "Measure the test's validity": "The SEM is tied to a test's reliability. Validity, whether the test measures what it claims, is a different quality.",
  'Turn raw scores into letter grades': 'The SEM is not used to assign letter grades. It shows the margin of error around a score.',
 }),
 'A student forgets the second and third steps of multi-step directions almost every time. A helpful support for a student with weak working memory is': ('Students with weak working memory struggle to hold several steps in mind. Breaking directions into smaller steps and giving a written checklist reduces memory load and provides an external reminder.', {
  'All directions given orally at once': 'Giving all directions orally at once is exactly what overloads weak working memory.',
  'Removing visual supports': 'Visual supports serve as external memory aids. Removing them makes the task harder.',
  'Timed recall drills only': 'Timed recall drills put pressure on the weakness without giving the support the student needs to follow directions.',
 }),
 'A team believes an eighth grader with an IEP has caught up and no longer needs services. Before ending her eligibility, the district must generally': ('IDEA requires a reevaluation before deciding that a student is no longer eligible. The exceptions are graduation with a regular diploma or aging out, which need a summary of performance instead.', {
  'Ask the student if services are still needed': "The student's view matters, but eligibility can only be ended after a reevaluation.",
  'Wait one year after services end': 'A reevaluation must come before services end. Waiting a year after ending them has no basis in IDEA.',
  'Hold a due process hearing': 'A due process hearing is used to resolve disputes. Ending eligibility requires a reevaluation, not a hearing.',
 }),
 'A presentation accommodation is': ('Presentation accommodations change how information is given to the student, such as text-to-speech, large print, braille or read-aloud. The four common types are presentation, response, setting, and timing or scheduling.', {
  'Extended time on tests': 'Extended time changes how long the student has, so it is a timing accommodation.',
  'A separate testing room': 'A separate testing room changes where the student works, so it is a setting accommodation.',
  'Answering orally': 'Answering orally changes how the student responds, so it is a response accommodation.',
 }),
 'Florence County School District Four v. Carter (1993) held that parents may receive tuition reimbursement when': ("In Florence County v. Carter (1993), the Supreme Court held that parents can be reimbursed when the district's placement was inappropriate and the private placement was appropriate, even if the private school was not state-approved. Forest Grove v. T.A. (2009) extended this to children never served by the district.", {
  'They prefer private school': 'Preference alone is not enough. The district must have failed to provide FAPE.',
  'The private school is state-approved only': 'Carter held that the private school did not need to be state-approved.',
  'They never notified the district': 'Failing to notify the district can reduce or deny reimbursement. It is not a condition that supports it.',
 }),
 'A school starts data-based individualization for a student who is not responding to Tier 2. The process begins with': ("In the National Center on Intensive Intervention's data-based individualization (DBI), the process starts with a validated intervention delivered with fidelity and progress monitoring. If the student still does not respond, the team adds diagnostic data and adapts the intervention.", {
  'Diagnostic testing of every student in the school': 'DBI is for individual students who need intensive help, not diagnostic testing of every student in the school.',
  'Changing interventions every single week': 'Changes in DBI follow progress data over several weeks. Changing weekly does not allow enough data to judge.',
  'Placement in special education first': 'DBI is an intervention process. It does not start with special education placement, though data may later inform a referral.',
 }),
 'Supplementary aids and services are': ('Supplementary aids and services are supports provided in general education classes and other settings, such as aides, adapted materials or assistive technology, so students with disabilities can learn alongside peers. IDEA requires considering them before a more restrictive placement.', {
  'Special classes and nothing else': 'Special classes are a placement, not a supplementary aid. Supplementary aids help students succeed in general classes.',
  'Medical services at school': 'Health services at school can be related services, but supplementary aids and services are classroom supports.',
  'Transportation alone': 'Transportation is a related service, not a supplementary aid.',
 }),
 'Explicit instruction typically follows the sequence': ('Explicit instruction follows "I do, we do, you do": the teacher models, then guides practice with feedback, then students practice independently. Archer and Hughes describe it as systematic, direct and supportive.', {
  'Independent practice, then modeling': 'Independent practice before modeling is backward. Students would practice without a clear example.',
  'Discovery, then testing': 'Discovery learning followed by testing is an inquiry approach, not explicit instruction.',
  'Lecture only': 'Lecture alone has no guided or independent practice, which are core parts of explicit instruction.',
 }),
 'A student with autism repeats lines from TV shows and questions just asked by his teacher. This is called echolalia, which refers to': ('Echolalia is repeating words or phrases a person has heard, right away or later, such as lines from TV. It is common in autism and often serves a purpose, such as taking a turn, requesting or self-regulating.', {
  'Inability to speak at all': 'Echolalia involves speaking, so it is not an inability to speak.',
  'Talking much too fast': 'Talking too fast relates to fluency disorders such as cluttering, not echolalia.',
  'Stuttering on first sounds': 'Stuttering on first sounds is a fluency disorder, not echolalia.',
 }),
 'A fifth grader with a disability has stopped trying on any reading task. His records show years of failure. Learned helplessness often results from': ('Learned helplessness often develops after repeated failure. The student comes to believe effort does not change outcomes and stops trying. Success experiences with strategies and attribution retraining help reverse it.', {
  'High ability in school': 'High ability usually brings success, which works against learned helplessness.',
  'Too much challenge in class': 'Appropriate challenge with support builds persistence. The main cause of helplessness is repeated failure without success.',
  'Strong family support': 'Strong family support protects against helplessness rather than causing it.',
 }),
 "An evaluation team relies on a single reading score to decide a student's eligibility. A parent objects. Under IDEA, no single measure may be used as": ("IDEA (34 CFR 300.304(b)) bars using any single measure or assessment as the sole criterion for deciding eligibility or the child's program. Teams must use a variety of tools and sources.", {
  'One part of a full evaluation': 'A single score can be one part of a full evaluation that uses many sources. Only relying on it alone is barred.',
  'A progress monitoring tool': 'Using a measure for progress monitoring is allowed. The rule is about eligibility decisions.',
  'A school-wide screener': 'Schoolwide screeners are allowed. The rule forbids using one measure as the sole basis for eligibility.',
 }),
 'A student who uses a wheelchair needs': ('Under the ADA and Section 504, schools must make programs accessible. A student who uses a wheelchair needs accessible routes, entrances, desks and facilities so she can take part fully.', {
  'A separate classroom': 'Using a wheelchair does not mean a separate classroom is needed. Access should be provided in regular settings.',
  'Exclusion from field trips': 'Excluding a student from field trips because of a disability is discrimination under Section 504 and the ADA.',
  'Physical therapy only': 'Physical therapy may help, but it does not give access to the building and classrooms.',
 }),
 'Before collecting behavior data, a coach and a teacher each observe the same student and compare their tallies. This interobserver agreement check shows': ('Interobserver agreement checks whether two observers record the same behavior in the same way. Agreement of about 80 percent or higher is commonly considered acceptable before data are used for decisions.', {
  "The student's IQ score": "Comparing tallies says nothing about the student's IQ. It checks the observers' consistency.",
  'Whether the test is valid': 'Validity is whether a measure captures what it claims. Interobserver agreement is a type of reliability.',
  'Whether parents agree with results': "Parents' views of results are not measured by comparing observers' tallies.",
 }),
 'A psychologist gives the same test to a student twice, two weeks apart, and compares the scores. Test-retest reliability measures': ('Test-retest reliability checks whether a test gives similar scores when the same students take it twice over a short time. High test-retest reliability means scores are stable.', {
  'Consistency of items within a test': 'Consistency of items within one test is internal consistency, such as split-half reliability.',
  'Agreement between raters': 'Agreement between raters or scorers is interrater reliability.',
  'Whether the test measures what it claims': 'Whether a test measures what it claims is validity, not reliability.',
 }),
 'A fourth grader who is hard of hearing wears hearing aids and often misses what classmates say in discussions. The most helpful classroom practice is': ("Students who are hard of hearing rely on seeing the speaker's face, lips and expressions. A clear view of each speaker, captions, visuals and reduced background noise give access to discussion. Exaggerated speech distorts lip patterns.", {
  'Seating at the back to reduce noise': 'Sitting at the back makes it hard to see speakers and to hear, so it reduces access.',
  'Avoiding all group work': 'Avoiding group work limits learning and social interaction. The goal is to make group work accessible.',
  'Speaking louder and slower than normal': 'Exaggerated, slow or loud speech distorts lip patterns and sound. Natural speech at a normal pace is easier to follow.',
 }),
 'A gifted student with a learning disability earns average grades, so no one notices either her gifts or her needs. A common risk for twice-exceptional students is that': ('In twice-exceptional students, strengths can hide a disability and the disability can hide gifts, so the student may look average and get no services. Identification should look at patterns of strengths and needs.', {
  'They always qualify for services': 'Twice-exceptional students are often missed for both gifted and special education services.',
  'They are over-identified as gifted': 'The risk is under-identification as gifted, because a disability can hide their abilities.',
  'They never need accommodations': 'Twice-exceptional students may need accommodations for their disability, alongside challenge for their gifts.',
 }),
 'The concrete-representational-abstract (CRA) sequence in math means': ('The concrete-representational-abstract (CRA) sequence moves from hands-on objects (concrete) to drawings or pictures (representational) to numbers and symbols (abstract). It is evidence-based for students with math difficulties.', {
  'Abstract symbols first': 'Starting with abstract symbols is backward. CRA builds meaning with objects and pictures first.',
  'Manipulatives and nothing else': 'CRA uses manipulatives only as the first stage. Students then move to drawings and symbols.',
  'Worksheets and nothing else': 'Worksheets alone skip the concrete and representational stages that CRA is built on.',
 }),
 'A team considers simple tools for a student who struggles to grip a pencil. A low-tech assistive technology example is': ('Assistive technology ranges from no-tech to high-tech. Low-tech tools are simple and usually non-electronic, such as pencil grips, slant boards and highlighter tape.', {
  'Screen reader software': 'Screen readers are software that read text aloud, so they are high-tech.',
  'A speech-generating device': 'Speech-generating devices are electronic AAC tools, so they are high-tech.',
  'Eye-gaze software': 'Eye-gaze software uses cameras and computers to track eye movement, so it is high-tech.',
 }),
 "A teacher looks over a student's subtraction quiz and notices she always subtracts the smaller digit from the larger, even when it is on top. This process is called error analysis, which involves": ("Error analysis looks for patterns in a student's mistakes, such as always subtracting the smaller digit from the larger instead of regrouping. Finding the pattern shows exactly what to reteach.", {
  'Counting the number of correct answers only': 'Counting correct answers gives a score but misses why the student makes errors.',
  "Comparing the student's score with national norms": "Comparing with national norms is norm-referenced testing. Error analysis looks at the student's own mistakes.",
  'Timing how long the student takes': 'Timing the student measures fluency, not the pattern behind her errors.',
 }),
 "A student's z-score on a math test is +1.5. His parents ask whether that is good. A z-score of +1.5 means the student scored": ('A z-score shows how many standard deviations a score is from the mean. z-scores have a mean of 0 and SD of 1, so +1.5 means 1.5 SDs above average, about the 93rd percentile. That is a strong score.', {
  'At the 15th percentile of the group': 'The 15th percentile is below average. A positive z of 1.5 is well above average.',
  '15 points above the mean score': 'z-scores are in standard deviation units, not points. +1.5 means 1.5 SDs, not 15 points.',
  'Below the mean of the norm group': 'A positive z-score is above the mean. A score below the mean would have a negative z.',
 }),
 'A student with an IEP brings a weapon to school, and the district proposes a long removal. A manifestation determination review must be held within': ('IDEA (34 CFR 300.530(e)) requires a manifestation determination within 10 school days of any decision to change the placement of a student with a disability because of a code of conduct violation.', {
  '30 days': 'The limit is 10 school days, not 30 days.',
  '45 days': 'Forty-five school days is the maximum interim setting for special circumstances, not the review timeline.',
  'The next IEP meeting': 'The review cannot wait for the next IEP meeting. It must happen within 10 school days.',
 }),
 'A seventh grader was last evaluated three years ago. His parents and the school have not agreed to skip testing. A reevaluation must occur': ('IDEA requires a reevaluation at least every three years unless the parent and district agree it is unnecessary. It also may not happen more than once a year unless both agree.', {
  'Every year without exception': 'IDEA does not require yearly reevaluations; it limits them to once a year unless both agree.',
  'Only when parents request one': 'Parents can request a reevaluation, but one is also required at least every three years.',
  'Never after initial eligibility': 'Reevaluations continue after initial eligibility, at least every three years.',
 }),
 'A teacher wants to know whether each student has mastered two-digit addition with regrouping. She needs a test that checks a set skill, not a rank. A criterion-referenced test is most useful for': ("A criterion-referenced test compares a student's performance with a set standard or skill, such as two-digit addition with regrouping. It shows which students have mastered the skill, not how they rank.", {
  'Ranking students nationally': 'Ranking students against a national group is what norm-referenced tests do.',
  'Calculating percentile ranks': 'Percentile ranks come from norm-referenced tests that compare students with a norm group.',
  "Comparing schools' scores": 'Comparing schools is an accountability use. Criterion-referenced tests mainly check mastery of specific skills.',
 }),
 'The IEP team must consider assistive technology': ('IDEA lists assistive technology as a special factor the IEP team must consider for every child with an IEP, at every age. The team decides whether the student needs it.', {
  'Only if parents ask': 'Parents may raise AT, but the team must consider it at every IEP meeting whether or not they ask.',
  'Only for students with physical disabilities': 'Physical disabilities are one reason for AT, but the duty to consider it covers every student with an IEP.',
  'Only in high school': 'AT must be considered for students of every age with an IEP, from preschool through high school.',
 }),
 'A student scores 85 on a test with a mean of 100 and a standard deviation of 15. Her parent asks what that means. A standard score of 85 is': ('A standard score of 85 is one standard deviation (15 points) below the mean of 100. About 16 percent of scores fall below that point, so it is about the 16th percentile, at the low end of the average range or just below it.', {
  'Two standard deviations below the mean': 'Two standard deviations below the mean would be a score of 70.',
  'Right at the mean of the norm group': 'The mean is 100. A score of 85 is 15 points below it.',
  'One standard deviation above the mean': 'One standard deviation above the mean would be a score of 115.',
 }),
 "A state is writing its rules for identifying a specific learning disability. Under IDEA's 2004 changes, states": ('IDEA 2004 says states may not require an IQ-achievement discrepancy for SLD identification and must permit a process based on response to scientific, research-based intervention (RTI). States may also allow other research-based methods, such as patterns of strengths and weaknesses.', {
  'Must require an IQ-achievement discrepancy': 'IDEA 2004 bars states from requiring an IQ-achievement discrepancy, though they may permit it.',
  'Must use RTI as the only method': 'States must permit RTI, but they may also allow other research-based procedures.',
  'Must use IQ tests as the only measure': 'IDEA bars using any single measure as the sole criterion, so IQ tests cannot be the only measure.',
 }),
 "A teacher meets with a family after their child's evaluation. They look worried about the numbers in the report. When sharing results, the teacher should": ('Families understand evaluation results best in plain language, with scores tied to what they mean for teaching and what comes next. Communication should be respectful and two-way, with time for questions.', {
  'Use technical jargon to be precise': 'Technical jargon makes results harder for families to understand and can shut them out of decisions.',
  'Share the numbers and nothing more': 'Bare numbers without explanation can confuse or alarm families. Scores need context.',
  "Avoid discussing the child's strengths": 'Sharing strengths gives a balanced picture and builds trust. Leaving them out paints an incomplete picture.',
 }),
 'A preschool teacher notices that a 5-year-old cannot hop on one foot, draw a circle or use scissors. This child may need': ('Most children can hop on one foot, draw a circle and begin using scissors by about age 4 to 5. A 5-year-old who cannot do any of these may have a motor delay and should be screened.', {
  'Retention in kindergarten': 'Retention does not address a possible delay. Screening comes first to find out what support is needed.',
  'No attention': 'These milestones are usually met by age 5, so missing all of them deserves attention.',
  'A reading intervention': 'Hopping, drawing and cutting are motor skills. A reading intervention would not address them.',
 }),
 "A general education teacher refuses to implement a student's IEP accommodations. The special educator should": ('The IEP is a legal document, and every staff member responsible for it must carry out its accommodations. The special educator should explain this, offer help with implementation and bring in administration if the refusal continues.', {
  'Let it go': 'Letting it go denies the student required services and leaves the district out of compliance.',
  'Tell the parent to file a lawsuit': 'Sending a family to court skips the steps the school should take first to resolve the problem.',
  'Implement them secretly': 'Quietly covering for the teacher does not fix the problem, and the issue must be addressed openly.',
 }),
 'A teacher is writing a report on a student. A colleague reminds her to say "a student with autism" rather than "an autistic student." People-first language means': ('People-first language puts the person before the disability ("a student with autism"), and IDEA uses it. Many autistic and Deaf people prefer identity-first language ("autistic student"), so the best practice is to respect each person\'s or family\'s preference.', {
  'Never mentioning disability': 'People-first language still names the disability when it matters. It changes the order, not whether disability is mentioned.',
  'Using labels as nouns': 'Using a label as a noun, such as "the autistic" or "an LD," is exactly what people-first language avoids.',
  'Using medical terms only': 'People-first language is about putting the person first, not about using medical terms.',
 }),
 'A high school student with a learning disability is preparing for college. Self-advocacy instruction for students includes teaching them to': ('Self-advocacy instruction teaches students to understand their own disability and strengths, know their rights and ask for the accommodations they need. In college and work, adults must request accommodations themselves.', {
  'Rely on parents': 'Relying on parents does not prepare students for adult settings where they must speak for themselves.',
  'Avoid talking about their needs': 'Self-advocacy teaches students to talk about their needs, not avoid the subject.',
  'Hide their disability': 'Students learn how and when to disclose their disability and request supports, not to hide it.',
 }),
 'Three-cueing (guessing from pictures and context) is not recommended for beginning readers because': ('Three-cueing encourages beginning readers to guess words from pictures, context or the first letter instead of sounding them out. Reading research shows that skilled reading depends on decoding, so guessing builds a weak habit.', {
  'It requires technology': 'Three-cueing needs no technology. The concern is that it replaces decoding with guessing.',
  'It is required by IDEA': 'IDEA does not require three-cueing. Federal law calls for evidence-based instruction.',
  'It is too hard for children': 'Children can easily guess from pictures. The problem is that guessing keeps them from learning to decode.',
 }),
 'A student with autism becomes upset when the daily schedule changes unexpectedly. The most helpful proactive support is': ('Many autistic students find unexpected changes distressing. A visual schedule and advance notice (priming) make the day predictable and let the student prepare. Both are evidence-based practices.', {
  'Ignoring the reaction': 'Ignoring the reaction does not prevent distress. Proactive supports work better than waiting for upset.',
  'Removing the student from class when changes occur': 'Removing the student after changes is a reaction to the problem, not a proactive support.',
  'Never changing the schedule': 'Schedules sometimes have to change. The goal is to prepare the student for changes, not to avoid them.',
 }),
 'A student with autism covers his ears at fire drills but does not seem to notice when he scrapes his knee. Sensory processing differences in autism may include': ('Sensory processing in autism often varies by sense and setting. A student can be over-responsive to some input, such as fire alarms, and under-responsive to other input, such as pain, at the same time.', {
  'Over-responding to every kind of sound, light and touch': 'Sensory responses in autism are usually mixed. This student under-responds to pain, so he does not over-respond to everything.',
  'Under-responding to pain because of nerve damage at birth': 'Sensory differences in autism come from how the brain processes input, not from nerve damage at birth.',
  'Responding normally to touch but strongly to taste alone': 'Sensory differences can affect any sense, including touch. This student shows them in hearing and pain.',
 }),
 'Students read a passage where every seventh word offers three choices, and they circle the word that fits. This maze CBM measures': ('In a maze CBM, students read a passage silently and choose the correct word from three choices at regular intervals, such as every seventh word. It measures reading comprehension and can be given to a group, which suits older students.', {
  'Phonemic awareness with spoken sounds': 'Phonemic awareness is oral and uses spoken sounds. Maze uses printed text and word choices.',
  'Math reasoning with word problems': 'Maze is a reading measure. Math word problems are not part of it.',
  'Handwriting speed and legibility': 'Circling a word does not measure handwriting. The score is based on correct word choices.',
 }),
 'A state offers an alternate assessment based on alternate academic achievement standards. A teacher asks which students may take it. It is for': ('Alternate assessments based on alternate academic achievement standards (AA-AAAS) are for students with the most significant cognitive disabilities. ESSA caps their use at about 1 percent of all students assessed in each subject statewide.', {
  'English learners in their first year': 'English learners take the regular test, sometimes with language supports. They do not qualify for the alternate assessment because of language.',
  'Students with ADHD who need more time': 'Students with ADHD who need extra time take the regular test with accommodations.',
  'All students who have an IEP of any kind': 'Most students with IEPs take the regular test, with or without accommodations. The alternate is only for a small group.',
 }),
 "A fourth grader's report shows a percentile rank of 40 in reading. His father thinks this means he got 40% right. A percentile rank of 40 means the student scored": ('A percentile rank of 40 means the student scored as well as or better than 40 percent of the norm group. It is a rank among peers, not the percent of questions answered correctly.', {
  '40 raw points on the test': 'A percentile rank is not a raw score. Raw points are the number of items correct.',
  'Below 40 percent of the norm group': 'A percentile rank of 40 means he scored above or equal to 40 percent of peers, not below them.',
  '40 percent of items correct': 'Percentile ranks are not percent correct. A student could answer 70 percent correctly and still rank at the 40th percentile.',
 }),
 'At least one year before reaching the age of majority, the IEP must include': ("IDEA requires that, beginning at least one year before the student reaches the state's age of majority, the IEP include a statement that the student has been told which rights will transfer to them at that age.", {
  'A high school diploma': 'A diploma is earned at graduation. The IEP requirement is a notice about rights transfer.',
  'A college application': 'College applications may be part of transition planning, but they are not required in the IEP.',
  'A written job offer': 'A job offer is not an IEP requirement. The rule is about informing the student of rights transfer.',
 }),
 "A student's eye report says she is legally blind. A new teacher asks what that means. A student who is legally blind has": ('Legal blindness means central visual acuity of 20/200 or worse in the better eye with correction, or a visual field of 20 degrees or less. Many students who are legally blind still have some usable vision.', {
  'No vision at all in either eye': 'Having no vision at all is total blindness. Most people who are legally blind have some vision.',
  'Any need for corrective glasses': 'Needing glasses is very common and does not mean legal blindness.',
  'Color blindness in one or both eyes': 'Color blindness affects how colors are seen, not acuity or field, so it is not legal blindness.',
 }),
 'Precorrection means': ('Precorrection is a proactive strategy: the teacher reminds students of the expected behavior just before a situation where problems are likely, such as transitions or assemblies.', {
  'Correcting after misbehavior': 'Correcting after misbehavior is reactive. Precorrection happens before the problem behavior.',
  'Grading assignments early': 'Grading assignments early has nothing to do with behavior. Precorrection is a behavior strategy.',
  'Correcting tests': 'Correcting tests is about academic work. Precorrection is about prompting expected behavior.',
 }),
 'A parent completes a behavior rating scale on her son. The scale has a mean of 50, and his T-score is 70. This score is': ('T-scores have a mean of 50 and a standard deviation of 10. A T-score of 70 is two standard deviations above the mean, and on a scale where high scores show concern, that is usually considered clinically significant.', {
  'Below average compared with peers': 'A score of 70 is above the mean of 50, not below it.',
  'One standard deviation below the mean': 'One standard deviation below the mean would be a T-score of 40.',
  "Average for the student's age": 'Average is about 40 to 60. A score of 70 is well above that range.',
 }),
 'Section 504 of the Rehabilitation Act applies to': ("Section 504 bans disability discrimination in any program or activity that receives federal financial assistance. That includes nearly all public schools and most colleges, whatever the student's disability.", {
  'Colleges that accept state but not federal student aid': 'Coverage depends on receiving federal financial assistance. State aid alone does not trigger Section 504.',
  'Public schools that serve students who qualify under IDEA': 'Section 504 covers students with disabilities who are not eligible under IDEA too, as well as staff and visitors.',
  'Private employers with more than 15 workers in the state': 'Coverage of private employers with 15 or more workers comes from Title I of the ADA, not Section 504.',
 }),
 'A quiet student who rarely talks, avoids peers and seems sad most days may be showing': ('Persistent quietness, avoiding peers and sadness most days are internalizing signs, such as depression or anxiety. They are often overlooked because they do not disrupt class, so teachers should share concerns with the counselor or team.', {
  'Typical shyness needing no attention': 'Long-lasting sadness and withdrawal go beyond typical shyness and need attention.',
  'Giftedness': 'Nothing in these signs points to giftedness. They suggest emotional distress.',
  'A learning disability only': 'These signs are emotional, not academic. A learning disability alone would not explain sadness and withdrawal.',
 }),
 'The Picture Exchange Communication System (PECS) begins by teaching a child to': ('The Picture Exchange Communication System (PECS) begins with Phase 1, teaching the child to hand a picture to a partner in exchange for a desired item. Later phases build to sentences such as "I want ___."', {
  'Read short sentences aloud': "Reading sentences is far beyond PECS's first phase, which starts with a single picture exchange.",
  'Use sign language for words': 'PECS uses pictures, not sign language.',
  'Point to letters on a board': 'PECS does not start with letters. It uses picture symbols for items and actions.',
 }),
 'Title II of the ADA covers': ('Title II of the ADA covers state and local government entities, including public schools, colleges and transit. Title I covers employment, Title III covers public accommodations and Title IV covers telecommunications.', {
  'Private businesses open to the public, like stores': 'Private businesses open to the public, such as stores, are covered by Title III.',
  'Telephone and internet relay services for callers': 'Telephone and relay services are covered by Title IV.',
  'Private employers with 15 or more workers': 'Private employers with 15 or more workers are covered by Title I.',
 }),
 'Extended school year services must be provided when': ('Extended school year (ESY) services are decided case by case by the IEP team. They must be provided when the team finds they are needed for the student to receive FAPE, for example because of serious regression, and cannot be limited to certain disabilities or amounts.', {
  'The student failed a class during the school year': 'Failing a class is not the test. ESY depends on whether services are needed for FAPE.',
  'The student has a specific disability category': "ESY cannot be limited to certain disability categories. Every student's need is decided individually.",
  'The student has an IEP and the parent asks': 'A parent can ask, but the IEP team decides whether ESY is needed for FAPE.',
 }),
 'On the morning of the state test, a proctor offers a student with an IEP extra time because he "looks nervous." Testing accommodations on state assessments must be': ("Testing accommodations on state assessments must be listed in the student's IEP or 504 plan, allowed by state policy and used regularly in classroom instruction. A proctor cannot add them on the day of the test.", {
  'Chosen by the proctor on the day of the test': 'Proctors cannot choose accommodations on test day. They must be planned in the IEP or 504 plan.',
  'The same for every student in the school': "Accommodations are individual, based on each student's needs, not the same for everyone.",
  'Decided by the student before each section': 'Students do not decide accommodations section by section. They are set in advance by the team.',
 }),
 'A family settled an IDEA claim and then sued under the ADA for money damages. Perez v. Sturgis Public Schools (2023) held that': ("In Perez v. Sturgis Public Schools (2023), a unanimous Supreme Court held that IDEA's exhaustion requirement does not bar an ADA lawsuit seeking compensatory damages, because IDEA cannot provide that remedy.", {
  'All claims must exhaust IDEA procedures': 'Perez held that claims for remedies IDEA cannot provide, such as money damages, do not need to exhaust IDEA procedures.',
  'Settlements bar later suits': 'The case did not hold that settlements bar later suits. It addressed exhaustion for damages claims.',
  'ADA does not apply to schools': 'The ADA does apply to public schools. Perez allowed an ADA damages claim to proceed.',
 }),
 'A school psychologist notes that a new test has low reliability. She warns the team about how wide the score range will be. A test with low reliability will have': ("Reliability and the standard error of measurement (SEM) are inversely related. A test with low reliability has a larger SEM, so the confidence interval around a student's score is wider.", {
  'A smaller standard error': 'Low reliability means more measurement error, so the SEM is larger, not smaller.',
  'No measurement error at all': 'All tests have some measurement error. Low reliability means more of it.',
  'Higher validity as a result': "Reliability is needed for validity. Low reliability limits a test's validity.",
 }),
 'A student with a reading disability has a reading comprehension test read aloud to her. An assessment accommodation that changes what a test measures is called': ('A modification changes what a test measures, such as reading a reading test aloud. Scores from modified tests may not be comparable to standard scores.', {
  'A universal feature': 'Universal features are tools available to all students, such as a highlighter. They do not change what is measured.',
  'A designated support': 'Designated supports are tools given to students who need them. They do not change the construct being measured.',
  'A setting accommodation': 'Setting accommodations change where the test is taken. They do not change what is measured.',
 }),
 'A paraprofessional assigned to a classroom should': ("Paraprofessionals support instruction under a certified teacher's direction. Teachers plan, supervise and evaluate; paraprofessionals help carry out the plans.", {
  'Plan and write the IEP': 'The IEP is developed by the IEP team. A paraprofessional does not plan or write it.',
  "Run a student's instruction alone": "Paraprofessionals may work with students, but under a teacher's direction and plan.",
  'Assign grades on their own': "Grades are the teacher's responsibility. A paraprofessional may record data, but not assign grades alone.",
 }),
 'A teacher lists the behaviors of a student who often fights and refuses directions. Externalizing behaviors include': ('Externalizing behaviors are directed outward, such as aggression, defiance and disruption. Internalizing behaviors, such as anxiety, depression and withdrawal, are directed inward and are often missed because they disrupt less.', {
  'Withdrawal and anxiety': 'Withdrawal and anxiety are directed inward, so they are internalizing behaviors.',
  'Depression': 'Depression is directed inward, so it is an internalizing behavior.',
  'Social isolation': 'Social isolation is directed inward, so it is an internalizing behavior.',
 }),
 'Mnemonic strategies such as keyword and pegword methods help students': ('Mnemonic strategies, such as the keyword method (a sound-alike word and picture) and pegword method (rhyming number words), help students remember facts by linking them to memorable cues. Research by Mastropieri and Scruggs found strong effects for students with learning disabilities.', {
  'Build fine motor skills': 'Mnemonics are memory strategies. They do not build fine motor skills.',
  'Increase reading rate': 'Mnemonics help students remember information. They do not increase reading rate.',
  'Improve handwriting': 'Mnemonics are for memory, not handwriting.',
 }),
 'Under IDEA, emotional disturbance requires characteristics exhibited': ("IDEA's emotional disturbance definition requires one or more of five characteristics shown over a long period of time, to a marked degree, and adversely affecting educational performance. Examples include an inability to build relationships, inappropriate behavior, pervasive unhappiness and fears tied to school problems.", {
  'For at least one week': 'One week is too short. The characteristics must be present over a long period of time.',
  'Only at home, not school': 'The characteristics must adversely affect educational performance, so they must matter at school.',
  'Only in one class period': 'The characteristics must be marked and lasting, not limited to one class period.',
 }),
 'Errorless learning means': ('Errorless learning uses enough prompting at first that the student responds correctly, then fades the prompts gradually. It reduces frustration and keeps students from practicing errors.', {
  'Letting students fail first': 'Letting students fail first is the opposite of errorless learning, which prevents errors from the start.',
  'Grading with no errors': 'Errorless learning is a teaching method, not a grading method.',
  'Avoiding instruction': 'Errorless learning is active instruction with careful prompting, not avoiding instruction.',
 }),
 'A teacher uses a small-group routine in which students take turns leading discussion of a text. Reciprocal teaching uses which four strategies?': ('Reciprocal teaching, developed by Palincsar and Brown, uses four comprehension strategies: predicting, questioning, clarifying and summarizing. Students take turns leading the discussion.', {
  'Planning, drafting, revising and editing': 'Planning, drafting, revising and editing are the stages of the writing process.',
  'Reading, writing, speaking and listening': 'Reading, writing, speaking and listening are language domains, not reciprocal teaching strategies.',
  'Decoding, spelling, fluency and vocabulary': 'Decoding, spelling, fluency and vocabulary are literacy skills, not the four reciprocal teaching strategies.',
 }),
 'Reading a test aloud to a student is generally not permitted when': ('Reading a test aloud is usually not allowed when the test measures reading, because it would change what is being measured (decoding and reading comprehension). On math, science or history tests it is often allowed. Always check state policy.', {
  'The test measures math': 'Read-aloud is often allowed on math tests because it removes a reading barrier without changing the math being measured.',
  'The test measures science': 'Read-aloud is often allowed on science tests for the same reason: reading is not the skill measured.',
  'The test measures history': 'Read-aloud is often allowed on history tests because the content, not reading, is being measured.',
 }),
 'Schema-based instruction for math word problems teaches students to': ('Schema-based instruction teaches students to identify the type of word problem, such as change, group (combine) or compare, and represent it with a diagram before solving. It has strong research support.', {
  'Find key words such as "altogether"': 'Key words such as "altogether" can mislead. Schema instruction teaches students to look at the structure instead.',
  'Guess and check only': 'Guess and check is a trial-and-error strategy, not schema-based instruction.',
  'Skip word problems': 'Skipping word problems avoids the skill. Schema instruction gives students a reliable way to solve them.',
 }),
 'Lesson planning with backward design begins with': ("Backward design (Wiggins and McTighe's Understanding by Design) begins with identifying desired results, then deciding what evidence will show learning, then planning learning activities.", {
  'Choosing activities first': 'Choosing activities first is the "activity-focused" planning that backward design is meant to avoid.',
  'Choosing textbooks first': 'Starting with the textbook lets materials drive planning instead of goals.',
  'Writing the test last': 'In backward design, assessment evidence is planned second, before activities, not last.',
 }),
 'Universal Design for Learning recommends providing multiple means of': ("CAST's Universal Design for Learning guidelines are built on three principles: multiple means of engagement, representation, and action and expression. Version 3.0 (2024) keeps these three principles.", {
  'Reading, writing and math': 'Reading, writing and math are academic subjects, not UDL principles.',
  'Discipline, rewards and consequences': 'Discipline, rewards and consequences are behavior management terms, not UDL principles.',
  'Testing, grading and reporting': 'Testing, grading and reporting are assessment practices, not UDL principles.',
 }),
 "A teacher plots eight weeks of a student's oral reading fluency scores and draws a line through them. This trend line shows": ("A trend line is drawn through a student's actual data points to show the real rate of growth. The team compares its slope with the aimline (goal line) to decide whether the intervention is working.", {
  'The goal set for the year': 'The goal for the year is shown by the aimline, which connects baseline to the goal.',
  'The baseline data only': 'Baseline data come before intervention. The trend line summarizes progress over the weeks of data.',
  'The class average': "A class average is not part of an individual student's trend line.",
 }),
 'A student with spina bifida needs catheterization during the school day. Irving Independent School District v. Tatro (1984) established that': ('In Irving ISD v. Tatro (1984), the Supreme Court held that clean intermittent catheterization is a related service the school must provide, because it can be done by a school nurse or trained layperson rather than a physician.', {
  'Schools may refuse all health services': 'Tatro required the school to provide the health service. Schools cannot refuse all health services.',
  'Parents must pay for nursing': 'Tatro held that the school, not the parents, must provide the catheterization.',
  'Students with health needs must attend separate schools': 'Tatro supports access to school by providing the service. It did not require separate schools.',
 }),
 'The present levels of academic achievement and functional performance (PLAAFP) statement must describe': ("The PLAAFP describes the student's current academic and functional performance and how the disability affects involvement and progress in the general curriculum. Goals and services are built from it.", {
  "Only the student's test scores": 'Test scores are part of present levels, but the statement must also describe functional performance and how the disability affects progress.',
  "Only the parents' concerns about school": "Parent concerns are included in the IEP, but present levels must describe the student's performance, not only parent concerns.",
  'The placement decision': 'Placement is decided after the IEP is written, based on goals and services.',
 }),
 'Functional communication training teaches': ('Functional communication training (FCT) teaches a communication response that serves the same function as a problem behavior, such as asking for a break instead of throwing materials to escape a task.', {
  'Sign language for all students': 'FCT is individualized for a student with problem behavior. It does not teach sign language to all students.',
  'Compliance and nothing else': 'FCT teaches a replacement communication skill, not compliance alone.',
  'Speech articulation practice': 'Articulation practice improves speech sounds. FCT teaches a way to communicate a need.',
 }),
 'A student reads accurately but very slowly. The most appropriate focus is': ('Reading accurately but slowly points to a fluency need. Repeated reading, reading a passage several times with feedback, builds speed and expression.', {
  'Phonemic awareness drills': 'Phonemic awareness drills help with early decoding. This student already reads words accurately.',
  'Letter-name practice': 'Accurate reading shows the student already knows letter names and sounds.',
  'Handwriting practice': 'Handwriting practice builds writing, not reading fluency.',
 }),
 'Pre-employment transition services under WIOA include': ('Under WIOA, vocational rehabilitation agencies provide pre-employment transition services to students with disabilities: job exploration counseling, work-based learning, counseling on postsecondary options, workplace readiness training and instruction in self-advocacy.', {
  'Medical treatment and therapy paid for by the state': 'Pre-employment transition services are career preparation, not medical treatment.',
  'College tuition payments for students after graduation': 'Pre-ETS do not pay college tuition. They help students explore and prepare for education and work.',
  'A full-time job placed and paid for by the agency': 'Pre-ETS prepare students for work. They do not guarantee a paid job.',
 }),
 "A behavior intervention has reduced a student's hitting, and the team wants to show the intervention caused the change. A multiple-baseline design across settings is useful when": ('A multiple-baseline design introduces an intervention at staggered times across settings, behaviors or students. It shows the intervention caused change without withdrawing it, which is useful when removing a working intervention would be wrong, as with hitting.', {
  'Only one setting exists': 'A multiple-baseline design across settings needs at least two or three settings.',
  'No baseline can be collected': 'Each setting needs its own baseline data before the intervention starts.',
  'The behavior is dangerous and must be reinforced': 'Dangerous behavior should never be reinforced. The design is chosen because withdrawal would be unethical.',
 }),
 'A student returns to school after a fall from a bike caused a brain injury. The team considers the TBI category. Under IDEA, traumatic brain injury refers to': ('IDEA defines traumatic brain injury as an acquired injury to the brain caused by external physical force, such as a fall or crash. It excludes injuries that are congenital, degenerative or caused by birth trauma.', {
  'A congenital brain condition': 'Congenital brain conditions are present from birth, and IDEA excludes them from TBI.',
  'An injury from birth trauma': "Injuries caused by birth trauma are excluded from IDEA's TBI definition.",
  'A stroke at any age': 'A stroke is an internal event, not an injury from external force, so it is not TBI under IDEA.',
 }),
 'A team is assessing adaptive behavior for a student with a possible intellectual disability. A new teacher asks what areas it covers. Adaptive behavior includes': ('Adaptive behavior has three domains: conceptual (language, money, time, number concepts), social (relationships, following rules, responsibility) and practical (self-care, daily routines, safety, using transportation).', {
  'Reading, writing and math achievement scores': 'Academic achievement is measured separately with achievement tests. Adaptive behavior covers everyday skills.',
  'Gross and fine motor skills used in daily life': 'Motor skills may be noted, but the three adaptive domains are conceptual, social and practical.',
  'Verbal and nonverbal scores from an IQ test': 'IQ is measured separately. Intellectual disability requires deficits in both IQ and adaptive behavior.',
 }),
 'A fall screener shows a kindergartner knows only 3 letter names and cannot rhyme. The next step is to': ('A screener flags risk; it does not diagnose. The next step is targeted early literacy help (such as letter names and rhyming), progress monitoring to see how the child responds, and further assessment if progress stays slow.', {
  'Label the child with a learning disability now': 'A screener cannot identify a learning disability. That needs a full evaluation, and many children catch up with early help.',
  'Retain the child in kindergarten next year': 'Retention is not an evidence-based response to low screening scores. Targeted instruction comes first.',
  'Wait until third grade to see if it resolves': 'Waiting until third grade lets reading problems grow. Early help in kindergarten is far more effective.',
 }),
 'Math fact fluency is best built through': ('Math fact fluency builds best when students first learn strategies that make facts meaningful (such as doubles or making ten), then practice in brief, frequent timed sessions. Fluent facts free working memory for problem solving.', {
  'Memorization without understanding': 'Memorizing without understanding leaves students with no strategy when they forget a fact.',
  'Avoiding practice altogether': 'Fluency needs practice. Avoiding practice means facts never become automatic.',
  'Calculators and nothing else': 'Calculators can support access to harder math, but they do not build fact fluency.',
 }),
 'A special educator is scheduled to give a standardized achievement test. Before administering a standardized test, the examiner must': ('Standardized tests must be given by a trained examiner who follows the exact procedures in the manual. Changing directions, skipping items or giving hints makes the norms invalid, unless the change is a documented, allowed accommodation.', {
  'Skip the practice items': 'Practice items are part of the standardized procedure and help the student understand the task.',
  'Change directions to fit the student': "Changing directions breaks standardization, so the student's score cannot be compared with the norms.",
  'Give hints when the student struggles': 'Giving hints breaks standardization and inflates the score, making it invalid.',
 }),
 'A teacher wants to count how many times a student throws objects during reading. Each throw has a clear start and end. Event recording is appropriate for': ('Event (frequency) recording counts how many times a behavior happens. It fits discrete behaviors with a clear start and end, such as throwing objects.', {
  'Long tantrums lasting many minutes': 'Long tantrums are better measured by duration recording, which records how long each lasts.',
  'Time spent on task during class': 'Time on task is measured by duration or time sampling, not by counting events.',
  'How long a student takes to start work': 'How long a student takes to start work is measured with latency recording.',
 }),
 'A team is assessing a ten-year-old with a possible intellectual disability. They use an adaptive behavior scale such as the Vineland. This scale gathers information from': ('Adaptive behavior scales such as the Vineland gather information from people who know the student well, such as parents, teachers or caregivers, about everyday skills. Deficits in adaptive behavior are required for intellectual disability eligibility.', {
  'The student alone through self-report': "Adaptive behavior scales for children rely on adult informants. A ten-year-old's self-report would not give reliable information on daily skills.",
  "The psychologist's observation alone": 'The psychologist may observe, but the scale is built on reports from adults who see the student daily.',
  'School records and nothing else': 'Records alone do not describe everyday living skills. The scale uses informant interviews or ratings.',
 }),
 'A parent wants to file a state complaint about services her son missed. A state complaint must allege a violation that occurred': ('Under IDEA, a state complaint must allege a violation that happened not more than one year before the state receives the complaint. The state then has 60 days to issue a decision, with limited extensions.', {
  'Within five years': 'Five years is far too long. The limit is one year.',
  'Within 30 days': 'Thirty days is too short. The limit is one year.',
  'At any time': 'There is a time limit. The violation must have occurred within the past year.',
 }),
 "A student with a food allergy didn't qualify for a 504 plan years ago but may now. The ADA Amendments Act of 2008 affected schools by": ('The ADA Amendments Act of 2008 broadened the definition of disability. Mitigating measures such as medication are not considered (except ordinary glasses), and more major life activities count, so more students qualify for Section 504 protections.', {
  'Requiring IEPs for all': 'IEPs are under IDEA. The ADA Amendments Act did not require IEPs for all students.',
  'Eliminating 504 plans': 'The act strengthened Section 504 coverage; it did not eliminate 504 plans.',
  'Narrowing eligibility': 'The act broadened eligibility, reversing court decisions that had narrowed it.',
 }),
 'Cognitive strategy instruction teaches students': ('Cognitive strategy instruction teaches students a series of steps for a task along with self-checks (metacognition), such as "Solve It!" for math word problems: read, paraphrase, visualize, plan, estimate, compute and check.', {
  'Relying on the teacher': 'Strategy instruction builds independence, which is the opposite of relying on the teacher.',
  'Test-taking tricks only': 'Cognitive strategies apply to learning tasks broadly, not only test-taking tricks.',
  'Memorizing answers': 'Memorizing answers does not teach a process students can use on new problems.',
 }),
 'The expanded core curriculum for students with visual impairments includes': ('The expanded core curriculum for students with visual impairments covers skills sighted students learn incidentally: orientation and mobility, braille and other compensatory skills, assistive technology, independent living, social interaction, career education and self-determination.', {
  'Large print versions of every regular textbook': 'Large print textbooks are an accommodation for accessing content, not part of the ECC.',
  'The general academic subjects taught to all students': 'The general academic subjects are the core curriculum. The ECC is taught in addition to it.',
  "Eye exercises designed to improve the student's vision": 'The ECC teaches skills, not eye exercises or vision therapy.',
 }),
 'A parent asks that her son be taught only through hands-on activities because she believes he is a kinesthetic learner. Learning-styles matching is': ('Teaching to a student\'s preferred "learning style" (the meshing hypothesis) has not been shown to improve achievement. Pashler and colleagues (2008) found no adequate evidence for it. Using several ways to present content helps all learners, but not because of matched styles.', {
  'The strongest evidence-based practice': 'Evidence for learning-styles matching is weak. It is not an evidence-based practice.',
  'Required by IDEA': 'IDEA does not mention or require learning-styles matching.',
  'The basis of UDL': 'UDL offers multiple means of representation for all learners. It is not based on matching learning styles.',
 }),
 'A third grader understands stories read aloud but struggles to read words and spell them correctly. Dyslexia is best described as': ('The International Dyslexia Association describes dyslexia as a specific learning disability marked by trouble with accurate or fluent word reading and spelling, usually caused by a weakness in the phonological part of language. Listening comprehension is often strong.', {
  'Seeing letters backward from a vision problem': 'Dyslexia is not a vision problem. Reversing letters is common in all young writers and is not the core of dyslexia.',
  'A form of intellectual disability': 'Dyslexia is a specific learning disability. Students with dyslexia often have average or above-average intelligence.',
  'A disorder of attention and focus': 'Trouble with attention and focus describes ADHD, which can co-occur with dyslexia but is separate.',
 }),
 'A reading specialist listens to a student read aloud and marks each substitution, omission and self-correction. This miscue analysis examines': ('Miscue analysis examines errors (miscues) in oral reading, such as substitutions, omissions and self-corrections. The pattern shows whether a reader relies on meaning, sentence structure or letter cues.', {
  'Math computation errors': 'Miscue analysis studies reading errors, not math computation errors.',
  'Spelling errors only': 'Miscue analysis looks at oral reading, not spelling.',
  'Behavior during reading': 'Behavior during reading is not the focus. Miscue analysis studies the words the student reads in error.',
 }),
 'A district reviews whether its new science test covers all the standards taught in the unit. This review concerns content validity, which is about': ('Content validity is about whether a test\'s items represent the full content domain it is meant to measure, such as all the standards taught in a unit. A math test with only addition items would lack content validity for "grade 4 math."', {
  'Correlation with another test': 'Correlation with another test is criterion-related validity, not content validity.',
  'Agreement between raters': 'Agreement between raters is interrater reliability.',
  'Stability of scores over time': 'Stability of scores over time is test-retest reliability.',
 }),
 'A special educator is planning a comprehensive reading program for students with reading disabilities. The five components of reading named by the National Reading Panel are': ('The National Reading Panel (2000) named five essential components of reading instruction: phonemic awareness, phonics, fluency, vocabulary and comprehension.', {
  'Spelling, grammar, handwriting, reading and writing': "Spelling, grammar and handwriting are writing skills. They are not the NRP's five components of reading.",
  'Decoding, encoding, spelling, reading and math': "Encoding and math are not among the NRP's five components.",
  'Sight words, phonics, spelling, writing and speaking': "Sight words, spelling, writing and speaking are not the NRP's five components.",
 }),
 'Instructional time is used best when teachers': ('Academic engaged time strongly predicts achievement. Efficient routines for transitions, materials and starting class protect instructional time so more of the day goes to learning.', {
  'Allowing long transitions': 'Long transitions waste instructional time and often lead to behavior problems.',
  'Starting class late': 'Starting late cuts directly into learning time.',
  'Doing non-instructional tasks': 'Non-instructional tasks during class time take minutes away from teaching.',
 }),
 "A student's ADHD limits his alertness and hurts his grades, and he needs specialized instruction. Under IDEA, such a student is most often served under": ('IDEA names ADHD as an example of a condition that can qualify under other health impairment (OHI) when it limits strength, vitality or alertness and adversely affects educational performance. A student may also have a co-occurring SLD.', {
  'Developmental delay': 'Developmental delay is for young children, usually ages 3 through 9, and is not tied to ADHD.',
  'Specific learning disability': 'ADHD is not a specific learning disability, though the two often occur together.',
  'Emotional disturbance': 'ADHD is not emotional disturbance, though a student could have both.',
 }),
 'Significant disproportionality under IDEA concerns': ('Significant disproportionality concerns over-identification (or overrepresentation) of students by race or ethnicity in special education, placement or discipline. States review data every year, and districts found to have it must set aside IDEA funds for comprehensive coordinated early intervening services.', {
  'Too few special education teachers': 'Teacher shortages are a separate staffing issue, not disproportionality.',
  'Funding gaps between states': 'Funding gaps between states are not what the term refers to.',
  'Gender differences in sports': 'Gender differences in sports are unrelated to IDEA disproportionality.',
 }),
 'A teacher is studying how the right to schooling for children with disabilities began. PARC v. Pennsylvania (1971) and Mills v. Board of Education (1972) established': ('PARC v. Pennsylvania (1971) and Mills v. Board of Education (1972) established that children with disabilities have a right to a free public education. Mills held that a lack of funds could not justify excluding them. These cases led to P.L. 94-142 in 1975.', {
  'The ADA': 'The ADA is a federal law passed in 1990, not a result of these court cases.',
  'Section 504': 'Section 504 is part of the Rehabilitation Act of 1973, a statute, not these cases.',
  'RTI': 'Response to intervention came decades later, mainly through IDEA 2004.',
 }),
 'The least restrictive environment requires that': ('The least restrictive environment means students with disabilities are educated with peers without disabilities to the maximum extent appropriate. Removal happens only when education in regular classes with supplementary aids and services cannot be achieved satisfactorily.', {
  'Full-time general education for all': "LRE does not require full-time general education for every student. The right setting depends on the student's needs.",
  'Placement by disability category': "Placement must be based on the student's individual needs, not on the disability category.",
  "Placement by what's available": 'Placement cannot be based on what is available or convenient for the district.',
 }),
 "A student's hearing loss came from repeated ear infections and is being treated by a doctor. Which hearing loss is caused by a problem in the outer or middle ear and is often medically treatable?": ('Conductive hearing loss comes from a problem in the outer or middle ear, such as fluid, wax or a damaged eardrum, and is often medically treatable. Sensorineural loss involves the inner ear or auditory nerve and is usually permanent.', {
  'Central auditory': 'Central auditory problems involve how the brain processes sound, not the outer or middle ear.',
  'Sensorineural': 'Sensorineural loss involves the inner ear or auditory nerve and is usually permanent.',
  'Mixed only': 'Mixed hearing loss combines conductive and sensorineural loss, so it includes an inner ear part.',
 }),
 'Least-to-most prompting begins with': ('In least-to-most prompting, the teacher starts with the least intrusive prompt (such as a gesture) and moves to more help only if the student does not respond. It fits skills the student partly knows. Most-to-least begins with full help for new skills.', {
  'No prompts at all': 'Least-to-most is a prompting system, so it does use prompts; it starts with the lightest one.',
  'Modeling and nothing else': 'Modeling may be one level in the hierarchy, but the system moves through several prompt levels.',
  'Full physical guidance first': 'Starting with full physical guidance is most-to-least prompting.',
 }),
 "A team is unsure whether a student's low scores reflect a disability or a lack of past teaching. They use dynamic assessment, which means": ('Dynamic assessment uses a test, teach, retest approach. By seeing how quickly a student learns with brief teaching, the team can tell a lack of past teaching apart from a disability. It can reduce bias for English learners and culturally diverse students.', {
  'Group IQ tests for all students': 'Group IQ tests are static, standardized measures. Dynamic assessment includes teaching during the assessment.',
  'Speeded tests with strict time limits': 'Speeded tests measure performance under time pressure, not learning potential.',
  'Static tests given only once': 'Static tests given once show only current performance. Dynamic assessment looks at learning in action.',
 }),
 "A teacher considers how a student's family, school, neighborhood and culture all shape his learning. Bronfenbrenner's ecological systems theory emphasizes": ("Bronfenbrenner's ecological systems theory describes nested systems around a child: the microsystem (family, school), mesosystem (links among them), exosystem (such as a parent's job), macrosystem (culture) and chronosystem (change over time). They all interact to shape development.", {
  'Fixed stages of thinking': "Fixed stages of thinking describe Piaget's theory.",
  'Genetic factors and nothing else': 'Bronfenbrenner focused on environments and their interactions, not genetics alone.',
  'Classical conditioning': "Classical conditioning is Pavlov's theory of learning by association.",
 }),
 'Intensifying an intervention may include': ("Intervention intensity can be increased with more time, smaller groups, more practice and feedback, or more explicit instruction. The National Center on Intensive Intervention's taxonomy adds dosage, alignment, attention to transfer and individualization.", {
  'Reducing practice time': 'Reducing practice time makes an intervention less intense, not more.',
  'Adding more students to the group': 'Larger groups mean less individual attention, which lowers intensity.',
  'Changing programs each week': 'Changing programs weekly does not intensify instruction and gives too little time to judge any program.',
 }),
 "A general education teacher refuses to give a student the extended time listed in his IEP. When a conflict arises with a colleague over a student's accommodations, the best first step is to": ("Accommodations in the IEP are required, but most disagreements are solved through collaboration. Meeting privately, listening to the colleague's concerns, reviewing what the IEP requires and problem-solving together is the professional first step.", {
  'Report the colleague to the principal immediately': 'Going straight to the principal skips collaboration. Administrators are brought in if direct problem-solving fails.',
  'Ignore it': 'Ignoring the issue leaves the IEP unimplemented, which denies the student required supports.',
  'Discuss it with parents first': "Discussing a colleague's practice with parents first is unprofessional. Resolve it with the colleague and the school first.",
 }),
 'A student with asthma needs extra breaks and access to her inhaler but no specialized instruction. A Section 504 plan can provide': ('A Section 504 plan provides accommodations, modifications and related services so a student with a disability has equal access to school, without requiring specially designed instruction. Students with IEPs are also protected by Section 504.', {
  'Only specially designed instruction': 'Specially designed instruction is provided through an IEP under IDEA. A 504 plan focuses on access.',
  'Only medical care': 'A 504 plan can include health services, but it also provides classroom and testing accommodations.',
  'Private school tuition': 'Section 504 does not pay private school tuition.',
 }),
 'A student with an emotional and behavioral disorder often leaves his seat and argues. The team plans his support. He is most likely to benefit from': ('Students with emotional and behavioral disorders benefit from clear, consistent rules and routines plus function-based supports that address why the behavior happens. Positive relationships also reduce problem behavior.', {
  'Ignoring all behavior, good and bad': 'Ignoring all behavior means appropriate behavior goes unrecognized too, and problem behavior often continues.',
  'Isolated seating for the whole day': 'Isolating a student for the whole day removes him from instruction and peers and does not teach new behavior.',
  'Frequent out-of-school suspensions': 'Frequent out-of-school suspensions cost learning time and often make behavior worse.',
 }),
 'Speech or language impairment includes': ("IDEA's speech or language impairment category covers communication disorders such as stuttering, impaired articulation, a language impairment or a voice impairment that adversely affects educational performance. Dialect and second-language differences are not disorders.", {
  'Stuttering and nothing else': 'Stuttering is one example, but the category also covers articulation, language and voice impairments.',
  'Foreign accents': 'A foreign accent reflects learning a new language, not an impairment.',
  'Dialect differences': 'Dialect differences are normal language variations, not impairments.',
 }),
 'Task analysis means': ('Task analysis breaks a complex skill into small, ordered steps, such as the steps of brushing teeth. The steps can then be taught with chaining and used to measure progress.', {
  'Analyzing test results': 'Analyzing test results is data review, not task analysis.',
  'Reviewing a student file': "Reviewing a student's file is part of planning, not task analysis.",
  'Assigning tasks to aides': 'Assigning tasks to aides is staff scheduling, not task analysis.',
 }),
 'A transition team wants to know which daily living skills an 18-year-old with significant disabilities can do on his own. Their functional skills assessment might use': ('Functional skills, such as shopping, cooking or using transportation, are best measured by watching the student do real tasks in natural settings where they actually happen. That shows what he can do on his own.', {
  'A reading test scored against national norms': 'A reading test shows reading level, not whether he can do daily living tasks.',
  'An IQ test given in a quiet testing room': 'An IQ score does not show which everyday tasks he can do independently.',
  'His grades from his academic classes': 'Academic grades do not measure daily living skills.',
 }),
 "A school psychologist wants to know how a student's reading compares with others her age across the nation. A norm-referenced test is most useful for": ("A norm-referenced test compares a student's performance with a large, representative peer group, such as same-age students nationwide. The norms must be recent and include students like the one tested.", {
  'Checking mastery of a specific skill': 'Checking mastery of a specific skill is the job of a criterion-referenced test.',
  'Monitoring progress every week': 'Weekly progress monitoring uses curriculum-based measurement (CBM), not norm-referenced tests.',
  'Grading daily classwork': 'Norm-referenced tests are not used for grading daily classwork.',
 }),
 'An Individualized Family Service Plan (IFSP) differs from an IEP because it': ('An Individualized Family Service Plan (IFSP) is used under IDEA Part C for children from birth to age three. It is family-centered, includes outcomes for the family, provides services in natural environments such as the home and is reviewed every six months.', {
  'It is used for high school students': 'IFSPs serve infants and toddlers from birth to three, not high school students.',
  'It does not involve parents': 'Families are central to the IFSP; it includes family outcomes and priorities.',
  'It has no goals or outcomes': 'IFSPs include measurable outcomes for the child and family.',
 }),
 "A parent asks what 'FAPE' means in her son's IEP meeting. FAPE under IDEA means special education and related services that are": ("Under IDEA (34 CFR 300.17), FAPE is special education and related services provided at public expense, under public supervision, meeting state standards and following the IEP. Rowley held that FAPE does not require maximizing a child's potential.", {
  'The same as for all students': "FAPE is individualized to each student's needs, not the same for all students.",
  'The best possible education': 'The Supreme Court in Rowley rejected "the best possible education" as the standard.',
  'Provided only in separate settings': 'The least restrictive environment rule favors general education. FAPE is not limited to separate settings.',
 }),
 'A 15-year-old with a learning disability is trying out different friend groups and interests. According to Erikson, the central task of adolescence is': ("In Erikson's theory, adolescence centers on identity versus role confusion. Teens explore values, interests and goals to form a sense of who they are, which matters for transition planning and self-determination.", {
  'Industry versus inferiority': 'Industry versus inferiority is the school-age stage, about ages 6 to 12.',
  'Autonomy versus shame and doubt': 'Autonomy versus shame and doubt is the toddler stage.',
  'Generativity versus stagnation': 'Generativity versus stagnation belongs to middle adulthood.',
 }),
 'A teacher learns that a student has lived through several adverse childhood experiences. She notices he has trouble focusing. ACEs can affect learning because': ('Adverse childhood experiences (ACEs) can cause chronic stress that affects brain development, attention, memory and emotional regulation. Trauma-informed practice emphasizes safety, relationships and predictable routines.', {
  'They always cause intellectual disability': 'ACEs do not always cause intellectual disability. Their effects vary widely, and supports help.',
  'They have no effect on school': 'ACEs can affect learning and behavior at school through stress on attention and memory.',
  'They affect only physical health': 'ACEs are linked to both physical and mental health and to learning, not only physical health.',
 }),
 'Grading for a student with an IEP should': ('Grading for a student with an IEP should follow any grading decisions in the IEP and use clear criteria. Report cards cannot reveal disability status, though modified grading can be explained to parents.', {
  'Always be pass/fail for students with IEPs': 'IDEA does not require pass/fail grading for students with IEPs. Grading is decided individually.',
  "Ignore the IEP's grading accommodations": 'Grading accommodations in the IEP must be followed.',
  'Be decided by the student': "Students do not decide their own grades. Grading follows the IEP and the teacher's criteria.",
 }),
 'Two co-teachers split a class in half to allow more discussion. In parallel teaching, the two teachers': ('In parallel teaching, the class is split into two groups, and each teacher teaches the same content to one half at the same time. The smaller groups allow more discussion and participation.', {
  'Teach different content to rotating groups': 'Teaching different content to rotating groups is station teaching.',
  'Team teach the whole class': 'Both teachers delivering one lesson to the whole class is team teaching.',
  'Observe each other': 'One teacher leading while the other collects data is one teach, one observe.',
 }),
 "A principal asks whether students with disabilities count in the school's accountability results. The Every Student Succeeds Act requires that students with disabilities": ('The Every Student Succeeds Act (2015), which replaced No Child Left Behind, requires students with disabilities to be included in state assessments and accountability systems, with their results reported as a separate subgroup.', {
  'Be excluded from testing': 'Students with disabilities must be included in testing, not excluded.',
  'Take only alternate assessments': 'Most students with disabilities take the general test, with or without accommodations. Only a small group takes alternate assessments.',
  'Have separate standards': "Students with disabilities are held to the state's academic standards, with alternate standards only for those with the most significant cognitive disabilities.",
 }),
 'A team is choosing supports for a student with slow processing speed. Which is an accommodation rather than a modification?': ('Accommodations change how a student accesses or shows learning but keep the same expectations. Extended time on the same test is an accommodation; modifications change what is learned or expected.', {
  'Fewer and easier test items': 'Fewer and easier items change the content and difficulty of the test, so it is a modification.',
  'Grading on different standards': 'Grading on different standards changes the expectation, so it is a modification.',
  'Replacing the grade-level text with a first-grade text': 'A first-grade text in place of the grade-level text changes the content, so it is a modification.',
 }),
 'The continuum of alternative placements must include': ('IDEA requires a continuum of alternative placements: instruction in general classes, special classes, special schools, home instruction and instruction in hospitals and institutions, plus supplementary services such as resource rooms.', {
  'Special schools and residential programs outside the district': 'That list leaves out general classes and other less restrictive options that must be available.',
  'Resource rooms and self-contained classes in one building': 'Resource rooms and self-contained classes are part of the continuum, but it must also include general classes, special schools, home and hospital.',
  'General education classes with co-teaching support': 'General education with co-teaching is one option. The continuum must include the full range of placements.',
 }),
 'A response accommodation is': ('Response accommodations change how a student shows what they know, such as dictating to a scribe, using speech-to-text or answering orally. The content and standard stay the same.', {
  'Large-print test booklets': 'Large print changes how information is presented to the student, so it is a presentation accommodation.',
  'Preferential seating near the board': 'Preferential seating changes where the student sits, so it is a setting accommodation.',
  'Frequent breaks during testing': 'Frequent breaks change the timing or scheduling of the test, so they are a timing accommodation.',
 }),
 "After the school's evaluation, a parent believes the testing missed her son's dyslexia and disagrees with the results. She may request": ("When a parent disagrees with the district's evaluation, IDEA lets her request an independent educational evaluation (IEE) at public expense. The district must either pay for it or file for due process to show its own evaluation was appropriate.", {
  'Transfer to a new school': 'Changing schools does not address her disagreement with the evaluation results.',
  'A different classroom teacher': 'A different teacher does not change the evaluation. The IEE is the remedy for disputed results.',
  'Removal of the IEP': 'Removing the IEP would end services. Her concern is that the evaluation missed a need, not that services should stop.',
 }),
 'A parent asks how she will know whether her son is meeting his IEP goals this year. Under IDEA, progress monitoring for IEP goals must be': ('IDEA (34 CFR 300.320(a)(3)) requires the IEP to describe how progress toward annual goals will be measured and when periodic reports will be given to parents, such as with report cards.', {
  'Optional for the special education teacher': 'Progress monitoring and reporting are required parts of the IEP, not optional.',
  'Done only once a year at the annual review': 'Progress reports are periodic during the year, often each grading period, not only at the annual review.',
  'Done only by the school psychologist': 'Teachers and service providers usually collect progress data. It is not limited to the school psychologist.',
 }),
 'A graphic organizer helps students with learning disabilities by': ('Graphic organizers, such as concept maps and story maps, show how ideas relate visually. They help students with learning disabilities organize information, understand text and plan writing.', {
  'Replaces instruction': 'Graphic organizers support instruction; they do not replace teaching.',
  'Tests vocabulary': 'Graphic organizers are learning tools, not vocabulary tests.',
  'Lengthens assignments': 'Graphic organizers make tasks clearer, not longer.',
 }),
 "A district argues that a student's full-time nursing care costs too much to provide. Cedar Rapids v. Garret F. (1999) held that": ('In Cedar Rapids v. Garret F. (1999), the Supreme Court held that continuous nursing services a student needs to attend school are related services the district must provide, regardless of cost, as long as a physician is not required. Physician services stay excluded except for diagnosis and evaluation.', {
  'Only physicians may provide services': 'The services in the case could be done by a nurse or trained aide, not only by a physician.',
  'Schools may refuse costly services': 'The Court held that cost was not a defense for refusing required health services.',
  'Nursing is a medical service excluded from IDEA': 'Nursing services that do not require a physician are school health services, a related service under IDEA.',
 }),
 "A teacher marks on a grid the times of day when a student's outbursts happen across two weeks. This scatterplot in behavior assessment shows": ('A scatterplot in behavior assessment marks when a behavior happens across the school day over several days or weeks. It shows times, activities or people linked to peaks in behavior, which guides a functional behavioral assessment.', {
  'The distribution of IQ scores': 'A behavior scatterplot is not used to show IQ scores. It shows when behaviors occur.',
  "Students' reading levels": 'Reading levels are measured with reading assessments, not a behavior scatterplot.',
  'Grades over the year': 'Grades over a year are shown on a grade report. The scatterplot tracks behavior by time of day.',
 }),
 'When evaluating an English learner for a possible disability, the team should': ('IDEA requires evaluations in the language and form most likely to give accurate information. For an English learner, the team should test in her native language where possible and look at skills in both languages to tell language learning apart from a disability.', {
  'Wait until she is fully proficient': 'IDEA does not require waiting until a student is fully proficient in English. Delay can deny needed services.',
  'Use only English IQ tests': 'Using only English IQ tests mostly measures English skills, which makes results biased.',
  'Assume all struggles are language': 'Assuming every struggle is about language can miss a real disability. The team must look carefully at both.',
 }),
 'The procedural safeguards notice must be given': ("The procedural safeguards notice must go to parents once a year, plus at initial referral or a parent's request for evaluation, the first state complaint or due process complaint in a school year, a disciplinary change of placement, and whenever parents ask.", {
  'At graduation and whenever the student changes schools within the district': 'Graduation and changing schools in a district are not among the required times.',
  'When the parent requests a copy, and at no other time during the year': 'Giving it only on request is not enough. It must also be given once a year and at the key events listed in IDEA.',
  'At every monthly progress report sent home to the family': 'IDEA does not require it with monthly progress reports.',
 }),
 'Transition-age students should be invited to IEP meetings when': ("IDEA requires the school to invite the student to any IEP meeting that will consider postsecondary goals and transition services. Students' own preferences and interests are central to transition planning.", {
  'The student has finished all graduation requirements': 'Transition planning starts years before graduation. Inviting the student only after requirements are done is too late.',
  'The student turns 21 and is about to leave school services': 'Students should be invited much earlier, by age 16 or when transition is discussed, not at 21.',
  'The parents are unable to attend the meeting themselves': "The rule is based on the meeting's purpose, not on whether parents can attend.",
 }),
 'When teaching a new skill to a student with significant disabilities, the first step is to': ('Systematic instruction for a new skill starts by defining the skill and its steps (task analysis) and planning how prompts will be given and faded, along with reinforcement and data collection.', {
  'Begin with independent practice': 'Independent practice comes after the skill is taught with prompts and feedback, not first.',
  'Test repeatedly with no instruction': 'Repeated testing without teaching measures what the student cannot do; it does not build the skill.',
  'Wait for the student to seem ready': 'Waiting for readiness wastes time. Systematic teaching builds the skill step by step.',
 }),
 'Postsecondary goals in the IEP must address': ('IDEA requires measurable postsecondary goals in education or training and employment, and in independent living skills where appropriate. They must be based on age-appropriate transition assessments.', {
  'Independent living skills such as cooking, budgeting and banking': 'Independent living goals are added when appropriate, but goals for education or training and employment are always required.',
  'A job found before the student turns 18, with no further training planned': 'A job alone is not enough. Goals must also address education or training after high school.',
  'College admission and a scholarship to pay for the first year': 'College admission and a scholarship cover only education. Goals must address employment, and training can include more than college.',
 }),
 'A psychologist reports that a student earned a scaled score of 7 on a subtest. A subtest scaled score of 7 (mean 10, SD 3) is': ('Subtest scaled scores have a mean of 10 and SD of 3. A score of 7 is 10 - 3, one standard deviation below the mean, about the 16th percentile.', {
  'Average': 'The average range for scaled scores is about 8 to 12. A 7 falls just below it.',
  'Two standard deviations below': 'Two standard deviations below the mean would be a scaled score of 4.',
  'Above average': 'A 7 is below the mean of 10, not above it.',
 }),
 'A high school senior with an IEP asks how she will get accommodations in college. In college, students with disabilities must typically': ('In college, IDEA no longer applies; Section 504 and the ADA do. Students must disclose their disability to the disability services office, provide documentation and request accommodations themselves.', {
  'Have their parents request services': 'In college, students, not parents, request services, and privacy rights belong to the student.',
  'Rely on their high school IEP to transfer automatically': 'High school IEPs do not transfer automatically. Colleges use their own process, though an IEP can be part of the documentation.',
  'Receive modifications to course standards': 'Colleges provide access through accommodations. They do not lower or modify course standards.',
 }),
 'A teacher tells her class they will all earn extra recess if every student turns in homework this week. A group contingency in which the whole class earns a reward when everyone meets a goal is': ('In an interdependent group contingency, the whole group earns a reward only when everyone (or the group as a whole) meets the goal. The Good Behavior Game is an evidence-based example.', {
  'Noncontingent': 'Noncontingent reinforcement gives rewards on a schedule regardless of behavior, so it does not depend on the goal.',
  'Independent': 'An independent group contingency rewards each student who meets the goal, separately from others.',
  'Dependent': 'A dependent group contingency rewards the whole group based on the behavior of one or a few students.',
 }),
 'Augmentative and alternative communication (AAC) is used': ('Augmentative and alternative communication (AAC), from picture boards to speech-generating devices, supplements or replaces speech for people of all ages. Research shows AAC does not hold back speech and may even support it.', {
  'Only after speech therapy fails': 'AAC does not have to wait for speech therapy to fail. It can be introduced early along with speech work.',
  'Only for adults': 'AAC is used by people of all ages, including young children.',
  'To delay speech development': 'Research shows AAC does not delay speech development; it often supports it.',
 }),
 'Homework for students with disabilities is most effective when it': ('Homework works best for students with disabilities when it practices skills already taught, is short and clear, and gets feedback. Good communication with families helps them support it.', {
  'Introduces brand-new material': 'New material at home without instruction often leads to errors and frustration.',
  'Is long and difficult': 'Long, difficult homework can overwhelm students and families and reduce effort.',
  'Gets no feedback': 'Without feedback, students may practice errors and lose motivation.',
 }),
 "A team wants to invite a vocational rehabilitation counselor to a 16-year-old's IEP meeting. Before inviting an outside agency representative to an IEP meeting for transition, the district must": ('IDEA (34 CFR 300.321(b)(3)) requires the district to get consent from the parent, or the student who has reached the age of majority, before inviting a representative of an outside agency likely to provide or pay for transition services.', {
  'Notify the principal only': 'Notifying the principal is not enough. Parent or adult student consent is required.',
  "Ask the student's teacher": 'Teachers do not give consent. The parent or adult student must.',
  'Get a court order': 'No court order is needed. Consent from the parent or adult student is sufficient.',
 }),
 'Social skills instruction is most effective when it': ('Generalization is the biggest challenge in social skills instruction. The most effective programs teach skills directly, then practice them in real settings with peers and give feedback there.', {
  'Lectures about good manners': 'Lectures about manners rarely change behavior. Students need modeling, practice and feedback.',
  'Teaching a skill only once': 'Teaching a skill once is not enough. Skills need repeated practice to stick and generalize.',
  'Lessons only for students with autism': 'Social skills instruction helps students with many disabilities, not only autism.',
 }),
 'A district plans training for special educators on a new reading program. Professional development is most effective when it is': ('Research on professional development shows it works best when it is sustained over time, focused on content and classroom practice, active, collaborative, and includes coaching and feedback.', {
  'Only online videos': 'Online videos alone usually lack the coaching and feedback that change practice.',
  'A single workshop': 'One-time workshops rarely lead to lasting changes in teaching.',
  'Unrelated to classroom practice': 'Professional development unrelated to classroom practice is unlikely to improve teaching.',
 }),
 'A district learns that some children in a local private school may have disabilities. Child Find requires districts to': ('Child Find (34 CFR 300.111) requires districts to identify, locate and evaluate all children with disabilities from birth to 21 who may need services, including those in private schools, homeless children, wards of the state and highly mobile children.', {
  'Screen only kindergartners': 'Child Find covers children from birth through 21, not only kindergartners.',
  'Find only children whose parents request services': 'Districts must actively search for children who may need services, not wait for parent requests.',
  'Evaluate only students failing classes': 'Students who pass classes can still have disabilities that need services. Child Find covers them too.',
 }),
 'Endrew F. v. Douglas County School District (2017) held that an IEP must be': ("In Endrew F. (2017), the Supreme Court held that an IEP must be reasonably calculated to enable a child to make progress appropriate in light of the child's circumstances. Goals should be appropriately ambitious, and every child should have the chance to meet challenging objectives.", {
  "Designed to provide 'merely more than de minimis' benefit": 'The Court rejected the "merely more than de minimis" (just above trivial) standard.',
  'Designed to maximize potential': 'The Court did not require maximizing potential. It required appropriately ambitious progress.',
  'Identical to general education': 'IEPs are individualized. They are not required to be identical to general education.',
 }),
 'Interagency collaboration in transition planning may include': ("Interagency collaboration brings in agencies likely to provide or pay for transition services, such as vocational rehabilitation, developmental disability services, colleges' disability offices and community providers, with consent from the parent or adult student.", {
  'The school and the family, with no outside agencies at the table': 'Transition planning often invites outside agencies (with consent) so services continue after high school.',
  "The family's employer and the student's private tutor": 'Employers and tutors may help, but typical transition partners are adult service agencies and colleges.',
  "The state testing office and the district's school board": 'The testing office and school board are not providers of transition services.',
 }),
 'A teacher sets a timer for every five minutes and looks up when it beeps to see if a student is on task right then. Momentary time sampling records': ('Momentary time sampling records whether the behavior is happening at the exact moment each interval ends, such as when a timer beeps. It is efficient for teachers who are also teaching, though it estimates rather than counts behavior.', {
  'Every instance of the behavior': 'Recording every instance of a behavior is event (frequency) recording.',
  'How long the behavior lasts': 'Recording how long a behavior lasts is duration recording.',
  'Products the student completes': 'Counting completed products, such as worksheets, is permanent product recording.',
 }),
 'A district uses the developmental delay category for some young children. A parent of a 7-year-old asks if it applies to her son. Developmental delay may be used for': ('IDEA lets states use developmental delay for children ages 3 through 9, or any subset of that range. Each state decides whether to use it and for which ages, so a 7-year-old may or may not be eligible under it depending on the state.', {
  'Any age through 21': 'Developmental delay has an age limit of 9 under IDEA. It cannot be used through 21.',
  'Infants only': 'It is not limited to infants. Part C serves infants and toddlers; developmental delay under Part B is for ages 3 to 9.',
  'Students with autism only': 'Developmental delay is not limited to autism. It covers delays in several areas of development.',
 }),
 'A special educator is pressured to write lower IEP goals so the student will appear to make progress. The ethical response is to': ('Under Endrew F. and the CEC ethical principles, IEP goals should be appropriately ambitious and based on data about the student. The special educator should write such goals and explain the reasoning to the team.', {
  'Let the parent decide alone': 'Parents are team members, but the team writes goals together based on data.',
  'Lower the goals': 'Lowering goals so a student appears to progress is unethical and conflicts with Endrew F.',
  'Leave the goals blank': 'Annual goals are a required part of the IEP and cannot be left blank.',
 }),
 'A student returns to school three weeks after a concussion from a football game. His doctor has cleared him for class. He may need': ('Concussion symptoms, such as headaches, fatigue, memory and focus problems, can linger after a student is cleared to return. Rest breaks, reduced workload at first and monitoring help. Needs change over time, so supports should be reviewed often.', {
  'No supports since the injury healed': 'Being cleared for class does not mean all effects are gone. Symptoms can linger for weeks.',
  'A placement in a separate school': 'A separate school is not needed by default. Most students recover with supports in their regular classes.',
  'Physical therapy only': 'Physical therapy alone does not address the cognitive effects, such as memory and focus problems.',
 }),
 "A second grader cannot solve a word problem alone but can do it when the teacher asks guiding questions. Vygotsky's zone of proximal development describes": ("Vygotsky's zone of proximal development (ZPD) is the gap between what a child can do alone and what she can do with skilled help. Teaching in the ZPD, with scaffolds such as guiding questions, helps her learn.", {
  "Tasks far beyond the child's reach": 'Tasks far beyond reach, even with help, are outside the ZPD.',
  'The stage when abstract thought begins': "The beginning of abstract thought is Piaget's formal operational stage, not the ZPD.",
  'Skills the child has already mastered': 'Skills the child has mastered are at her independent level, below the ZPD.',
 }),
 "A fifth grader with Type 1 diabetes earns A's and needs no specially designed instruction, but she must check her blood sugar and eat snacks during class. She may still qualify for": ('Section 504 covers students whose impairment substantially limits a major life activity, such as the endocrine function affected by diabetes. Good grades do not end eligibility, so she may qualify for a 504 plan with health accommodations.', {
  'No protections, since grades are strong': 'Section 504 protection does not depend on grades. A student with strong grades can still need accommodations.',
  'Special education under IDEA automatically': 'IDEA requires a need for specially designed instruction. She does not need it, so she would not automatically qualify.',
  'Homebound placement for her safety': 'Diabetes can be managed safely at school with a plan. Homebound placement would be overly restrictive.',
 }),
 "A teacher wants to track a student's progress in math without watching him all period. She counts correct problems on his completed worksheets. Permanent product recording measures": ('Permanent product recording measures the results of behavior, such as completed worksheets or written work. It is efficient because it can be scored later without watching the student all period.', {
  'How long a behavior lasts': 'How long a behavior lasts is measured with duration recording.',
  'Time before a behavior starts': 'The time before a behavior starts is measured with latency recording.',
  'Behavior in set intervals': 'Recording behavior in set time periods is interval recording.',
 }),
 'An appropriate accommodation for a student with dysgraphia during a science test is': ('Answering orally or using speech-to-text removes the handwriting barrier caused by dysgraphia, so the test still measures science knowledge. That makes it a response accommodation.', {
  'Removing the science content': 'Removing science content changes what is tested, which is a modification, not an accommodation.',
  'Grading spelling more strictly': "Grading spelling more strictly would add to the student's barrier and does not measure science.",
  'Doubling the writing required': 'Doubling the writing required makes the barrier worse.',
 }),
 'Self-Regulated Strategy Development (SRSD) for writing includes': ('Self-Regulated Strategy Development (SRSD), developed by Harris and Graham, teaches writing strategies in stages: develop background knowledge, discuss, model, memorize, support, then independent performance. It has strong evidence for students with learning disabilities.', {
  'Copying model essays': 'Copying model essays is not part of SRSD. Students learn a strategy and self-regulation steps.',
  'Grammar worksheets and nothing else': 'Grammar worksheets alone are not SRSD, which teaches planning and writing strategies.',
  'Free writing with no instruction': 'Free writing without instruction lacks the explicit modeling and support at the heart of SRSD.',
 }),
 'A parent signs consent for an initial evaluation in October. She asks how long the school has to finish. Under IDEA, the initial evaluation must be completed within': ("IDEA (34 CFR 300.301(c)) requires the initial evaluation to be completed within 60 days of receiving parental consent, or within the state's timeline if it has one.", {
  '90 days of the referral': 'IDEA counts from consent, not from referral, and sets 60 days, not 90.',
  'One school year from the referral date': 'One school year is far too long. The federal timeline is 60 days from consent.',
  '30 school days from any request': "IDEA's rule is 60 days from consent, not 30 school days from a request.",
 }),
 'A teacher wants to know whether a reading program has strong evidence. A good free source is': ("The What Works Clearinghouse and the National Center on Intensive Intervention's tools charts are free sources that review the quality of research behind programs and interventions.", {
  "The publisher's advertisement only": 'Publisher advertisements are written to sell programs, so they are biased sources.',
  'Social media posts': 'Social media posts are not reviewed for research quality.',
  "A colleague's opinion": "A colleague's opinion can be useful, but it is not research evidence.",
 }),
 'A teacher gives a student a sentence frame for writing, then removes it over several weeks as she improves. Scaffolding in instruction means': ('Scaffolding is temporary support, such as models, prompts, sentence frames or organizers, that is gradually removed as the learner gains skill. Removing the frame over several weeks is a clear example.', {
  'A permanent change to grade-level content': 'A permanent change to grade-level content is a modification, not scaffolding.',
  'Grouping students by ability for a year': 'Grouping students by ability for a year is tracking, not scaffolding.',
  'Using only hands-on materials in class': 'Hands-on materials can be a scaffold, but scaffolding means temporary support that fades.',
 }),
 'Discrete trial training consists of': ("Discrete trial training (DTT) breaks skills into small units taught in repeated trials: a cue (discriminative stimulus), the student's response and a consequence, such as reinforcement or correction. Generalization must be planned separately.", {
  'Unstructured play with toys': 'Unstructured play is used in naturalistic approaches, not DTT.',
  'Group lectures to the class': 'Group lectures are not DTT, which is usually one-to-one and highly structured.',
  'Reading aloud to the student': 'Reading aloud to a student is not DTT.',
 }),
 'A student forgets a phone number the moment after hearing it, before he can write it down. Working memory is': ('Working memory holds information briefly while it is used, such as keeping a phone number in mind long enough to write it. Weak working memory affects multistep directions, mental math and reading comprehension.', {
  'Sharpness of vision': 'Vision is about seeing, not memory.',
  'Memory of physical movements': 'Memory of physical movements is motor or procedural memory.',
  'Lasting storage of facts': 'Lasting storage of facts is long-term memory.',
 }),
 'Which early sign most warrants referral for an autism evaluation in a toddler?': ('Not responding to their name and not pointing to show interest by 12 to 18 months are early red flags for autism listed by the CDC\'s "Learn the Signs. Act Early." program. They warrant referral for an evaluation.', {
  'Preferring one parent over the other': 'Preferring one parent is common in toddlers and is not a sign of autism.',
  'Playing alone some of the time at home': 'Playing alone some of the time is common for toddlers.',
  'Saying "no" often to adults': 'Saying "no" often is typical toddler behavior.',
 }),
 'Restraint and seclusion should be used': ("Restraint and seclusion should be used only when a student's behavior poses imminent danger of serious physical harm to self or others, and only until the danger passes. The U.S. Department of Education's 2012 resource document set out this principle; state laws also apply.", {
  'As a routine consequence': 'Restraint and seclusion should never be routine consequences.',
  'For noncompliance with directions': 'Noncompliance with directions is not imminent danger, so it does not justify restraint or seclusion.',
  'For staff convenience': 'Staff convenience is never a valid reason for restraint or seclusion.',
 }),
 'Before a new unit, one co-teacher preteaches key vocabulary to a small group while the other teaches the class. Co-teaching where one teacher works with a small group to preteach or reteach is': ("In Friend and Cook's co-teaching models, alternative teaching has one teacher work with a small group to preteach, reteach or enrich while the other teaches the rest of the class.", {
  'Team teaching': 'In team teaching, both teachers share instruction of the whole class.',
  'Parallel teaching': 'In parallel teaching, each teacher teaches half of the class the same content.',
  'Station teaching': 'In station teaching, groups rotate among stations led by each teacher.',
 }),
 'Two core features of autism spectrum disorder in the DSM-5 are': ('DSM-5 defines autism spectrum disorder by two core areas: persistent differences in social communication and interaction, and restricted, repetitive patterns of behavior, interests or activities. Intellectual ability ranges widely.', {
  'Low IQ and delays in motor skills': 'Low IQ and motor delays can occur but are not core features. Many autistic people have average or above-average IQ.',
  'Hearing loss and a delay in speech': 'Hearing loss is not part of autism, and speech delay is not required for the diagnosis.',
  'Hyperactivity and impulsivity': 'Hyperactivity and impulsivity are core features of ADHD, not autism.',
 }),
 'A crisis plan for a student with dangerous behavior should include': ('A crisis plan for dangerous behavior lays out prevention and de-escalation steps first, then clear safety procedures, who does what, how to contact family and how the event is documented and reviewed afterward.', {
  'Calling the police and nothing else': 'Calling police alone skips de-escalation and safety steps that school staff should take first.',
  'Restraint as the very first step': 'Restraint is a last resort for imminent danger of serious harm, never the first step.',
  'No written documentation': 'Crisis events must be documented so the team can review them and families can be informed.',
 }),
 'Before using a new accommodation on state tests, the student should': ('State accommodation manuals require that testing accommodations be used routinely in classroom instruction before they are used on state tests, so the student is familiar with them and they actually help.', {
  'Never use it in class': 'An accommodation the student has never used in class may confuse rather than help on test day.',
  'Get it only for the state test': 'Accommodations should be part of daily instruction, not reserved only for the state test.',
  'Try it first on test day': 'Trying an accommodation for the first time on test day is too late to know whether it helps.',
 }),
 'Effective feedback is': ("Hattie and Timperley's review found feedback most useful when it is specific, timely and focused on the task and next steps: where the student is, where they are going and how to get there.", {
  'General praise like "good job"': 'General praise such as "good job" does not tell the student what to keep doing or change.',
  'Delayed until the unit ends': 'Feedback that waits until the unit ends comes too late to shape learning.',
  'Focused on personality': 'Feedback about personality is not about the task. Task-focused feedback improves learning.',
 }),
 'When a student graduates with a regular diploma or ages out, the district must provide': ('When eligibility ends because a student graduates with a regular diploma or ages out, IDEA requires a summary of performance (SOP): a summary of academic achievement and functional performance with recommendations for meeting postsecondary goals.', {
  'A brand-new full evaluation': 'No new full evaluation is required in these cases. The SOP is required instead.',
  'A new IEP for the next year': 'The student leaves IDEA services, so there is no new IEP for the next year.',
  'Nothing further at all': 'The district must provide the summary of performance; it cannot simply end services with nothing.',
 }),
 'A 19-year-old with an intellectual disability wants a paid job at a grocery store. His team arranges a job coach who trains him on site and checks in weekly. This is': ('Supported employment places a person in a paid job in the community, alongside workers without disabilities, with ongoing supports such as a job coach. WIOA emphasizes this kind of competitive integrated employment.', {
  'Vocational rehabilitation testing': 'Vocational rehabilitation testing evaluates skills and interests; it is not a job.',
  'Sheltered workshop employment': 'Sheltered workshops are separate settings, often paying below minimum wage. This job is integrated in a regular store.',
  'An unpaid volunteer placement': 'He is paid for his work, so it is not an unpaid volunteer placement.',
 }),
 'A special educator supervises two paraprofessionals in a resource room. When supervising a paraprofessional, the special educator should': ('Teachers who supervise paraprofessionals should give clear written plans, train them on strategies and data collection, and give regular feedback. Good supervision and training improve student outcomes.', {
  'Assign only clerical tasks': 'Paraprofessionals support instruction under supervision. Limiting them to clerical tasks wastes a key support.',
  'Let the paraprofessional plan instruction': 'Teachers are responsible for planning instruction. Paraprofessionals carry out the plans.',
  'Avoid giving feedback': 'Paraprofessionals need feedback to do their work well and consistently.',
 }),
 'A team asks a parent, a teacher and a coach to each complete a behavior rating scale on the same student. Ratings from multiple informants are useful because': ('Behavior often differs across settings and people. Ratings from several informants (a parent, a teacher, a coach) give a fuller picture and show where problems are strongest.', {
  'They replace direct observation': 'Rating scales add to direct observation; they do not replace it.',
  'They diagnose disabilities by themselves': 'No single tool diagnoses a disability. Rating scales are one part of a full evaluation.',
  'They are fully objective': "Rating scales reflect each rater's perceptions, so they are subjective. Using several raters helps balance that.",
 }),
 'A student attributes failure to lack of ability and success to luck. Attribution research suggests teaching the student to': ("Weiner's attribution theory says students persist more when they credit outcomes to things they can control, such as effort and good strategies, instead of fixed ability or luck. Attribution retraining teaches this link.", {
  'Accept that ability is fixed': 'Believing ability is fixed lowers effort and persistence. Research supports a focus on controllable causes.',
  'Avoid difficult tasks for now': 'Avoiding hard tasks keeps the student from seeing that effort and strategies work.',
  'Focus on luck as the cause': "Luck is outside the student's control, so focusing on it lowers motivation.",
 }),
 'Universal newborn hearing screening matters for development because': ('Universal newborn hearing screening finds hearing loss early so families can get help during the critical period for language. The 1-3-6 guideline is to screen by 1 month, diagnose by 3 months and begin intervention by 6 months.', {
  'It replaces school screenings': 'Newborn screening does not replace later hearing screenings, which can catch loss that develops later.',
  'It diagnoses autism at birth': 'Hearing screening checks hearing, not autism.',
  'Hearing loss cannot be treated': 'Much can be done for hearing loss, such as hearing aids, cochlear implants and early language support in sign or spoken language.',
 }),
 "A parent wants to file an IDEA lawsuit on her son's behalf without hiring a lawyer. Winkelman v. Parma City School District (2007) held that": ('In Winkelman v. Parma City School District (2007), the Supreme Court held that parents have their own independent, enforceable rights under IDEA, so they may pursue IDEA claims in court on their own behalf without a lawyer.', {
  'Parents must hire attorneys': 'The Court held that parents may proceed on their own without hiring attorneys.',
  'Only students have rights': 'The Court held that parents have their own rights, not only the student.',
  'IDEA claims must go to state court': 'The case was about whether parents could represent themselves, not about which court hears IDEA claims.',
 }),
 'A kindergartner talks freely at home but has not spoken a word at school all year. Her parents are worried. Selective mutism is': ('Selective mutism is an anxiety disorder in which a child speaks comfortably in some settings, such as home, but consistently does not speak in others, such as school. Pressuring the child to speak usually makes it worse.', {
  'A deliberate choice to be defiant': 'Selective mutism is anxiety-based, not a deliberate act of defiance.',
  'A hearing loss that blocks speech': 'The child speaks freely at home, so hearing loss does not explain the silence.',
  'A form of autism spectrum disorder': 'Selective mutism is a separate condition from autism, though a child could have both.',
 }),
 'A student moves from the 50th to the 55th percentile, while another moves from the 90th to the 95th. Percentile ranks are not equal-interval, which means': ('Percentile ranks are not equal-interval. Scores bunch up near the middle of the distribution, so a 5-point percentile change near the 50th percentile reflects a much smaller score change than the same change near the 90th. Standard scores should be used for comparisons and averages.', {
  'They can be averaged just like raw scores': 'Because percentiles are not equal-interval, they cannot be averaged like raw or standard scores.',
  'They are exact and have no error': 'All test scores, including percentiles, contain measurement error.',
  'They measure growth precisely over time': 'Unequal intervals make percentiles poor for measuring growth precisely. Standard scores or growth measures work better.',
 }),
 'Larry P. v. Riles (1979) addressed': ('Larry P. v. Riles (1979) was a California federal case that found the use of certain IQ tests to place Black students in classes for students with intellectual disabilities was racially discriminatory.', {
  'Tuition reimbursement': 'Tuition reimbursement was addressed in Burlington and Carter.',
  'Catheterization': 'Clean intermittent catheterization as a related service was addressed in Irving ISD v. Tatro.',
  'Discipline': 'Discipline and the stay-put rule were addressed in Honig v. Doe.',
 }),
 'A teacher gives a student with attention-seeking behavior two minutes of attention every five minutes, whether or not he behaves. This is called': ('Noncontingent reinforcement (NCR) delivers the reinforcer on a fixed schedule, such as attention every five minutes, regardless of behavior. Because the student already gets attention freely, the motivation to seek it through problem behavior drops.', {
  'Differential reinforcement': 'Differential reinforcement depends on behavior, rewarding some behaviors and not others. Here attention is given no matter what.',
  'Response cost': 'Response cost removes a reinforcer after a behavior. Here attention is given, not taken away.',
  'Extinction': 'Extinction withholds the reinforcer for the problem behavior. Here the reinforcer is given freely on a schedule.',
 }),
 'A family new to special education feels overwhelmed by the process. A teacher tells them about a Parent Training and Information Center. These centers are': ("Parent Training and Information Centers (PTIs) are federally funded under IDEA to help families of children with disabilities understand their rights and take part in their child's education. Every state has at least one.", {
  'Courts': 'PTIs are not courts. They inform and train families.',
  'Private tutoring companies': 'PTIs are federally funded nonprofit centers, not private tutoring companies.',
  'District offices': 'PTIs are independent of school districts, which helps them support families.',
 }),
 'An oral reading fluency CBM measures': ('Oral reading fluency (ORF) curriculum-based measurement counts the words a student reads correctly in one minute from a grade-level passage. It is a strong indicator of overall reading competence in the early grades.', {
  'Comprehension questions answered': 'Answering comprehension questions is a comprehension measure. ORF counts words read correctly.',
  'Spelling accuracy': 'Spelling accuracy is measured with spelling CBM, not ORF.',
  'Vocabulary definitions': 'Vocabulary definitions are measured with vocabulary tasks, not ORF.',
 }),
 'A reading specialist gives a student an informal reading inventory with graded passages and questions. This inventory provides': ("An informal reading inventory (IRI) uses graded passages and questions to find a student's independent, instructional and frustration reading levels and to analyze errors. It is useful for planning instruction.", {
  'A national percentile rank': 'IRIs are informal and do not produce national percentile ranks.',
  'An IQ score estimate': 'IRIs measure reading levels, not IQ.',
  'A dyslexia diagnosis by itself': 'An IRI can show reading needs, but it does not diagnose dyslexia by itself.',
 }),
 'A student earns a standard score of 130 on a cognitive test with a mean of 100 and SD of 15. This score corresponds to about the': ('A standard score of 130 is two standard deviations above the mean of 100 (100 + 2 x 15). About 98 percent of scores fall below that point, so it is about the 98th percentile.', {
  '50th percentile': 'The 50th percentile is the mean, a score of 100.',
  '84th percentile': 'The 84th percentile is one standard deviation above the mean, a score of 115.',
  '75th percentile': 'The 75th percentile is a score of about 110, well below 130.',
 }),
 'A student understands the material but works very slowly on every test. The team plans support. Processing speed difficulties are best supported by': ('A student who understands material but works slowly benefits from accommodations such as extra time or fewer items covering the same skills. These keep the standard the same while changing how it is accessed.', {
  'Lower expectations in every area': 'Her understanding is strong, so lowering expectations in every area is not needed and would be unfair to her.',
  'A faster pace of instruction': 'A faster pace makes slow processing a bigger barrier.',
  'Timed quizzes for practice': 'Timed quizzes add pressure on her weakest area without giving support.',
 }),
 'Vocabulary instruction for students with disabilities should include': ('Robust vocabulary instruction (Beck and colleagues) includes student-friendly definitions, examples and non-examples, and many chances to use and discuss new words. It works well for students with disabilities.', {
  'Copying definitions from the dictionary': 'Copying dictionary definitions is weak practice; dictionary wording is often hard to understand.',
  'Guessing word meanings from context only': 'Guessing from context alone is unreliable for students who need explicit vocabulary instruction.',
  'Word lists with no context or talk': 'Lists without context or discussion do not build deep word knowledge.',
 }),
 'Twice-exceptional students are': ('Twice-exceptional (2e) students are gifted and also have a disability, such as a learning disability, ADHD or autism. Strengths can mask the disability and the disability can mask the gifts, so 2e students are often missed.', {
  'English learners with a disability': 'English learners with a disability are not, by that fact, twice-exceptional. 2e means gifted plus a disability.',
  'Students with two disabilities': 'Having two disabilities is not twice-exceptional. The term means gifted plus a disability.',
  'Students who repeated a grade twice': 'Repeating a grade has nothing to do with being twice-exceptional.',
 }),
 'Behavior-specific praise': ('Behavior-specific praise names exactly what the student did well, such as "You started right away." It tells the student what to repeat and increases that behavior.', {
  'Is general, such as "Good job" or "Nice work"': 'General praise such as "Good job" does not name the behavior, so it is not behavior-specific.',
  'Should be avoided in older grades': 'Behavior-specific praise works with students of all ages, including older grades.',
  'Is meant only for very young students': 'It is effective from preschool through high school, not only with very young students.',
 }),
 'A teacher writes a unit test for her resource room. She wants the results to show what students learned in the unit. A teacher-made test should be aligned to': ('A teacher-made test should be aligned to the objectives that were taught. Alignment means the test measures what students were meant to learn, so the results support valid conclusions.', {
  'Whatever is easiest to grade': 'Choosing content because it is easy to grade does not show what students learned.',
  'Content from a different grade': 'Content from a different grade would not match what was taught in the unit.',
  'Vocabulary words and nothing else': 'Vocabulary alone is too narrow if the unit taught other skills and concepts.',
 }),
 'A fourth grader often loses her homework, misses details on tests and drifts off in class, but she is not disruptive. Which behavior is most characteristic of inattentive ADHD?': ('The inattentive presentation of ADHD centers on problems with organization, focus and follow-through, such as losing things, missing details and drifting off, rather than hyperactivity.', {
  'Leaving the seat constantly': 'Constantly leaving the seat is a hyperactive symptom.',
  'Blurting out answers': 'Blurting out answers is an impulsive symptom.',
  'Physical aggression': 'Physical aggression is not a typical ADHD symptom and is not part of the inattentive presentation.',
 }),
 "Under IDEA's definition, emotional disturbance does not apply to students who are socially maladjusted unless": ("IDEA's definition of emotional disturbance excludes children who are socially maladjusted unless they also meet the criteria for emotional disturbance.", {
  'Their parents agree to it': 'Parent agreement does not decide eligibility. The child must meet the ED criteria.',
  'They are in high school': 'The exclusion applies at all grade levels.',
  'They have a high IQ score': 'IQ is not part of this rule. The question is whether the child also has an emotional disturbance.',
 }),
 'A teacher times how many seconds pass between giving a student a direction and the student starting the task. Latency recording measures': ('Latency recording measures the time between a cue, such as a direction, and when the student starts responding. It is useful for noncompliance or slow starts.', {
  'How long a behavior lasts': 'How long a behavior lasts is measured with duration recording.',
  'How many times it occurs': 'How many times a behavior happens is measured with frequency (event) recording.',
  'How intense it is': 'How strong or forceful a behavior is, is its intensity.',
 }),
 'A student reads well but cannot remember basic math facts or tell which number is bigger. Dyscalculia primarily affects': ('Dyscalculia is a specific learning disability in mathematics. It mainly affects number sense, learning math facts and calculation, such as judging which number is bigger.', {
  'Handwriting and letter forms': 'Trouble with handwriting and letter forms describes dysgraphia.',
  'Social communication skills': 'Social communication difficulties are associated with autism, not dyscalculia.',
  'Gross motor coordination': 'Gross motor coordination problems relate to conditions such as developmental coordination disorder.',
 }),
 'Structured literacy instruction is': ('Structured literacy, promoted by the International Dyslexia Association, explicitly and systematically teaches how language works: phonology, sound-symbol links, syllables, morphology, syntax and meaning. It is especially effective for students with dyslexia.', {
  'Guessing words from the pictures': 'Guessing from pictures is a three-cueing habit that structured literacy avoids.',
  'Whole language with no phonics': 'Whole language without phonics lacks the explicit, systematic phonics at the heart of structured literacy.',
  'Independent reading and nothing else': 'Independent reading is valuable but does not provide explicit instruction in how language works.',
 }),
 'A team is choosing a math intervention and wants one that is evidence-based. Evidence-based practices are': ('Evidence-based practices are supported by high-quality research showing positive effects for the students they target. Sources include the What Works Clearinghouse, the National Center on Intensive Intervention and the NCAEP review for autism.', {
  'Practices that are popular': 'A practice can be popular without research support.',
  'Practices a colleague recommends': "A colleague's recommendation can be helpful, but it is not research evidence.",
  'Any new program': 'A new program has not yet shown evidence of effectiveness simply by being new.',
 }),
 "An IEP team considers a student's need for a one-to-one paraprofessional. Research suggests teams should": ('Research by Giangreco and others shows that one-to-one paraprofessionals can create dependence, reduce peer interaction and separate students from the teacher. Teams should weigh these risks, use data, and plan from the start to fade support.', {
  'Always assign one when asked': 'Assigning an aide on request without data may create dependence the student does not need.',
  'Never assign one for any student': 'Some students do need one-to-one support, such as for health or safety. The decision should be individual.',
  'Assign one without data': "Decisions should be based on data about the student's needs, not made without evidence.",
 }),
 'A team is evaluating a student who is an English learner from a different cultural background. Bias in the evaluation can be reduced by': ("Bias in evaluating culturally and linguistically diverse students is reduced by using several measures, testing in the student's language where possible and considering background. Larry P. v. Riles and Diana v. State Board of Education addressed testing bias.", {
  'Using one well-known test for every student': 'Relying on one test for every student can add bias, especially for students unlike the norm group.',
  'Testing in English only for consistency': 'Testing in English only mostly measures English skills, adding language bias.',
  "Ignoring the student's background": 'Ignoring background can lead to misreading differences as disabilities.',
 }),
 'Neurodiversity is a perspective that': ('Neurodiversity views brain differences such as autism and ADHD as natural variation in human brains. It still recognizes real disability and support needs, and it favors accommodations and acceptance.', {
  'Opposes accommodations so students adapt': 'Neurodiversity supports accommodations and environments that fit different minds.',
  'Holds that disabilities do not really exist': 'Neurodiversity accepts that disability is real and that support may be needed.',
  'Applies to gifted students and no others': 'Neurodiversity covers many neurological differences, such as autism, ADHD and dyslexia, not only giftedness.',
 }),
 'A student with an IEP for a math LD who is fully included in general education math should have': ("A student's IEP applies in every setting. When fully included in general education math, the student still receives the specially designed instruction in the IEP, which can be delivered in that class, for example through co-teaching.", {
  'No IEP services in that class': 'The IEP still applies in general education. Services follow the student.',
  'A separate curriculum in class': 'A separate curriculum is not required. The student works on grade-level content with specially designed instruction.',
  'Lower standards and nothing else': 'Lowering standards is not the plan. The IEP provides specially designed instruction to reach goals.',
 }),
 'Active supervision involves': ('Active supervision means moving around, scanning the area and interacting with students, with reminders and praise. It reduces problem behavior in classrooms and common areas.', {
  'Watching from the doorway': 'Watching from a doorway is passive and misses much of what happens.',
  'Supervising only during tests': 'Active supervision is used throughout the day, not only during tests.',
  'Sitting at the desk': 'Sitting at the desk is passive supervision.',
 }),
 'When a student with escape-maintained behavior is sent to the hallway each time, the behavior is likely to': ('If a behavior serves to escape a task, sending the student to the hallway gives him exactly the escape he wanted. That reinforces the behavior, so it is likely to increase.', {
  'Decrease quickly over time': 'Removal from the task rewards escape-maintained behavior, so it will not decrease.',
  'Stay the same as before': 'Because escape is reinforcing, the behavior is likely to grow, not stay the same.',
  'Disappear for good': 'Reinforcing the behavior with escape makes it more likely, not gone for good.',
 }),
 'A teacher notices a second grader asks deep questions and solves puzzles meant for older students. Students who are gifted may show': ('Gifted students may show advanced reasoning, deep questions and early mastery of complex ideas. Gifted learners vary widely; some have uneven strengths and some underachieve.', {
  'No social or emotional needs': 'Gifted students can have social and emotional needs, such as perfectionism or feeling different.',
  'Always high grades': 'Gifted students do not always earn high grades; some underachieve or have a disability.',
  'Even strengths in all areas': 'Gifted students often have uneven strengths across areas.',
 }),
 'Dysgraphia most directly affects': ('Dysgraphia is a learning disability that affects getting thoughts onto paper, including handwriting, spelling and written expression. Assistive technology such as speech-to-text or keyboarding can help.', {
  'Reading comprehension only': 'Reading comprehension problems are not the core of dysgraphia, which affects writing.',
  'Hearing and listening': 'Hearing and listening are not affected by dysgraphia.',
  'Balance and coordination': 'Balance and coordination relate to gross motor skills, not dysgraphia.',
 }),
 'High-leverage practices in collaboration include': ("The CEC and CEEDAR Center's high-leverage practices for collaboration are HLP 1 (collaborate with professionals), HLP 2 (organize and facilitate effective meetings) and HLP 3 (collaborate with families).", {
  'Avoiding meetings': 'Organizing effective meetings is itself a high-leverage practice, so avoiding meetings goes against it.',
  'Working alone': 'The collaboration HLPs are about working with others, not alone.',
  'Sending emails only': 'Email can help, but collaboration requires meetings and real partnership.',
 }),
 'Three teachers score the same set of writing samples with a rubric. Their scores must be close for the data to be trusted. Interrater reliability is especially important for': ('Interrater reliability is how closely different scorers agree. It matters most for data that rely on human judgment, such as behavior observations and rubric-scored writing.', {
  'Machine-scored multiple-choice tests': 'Machine-scored multiple-choice tests have no human raters, so interrater reliability does not apply.',
  'Percentile rank tables': 'Percentile rank tables are fixed conversions, with no raters involved.',
  'Published norm tables': 'Published norm tables are fixed data, with no raters involved.',
 }),
 "A family's 18-month-old has a hearing loss and needs early help at home. The family asks which part of IDEA applies. Part C of IDEA serves": ("Part C of IDEA serves infants and toddlers from birth to age three through early intervention services, often at home. Part B covers ages 3 through 21, and the move from Part C must be planned by the child's third birthday.", {
  'Preschoolers ages 3 to 5': 'Preschoolers ages 3 to 5 are served under Part B.',
  'Students ages 6 to 21': 'School-age students ages 6 to 21 are served under Part B.',
  'Adults in college': 'IDEA does not serve adults in college.',
 }),
 "A student with an IEP has scored proficient in reading for three years, but this year's state score drops sharply. The team should first": ('Any single test score carries measurement error and can be affected by a bad day, test format or other factors. Before acting on one sharp drop, the team should look at several data sources, such as classroom work, progress monitoring and teacher reports, to see whether there is a real pattern.', {
  "Change the student's placement": 'Changing placement because of one score is far too hasty; placement decisions need full data.',
  'Assume the student has a new disability': 'One low score does not show a new disability. The team should first see whether the drop is real.',
  'Ignore the drop as a fluke': 'A sharp drop deserves review. Dismissing it without checking other data could miss a real problem.',
 }),
 "At an IEP meeting, a teacher disagrees with the team's decision about a student's placement. A teacher who disagrees with an IEP team decision should": ('Teachers should voice disagreement professionally during the IEP meeting, where the team can consider it. Once the IEP is final, it is a binding document, and staff must carry it out as written.', {
  'Refuse to implement it': 'Refusing to implement the IEP denies the student required services and violates IDEA.',
  'Tell the parents privately the team is wrong': 'Telling parents privately that the team is wrong undermines the team and the IEP process.',
  'Change the IEP alone': 'Only the IEP team, or the parent and district by written agreement, can change an IEP.',
 }),
 'A student struggles with buttoning, handwriting and noisy rooms. The team considers adding an occupational therapist. An occupational therapist in schools typically addresses': ("School occupational therapists address fine motor skills (such as handwriting), sensory processing and daily living skills that affect a student's access to education. Physical therapists address gross motor skills and mobility.", {
  'Medical diagnoses': 'OTs do not diagnose medical conditions. They assess and treat functional skills.',
  'Speech articulation': 'Speech articulation is treated by a speech-language pathologist, not an OT.',
  'Gross motor sports skills only': "Gross motor skills are mainly the physical therapist's area.",
 }),
 'A classroom that is trauma-informed emphasizes': ("Trauma-informed classrooms emphasize physical and emotional safety, predictable routines, strong relationships and teaching self-regulation. SAMHSA's principles also include trustworthiness, collaboration and empowerment.", {
  'Strict punishment for all misbehavior': 'Strict punishment can retrigger trauma responses. Trauma-informed practice focuses on safety and support.',
  'Removing all structure from the day': 'Students affected by trauma need predictable structure. Removing it increases stress.',
  'Ignoring signs of student stress': 'Recognizing and responding to signs of stress is central to trauma-informed practice.',
 }),
 'Honig v. Doe (1988) held that': ('In Honig v. Doe (1988), the Supreme Court held that schools cannot unilaterally exclude students with disabilities for dangerous behavior related to their disabilities. Schools may suspend for up to 10 days and may ask a court for relief, and the stay-put rule applies.', {
  'Students with disabilities cannot be suspended': 'Short suspensions of up to 10 school days are allowed for students with disabilities.',
  'Schools may expel any student': "Honig limited schools' power to expel students for disability-related behavior.",
  'Stay-put does not apply to discipline': 'Honig applied the stay-put rule to discipline cases.',
 }),
 'Board of Education v. Rowley (1982) held that FAPE requires': ("Board of Education v. Rowley (1982) held that FAPE requires an IEP reasonably calculated to enable the child to receive educational benefits, along with following IDEA's procedures. Endrew F. (2017) later clarified that the progress must be appropriately ambitious.", {
  'An interpreter for all deaf students': 'Rowley denied the request for a sign language interpreter for Amy Rowley, who was doing well without one.',
  "Maximizing each child's potential": "Rowley rejected the idea that schools must maximize each child's potential.",
  'Placement in general education': 'Rowley addressed the level of educational benefit, not whether placement must be in general education.',
 }),
 'Students with disabilities who are learning English need': ('Under federal civil rights law and IDEA, an English learner with a disability is entitled to both English language support and special education services. Schools may not make the student choose or wait.', {
  'Special education and nothing else': 'Special education alone would leave out the English language services the student also needs.',
  'To wait for services until fluent': 'Schools may not delay special education until a student becomes fluent in English.',
  'English instruction and nothing else': 'English instruction alone would leave out the disability services the student needs.',
 }),
 'Multiple disabilities under IDEA excludes': ('IDEA defines multiple disabilities as co-occurring impairments, such as intellectual disability with blindness or with an orthopedic impairment, that cause severe needs. Deaf-blindness is excluded because it is its own category.', {
  'Intellectual disability with orthopedic impairment': 'Intellectual disability with an orthopedic impairment is an example IDEA gives of multiple disabilities.',
  'Intellectual disability with blindness': 'Intellectual disability with blindness is an example IDEA gives of multiple disabilities.',
  'Any combination with ID': 'Combinations that include intellectual disability can qualify as multiple disabilities when they cause severe needs.',
 }),
 'Cooperative learning is most effective when it includes': ('Johnson and Johnson identified key elements of cooperative learning, including positive interdependence (students need each other to succeed) and individual accountability (each student is responsible for learning), along with interaction, social skills and group processing.', {
  'No teacher monitoring of groups': 'Teacher monitoring of groups helps keep students on task and learning. Removing it weakens cooperative learning.',
  'Grouping by ability and nothing else': 'Ability grouping alone is not what makes cooperative learning effective.',
  'One student doing all the work': 'One student doing all the work is exactly what interdependence and individual accountability prevent.',
 }),
 'Peer-Assisted Learning Strategies (PALS) is': ('Peer-Assisted Learning Strategies (PALS), developed at Vanderbilt by Fuchs and colleagues, is a structured, class-wide peer tutoring program in reading and math. Pairs take turns as tutor and tutee with set routines.', {
  'Unstructured partner time': 'PALS is highly structured, with specific roles and routines, not unstructured partner time.',
  'An individual behavior plan': 'PALS is a class-wide academic program, not an individual behavior plan.',
  'A screening test for reading': 'PALS is an instructional program, not a screening test.',
 }),
 'Fry v. Napoleon Community Schools (2017) held that IDEA exhaustion is required only when': ('In Fry v. Napoleon Community Schools (2017), the Supreme Court held that families must exhaust IDEA procedures only when the gravamen (core) of the lawsuit is the denial of FAPE. The case was an ADA and Section 504 claim about a service dog.', {
  'The student has an IEP': "Having an IEP does not trigger exhaustion. The test is whether the suit's core is denial of FAPE.",
  'Any disability claim is filed': 'Not every disability claim must exhaust IDEA; only claims whose core is the denial of FAPE.',
  'The family seeks damages': 'Damages claims were addressed in Perez v. Sturgis (2023), not Fry.',
 }),
 'Advocacy by special educators includes': ("Advocacy means supporting students and families in getting the services they need and promoting inclusive, evidence-based practices. CEC's ethical principles include advocating for appropriate services.", {
  'Telling families what to do': "Advocacy supports families' own choices; it does not mean telling families what to do.",
  'Avoiding disagreements with administrators at all costs': "Advocacy may require respectfully disagreeing with administrators when a student's needs are at stake.",
  'Making placement decisions alone': 'Placement decisions are made by the IEP team, not by one educator.',
 }),
 'A parent and the district agree to add a speech session to an IEP in March. Changes to an IEP between annual meetings may be made': ('IDEA allows the parent and district to agree in writing to change an IEP between annual meetings without convening the full team. The team must be informed, and parents get a copy of the revised IEP on request.', {
  'Only at the annual meeting': 'An IEP can be amended between annual meetings by written agreement or at a team meeting.',
  'By the teacher alone': 'A teacher cannot change an IEP alone. The parent and district must agree.',
  'Only through due process': 'Due process is for disputes. When the parent and district agree, a written amendment is enough.',
 }),
 "The mother of a third grader is deaf and asks for an interpreter at her son's annual IEP meeting next week. The district should": ('IDEA requires the district to take steps to make sure parents understand the IEP meeting, including arranging an interpreter for parents who are deaf or whose native language is not English. The ADA and Section 504 also require effective communication.', {
  'Ask the student to interpret': 'Asking a child to interpret is inappropriate; he cannot fully interpret technical information and should not carry that role.',
  'Send notes afterward only': 'Notes afterward do not let the mother take part in the discussion and decisions.',
  'Reschedule with no set date': 'Rescheduling with no set date delays the IEP and does not solve the access issue.',
 }),
 'Differentiated instruction adjusts': ("Differentiation adjusts content (what students learn), process (how they learn it), product (how they show it) and the learning environment, based on students' readiness, interests and learning needs.", {
  'Grading scales used for different student groups': 'Differentiation is about teaching and learning, not different grading scales.',
  'The textbook chosen for each class period': "Changing the textbook alone is not differentiation; differentiation responds to each student's needs.",
  "Seating charts arranged by students' test scores": 'Seating is a small part of the environment, and arranging it by test scores is not differentiation.',
 }),
 'A student keeps leaving class during math, and the team wants to know why before writing a behavior plan. A functional behavioral assessment includes': ('A functional behavioral assessment gathers indirect data (such as interviews and rating scales) and direct data (such as ABC observations) to form a hypothesis about why the behavior happens. A functional analysis can then test that hypothesis by changing conditions.', {
  'A behavior rating scale and nothing else': 'A rating scale can be one piece, but an FBA needs interviews and direct observation too.',
  'An IQ test given by a psychologist': 'An IQ test measures cognitive ability; it does not explain why a behavior happens.',
  'A medical diagnosis from a doctor': 'A medical diagnosis is not part of an FBA, which looks at the function of behavior in context.',
 }),
 'Prior written notice must be given when the district': ("IDEA requires prior written notice whenever the district proposes or refuses to start or change a child's identification, evaluation, educational placement or provision of FAPE. It must explain the action and the reasons.", {
  'Schedules a meeting': 'Scheduling a meeting requires a meeting notice, not prior written notice.',
  'Sends report cards': 'Report cards are not a change in identification, evaluation, placement or FAPE.',
  'Changes a teacher': 'Changing a teacher is not, by itself, a change in placement that requires prior written notice.',
 }),
 'A physical therapist is working with a kindergartner on running, jumping and climbing stairs. Gross motor skills involve': ('Gross motor skills use large muscles for whole-body movements such as walking, running, jumping and climbing stairs. Fine motor skills use small muscles, such as for writing and buttoning. Physical and occupational therapists address these skills.', {
  'Making speech sounds': 'Making speech sounds involves oral motor and speech skills, not gross motor skills.',
  'Reading words and sentences': 'Reading is an academic skill, not a motor skill.',
  'Writing and buttoning a coat': 'Writing and buttoning a coat use small muscles, so they are fine motor skills.',
 }),
 'A student messages a special educator on her personal social media account. Maintaining professional boundaries with students means': ('Professional boundaries keep relationships with students supportive but professional, including online. Educators should follow district policies on communication and avoid personal relationships with students.', {
  'Friending students on personal accounts': 'Friending students on personal accounts crosses professional boundaries.',
  'Sharing personal problems with students': 'Sharing personal problems with students crosses professional boundaries and burdens them.',
  'Giving students personal phone numbers': 'Giving students personal phone numbers crosses boundaries; district communication channels should be used.',
 }),
 'A student with no IEP uses zoom and a highlighter on the computer-based state test. These are universal features, which are': ('Universal features are tools built into a test that any student may use, such as highlighters, zoom and spell check where allowed. Designated supports and accommodations are more restricted.', {
  'Tools only for students with IEPs': 'Tools only for students with IEPs or 504 plans are accommodations.',
  'Modifications to what is tested': 'Universal features do not change what is tested, so they are not modifications.',
  'Tools that change how tests are scored': 'Universal features do not change scoring; the test is scored the same way.',
 }),
 'A special educator sees a colleague restrain a student as punishment for talking back. The educator should': ('Using restraint as punishment violates policy, professional ethics and possibly law. Restraint is only for imminent danger of serious harm. The educator should report it through proper channels, such as an administrator, and follow mandated reporting rules if abuse is suspected.', {
  'Ignore it': "Ignoring it leaves students at risk and violates the educator's ethical duty.",
  'Confront the colleague in front of students': 'Confronting a colleague in front of students is unprofessional and does not ensure the problem is addressed.',
  'Post about it on social media': 'Posting on social media is unprofessional and may violate student privacy.',
 }),
 "Bandura's social learning theory holds that students learn by": ("Bandura's social learning theory holds that people learn by observing and imitating others (models), and by seeing the consequences others receive. Video modeling and peer models apply this theory.", {
  'Genetic maturation only': 'Bandura stressed learning through observation, not genetic maturation alone.',
  'Only through reinforcement of their own actions': "Bandura added that learning happens by watching others, not only through reinforcement of one's own actions.",
  'Moving through fixed stages': "Fixed stages describe theories such as Piaget's or Erikson's, not social learning theory.",
 }),
 'A kindergarten teacher asks students to clap the syllables in their names and say words that rhyme. Phonological awareness is': ('Phonological awareness is awareness of the sound structure of spoken words, such as syllables, rhymes and onsets. Phonemic awareness, working with individual sounds, is its most advanced level.', {
  'Understanding what is read': 'Understanding what is read is reading comprehension.',
  'Skill at neat handwriting': 'Handwriting is a motor skill, not phonological awareness.',
  'Knowing the names of letters': 'Knowing letter names is print knowledge (the alphabetic principle), not awareness of spoken sounds.',
 }),
 'Cultural differences in eye contact, such as a student who avoids eye contact with adults, should be': ("In many cultures, avoiding eye contact with adults shows respect. Culturally responsive teachers learn about students' cultural norms instead of misreading them as problems.", {
  'Taken as a sign of autism': 'Avoiding eye contact by itself does not indicate autism, especially when it may reflect cultural norms.',
  'Ignored entirely by the teacher': 'Context matters. The teacher should understand the behavior, not ignore it.',
  'Treated as a sign of defiance': 'Treating a respectful cultural behavior as defiance can damage the relationship and lead to unfair discipline.',
 }),
 'Which annual goal is written in measurable terms?': ('A measurable goal names the condition (given a 4th-grade passage), an observable behavior (will read), a criterion (100 words correct per minute in 3 of 4 probes) and a timeframe. That lets the team know when the goal is met.', {
  'Ana will improve her reading skills during the school year': '"Improve her reading skills" names no criterion or measurable behavior.',
  'Ana will enjoy reading more at school and at home': '"Enjoy reading" is not observable or measurable.',
  'Ana will try harder in reading class each day this year': '"Try harder" is not observable or measurable.',
 }),
 "A teacher keeps a folder of a student's writing samples from September to May to show growth. A portfolio assessment": ("A portfolio assessment gathers samples of a student's work over time to show growth. Portfolios work well with rubrics and student reflection.", {
  'Is a single timed test': 'A single timed test is a one-time measure, not a collection over time.',
  'Compares students nationally': 'Comparing students nationally is what norm-referenced tests do.',
  'Is used only in art classes': 'Portfolios are used in all subjects, not only in art.',
 }),
 'A new special education teacher is setting up her resource room in August. Her classroom management plan should begin with': ('A strong classroom management plan starts with a few positively stated expectations that are explicitly taught, practiced and acknowledged. Teaching expectations is a core PBIS Tier 1 practice.', {
  'A long list of rules and punishments': 'Long lists of rules and punishments are hard to remember and are reactive rather than preventive.',
  'No rules, to build trust': 'Students need clear structure. Having no rules creates confusion, not trust.',
  'Consequences and nothing else': 'Consequences alone are reactive. Teaching expectations first prevents problems.',
 }),
 'The role of the school psychologist on the team typically includes': ("School psychologists usually conduct and interpret evaluations, consult on behavior and learning, and support students' mental health. Exact roles vary by district.", {
  'Teaching general education classes': 'School psychologists do not usually teach general education classes.',
  'Writing all IEP goals alone': 'IEP goals are written by the team, not by one person.',
  'Providing transportation': "Transportation is not a school psychologist's role.",
 }),
 "Before starting a new reading intervention, a teacher records a student's fluency for five days. This baseline is": ("Baseline data are collected before intervention begins, usually at least three data points. They show the student's starting level, so later data can be compared to judge progress.", {
  'The final score at the end': 'The final score at the end shows the outcome, not the starting point.',
  'The goal for the year': 'The goal is the target level, shown by the aimline.',
  'The class average': "The class average is not the student's baseline.",
 }),
 "The CEC's ethical principles call on special educators to": ("The CEC's Ethical Principles and Professional Practice Standards call on special educators to keep challenging expectations, use evidence and data, protect students' safety and well-being, partner with families and practice collegially.", {
  'Use aversive techniques when convenient': 'CEC opposes aversive techniques and the use of practices for convenience.',
  'Avoid working with families': 'CEC stresses respectful partnerships with families.',
  'Prioritize paperwork over students': "CEC puts students' needs first. Paperwork supports services but never outranks students.",
 }),
 'Inclusion research generally shows that students with disabilities in general education with appropriate supports': ('Research reviews show that students with disabilities in general education with adequate supports often do as well as or better than peers in separate settings, academically and socially. Placement is still an individual IEP team decision.', {
  'Always perform worse in general classes': 'Research does not support that students always do worse in general classes.',
  "Harm their classmates' learning": "Research generally finds no harm to classmates' learning, and some benefits.",
  'Gain nothing socially from inclusion': 'Inclusion often brings social benefits, such as friendships and peer models.',
 }),
 "A student's reading difficulty is caused primarily by inconsistent schooling after moving between countries. Under IDEA, the team": ('IDEA does not allow a team to find a specific learning disability when the main cause of the difficulty is a lack of appropriate instruction in reading or math, or limited English proficiency. Inconsistent schooling must be addressed with instruction first.', {
  'Must identify an SLD to provide help': 'The exclusion clause applies. The team cannot identify an SLD when lack of instruction is the main cause.',
  'Should place her in special education to catch up': 'Special education is not a remedy for missed schooling. She needs strong general instruction and intervention.',
  'Should test her only in English': 'Testing only in English is not the rule, and it would not address the cause of her difficulty.',
 }),
 'Collaborative Strategic Reading combines': ('Collaborative Strategic Reading (CSR), developed by Klingner and Vaughn, teaches reading comprehension strategies (preview, click and clunk, get the gist, wrap up) in cooperative groups. It was designed for mixed-ability classrooms.', {
  'Phonics with spelling lessons': 'CSR focuses on comprehension strategies, not phonics and spelling.',
  'Math with reading lessons': 'CSR is a reading comprehension approach, not combined math lessons.',
  'Silent reading only': 'CSR is cooperative and strategy-based, not silent reading alone.',
 }),
 'Tier 3 interventions differ from Tier 2 because they are': ('Tier 3 interventions are more intensive and individualized than Tier 2, with more time, smaller groups and more frequent progress monitoring. Tier 3 is not the same as special education, though it may include students with IEPs.', {
  'Less intensive than Tier 2 support': 'Tier 3 is more intensive than Tier 2, not less.',
  'Delivered to all students in the school': 'Support for all students is Tier 1.',
  'Only for students in special education': 'Tier 3 serves any student who needs intensive help, not only those in special education.',
 }),
 'A family learns their newborn has Down syndrome and asks about its cause. Down syndrome is most commonly caused by': ('Most cases of Down syndrome are caused by trisomy 21, an extra copy of chromosome 21. It is associated with intellectual disability and some health conditions, such as heart defects.', {
  'A missing X chromosome': 'A missing X chromosome causes Turner syndrome, not Down syndrome.',
  'Prenatal alcohol exposure': 'Prenatal alcohol exposure causes fetal alcohol spectrum disorders.',
  'Lack of oxygen at birth': 'Lack of oxygen at birth can cause conditions such as cerebral palsy, not Down syndrome.',
 }),
 'A sixth grader often asks to see the nurse with stomachaches before tests and avoids reading aloud. Anxiety disorders in students may look like': ('Anxiety in students often shows up as avoidance (of reading aloud or tests), physical complaints such as stomachaches, worry and frequent nurse visits. Teachers should share concerns with the team and support coping strategies.', {
  'Aggression and nothing else': 'Some anxious students act out, but anxiety more often shows as avoidance and physical complaints.',
  'Very high energy': 'Very high energy is more typical of hyperactivity than anxiety.',
  'No interest in grades': 'Anxious students often care a great deal about grades.',
 }),
 'Intellectual disability is identified by': ('The AAIDD and IDEA identify intellectual disability by significant deficits in both intellectual functioning (IQ) and adaptive behavior, beginning during the developmental period. An IQ score alone is not enough.', {
  'An IQ score with no other data': 'An IQ score alone is not enough; adaptive behavior must also be assessed.',
  'Low grades in a single subject area': 'Low grades in one subject suggest a specific difficulty, not an intellectual disability.',
  'Behavior problems at school': 'Behavior problems alone do not indicate intellectual disability.',
 }),
 'A teacher plans to grade a science project and wants students to know how it will be scored. A rubric is most useful when': ('Rubrics work best when the criteria and performance levels are clear and shared with students before they start. Clear criteria improve scoring reliability and help students aim for quality.', {
  'It is kept secret from students': 'Keeping the rubric secret means students cannot use it to guide their work.',
  'It has only one level of performance': 'Rubrics describe several levels of performance; one level would not show quality differences.',
  'It is used only by the teacher': 'Students benefit from using rubrics to plan and self-assess, not only the teacher.',
 }),
 "A parent says her son's IQ score shows exactly how smart he is. The teacher wants to give an accurate answer. Which statement about IQ tests is accurate?": ('IQ tests estimate some cognitive abilities, and every score has measurement error and some cultural influence. Eligibility decisions must use several sources of data, not one IQ score.', {
  'They are free of cultural influence': 'No test is free of cultural influence; language and experience affect performance.',
  'They are enough for any eligibility decision': 'IDEA bars using any single measure as the sole basis for eligibility.',
  'They measure fixed, inborn intelligence precisely': 'IQ scores estimate current abilities with error. They do not measure fixed, inborn intelligence precisely.',
 }),
 'A student with epilepsy falls to the floor and begins to shake during class. The other students are frightened. The teacher should first': ("During a tonic-clonic seizure, keep the student safe: move objects away, cushion the head, turn the student on their side if possible and time the seizure. Follow the student's seizure plan and call emergency services if it lasts more than five minutes. Never put anything in the mouth or restrain the student.", {
  "Put something in the student's mouth": 'Putting objects in the mouth can break teeth or cause choking. It is never safe.',
  'Hold the student down firmly': 'Holding the student down can cause injury. Let the seizure run its course while keeping the area safe.',
  'Give the student water right away': 'Giving water during or right after a seizure risks choking. Wait until the student is fully alert.',
 }),
 'Pivotal Response Treatment targets': ('Pivotal Response Treatment (PRT) is a naturalistic, play-based approach that targets "pivotal" areas, such as motivation and responding to multiple cues, which lead to wide gains. It uses child choice, turn-taking and natural rewards tied to the activity.', {
  'Academic skills taught with worksheets and grades': 'PRT is play-based and naturalistic; it does not rely on worksheets and grades.',
  'Motor skills practiced with adult-chosen rewards': 'PRT targets pivotal areas such as motivation, not motor skills, and it uses child-chosen, natural rewards.',
  'Discrete trials at a table with token rewards': 'Discrete trials at a table with tokens describe discrete trial training, a more structured approach than PRT.',
 }),
 'A speech-language pathologist may provide services': ('School SLPs use several service models: push-in services in the classroom, small pull-out groups, and consultation or co-teaching with teachers. The IEP team picks what fits the student.', {
  'In a separate speech room, pulled out from class': 'Pull-out services are one option, but SLPs also work in classrooms and consult with teachers.',
  'To students with autism who are nonspeaking': 'SLPs serve students with many communication needs, such as articulation, language, fluency and voice, not only nonspeaking autistic students.',
  'After school, outside the regular school day': 'Speech-language services are usually provided during the school day as part of the IEP.',
 }),
 "A student's IEP lists extended time of time and a half. The teacher is giving a 60-minute classroom test. On this test, the student should receive": ('Time and a half means 1.5 times the standard time. On a 60-minute test, 60 x 1.5 = 90 minutes. Teachers must give IEP accommodations exactly as written.', {
  '120 minutes': 'One hundred twenty minutes is double time (2 x 60), not time and a half.',
  '60 minutes': 'Sixty minutes is the standard time, with no extension.',
  'Unlimited time': 'The IEP specifies time and a half, so the extension is not unlimited.',
 }),
 "A teacher discusses a student's IEP details with a friend at a restaurant. This violates": ("Sharing identifiable details from a student's IEP without consent violates FERPA, IDEA's confidentiality rules and professional ethics, even outside school. Information should go only to people with a legitimate educational interest.", {
  'Nothing, since no name was used in the conversation': 'Details can identify a student even without a name, especially in a small community.',
  'School policy, but no federal privacy law applies': "Federal law, including FERPA and IDEA's confidentiality rules, applies, not just school policy.",
  'Copyright law, because the IEP is a school document': 'The concern is student privacy, not copyright.',
 }),
 'Universal screening in MTSS is used to': ('In MTSS, universal screening is a brief assessment given to all students several times a year to flag those who may need extra help. Flagged students then get closer monitoring or intervention.', {
  'Diagnose disabilities': 'Screeners cannot diagnose disabilities; diagnosis needs a full evaluation.',
  'Assign grades': 'Screening results guide support, not grades.',
  'Place students in SpEd': 'Screening does not place students in special education; that requires a full evaluation and eligibility decision.',
 }),
 'A screener shows a third grader may be at risk in math. The teacher then gives a longer test to pinpoint which skills are missing. Diagnostic assessment differs from screening because it is': ('Screening is brief and given to everyone to find risk. Diagnostic assessment is longer and analyzes specific skills in depth to pinpoint exactly which skills are missing, so teaching can target them.', {
  'It is used mainly to assign grades': 'Assigning grades is the main use of summative tests, not diagnostic assessment.',
  'It is given briefly to all students': 'Brief tests given to all students are screeners.',
  'It compares students to national norms': 'Comparing students to national norms is the purpose of norm-referenced tests.',
 }),
 'Stay-put means that during due process proceedings the student': ("Under IDEA's stay-put rule, a student remains in the current educational placement during due process proceedings unless the parents and district agree otherwise. Exceptions apply to certain discipline-related interim placements.", {
  'Stays out of school': 'Stay-put keeps the student attending school in the current placement.',
  'Must be home-schooled': 'Stay-put keeps the current school placement; it does not require home-schooling.',
  'Moves to the proposed placement': 'The student stays in the current placement, not the placement the district proposed.',
 }),
 'Which is a high-leverage practice in special education?': ("The CEC and CEEDAR Center's high-leverage practices include explicit instruction, scaffolded supports, flexible grouping and feedback. These practices have strong research support.", {
  'Round-robin reading': 'Round-robin reading has weak evidence and can embarrass struggling readers.',
  'Assigning busywork': 'Busywork does not target learning goals and is not an evidence-based practice.',
  'Learning-styles matching': 'Matching instruction to learning styles has weak evidence and is not a high-leverage practice.',
 }),
 'Story grammar instruction teaches students to identify': ('Story grammar instruction teaches students the common parts of narrative text: characters, setting, problem, events (plot) and resolution. Knowing this structure supports comprehension and retelling.', {
  'Parts of speech in sentences': 'Parts of speech are grammar concepts, not story grammar.',
  'Spelling rules for words': 'Spelling rules are word-level skills, not story elements.',
  'Basic math facts': 'Math facts are unrelated to story grammar.',
 }),
 'Social narratives such as Social Stories are used to': ('Social narratives such as Social Stories describe a situation, what is likely to happen and what the student can do, in a short, personalized format. They are an established practice for autistic students, best combined with other strategies.', {
  'Punish problem behavior': 'Social narratives teach and prepare; they are not punishment.',
  'Teach reading and nothing else': 'Their purpose is social understanding, not reading instruction.',
  "Assess a student's IQ": 'Social narratives are not assessments and do not measure IQ.',
 }),
 'The social model of disability holds that': ("The social model of disability holds that much of disability comes from barriers in society, such as inaccessible buildings, materials and attitudes, rather than only from a person's impairment. It supports universal design and removing barriers.", {
  'Disability is only a medical problem to fix': 'Seeing disability only as a medical problem to fix is the medical model.',
  'Disability is a moral failing': 'No mainstream model treats disability as a moral failing.',
  'Barriers can never be removed': 'The social model holds that barriers can and should be removed.',
 }),
 "A district finds that students' fall reading scores closely match their spring state test results. Predictive validity is shown when": ('Predictive validity is shown when scores on one measure accurately forecast later performance, such as fall reading scores predicting spring state test results. It is a type of criterion-related validity.', {
  'Items match the curriculum': 'Items matching the curriculum shows content validity.',
  'Two raters agree on scores': 'Two raters agreeing shows interrater reliability.',
  'Scores are stable over a week': 'Scores staying stable over a short time show test-retest reliability.',
 }),
 'A team is evaluating a deaf student whose main language is American Sign Language. Under IDEA, assessments for eligibility must be administered': ("IDEA requires assessments to be given in the child's native language or other mode of communication, such as ASL, in the form most likely to give accurate information. Nondiscriminatory evaluation is a core IDEA requirement.", {
  'In English only, for every student in the district': 'English-only testing for a student whose main language is ASL would likely give inaccurate results.',
  'In writing only, never orally': "Written-only testing is too limited and may not match the student's mode of communication.",
  'In groups to save time and staff': 'Eligibility assessments are usually given individually, and saving staff time is not a valid reason to change them.',
 }),
 'A 4-year-old says the tall, thin glass holds more juice than the short, wide glass, even after watching the same juice poured between them. This reflects': ('Conservation is understanding that an amount stays the same when its shape or container changes. Piaget found it develops in the concrete operational stage, around ages 7 to 11, so a 4-year-old who lacks it is typical.', {
  'An intellectual disability': 'Not yet understanding conservation is typical at age 4 and does not suggest an intellectual disability.',
  'A language disorder': "The child's language is fine; the error is about reasoning, not language.",
  'Formal operational reasoning': 'Formal operational reasoning is abstract thinking that begins around adolescence, far beyond this.',
 }),
 "A student's progress graph shows four data points in a row below the goal line. The teacher reviews the graph. The data suggest she should": ('A common progress-monitoring decision rule says that when four consecutive data points fall below the goal line, the teacher should first check that the intervention is being delivered with fidelity, then change or intensify it.', {
  'Continue with no changes': 'Four points below the goal line show the current plan is not working well enough.',
  'Stop monitoring progress': 'Monitoring must continue so the team can see whether the change works.',
  'Raise the goal line': 'Raising the goal is for data above the goal line, not below it.',
 }),
 'A student with a specific learning disability in reading most likely shows': ('A specific learning disability in reading shows as unexpected difficulty with word reading or comprehension despite good teaching. IDEA excludes difficulties primarily caused by sensory impairments, intellectual disability, emotional disturbance, cultural or economic factors or limited English proficiency.', {
  'Trouble caused mainly by limited English': 'Difficulty caused mainly by limited English proficiency is excluded from SLD.',
  'Problems caused mainly by a visual impairment': 'Problems caused mainly by a visual impairment are excluded from SLD.',
  'Low functioning in all cognitive areas': 'Low functioning across all cognitive areas suggests intellectual disability, not a specific learning disability.',
 }),
 'A transition team gives a 16-year-old interest and skills inventories. The team discusses what to do with the results. Transition assessment results should be': ('Transition assessment results should drive the IEP: they inform measurable postsecondary goals, the course of study and transition services. Assessment should be ongoing and age-appropriate.', {
  'Filed away without being used': 'Filing results without using them wastes the data and misses the purpose of transition assessment.',
  'Used only for college applications': 'Results guide all transition planning, including work and independent living, not only college applications.',
  'Given once in ninth grade only': "Transition assessment should be ongoing, updated as the student's interests and skills grow.",
 }),
 'Check-In/Check-Out (CICO) is': ('Check-In/Check-Out (CICO) is a Tier 2 intervention: the student checks in with a mentor each morning, gets feedback on a point card through the day and checks out in the afternoon. It works best for attention-maintained behavior.', {
  'A Tier 3 functional analysis': 'Functional analysis is an individualized Tier 3 assessment, not CICO.',
  'A Tier 1 schoolwide rule': 'Schoolwide rules are Tier 1 supports, while CICO targets a small group of students.',
  'A school suspension policy': 'CICO is a positive support, not a suspension policy.',
 }),
 'A teacher prepares for a conference with a family who recently arrived from another country. Working with families from diverse cultures, a teacher should': ("Family-centered, culturally responsive practice means learning each family's priorities, values and preferred ways to communicate, and using interpreters when needed. It builds trust and partnership.", {
  'Assume all families share the same values': 'Families differ in values and priorities; assuming they are all the same can lead to misunderstanding.',
  'Communicate only in English': 'Families who use other languages need interpreters and translated materials to take part fully.',
  'Limit contact to report cards': 'Ongoing, two-way contact is needed; report cards alone are not enough.',
 }),
 'Transition planning must begin in the IEP in effect when the student turns': ('IDEA requires transition planning, with measurable postsecondary goals and transition services, in the IEP in effect when the student turns 16, or younger if the IEP team decides. Some states require it by 14.', {
  '14 in every state': 'Age 14 is a rule in some states, but the federal minimum is 16.',
  '18, the age of majority': 'Age 18 is too late; transition planning must begin by 16.',
  '21, when services end': 'Age 21 is when services often end, far too late to start planning.',
 }),
 'Fetal alcohol spectrum disorders result from': ('Fetal alcohol spectrum disorders (FASD) are caused by alcohol exposure before birth. They are preventable and can affect learning, attention, memory and behavior.', {
  'A dominant gene': 'FASD is not genetic; it results from prenatal alcohol exposure.',
  'A childhood head injury': 'The exposure is before birth, not a head injury in childhood.',
  'Lead exposure after age 5': 'Lead exposure is a different environmental hazard; FASD comes from prenatal alcohol.',
 }),
 "A student's annual IEP review is due in July, over summer break. The IEP must be in effect": ('IDEA requires an IEP to be in effect for each eligible child at the beginning of each school year. Teachers and service providers must have access to it and know their responsibilities.', {
  'Only after parents sign a progress report': 'Progress reports do not decide when an IEP is in effect.',
  'Within 90 days of the school year': 'The IEP must be in effect when the school year begins, not within 90 days.',
  'Only for students in self-contained classes': 'Every eligible student needs an IEP in effect, whatever the placement.',
 }),
 'A student says, "I know I can solve this if I keep working," and keeps trying hard problems. Self-efficacy refers to': ("Self-efficacy, a concept from Bandura, is a person's belief in their ability to succeed at a specific task. Mastery experiences, actually succeeding, are its strongest source.", {
  "A person's general self-esteem": 'Self-esteem is a broader sense of self-worth; self-efficacy is belief about a specific task.',
  "A person's measured IQ score": "An IQ score is a test result, not a belief about one's ability.",
  "A person's popularity with peers": "Popularity is about peer relationships, not belief in one's ability to succeed.",
 }),
 'Schaffer v. Weast (2005) held that the burden of proof in a due process hearing is on': ('In Schaffer v. Weast (2005), the Supreme Court held that the burden of proof in an IDEA due process hearing is on the party seeking relief, usually the party that filed the complaint. Some states set different rules.', {
  'Always the school district': 'The burden is not always on the district; it falls on whoever seeks relief.',
  'Always the parent': 'The burden is not always on the parent; it falls on whoever seeks relief.',
  'The hearing officer': 'The hearing officer decides the case; the parties carry the burden of proof.',
 }),
 'A psychologist gives an individually administered test and does not start at the first item. Basal and ceiling rules on such tests determine': ('Basal and ceiling rules on individually administered tests set where testing starts (basal: items the student is assumed to pass) and where it stops (ceiling: items the student is assumed to miss). They reduce testing time and frustration.', {
  'The passing score': 'Basal and ceiling rules do not set a passing score.',
  "The student's grade level": "They do not tell the student's grade level; they guide where to start and stop.",
  "The test's reliability": 'Reliability is a property of the test, not something basal and ceiling rules decide.',
 }),
 "A teacher notices a student who often skips breakfast cannot focus in the morning. Maslow's hierarchy suggests that a student who comes to school hungry will": ("Maslow's hierarchy places physiological needs, such as food, and safety needs before belonging, esteem and self-actualization. A hungry student will struggle to focus on learning until those basic needs are met.", {
  'Learn just as well as others': 'Unmet basic needs make it hard to learn as well as others.',
  'Be motivated by the hunger': 'Hunger distracts from learning; it does not motivate academic effort.',
  'Need no adjustments at school': 'Hungry students need support, such as connecting the family with breakfast programs.',
 }),
 'Each Tuesday, a teacher takes students with intellectual disabilities to a grocery store to practice finding items, paying and counting change. This is': ('Community-based instruction teaches functional skills, such as shopping and counting change, in the real settings where they will be used. It improves generalization for students with significant disabilities.', {
  'Classroom-based academic review': 'Classroom review happens in school; this instruction happens in the community.',
  'A recreational field trip': 'The trips have clear instructional goals, so they are more than recreation.',
  'Social skills training only': 'The trips teach shopping, money and other functional skills, not only social skills.',
 }),
 'Special factors the IEP team must consider include': ('IDEA lists special factors the IEP team must consider: behavior (if it impedes learning), limited English proficiency, blindness or visual impairment (braille), deafness or hard of hearing (communication), communication needs and assistive technology.', {
  "The student's medical diagnoses listed by the doctor": 'Medical diagnoses may inform the IEP but are not the listed special factors.',
  "The student's state test scores from last spring": 'State test scores inform present levels but are not a special factor.',
  "The parents' preferred placement for next year": "Parents' placement preferences are considered, but they are not one of the special factors.",
 }),
 'The required members of an IEP team include': ('Required IEP team members are the parents, at least one general education teacher (if the child is or may be in general classes), at least one special education teacher, a district representative and someone who can interpret evaluation results, plus others as appropriate and the student when suitable.', {
  'The principal and the school nurse, with the teacher sending a written report': 'The principal and nurse are not required members, and teachers must participate rather than only send a report.',
  'The school psychologist and the principal, with parents invited if they ask to attend': 'Parents are required members, not invited only on request.',
  'The special education teacher and the parents, without any general education teacher': 'A general education teacher is required when the child is or may be in general classes.',
 }),
 'Data collection during instruction should be': ('Data collection should be planned in advance (what, how and how often) and used to make instructional decisions. Data-based decision making is a high-leverage practice.', {
  'Only at the end of the year': 'End-of-year data come too late to adjust teaching during the year.',
  'Avoided to save time': 'Data guide teaching; skipping it to save time leads to guesswork.',
  'Collected but not reviewed': 'Collecting data without reviewing it wastes effort and misses the point.',
 }),
 'An IEP team member may be excused from a meeting when': ("Under 34 CFR 300.321(e), an IEP team member may be excused if the parent and district agree in writing. If the member's area will be discussed, that member must also give written input to the parent and team before the meeting.", {
  'The member is busy': 'Being busy is not enough; written agreement is required.',
  'The district decides alone': 'The district cannot decide alone; the parent must agree in writing.',
  'Never': 'Excusal is allowed when the parent and district agree in writing.',
 }),
 'Parent participation in IEP meetings means the district must': ('IDEA requires districts to notify parents early, schedule IEP meetings at a mutually agreed time and place, and offer alternatives such as phone or video. A meeting may proceed without parents only after documented attempts to involve them.', {
  'Require parents to come to the district office': 'Districts must offer alternatives, not require parents to come to the office.',
  'Hold meetings without parents whenever convenient': 'Parents must be included; meetings without them are allowed only after documented attempts.',
  'Send the IEP for signature only': 'Parents must take part in developing the IEP, not just sign it.',
 }),
 'A student with ADHD is also struggling to read despite good teaching. The team wonders whether to evaluate further. Comorbidity between ADHD and learning disabilities is': ('ADHD and learning disabilities often occur together; studies commonly find that roughly a third or more of students with ADHD also have a learning disability. A student with ADHD who struggles to read despite good teaching should be evaluated for both.', {
  'Impossible by definition': 'ADHD and learning disabilities can co-occur; one does not rule out the other.',
  'Rare in school-age children': 'Co-occurrence is common in school-age children, not rare.',
  'Found only in adults': 'Both conditions are common in children, not only adults.',
 }),
 'Collaboration between special and general educators is most effective when': ('Collaboration works best when special and general educators share planning time, goals and responsibility for student outcomes. Friend and Cook describe parity and shared accountability as key.', {
  'Roles are never discussed': 'Roles should be discussed and clear, so both teachers know their responsibilities.',
  'The special educator acts as an aide': 'When the special educator acts as an aide, the partnership loses its parity and expertise.',
  'They meet once a year': 'Collaboration needs ongoing planning, not one meeting a year.',
 }),
 'A behavior intervention plan should include': ('A strong behavior intervention plan is based on the FBA and includes prevention strategies (changing triggers), a replacement behavior to teach, how adults will respond to both behaviors and how data will be collected to check progress.', {
  'A set of consequences for each type of misbehavior in class': 'Consequences alone do not prevent behavior or teach a replacement.',
  'A reward chart with prizes for each good day of the week': 'A reward chart alone is not a BIP; it lacks prevention, replacement skills and function-based planning.',
  'A list of classroom rules posted where the student can see them': 'Posted rules alone do not address the function of the behavior or teach a replacement.',
 }),
 'Speech sound disorders differ from language disorders because they involve': ('Speech sound disorders involve producing speech sounds, such as articulation or phonological errors. Language disorders affect understanding or using vocabulary, grammar and discourse.', {
  'Grammar and vocabulary use': 'Grammar and vocabulary use are language skills.',
  'Reading comprehension': 'Reading comprehension is a literacy skill, not speech sound production.',
  'Social skills with peers': 'Social skills with peers relate to pragmatics or social communication, not speech sounds.',
 }),
 'Before asking a student to start a hard writing task, a teacher asks him to pass out papers, give a high five and name his favorite color, and he complies each time. She is using': ('Behavioral momentum (high-probability request sequence) gives several quick, easy requests the student is likely to follow before a harder one. The run of compliance increases the chance he will follow the difficult request.', {
  'Extinction procedure': 'Extinction withholds reinforcement for a behavior; nothing is withheld here.',
  'Response cost': 'Response cost removes reinforcers after a behavior; nothing is taken away here.',
  'Stimulus satiation': 'Stimulus satiation means a reinforcer loses power from too much exposure; it is unrelated to this sequence.',
 }),
 'An observer marks an interval if a behavior happens at any time during it, even for a second. Partial-interval recording tends to': ('Partial-interval recording marks an interval if the behavior occurs at any point during it, even briefly. That tends to overestimate how often the behavior happens. Whole-interval recording tends to underestimate.', {
  'Measure latency to respond': 'Latency is the time between a cue and a response, measured with latency recording.',
  'Count finished products': 'Counting finished products is permanent product recording.',
  'Underestimate how often it occurs': 'Whole-interval recording, which needs the behavior for the entire interval, tends to underestimate.',
 }),
 'Culturally responsive teaching includes': ("Culturally responsive teaching links instruction to students' cultures, languages and experiences while keeping high expectations. Gay and Ladson-Billings describe this as culturally relevant pedagogy.", {
  'Lowering expectations for some groups': 'Lowering expectations for some groups is inequitable and opposite to culturally responsive teaching.',
  "Ignoring students' cultures": "Ignoring students' cultures misses chances to connect learning to their lives.",
  'Using one textbook for everyone': "One textbook for everyone does not respond to students' different backgrounds.",
 }),
 'Short-term objectives or benchmarks are required in IEPs for': ('Since IDEA 2004, IEPs must include benchmarks or short-term objectives only for students who take alternate assessments aligned to alternate achievement standards. States may require them for more students.', {
  'Students who are 16 and in transition': 'Turning 16 brings transition planning requirements, not a federal requirement for short-term objectives.',
  'Students with speech or language impairments': 'Students with speech or language impairments do not need objectives under federal rules unless they take alternate assessments.',
  'Students in their first year of an IEP': 'The first year of an IEP does not trigger the federal requirement.',
 }),
 'Cerebral palsy is': ('Cerebral palsy is a group of movement and posture disorders caused by damage to the developing brain before, during or soon after birth. It is nonprogressive, and intellectual ability varies widely among people with CP.', {
  'A progressive muscle disease': 'A progressive muscle disease describes muscular dystrophy, not CP.',
  'A type of intellectual disability': 'CP is a movement disorder. Some people with CP have an intellectual disability, but many do not.',
  'An injury to the spinal cord': 'CP comes from brain damage, not a spinal cord injury.',
 }),
 'Which statement about typical language development is accurate?': ('Children usually understand more words than they can say, so receptive language develops ahead of expressive language. Learning two languages does not by itself cause language disorders.', {
  'Grammar is mastered before vocabulary': 'Children learn words before they combine them with grammar, so vocabulary comes first.',
  'Expressive language always develops first': 'Receptive language usually leads; children understand words before they say them.',
  'Bilingual children should be expected to be delayed overall': 'Bilingual children reach milestones on a typical schedule when both languages are counted together. Bilingualism does not cause delay.',
 }),
 'A team observes the classroom, cafeteria and bus to see what each setting requires of a student. This ecological assessment examines': ('Ecological assessment looks at the demands of the environments where a student spends time, such as the classroom, cafeteria and bus, and how well the student meets them. It is common in transition and functional skills planning.', {
  'Test scores alone': 'Ecological assessment looks at real settings, not test scores alone.',
  'Family income levels': 'Family income is not the focus; the demands of each setting are.',
  'Medical records alone': 'Medical records alone do not show what each setting requires of the student.',
 }),
 'A teacher gives a quick quiz halfway through a lesson and reteaches the part most students missed. Formative assessment differs from summative assessment because it is': ('Formative assessment happens during instruction so the teacher can check understanding and adjust, such as reteaching what most students missed. Summative assessment measures learning at the end.', {
  'It is standardized and given the same way in all schools': 'Formative assessment is usually informal and teacher-made, not standardized across schools.',
  'It is given at the end of a unit to measure learning': 'End-of-unit tests that measure learning are summative.',
  'It is used mainly to assign final grades for the term': 'Assigning final grades is the main use of summative assessment.',
 }),
 'Text structure instruction for informational text teaches patterns such as': ('Informational texts are organized in patterns such as cause and effect, compare and contrast, problem and solution, sequence and description. Teaching students to recognize these structures helps comprehension and recall.', {
  'Rhyme schemes in poems': 'Rhyme schemes belong to poetry, not informational text structure.',
  'Character motives and traits in stories': 'Character motives and traits are elements of narrative stories.',
  'Story grammar elements only': 'Story grammar elements describe narrative text, not informational text.',
 }),
 'Generalization is often difficult for students with intellectual disability, so teachers should': ('Students with intellectual disability often have trouble transferring skills to new settings. Teachers should plan for generalization by teaching across several settings, people and materials, using many examples.', {
  'Teach in only one setting': 'Teaching in only one setting makes it less likely the skill transfers.',
  'Avoid real-world practice': 'Real-world practice is one of the best ways to build generalization.',
  'Use one example only': 'Using one example limits transfer; many varied examples help students generalize.',
 }),
 "A teacher uses an ABAB design to test whether praise reduces a student's call-outs. A functional relationship is shown when": ('In an ABAB (withdrawal) design, behavior is measured during baseline (A), intervention (B), a return to baseline (A) and intervention again (B). A functional relationship is shown when behavior changes each time the intervention is added or removed.', {
  'The baseline phase is skipped': 'Baseline data are needed to compare with intervention data.',
  'Several interventions change at the same time': 'Changing several interventions at once makes it impossible to tell which one caused the change.',
  'Behavior changes once and then levels off': 'A single change that levels off is not replicated, so it does not show a functional relationship.',
 }),
 'The IEP must include a statement of how progress toward goals will be measured and': ('IDEA requires the IEP to state how progress toward annual goals will be measured and when periodic reports on that progress will be given to parents, often along with report cards.', {
  "The teacher's salary": 'Teacher salaries are unrelated to the IEP.',
  'Daily lesson plans': 'Daily lesson plans are not part of the IEP.',
  'A list of all textbooks': 'The IEP does not list all textbooks.',
 }),
 'Fluency instruction with the strongest evidence includes': ('The National Reading Panel found that guided repeated oral reading, with feedback from a teacher, parent or peer, improves fluency. It has the strongest evidence among fluency approaches.', {
  'Round-robin reading aloud': 'Round-robin reading gives each student little practice and can embarrass struggling readers.',
  'Speed drills on word lists only': 'Speed drills on word lists are narrow; fluency also needs connected text and expression.',
  'Silent reading on its own': 'Independent silent reading alone has weaker evidence for improving fluency.',
 }),
 'A teacher tells a student, "When you finish your math problems, you can use the computer." This is an example of': ('The Premack principle uses a preferred activity (computer time) to reinforce a less preferred one (math problems): "first work, then reward." It is also called "first-then" or Grandma\'s rule.', {
  'Negative reinforcement': 'Negative reinforcement removes something unpleasant to increase behavior; here a preferred activity is added.',
  'Response cost': 'Response cost removes something after behavior; nothing is taken away here.',
  'Extinction': 'Extinction withholds reinforcement; here reinforcement is promised.',
 }),
 "A test report lists a student's reading score as a stanine. The parent asks what that scale means. Stanines range from": ('Stanine ("standard nine") scores divide the distribution into nine bands, from 1 to 9, with a mean of 5. Stanines 4 to 6 are average.', {
  '0 to 100, with 50 as average': 'A scale of 0 to 100 with 50 as average describes percentile ranks.',
  '1 to 10, with 5 as average': 'Stanines run from 1 to 9, not 1 to 10.',
  '100 to 200, with 150 as average': 'A 100 to 200 scale is not stanines.',
 }),
 'When most data points are above the goal line, the teacher should consider': ('When most data points are above the goal line, the student is progressing faster than expected. The teacher should consider raising the goal, in line with Endrew F.\'s "appropriately ambitious" standard.', {
  'Changing to an easier intervention': 'Strong progress means the intervention is working; switching to an easier one makes no sense.',
  'Stopping instruction': 'Instruction should continue so progress keeps going.',
  'Lowering the goal': 'The student is exceeding the goal, so lowering it would reduce expectations.',
 }),
 'Families of children with disabilities may experience': ("Families react to a child's disability in many ways, and reactions can shift over time. Stage models such as fixed grief stages are not universal. Educators should respect families as experts on their child and adapt to each family.", {
  'The same grief stages in fixed order': 'Families do not all move through the same grief stages in a fixed order.',
  'No special stress at all': 'Many families experience some added stress, along with strengths and joys.',
  'Money worries and nothing else': 'Families may face many kinds of stress, such as time, services and emotions, not only money.',
 }),
 'Spina bifida may require which school health service?': ('Many students with spina bifida need clean intermittent catheterization during the school day. In Irving ISD v. Tatro (1984), the Supreme Court held that catheterization is a related service schools must provide.', {
  'Kidney dialysis': 'Kidney dialysis is a medical treatment not provided in school.',
  'Chemotherapy treatments': 'Chemotherapy is a cancer treatment, not related to spina bifida, and is not a school service.',
  'Insulin pump management': 'Insulin pump management relates to diabetes, not spina bifida.',
 }),
 'Under FERPA, rights transfer to the student when the student': ('Under FERPA, rights transfer from parents to the student when the student turns 18 or attends a postsecondary institution at any age. That student is called an eligible student.', {
  'Enters high school': 'Entering high school does not transfer FERPA rights.',
  'Turns 16': 'Turning 16 does not transfer FERPA rights.',
  'Graduates from elementary school': 'Finishing elementary school does not transfer FERPA rights.',
 }),
 'A visual schedule helps students with autism because it': ('Visual schedules show the order of activities in pictures or words. They give autistic students predictability, ease transitions and build independence. Visual supports are an evidence-based practice in the NCAEP review.', {
  'Replaces instruction': 'A visual schedule supports instruction; it does not replace it.',
  'Is only for young children': 'Visual schedules help students of all ages, including adults.',
  'Punishes behavior': 'Visual schedules are a support, not a punishment.',
 }),
 "A student says 'wabbit' for 'rabbit' at age 8. This most likely indicates": ('Many children make /r/ errors early, but most resolve by about age 7 or 8. An 8-year-old who still says "wabbit" has an articulation error that warrants evaluation by a speech-language pathologist.', {
  'A disorder of grammar and syntax': 'Substituting one sound for another is a speech sound error, not a grammar problem.',
  'A hearing loss in one ear': 'Nothing suggests hearing loss; the error is a typical sound substitution that has not resolved.',
  'Typical speech at any age': 'The error is typical in young children but not at age 8.',
 }),
 'An IEP must be reviewed': ('IDEA requires the IEP team to review the IEP at least once a year to check progress and revise goals and services. A full reevaluation happens at least every three years.', {
  'When parents ask for it': 'Parents may request reviews, but an annual review is required whether or not they ask.',
  'At least once a month': 'IDEA does not require monthly IEP reviews.',
  'Every three years': 'Every three years is the reevaluation timeline, not the IEP review.',
 }),
 'Assistive technology under IDEA includes': ("Under IDEA, assistive technology includes both devices (items that increase or maintain a child's abilities) and services (help choosing, getting and using them, plus training). Surgically implanted devices, such as cochlear implants, are excluded.", {
  'Computers and nothing else': 'AT includes many devices, from pencil grips to communication devices, not only computers.',
  'Devices costing over $500 only': 'IDEA sets no cost threshold for assistive technology.',
  'Implants like cochlear implants': 'Surgically implanted devices such as cochlear implants are excluded from the AT definition.',
 }),
 'Students with intellectual disability typically benefit most from': ('Students with intellectual disability typically learn best with explicit, systematic instruction, plenty of practice and feedback, and access to the general curriculum with supports.', {
  'Discovery learning with no guidance': 'Discovery learning with no guidance gives too little support for many students with ID.',
  'Lower expectations across the board': 'Lowering expectations across the board limits learning and conflicts with Endrew F.',
  'Avoiding grade-level content entirely': 'Access to grade-level content, with supports, is important and required by IDEA.',
 }),
 'An exit ticket is an example of': ("An exit ticket is a brief question or task at the end of a lesson that checks understanding. It is formative because the results guide the next day's instruction.", {
  'Summative state testing': 'State testing is summative and large-scale; an exit ticket is a quick daily check.',
  'Norm-referenced assessment': 'Exit tickets do not compare students with a norm group.',
  'Diagnostic IQ testing': 'Exit tickets are classroom checks, unrelated to diagnostic IQ testing.',
 }),
 'Self-determination includes': ("Self-determination includes making choices, setting goals, solving problems and self-advocating. Wehmeyer's research links stronger self-determination to better adult outcomes for students with disabilities.", {
  'Doing what adults decide': 'Doing whatever adults decide is the opposite of self-determination.',
  'Academic skills only': 'Self-determination is about choices and self-direction, not only academic skills.',
  'Skipping transition planning': 'Self-determination is a central part of transition planning, not a reason to skip it.',
 }),
 'The confidence interval for a score of 92 with an SEM of 3 at about 95 percent is': ('A 95 percent confidence interval is about plus or minus 2 SEM. With a score of 92 and an SEM of 3, that is 92 - 6 = 86 to 92 + 6 = 98.', {
  '80 to 104': 'A range of 80 to 104 is plus or minus 12, about 4 SEMs.',
  '89 to 95': 'A range of 89 to 95 is plus or minus 1 SEM, about a 68 percent interval.',
  '92 only': 'Every score has measurement error, so a single point is not a confidence interval.',
 }),
 'A teacher gives students stars for on-task work, which they trade on Fridays for extra recess or small prizes. This is': ('A token economy gives tokens (stars, points) for target behaviors that students later trade for backup reinforcers, such as extra recess. Tokens should be paired with praise and gradually faded.', {
  'Response cost': 'Response cost removes tokens after a behavior; here tokens are earned.',
  'Behavioral contracting': 'Behavioral contracting is a written agreement between student and teacher about behavior and rewards.',
  'Shaping': 'Shaping reinforces closer and closer approximations of a target behavior.',
 }),
 'Pragmatic language refers to': ('Pragmatic language is the social use of language: taking turns, staying on topic, reading social cues and adjusting language to the listener. Social communication differences are a core feature of autism.', {
  'Pronouncing speech sounds': 'Pronouncing speech sounds is articulation.',
  'The size of vocabulary': 'Vocabulary size relates to semantics.',
  'Spelling words correctly': 'Spelling is a literacy skill, not pragmatics.',
 }),
 'Placement decisions must be made': ("Placement decisions are made by a team that includes the parents, based on the student's IEP and in the least restrictive environment. Placement is individualized.", {
  'By the principal alone': 'The principal cannot decide placement alone; it is a team decision.',
  'By disability category': 'Placement cannot be based on the disability category.',
  'Before the IEP is written': 'Placement is decided after the IEP is written, based on it.',
 }),
 'Self-monitoring interventions teach students to': ('Self-monitoring teaches students to observe and record their own behavior, such as whether they are on task when a signal sounds. It is evidence-based for students with ADHD and learning disabilities.', {
  'Have peers watch and record them': 'When peers watch and record, it is peer monitoring, not self-monitoring.',
  'Avoid all feedback': 'Self-monitoring gives students feedback on their own behavior, not less feedback.',
  "Grade others' work": "Grading others' work is peer review, not self-monitoring.",
 }),
 'Offering choices, such as which problems to do first, is an example of': ('Offering choices happens before the behavior, so it is an antecedent strategy. Choice gives students some control and increases engagement and cooperation.', {
  'A consequence strategy': 'Consequence strategies happen after behavior, such as praise or loss of privileges.',
  'A token economy': 'A token economy gives tokens for behavior; offering choices is different.',
  'A punishment': 'Choice is a positive support, not a punishment.',
 }),
 "A student's subtest scores are 88 and 93, and their confidence intervals overlap. A parent asks which skill is weaker. The team should": ('When confidence intervals for two scores overlap, the difference between them may be due to measurement error. The team should not conclude that one skill is truly weaker without more evidence.', {
  'Average them as percentiles': 'Averaging the scores as percentiles does not answer the question and is statistically unsound.',
  'Ignore both scores entirely': 'Both scores give useful information; they just may not be meaningfully different.',
  'Conclude a significant weakness': 'Overlapping intervals suggest the difference is not significant.',
 }),
 'Deaf-blindness under IDEA means': ('IDEA defines deaf-blindness as combined hearing and vision loss that causes such severe communication and other needs that the child cannot be served in programs for deafness or blindness alone. Many students who are deaf-blind have some residual vision or hearing.', {
  'A hearing loss with color blindness': 'Color blindness is not a vision loss of the kind that defines deaf-blindness.',
  'Any two disabilities in one student': 'Deaf-blindness specifically means combined hearing and vision loss, not any two disabilities.',
  'Total loss of sight and hearing only': 'Total loss of both senses is not required; many students have some sight or hearing.',
 }),
 'Goal setting combined with progress graphing helps students because it': ('When students set goals and graph their own progress, they can see their growth, which increases motivation and engagement.', {
  'Replaces instruction': 'Goal setting and graphing support instruction; they do not replace it.',
  'Lowers expectations': 'Goal setting usually raises expectations, not lowers them.',
  'Eliminates feedback': 'Graphing progress provides feedback; it does not eliminate it.',
 }),
 'A district plans to use a reading test to place students in intervention groups. The test must give results that fit that purpose. Validity refers to': ("Validity is whether a test's results support the intended use, such as placing students in intervention groups. A test can be reliable but still not valid for a particular use.", {
  'Consistency of scores over time': 'Consistency of scores over time is reliability, not validity.',
  'Length of the test': 'Test length can affect reliability but is not what validity means.',
  'Number of items on it': 'The number of items is not the definition of validity.',
 }),
 'Video modeling involves': ('Video modeling shows a video of someone performing a skill correctly, and the student then imitates it. In video self-modeling, the student is shown doing the skill successfully.', {
  'Recording students to punish them': 'Recording students to punish them is not modeling and is inappropriate.',
  'Watching movies as a reward': 'Watching movies as a reward is reinforcement, not modeling.',
  'Filming lectures for absent students': 'Filming lectures is a way to share content, not video modeling.',
 }),
 'Age-appropriate transition assessments include': ("Age-appropriate transition assessments gather data on a student's interests, preferences, strengths and needs, using tools like interest inventories, interviews, situational assessments and job tryouts.", {
  'IQ tests given at each three-year reevaluation': 'IQ tests are not designed to show postsecondary interests and preferences.',
  'State tests in reading and math from last spring': 'State tests measure academic skills, not transition interests or work preferences.',
  "Grades from the student's core academic classes": 'Grades do not show interests, preferences or career goals.',
 }),
 'A team is deciding whether a fourth grader has a specific learning disability. Under IDEA, the SLD eligibility process requires that the team': ('IDEA (34 CFR 300.310) requires that an SLD evaluation include an observation of the student in the regular classroom (or an age-appropriate setting for young children) to document academic performance and behavior in areas of difficulty.', {
  'Use only parent reports': 'Parent reports are important but too narrow on their own.',
  'Use only standardized tests': 'Standardized tests alone do not meet the requirement; observation is required.',
  'Skip the classroom observation': 'The classroom observation is required, not optional.',
 }),
 'Time delay prompting involves': ('Time delay prompting starts by giving the prompt right away, then gradually lengthens the wait before the prompt so the student can respond independently. Constant and progressive time delay are evidence-based for students with ID and autism.', {
  'Delaying the start of instruction': 'Time delay refers to waiting before a prompt, not delaying the start of instruction.',
  'Giving breaks between tasks': 'Breaks between tasks are not time delay prompting.',
  'Using a timer for tests': 'Using a timer for tests is not a prompting procedure.',
 }),
 'A parent sees that her fifth grader has a reading grade equivalent of 3.2 and asks if he should be placed in third grade. Grade-equivalent scores are discouraged for decisions because they are': ('Grade-equivalent scores are easy to misread and use unequal units. A fifth grader with a GE of 3.2 scored like a typical early third grader on this test, but that does not mean he should be placed in third grade or that he has only third-grade skills.', {
  'They are too precise to use': 'Grade equivalents are not too precise; the problem is that they are misleading.',
  'They are required by IDEA': 'IDEA does not require grade-equivalent scores.',
  'They apply only to math tests': 'Grade equivalents are used in many areas, including reading.',
 }),
 'Increasing opportunities to respond (OTR) means': ('Opportunities to respond (OTR) are chances for students to answer, such as choral responding, response cards or partner talk. Higher OTR rates are linked to more engagement and fewer behavior problems.', {
  'Lecturing for longer periods': 'Longer lectures give students fewer chances to respond.',
  'Reducing practice time': 'Reducing practice time lowers opportunities to respond.',
  'Calling on one student at a time only': 'Calling on one student at a time gives most students few chances to answer.',
 }),
 'Executive functions include': ('Executive functions are mental skills such as working memory, inhibition and cognitive flexibility. They support planning, organization and self-regulation and are commonly weak in ADHD.', {
  'Vision and hearing': 'Vision and hearing are senses, not executive functions.',
  'Fine motor skills only': 'Fine motor skills are physical skills, not executive functions.',
  'Long-term vocabulary': 'Long-term vocabulary is stored knowledge, not an executive function.',
 }),
 'A resolution meeting must be held within': ("IDEA requires a resolution meeting within 15 days of the district receiving a parent's due process complaint, unless both sides waive it in writing or choose mediation. The full resolution period is 30 days.", {
  '60 days': 'Sixty days is not the deadline; the meeting must be held within 15 days.',
  '30 days': 'Thirty days is the full resolution period, not the deadline for the meeting.',
  'One year': 'One year is far too long; the meeting must be within 15 days.',
 }),
 'IDEA 2004 aligned IDEA with NCLB and also': ('IDEA 2004 aligned IDEA with No Child Left Behind and allowed response to intervention for SLD identification (while barring states from requiring a discrepancy). It moved required transition planning to age 16 and added resolution sessions and a two-year limit for filing due process complaints.', {
  'Created Section 504': 'Section 504 is part of the Rehabilitation Act of 1973, not created by IDEA 2004.',
  'Eliminated IEPs': 'IEPs remained the core of IDEA after 2004.',
  'Ended Child Find': 'Child Find remained a district duty under IDEA 2004.',
 }),
 'Related services include': ("IDEA's related services include speech-language services, occupational and physical therapy, counseling, transportation, school health and nursing services and others that help a child benefit from special education. Medical services count only for diagnosis or evaluation.", {
  'Tutoring and nothing else': 'Tutoring is not listed as a related service; academic help is part of special education itself.',
  'Medical treatment by a doctor or hospital': 'Medical treatment by a doctor or hospital is excluded, except for diagnostic or evaluation purposes.',
  'Private school tuition': 'Private school tuition is not a related service.',
 }),
 'The special circumstances that allow removal to an interim setting for up to 45 school days regardless of manifestation are': ('Under 34 CFR 300.530(g), schools may move a student to an interim alternative educational setting for up to 45 school days, whether or not the behavior is a manifestation, when the student carries or has a weapon, knowingly has or uses illegal drugs or sells controlled substances, or inflicts serious bodily injury at school.', {
  'Disrespect and defiance': "Disrespect and defiance are not among IDEA's three special circumstances.",
  'Fighting and truancy': 'Fighting and truancy are not special circumstances, unless fighting causes serious bodily injury.',
  'Any behavior over 10 days': 'Only the three listed circumstances qualify, not any behavior after 10 days.',
 }),
 'A fourth grader who is blind is joining a new classroom next week. The physical arrangement of the room should': ('A student who is blind relies on a consistent, predictable room layout to move safely and independently. Paths should be kept clear, and the student should be told about and shown any changes. This supports orientation and mobility.', {
  'Change often to build flexibility': 'Frequent changes make it hard to learn the room and create safety risks.',
  'Place the student at the back': 'Seating at the back does not help; the student needs good access to instruction and materials.',
  'Remove all materials': 'Removing materials limits learning; the goal is an organized, accessible room.',
 }),
 'Reflective practice for teachers involves': ("Reflective practice means systematically examining one's own teaching and student data to improve. Action research, peer observation and feedback support reflection.", {
  'Only self-praise': 'Reflection is honest analysis of strengths and weaknesses, not only self-praise.',
  'Avoiding feedback': 'Feedback from others gives reflection more to work with; avoiding it limits growth.',
  'Keeping the same lessons every year': 'Reflection leads to changes in teaching, not repeating the same lessons every year.',
 }),
 'A teacher gives a student a one-minute reading probe every week to track growth toward an IEP goal. Curriculum-based measurement probes are': ('Curriculum-based measurement (CBM), developed by Stanley Deno, uses brief, standardized probes given often (such as weekly) to track growth toward goals. The scores are graphed to judge progress.', {
  'Annual state tests': 'Annual state tests are given once a year, not weekly like CBM.',
  'Informal observations in class': 'Informal observations are not standardized timed probes.',
  'Long unit tests at the end': 'Long unit tests at the end are summative, not brief and frequent.',
 }),
 'Teachers are mandated reporters, which means they must': ('As mandated reporters, teachers must report suspected child abuse or neglect to child protective services or law enforcement, as state law requires. Reporting is based on reasonable suspicion, not proof.', {
  'Investigate abuse themselves before reporting': 'Teachers report; trained investigators investigate. Investigating alone can harm the case and the child.',
  'Report only with proof': 'Reasonable suspicion is enough; teachers do not need proof.',
  'Tell the family first': 'Telling the family first can put the child in danger and is not the required step.',
 }),
 'Professional organizations that support special educators include': ('The Council for Exceptional Children (CEC) and its divisions, such as the Division for Learning Disabilities and the Division for Early Childhood, support special educators with research, standards and professional learning.', {
  'Only state legislatures': 'State legislatures make laws; they are not professional organizations for educators.',
  'Test publishers': 'Test publishers are businesses that sell products.',
  'Private tutoring firms': 'Private tutoring firms are businesses, not professional organizations.',
 }),
 'A seventh grader with cerebral palsy has very limited speech and fine motor control, but testing shows average cognition. The team should': ('Limited speech and motor control do not mean limited thinking. With average cognition, the student should get augmentative and alternative communication (AAC), motor supports and grade-level instruction with high expectations.', {
  'Avoid academic instruction for now': 'She can learn grade-level content; avoiding academics would deny her FAPE.',
  'Limit her communication to yes and no answers': 'Limiting communication to yes and no answers would hide what she knows. Robust AAC lets her say much more.',
  'Assume she has an intellectual disability': 'Testing shows average cognition, so assuming an intellectual disability would be wrong and harmful.',
 }),
 'A middle school student with a specific learning disability in written expression has strong ideas but produces short, error-filled writing. A key support is': ('Students with a learning disability in written expression benefit from explicit writing strategy instruction (such as SRSD) plus technology, such as speech-to-text or word prediction, that reduces the burden of spelling and handwriting.', {
  'Copying paragraphs': 'Copying paragraphs does not teach the student how to plan and write.',
  'Lowering expectations for ideas': 'Her ideas are a strength; lowering expectations for ideas wastes it.',
  'Timed handwriting drills only': 'Handwriting drills alone do not address planning, organization and revision.',
 }),
 'Which law prohibits disability discrimination by any program receiving federal funds, including schools?': ('Section 504 of the Rehabilitation Act of 1973 bans disability discrimination by any program or activity receiving federal funds, including public schools.', {
  'Title IX': 'Title IX bans sex discrimination in education programs that receive federal funds.',
  'FERPA': 'FERPA protects the privacy of education records.',
  'The Higher Education Act': 'The Higher Education Act governs college funding and student aid.',
 }),
 'A teacher uses a rubric to score student essays. Rubrics improve': ('Rubrics list criteria and describe performance levels, which makes scoring more consistent across students and scorers and makes expectations clear to students.', {
  'IQ test reliability over time': 'Rubrics are for scoring student work, not for improving IQ test reliability.',
  'Norm-referencing of student work': 'Rubrics compare work with criteria, not with a norm group.',
  "Students' reading speed": 'Rubrics do not affect reading speed.',
 }),
 'A student scores at the 50th percentile. This means the student': ('A percentile rank of 50 means the student scored as well as or better than about half of the norm group. It is average and compares the student with others, not the percent of items correct.', {
  'Answered 50 percent of items correctly': 'Percentile ranks are not percent correct.',
  'Failed the test': 'The 50th percentile is average, not failing.',
  'Is in the top half of the class by grades': 'Percentiles on a test compare with a norm group, not class grades.',
 }),
 'Under UDL, offering an audio version of a text and a video explaining the same content provides multiple means of': ("UDL's representation principle calls for presenting information in more than one way, such as audio, video and text. Offering both formats gives learners multiple means of representation.", {
  'engagement': 'Engagement is about interest and motivation, the "why" of learning.',
  'action and expression': 'Action and expression is about how students show what they learned.',
  'assessment': "Assessment is not one of UDL's three principles.",
 }),
 'A special educator wants to stay current on research. The most reliable sources include': ('Peer-reviewed journals and practice guides, such as those from the What Works Clearinghouse, have been checked by experts, so they are the most reliable sources of research.', {
  'anonymous blogs': 'Anonymous blogs have no review process and may not be accurate.',
  'social media posts': 'Social media posts are not reviewed for research quality.',
  'product advertisements': 'Product advertisements are written to sell, so they are biased.',
 }),
 'A student with a traumatic brain injury may show': ('The effects of a traumatic brain injury vary widely and can include uneven skills, fatigue, memory and attention problems, and physical and behavioral changes.', {
  'The same profile as before the injury': "Changes after TBI are common; the student's profile often differs from before the injury.",
  'Only physical changes': 'TBI often brings cognitive and behavioral changes, not only physical ones.',
  'Decline only after age 18': 'Effects usually appear after the injury, not only after age 18.',
 }),
 'Which classroom rule is stated most effectively?': ('Effective classroom rules are few, positively stated and observable, telling students what to do. "Keep hands and feet to yourself" names the expected behavior.', {
  "Don't hit other students": '"Don\'t hit other students" is stated negatively; it says what not to do.',
  'No fighting allowed': '"No fighting allowed" is stated negatively.',
  'Stop being rough': '"Stop being rough" is negative and vague.',
 }),
 'A teacher uses a token board: the student earns a sticker for each completed task and trades five for a break. This is': ('In a token economy, students earn tokens (here, stickers) for target behaviors and exchange them for backup reinforcers, such as a break.', {
  'extinction': 'Extinction withholds reinforcement; here reinforcement is given.',
  'overcorrection': 'Overcorrection is a punishment procedure that requires repeated correct practice or restoring the environment.',
  'negative punishment': 'Negative punishment removes something; here nothing is taken away.',
 }),
 'A reading specialist has started a new phonics intervention with a second grader and wants to know each week whether it is working. Which assessment fits best?': ('Curriculum-based measurement (CBM) probes are brief, can be repeated weekly and are sensitive to small changes in growth, so they show whether a new intervention is working.', {
  'An annual state test': 'Annual state tests are given once a year, too rarely to monitor weekly progress.',
  'An IQ test': 'IQ tests are not sensitive to weekly change and do not measure phonics growth.',
  'A personality inventory': 'Personality inventories do not measure reading.',
 }),
 'A co-teaching pair splits the class into two equal groups and teaches the same lesson to each. This model is': ('In parallel teaching, the class is split into two groups and each teacher teaches the same lesson to one group at the same time. It lowers the student-teacher ratio.', {
  'station teaching': 'In station teaching, groups rotate among stations.',
  'one teach, one observe': 'In one teach, one observe, one teacher leads and the other collects data.',
  'alternative teaching': 'In alternative teaching, one teacher works with a small group for a specific purpose.',
 }),
 'Which is an example of a related service under IDEA?': ('Speech-language therapy is a related service under IDEA. Related services help a child benefit from special education.', {
  'A field trip': 'Field trips are not related services.',
  'A new textbook for all students': 'New textbooks for all students are general materials, not related services.',
  'A sports team': 'Sports teams are extracurricular activities, not related services.',
 }),
 'A teacher counts the number of times a student leaves his seat during a 30-minute work period each day. This is': ('Frequency (event) recording counts how many times a behavior happens in a set period, such as times leaving the seat in 30 minutes.', {
  'Duration recording of length': 'Duration recording measures how long a behavior lasts.',
  'Latency recording of starts': 'Latency recording measures time between a cue and a response.',
  'Whole-interval recording': 'Whole-interval recording marks whether the behavior lasts through each entire interval.',
 }),
 'A general and special educator co-teach. They disagree on grading. The best approach is to': ('Co-teachers share responsibility for all students, so they should agree on grading criteria during planning, based on the IEP and course standards. Shared planning resolves such issues professionally.', {
  'let each grade differently without discussion': 'Grading differently without discussion leads to inconsistency and confusion.',
  'ask students to decide': 'Students do not decide grading criteria; teachers do.',
  'avoid grading': 'Grading is required; avoiding it is not an option.',
 }),
 'A special educator is unsure how to implement a new evidence-based practice. The most effective professional development would be': ('Professional development that combines training with ongoing classroom coaching and feedback is most effective for putting a new practice into place.', {
  'watching a video once': 'Watching a video once rarely changes practice without follow-up.',
  'a single lecture': 'A single lecture rarely leads to lasting change in teaching.',
  'reading a summary alone': 'Reading a summary alone gives no practice or feedback.',
 }),
 "Which is required for a parent to receive before the district changes a student's placement?": ("IDEA requires prior written notice before the district changes a student's identification, evaluation, placement or provision of FAPE. It must explain the action and the reasons.", {
  'A phone call only': 'A phone call does not meet the requirement; notice must be in writing.',
  'A report card': 'A report card does not explain a proposed change in placement.',
  'Nothing': 'Written notice is required before a change in placement.',
 }),
 "A parent disagrees with the school's evaluation. Under IDEA, the parent may": ("When a parent disagrees with the district's evaluation, IDEA lets the parent request an independent educational evaluation (IEE) at public expense. The district must pay or file for due process to show its evaluation was appropriate.", {
  'change the IEP alone': 'The IEP team, not the parent alone, changes the IEP.',
  'demand a new teacher': 'The IDEA remedy is an IEE, not a new teacher.',
  'skip the IEP meeting forever': 'Skipping IEP meetings does not resolve the disagreement and is not a remedy.',
 }),
 'A student with a reading disability is in a general education science class. Which is an accommodation?': ('Providing the textbook in audio format changes how content is presented, not what the student learns, so it is an accommodation.', {
  'Assigning a lower-grade science curriculum': 'A lower-grade curriculum changes what is learned, so it is a modification.',
  'Reducing the number of concepts taught': 'Teaching fewer concepts changes the content, so it is a modification.',
  'Grading on a different standard': 'Grading on a different standard changes the expectation, so it is a modification.',
 }),
 'Which behavior is most typical of a student with ADHD, predominantly inattentive presentation?': ('The inattentive presentation of ADHD shows as distractibility, disorganization, losing things and drifting off, rather than hyperactivity.', {
  'Constant running': 'Constant running is a hyperactive symptom.',
  'Aggression toward peers': 'Aggression toward peers is not a typical ADHD symptom.',
  'Speaking in echoes': 'Speaking in echoes is echolalia, associated with autism.',
 }),
 'A teenager with a disability wants more say in decisions about his future. The skill being developed is': ('Self-determination includes making choices, setting goals, solving problems and self-advocating. Wanting more say in his future is exactly that skill.', {
  'learned helplessness': 'Learned helplessness is giving up after repeated failure.',
  'dependency': 'Dependency is relying on others, the opposite of self-determination.',
  'rote memorization': "Rote memorization is unrelated to decision-making about one's future.",
 }),
 'A special educator supervises a paraprofessional. Which task is appropriate for the paraprofessional?': ('Paraprofessionals support instruction under teacher direction, such as carrying out a teacher-designed plan and recording data.', {
  'Conducting the IEP meeting without the teacher': "Conducting the IEP meeting is not a paraprofessional's role.",
  'Writing IEP goals alone': 'IEP goals are written by the team, not by a paraprofessional.',
  'Making eligibility decisions': 'Eligibility is decided by the team, not a paraprofessional.',
 }),
 'A standard score of 130 on a test with mean 100 and SD 15 is': ('To find how far a score is from the mean, subtract the mean and divide by the SD: (130 - 100) / 15 = 2. A score of 130 is two standard deviations above the mean, about the 98th percentile.', {
  'below average': 'A score of 130 is well above average, not below it.',
  'one standard deviation above the mean': 'One standard deviation above the mean is 115.',
  'at the mean': 'The mean is 100.',
 }),
 "To teach students with learning disabilities to solve word problems, the teacher shows them how to identify the problem type (such as 'change' or 'compare') and use a diagram. This is": ('Schema-based instruction teaches students to identify the problem type, such as change or compare, and represent it with a diagram before solving. It is effective for students with learning disabilities.', {
  'Guided discovery learning': 'Guided discovery asks students to find methods themselves; schema instruction explicitly teaches problem types.',
  'Rote drill of facts': 'Rote drill of facts builds fluency, not problem-type recognition.',
  'Peer tutoring': 'Peer tutoring is a grouping arrangement, not a specific approach to word problems.',
 }),
 'A teacher plans a unit and first decides what students should understand and how they will show it. This is': ('Backward design starts with desired results (what students should understand), then determines acceptable evidence (how they will show it), then plans learning activities.', {
  'shaping': 'Shaping reinforces successive approximations of a behavior.',
  'task analysis': 'Task analysis breaks a skill into steps.',
  'discrete trial': 'Discrete trial training is a one-to-one teaching method with repeated trials.',
 }),
 'A student repeats phrases from movies in place of conversation. This is called': ('Delayed echolalia is repeating phrases heard earlier, such as movie lines, often to communicate or self-regulate. It is common in autism.', {
  'apraxia': 'Apraxia of speech is a motor planning disorder affecting how speech sounds are produced.',
  'stuttering': 'Stuttering is disfluent speech with repetitions, prolongations or blocks.',
  'selective mutism': 'Selective mutism is not speaking in certain settings because of anxiety.',
 }),
 'A student who uses a wheelchair cannot reach the science lab sink. The most appropriate response is to': ('An accessible lab workspace, such as an adjustable table or accessible sink, lets the student take part in labs like everyone else. Section 504 and the ADA require equal access.', {
  'He is excused from labs': 'Excusing him from labs excludes him from learning.',
  'A peer does the lab for him': 'Having a peer do the lab for him keeps him from participating.',
  'He watches only': 'Watching only excludes him from hands-on learning.',
 }),
 'A student with autism needs to learn to wash hands. The teacher breaks the skill into steps and teaches each in order. This is': ('Task analysis breaks a skill such as hand washing into small, ordered steps, and chaining teaches those steps in sequence until the student can do the whole routine.', {
  'extinction': 'Extinction withholds reinforcement for a behavior; it does not teach a skill.',
  'fading': 'Fading gradually removes prompts; it is used with chaining but is not the method described.',
  'differential reinforcement of low rates': 'DRL reduces how often a behavior happens; it does not teach a new skill.',
 }),
 "A general education teacher refuses to provide an accommodation listed in a student's IEP. The special educator should first": ('IEP accommodations are required. The special educator should first meet with the teacher to explain the requirement and plan how to provide it, then bring in administration if the teacher still refuses.', {
  'ignore it': 'Ignoring it denies the student required supports.',
  'tell the parents to sue': 'Telling parents to sue skips the steps the school should take first.',
  'remove the accommodation': 'Only the IEP team can remove an accommodation.',
 }),
 'A teacher uses a curriculum-based measure in September, January and May for all students. This is used mainly for': ('Giving a CBM to all students three times a year (fall, winter and spring) is universal screening and benchmarking. It identifies students at risk and tracks growth across the year.', {
  'Eligibility decisions alone': 'Benchmark data may inform eligibility, but they are not used alone for that decision.',
  'Report card grading': 'Benchmarks are not used for report card grades.',
  'IQ estimation': 'CBM does not estimate IQ.',
 }),
 "A teacher gives specific praise: 'You used a capital letter and a period in every sentence.' This feedback is effective because it is": ('Effective feedback is specific and tied to the target behavior, such as naming the capital letters and periods. It tells the student exactly what was done well.', {
  'general': 'The praise is specific, not general.',
  'delayed': 'The feedback is immediate, not delayed.',
  "about the student's personality": 'The praise names the skill, not a personality trait.',
 }),
 'A ninth grader with an anxiety disorder freezes and cries during every timed test, though she knows the material. A school-based support is': ('Test anxiety is addressed with coping skills, such as breathing or self-talk, plus setting accommodations like a quieter room or reduced time pressure. These help the student show what she knows.', {
  'Removal from all tests': 'Removing her from all tests increases avoidance and does not build coping.',
  'More homework to build confidence': 'More homework does not address anxiety and adds stress.',
  "Public reminders of the test's stakes": 'Public reminders of the stakes raise anxiety.',
 }),
 'A third grader who arrived from Honduras last year scores very low on an English vocabulary test. His low score is most likely to reflect': ('A student who has been learning English for about a year will usually score low on an English vocabulary test because of English proficiency, not ability. Language proficiency confounds results on language-loaded tests.', {
  'An intellectual disability': 'Low English vocabulary in a recent arrival is far more likely to reflect language learning than an intellectual disability.',
  'A hearing impairment': 'Nothing in the situation suggests a hearing problem.',
  'A behavior disorder': 'Nothing in the situation suggests a behavior disorder.',
 }),
 'A special educator notices a pattern of students of color being referred for behavior more often than peers. An appropriate professional response is to': ('When referrals show a pattern by race, the ethical response is to raise the concern with the team and review data and practices for possible bias. Examining disproportionality is part of professional responsibility.', {
  'refer more students': 'Referring more students would worsen the pattern without understanding its cause.',
  'ignore it': 'Ignoring the pattern lets possible bias continue.',
  'discuss it only with friends': 'The concern should be raised with the team, where it can be addressed, not only discussed with friends.',
 }),
 'A student with a disability is suspended for more than 10 school days in a year for behaviors that form a pattern. The school must': ('Removals of more than 10 school days that form a pattern are a disciplinary change of placement. That triggers a manifestation determination review within 10 school days of the decision.', {
  'expel the student': 'Expulsion cannot happen before the manifestation determination, and cannot happen at all if the behavior is a manifestation.',
  'stop all services': 'Services must continue during removals beyond 10 days, even in an alternative setting.',
  'do nothing': 'IDEA requires a manifestation determination; doing nothing violates the law.',
 }),
 'A student with a physical disability needs help with fine motor tasks such as writing. Which related service provider usually supports this?': ("Occupational therapists address fine motor skills, such as handwriting, and daily living skills that affect a student's access to school.", {
  'A school psychologist': 'School psychologists handle evaluation, behavior and mental health, not fine motor skills.',
  'A speech-language pathologist': 'Speech-language pathologists handle communication, not fine motor skills.',
  'An audiologist': 'Audiologists handle hearing, not fine motor skills.',
 }),
 "A teacher wants to reduce a student's off-task behavior during long lessons. Which change to the environment is most likely to help?": ('Off-task behavior during long lessons drops when teachers break work into shorter tasks and add movement and active responding. Good pacing keeps students engaged.', {
  'Longer lectures with notes': 'Longer lectures add to the problem by keeping students passive.',
  'Fewer breaks in the day': 'Fewer breaks make sustained attention harder.',
  'More seat work in silence': 'More silent seat work keeps students passive for longer.',
 }),
 'Which practice reduces bias when assessing culturally and linguistically diverse students?': ("Bias is reduced by using multiple measures and testing in the student's native language or mode of communication when feasible. IDEA requires nondiscriminatory evaluation.", {
  'Using English-only tests for everyone': 'English-only tests for everyone add language bias for students learning English.',
  "Relying on one teacher's view": "One teacher's view is a single source that may reflect bias.",
  'Skipping input from the family': 'Family input gives cultural and developmental context that helps reduce bias.',
 }),
 'Which describes video self-modeling?': ('In video self-modeling, the student watches edited video of themselves successfully performing a skill. Seeing their own success builds confidence and learning.', {
  'Watching a stranger in a movie': 'Watching a stranger is video modeling, not self-modeling.',
  'Recording lessons for absent students': 'Recording lessons for absent students is a way to share content.',
  'Recording peers misbehaving': 'Recording peers misbehaving is not modeling a target skill.',
 }),
 'A teacher wants students to learn new vocabulary in science. Which practice has strong support?': ('Explicit vocabulary instruction, with student-friendly definitions, examples and repeated use in discussion and writing, has strong research support.', {
  'Lists with no discussion': 'Lists with no discussion give little understanding or practice.',
  'Testing words without teaching them': 'Testing words without teaching them is assessment, not instruction.',
  'Copying dictionary definitions': 'Copying dictionary definitions is weak; the wording is often hard to understand.',
 }),
 'Which accommodation fits a student with ADHD during independent work?': ('Breaking independent work into smaller chunks with regular check-ins helps students with ADHD sustain attention and finish tasks.', {
  'Removing breaks': 'Breaks help students with ADHD reset; removing them makes focus harder.',
  'Assigning longer worksheets': 'Longer worksheets increase the demand on attention.',
  'Seating near the door and window': 'Doors and windows are distracting; seating near the teacher is usually better.',
 }),
 'A student with dyslexia is likely to benefit most from': ('Students with dyslexia benefit most from structured literacy: explicit, systematic phonics and instruction in how language works. It is the evidence-based approach for dyslexia.', {
  'Guessing words from the pictures': 'Guessing from pictures does not teach decoding and is a weak strategy.',
  'Reading easy books silently': 'Silent reading of easy books gives practice but not the explicit instruction needed.',
  'Memorizing whole words': 'Memorizing whole words ignores the letter-sound patterns that help students read new words.',
 }),
 'A student scores 78 on a test with mean 100 and standard deviation 15. The score is about': ('Subtract the mean and divide by the SD: (78 - 100) / 15 is about -1.47, so the score is about 1.5 standard deviations below the mean, roughly the 7th percentile.', {
  '1 standard deviation above the mean': 'One SD above the mean would be 115.',
  'at the mean': 'The mean is 100.',
  '3 standard deviations below the mean': 'Three SDs below the mean would be 55.',
 }),
 'A student is unusually withdrawn, rarely speaks and seems sad most days for weeks. These are examples of': ('Withdrawal, rarely speaking and sadness for weeks are internalizing behaviors, which are directed inward. They are often overlooked because they do not disrupt class.', {
  'stereotypy': 'Stereotypy is repetitive movement or speech, such as rocking.',
  'externalizing behaviors': 'Externalizing behaviors are directed outward, such as aggression.',
  'echolalia': 'Echolalia is repeating speech, not withdrawal.',
 }),
 'A student takes the same reading test twice, two weeks apart, and gets almost the same score both times. This test has good': ('When students get nearly the same score on the same test given twice, a short time apart, the test has good test-retest reliability (stability over time).', {
  'Face validity to test takers': 'Face validity is whether a test looks like it measures what it claims.',
  'Construct bias in the items': 'Construct bias concerns whether items unfairly favor some groups.',
  'Content validity of items': 'Content validity is about whether items represent the domain, not stability.',
 }),
 'A student from a refugee family has had interrupted schooling and is learning English. Before considering a disability, the team must consider': ('IDEA says a child cannot be found eligible if the determining factor is lack of appropriate instruction in reading or math, or limited English proficiency. For a refugee student with interrupted schooling, the team must consider both first.', {
  'Her IQ score compared with other children who are her age': 'An IQ score alone does not rule out the effects of interrupted schooling or limited English.',
  'Teacher behavior ratings collected over the past two weeks': 'Behavior ratings are not the required exclusion factors.',
  "The parents' view of whether she needs extra help in school": 'Parent input matters, but it is not the exclusion rule.',
 }),
 'A 4-year-old speaks only in single words, while peers use sentences. The teacher should': ('Most 4-year-olds speak in full sentences. A child who uses only single words is well below age expectations and should be referred for a speech-language evaluation.', {
  'Wait until second grade': 'Waiting until second grade loses years of early help.',
  'Assume the child is just shy': 'Shyness does not explain using only single words; assuming it could miss a delay.',
  'Assign more worksheets': 'Worksheets do not address a possible language delay.',
 }),
 "A teacher wants quick information to plan tomorrow's lesson. At the end of class, students answer one question on a slip of paper. Which is an example of a formative assessment?": ('An exit ticket is a quick formative check at the end of class. The answers tell the teacher what to reteach or move on from the next day.', {
  'An end-of-year state test': 'End-of-year state tests are summative.',
  'A college entrance exam': 'College entrance exams are summative measures for admission.',
  'A final course grade': 'A final course grade sums up learning, so it is summative.',
 }),
 "A team plans for a 16-year-old's life after high school. Under IDEA, the IEP must include": ('IDEA requires that the IEP in effect when the student turns 16 (earlier in some states) include measurable postsecondary goals based on transition assessments and the transition services needed to reach them.', {
  'only academic goals': 'Academic goals alone are not enough; postsecondary goals are required.',
  'college applications': 'College applications are not an IEP requirement.',
  'a job offer': 'A job offer is not an IEP requirement.',
 }),
 'Which is the purpose of a Parent Training and Information Center?': ("Parent Training and Information Centers, funded under IDEA, help families understand their rights and take part in their child's education.", {
  'To discipline students': 'PTIs do not discipline students.',
  'To evaluate students': 'Schools evaluate students, not PTIs.',
  'To provide special education instead of schools': 'Schools provide special education; PTIs support families.',
 }),
 'A teacher reminds a student of expectations right before a transition known to trigger problems. This is': ('Precorrection is reminding students of expected behavior right before a situation where problems are likely, such as a known difficult transition. It is a proactive strategy.', {
  'satiation': 'Satiation is when a reinforcer loses value from overexposure.',
  'response cost': 'Response cost takes away something after behavior; nothing is taken here.',
  'time-out': 'Time-out removes access to reinforcement; nothing is removed here.',
 }),
 'A teacher wants to build trust with a family who distrusts the school. The best first step is to': ("Trust grows when educators listen to a family's concerns and share positive information about the child. Strengths-based, two-way communication builds partnership.", {
  "send a list of the child's problems": "A list of the child's problems deepens distrust.",
  'communicate only through formal letters': 'Formal letters alone feel distant; personal contact builds trust.',
  'avoid contact': 'Avoiding contact makes distrust worse.',
 }),
 'A student with a hearing impairment uses hearing aids. Which classroom adjustment helps most?': ("Students with hearing aids benefit from seating near the speaker, reduced background noise and clear visual access to the speaker's face and visuals.", {
  'Seat her at the back': 'Seating at the back makes it harder to hear and see the speaker.',
  'Remove all visual supports': 'Visual supports help students with hearing loss follow the lesson.',
  'Speak louder and faster': 'Speaking louder and faster distorts speech; natural, clear speech is easier to follow.',
 }),
 "A student's scores across subtests are 85, 88, 90 and 110. Which interpretation is most appropriate?": ('When scores vary, the team should notice patterns, such as one strength of 110, and use confidence intervals. Patterns give a better picture than one number.', {
  'Assume the 110 is a testing error': 'There is no reason to treat the 110 as an error; it may be a real strength.',
  'Use only the lowest score for planning': 'Using only the lowest score ignores strengths that can support learning.',
  'Average all scores and ignore patterns': 'Averaging hides the strength and the pattern.',
 }),
 "A student's FBA shows he disrupts to escape hard writing tasks. Which intervention matches the function?": ('When behavior serves to escape hard writing tasks, a function-based plan teaches an acceptable way to get a break (such as a break card) and adjusts the task so it is more manageable.', {
  'Send him out of class when he disrupts': 'Sending him out gives him the escape he wants, which reinforces the behavior.',
  'Give extra writing as punishment': 'Extra writing as punishment ignores the function and may increase escape attempts.',
  'Ignore the task difficulty': 'Ignoring task difficulty leaves the cause of the behavior in place.',
 }),
 'Which grouping supports intensive intervention for students who need it most?': ('Intensive intervention uses small groups of about 2 to 4 students with similar needs, formed and adjusted using data. Small size allows targeted instruction and more practice.', {
  'Whole-class instruction only': 'Whole-class instruction is not intensive enough for students who need the most help.',
  'Random groups of ten': 'Random groups of ten are too large and not targeted.',
  'Independent work only': 'Independent work alone gives no direct instruction.',
 }),
 "A student's IEP allows a separate testing room. On a standardized test, this is": ('A separate testing room changes where the test is taken, so it is a setting accommodation. The content and scoring stay the same.', {
  'a response accommodation': 'Response accommodations change how the student answers.',
  'a modification': 'A modification changes what is tested; the content here stays the same.',
  'an invalid change': 'A separate room is a valid, common accommodation when listed in the IEP.',
 }),
 'A student who is deaf communicates in ASL. In a general education class, the school should provide': ('A deaf student who uses ASL needs a qualified interpreter and visual supports to access instruction and discussion in a general education class.', {
  'Lip-reading and nothing else': 'Lip-reading catches only part of spoken English and is not enough on its own.',
  'Written notes and nothing else': 'Written notes alone cannot keep up with live discussion.',
  'A peer to translate': 'A peer is not a qualified interpreter and should not carry that role.',
 }),
 'A child born prematurely with low birth weight is at higher risk for': ('Premature and low birth weight babies face higher risk of developmental delays and learning difficulties, though many develop typically.', {
  'An intellectual disability, in every case': 'Risk is higher, but not certain; many children born early have no intellectual disability.',
  'No differences once the child reaches school age': 'Risks can continue into school age, so monitoring is wise.',
  'Physical illness, but not learning problems': 'Learning risks are well documented, not only physical illness.',
 }),
 'When scoring an IEP goal on following directions, two staff record different results for the same session. The team should': ('When two staff record different results for the same session, the behavior definition or scoring rules are unclear. The team should clarify the definition and recheck agreement to improve data quality.', {
  'Average the two scores': 'Averaging the scores hides the disagreement instead of fixing it.',
  'Use the higher score': 'Using the higher score introduces bias.',
  'Stop measuring': 'Data are needed to monitor the goal, so measuring should continue once fixed.',
 }),
 "A test that compares a student's performance to a fixed standard, such as mastering 80% of objectives, is": ("Criterion-referenced tests compare a student's performance with a fixed standard, such as mastering 80 percent of objectives, not with peers.", {
  'a screening test only': 'A screener is a brief risk check; this test measures mastery of objectives.',
  'norm-referenced': 'Norm-referenced tests compare students with peers.',
  'projective': 'Projective tests are personality measures, such as inkblots.',
 }),
 'Which statement about the CEC ethical principles is accurate?': ("The CEC's ethical principles commit special educators to high expectations, evidence-based practice, collaboration, confidentiality and advocacy for students and families.", {
  'They allow sharing confidential information freely': 'The principles require protecting confidential information.',
  'They apply only to administrators': 'They apply to all special educators, not only administrators.',
  'They forbid working with families': 'They value partnerships with families.',
 }),
 'Which source of information is required in an initial IDEA evaluation?': ('IDEA requires an initial evaluation to use a variety of tools and strategies, including information from parents. No single measure may decide eligibility.', {
  'One IQ test given by a psychologist': 'One IQ test is too narrow and would violate the single-measure rule.',
  "A teacher's opinion and nothing else": "A teacher's opinion alone is too narrow.",
  'A medical diagnosis and nothing else': 'A medical diagnosis alone is too narrow and is not required.',
 }),
 'A student calls out answers. The teacher praises him only when he raises his hand. This is': ('Differential reinforcement rewards an appropriate behavior, such as raising a hand, while withholding reinforcement for the problem behavior. Reinforcing a replacement behavior is DRA.', {
  'Extinction alone': 'Extinction alone withholds reinforcement but does not reinforce a replacement.',
  'Response cost with points': 'Response cost removes points after behavior; nothing is removed here.',
  'Positive punishment': 'Positive punishment adds an unpleasant consequence; here praise is added for the right behavior.',
 }),
 'A student with a significant cognitive disability is assessed by collecting work samples and observations of functional skills. This approach is': ('Alternate or authentic assessment uses work samples and observations of functional skills in real settings. It measures progress on functional goals and alternate standards for students with significant cognitive disabilities.', {
  'Norm-referenced group testing': 'Norm-referenced group tests compare students with peers and do not suit this purpose.',
  'Group achievement testing': 'Group achievement tests are standardized and not designed for these students.',
  'Speeded, timed testing': 'Speeded, timed tests do not measure functional skills.',
 }),
 "A teacher uses 'most-to-least' prompting to teach a new skill. She begins with": ('Most-to-least prompting begins with the most support, such as full physical guidance, then fades to less intrusive prompts as the student gains the skill.', {
  'No prompt at the start': 'Starting with no prompt is the first step in least-to-most prompting.',
  'A verbal hint only': 'A verbal hint is a less intrusive prompt, not where most-to-least begins.',
  'A gesture only': 'A gesture is a less intrusive prompt, not the starting point.',
 }),
 "At an IEP meeting, the family's first language is Spanish. The school must": ('IDEA requires the district to take steps to make sure parents understand the IEP meeting, including arranging an interpreter for parents whose native language is not English.', {
  'conduct the meeting in English only': 'An English-only meeting would keep the parents from understanding and taking part.',
  'ask the student to interpret': 'A child should not interpret; a qualified interpreter is needed.',
  'cancel the meeting': 'Canceling the meeting delays services; the district must provide access instead.',
 }),
 'A test claims to measure reading comprehension but mostly measures background knowledge of sports. This is a problem with': ('Validity is whether a test measures what it claims. A reading comprehension test that mostly measures sports knowledge has weak validity.', {
  'reliability': 'Reliability is consistency; the problem is what the test measures.',
  'standardization': 'Standardization is about uniform procedures; the problem is the content measured.',
  'scoring speed': 'Scoring speed is unrelated to what the test measures.',
 }),
 'Which statement about students with emotional and behavioral disorders is most accurate?': ('Students with emotional and behavioral disorders have some of the highest dropout rates and poorest long-term outcomes. They need both academic and behavioral support.', {
  'They rarely need academic support': 'Many students with EBD have academic needs too.',
  'Their behavior is always intentional': 'Behavior is not always intentional; it often reflects skill deficits or emotional needs.',
  'They should be removed from school': 'Removing students from school worsens outcomes; support is the answer.',
 }),
 "A student is given the choice to show learning through a poster, a speech or an essay. This reflects UDL's principle of multiple means of": ("Offering a poster, speech or essay gives students different ways to show learning. That is UDL's principle of multiple means of action and expression.", {
  'Representation of content': 'Representation concerns how content is presented to students.',
  'Engagement and interest': 'Engagement concerns motivation and interest, the "why" of learning.',
  'Assessment only': 'Assessment is not one of the three UDL principles.',
 }),
 "A student's progress monitoring data show four points above the goal line. The teacher should": ('Several data points above the goal line show the student is exceeding expectations. The teacher should consider raising the goal.', {
  'stop instruction': 'Instruction should continue; it is working.',
  'lower the goal': 'Lowering the goal would reduce expectations for a student who is exceeding them.',
  'change the intervention to an easier one': 'The current intervention is working, so there is no reason to switch to an easier one.',
 }),
 'A teacher introduces a new math skill by modeling, then solving problems together with students, then having students practice alone. This sequence is': ('Explicit instruction follows "I do, we do, you do": the teacher models, then guides practice with students, then students practice alone.', {
  'Discovery learning': 'Discovery learning asks students to find methods on their own, which is not explicit instruction.',
  'A token economy': 'A token economy is a behavior system, not an instructional sequence.',
  'Discrete trial training': 'Discrete trial training is a one-to-one method with repeated trials, not this classroom sequence.',
 }),
 'A student understands concepts well but struggles to plan long assignments, start tasks and keep track of materials. These difficulties involve': ('Executive functions are the mental skills that manage tasks: planning, starting (initiation), organizing materials, working memory and self-monitoring. A student who understands concepts but cannot plan or start work has executive function difficulties.', {
  'receptive vocabulary': 'He understands concepts, so receptive vocabulary is not the problem.',
  'gross motor skills': 'Gross motor skills involve large movements; the problems here are planning and organization.',
  'phonics': 'Phonics is a reading skill; these difficulties involve managing tasks.',
 }),
 "A kindergartner cannot tell whether 'cat' and 'hat' rhyme or blend /m/ /a/ /p/ into 'map.' This suggests a weakness in": ('Hearing whether words rhyme and blending sounds into a word are phonological awareness skills, the ability to hear and work with the sounds of spoken language.', {
  'pragmatic language': 'Pragmatic language is the social use of language, such as taking turns in conversation.',
  'vocabulary': 'These tasks are about sounds, not word meanings.',
  'fine motor skills': 'No motor skill is involved in rhyming or blending.',
 }),
 "A parent asks to see her child's education records. Under FERPA, the school must": ('FERPA requires schools to let parents inspect and review education records within 45 days of a request. IDEA requires quicker access before IEP meetings and hearings.', {
  'charge a fee to look at them': 'Schools cannot charge to look at records, though they may charge for copies unless that blocks access.',
  'refuse until the child is 18': 'Parents have access now; rights transfer to the student only at 18 or college.',
  'require a lawyer': 'No lawyer is needed to see records.',
 }),
 "A paraprofessional asks to share a student's diagnosis with a parent volunteer. The special educator should": ('FERPA and IDEA limit sharing of personally identifiable information to people with a legitimate educational interest. A parent volunteer has none, so the diagnosis cannot be shared.', {
  'post it on the class website': 'Posting a diagnosis online would be a serious privacy breach.',
  'allow it if the volunteer is trusted': 'Being trusted does not give a volunteer a legitimate educational interest.',
  'ask the student': 'Confidentiality rules apply whatever the student says; for minors, parents control consent.',
 }),
 "A student's working memory is weak. During multistep math, the teacher should": ('Written steps, worked examples and checklists act as external memory, so the student does not have to hold every step in mind during multistep math.', {
  'Give all of the directions out loud at once': 'Giving all directions aloud at once overloads weak working memory.',
  'Remove math practice until memory improves': 'Removing practice denies the student needed learning; supports make practice possible.',
  'Ask for mental math without writing it down': 'Mental math without writing adds to memory load.',
 }),
 'A student with an emotional disturbance is escalating, raising his voice. The best first response is to': ('With an escalating student, adults should stay calm, lower their voice, give physical space and offer a simple choice. These nonconfrontational steps help de-escalate.', {
  'Argue back to set limits': 'Arguing back turns the moment into a power struggle and escalates behavior.',
  'Touch him to calm him': 'Touching an escalating student can feel threatening and may trigger aggression.',
  'Give a public consequence': 'A public consequence in the moment embarrasses the student and escalates behavior.',
 }),
 'A student with autism becomes very upset when the daily schedule changes without warning. The best proactive support is': ('A visual schedule shows what will happen and lets staff prepare the student for changes. Predictability and preparation reduce distress from transitions for autistic students.', {
  'Removing all routines': 'Removing routines makes the day less predictable and increases distress.',
  'Punishing the reaction': 'Punishing the reaction ignores the cause, which is anxiety about unexpected change.',
  'Ignoring the behavior': 'Ignoring the behavior gives no support for the real need.',
 }),
 'A child with Down syndrome is likely to have relative strengths in': ('Children with Down syndrome often show relative strengths in visual learning and social engagement. Teachers can use visuals and social interaction to support learning.', {
  'auditory working memory': 'Auditory working memory is often a relative weakness in Down syndrome.',
  'rapid expressive speech': 'Expressive speech is often harder than understanding for children with Down syndrome.',
  'abstract reasoning without support': 'Abstract reasoning usually needs concrete supports, so it is not a typical strength.',
 }),
 'Which describes typical language development at age 3?': ('By age 3, most children use short sentences of three or more words that familiar adults can understand most of the time.', {
  'Speaking only in single words': 'Speaking only in single words is below typical development for age 3.',
  'Reading simple books on their own': 'Reading books independently is far beyond typical age-3 skills.',
  'Writing full sentences': 'Writing full sentences is far beyond typical age-3 skills.',
 }),
 'Which statement about disability and culture is most accurate?': ("Cultural beliefs shape how families understand disability, its causes and services. Educators should learn each family's views and work with them respectfully.", {
  'All families view disability alike': 'Families from different cultures, and within cultures, view disability in many ways.',
  'Culture has no effect on services': 'Culture affects how families seek and use services.',
  'Avoid discussing disability with families': 'Respectful conversation about disability is needed to plan together.',
 }),
 "A special education teacher learns that a student's IEP services were not delivered for three weeks because of staffing. The teacher should": ('When IEP services are not delivered, the teacher should notify administration and document the missed services. The district may need to provide compensatory services, and families must be informed.', {
  'say nothing': 'Saying nothing leaves the student without services and the district out of compliance.',
  'change the IEP alone': 'Only the IEP team can change the IEP.',
  "tell the family it doesn't matter": 'Missed services matter and may need to be made up.',
 }),
 'The concrete-representational-abstract (CRA) sequence teaches math by moving from': ('The concrete-representational-abstract (CRA) sequence builds understanding from physical objects (concrete) to drawings (representational) to numbers and symbols (abstract).', {
  'Calculators to paper': 'CRA is not about moving from calculators to paper.',
  'Memorizing to understanding': 'CRA builds understanding first; it does not go from memorizing to understanding.',
  'Symbols to drawings to objects': 'Going from symbols to objects is the reverse of CRA.',
 }),
 'Which goal is written in measurable terms?': ('A measurable goal includes a condition (given a grade-3 passage), an observable behavior (will read), a criterion (90 words correct per minute in 3 of 4 probes) and a time frame.', {
  'Mia will improve her reading skills during this school year': '"Improve her reading skills" has no measurable behavior or criterion.',
  'Mia will try her best in reading class every single day': '"Try her best" is not observable or measurable.',
  'Mia will enjoy reading more at school and at home this year': '"Enjoy reading" is not observable or measurable.',
 }),
 'A student with an intellectual disability is learning to use a debit card. The most effective setting for practice is': ('Functional skills generalize best when practiced in the real setting where they are used. After classroom practice, using a debit card in a real store is community-based instruction.', {
  'A worksheet on coins only': 'A coin worksheet does not teach using a debit card in real life.',
  'A lecture about money': 'A lecture about money gives no hands-on practice.',
  'A video only': 'A video can support learning, but real practice is needed for generalization.',
 }),
 "A team reviews a student's work samples, observations, test scores and parent input together before making a decision. This reflects": ('Looking at work samples, observations, test scores and parent input together gives converging evidence, which leads to better decisions than any single source.', {
  'Single-measure eligibility': 'IDEA forbids basing eligibility on a single measure; this team uses many.',
  'Norm-referencing and nothing else': 'Norm-referenced scores alone would be too narrow.',
  'Planning grade retention': 'Reviewing many sources is about sound decisions, not planning retention.',
 }),
 'A student with an intellectual disability learns a skill in the classroom but cannot use it at the store. This shows a need for instruction in': ('Generalization is using a skill across new settings, people and materials. Learning a skill in class but not using it at the store shows the student needs generalization instruction.', {
  'abstract reasoning': 'The need is applying a learned skill in a new place, not abstract reasoning.',
  'acquisition only': 'The skill was already acquired in class; using it elsewhere is the gap.',
  'phonics': 'The skill is not reading, so phonics is unrelated.',
 }),
 'A teacher records how long it takes a student to begin work after directions are given. This is': ('Latency recording measures the time between a direction and when the student begins. It is useful for slow starts and noncompliance.', {
  'permanent product recording': 'Permanent product recording measures outputs, such as completed work.',
  'frequency recording': 'Frequency recording counts how many times a behavior happens.',
  'duration recording': 'Duration recording measures how long a behavior lasts.',
 }),
 'Peer-assisted learning strategies (PALS) pair students to': ('In Peer-Assisted Learning Strategies (PALS), students work in structured pairs, taking turns as coach and reader with set routines and feedback.', {
  "Do each other's homework": "PALS partners practice together; they do not do each other's homework.",
  'Replace the teacher entirely': "PALS supports, and does not replace, the teacher's instruction.",
  'Compete for grades': 'PALS is cooperative, with partners helping each other, not competing for grades.',
 }),
 'A student has made little progress after six weeks of a reading intervention. The team wants to switch programs. Before changing the intervention, the team should first check': ('Before deciding an intervention does not work, the team should check fidelity: whether it was delivered as designed, for the planned time and frequency. Poor fidelity can explain poor progress.', {
  'Whether the student grew taller': 'Physical growth has nothing to do with reading progress.',
  'The temperature of the classroom': 'Room temperature is not the first thing to check; fidelity is.',
  'Whether the parents liked it': 'Parent opinion matters, but the first check is whether the program was delivered as planned.',
 }),
 'A student with a specific learning disability in math struggles to recall basic facts but understands concepts. An appropriate accommodation is': ('A fact chart or calculator removes the barrier of fact recall without changing the concepts being measured. That is an appropriate accommodation for a student who understands concepts.', {
  'Removing math from her day': 'Removing math from her day would deny her access to the curriculum.',
  'Fact drills and nothing else': 'Fact drills alone ignore her conceptual strength and do not help her access grade-level work now.',
  'Lowering all math goals': 'Her concepts are strong, so lowering all math goals is not needed.',
 }),
 "A team wants to know when and why a student's tantrums occur. Which data collection method fits best?": ('ABC recording notes the antecedent (what happens before), the behavior and the consequence (what happens after). The patterns show when and why tantrums occur.', {
  'A standardized achievement test': 'Achievement tests measure academic skills, not behavior.',
  'A spelling inventory': 'A spelling inventory measures spelling, not behavior.',
  'A portfolio review': 'A portfolio shows academic work over time, not behavior patterns.',
 }),
 'A teacher wants every student to respond to each question during review. Which strategy fits?': ("Response cards let every student answer at once, which increases opportunities to respond and lets the teacher check everyone's understanding.", {
  'Calling on one volunteer': 'Calling on one volunteer means only one student responds.',
  'Asking for raised hands': 'Raised hands mean only a few students respond.',
  'Lecturing to the class': 'Lecturing gives students no chance to respond.',
 }),
 'A third grader reads words accurately but very slowly, and his comprehension suffers on timed tasks. Which area most needs targeted instruction?': ('Reading words accurately but very slowly points to a fluency need. Slow reading uses up attention that would otherwise support comprehension, especially on timed tasks.', {
  'Letter naming': 'He already reads words accurately, so he knows letter names.',
  'Phonemic awareness': 'Accurate word reading shows his sound skills are in place.',
  'Handwriting': 'Handwriting is a writing skill; the issue is reading rate.',
 }),
 "A teacher teaches a student to ask 'Can I have help?' instead of throwing materials when work is hard. This is": ('Functional communication training (FCT) teaches a communication response, such as asking for help, that serves the same function as the problem behavior (escaping hard work).', {
  'Time-out from reinforcement': 'Time-out removes access to reinforcement; it does not teach a communication skill.',
  'Satiation of reinforcers': 'Satiation is when a reinforcer loses value from too much exposure.',
  'Extinction of the behavior': 'Extinction withholds reinforcement for the problem behavior; it does not teach a replacement.',
 }),
 'According to Piaget, a 5-year-old who believes a tall thin glass holds more water than a short wide one is in which stage?': ("In Piaget's preoperational stage (about ages 2 to 7), children have not yet mastered conservation, so they judge amounts by appearance, such as the height of a glass.", {
  'Concrete operational': 'Conservation appears in the concrete operational stage, around age 7.',
  'Formal operational': 'The formal operational stage begins around 11 or 12.',
  'Sensorimotor': 'The sensorimotor stage covers birth to about age 2.',
 }),
 "Maslow's hierarchy suggests a student who is hungry and unsafe will": ("Maslow's hierarchy places basic physiological and safety needs before learning and achievement. A hungry, unsafe student will struggle to learn until those needs are met.", {
  'Be motivated by grades': 'Unmet basic needs come before motivation by grades.',
  'Need no extra support': 'A hungry, unsafe student needs support, such as meals and safety services.',
  'Learn just as well': 'Unmet needs make it harder to learn as well as peers.',
 }),
 'Which practice best supports students with disabilities in inclusive classrooms?': ('Inclusion works when general and special educators co-plan and provide differentiated supports, so students with disabilities can learn the general curriculum alongside peers.', {
  'Placing them without any supports': 'Placing students without supports is not real inclusion and often fails.',
  'Seating them together at the back': 'Seating students with disabilities together at the back isolates them.',
  'Pulling them out for all instruction': 'Pulling students out for all instruction is not inclusion.',
 }),
 'A student with a visual impairment reads braille. Which skill belongs to the expanded core curriculum?': ('The expanded core curriculum covers disability-specific skills, such as orientation and mobility, braille, assistive technology and independent living, that students with visual impairments need in addition to academics.', {
  'Algebra I in the math sequence': 'Algebra I is part of the core academic curriculum, not the ECC.',
  'Spanish I as a world language': 'Spanish I is a world language course, not part of the ECC.',
  'Chemistry as a lab science': 'Chemistry is a core academic course, not part of the ECC.',
 }),
 "A psychologist gives a student a norm-referenced reading test. The parent asks who her daughter is being compared with. A norm-referenced test compares a student's performance to": ("A norm-referenced test compares a student's performance with a norm group of same-age or same-grade peers and reports ranks such as percentiles.", {
  'A fixed standard of mastery': 'Comparing with a fixed standard of mastery is criterion-referenced testing.',
  "The student's own past scores": "Comparing with the student's own past scores is ipsative assessment.",
  "The teacher's expectations": 'Teacher expectations are not a norm group.',
 }),
 'A parent signs consent for an initial evaluation on March 1. The state has no timeline of its own. Under IDEA, the evaluation must be done within': ('IDEA requires the initial evaluation within 60 days of receiving parental consent unless the state sets its own timeline. With no state timeline, the federal 60-day rule applies.', {
  'One full school year': 'A full school year is far too long.',
  '10 school days of the request': 'Ten school days is far too short and not the IDEA rule.',
  'No set time under federal law': 'IDEA does set a timeline: 60 days from consent.',
 }),
 'A student with autism spectrum disorder may have difficulty with': ('Autism is defined by differences in social communication and interaction, and restricted, repetitive patterns of behavior or interests.', {
  'Physical tasks only': 'Physical tasks are not the defining area of difficulty in autism.',
  'Reading print in every case': 'Reading ability varies widely among autistic students; it is not a defining feature.',
  'Hearing sounds': 'Hearing is not affected by autism, though sensory responses to sound may differ.',
 }),
 "A teacher uses 'I do, we do, you do'. The 'we do' step is": ('In "I do, we do, you do," the "we do" step is guided practice: the teacher and students work through problems together, with prompts and feedback.', {
  'Teacher modeling alone': 'Teacher modeling alone is the "I do" step.',
  'The final unit test': 'A final unit test is assessment, not guided practice.',
  'Independent practice': 'Independent practice is the "you do" step.',
 }),
 'Procedural safeguards notice must be given to parents': ('Parents must receive the procedural safeguards notice once a year and at key events: initial referral or a request for evaluation, the first state or due process complaint in a school year, a disciplinary change of placement, and on request.', {
  'When the parents ask for a copy, and at no other time during the school year': 'Giving it only on request is not enough; it is required yearly and at key events.',
  'At the end of each grading period, along with the report card': 'It is not tied to grading periods or report cards.',
  'At every monthly progress report the school sends home': 'It is not required with monthly progress reports.',
 }),
 'A student who has a traumatic brain injury may show': ('A traumatic brain injury is an acquired injury that can affect memory, attention, behavior and learning, along with physical skills.', {
  'Physical changes only': 'TBI often affects thinking and behavior, not only physical skills.',
  'No changes at school': 'TBI often causes changes in school performance.',
  'A disability present from birth': 'TBI is acquired after birth from external force, not present from birth.',
 }),
 'A co-teaching model in which one teacher leads and the other circulates to help students is': ('In one teach, one assist, one teacher leads instruction while the other moves around the room helping individual students.', {
  'team teaching': 'In team teaching, both teachers lead instruction together.',
  'station teaching': 'In station teaching, students rotate among stations led by each teacher.',
  'parallel teaching': 'In parallel teaching, the class is split in half and each teacher teaches the same lesson.',
 }),
 'To measure how long a tantrum lasts, the teacher should use': ('Duration recording measures how long a behavior lasts, such as the length of each tantrum.', {
  'interval recording': 'Interval recording estimates whether a behavior occurs in set time periods.',
  'event recording': 'Event recording counts how many times a behavior happens.',
  'latency recording': 'Latency recording measures the time before a behavior starts.',
 }),
 'A student who is learning to read sight words practices with a flash card routine and immediate correction. This is': ('Quick drill with immediate correction, such as a flash card routine, gives many fast practice trials and fixes errors right away. It builds automatic recognition of sight words.', {
  'Cooperative learning': 'Cooperative learning is group work toward a shared goal, not a flash card drill.',
  'Project-based learning': 'Project-based learning involves extended projects, not quick drill.',
  'Discovery learning': 'Discovery learning has students find ideas themselves, not rapid practice with correction.',
 }),
 'Negative reinforcement means': ('Negative reinforcement increases a behavior by removing something unpleasant after it, such as a buzzer stopping when a seatbelt is buckled.', {
  'ignoring a behavior': 'Ignoring a behavior so it is no longer reinforced is extinction.',
  'adding something unpleasant to decrease a behavior': 'Adding something unpleasant to decrease behavior is positive punishment.',
  'punishing a behavior': 'Reinforcement always increases behavior; punishment decreases it.',
 }),
 'A sixth grader takes a sixth-grade reading test and earns a grade-equivalent score of 4.2. His parents ask what it means. The score shows that': ('A grade-equivalent of 4.2 means his raw score on this sixth-grade test matched the average score of fourth graders in the second month of school. It does not mean he should be placed in fourth grade or that he has exactly fourth-grade skills.', {
  'He should be placed in a fourth-grade class': 'Grade equivalents are not placement recommendations.',
  'He reads fourth-grade books with no errors': 'A grade equivalent does not show mastery of fourth-grade books.',
  'He learned fourth-grade content in two months': 'The score does not describe how fast he learned content; it compares his score with a grade-level average.',
 }),
 'Which strategy best helps a student with autism move between activities?': ('Visual schedules and advance warnings make transitions predictable, which helps autistic students move between activities with less distress.', {
  'Sudden changes without notice': 'Sudden changes without notice increase distress.',
  'Removing the schedule': 'Removing the schedule takes away a key support.',
  'Longer lectures': 'Longer lectures do not help with transitions.',
 }),
 'When collaborating with a speech-language pathologist, a teacher should': ('Teachers and speech-language pathologists should plan together so language goals are practiced in the classroom, not only in therapy. Classroom practice supports generalization.', {
  'avoid sharing data': 'Sharing data helps both professionals see progress and adjust instruction.',
  'leave all language goals to therapy': 'Leaving language goals only to therapy limits practice and generalization.',
  'skip therapy sessions': 'Services in the IEP must be delivered; skipping sessions denies them.',
 }),
 'A standard score of 85 on a test with a mean of 100 and a standard deviation of 15 is': ('On a scale with a mean of 100 and an SD of 15, 100 - 15 = 85, so a score of 85 is one standard deviation below the mean, about the 16th percentile.', {
  'two standard deviations below': 'Two standard deviations below the mean would be 70.',
  'average': 'A score of 85 is one SD below the mean, at the low edge of average or just below.',
  'above average': 'A score of 85 is below the mean, not above it.',
 }),
 'Which characteristic is most consistent with dyscalculia?': ('Dyscalculia is a specific learning disability in math marked by lasting trouble with number sense, fact retrieval and calculation.', {
  'Difficulty hearing speech sounds': 'Difficulty hearing speech sounds relates to hearing or phonological processing.',
  'Difficulty with balance': 'Balance problems relate to motor coordination, not dyscalculia.',
  'Difficulty forming letters': 'Difficulty forming letters is a sign of dysgraphia.',
 }),
 'Which testing accommodation is appropriate for a student with a visual impairment?': ('Large print or braille test forms change the format so a student with a visual impairment can access the test, without changing what is measured.', {
  'Reading the test answers to the student': 'Reading the answers to the student gives the answers away and invalidates the test.',
  'Removing hard items': 'Removing hard items changes what is measured, which is a modification.',
  'Allowing a peer to answer': "Having a peer answer means the test no longer measures the student's knowledge.",
 }),
 'An ABC chart records': ('An ABC chart records antecedents (what happens before), behaviors and consequences (what happens after). The data support a functional behavioral assessment.', {
  'academic, behavior and counseling data': 'ABC stands for antecedent, behavior and consequence, not academic, behavior and counseling data.',
  'attendance, behavior and class grades': 'ABC does not mean attendance, behavior and class grades.',
  'assessment, baseline and curriculum': 'ABC does not mean assessment, baseline and curriculum.',
 }),
 'A student who uses an augmentative and alternative communication device should': ("An AAC device is the student's voice, so it must be available and taught across the whole day, in every setting, for real communication.", {
  'Used only in speech therapy': 'Limiting AAC to speech therapy keeps the student from communicating the rest of the day.',
  'Used only at home': 'The device is needed at school too, not only at home.',
  'No expectation to communicate': 'Students using AAC should be expected and supported to communicate.',
 }),
 "Under IDEA's 'stay-put' provision, while a due process complaint about a change of placement is pending, the child usually": ("IDEA's stay-put (pendency) rule keeps the child in the current educational placement while a due process complaint is pending, unless the parents and school agree otherwise. Discipline cases have their own interim-setting rules.", {
  'is placed in a private school at public cost': 'A private placement at public cost requires an agreement or a ruling, not just a pending complaint.',
  'moves to the placement the school proposed': "The school's proposed change waits until the dispute is decided.",
  'stays home until a hearing officer decides': 'The child keeps attending school and receiving services during the dispute.',
 }),
 'A team watches a student with autism at school, at home and at his job site to see how well he manages each place. An ecological assessment looks at': ('An ecological assessment looks at how a student functions in each real setting he uses, such as school, home, work and community, and what each setting demands.', {
  'His IQ scores compared with national norms': 'IQ scores compared with norms describe cognitive ability, not functioning across settings.',
  'His state test scores in reading and math': 'State test scores describe academic skills, not functioning in real environments.',
  'His home life as described by his parents': "A parent's description covers only one setting; ecological assessment looks across settings.",
 }),
 'A student earns tokens for completed work and trades them for a reward. This is': ('A token economy uses tokens as secondary reinforcers that students trade for backup rewards. Earning tokens for completed work is a token economy.', {
  'time-out': 'Time-out removes access to reinforcement; nothing is removed here.',
  'response cost': 'Response cost takes tokens away; here they are earned.',
  'extinction': 'Extinction withholds reinforcement; here reinforcement is given.',
 }),
 'Mediation in special education disputes is': ('IDEA mediation is voluntary for both parties, confidential, led by an impartial mediator and paid for by the state. Agreements are written and legally binding.', {
  'required before every meeting': 'Mediation is voluntary and is not required before meetings.',
  'decided by a judge': 'A mediator helps the parties reach agreement; a judge does not decide.',
  'always public': 'Mediation discussions are confidential, not public.',
 }),
 'Phonological awareness is the ability to': ('Phonological awareness is the ability to hear and manipulate sounds in spoken words, such as rhyming, segmenting and blending. It is oral; phonics connects sounds to letters.', {
  'read quickly with expression': 'Reading quickly with expression is fluency.',
  'connect letters to sounds in print': 'Connecting letters to sounds in print is phonics.',
  'understand vocabulary': 'Understanding word meanings is vocabulary.',
 }),
 "Expressive language disorder mainly affects a student's ability to": ('Expressive language is using language to share thoughts. An expressive language disorder affects putting ideas into words and sentences. Receptive language is understanding language.', {
  'Hear sounds in the room': 'Hearing sounds is a hearing function, not expressive language.',
  'See print clearly on a page': 'Seeing print clearly is a vision function.',
  'Understand spoken directions': 'Understanding spoken directions is receptive language.',
 }),
 "A teacher wants parents to see how a student's writing has changed since fall. She collects real drafts across the year. A portfolio assessment is most useful for": ('A portfolio collects real work samples, such as drafts, over time, so it clearly shows growth and quality across the year.', {
  'Ranking students against each other': "Portfolios show one student's growth, not rankings against others.",
  'Measuring IQ': 'Portfolios do not measure IQ.',
  'Replacing all other data': 'Portfolios add to other data; they do not replace it.',
 }),
 'Task analysis is used to': ('Task analysis breaks a complex skill into small, ordered steps. It supports teaching multi-step skills, especially functional skills, and tracking which steps are mastered.', {
  'Assign report card grades': 'Task analysis is not used to assign grades.',
  'Choose a placement': 'Task analysis is not a placement tool.',
  'Test intelligence': 'Task analysis does not test intelligence.',
 }),
 'A second grader received two rounds of research-based reading intervention and still made very little progress. In identifying a learning disability, RTI data can help by showing': ("IDEA allows teams to use a student's response to research-based intervention as part of SLD identification. Very little progress after two rounds of intervention shows an inadequate response.", {
  'A high IQ score': 'An IQ score is not RTI data.',
  'Good attendance in school': 'Attendance is not RTI data, though it helps rule out lack of instruction.',
  "The student's age": 'Age is not RTI data.',
 }),
 "A teacher is writing the present levels section of a new IEP for a student she has taught for two months. Which data source best shows the student's present levels?": ('Present levels should be based on current, specific data from several sources, such as recent assessments, work samples, progress monitoring and observations.', {
  "Last year's report card only": "Last year's report card is not recent and gives little detail.",
  "A parent's opinion only": 'Parent input is important but too narrow on its own.',
  "The student's age": "Age is not data about the student's skills.",
 }),
 'Prior written notice is required when the school': ("Prior written notice is required when the school proposes or refuses to change the student's identification, evaluation, placement or services (FAPE). It explains the action and the reasons.", {
  'holds a parent conference': 'A parent conference is not an action that requires prior written notice.',
  'changes the lunch menu': 'Lunch menus are unrelated to IDEA.',
  'sends a report card': 'Report cards are not a change requiring prior written notice.',
 }),
 'Which is the least restrictive way to support a student with mild behavior needs?': ('Supports should begin in the least restrictive setting. For mild behavior needs, classroom routines, behavior-specific praise and check-in/check-out keep the student in general education.', {
  'Placement in a separate school': 'A separate school is far too restrictive for mild needs.',
  'A self-contained room all day': 'A self-contained room all day is too restrictive for mild needs.',
  'Suspension from school': 'Suspension removes the student and is not a support.',
 }),
 'A student with a writing disability may benefit most from which assistive technology?': ('Speech-to-text lets a student with a writing disability compose by speaking, removing the barrier of handwriting and spelling.', {
  'A larger desk': 'A larger desk does not address writing difficulties.',
  'A calculator': 'A calculator supports math, not writing.',
  'A hearing aid': 'A hearing aid supports hearing, not writing.',
 }),
 'A student with an emotional disturbance shows behavior that is': ('IDEA defines emotional disturbance by characteristics shown over a long period of time and to a marked degree that adversely affect educational performance.', {
  'Brief and tied to one bad day': 'Brief problems tied to one bad day do not meet the definition.',
  'Caused only by poor teaching': 'Emotional disturbance is not defined as caused by poor teaching.',
  "Typical for the student's age": "Typical behavior for the student's age does not meet the definition; it must be marked.",
 }),
 'Which activity best builds self-determination skills?': ("Self-determination grows through making choices, setting goals and self-advocating, such as helping lead one's own IEP meeting.", {
  'Making all decisions for the student': 'Making all decisions for the student is the opposite of self-determination.',
  'Excluding the student from meetings': 'Excluding the student from meetings removes chances to practice self-determination.',
  'Choosing courses without asking': "Choosing courses without asking takes away the student's voice.",
 }),
 'Which instructional practice best supports generalization of a new skill?': ('Generalization means using a skill in new settings, with new people and with new materials. Practice must vary these on purpose for the skill to transfer.', {
  'Practicing it at the same desk with the same aide': 'Practicing in one place with one person limits generalization.',
  'Teaching it once and moving on to a new skill': 'Teaching once and moving on gives too little practice for mastery or transfer.',
  'Testing it on worksheets until accuracy is high': 'Worksheet accuracy does not show the skill transfers to real situations.',
 }),
 'A school wants to use a test for deciding who gets gifted services. The psychologist asks whether the test was built for that. A test is valid for a purpose when': ('Validity is whether the use of scores is justified for a purpose. A test is valid for gifted placement only if evidence shows it fits that use.', {
  'It is short and quick': 'Being short and quick has nothing to do with validity.',
  'It is popular with teachers': 'Popularity is not evidence of validity.',
  'It gives consistent scores': 'Consistent scores show reliability; a test can be reliable but not valid for a purpose.',
 }),
 'A teacher who disagrees with an IEP decision should': ('Teachers must follow the IEP and raise disagreements professionally through the team process, such as asking for a meeting.', {
  'ignore the IEP': 'Ignoring the IEP denies the student required services.',
  'tell the parent the school is wrong in private': 'Telling a parent privately that the school is wrong undermines the team.',
  'change the services alone': 'Only the IEP team can change services.',
 }),
 'Four consecutive data points below the aim line usually signal that the teacher should': ('A common decision rule says that when several consecutive data points (often four) fall below the aim line, the teacher should change instruction, after checking fidelity.', {
  'stop monitoring': 'Monitoring should continue to see whether the change helps.',
  'keep the same plan': 'Keeping the same plan ignores data showing it is not working.',
  'raise the goal': 'Raising the goal is for data above the aim line, not below it.',
 }),
 'Which members are required on an IEP team?': ('IDEA requires the parents, a general education teacher (if the child is or may be in general classes), a special education teacher, a district representative and someone who can interpret evaluation results. One person may fill more than one role.', {
  'Any teachers who are available': 'IDEA requires specific roles, not just any available teachers.',
  'Only the special education teacher and the parents': 'More members than the special education teacher and parents are required.',
  'The principal and the student only': 'The principal and the student alone are not the required members.',
 }),
 "Piaget's concrete operational stage (about ages 7 to 11) is marked by": ("In Piaget's concrete operational stage (about ages 7 to 11), children use logic with concrete materials and understand conservation, but abstract reasoning is still developing.", {
  'Abstract reasoning about hypotheses': 'Abstract reasoning about hypotheses belongs to the formal operational stage.',
  'Learning through senses and movement only': 'Learning only through senses and movement is the sensorimotor stage.',
  'Egocentric, symbolic play': 'Egocentric thinking and symbolic play mark the preoperational stage.',
 }),
 "Under IDEA, 'developmental delay' may be used for children aged": ('IDEA lets states use developmental delay for children ages 3 through 9, or a subset of that range.', {
  'Birth through 2 only': 'Birth through 2 is served under Part C, with its own eligibility rules.',
  '10 through 21': "Ages 10 through 21 are older than IDEA's limit for developmental delay.",
  'Any age at all': 'The category has an age limit; it cannot be used at any age.',
 }),
 'A student with a learning disability takes the same grade-level science test as classmates. Which change keeps it an accommodation?': ('Reading a science test aloud, except items that measure reading, keeps it an accommodation because it changes access, not what is measured.', {
  'Removing the hardest questions': 'Removing the hardest questions changes what is measured, so it is a modification.',
  'Giving an easier test instead': 'An easier test changes the content, so it is a modification.',
  'Grading on a lower standard': 'Grading on a lower standard changes expectations, so it is a modification.',
 }),
 'The concrete-representational-abstract sequence in math teaches': ('The concrete-representational-abstract (CRA) sequence moves from objects to drawings to symbols, building understanding step by step.', {
  'Numbers and nothing else': 'Numbers alone skip the concrete and representational steps.',
  'Manipulatives and nothing else': 'Manipulatives alone are only the first stage.',
  'Abstract symbols first': 'Starting with abstract symbols is backward.',
 }),
 'A teacher suspects a first grader has a disability and the team agrees to evaluate. Before an initial special education evaluation begins, the school must': ("IDEA requires the school to get the parent's informed written consent before conducting an initial evaluation.", {
  'Notify the state education agency': 'Notifying the state is not required before an evaluation.',
  'Place the student in services': 'Services cannot be provided before the student is evaluated and found eligible.',
  'Begin providing services': 'Services begin only after evaluation, eligibility and an IEP.',
 }),
 'Which statement about cultural and linguistic differences is most accurate?': ('A language difference alone is not a disability. Evaluations must separate the normal process of learning English from a true disability.', {
  'Accents indicate a speech disorder': 'Accents are a normal part of learning a language, not a speech disorder.',
  'Every English learner has a disability': 'Learning English is not a disability.',
  'English learners should not be evaluated': 'English learners can and should be evaluated when there are concerns about a disability.',
 }),
 'Which seating choice best supports a student with a hearing impairment?': ('Seating a student with a hearing impairment near the speaker and facing her gives good sightlines for speechreading and reduces noise.', {
  'In the back of the room': 'The back of the room makes it harder to hear and see the speaker.',
  'Near the noisy air conditioner': 'Noise from an air conditioner interferes with hearing.',
  'Facing a bright window': "Facing a bright window causes glare, making the speaker's face hard to see.",
 }),
 'A student with an orthopedic impairment such as cerebral palsy may need': ('Students with orthopedic impairments such as cerebral palsy may need assistive technology, adapted seating and other access supports. Cognitive ability varies and should not be assumed to be low.', {
  'A lower reading level': 'A physical disability does not mean a lower reading level is needed.',
  'Fewer social opportunities': 'Fewer social opportunities are not a support and would harm the student.',
  'No supports at all': 'Students with orthopedic impairments often need supports for access.',
 }),
 'A teacher gives a test with a set cut score for each skill, such as 80% on fractions. A criterion-referenced test tells whether a student': ('A criterion-referenced test compares performance with set criteria, such as 80 percent on fractions, to show whether a student has mastered specific skills.', {
  'Scored higher than peers': 'Comparing with peers is the purpose of norm-referenced tests.',
  'Has a disability': 'A criterion-referenced classroom test does not identify a disability.',
  'Is gifted': 'A criterion-referenced test does not identify giftedness.',
 }),
 "If a parent disagrees with the school's evaluation, the parent may request": ("Parents who disagree with the school's evaluation may request an independent educational evaluation (IEE) at public expense. The school must pay or file for due process to show its evaluation was appropriate.", {
  'a new teacher': "IDEA's remedy for a disputed evaluation is an IEE, not a new teacher.",
  'immediate placement': 'Placement follows evaluation and an IEP; it is not the remedy for a disputed evaluation.',
  'nothing': 'Parents do have a right: they may request an IEE.',
 }),
 "A paraprofessional's role is best described as": ('Paraprofessionals support instruction under the direction and supervision of a certified teacher.', {
  'evaluating students for eligibility': 'Qualified evaluators, such as school psychologists, conduct eligibility evaluations.',
  'planning the IEP alone': 'The IEP team plans the IEP, not a paraprofessional alone.',
  'replacing the teacher': 'Paraprofessionals support teachers; they do not replace them.',
 }),
 'A district is evaluating a fourth-grade English learner from Haiti who is struggling in reading. Which practice reduces bias in this evaluation?': ('IDEA requires assessment in the language and form most likely to give accurate information. For an English learner from Haiti, testing in her native language (such as Haitian Creole) where possible reduces bias.', {
  'Test her only in English for fairness': 'English-only testing mostly measures English skills and adds bias.',
  'Use a single test score to decide': 'IDEA forbids using a single test to decide eligibility.',
  'Skip the evaluation until she is fluent': 'IDEA does not require waiting for English fluency before evaluating.',
 }),
 'Students with low-incidence disabilities, such as deaf-blindness, typically need': ('Low-incidence disabilities, such as deaf-blindness, are rare and complex. Students usually need highly individualized, intensive services from specialists.', {
  'No specialized services': 'Students with low-incidence disabilities usually need specialized services.',
  'The same supports as all students': 'The same supports as all students would not meet their intense needs.',
  'Residential school placement only': 'Residential placement is not required; services are decided individually.',
 }),
 'Which reinforcement schedule best maintains a behavior once it is learned?': ('Continuous reinforcement builds a new behavior quickly. Once learned, intermittent (variable) reinforcement maintains it and makes it more resistant to fading.', {
  'Continuous reinforcement forever': 'Continuous reinforcement is best for new skills; keeping it forever makes the behavior fade quickly when rewards stop.',
  'No reinforcement': 'With no reinforcement, the behavior may fade.',
  'Punishment only': 'Punishment decreases behavior; it does not maintain a desired one.',
 }),
 'A teacher teaches a mnemonic strategy for writing paragraphs. This is part of': ('Teaching a mnemonic for writing paragraphs (such as TREE or POW) is strategy instruction, as in Self-Regulated Strategy Development, which teaches writing strategies and self-regulation explicitly.', {
  'Rote memorization of facts': 'The mnemonic is a tool for using a writing process, not for memorizing facts.',
  'Behavior management': 'Writing strategy instruction is academic, not behavior management.',
  'Speech therapy': 'Speech therapy addresses speech and language, not paragraph-writing strategies.',
 }),
 'Which practice best builds collaboration with families from diverse cultures?': ("Respectful collaboration with diverse families means learning each family's values and priorities and removing barriers, such as providing interpreters, translated documents and flexible meeting times.", {
  'Hold meetings during the school day when staff are available': 'Meeting only during the school day limits access for working families.',
  "Assume most families share the school's goals and plan accordingly": "Assuming families share the school's goals ignores real differences in values and priorities.",
  'Communicate in English so every family gets the same information': 'English-only communication excludes families who use other languages.',
 }),
 'Under FERPA, parents have the right to': ("FERPA gives parents the right to inspect and review their child's education records and to ask for corrections of information they believe is inaccurate. Rights pass to the student at 18 or college entry.", {
  'keep records secret from the student after age 18': 'At 18, FERPA rights pass to the student, so parents cannot keep records secret from the student.',
  'change any grade': 'Parents can request that records be amended, but they cannot change grades themselves.',
  "see other students' records": "Other students' records are protected; parents can see only their own child's.",
 }),
 'A state wants to test most students with disabilities using its regular assessment. Under ESSA, how are students with the most significant cognitive disabilities handled?': ('Under ESSA, students with the most significant cognitive disabilities may take an alternate assessment aligned to alternate achievement standards. States may give it to no more than about 1 percent of all students tested in each subject.', {
  'They are excluded from all state testing': 'All students must be included in state assessments; none are excluded.',
  'They take no assessment until age 18': 'Students are assessed in the regular tested grades, not delayed until 18.',
  'They take the regular test with no accommodations': 'These students may take an alternate assessment; others may use accommodations.',
 }),
 'Which statement about medication and students with disabilities is accurate?': ('IDEA prohibits schools from requiring a student to take medication as a condition of attending school, being evaluated or receiving services.', {
  'Teachers may adjust medication doses': 'Teachers have no authority to adjust medication doses.',
  'Schools may require ADHD medication': 'IDEA prohibits schools from requiring ADHD medication.',
  'Medication can replace instruction': 'Medication may help some students, but it never replaces instruction.',
 }),
 'A student with an anxiety disorder may show which school behavior?': ('Anxiety often shows at school as physical complaints, such as stomachaches, and avoidance of feared situations, such as tests or speaking.', {
  'Constant laughter with peers': 'Constant laughter with peers is not a sign of anxiety.',
  'Advanced reading for her age': 'Advanced reading is unrelated to anxiety.',
  'Steady participation in class': 'Steady participation suggests comfort, not anxiety.',
 }),
 'Positive Behavioral Interventions and Supports (PBIS) Tier 1 includes': ('PBIS Tier 1 is universal, schoolwide support: a few clear expectations taught to all students, acknowledged and reinforced consistently.', {
  'Individual plans for a few students': 'Individual plans for a few students are Tier 3 supports.',
  'School suspension policies': 'Suspension policies are disciplinary rules, not PBIS Tier 1 supports.',
  'Special education placement': 'Special education placement is not part of PBIS tiers.',
 }),
 'Manifestation determination is required when': ('A manifestation determination is required when a disciplinary change of placement is proposed for a student with a disability. The team decides whether the behavior was caused by the disability or by a failure to implement the IEP.', {
  'a student moves schools': 'Moving schools is not a disciplinary action and does not trigger a manifestation determination.',
  'a student earns a high grade': 'Earning a high grade is unrelated to discipline.',
  'a parent requests a meeting': "A parent's request for a meeting does not trigger it; a disciplinary change of placement does.",
 }),
 'Which statement about the least restrictive environment is accurate?': ("IDEA's least restrictive environment rule says students with disabilities are educated with nondisabled peers to the maximum extent appropriate. Removal happens only when education in regular classes cannot be achieved even with supports.", {
  'Students with disabilities must be in general classes full time': 'LRE is individualized; it does not require full-time general class placement for every student.',
  'Special schools are the least restrictive choice for most students': 'Special schools are more restrictive, not the least restrictive choice.',
  'LRE applies to students with mild needs and not to others': 'LRE applies to all students with disabilities, whatever the level of need.',
 }),
 'A second grader with a specific learning disability in reading decodes slowly but understands stories read aloud well. This pattern most suggests': ('Slow, effortful decoding with strong listening comprehension is the typical dyslexia profile. The difficulty is with print, not understanding language.', {
  'An intellectual disability': 'Strong comprehension of stories read aloud makes intellectual disability unlikely.',
  'A hearing impairment': 'He understands spoken stories well, so hearing loss is not indicated.',
  'A lack of motivation': 'Nothing suggests low motivation; the pattern shows a decoding weakness.',
 }),
 "A teacher plots a student's weekly reading probe scores on a graph with a goal line. A new aide asks why. CBM data are graphed over time": ("Graphing CBM data over time shows the student's trend compared with the goal (aim) line. The team uses that comparison to decide whether to keep, change or intensify instruction.", {
  'To compare the student with the class': "CBM graphs track one student's growth against a goal, not class comparisons.",
  'To assign report card grades': 'CBM data guide instruction; they are not for report card grades.',
  'To decide on grade retention': 'CBM graphs are not used to decide grade retention.',
 }),
 'A transition plan in an IEP must begin by the time a student turns': ('IDEA requires measurable postsecondary goals and transition services in the IEP in effect when the student turns 16, or younger if the IEP team decides.', {
  '18, the age of majority': 'Age 18 is too late; the federal rule is 16.',
  '21, when services end': 'Age 21 is when services often end, far too late.',
  '10, at the first IEP': 'Starting at 10 is not the federal rule, though teams may plan early.',
 }),
 'Repeated reading is used to build': ('Repeated reading, rereading a passage several times with feedback, improves reading rate, accuracy and expression, which together are fluency.', {
  'listening skills': 'Repeated reading builds reading fluency, not listening skills.',
  'phonemic awareness': 'Phonemic awareness is oral sound work without print.',
  'handwriting': 'Handwriting is unrelated to repeated reading.',
 }),
 'Which is a common characteristic of students with emotional or behavioral disorders?': ("Difficulty building and keeping relationships with peers and teachers is part of IDEA's definition of emotional disturbance and is common in students with emotional or behavioral disorders.", {
  'Above-average social skills': 'Students with EBD usually have social skill difficulties, not above-average skills.',
  'No academic difficulties': 'Many students with EBD also have academic difficulties.',
  'A preference for change': 'A preference for change is not typical; many need predictable routines.',
 }),
 "A special education teacher's professional growth plan should be based on": ('A professional growth plan should be based on student data, which shows where teaching can improve, and current research on effective practice.', {
  'personal preferences only': "Personal preference alone may not address students' real needs.",
  'what other teachers do': 'Copying other teachers is not the same as using evidence.',
  'the shortest available course': 'Choosing the shortest course ignores quality and relevance.',
 }),
 'A student with a math disability struggles with multi-step word problems. An evidence-based approach is': ('Schema-based instruction teaches students to recognize problem types (such as change, group or compare) and represent them with diagrams. It is evidence-based for multi-step word problems.', {
  'More timed drills': 'Timed drills build fact fluency but do not teach problem solving.',
  'Removing word problems': 'Removing word problems avoids the skill instead of teaching it.',
  'Reading problems aloud only': 'Reading problems aloud helps access, but it does not teach how to solve them.',
 }),
 "Erikson's stage of 'industry versus inferiority' (school age) suggests children need": ("In Erikson's industry versus inferiority stage (school age), children need chances to succeed at meaningful tasks to build a sense of competence. Repeated failure can lead to feelings of inferiority.", {
  'Complete independence from adults': 'School-age children still need adult guidance and support.',
  'Freedom from any feedback': 'Feedback helps children improve and feel competent.',
  'Play with no tasks at all': 'Children at this stage need real tasks and skills, not only unstructured play.',
 }),
 'A child who is hard of hearing may show delays mostly in': ('Hearing loss limits access to spoken language, so delays usually appear in vocabulary, speech and language-based learning.', {
  'Vision and eye health': 'Hearing loss does not affect vision or eye health.',
  'Physical growth and height': 'Hearing loss does not affect physical growth.',
  'Gross motor skills like running': 'Gross motor skills are not mainly affected, though balance can be in some cases.',
 }),
 'A teacher uses a graphic organizer before students read a chapter. Its main purpose is to': ('A graphic (advance) organizer before reading links new ideas to what students already know and shows how ideas connect. It supports comprehension and memory.', {
  'Test students on facts': 'Its purpose is to prepare for reading, not to test facts.',
  'Shorten the lesson time': 'Shortening lesson time is not its purpose.',
  'Replace the assigned reading': 'The organizer supports the reading; it does not replace it.',
 }),
 'Which is an ethical responsibility under the CEC Code of Ethics?': ("The CEC's ethical principles include maintaining challenging expectations for individuals with exceptionalities, along with confidentiality, evidence-based practice and family partnership.", {
  'Sharing confidential records freely': 'CEC requires protecting confidential information.',
  'Lowering expectations for all students with disabilities': 'CEC calls for high, not lowered, expectations.',
  'Making decisions without families': 'CEC values partnerships with families in decisions.',
 }),
 'Universal Design for Learning recommends': ('Universal Design for Learning plans flexibility from the start with multiple means of engagement, representation, and action and expression, so lessons work for a wide range of learners.', {
  'One teaching method for every student': 'One teaching method for every student is the opposite of UDL.',
  'Digital materials and nothing else': 'UDL can use digital tools, but it is not limited to them.',
  'Separate lessons for students with IEPs': 'UDL designs lessons for all learners together, not separate lessons for students with IEPs.',
 }),
 'A child with Down syndrome is most likely to show which learning profile?': ('Many learners with Down syndrome have relative strengths in visual learning and need support for expressive speech and verbal (auditory) memory.', {
  'Strong auditory memory, weak visual skills': 'The profile is usually the reverse: visual strengths and weaker auditory memory.',
  'No differences from same-age peers': 'Most children with Down syndrome show learning differences from same-age peers.',
  'Strength in mathematics only': 'Mathematics is often an area that needs support, not a typical isolated strength.',
 }),
 'A student with a specific learning disability in written expression may': ('A learning disability in written expression affects composing, spelling, grammar or organization. Students often have strong ideas they can express orally but struggle to get them onto paper.', {
  'Be unable to speak': 'Speech is usually fine; the difficulty is with writing.',
  'Have low intelligence': 'A learning disability does not imply low intelligence.',
  'Write well but read poorly': 'Writing well while reading poorly is not the profile of a written expression disability.',
 }),
 'Which behavior is typical of a student with ADHD, predominantly inattentive presentation?': ('The inattentive presentation of ADHD centers on attention, organization and follow-through, such as losing things and drifting off.', {
  'Constant running and climbing': 'Constant running and climbing are hyperactive symptoms.',
  'Aggression toward peers': 'Aggression is not a typical ADHD symptom.',
  'Speaking in a monotone': 'Speaking in a monotone is not an ADHD symptom.',
 }),
 "Vygotsky's zone of proximal development refers to": ("Vygotsky's zone of proximal development is the range of tasks a learner can do with guidance but not yet alone. Teaching in the ZPD with scaffolding moves learners forward.", {
  'tasks too hard to do even with help': 'Tasks too hard even with help lie above the ZPD.',
  'what a learner already does independently': 'Tasks the learner already does alone lie below the ZPD.',
  'the classroom layout': 'The ZPD has nothing to do with classroom layout.',
 }),
 'A functional behavior assessment is used to': ('A functional behavioral assessment identifies what triggers a behavior, what it looks like and what purpose (function) it serves. The results guide the behavior intervention plan.', {
  'Decide on a suspension': 'An FBA is not a tool for deciding suspensions.',
  'Measure IQ': 'An FBA does not measure IQ.',
  'Test reading skills': 'An FBA does not test reading skills.',
 }),
 'A student with a visual impairment who reads braille most likely needs': ('A braille reader needs instruction from a teacher of students with visual impairments (TVI) and materials in braille, along with other expanded core curriculum skills.', {
  'Large print only': 'She reads braille, so large print alone would not meet her needs.',
  'No changes to instruction': 'A student who reads braille needs specialized instruction and materials.',
  'Audiobooks only': 'Audiobooks help, but braille literacy is essential for reading and writing.',
 }),
 "Which case established a free appropriate public education standard requiring 'some educational benefit'?": ('Board of Education v. Rowley (1982) set the FAPE standard of "some educational benefit" from an IEP reasonably calculated to provide it. Endrew F. (2017) later required appropriately ambitious progress.', {
  'Plyler v. Doe (1982)': 'Plyler v. Doe addressed the right of undocumented children to attend public school.',
  'Brown v. Board of Education (1954)': 'Brown v. Board of Education ended legal racial segregation in schools.',
  'Tinker v. Des Moines (1969)': "Tinker v. Des Moines addressed students' free speech rights.",
 }),
 'Which factor is an environmental risk for developmental delays?': ('Prenatal alcohol exposure is an environmental risk that can cause fetal alcohol spectrum disorders and developmental delays.', {
  'Having older siblings': 'Having older siblings is not a risk for developmental delays.',
  'Living in a city': 'Living in a city is not a risk factor in itself.',
  'Being left-handed': 'Being left-handed is not a risk factor.',
 }),
 "A teacher times how many seconds pass between saying 'Start your work' and a student picking up a pencil. This is": ('Latency recording measures the delay between a prompt and the start of the response, such as the seconds between "Start your work" and picking up a pencil.', {
  'frequency recording': 'Frequency recording counts how many times a behavior happens.',
  'duration recording': 'Duration recording measures how long a behavior lasts.',
  'intensity rating': 'An intensity rating describes how strong a behavior is.',
 }),
 'A teacher pre-teaches vocabulary to an English learner with a disability using pictures and gestures. This supports': ('Pre-teaching vocabulary with pictures and gestures makes language understandable, which is comprehensible input. It helps English learners with disabilities access content.', {
  'Punishment for errors': 'Punishing errors does not support language learning.',
  'Acceleration of pace': 'Speeding up the pace makes language harder to follow.',
  'Frequent testing': 'Frequent testing measures learning but does not make language comprehensible.',
 }),
 'A stanine of 5 is': ('Stanines run from 1 to 9, with 5 in the middle as average. Stanines 4 to 6 are the average band.', {
  'the top score': 'The top stanine is 9.',
  'very low': 'A very low stanine is 1.',
  'very high': 'A very high stanine is 9.',
 }),
 'Section 504 of the Rehabilitation Act protects students who': ('Section 504 protects students who have a physical or mental impairment that substantially limits a major life activity. It covers a broader group than IDEA.', {
  'are English learners only': 'Being an English learner is not an impairment.',
  'are gifted': 'Giftedness alone is not an impairment.',
  'have low grades': 'Low grades alone do not qualify a student.',
 }),
 'Which practice best supports a student with a reading disability during a science lesson?': ('Providing text in audio and pre-teaching key vocabulary gives a student with a reading disability access to science content without the barrier of print.', {
  'Reading aloud to the whole class': 'Making him read aloud to the whole class could embarrass him and does not help access.',
  'Removing the student from science': 'Removing him from science denies him the curriculum.',
  'Grading spelling in lab notes': 'Grading spelling in lab notes is off the science goal and adds a barrier.',
 }),
 'Explicit instruction for a new math skill begins with': ('Explicit instruction begins by stating a clear goal and modeling the skill with think-alouds. Guided practice and then independent work follow.', {
  'Independent practice first': 'Independent practice comes after modeling and guided practice.',
  'A test before teaching': 'A pretest can inform planning, but it is not how explicit instruction begins.',
  'Group discovery, no guidance': 'Group discovery without guidance is not explicit instruction.',
 }),
 "A teacher hears colleagues discussing a student's disability in the staff lounge. The best response is to": ("Professionals must protect students' private information. The best response is to remind colleagues about confidentiality and redirect the conversation.", {
  'join the conversation': 'Joining the conversation adds to the breach.',
  'share more details': 'Sharing more details makes the breach worse.',
  'ignore it': 'Ignoring it lets the breach continue; it should be addressed professionally.',
 }),
 'Which is an example of a replacement behavior for a student who shouts to get attention?': ('A replacement behavior meets the same need in an acceptable way. For shouting to get attention, raising a hand or using a help card gets attention appropriately.', {
  'Sitting in the hallway': 'Sitting in the hallway is a consequence, not a way to meet the need.',
  'Losing recess': 'Losing recess is a consequence, not a replacement behavior.',
  'Being ignored by all': 'Being ignored by everyone does not teach a new way to get attention.',
 }),
 "Executive function difficulties are most likely to affect a student's ability to": ('Executive functions govern planning, organization, starting tasks, working memory and self-monitoring. Difficulties show up as trouble planning, organizing and getting started.', {
  "Hear the teacher's directions": 'Hearing directions is a sensory function, not executive function.',
  'Walk from class to class': 'Walking between classes is a motor skill, not executive function.',
  'See the board from the back': 'Seeing the board is a vision function, not executive function.',
 }),
 'Community-based instruction is most useful for': ('Community-based instruction teaches skills in the real settings where they are used, such as stores and transit. That supports generalization for students with significant disabilities.', {
  'Academic testing': 'Community-based instruction is for teaching functional skills, not academic testing.',
  'Keeping students on campus': 'It takes students into the community, not keeping them on campus.',
  'Reducing instruction time': 'Its goal is better instruction, not less instruction time.',
 }),
 'A student with selective mutism': ('Selective mutism is an anxiety disorder in which a child speaks in some settings, such as home, but consistently does not in others, such as school.', {
  'Has a hearing loss': 'Hearing loss does not cause selective mutism; the child can hear and speak.',
  'Refuses to read aloud only': 'Selective mutism involves not speaking at all in certain settings, not only refusing to read aloud.',
  'Cannot produce speech sounds': 'The child can produce speech sounds; anxiety keeps her from speaking in some settings.',
 }),
 'A reevaluation must happen at least every': ('IDEA requires a reevaluation at least once every three years, unless the parent and district agree it is unnecessary, and no more than once a year unless both agree.', {
  'Five years, under most states': 'Five years is longer than IDEA allows; the limit is three years.',
  'One month, for close tracking': 'Monthly reevaluation is far too often and is not allowed without agreement.',
  'One year, at each annual IEP': 'The IEP is reviewed yearly, but a full reevaluation is not required every year.',
 }),
 'A teacher keeps a tally of how often a student leaves his seat during a 30-minute work period. This is': ('Event (frequency) recording counts how many times a behavior happens in a set time, such as leaving the seat during a 30-minute work period.', {
  'Duration recording of length': 'Duration recording measures how long a behavior lasts.',
  'Latency recording of start time': 'Latency recording measures time between a cue and the start of a behavior.',
  'Anecdotal notes on the day': 'Anecdotal notes are narrative descriptions, not counts.',
 }),
 'Which strategy most helps a student with ADHD complete independent work?': ('Breaking work into chunks with regular check-ins supports attention and helps a student with ADHD finish independent work.', {
  'All work at once with no breaks': 'Giving all work at once with no breaks can overwhelm the student.',
  'Seating him near the door': 'Seating near the door adds distractions.',
  'Removing movement breaks': 'Movement breaks help students with ADHD refocus; removing them is unhelpful.',
 }),
 'A teacher gives each student a short grade-level passage and times them for one minute. A curriculum-based measurement probe in reading usually measures': ('An oral reading fluency CBM probe counts the words a student reads correctly in one minute from a grade-level passage.', {
  "An estimate of the student's IQ": 'CBM probes do not estimate IQ.',
  'Spelling accuracy on a word list': 'Spelling accuracy is measured with spelling CBM, not reading CBM.',
  'Definitions of vocabulary words': 'Vocabulary definitions are not part of an oral reading fluency probe.',
 }),
 'Removing a point a student has earned after a rule violation is': ('Response cost removes a reinforcer the student has earned, such as a point, after a rule violation, to reduce the behavior.', {
  'negative reinforcement': 'Negative reinforcement removes something unpleasant to increase behavior, which is not the goal here.',
  'positive reinforcement': 'Positive reinforcement adds something; here something is taken away.',
  'modeling': 'Modeling shows a behavior to imitate; nothing is modeled here.',
 }),
 'A student with a processing speed weakness would most benefit from': ('Extended time and fewer copying demands reduce the impact of slow processing speed without lowering the standard.', {
  'Shorter recess breaks': 'Shorter recess is unrelated to processing speed.',
  'More timed tests': 'More timed tests add pressure on the weakness.',
  'Faster lectures': 'Faster lectures make it harder for the student to keep up.',
 }),
 'Which statement about students with intellectual disability is most accurate?': ('Intellectual disability involves significant limits in both intellectual functioning and adaptive skills, beginning during the developmental period.', {
  'They cannot learn academic skills': 'Students with intellectual disability can and do learn academic skills with good instruction.',
  'They all have the same needs': 'Needs vary widely among students with intellectual disability.',
  'It improves without any support': 'Intellectual disability does not go away without support; supports improve functioning.',
 }),
 'Which model splits the class into two groups, each taught the same content by one teacher?': ('In parallel teaching, the class is split into two groups, and each teacher teaches the same content to one group, lowering the student-teacher ratio.', {
  'Alternative teaching': 'Alternative teaching uses one small group for a specific purpose.',
  'Station teaching': 'In station teaching, groups rotate among stations.',
  'One teach, one observe': 'In one teach, one observe, only one teacher teaches.',
 }),
 "Which is the special education teacher's responsibility regarding paraprofessionals?": ("Special education teachers direct paraprofessionals' work: they plan their tasks, train them and supervise their work.", {
  'Having them evaluate students': 'Evaluations are done by qualified staff, not paraprofessionals.',
  'Letting them plan instruction alone': 'Teachers plan instruction; paraprofessionals carry it out.',
  'Having them write IEPs': 'The IEP team writes IEPs, not paraprofessionals.',
 }),
 'A student with a cochlear implant': ('A cochlear implant gives access to sound, but the brain must learn to make sense of it. Many students still need listening and language training and classroom supports.', {
  'Hears just like a typical peer': 'Hearing with an implant is not identical to typical hearing.',
  'Needs no supports at all': 'Many students with implants still need supports, such as preferred seating or FM systems.',
  'Cannot learn spoken language': 'Many students with cochlear implants learn spoken language.',
 }),
 'A team is considering a specific learning disability for a student who changed schools five times last year. Which factor must be ruled out before identifying an SLD?': ('IDEA requires the team to rule out lack of appropriate instruction before identifying an SLD. Changing schools five times in a year may mean the student missed consistent teaching.', {
  'A high IQ score': 'A high IQ score is not an exclusion factor.',
  'Good school attendance': 'Good attendance is not an exclusion factor; poor attendance might be relevant.',
  'Strong family support': 'Strong family support is not an exclusion factor.',
 }),
 'Video modeling is especially useful for students with autism because it': ('Video modeling shows a skill clearly and can be replayed as often as needed. Visual, repeatable models suit many autistic learners.', {
  'It removes the need for instruction': 'Video modeling supports instruction; it does not replace it.',
  'It is used mainly for punishment': 'Video modeling is a teaching tool, not a punishment.',
  'It replaces the need for practice': 'Students still need to practice the skill after watching.',
 }),
 'Differential reinforcement of an alternative behavior (DRA) means': ('Differential reinforcement of an alternative behavior (DRA) reinforces an acceptable alternative to the problem behavior while not reinforcing the problem behavior.', {
  'Reinforcing nothing at all': 'Reinforcing nothing is extinction, not DRA.',
  'Punishing alternative behaviors': 'DRA reinforces alternative behaviors, not punishes them.',
  'Reinforcing the problem behavior': 'DRA withholds reinforcement for the problem behavior.',
 }),
 "A teacher reviews a student's math test and notices he always subtracts the smaller digit from the larger one. This error analysis means": ('Error analysis looks for patterns in mistakes, such as always subtracting the smaller digit from the larger. Patterns reveal misconceptions to reteach.', {
  'Grading on effort shown': 'Grading on effort is not error analysis.',
  'Comparing the score to peers': 'Comparing scores with peers is norm-referencing.',
  'Counting correct answers only': 'Counting correct answers misses the pattern behind the errors.',
 }),
 'Which strategy best builds vocabulary for students with language disorders?': ('Students with language disorders build vocabulary best with student-friendly definitions, examples and repeated use across activities.', {
  'Copying dictionary definitions': 'Copying dictionary definitions is weak; the language is often hard to understand.',
  'One exposure to each word': 'One exposure is too little; students need many encounters with a word.',
  'Avoiding new words': 'Avoiding new words limits vocabulary growth.',
 }),
 "A parent says her fifth grader's grade equivalent of 8.0 in math means he belongs in eighth-grade math. Which statement about grade-equivalent scores is accurate?": ("Grade-equivalent scores are easily misread. A fifth grader's GE of 8.0 means he scored like an average eighth grader on fifth-grade material, not that he has mastered eighth-grade math. GEs should not be used for placement.", {
  'They show the exact grade a student belongs in': 'Grade equivalents do not show the grade a student belongs in.',
  'They are the most precise scores available': 'Standard scores are more precise; GEs are among the least precise.',
  'They are equal-interval data': 'Grade equivalents are not equal-interval data.',
 }),
 'Self-injurious behavior in a student with a severe disability often': ('Self-injurious behavior usually serves a function, such as escape, attention, access to items or sensory input. A functional behavioral assessment can find it so the team can teach a safer replacement.', {
  'Has no cause': 'Behavior has a function; assuming no cause blocks effective help.',
  'Should be ignored': 'Ignoring self-injury is unsafe.',
  'Is always attention seeking': 'Functions vary; self-injury is not always attention seeking.',
 }),
 'A teacher has a student read graded passages aloud while marking errors, then asks comprehension questions to find independent, instructional and frustration levels. This tool is': ("An informal reading inventory uses graded passages, error marking and comprehension questions to find a student's independent, instructional and frustration levels and miscue patterns.", {
  'an IQ test': 'An IQ test measures cognitive ability, not reading levels.',
  'a norm-referenced achievement battery': 'IRIs are informal, not norm-referenced achievement batteries.',
  'a phonological awareness screener': 'A phonological awareness screener uses oral sound tasks, not graded passages.',
 }),
 "Which practice best supports students' transitions from school to adult life?": ("Work-based learning tied to the student's postsecondary goals, such as internships and job experiences, predicts better adult outcomes.", {
  'Academic classes only': 'Academic classes alone do not provide the work experience that predicts success.',
  'No planning until graduation': 'Planning must start early, by age 16, not at graduation.',
  'Choosing jobs for students': 'Transition planning should be student-centered, not adults choosing jobs for students.',
 }),
 'An aim line on a progress monitoring graph connects': ("An aim line connects the student's baseline to the goal and shows the expected rate of progress. Actual data are compared with it.", {
  "the student's highest scores": "An aim line does not connect the student's highest scores.",
  'the first and last scores only': 'It connects baseline to goal, not simply the first and last scores.',
  'the class average': "It is the student's expected path, not the class average.",
 }),
 'Fading prompts is important because it': ('Fading prompts moves students from relying on help to doing skills on their own. It builds independence and prevents prompt dependence.', {
  'replaces reinforcement': 'Fading prompts does not replace reinforcement, which continues as needed.',
  'makes tasks harder for no reason': 'Fading is done gradually to build independence, not to make tasks harder.',
  'reduces learning': 'Fading supports learning by building independent performance.',
 }),
 'A school gives every kindergartner a short reading screener each fall. A new teacher asks what the results are for. The screener is used to': ('A universal screener flags students who may be at risk and need closer monitoring or more assessment. It does not diagnose.', {
  'Diagnose a learning disability': 'Screeners do not diagnose learning disabilities.',
  'Place students in special education': 'Screeners do not place students in special education.',
  'Assign report card grades': 'Screeners are not used for report card grades.',
 }),
 'A 15-year-old takes a test normed mostly for younger children and answers almost every item correctly. A test with a low ceiling for an older student may': ('A test with a low ceiling does not have enough hard items for an older or advanced student, so the student "tops out." The score fails to show the student\'s full ability.', {
  "Overestimate the student's weaknesses": 'A low ceiling hides strengths; it does not overestimate weaknesses.',
  'Be the best choice for that student': 'A test that limits measurement is not the best choice for that student.',
  'Have perfect validity for that use': 'A test normed mostly for younger children does not have strong validity for this use.',
 }),
 'Stay-put means that during a due process dispute the student': ("Under IDEA's stay-put rule, the student remains in the current educational placement during a due process dispute unless the parents and district agree otherwise.", {
  'moves to a new school': 'The student stays in the current placement, not a new school.',
  'loses services': 'Services continue during the dispute.',
  'is suspended': 'The student keeps attending school; stay-put is not a suspension.',
 }),
 'A student with a behavior plan begins shouting and refuses to work but is not endangering anyone. According to federal guidance, physical restraint is': ('Federal guidance limits physical restraint to emergencies where behavior poses imminent danger of serious physical harm. Shouting and refusing work without danger do not justify restraint.', {
  'Allowed to make the student comply': 'Restraint must never be used to force compliance.',
  'Required by the behavior plan': 'A behavior plan cannot require restraint for nondangerous behavior.',
  'A good routine consequence': 'Restraint is never a routine consequence.',
 }),
 'Which accommodation best supports a student with slow handwriting during note-taking?': ("Guided notes or a copy of the teacher's notes give a student with slow handwriting access to the content without the copying barrier.", {
  'Assigning extra copying': 'Extra copying adds to the burden.',
  'Requiring full notes': "Requiring full notes ignores the student's need.",
  'Removing note-taking entirely without support': 'Removing note-taking without support leaves the student without the information.',
 }),
 'Which prompt is the least intrusive?': ('In a prompt hierarchy, a gesture toward the materials is among the least intrusive prompts. Least-to-most prompting starts there and adds help only if needed.', {
  'Hand-over-hand help': 'Hand-over-hand help is very intrusive.',
  'Full physical guidance': 'Full physical guidance is the most intrusive prompt.',
  'Doing the task for the student': 'Doing the task for the student is not a prompt; the student does not respond at all.',
 }),
 "A teacher must explain a student's evaluation results to a family who has never been through special education. Which is the best way to share results?": ('Families understand evaluation results best with plain language, concrete examples, time for questions and strengths shared alongside needs.', {
  'Send the raw scores home with a cover note': 'Raw scores with a cover note give no explanation.',
  'Use the technical terms from the report': 'Technical terms confuse families who are new to special education.',
  'Share the areas of concern and skip strengths': 'Sharing only concerns gives an unbalanced picture.',
 }),
 'Which characteristic is common in students with nonverbal learning disability profiles?': ('Nonverbal learning disability profiles usually show strong verbal skills with weaknesses in visual-spatial processing and reading social cues.', {
  'Weak vocabulary in every case': 'Vocabulary is usually a strength in this profile.',
  'No social difficulties': 'Reading social cues is often hard in this profile.',
  'A strength in visual puzzles': 'Visual puzzles are usually a weakness, not a strength.',
 }),
 'A district buys a test that must be given with the same directions and timing to every student and that reports scores against a national sample. Which is a standardized test?': ('A standardized test is given with the same directions, timing and scoring for everyone, and norm-referenced versions report scores against a national sample.', {
  'A quiz a teacher wrote for one class': 'A quiz written for one class is not standardized.',
  "A portfolio of a student's work": 'A portfolio is a collection of work, not a standardized test.',
  "A teacher's notes from observation": 'Observation notes are informal data, not a standardized test.',
 }),
 'A student with Prader-Willi syndrome may need supports related to': ('Prader-Willi syndrome is a genetic condition whose hallmark is an insatiable appetite. Students often need supervision and plans around food-seeking at school.', {
  'Hearing aids in class': 'Hearing aids are not a typical need related to Prader-Willi syndrome.',
  'Braille materials for reading': 'Braille is for students with visual impairments, not Prader-Willi.',
  'Speech fluency therapy': 'Speech fluency therapy is not a hallmark need of Prader-Willi.',
 }),
 "A student's IQ is 70 and adaptive scores are also significantly low. Along with age of onset, this pattern is consistent with": ('An IQ of about 70 with significantly low adaptive scores, beginning during the developmental period, is consistent with intellectual disability. Both limitations are required.', {
  'giftedness': 'Giftedness involves high scores, not low ones.',
  'specific learning disability': 'Specific learning disability usually involves average or better reasoning.',
  'emotional disturbance': 'The pattern of low IQ and adaptive skills points to intellectual disability, not emotional disturbance.',
 }),
 'Which IDEA principle means no child with a disability can be excluded from a free appropriate public education?': ('Zero reject means no child with a disability can be excluded from a free appropriate public education, however severe the disability.', {
  'Procedural safeguards': "Procedural safeguards protect parents' and students' rights in the process.",
  'Parent participation': "Parent participation concerns families' role in decisions.",
  'Stay-put': 'Stay-put keeps the current placement during disputes.',
 }),
 'A fourth grader reads words accurately but cannot retell what she read. Her listening comprehension is also weak. This pattern most suggests': ('Under the Simple View of Reading, reading comprehension depends on decoding and language comprehension. Accurate decoding with weak reading and listening comprehension points to a language comprehension problem.', {
  'Dyslexia with weak decoding': 'Her decoding is accurate, so dyslexia with weak decoding does not fit.',
  'A problem with vision': 'Nothing suggests a vision problem.',
  'A motor disability': 'Nothing suggests a motor disability.',
 }),
 'Which disability category under IDEA includes conditions such as ADHD when they limit alertness and affect education?': ('Other health impairment covers conditions such as ADHD that limit strength, vitality or alertness and adversely affect education. ADHD is often served under OHI.', {
  'Specific learning disability': 'ADHD is not itself a specific learning disability, though the two can co-occur.',
  'Emotional disturbance': 'ADHD is not emotional disturbance.',
  'Orthopedic impairment': 'Orthopedic impairment covers physical impairments, such as cerebral palsy.',
 }),
 'Assistive technology must be considered': ('IDEA requires the IEP team to consider assistive technology for every student with an IEP, at every age.', {
  'only for students with physical disabilities': 'AT must be considered for all students with IEPs, not only those with physical disabilities.',
  'only by request': 'Consideration is required whether or not anyone asks.',
  'only in high school': 'AT is considered at every age, from preschool on.',
 }),
 'Under IDEA, an IEP must be reviewed': ('IDEA requires the IEP team to review the IEP at least once a year. A full reevaluation happens at least every three years.', {
  'When a parent asks for it': 'Parents can request a review, but an annual review is required regardless.',
  'At least once a month': 'Monthly IEP reviews are not required.',
  'Every three years': 'Every three years is the reevaluation timeline, not the IEP review.',
 }),
 "A general education teacher's role on the IEP team includes": ('IDEA says the general education teacher on the IEP team helps decide positive behavioral supports and the supplementary aids, services, program modifications and supports for school personnel in the general classroom.', {
  'signing only': 'The general education teacher contributes to planning, not just signing.',
  'evaluating eligibility alone': "Eligibility is a team decision, not one person's.",
  'nothing': 'The general education teacher is a required member with a real role.',
 }),
 'A low-tech assistive device example is': ('A pencil grip is a simple, inexpensive, non-electronic tool, so it is low-tech assistive technology.', {
  'screen-reading software': 'Screen-reading software is high-tech.',
  'a speech-generating device': 'A speech-generating device is high-tech.',
  'an eye-gaze system': 'An eye-gaze system is high-tech.',
 }),
 "A teacher asks which of her students may take the state's alternate assessment based on alternate achievement standards. It is for": ('The alternate assessment based on alternate achievement standards is only for students with the most significant cognitive disabilities. ESSA caps it at about 1 percent of all students tested statewide.', {
  'All students who have an IEP': 'Most students with IEPs take the regular test, with or without accommodations.',
  'English learners in their first year': 'English learners take the regular test, with language supports where allowed.',
  'Gifted students in grades 3 to 8': 'Gifted students take the regular test.',
 }),
 'Which practice best supports students who are deaf and use ASL?': ('Students who are deaf and use ASL need full visual access to communication: qualified interpreters for spoken content and captions for media, along with other visual supports.', {
  'Seating at the back': 'Seating at the back makes it hard to see the interpreter, teacher and visuals.',
  'Removing visual supports': 'Visual supports are essential for deaf students; removing them blocks access.',
  'Speaking louder': 'Speaking louder does not give access to a student who relies on ASL.',
 }),
 'Which statement about autism and intelligence is accurate?': ('Autism and intellectual ability are separate. Cognitive ability among autistic students ranges widely, from intellectual disability to giftedness.', {
  'All autistic students are gifted': 'Some autistic students are gifted, but most are not; ability varies widely.',
  'Autism is a form of intellectual disability': 'Autism is not a form of intellectual disability, though the two can co-occur.',
  'All autistic students have an ID': 'Many autistic students do not have an intellectual disability.',
 }),
 'A preschooler who is not yet using two-word phrases at age 3 should': ('Most children use two-word phrases by about age 2. A 3-year-old who does not should be referred for a speech-language evaluation so help can start early.', {
  'be ignored until kindergarten': 'Waiting until kindergarten loses valuable time for early intervention.',
  'be placed in special education automatically': 'No child is placed in special education without an evaluation and eligibility decision.',
  'be held back': 'Holding back is not an intervention; evaluation comes first.',
 }),
 'Which is a confidentiality requirement for IEP records?': ("FERPA and IDEA limit access to a student's records to school officials and others with a legitimate educational interest, unless parents consent.", {
  'Records may be given to other parents': 'Records may not be given to other parents.',
  'Records may be shared with any teacher': 'Only teachers with a legitimate educational interest may see the records, not any teacher.',
  'Records may be posted': 'Records are private and may never be posted.',
 }),
 'An extinction burst is': ('An extinction burst is a brief increase in a behavior, often more intense, when the reinforcement that maintained it stops. If adults stay consistent, the behavior then declines.', {
  'A new reward': 'An extinction burst is a behavior change, not a new reward.',
  'A medical emergency in class': 'It is a predictable behavior pattern, not a medical emergency.',
  'The end of a behavior': 'The behavior ends later; the burst comes first.',
 }),
 'A student with fragile X syndrome may show': ('Fragile X syndrome, a leading inherited cause of intellectual disability, often brings social anxiety, attention problems, gaze avoidance and sensory sensitivity.', {
  'No learning differences': 'Learning differences are typical in fragile X, especially in males.',
  'Visual impairment only': 'Visual impairment is not a typical feature.',
  'Advanced social skills': 'Social anxiety, not advanced social skill, is common.',
 }),
 'A teacher uses choral responding. This mainly increases': ('Choral responding has the whole group answer together, which greatly increases the number of student responses and keeps everyone engaged.', {
  'More teacher talk time': 'Choral responding reduces teacher talk time and increases student talk.',
  'Longer wait time': 'Its aim is more responses, not longer wait time.',
  'More testing time': 'It is a practice strategy, not more testing time.',
 }),
 "A parent hands her child's teacher a signed letter asking the school to evaluate her son for a learning disability. The school must": ("A parent's written request for an evaluation must get a written response. The school either seeks consent to evaluate or gives prior written notice explaining why it refuses.", {
  'Ignore the letter until the annual review': 'The school must respond promptly, not wait until the annual review.',
  'Evaluate the student without consent': 'Parent consent is required before an initial evaluation.',
  'Place the student in special education': 'A student cannot be placed before an evaluation and eligibility decision.',
 }),
 'A parent revokes consent for all special education services in writing. The school must': ('Parents may revoke consent for all special education services in writing. The school must give prior written notice and then stop services. It may not use due process to override the revocation.', {
  'continue services anyway': "Continuing services after revocation violates the parent's rights.",
  'file for due process to force services': 'IDEA does not allow districts to file for due process to force services after revocation.',
  'ignore it': 'The revocation must be honored, not ignored.',
 }),
 'Which strategy supports math fact fluency for a student with a learning disability?': ('Short, frequent timed practice with feedback builds math fact fluency for students with learning disabilities.', {
  'No practice at all': 'Without practice, facts never become automatic.',
  'Calculators and nothing else': 'Calculators can support access but do not build fluency.',
  'Long, rare practice sessions': 'Long, rare sessions are less effective than short, frequent ones.',
 }),
 'After an FBA shows a student throws materials to escape hard tasks, which element is most essential in the behavior intervention plan?': ('The BIP must follow from the FBA: teach an acceptable way to request a break (a replacement that meets the escape function) and adjust tasks so they are manageable.', {
  'Suspension after each incident': 'Suspension gives the student the escape he wants, which reinforces throwing.',
  'Removing all hard tasks forever': 'Removing all hard tasks forever lowers access to the curriculum.',
  'A description of the behavior only': 'A description of the behavior alone is not a plan.',
 }),
 'A teacher pre-corrects before a transition by reminding students of the expectation. This is a': ('Pre-correction reminds students of expected behavior before a situation where problems are likely, preventing them in advance.', {
  'Punishment for misbehavior': 'Pre-correction happens before behavior, so it is not punishment.',
  'Reward for good behavior': 'It is a reminder, not a reward.',
  'Consequence afterward': 'It comes before the behavior, not afterward.',
 }),
 'Which statement about students with emotional and behavioral disorders and academics is accurate?': ('Many students with emotional and behavioral disorders have academic gaps, and academic and behavioral needs often occur together.', {
  'They have no academic needs': 'Many students with EBD have academic needs.',
  'Academic work should be avoided': 'Avoiding academic work widens gaps; instruction is needed.',
  'They perform above grade level': 'Most students with EBD do not perform above grade level.',
 }),
 'A teacher uses a self-monitoring checklist with a student. The main goal is': ('Self-monitoring teaches students to track their own behavior, which builds self-management and independence.', {
  'To punish the student': 'Self-monitoring is a positive support, not punishment.',
  'To grade the student': 'It is not a grading tool.',
  'To replace instruction': 'It supports instruction; it does not replace it.',
 }),
 'Which is the best way to resolve a disagreement with a co-teacher about grading?': ('Co-teachers should discuss grading criteria together and agree on a consistent approach based on standards and IEPs.', {
  'Complain to students': 'Complaining to students is unprofessional.',
  'Grade separately without talking': 'Grading separately without talking leads to inconsistency.',
  'Let the students decide': 'Teachers decide grading criteria, not students.',
 }),
 'Under Section 504, a student who needs only accommodations, not specialized instruction, receives': ('A student with a disability who needs only accommodations, not specially designed instruction, is usually served with a Section 504 plan.', {
  'an IEP': 'An IEP requires a need for specially designed instruction.',
  'nothing': 'The student is protected by Section 504 and is entitled to accommodations.',
  'a behavior plan only': 'A behavior plan alone does not provide the needed accommodations; a 504 plan does.',
 }),
 "A teacher teaching color names points to the red card while saying 'red' so the student answers correctly every time, then slowly delays the hint. This approach is called": ('Errorless learning prompts so the student answers correctly every time, then gradually delays or fades the prompt. It prevents practicing mistakes.', {
  'trial-and-error learning': 'Trial-and-error learning lets students make mistakes; this approach prevents them.',
  'discovery learning': 'Discovery learning lets students find answers on their own; this is prompted.',
  'extinction': 'Extinction withholds reinforcement; here correct answers are supported.',
 }),
 'A team is writing an IEP for a 14-year-old with significant disabilities, focusing on self-care and community skills. Which assessment best informs present levels in functional skills?': ('Functional skills are best measured with functional tools, such as direct observation of daily tasks and adaptive behavior scales.', {
  'A state reading test alone': 'A state reading test does not show self-care or community skills.',
  'A grade report from last term': 'A grade report does not show functional skills.',
  'A spelling test from class': 'A spelling test does not show functional skills.',
 }),
 'Which IDEA principle requires that parents be meaningful members of the team?': ('Parent participation is a core IDEA principle: parents are meaningful members of the IEP team and take part in decisions.', {
  'Zero reject': 'Zero reject is about including every child with a disability.',
  'Least restrictive environment': 'Least restrictive environment is about where students are educated.',
  'Nondiscriminatory evaluation': 'Nondiscriminatory evaluation is about fair testing.',
 }),
 'Which lesson element is most important for students with attention difficulties?': ('Brief directions, also given in writing, reduce memory and attention load for students with attention difficulties.', {
  'Long oral directions': 'Long oral directions overload attention and memory.',
  'Unannounced changes': 'Unannounced changes disrupt students who rely on routines.',
  'No breaks': 'Breaks help students refocus; removing them is unhelpful.',
 }),
 'Students with Tourette syndrome may': ('Tourette syndrome involves motor and vocal tics that can change in type and frequency over time. Many students need only minor supports, such as understanding and breaks.', {
  'An inability to speak': 'Tourette syndrome does not cause an inability to speak.',
  'An intellectual disability': 'Intellectual disability is not typical of Tourette syndrome.',
  'Trouble with reading only': 'Tourette is a tic disorder, not a reading disorder, though some students also have learning or attention needs.',
 }),
 'A student uses a slant board and adapted scissors. These are examples of': ('Slant boards and adapted scissors are simple, low-tech tools that support fine motor access.', {
  'High-tech AT': 'These tools are non-electronic, so they are low-tech, not high-tech.',
  'Content modifications': 'They change access to tasks, not the content.',
  'Behavior interventions': 'They support motor skills, not behavior.',
 }),
 'A transition plan must include': ('IDEA requires the transition plan to include measurable postsecondary goals, based on age-appropriate transition assessments, and the transition services needed to reach them.', {
  'no student input': 'Student input is central to transition planning.',
  'only a list of colleges': 'A list of colleges is not enough; goals and services are required.',
  'only work goals': 'Goals must address education or training as well as employment.',
 }),
 'Class-wide peer tutoring is effective because it': ('Class-wide peer tutoring is effective because it gives every student active practice and fast feedback in a structured format.', {
  'It removes all structure': 'Class-wide peer tutoring is highly structured.',
  'It replaces assessment': 'It does not replace assessment.',
  'It reduces practice time': 'It increases practice time rather than reducing it.',
 }),
 'Which statement about working memory is most accurate?': ('Working memory holds information briefly while it is used. Weak working memory makes tasks like mental math and multistep directions hard.', {
  'It affects only long-term memory': 'Working memory is short-term, active memory, not long-term memory.',
  "It can't be supported in class": 'It can be supported in class with visuals, checklists and chunking.',
  'It is the same as intelligence': 'Working memory is related to but distinct from overall intelligence.',
 }),
 'Which is an example of a summative assessment?': ('Summative assessments measure learning at the end of a unit or course, such as an end-of-unit test.', {
  'An exit ticket': 'An exit ticket is a quick formative check.',
  'A thumbs-up check': 'A thumbs-up check is a quick formative check.',
  'A quick write during class': 'A quick write during class is formative.',
 }),
 'Which law requires that students with disabilities be included in state accountability systems?': ('The Every Student Succeeds Act requires that students with disabilities be included in state assessment and accountability systems and reported as a subgroup.', {
  'HIPAA': 'HIPAA protects health information.',
  'FERPA': 'FERPA protects education records.',
  'Title IX': 'Title IX bans sex discrimination.',
 }),
 'Which is an example of a receptive language difficulty?': ('Receptive language is understanding language. Trouble following spoken directions is a receptive language difficulty.', {
  'Trouble saying the /r/ sound': 'Trouble saying /r/ is an articulation issue.',
  'Stuttering on first words': 'Stuttering is a fluency issue.',
  'Trouble forming letters': 'Trouble forming letters is a motor (handwriting) issue.',
 }),
 'A child with fetal alcohol spectrum disorder may show': ('Fetal alcohol spectrum disorder often affects memory, executive function, attention and learning.', {
  'No learning differences': 'Learning differences are typical in FASD.',
  'Physical differences only': 'FASD can cause physical differences, but it also affects learning and behavior.',
  'Advanced math skills': 'Advanced math skills are not typical; math is often an area of difficulty.',
 }),
 "Maslow's hierarchy suggests a student who is hungry or unsafe will": ("Maslow's hierarchy holds that basic needs such as food and safety come before higher-level learning. A hungry or unsafe student will struggle until those needs are met.", {
  'Learn best when hungry': 'Hunger makes learning harder, not better.',
  'Not be affected at all': 'Unmet needs do affect learning.',
  'Need harder work': 'Harder work does not address unmet basic needs.',
 }),
 'Shaping is': ('Shaping reinforces successive approximations, closer and closer versions of a target behavior, building new behaviors step by step.', {
  'Punishing wrong behavior': 'Shaping uses reinforcement, not punishment.',
  'Random rewards': 'Rewards in shaping are tied to each closer approximation, not random.',
  'Ignoring behavior': 'Shaping actively reinforces progress, not ignoring behavior.',
 }),
 'Which is an adaptive behavior skill?': ('Adaptive behavior includes practical, daily living skills, such as using money to buy lunch.', {
  'Writing an essay': 'Writing an essay is an academic skill.',
  'Solving algebra problems': 'Solving algebra problems is an academic skill.',
  'Reading a novel': 'Reading a novel is an academic skill.',
 }),
 'Which practice reflects culturally responsive collaboration with families?': ('Culturally responsive collaboration asks families about their goals and priorities for their child and lets those shape plans.', {
  'Assuming all families want the same thing': "Families' goals differ; assuming they are the same ignores them.",
  'Using only English': 'Interpreters and translated materials may be needed.',
  'Deciding without input': 'Families should be heard before decisions are made.',
 }),
 'Which approach best supports students with disabilities in inclusive science labs?': ('Assigning roles and providing adapted materials and clear visual steps let students with disabilities take part fully in science labs.', {
  'Removing them from labs': 'Removing students from labs denies access to hands-on learning.',
  'Having them watch only': 'Watching only does not let them participate.',
  'Using only lectures': 'Lectures alone remove the hands-on learning labs provide.',
 }),
 'A teacher breaks hand washing into ten steps and records which steps a student completes without help. Task-analytic assessment measures': ('Task-analytic assessment breaks a skill into steps and records which steps the student does alone. It shows where in the chain the student needs support.', {
  "The student's IQ score": 'It does not measure IQ.',
  'How fast the student reads': 'It does not measure reading speed.',
  "The student's attendance": 'It does not measure attendance.',
 }),
 'A teacher keeps learning about evidence-based practices by': ('Teachers keep current by using credible sources, such as the What Works Clearinghouse and peer-reviewed professional journals.', {
  'using outdated methods': 'Outdated methods may lack current evidence.',
  'relying on social media only': 'Social media is not reviewed and can spread unsupported ideas.',
  'avoiding research': 'Research should guide practice, not be avoided.',
 }),
 'Which practice best supports collaboration in co-teaching?': ('Co-teaching works best with regular co-planning time and shared responsibility for all students.', {
  'One teacher always leading': 'When one teacher always leads, parity is lost.',
  'No planning': 'Without planning, co-teaching often becomes one teach, one assist by default.',
  'Separate classrooms': 'Co-teachers teach together in the same room.',
 }),
 'A teacher started a new math intervention three weeks ago and wonders if it is working. Which data point most reliably shows whether an intervention is working?': ('The trend across several weeks of data is more reliable than any single point for judging whether an intervention is working.', {
  'A single test score': 'A single test score can be affected by a bad day or measurement error.',
  "A teacher's general feeling": 'A general feeling is not data.',
  "The student's mood that day": "The student's mood on one day is not a measure of progress.",
 }),
 'Peer-mediated instruction involves': ("Peer-mediated instruction trains peers to support classmates' social or academic skills, under teacher guidance.", {
  'removing teachers': 'Teachers still lead; peers add support.',
  'peers grading tests': 'Peers support learning; they do not grade tests.',
  'peers deciding placements': 'Placement decisions are made by the IEP team, not peers.',
 }),
 'Language differences that come from a regional or cultural dialect are': ('Dialects are rule-governed language varieties. Differences that come from a regional or cultural dialect are not disorders and should not be treated as such.', {
  'Always speech disorders': 'Dialect differences are differences, not speech disorders.',
  'Signs of intellectual disability': 'Dialect has nothing to do with intellectual ability.',
  'Reasons for special education': 'A dialect alone is not a reason for special education.',
 }),
 'A crisis plan for a student with severe behavior should': ('A crisis plan for severe behavior should describe de-escalation steps, who responds and how, and how to keep everyone safe. Restraint is a last resort for imminent danger.', {
  'be shared with all students': 'Crisis plans contain confidential student information and are shared only with staff who need them.',
  'rely on restraint first': 'Restraint is a last resort for imminent danger, not the first step.',
  'be unwritten': 'Crisis plans must be written so every responder follows the same steps.',
 }),
 'Students with intellectual disability often learn best when instruction': ('Students with intellectual disability usually learn best with explicit, concrete instruction, many examples, repeated practice and real-life tasks.', {
  'Abstract and fast-paced': 'Abstract, fast-paced instruction is too hard to follow without support.',
  'Free of repetition': 'Repetition and practice help skills stick.',
  'Free of real-life tasks': 'Real-life, functional tasks help students use skills.',
 }),
 "Two aides are recording a student's off-task behavior, but their counts often differ. The teacher wants them to agree more often. Interrater reliability is improved when": ('Interrater reliability improves when observers use a clear operational definition of the behavior and practice recording together until their counts match.', {
  'Observers use their own definitions': 'When each observer uses their own definition, agreement drops.',
  'Only one person observes': 'With only one observer, agreement cannot be checked.',
  'No definitions are written down': 'Without written definitions, observers count different things.',
 }),
 'The age of majority transfer means that, where state law provides, at age 18': ('Where state law provides, IDEA rights transfer from parents to the student at the age of majority, often 18. The student must be told at least one year before. Services and the IEP continue.', {
  'services end': 'Services can continue past 18, often to 21 or 22.',
  'the IEP ends': 'The IEP continues; only the rights holder changes.',
  'parents gain new rights': 'Rights move from the parents to the student, not the other way.',
 }),
 'A student with a reading disability takes a science test. The team wants to support him without changing what the test measures. Which practice protects validity?': ('Accommodations protect validity when they do not change the skill being measured. On a science test, read-aloud or extra time keeps the construct the same.', {
  'Reading a reading test aloud': 'Reading a reading test aloud changes what the test measures.',
  'Giving hints during the test': 'Hints during the test change what is measured and inflate scores.',
  'Changing answers for the student': 'Changing answers for the student invalidates the results.',
 }),
 'A student with low vision may benefit most from': ('Students with low vision usually read print with supports that enlarge and clarify it, such as magnification, large print and high contrast.', {
  'Braille instead of print': 'Many students with low vision read print; braille is for students who cannot use print efficiently.',
  'No changes to materials': 'Students with low vision usually need support to access print.',
  'A reduced reading load': 'Reducing the reading load lowers access instead of supporting it.',
 }),
 'A teacher glances up every two minutes when a timer vibrates and notes whether a student is writing. Momentary time sampling records whether a behavior': ('Momentary time sampling records whether the behavior is happening at the exact moment the interval ends, such as when a timer vibrates.', {
  'Happened any time in the interval': 'Recording whether it happened at any time during the interval is partial-interval recording.',
  'Lasted the whole interval': 'Recording whether it lasted the whole interval is whole-interval recording.',
  'Happened the day before': 'Behavior from the day before is not part of any interval method.',
 }),
 'An articulation disorder involves': ('An articulation disorder involves trouble producing certain speech sounds correctly, such as substituting or distorting sounds.', {
  'Understanding spoken words': 'Understanding spoken words is receptive language.',
  'Using correct grammar': 'Using correct grammar is expressive language, not speech.',
  'Reading text aloud': 'Reading text aloud is a reading skill, not articulation.',
 }),
 'The Simple View of Reading states that reading comprehension is the product of': ('The Simple View of Reading (Gough and Tunmer) says reading comprehension equals decoding times language comprehension. A weakness in either limits understanding.', {
  'Vocabulary and handwriting': 'Vocabulary is part of language comprehension, but handwriting is not in the formula.',
  'Speed and accuracy': 'Speed and accuracy describe fluency, not the formula.',
  'Fluency and spelling': 'Fluency and spelling are not the two parts of the Simple View.',
 }),
 'Which strategy best supports reading comprehension for students with learning disabilities?': ('Explicitly teaching comprehension strategies, such as summarizing, questioning and monitoring, improves reading comprehension for students with learning disabilities.', {
  'Assigning more independent reading only': 'Independent reading alone does not teach strategies students need.',
  'Skipping reading': 'Skipping reading denies students access and practice.',
  'Reading only easy texts': 'Strategies help students handle harder, grade-level texts, not just easy ones.',
 }),
 'A student with a learning disability shows a large gap between strong oral vocabulary and weak spelling. This is an example of': ('Learning disabilities often show uneven profiles, such as strong oral vocabulary with weak spelling.', {
  'A lack of effort in spelling': 'Nothing suggests lack of effort; the gap reflects a learning difference.',
  'A hearing problem in class': 'Nothing suggests a hearing problem.',
  'Low overall ability': 'Strong oral vocabulary shows overall ability is not low.',
 }),
 'A student who stutters most likely has a disorder of': ('Stuttering is a speech fluency disorder marked by repetitions, prolongations or blocks that interrupt the flow of speech.', {
  'language comprehension': 'Stuttering does not affect understanding language.',
  'hearing': 'Stuttering is not a hearing problem.',
  'reading': 'Stuttering is a speech disorder, not a reading disorder.',
 }),
 'A social narrative (social story) is used to': ('A social narrative describes a social situation and the expected behavior in a clear, personal way, helping a student prepare for it.', {
  'punish behavior': 'Social narratives teach expectations; they do not punish.',
  'test reading': 'They teach social situations, not test reading.',
  'replace instruction': 'They support instruction, not replace it.',
 }),
 'Partial-interval recording records whether a behavior': ('Partial-interval recording marks an interval if the behavior occurs at any time during it. It tends to overestimate how often behavior occurs.', {
  'never occurred': 'It records occurrence, not absence.',
  'lasted the whole interval': 'Recording whether behavior lasted the whole interval is whole-interval recording.',
  'occurred at the end of the interval': 'Recording only at the end of the interval is momentary time sampling.',
 }),
 'Backward chaining begins by teaching': ('Backward chaining teaches the last step first. The adult does the earlier steps and the student completes the task, so every trial ends in success. Steps are added backward over time.', {
  'no steps': 'Backward chaining does teach steps.',
  'the first step': 'Teaching the first step first is forward chaining.',
  'all steps at once': 'Teaching all steps at once is total-task chaining.',
 }),
 'A student with dysgraphia most likely has difficulty with': ('Dysgraphia is a learning disability that affects handwriting and written expression, including letter formation, spacing and spelling.', {
  'Understanding spoken language': 'Understanding spoken language is a receptive language skill.',
  'Reading numbers': 'Reading numbers is not the core difficulty of dysgraphia.',
  'Hearing': 'Hearing is unrelated to dysgraphia.',
 }),
 'A teacher wants to improve family partnerships. Which approach works best?': ('Frequent positive contact, such as sharing successes, builds trust so that harder conversations go better.', {
  'Contacting only for problems': 'Contacting families only about problems damages trust.',
  'Avoiding contact': 'Avoiding contact leaves families out.',
  'Communicating only by report card': 'Report cards alone are too infrequent for partnership.',
 }),
 'A teacher explicitly teaches the steps of a long division problem with a cue card. This is an example of': ('A cue card that lists the steps of long division, taught explicitly, is a procedural strategy with a visual prompt.', {
  'discovery learning': 'Discovery learning has students find methods themselves; this is explicit.',
  'punishment': 'A cue card is support, unrelated to punishment.',
  'free choice': 'The steps are taught directly, not left to free choice.',
 }),
 'Which statement best describes comorbidity?': ('Comorbidity means having two or more conditions at once, such as ADHD and a learning disability.', {
  'One single condition': 'One single condition is the opposite of comorbidity.',
  'A type of test score': 'Comorbidity is not a type of test score.',
  'A disability that goes away': 'Comorbidity does not mean a disability goes away.',
 }),
 'Which is a characteristic of childhood-onset anxiety that a teacher might notice?': ('Childhood anxiety often shows as worry about performance, reassurance-seeking, avoidance and physical complaints.', {
  'Constant laughter in class': 'Constant laughter is not a sign of anxiety.',
  'An advanced vocabulary': 'Advanced vocabulary is unrelated to anxiety.',
  'Strong, neat handwriting': 'Neat handwriting is unrelated to anxiety.',
 }),
 'A school may remove a student with a disability to an interim setting for up to 45 school days for': ('IDEA allows removal to an interim setting for up to 45 school days, regardless of manifestation, for weapons, illegal drugs or controlled substances, or serious bodily injury.', {
  'tardiness': 'Tardiness is not one of the special circumstances.',
  'any rule violation': 'Only three special circumstances qualify, not any rule violation.',
  'dress code violations': 'Dress code violations are not a special circumstance.',
 }),
 'A behavior plan says a student is "disrespectful," and staff disagree on what counts. The team rewrites the target. An operational definition of a behavior should be': ('An operational definition describes behavior in observable, measurable terms, such as "says insults or curses at adults," so different observers can agree.', {
  'Kept vague to cover more': 'Vague definitions cannot be measured reliably.',
  'Based on how the teacher feels': 'Feelings are subjective and do not let observers agree.',
  'A label such as "lazy"': 'Labels like "lazy" are judgments, not observable behavior.',
 }),
 'Extinction in behavior management means': ('Extinction means withholding the reinforcement that maintained a behavior. An extinction burst may happen first before the behavior declines.', {
  'adding a reward': 'Extinction removes reinforcement; it does not add a reward.',
  'punishing a behavior': 'Extinction withholds reinforcement; it does not add punishment.',
  'removing the student': 'Removing the student is time-out, a different procedure.',
 }),
 "A team considers how a student's family, school, neighborhood and community policies all shape his behavior. Which theory does this reflect?": ("Bronfenbrenner's ecological theory says development is shaped by layered systems, from family and school to neighborhood and community policies.", {
  "Kohlberg's moral stages": "Kohlberg's stages describe moral reasoning.",
  "Skinner's operant conditioning": "Skinner's operant conditioning focuses on behavior and consequences.",
  "Piaget's stages of cognition": "Piaget's stages describe cognitive development.",
 }),
 'Chaining teaches': ('Chaining teaches a multi-step skill, such as hand washing, by linking steps in order. It uses forward, backward or total-task methods.', {
  'One isolated step practiced over and over': 'Chaining links steps; it does not practice one step in isolation.',
  'Academic content in a set sequence of lessons': 'A sequence of academic lessons is curriculum planning, not chaining.',
  'Social skills through peer role plays': 'Peer role plays teach social skills; they are not chaining.',
 }),
 'A screener flagged a student in reading, and the teacher now gives a longer test of phonics and decoding skills. A diagnostic assessment differs from a screener because it gives': ('After a screener flags risk, a diagnostic assessment gives detailed data on specific skills, such as which phonics patterns are missing, so teaching can target them.', {
  'Is shorter than a screener': 'Diagnostic assessments are usually longer than screeners.',
  'Is given to every student': 'Giving a test to every student is screening.',
  'Replaces instruction time': 'Diagnostics inform instruction; they do not replace it.',
 }),
 'The Americans with Disabilities Act applies to': ('The ADA covers state and local governments, including public schools (Title II), and many private entities, such as businesses and private schools that are not religious (Title III).', {
  'Private businesses but not public schools': 'Title II of the ADA covers public schools.',
  'Adults in the workplace but not children in school': 'The ADA protects children in school, not only adults at work.',
  'Federal agencies and their contractors': 'Federal agencies and contractors are mainly covered by the Rehabilitation Act, including Section 504.',
 }),
 'Response cards are used to': ('Response cards let every student answer at once, so the teacher can quickly check understanding and adjust.', {
  'replace tests': 'Response cards are quick checks; they do not replace tests.',
  'punish students': 'They are an engagement tool, not punishment.',
  'keep students quiet': 'Students respond actively, so they are not a way to keep students quiet.',
 }),
 "A kindergartner cannot tell whether 'cat' and 'hat' rhyme and struggles to clap syllables. These signs most suggest weakness in": ('Rhyming and clapping syllables are phonological awareness skills. Weakness in them is an early sign of risk for dyslexia.', {
  'fine motor skills': 'No fine motor skill is involved in rhyming.',
  'visual memory': 'Rhyming and syllables are sound skills, not visual memory.',
  'math reasoning': 'These are sound skills, not math reasoning.',
 }),
 'Which practice supports a student who is blind in math?': ('A student who is blind needs tactile access to math: tactile graphics, manipulatives and instruction in the Nemeth Code for braille math.', {
  'Visual graphs only': 'Visual graphs alone are inaccessible to a student who is blind.',
  'Removing math': 'Removing math denies access to the curriculum.',
  'Copying from the board': 'A student who is blind cannot copy from the board.',
 }),
 'In Cedar Rapids Community School District v. Garret F. (1999), a student needed continuous nursing care during the school day. The Supreme Court held that': ('In Cedar Rapids v. Garret F. (1999), the Supreme Court held that continuous nursing services needed during the school day are related services the district must provide, because a physician is not required to perform them. Cost was not a defense.', {
  'the school may refuse because the services are costly': 'The Court held that cost does not excuse a district from providing required services.',
  'nursing care is never a related service': 'Nursing services that do not require a physician can be related services.',
  'the parents must pay for the nurse': 'The school, not the parents, must provide the nursing services.',
 }),
 "A teacher wants to measure a student's math growth using material from his own classroom lessons. Which is an example of a curriculum-based assessment in math?": ("Curriculum-based assessment uses material from the student's own curriculum, such as a timed probe of the math skills being taught, to measure growth.", {
  'An IQ test given by the psychologist': 'An IQ test is a standardized cognitive measure, not curriculum-based.',
  'A personality test given once': 'A personality test is not a curriculum-based assessment.',
  'A vision screening by the nurse': 'A vision screening is a health check, not curriculum-based.',
 }),
 'Which practice best supports students with emotional disturbance?': ('Students with emotional disturbance benefit from consistent routines, positive relationships and explicit social-emotional skill instruction.', {
  'Harsh punishment': 'Harsh punishment often escalates behavior.',
  'Ignoring behavior': 'Ignoring behavior leaves needs unmet.',
  'Removing all structure': 'Structure helps; removing it increases problems.',
 }),
 "Which best describes a teacher's duty under an IEP?": ('IEPs are legally binding. Teachers must implement the accommodations and services written in the IEP.', {
  'Choosing which parts to follow': 'Teachers cannot choose which parts to follow.',
  'Following it only during tests': 'The IEP applies every day, not only during tests.',
  'Ignoring it if busy': 'Being busy does not excuse following the IEP.',
 }),
 'Which may an IEP team member be excused from?': ("An IEP team member may be excused from a meeting if the parent and school agree in writing. If the member's area is discussed, the member must give written input in advance.", {
  'Any meeting without notice': 'Excusal requires written agreement, not just a missing member.',
  'All meetings permanently': 'Excusal is decided per meeting, not permanently.',
  'Writing their own reports': 'Members whose area is discussed must provide written input.',
 }),
 'A student who freezes and avoids tasks after a traumatic event may be showing': ('Freezing and avoiding tasks after a traumatic event can be a trauma response. The student needs safety, predictability and support, not punishment.', {
  'Defiance and nothing else': 'Seeing it only as defiance misreads a trauma response.',
  'Simple laziness': 'Calling it laziness misreads a trauma response.',
  'A reading disorder': 'Nothing suggests a reading disorder.',
 }),
 'The continuum of alternative placements under IDEA ranges from': ("IDEA's continuum of alternative placements runs from general education classes through special classes and special schools to home and hospital instruction.", {
  'Special schools and residential programs': 'Special schools and residential programs are only one end of the continuum.',
  'Resource rooms to self-contained classes in one school': 'Resource rooms and self-contained classes in one school are too narrow a range.',
  'General classes with co-teaching and aides': 'General classes with co-teaching are only one end of the continuum.',
 }),
 'Which describes a mentoring relationship for new special educators?': ('Mentoring gives new special educators ongoing support from an experienced teacher, with feedback and guidance. It supports growth and retention.', {
  'A one-time meeting': 'Mentoring is ongoing, not a one-time meeting.',
  'An evaluation': 'Mentoring is support, not evaluation.',
  'A disciplinary process': 'Mentoring is support, not discipline.',
 }),
 'A team is planning for a 16-year-old who is unsure what job he wants after high school. Which assessment best evaluates his transition needs?': ('Interest and vocational inventories, along with interviews and job tryouts, are age-appropriate transition assessments that help a student explore career options.', {
  'A spelling test given in class': 'A spelling test does not show transition interests or needs.',
  'A math test and nothing else': 'A math test alone is too narrow for transition planning.',
  'An IQ score and nothing else': 'An IQ score alone does not show interests or career preferences.',
 }),
 'A teacher uses graphic organizers for a student with learning disabilities. The main benefit is': ('Graphic organizers make relationships among ideas visible, which helps students with learning disabilities understand and organize information.', {
  'replacing instruction': 'Organizers support instruction; they do not replace it.',
  'grading faster': 'Their purpose is supporting learning, not faster grading.',
  'reducing reading': 'They organize ideas; they do not reduce reading.',
 }),
 "Which assessment identifies a student's preferred reinforcers?": ('A preference assessment, such as offering items in pairs and noting choices, identifies which items or activities a student prefers, so they can be used as effective reinforcers.', {
  'An IQ test': 'An IQ test measures cognitive ability, not preferences.',
  'A reading inventory': 'A reading inventory measures reading levels, not preferences.',
  'A hearing test': 'A hearing test measures hearing, not preferences.',
 }),
 'Which statement best describes deaf culture?': ('Many Deaf people see deafness as a cultural identity, with a community, shared values and American Sign Language as its language. "Deaf" with a capital D often refers to that culture.', {
  'A medical diagnosis only': 'Deaf culture is a community and identity, not only a medical diagnosis.',
  'A learning disability': 'Deafness is not a learning disability.',
  'A temporary condition': 'Deafness and Deaf identity are lasting, not temporary.',
 }),
 'A teacher provides a word bank and sentence starters for a writing task. These are': ('A word bank and sentence starters are scaffolds: supports that help students access the same task and are faded as skill grows.', {
  'modifications of the grade standard': 'The grade-level standard stays the same, so they are not modifications.',
  'punishments': 'They are supports, not punishments.',
  'assessments': 'They support writing; they do not measure it.',
 }),
 'A teen with an intellectual disability is learning to use a debit card. This targets': ('Using a debit card is a practical money skill, part of independent living and adaptive behavior.', {
  'Solving algebra equations': 'Algebra is an academic skill, not the target here.',
  'Analyzing literature themes': 'Analyzing literature is an academic skill.',
  'Learning a foreign language': 'Learning a foreign language is an academic skill.',
 }),
 'Which language skill typically develops first?': ('Children understand words (receptive language) before they produce them, and both come well before reading, writing and spelling.', {
  'Writing sentences': 'Writing sentences develops years later.',
  'Reading': 'Reading develops later, usually with instruction.',
  'Spelling': 'Spelling develops later, with reading and writing.',
 }),
 'Which instructional practice best supports students with learning disabilities in writing?': ('Explicit strategy instruction with modeling and self-regulation, such as Self-Regulated Strategy Development, is evidence-based for students with learning disabilities in writing.', {
  'Grammar worksheets only': 'Grammar worksheets alone do not teach planning and composing strategies.',
  'Free writing with no guidance': 'Free writing without guidance lacks the explicit instruction these students need.',
  'Copying paragraphs': 'Copying paragraphs is not composing.',
 }),
 "Which practice best supports a student's transition from early intervention to preschool special education?": ('IDEA Part C requires transition planning, including a transition conference held before the child turns 3, so preschool special education services can begin on time.', {
  'Starting kindergarten early': 'The child moves to preschool services at 3, not kindergarten.',
  'No planning': 'Transition planning is required, not optional.',
  'Waiting until age 5': 'Waiting until age 5 would leave a gap in services; planning happens before 3.',
 }),
 'A publisher claims its test measures fourth-grade fractions. Reviewers check that the items match those skills. Which describes test validity evidence based on content?': ("Validity evidence based on content checks whether a test's items represent the skills it claims to measure, such as fourth-grade fractions.", {
  'The test is short': 'Test length is not validity evidence.',
  'The test is popular with schools': 'Popularity is not validity evidence.',
  'Scores are consistent over time': 'Consistent scores over time show reliability.',
 }),
 'Which math strategy supports students with working memory weaknesses?': ('Worked examples and reference sheets reduce how much a student must hold in working memory during math.', {
  'Requiring mental math only': 'Mental math only increases memory load.',
  'Removing visuals': 'Visuals act as external memory and help.',
  'Longer problem sets': 'Longer problem sets add load without support.',
 }),
 'A parent asks how she will know if her daughter is improving on her IEP goals. Which practice best communicates progress on IEP goals?': ('IDEA requires the IEP to state how and when progress will be reported, often with report cards. Regular reports using data on each goal show parents whether their child is improving.', {
  'A summary at the annual IEP meeting': 'A summary only at the annual meeting is too infrequent.',
  'A note when a goal is fully met': 'A note only when a goal is met comes too late to help.',
  'Quick verbal comments at pickup': 'Quick verbal comments are not documented data.',
 }),
 "A student's IEP goal reads 'will improve reading.' The problem is that it is": ('"Will improve reading" is not measurable. A measurable goal names the condition, an observable behavior and a criterion, such as words correct per minute.', {
  'too measurable': 'The goal is vague, not too measurable.',
  'too specific': 'The goal is too vague, not too specific.',
  'legally required': 'IDEA requires measurable goals, so this vague goal does not meet the requirement.',
 }),
 'Which statement about behavior contracts is accurate?': ("A behavior contract is a written agreement, made with the student, that states expectations, rewards and each person's responsibilities. Contracts work best when co-created.", {
  'They are punishments': 'Contracts are agreements, not punishments.',
  'They have no student input': 'Students help write them.',
  'They replace instruction': 'Contracts support behavior; they do not replace instruction.',
 }),
 "A third grader's weekly reading probe scores have been flat for six weeks despite a Tier 2 intervention given as planned. The team should": ('Flat data for six weeks, with an intervention given as planned, show the student is not responding. The team should change or intensify the intervention.', {
  'Stop progress monitoring': 'Monitoring must continue to judge the next change.',
  "Lower the student's goal": 'Lowering the goal lowers expectations instead of fixing instruction.',
  'Keep the same plan longer': 'Keeping the same plan ignores data showing no growth.',
 }),
 'Which describes a self-contained classroom?': ('A self-contained classroom serves only students with disabilities for most of the school day. It is a more restrictive placement on the continuum.', {
  'A gifted classroom': 'A gifted classroom is not what the term means.',
  'A general education classroom': 'A general education classroom serves all students.',
  'A study hall': 'A study hall is not a special education placement.',
 }),
 'Which is a typical feature of students with emotional disturbance under IDEA?': ("IDEA's emotional disturbance definition includes inappropriate types of behavior or feelings under normal circumstances, among five characteristics that must adversely affect education.", {
  'Average social skills': 'Average social skills are not a criterion; trouble with relationships is.',
  'Above-average grades': 'Above-average grades are not a criterion; ED must adversely affect performance.',
  'No impact on school': 'ED must affect educational performance.',
 }),
 'Which reinforcement is a primary reinforcer?': ('Primary reinforcers meet biological needs, such as food or water. Their value does not have to be learned.', {
  'Praise': 'Praise is a secondary (learned) reinforcer.',
  'Tokens': 'Tokens are secondary reinforcers whose value is learned.',
  'Stickers': 'Stickers are secondary reinforcers.',
 }),
 'Which statement about the impact of poverty on development is accurate?': ("Poverty can limit access to resources such as nutrition, health care and books, which raises developmental risk. It does not determine a child's ability.", {
  'It determines intelligence': 'Poverty does not determine intelligence.',
  'It has no effect': 'Poverty can affect development through limited resources and stress.',
  'It always causes disability': 'Poverty does not always cause disability.',
 }),
 "A student's z-score on a vocabulary test is −1.0. His father asks how far from average that is. A z-score of −1.0 means the score is": ('A z-score shows how many standard deviations a score is from the mean: z = (score - mean) / SD. A z of -1.0 is one SD below the mean, about the 16th percentile.', {
  'Right at the average': 'A z of 0 is at the average.',
  'One standard deviation above': 'A negative z is below the mean, not above.',
  'Two deviations below': 'Two SDs below would be a z of -2.0.',
 }),
 'An IFSP (Individualized Family Service Plan) differs from an IEP because it': ('An IFSP serves children from birth to age 3 and their families under Part C. It is family-centered, with outcomes for the family and services in natural settings.', {
  'has no goals': 'IFSPs include outcomes for the child and family.',
  'is for high school students': 'IFSPs serve infants and toddlers, not high school students.',
  'is written only by doctors': 'A team writes the IFSP with the family.',
 }),
 'A student often hits classmates during group work, and the team wants to know why. A functional behavior assessment should include': ('An FBA uses multiple data sources, including direct observation and ABC (antecedent-behavior-consequence) data, plus interviews, to find why the behavior happens.', {
  'An IQ test given by a psychologist': 'An IQ test is not FBA data.',
  'Parent opinions and nothing else': 'Parent opinions alone are too narrow.',
  'A teacher interview and nothing else': 'A teacher interview alone is too narrow; direct observation is needed.',
 }),
 'Which statement about lead exposure in children is accurate?': ('Lead exposure in children is a known developmental risk that can harm learning, attention and behavior.', {
  'It has no effects on learning': 'Lead exposure can affect learning.',
  'It affects only adults at work': 'Children are especially vulnerable to lead.',
  'It improves memory and focus': 'Lead harms memory and focus; it does not improve them.',
 }),
 'A student scores very low on a standardized reading test, but her teacher sees her read grade-level books well in class. The team should': ('When a test score and classroom performance conflict, the team should gather more data to understand the difference before deciding anything.', {
  'Trust the test only': 'Trusting the test alone relies on one source.',
  'Trust the teacher only': 'Trusting the teacher alone relies on one source.',
  'Ignore both sources': 'Ignoring both wastes useful information.',
 }),
 'Which statement about students with Type 1 diabetes is accurate?': ('Students with Type 1 diabetes often need health plans and Section 504 accommodations, such as snacks, blood sugar checks and nurse access.', {
  'Always need an IEP': 'An IEP is needed only if the student also needs specially designed instruction.',
  'Cannot take part in PE': 'Most students with diabetes can take part in PE with planning.',
  'Need a modified curriculum': 'Diabetes does not usually require a modified curriculum.',
 }),
 'Which statement about cultural responsiveness in IEP meetings is accurate?': ("Culturally responsive IEP teams consider each family's culture, language and values in planning, and provide interpreters so parents understand.", {
  'Interpreters are optional': 'Interpreters are required when parents need them to understand.',
  'Culture is irrelevant': 'Culture shapes how families view disability and planning.',
  'Families must adapt to the school only': 'Schools should adapt to families too, not only the reverse.',
 }),
 'Which practice best builds independence in a student who depends on adult prompts?': ('Systematic prompt fading and self-monitoring tools, such as checklists, move a student from relying on adults to working on their own.', {
  'More prompts': 'Adding prompts increases dependence.',
  'Doing the work for the student': 'Doing the work for the student increases dependence.',
  'Removing tasks': 'Removing tasks keeps the student from learning the skill.',
 }),
 'Which practice reduces problem behavior during transitions?': ('Visual timers and warnings before changes make transitions predictable, which reduces problem behavior.', {
  'Unclear expectations': 'Unclear expectations increase problems; clarity helps.',
  'Sudden changes': 'Sudden changes increase problems; warnings help.',
  'Long waits': 'Long waits create downtime that invites problems.',
 }),
 'Premature birth is a risk factor for': ('Premature birth raises the risk of developmental delays and learning difficulties, though many children born early develop typically.', {
  'Giftedness in later years': 'Prematurity is not a known risk factor for giftedness.',
  'Greater adult height': 'Prematurity is not linked to greater adult height.',
  'No differences from peers': 'Risk is higher than for children born at term.',
 }),
 'Which describes direct instruction (DI)?': ('Direct Instruction (DI) uses carefully sequenced, scripted, fast-paced lessons with frequent student responses and immediate correction.', {
  'Silent reading': 'DI is interactive, not silent reading.',
  'Unstructured discovery': 'DI is scripted, not unstructured discovery.',
  'Independent projects only': 'DI is teacher-led, not independent projects.',
 }),
 'Which practice best supports students with disabilities in physical education?': ('Adapted physical education modifies activities and equipment so students with disabilities can participate meaningfully.', {
  'Excusing them from PE': 'Excusing students from PE denies them participation.',
  'Making them keep score only': 'Keeping score only is not participating.',
  'No changes': 'Many students need adaptations to participate.',
 }),
 'Which score is easiest to compare across different tests?': ('Standard scores share a common scale (such as mean 100, SD 15), so they are the easiest to compare across tests.', {
  'Raw scores': "Raw scores depend on each test's length and difficulty.",
  'Grade equivalents': 'Grade equivalents are easily misread and not equal-interval.',
  'Number correct': 'Number correct depends on each test, like raw scores.',
 }),
 'Childhood depression in school may appear as': ('In children, depression can look like irritability, withdrawal, loss of interest and falling grades, not only sadness.', {
  'Constant cheerfulness with peers': 'Constant cheerfulness is not a sign of depression.',
  'Better focus on schoolwork': 'Depression usually lowers focus.',
  'Making many more friends': 'Depression usually leads to withdrawal, not more friends.',
 }),
 'A student who speaks Spanish at home struggles with reading in English. The team must decide if this is a disability or language difference. Which practice helps?': ('Comparing skills in both languages helps tell a language difference from a disability. A true disability usually shows in both languages.', {
  'Testing in English only': 'Testing only in English misses the role of language.',
  'Using one test score': 'One test score is too narrow for this decision.',
  'Ignoring language history': 'Ignoring language history misses a key factor.',
 }),
 'Which statement about inclusion is accurate?': ('With appropriate supports, students with disabilities can access general education, and many benefit academically and socially.', {
  'Inclusion is only for mild disabilities': 'Students with a wide range of needs can be included with supports.',
  'Inclusion means no supports': 'Supports are part of inclusion.',
  'Inclusion harms all students': 'Research does not show that inclusion harms all students.',
 }),
 "Before starting a self-monitoring plan, a teacher records a student's on-task behavior for one week. Which describes these baseline data?": ('Baseline data are collected before an intervention begins. They show the starting point so the effect of the intervention can be judged.', {
  'Data after the intervention': 'Data after the intervention are not baseline.',
  'A goal for the student': 'A goal is a target, not baseline data.',
  "Last year's test score": "Last year's test score is not baseline for this behavior.",
 }),
 "A student's IEP goal targets writing longer, correct sentences. The teacher needs a quick weekly measure. Which progress-monitoring tool best fits a written expression goal?": ('Correct writing sequences (CWS) is a CBM writing measure that counts adjacent pairs of correctly spelled and used words, so it fits a goal for writing longer, correct sentences.', {
  'Math facts answered correctly': 'Math facts measure math, not writing.',
  'Attendance records for the term': 'Attendance records do not measure writing.',
  'Words read correctly in a minute': 'Words read correctly measure reading, not writing.',
 }),
 'Which describes muscular dystrophy?': ('Muscular dystrophy is a group of genetic diseases causing progressive muscle weakness. Supports need to change over time as strength declines.', {
  'A learning disability': 'Muscular dystrophy is not a learning disability.',
  'A hearing condition': 'Muscular dystrophy is not a hearing condition.',
  'A short-term injury': 'It is lasting and progressive, not a short-term injury.',
 }),
 "Which practice best supports students' self-advocacy?": ('Self-advocacy means students can explain their disability and request accommodations. It is a key transition skill.', {
  'Making all requests for them': 'Students should learn to make requests themselves.',
  'Hiding their IEP from them': 'Students should know their own IEP and plan.',
  'Avoiding discussion': 'Open discussion builds self-advocacy.',
 }),
 'Which classroom management practice is most effective?': ('Teaching routines explicitly and praising expected behavior often are proactive practices that prevent problems.', {
  'Changing rules daily': 'Changing rules daily is confusing; consistency helps.',
  'Reacting only to misbehavior': 'Reacting only to misbehavior misses chances to prevent it.',
  'Group punishment': 'Group punishment is unfair and ineffective.',
 }),
 'A due process complaint must generally be filed within': ('IDEA generally requires a due process complaint to be filed within two years of when the parent knew or should have known about the issue, unless state law sets a different limit.', {
  'no time limit': 'There is a time limit, usually two years.',
  'ten years': 'Ten years is far beyond the IDEA limit.',
  'one week': 'One week is far too short; the limit is usually two years.',
 }),
 'A behavior plan for escape-maintained behavior should NOT include': ('For escape-maintained behavior, removing the task every time the behavior happens reinforces escape, so a good plan must not include it.', {
  'adjusting task difficulty': 'Adjusting task difficulty is a good strategy that reduces escape triggers.',
  'teaching how to request a break': 'Teaching how to request a break is a good replacement behavior.',
  'reinforcing task completion': 'Reinforcing task completion builds the target behavior.',
 }),
 'Which describes Child Find?': ('Child Find is the duty of states and districts to locate, identify and evaluate all children from birth to 21 who may have disabilities and need services, including those in private schools.', {
  'A summer program': 'Child Find is a legal duty to identify children, not a summer program.',
  'A gifted program': 'Child Find is for children with disabilities, not gifted programs.',
  'A reading test': 'Child Find is a system of identification, not a single test.',
 }),
 'Which describes effective communication with families about behavior?': ('Effective communication about behavior shares positive progress along with concerns and uses data in plain language. Balanced, data-based updates build trust.', {
  'Contacting only about problems': 'Contacting families only about problems damages trust.',
  'Using jargon': 'Jargon confuses families; plain language helps.',
  'Avoiding data': 'Data help families understand what is happening.',
 }),
 'Which is the best way to address a paraprofessional who is doing tasks for a student instead of supporting independence?': ('When a paraprofessional does tasks for a student, the teacher should provide training and clear guidance on fading support, so the student builds independence.', {
  'Ignore it': 'Ignoring it lets dependence grow.',
  'Remove the student': "Removing the student does not fix the paraprofessional's practice.",
  'Tell the parent': 'The teacher should address it directly with the paraprofessional first.',
 }),
 'Which characteristic is common in students with speech sound disorders?': ('Speech sound disorders affect producing speech sounds, which makes speech unclear and harder to understand.', {
  'Trouble understanding stories': 'Trouble understanding stories is a language issue.',
  'Difficulty with math': 'Difficulty with math is unrelated to speech sounds.',
  'Difficulty seeing': 'Difficulty seeing is a vision issue.',
 }),
 'Which describes the social model of disability?': ("The social model of disability holds that barriers in society, not only a person's impairment, create disability. It focuses on removing those barriers.", {
  'Disability is only a medical problem to treat': 'Viewing disability only as a medical problem is the medical model.',
  'Disability is always permanent and fixed': 'The social model does not claim disability is always permanent; it focuses on barriers.',
  'Disability reflects a personal failure': 'The social model does not see disability as personal failure.',
 }),
 'Under IDEA, parents must be invited to IEP meetings': ('IDEA requires schools to notify parents early enough to attend and to schedule IEP meetings at a mutually agreed time and place.', {
  'only once a year with no option to reschedule': 'Meetings must be at mutually agreed times, with chances to reschedule.',
  'the day of the meeting': 'Notice on the day of the meeting is too late.',
  'only by email': 'Notice can take several forms; email alone is not required or enough for every family.',
 }),
 'A student with a language disorder may have difficulty': ('A language disorder affects understanding language (receptive) and using it (expressive), such as vocabulary, grammar and putting ideas into words.', {
  'Walking and keeping balance': 'Walking and balance are motor skills.',
  'Seeing colors and shapes clearly': 'Seeing colors and shapes is a vision function.',
  'Hearing high or low tones': 'Hearing tones is a hearing function.',
 }),
 'Which practice best supports collaboration with related service providers?': ('Collaboration with related service providers works best with shared goals, scheduled communication and joint planning, so services fit together.', {
  'Communicating only at annual meetings': 'Communicating only at annual meetings is too infrequent.',
  'Working in isolation': 'Working in isolation fragments services.',
  'Avoiding shared data': 'Sharing data helps everyone see progress.',
 }),
 'A student is easily overwhelmed by noise and bright lights. This suggests': ('Being easily overwhelmed by noise and bright lights suggests sensory processing differences, which are common in autism and some other conditions.', {
  'Giftedness in the arts': 'Nothing suggests artistic giftedness.',
  'A hearing loss in one ear': 'Sensitivity to noise is not a sign of hearing loss.',
  'A reading disability': 'Nothing suggests a reading disability.',
 }),
 'Echolalia is': ('Echolalia is repeating words or phrases heard from others, right away or later. It is common in autism and can serve communication purposes.', {
  'A disorder of reading words': 'Echolalia is not a reading disorder.',
  'A disorder of speech fluency': 'Echolalia is not a fluency disorder like stuttering.',
  'A loss of hearing in one ear': 'Echolalia is not hearing loss.',
 }),
 "A psychologist gives a test that measures a student's ability to reason and solve new problems, not what she was taught. Which describes an aptitude or ability test?": ("Aptitude or ability tests estimate a student's capacity to reason and solve new problems, rather than what she has been taught.", {
  'A test of classroom content': 'Tests of classroom content are achievement tests.',
  'A hearing screening': 'A hearing screening checks hearing, not aptitude.',
  'A behavior checklist': 'A behavior checklist rates behavior, not reasoning ability.',
 }),
 'Joint attention in young children refers to': ('Joint attention is sharing focus on an object or event with another person, such as following a point or showing a toy. Limited joint attention can be an early sign of autism.', {
  'Following classroom rules': 'Following classroom rules is not joint attention.',
  'Sitting still for a long story time': 'Sitting still is attention span, not joint attention.',
  'Paying attention to a toy alone': 'Attending to a toy alone is not shared with another person.',
 }),
 "Which describes a special educator's ethical responsibility with data?": ('Special educators have an ethical duty to report data honestly, even when progress is slow, so the team can make good decisions.', {
  'Changing data to look better': 'Changing data to look better is dishonest.',
  'Hiding data from parents': "Parents have a right to their child's data.",
  'Sharing data publicly': 'Student data are confidential and not shared publicly.',
 }),
 'Which characteristic is associated with oppositional defiant disorder?': ('Oppositional defiant disorder involves a persistent pattern of defiance toward authority, irritability and argumentative behavior.', {
  'Difficulty reading words': 'Difficulty reading words relates to reading disabilities, not ODD.',
  'A history of seizures': 'A history of seizures relates to epilepsy.',
  'A loss of hearing': 'Hearing loss is unrelated to ODD.',
 }),
 'Which describes extended school year (ESY) services?': ('Extended school year services are provided beyond the regular school year when the IEP team decides they are necessary for the student to receive FAPE. The decision is individual.', {
  'Services only for gifted students': 'ESY is for students with IEPs, not gifted students.',
  'Summer school for all students': 'ESY is individual, not summer school for all.',
  'Optional camps': 'ESY is part of FAPE when needed, not an optional camp.',
 }),
 'Which describes the Premack principle?': ('The Premack principle uses a preferred activity to reinforce a less preferred one: "first work, then play."', {
  'Rewarding at random': 'Access to the preferred activity depends on completing the task, not on chance.',
  'Punishing behavior': 'It uses preferred activities as reinforcement, not punishment.',
  'Ignoring behavior': 'It actively reinforces task completion.',
 }),
 'A student who is deaf and uses American Sign Language is taking a state math test. To make testing fair, the school should': ('A deaf student who uses ASL should receive test directions in her mode of communication, such as ASL, where the state allows. Communication access is required for a fair test.', {
  'Use no accommodations at all': 'Testing with no accommodations would be unfair to her.',
  'Exclude her from the state test': 'Students with disabilities must be included in state tests.',
  'Read directions aloud only': 'Reading directions aloud does not give access to a student who cannot hear them.',
 }),
 'Which practice best supports students with disabilities in standardized test preparation?': ('Students should practice for standardized tests with the accommodations they will use, so they are familiar with them.', {
  'Practicing without accommodations': 'Practicing without accommodations leaves students unfamiliar with tools they will use.',
  'No preparation': 'Preparation helps all students.',
  'Excluding them': 'Students with disabilities must be included in testing.',
 }),
 'Which practice best teaches a student with intellectual disability to make a sandwich?': ('A sandwich-making skill is best taught with task analysis and chaining, along with systematic prompts and reinforcement for each step.', {
  'A one-time demonstration': 'One demonstration is not enough; repeated practice is needed.',
  'A written recipe only': 'A written recipe alone lacks the prompts and practice needed.',
  'Letting the student figure it out': 'Explicit teaching works better than leaving the student to figure it out.',
 }),
 'A team gives a test that measures what a student has learned in reading and math so far. Which describes an achievement test?': ('An achievement test measures what a student has learned in subjects such as reading and math.', {
  'A test of learning potential': 'A test of learning potential is an aptitude or ability test.',
  'A personality test': 'A personality test measures traits, not learning.',
  'A vision test': 'A vision test checks eyesight.',
 }),
 'Which strategy best supports a student with autism during group work?': ('Autistic students participate more successfully in group work with clear roles, visual instructions and a predictable structure.', {
  'No roles': 'Without roles, expectations are unclear.',
  'Unstructured discussion': 'Unstructured discussion can be hard to navigate.',
  'Frequent unannounced changes': 'Unannounced changes cause distress; predictability helps.',
 }),
 'Which case affirmed that schools must provide health services such as catheterization that allow a student to attend school?': ('In Irving ISD v. Tatro (1984), the Supreme Court held that clean intermittent catheterization is a related service the school must provide so the student can attend school.', {
  'Plyler v. Doe': 'Plyler v. Doe addressed schooling for undocumented children.',
  'Brown v. Board of Education': 'Brown v. Board of Education addressed racial segregation.',
  'Tinker v. Des Moines': "Tinker v. Des Moines addressed students' free speech.",
 }),
 'A teacher uses time delay prompting. This means': ('Time delay prompting gives a prompt after a set wait, then gradually lengthens the wait, so the student begins to respond to the natural cue before the prompt.', {
  'prompting immediately forever': 'The delay grows over time; prompting does not stay immediate.',
  'never prompting': 'Prompts are given; they are just delayed.',
  'punishing errors': 'Time delay is unrelated to punishing errors.',
 }),
 'Rapid automatized naming (RAN) difficulty is linked to': ('Rapid automatized naming (RAN), how quickly a child names familiar items such as letters or colors, predicts reading fluency. Slow naming speed is linked to slow reading.', {
  'vision problems': 'RAN difficulty is linked to reading fluency, not vision problems.',
  'hearing loss': 'RAN difficulty is linked to reading fluency, not hearing loss.',
  'gross motor delay': 'RAN difficulty is linked to reading fluency, not gross motor delay.',
 }),
 'A student with spina bifida may need supports for': ('Spina bifida can affect mobility, bladder and bowel control, and sometimes learning, so students may need mobility and toileting supports.', {
  'Speech supports only': 'Speech supports alone are too narrow.',
  'No supports of any kind': 'Students with spina bifida often need supports.',
  'Vision supports only': 'Vision supports alone are too narrow.',
 }),
 'A student who had a stroke as a child may show': ('A childhood stroke can cause one-sided weakness and changes in thinking, language or behavior, depending on the area affected.', {
  'No lasting effects at school': 'Lasting effects at school are common.',
  'Changes in vision and nothing else': 'Effects often go beyond vision.',
  'Improved memory after recovery': 'Improved memory is not a typical effect.',
 }),
 "A student's IEP goal is to join peer conversations at lunch. The teacher wants to know if he is improving. Which data best show progress on a social skills goal?": ('Progress on a social skills goal is best measured by observing the target behavior, such as joining conversations, in the real setting where it should happen.', {
  'A spelling test from class': 'A spelling test does not measure social skills.',
  'An IQ score': 'An IQ score does not measure social skills.',
  'Attendance data': 'Attendance data do not measure social skills.',
 }),
 'Which law ensures early intervention services for infants and toddlers?': ('IDEA Part C provides early intervention services for infants and toddlers from birth to age 3.', {
  'IDEA Part B only': 'Part B covers ages 3 through 21.',
  'FERPA': 'FERPA protects education records.',
  'ESSA Title I': 'ESSA Title I funds K-12 schools serving low-income students.',
 }),
 'Which practice best teaches vocabulary in content areas to students with disabilities?': ('Students with disabilities learn content vocabulary best with explicit instruction, visuals and repeated practice.', {
  'Silent reading only': 'Silent reading alone does not teach new terms explicitly.',
  'Dictionary copying': 'Copying dictionary definitions builds little understanding.',
  'One-time exposure': 'One exposure is not enough; repetition is needed.',
 }),
 'A tenth grader has had an IEP for six years, and the team meets for her three-year review. A parent asks why it is needed. Which describes the purpose of a reevaluation?': ('A reevaluation, required at least every three years, decides whether the student still has a disability and needs services, and updates her needs.', {
  'To discipline the student': 'Reevaluations are not disciplinary.',
  'To end services automatically': 'They do not end services automatically; they decide whether services still fit.',
  "To change the student's teachers": 'Reevaluations are not about changing teachers.',
 }),
 'Which statement about students with Down syndrome is accurate?': ('Many students with Down syndrome learn to read with suitable instruction. Abilities vary widely.', {
  'They all have the same abilities': 'Abilities vary widely among students with Down syndrome.',
  'They do not benefit from inclusion': 'Research shows students with Down syndrome can benefit from inclusion.',
  'They cannot learn to read at all': 'Many students with Down syndrome learn to read.',
 }),
 'Check-in/check-out (CICO) is an example of': ('Check-in/check-out (CICO) is a targeted Tier 2 behavior support with daily mentor check-ins and point cards.', {
  'a Tier 1 schoolwide rule': 'Tier 1 supports are schoolwide; CICO targets a small group.',
  'a Tier 3 individual plan': 'Tier 3 plans are individualized and intensive; CICO is standard Tier 2.',
  'special education placement': 'CICO is a behavior support, not a special education placement.',
 }),
 'Which approach best teaches social skills?': ('Social skills are best taught with modeling, role-play, feedback and practice in real settings, so skills generalize.', {
  'A lecture on manners': 'A lecture on manners gives no practice.',
  'A worksheet': 'A worksheet alone gives no real practice.',
  'Punishment for errors': 'Teaching skills works better than punishing errors.',
 }),
 'Which is an example of a modification?': ('A modification changes what is learned or expected, such as a shorter, simpler reading with different learning goals.', {
  'Extended time': 'Extended time changes timing, not expectations, so it is an accommodation.',
  'Large print': 'Large print changes presentation, not content, so it is an accommodation.',
  'Preferential seating': 'Preferential seating changes setting, so it is an accommodation.',
 }),
 "Which meeting must occur within 15 days of a parent's due process complaint, unless waived?": ("IDEA requires a resolution meeting within 15 days of receiving a parent's due process complaint, unless waived in writing or replaced by mediation.", {
  'A manifestation meeting': 'A manifestation determination follows a disciplinary change of placement.',
  'A transition meeting': 'Transition meetings are unrelated to due process timelines.',
  'A reevaluation': 'A reevaluation is unrelated to due process timelines.',
 }),
 'Which statement about intellectual disability levels is accurate?': ('Current models describe intellectual disability by the intensity of support a person needs, from intermittent to pervasive, based on adaptive behavior and not IQ alone.', {
  'Most students at a level need identical supports': 'Supports are individualized, even for students with similar levels.',
  'Levels are set by IQ score and nothing more': 'Levels are not set by IQ alone; adaptive behavior matters too.',
  "A student's level is fixed and stays the same": 'Support needs can change over time.',
 }),
 'A student with a learning disability uses text-to-speech for reading assignments. This is': ('Text-to-speech is assistive technology that gives a student with a learning disability access to grade-level text without changing the content.', {
  'a behavior plan': 'Text-to-speech is assistive technology, not a behavior plan.',
  'a modification of content': 'The content stays the same, so it is not a modification.',
  'cheating': "It is an approved support in the student's plan, not cheating.",
 }),
 'A student with epilepsy may need': ('A student with epilepsy may need a seizure action plan and staff trained in seizure first aid.', {
  'No plan, to avoid labeling her': 'A seizure plan is needed for safety; it is not about labeling.',
  'Removal from school for safety': 'Removal from school is not needed when a plan is in place.',
  'Special education automatically': 'Epilepsy does not automatically mean special education; many students need only a health or 504 plan.',
 }),
 'Which approach best supports students with ADHD during tests?': ('Students with ADHD do better on tests in a quiet setting, with breaks and with tests divided into shorter sections.', {
  'Crowded rooms': 'Crowded rooms add distractions.',
  'One long session': 'One long session strains attention; chunks help.',
  'No breaks': 'Breaks help students refocus.',
 }),
 "A teacher's behavior rating scale for a student yields a T-score of 70. The parent asks what that means. A T-score of 70 is": ('T-scores have a mean of 50 and an SD of 10. A T-score of 70 is two standard deviations above the mean, usually a clinically significant level on problem scales.', {
  "Average for the student's age": 'Average for age is about 50.',
  'One standard deviation below': 'One SD below the mean would be 40.',
  'The lowest possible score': 'T-scores can go well below 70; it is far from the lowest.',
 }),
 'A student with a specific learning disability in math may struggle most with': ('Students with a math learning disability often struggle with fact retrieval and number sense, such as place value.', {
  'Recognizing letters of the alphabet': 'Recognizing letters is a reading skill.',
  'Hearing spoken directions': 'Hearing spoken directions is a hearing skill.',
  'Walking up and down stairs': 'Walking stairs is a motor skill.',
 }),
 'Which practice best supports a student who uses a wheelchair in a science lab?': ('Accessible lab stations and materials within reach let a student who uses a wheelchair take full part in science labs.', {
  'No changes': 'Without changes, the lab may be physically inaccessible.',
  'Having the student watch': 'Watching does not let the student participate.',
  'Removing the student': 'Removing the student denies access.',
 }),
 'Which strategy best builds reading comprehension for students with language disorders?': ('Teaching text structure and vocabulary with visuals supports reading comprehension for students with language disorders.', {
  'Reading faster': 'Reading faster does not build comprehension.',
  'Skipping discussion': 'Discussion helps students process and understand text.',
  'Testing more': 'More testing does not teach comprehension.',
 }),
 'When a student with an IEP transfers within the same state, the new district must': ('When a student with an IEP transfers within the same state, the new district must provide services comparable to the old IEP until it adopts the old IEP or develops a new one.', {
  'stop services': 'Services must continue after a transfer.',
  'start a new evaluation before any services': 'Comparable services start right away; they do not wait for a new evaluation.',
  'ignore the IEP': 'The IEP cannot be ignored; comparable services are required.',
 }),
 "A teacher draws a line through ten weeks of a student's reading scores. The parent asks what the line means. Which describes a trend line on a progress graph?": ("A trend line shows the overall direction and rate of a student's progress across the data points.", {
  "The student's goal for the year": 'The goal for the year is shown by the aimline.',
  'The class average on each probe': 'A class average is not a trend line.',
  'The highest score so far': 'The highest score is a single point, not the trend.',
 }),
 'A student with a hearing loss in one ear (unilateral) may': ('A unilateral (one-ear) hearing loss makes it hard to hear in noise and to tell where sounds come from. Students may miss information in busy classrooms and benefit from preferential seating.', {
  'Hear perfectly in every setting': 'Listening in noise is often hard with one-sided hearing loss.',
  'Need braille for reading': 'Braille is for visual impairment, not hearing loss.',
  'Have no effects at school': 'Effects at school, such as missed information in noise, are common.',
 }),
 'Which practice best supports a student with a traumatic brain injury returning to school?': ('A student returning after a traumatic brain injury does best with a gradual return plan: reduced workload, rest breaks and close monitoring, adjusted as recovery continues.', {
  'No plan': 'Without a plan, the student may be overloaded and recovery may suffer.',
  'Full workload immediately': 'A full workload right away can worsen symptoms; a gradual return is safer.',
  'Removal from school': 'Removal from school is not needed; a gradual, supported return is better.',
 }),
 'Which is a measurable IEP goal?': ('A measurable goal states a condition (given a grade 3 passage), a behavior (read), a criterion (90 words correct per minute) and a time (by May).', {
  'The student will read better in class this year': '"Read better" has no measurable behavior or criterion.',
  'The student will enjoy reading more this year': '"Enjoy reading" is not observable or measurable.',
  'The student will try harder during reading time': '"Try harder" is not observable or measurable.',
 }),
 "Which describes 'state complaint' procedures under IDEA?": ("Under IDEA's state complaint procedures, any person or organization may file a signed, written complaint alleging a violation, and the state must investigate and resolve it, usually within 60 days.", {
  'Only teachers may file': 'Any person or organization may file, not only teachers.',
  'Only lawyers may file': 'A lawyer is not required to file a state complaint.',
  'There is no process': 'IDEA sets a state complaint process.',
 }),
 "Which practice best supports a special educator's professional growth?": ('Special educators grow by seeking training on evidence-based practices and reflecting on their teaching with colleagues.', {
  'Avoiding training': 'Avoiding training limits growth.',
  'Using outdated practices': 'Outdated practices may not reflect current evidence.',
  'Working alone': 'Collaboration and feedback support growth.',
 }),
 'Which practice best supports families at an IEP meeting?': ('Sharing drafts or data with families before an IEP meeting and inviting their input helps them prepare and take part as equal members.', {
  'Rushing the meeting': 'Rushing leaves no time for family input.',
  'Presenting a finished IEP to sign': 'Presenting a finished IEP to sign shuts families out of decisions.',
  'Using jargon': 'Jargon confuses families; plain language helps.',
 }),
 "Which describes 'cortical visual impairment' (CVI)?": ('Cortical (cerebral) visual impairment is vision loss caused by how the brain processes visual information, not by the eyes. It is a leading cause of visual impairment in children.', {
  'An eye infection that clears up': 'An eye infection that clears up is not CVI.',
  'Nearsightedness corrected with glasses': 'Nearsightedness is an eye problem corrected with glasses, not a brain-based impairment.',
  'Color blindness from birth': 'Color blindness is a different condition.',
 }),
 'Which practice best supports students with health needs during the school day?': ('Students with health needs are kept safe with an individualized health plan and staff trained to carry it out.', {
  'No plan': 'Without a plan, staff may not respond correctly.',
  'Sending them home often': 'Sending students home often removes them from instruction.',
  'Ignoring needs': 'Health needs must be met for the student to attend and learn.',
 }),
 "Which describes 'resilience' in children with disabilities?": ('Resilience is the ability to adapt and do well despite adversity. It can be built through supportive relationships, skills and success experiences.', {
  'Never facing any real challenges': 'Resilience involves facing challenges, not avoiding them.',
  'Avoiding hard situations': 'Avoiding hard situations does not build resilience.',
  'A trait fixed from birth': 'Resilience is not fixed; it can be fostered.',
 }),
 'Which practice best supports students with emotional needs in large classes?': ('In large classes, proactive check-ins and a calm-down plan help students with emotional needs before problems escalate.', {
  'Public correction': 'Public correction embarrasses students and can escalate behavior.',
  'Ignoring needs': 'Ignoring needs lets problems grow; proactive support helps.',
  'Removal for every incident': 'Removing the student for every incident costs instruction time.',
 }),
 "A teacher shares a student's test results with parents who are not familiar with school terms. Which practice best ensures the results are understood?": ('Parents understand test results best when educators use plain words, visuals and examples to explain them.', {
  'Raw data sent home with no notes': 'Raw data sent home without notes are confusing.',
  'Technical jargon from the report': 'Technical jargon confuses parents unfamiliar with school terms.',
  'No explanation of the scores': 'Scores without explanation leave parents guessing.',
 }),
 'Which statement about students with Down syndrome and health is accurate?': ('Many children with Down syndrome have health needs that need monitoring, such as heart conditions, thyroid issues or hearing and vision problems.', {
  'They have no special health needs': 'Many children with Down syndrome have health needs.',
  'They cannot attend regular school': 'Children with Down syndrome can and do attend regular schools.',
  'They all share the same health profile': 'Health profiles vary from child to child.',
 }),
 'Which describes the role of a physical therapist in schools?': ('School physical therapists support gross motor skills, mobility and physical access to the school environment.', {
  'Teaching math': "Teaching math is the teacher's role.",
  'Speech therapy': "Speech therapy is the speech-language pathologist's role.",
  'Counseling': "Counseling is the counselor's or psychologist's role.",
 }),
 "Which describes 'curriculum-based assessment'?": ("Curriculum-based assessment uses material from the student's own curriculum, so it links directly to what is being taught.", {
  'A national standardized test': "A national standardized test is not based on the student's curriculum.",
  'An IQ test': 'An IQ test measures cognitive ability, not curriculum learning.',
  'A personality test': 'A personality test measures traits, not curriculum learning.',
 }),
 'Before a student with a significant disability starts a job at a library, the teacher lists every skill the job needs. Which describes an ecological inventory?': ('An ecological inventory lists the skills needed to function in specific real settings, such as a library job. It is used to plan a functional curriculum.', {
  'A reading test': 'A reading test measures reading skills, not setting demands.',
  'A behavior intervention plan': 'A behavior intervention plan addresses behavior, not job skill demands.',
  'An IQ test': 'An IQ test measures cognitive ability, not setting demands.',
 }),
 'A teacher has students plan a budget for a class trip using real prices instead of a worksheet. Which describes authentic assessment?': ('Authentic assessment uses real-world tasks, such as planning a budget with real prices, so students show skills the way they would use them in life.', {
  'Multiple-choice items only': 'Multiple-choice items alone are not real-world tasks.',
  'Timed drills on facts': 'Timed drills on facts are not authentic tasks.',
  'IQ tests given once': 'IQ tests are not authentic assessments.',
 }),
 "Which describes 'least-to-most prompting'?": ('Least-to-most prompting starts with the least help, such as a gesture or verbal cue, and adds more only if the student needs it. It builds independence.', {
  'No prompts': 'Prompts are used and added as needed.',
  'Starting with full help': 'Starting with full help is most-to-least prompting.',
  'Random prompts': 'Prompts follow a planned hierarchy, not random order.',
 }),
 'Which practice best teaches functional math skills?': ('Functional math skills are best taught with real money and real situations, such as shopping, which support generalization.', {
  'Calculators only': 'Calculators alone do not give real practice with money.',
  'Abstract worksheets only': 'Abstract worksheets alone do not connect to real situations.',
  'No math': 'Functional math is an important life skill to teach.',
 }),
 "A report lists a student's score as 92, with a range of 87 to 97. The parent asks about the range. Which describes a confidence interval?": ("A confidence interval is a range likely to contain the student's true score, given measurement error. A score of 92 with a range of 87 to 97 should be read as that range.", {
  "The student's exact true score": 'Scores have error, so no single number is the exact true score.',
  'A percentile rank from norms': 'A percentile rank is a different derived score, not an interval.',
  'A letter grade for the course': 'A confidence interval is unrelated to course letter grades.',
 }),
 "Which describes 'sensory integration' needs?": ('Sensory integration (sensory processing) needs involve trouble processing and responding to sensory input, such as touch, sound or movement. Occupational therapists often address them.', {
  'A disorder of the eyes and vision': 'Sensory integration needs are not eye disorders.',
  'A disorder of hearing and ears': 'Sensory integration needs are not hearing disorders.',
  'A specific learning disability': 'Sensory integration needs are not a specific learning disability.',
 }),
 "Which describes 'independent practice'?": ('In independent practice, students apply the skill on their own after showing success during guided practice.', {
  'Teacher models': 'Teacher modeling is the "I do" step.',
  'Group discovery': 'Group discovery is a different approach.',
  'No practice': 'Independent practice is practice, so it cannot be "no practice."',
 }),
 "Which describes 'most-to-least prompting'?": ('Most-to-least prompting starts with full help, such as physical guidance, and fades to less help as the student succeeds. It is often used for new skills to reduce errors.', {
  'Random prompts': 'Prompts follow a planned hierarchy, not random order.',
  'Starting with no help': 'Starting with no help is least-to-most prompting.',
  'No prompts': 'Most-to-least starts with full help, not no prompts.',
 }),
 'A student with autism lines up toys and becomes upset when the order changes. This reflects': ('Lining up toys and being upset when the order changes reflect restricted, repetitive behavior and insistence on sameness, a core feature of autism.', {
  'A hearing loss in one ear': 'Nothing suggests hearing loss.',
  'A reading disability': 'Nothing suggests a reading disability.',
  'Typical play for any child': 'Strong distress when order changes goes beyond typical play.',
 }),
 'Which practice best supports spelling for students with dyslexia?': ('Students with dyslexia spell better when they are explicitly taught spelling patterns and morphology (prefixes, suffixes and roots).', {
  'Memorizing lists without patterns': 'Memorizing lists without patterns gives no tools for new words.',
  'Ignoring spelling': 'Spelling needs direct teaching.',
  'Copying words many times only': 'Copying words many times does not teach the patterns.',
 }),
 "Which describes 'test-retest reliability'?": ('Test-retest reliability is how consistent scores are when the same test is given at two different times.', {
  'Difficulty': 'Difficulty is a different property of a test.',
  'Consistency between raters': 'Consistency between raters is interrater reliability.',
  'Validity': 'Validity is whether a test measures what it claims, which is different.',
 }),
 'A teacher tests a student on short vowels until she masters them, then moves to a new test on long vowels. Which describes mastery measurement?': ('Mastery measurement tests one skill at a time, such as short vowels, until it is mastered, then moves to the next skill with a new test.', {
  'General outcome measurement': 'General outcome measurement tracks overall growth on the same kind of probe across the year.',
  'IQ testing': 'IQ testing measures cognitive ability, not skill mastery.',
  'Behavior rating': 'Behavior rating is unrelated to skill mastery.',
 }),
 'A student with a math disability counts on fingers for simple facts in fifth grade. This suggests': ('A fifth grader who still counts on fingers for simple facts has weak fact retrieval, common in math disabilities.', {
  'Laziness about memorizing': 'Weak retrieval is a learning difference, not laziness.',
  'A vision problem with numbers': 'Nothing suggests a vision problem.',
  'Giftedness in math reasoning': 'Counting for simple facts does not suggest giftedness.',
 }),
 "Which describes Section 504's definition of disability?": ('Section 504 defines disability as a physical or mental impairment that substantially limits one or more major life activities, such as learning, reading or breathing.', {
  'Any low grade': 'Low grades alone do not qualify a student.',
  'Only learning disabilities': 'The definition covers many conditions, not only learning disabilities.',
  'Only physical disabilities': 'The definition includes mental impairments, not only physical ones.',
 }),
 'Which practice best ensures high rates of student success during instruction?': ("Checking understanding often and reteaching quickly keeps students' success rates high during instruction.", {
  'Testing only at the end': 'Testing only at the end comes too late to fix errors.',
  'Moving on regardless': 'Moving on regardless leaves gaps.',
  'No checks': 'Without checks, the teacher cannot know who needs help.',
 }),
 'A teen with a learning disability avoids reading aloud in class. This most likely reflects': ('A teen with a learning disability who avoids reading aloud is most likely protecting himself from embarrassment and fear of failing in front of peers.', {
  'An inability to learn': 'He can learn; avoidance is about embarrassment, not inability.',
  'Defiance and nothing else': 'Seeing it only as defiance misreads the cause.',
  'A hearing loss': 'Nothing suggests hearing loss.',
 }),
 'Which practice best supports students with autism in the cafeteria?': ('A quieter seating option and a predictable routine reduce sensory load and stress for autistic students in the cafeteria.', {
  'Loud, crowded seating with no options': 'Loud, crowded seating with no options can overload the senses.',
  'Changing routines daily': 'Changing routines daily adds stress; predictability helps.',
  'No support': 'Without support, the cafeteria can be overwhelming.',
 }),
 'A student answers 34 of 50 items correctly on a test before any conversion. The psychologist calls this the raw score. Which describes a raw score?': ('A raw score is the number of items answered correctly before any conversion. It is then converted to derived scores for interpretation.', {
  'A percentile rank from the norms': 'A percentile rank is a derived score.',
  'A standard score with a mean of 100': 'A standard score is a derived score.',
  'A grade-equivalent score': 'A grade-equivalent score is a derived score.',
 }),
 'Which practice best supports phonics for a struggling reader?': ('Struggling readers benefit from systematic, explicit instruction in letter-sound patterns, part of structured literacy.', {
  'Guessing from pictures': 'Guessing from pictures skips decoding.',
  'Memorizing whole words only': 'Memorizing whole words does not teach patterns for new words.',
  'Skipping phonics': 'Phonics is essential for struggling readers.',
 }),
 'Which practice best supports students who are deaf in group discussions?': ("Deaf students follow group discussions best when one person speaks at a time and speakers' faces and the interpreter are visible.", {
  'Overlapping conversation': 'Overlapping conversation is impossible to follow through an interpreter or speechreading.',
  'Speaking with backs turned': 'Speakers with their backs turned cannot be seen.',
  'No interpreter': 'Students who use ASL may need an interpreter to take part.',
 }),
 "Which describes 'fine motor skills'?": ('Fine motor skills use small muscles, such as those used for writing, cutting and buttoning.', {
  'Running and jumping on the playground': 'Running and jumping are gross motor skills.',
  'Balance on one foot and nothing else': 'Balance on one foot is a gross motor skill.',
  'Making speech sounds clearly': 'Making speech sounds is an oral motor and speech skill.',
 }),
 "Which describes 'noncontingent reinforcement'?": ('Noncontingent reinforcement gives reinforcement on a schedule regardless of behavior, which reduces the motivation to get it through problem behavior.', {
  'Rewarding only good behavior': 'Rewarding only good behavior is contingent reinforcement.',
  'Punishment': 'Noncontingent reinforcement is reinforcement, not punishment.',
  'Removing rewards': 'It delivers rewards rather than removing them.',
 }),
 "Which describes 'behavior-specific praise'?": ('Behavior-specific praise names the exact behavior, such as "You started right away," which teaches students what to repeat.', {
  'Rewards only': 'Behavior-specific praise is verbal feedback, not a tangible reward.',
  "General praise like 'Good job'": 'General praise like "Good job" does not name the behavior.',
  'Criticism': 'It is praise, not criticism.',
 }),
 'Which practice best supports transition from high school for students with disabilities?': ('Students transition better when schools collaborate with vocational rehabilitation and adult service agencies before graduation, so services continue without gaps.', {
  'Waiting until after graduation': 'Waiting until after graduation creates gaps in support.',
  'No collaboration': 'Collaboration with agencies is needed for continuity.',
  'Only academic planning': 'Adult services matter as well as academic planning.',
 }),
 'Which practice best supports a student who elopes (runs away)?': ("For elopement, the team needs a safety plan with supervision, attention to triggers and a taught replacement behavior, based on the behavior's function.", {
  'Locking the student in a room': 'Locking a student in a room is unsafe seclusion.',
  'Ignoring it': 'Elopement is a safety risk and cannot be ignored.',
  'Punishing only': 'Punishment alone does not teach a replacement or keep the student safe.',
 }),
 "Which describes the IDEA principle of 'nondiscriminatory evaluation'?": ("IDEA's nondiscriminatory evaluation principle requires a variety of valid tools, not one measure, given in the child's native language or mode of communication and without racial or cultural bias.", {
  'A single standardized test given in English': 'A single standardized English test is not nondiscriminatory.',
  'English-language tests with extra time': 'Extra time does not fix language bias.',
  "The teacher's opinion of the child": "A teacher's opinion alone is not an adequate evaluation.",
 }),
 "Which describes 'comorbid anxiety' in students with learning disabilities?": ('Comorbid anxiety is anxiety occurring alongside a learning disability. Emotional needs often accompany learning disabilities.', {
  'A misdiagnosis of the disability': 'Comorbidity does not mean misdiagnosis.',
  'A strategy for reading': 'Comorbidity is not a reading strategy.',
  'Anxiety that replaces the disability': 'Both the anxiety and the disability exist; one does not replace the other.',
 }),
 "Which describes 'peer buddies' for students with severe disabilities?": ('Peer buddies are trained peers who support classmates with severe disabilities in social and academic participation, promoting inclusion.', {
  'Peers grading the student': 'Peers do not grade the student.',
  'Peers doing all the work': 'Peers support the student; they do not do the work for them.',
  'Peers supervising recess': 'Supervising recess is not the peer buddy role.',
 }),
 'Which statement about students with hearing loss and literacy is accurate?': ('Hearing loss can limit access to spoken language, which can slow reading development. Early language access, in sign or spoken language, supports literacy.', {
  'Hearing loss never affects reading': 'Hearing loss can affect reading.',
  'All deaf students read above grade level': "Deaf students' reading levels vary widely.",
  'Literacy cannot develop with hearing loss': 'Literacy can and does develop with hearing loss.',
 }),
 'Which practice best supports students with disabilities learning to use public transit?': ('Learning to use public transit is best taught through community-based instruction on the real routes, with gradual steps toward independence.', {
  'Parents only': 'Schools can and should teach this skill, not only parents.',
  'Classroom worksheets only': 'Worksheets alone do not provide real practice.',
  'No instruction': 'Students need instruction to use transit safely.',
 }),
 'Which practice best supports students with disabilities in testing environments?': ('Students with disabilities should receive the accommodations listed in their IEP consistently in testing environments.', {
  'Providing them only sometimes': 'Accommodations must be provided consistently, not only sometimes.',
  'Ignoring them': 'IEP accommodations are required.',
  'Adding unlisted modifications': 'Only IEP-listed, allowed supports apply; unlisted modifications can invalidate results.',
 }),
 "Which practice best supports students' working memory?": ('Working memory holds only a little information at once. Breaking information into chunks and adding visual supports, such as written steps, lowers the load.', {
  'No notes': 'Notes and written steps support working memory; removing them adds load.',
  'Long oral directions': 'Long oral directions overload working memory; short steps work better.',
  'Faster pace': 'A faster pace adds load and leaves less time to process.',
 }),
 "A student's IEP has a goal to reduce calling out in class. The teacher wants to track progress well. Which practice best monitors progress on a behavior goal?": ('Progress on a behavior goal is best monitored with frequent data, such as daily counts of calling out, graphed so the team can see trends and adjust.', {
  'An annual review only': 'An annual review alone is too rare to guide changes during the year.',
  "The teacher's memory": 'Memory is unreliable; IEP progress must be measured with data.',
  'No data collected': 'IDEA requires the IEP to say how progress will be measured.',
 }),
 'Which practice best supports students with disabilities in high school credit courses?': ('Students with disabilities succeed in high school credit courses with accommodations, co-teaching and study skills support, so they can earn the same credits.', {
  'Removing them from credit courses': 'Removing students from credit courses limits their diploma options and access.',
  'No supports': 'Without supports, many students cannot access the course.',
  'Lower credit only': 'Students with disabilities can earn full credit with the right supports.',
 }),
 "Which describes 'theory of mind'?": ("Theory of mind is understanding that other people have thoughts, beliefs and feelings different from one's own. Many autistic students find this hard and benefit from explicit teaching.", {
  'A math concept like place value': 'Place value is a math concept, not theory of mind.',
  'A physical skill like balance': 'Balance is a physical skill, not theory of mind.',
  'A reading skill like decoding': 'Decoding is a reading skill, not theory of mind.',
 }),
 "Which describes 'evidence-based practice' in special education?": ('An evidence-based practice is supported by rigorous research showing positive student outcomes, such as studies with control groups that were repeated.', {
  'A new practice': 'Being new does not mean a practice has research support.',
  'A popular practice': 'Popularity does not show that a practice works.',
  "A teacher's favorite": "A teacher's preference is not research evidence.",
 }),
 "A test report says the student's score is compared with a national sample of 2,000 children her age. Which describes this norm group?": ("A norm group is the representative sample whose scores are used for comparison. A student's standard score and percentile come from comparing her score with this group.", {
  "The teacher's students": "The teacher's own students are not a national norm group.",
  'Gifted students only': 'A norm group represents the general population, not gifted students only.',
  "The student's class": "The student's class is too small and local to be a norm group.",
 }),
 'Which statement about conduct disorder is accurate?': ("Conduct disorder is a repeated pattern of violating others' rights or major age-appropriate rules, such as aggression, destruction of property or theft.", {
  'It is caused by a low IQ': 'Conduct disorder is not caused by low IQ.',
  'It is the same thing as ADHD': 'ADHD is a separate condition, though the two can occur together.',
  'It is a learning disability': 'Conduct disorder is a behavior disorder, not a learning disability.',
 }),
 "Which describes 'guided practice'?": ('In guided practice, students try the skill with teacher support and immediate feedback ("we do") before working alone.', {
  'Students work alone': 'Working alone is independent practice, which comes later.',
  'Teacher works alone': 'The teacher working alone is modeling ("I do").',
  'Testing': 'Testing is assessment, not guided practice.',
 }),
 'Which characteristic is associated with Williams syndrome?': ('Williams syndrome often brings strong social interest and verbal strengths along with weak visual-spatial skills.', {
  'Little interest in other people': 'People with Williams syndrome are usually very interested in others.',
  'Strong visual-spatial skills': 'Visual-spatial skills are usually a weakness, not a strength.',
  'Hearing loss in every case': 'Hearing loss is not present in every case; many are sensitive to sound.',
 }),
 'A teacher makes a quick five-question quiz to check what her students learned today. Which describes informal assessment?': ('Informal assessment includes teacher-made checks such as quizzes, exit tickets and observations. It is used to guide daily teaching.', {
  'Standardized tests only': 'Standardized tests are formal assessments.',
  'IQ tests': 'IQ tests are formal, standardized assessments.',
  'State tests': 'State tests are formal, standardized assessments.',
 }),
 'A school wants to make sure its students with disabilities are assessed fairly on state and classroom tests. Which practice best supports fair assessment?': ('Fair assessment gives students the accommodations in their IEPs and uses more than one measure before making decisions.', {
  'Relying on one test score for decisions': 'One score alone can be misleading; decisions need multiple measures.',
  'Removing accommodations so tests are equal': 'Removing needed accommodations blocks students from showing what they know.',
  'Lowering standards for the whole class': 'Lowering standards for everyone is not fair assessment.',
 }),
 'A kindergarten teacher is planning the day for five-year-olds, several with developmental delays. Which plan best reflects child development?': ('Developmentally appropriate practice for five-year-olds balances play-based learning with short, explicit teaching of early skills.', {
  'Hours of worksheets at desks': 'Hours of desk worksheets do not fit how young children learn.',
  'No structure, so children explore freely': 'With no structure, children with delays miss needed explicit teaching.',
  'Long lectures to cover the standards': "Long lectures exceed young children's attention spans.",
 }),
 "Which describes the IEP 'present levels' statement?": ("The present levels statement (PLAAFP) describes the student's current academic and functional performance and how the disability affects progress in the general curriculum. Goals are built from it.", {
  'A list of goals': 'Goals come after present levels and are based on them.',
  'A placement': 'Placement is a separate team decision.',
  'A schedule': 'A schedule is not part of present levels.',
 }),
 'A district finds that its kindergarten screener scores closely match third-grade reading results. Which describes this predictive validity?': ('Predictive validity is how well scores predict a later outcome, such as a kindergarten screener predicting third-grade reading.', {
  'Consistency of scores over time': 'Consistency over time is test-retest reliability.',
  'Coverage of content': 'Coverage of content is content validity.',
  'Length of the test': 'Test length is not a type of validity.',
 }),
 'A parent sees that her son scored at the 60th percentile and asks what it means. Which describes a percentile rank?': ('A percentile rank shows the percentage of the norm group scoring at or below the student. The 60th percentile means the student scored as well as or better than 60% of the norm group.', {
  'Percent of items correct': 'Percent correct is a different measure from percentile rank.',
  'Grade level of the work': 'Grade level is a grade-equivalent score, not a percentile.',
  'The raw score earned': 'The raw score is the number correct before conversion.',
 }),
 'Which statement about dyslexia is accurate?': ('Dyslexia is a language-based learning disability affecting accurate, fluent word reading and spelling. Structured literacy instruction helps.', {
  'It means seeing letters backward': 'Seeing letters backward is a myth; dyslexia is about sounds and print.',
  'It is caused by low intelligence': 'Dyslexia occurs at all intelligence levels.',
  'Instruction cannot help it': 'Explicit, structured instruction helps students with dyslexia.',
 }),
 'Which is an early warning sign of a language disorder in a preschooler?': ('A small vocabulary for age, along with trouble understanding or combining words, is an early warning sign of a language disorder in a preschooler and warrants evaluation.', {
  'Asking many questions': 'Asking many questions is typical for preschoolers.',
  'Enjoying songs and rhymes': 'Enjoying songs and rhymes is typical and supports language.',
  'An interest in books': 'An interest in books is typical and positive.',
 }),
 'Which practice best supports students with intellectual disability in general education science?': ('Students with intellectual disability can take part in general education science through modified objectives tied to the same unit, with hands-on activities.', {
  'Separate unrelated activities': "Unrelated activities separate the student from the class's learning.",
  'No participation': 'Students with ID should participate in the class.',
  'Only watching': 'Hands-on work is better than only watching.',
 }),
 'A teacher gives a student the same type of one-minute reading probe every week all year to track overall growth. Which describes general outcome measurement?': ('General outcome measurement gives the same type of probe, such as a one-minute reading probe, across the year to track overall growth.', {
  'Skill-by-skill mastery tests': 'Skill-by-skill mastery tests are mastery measurement.',
  'IQ tests given each year': 'IQ tests are not used for ongoing progress monitoring.',
  'Annual state tests': 'Annual state tests are too rare to track growth during the year.',
 }),
 'Which practice best supports students with ADHD during independent work?': ('Students with ADHD work best in short work periods with movement breaks, which help sustain attention.', {
  'Long periods with no breaks': 'Long periods without breaks are hard for students with ADHD.',
  'No structure': 'Clear structure helps students with ADHD stay on task.',
  'More work': 'More work does not help attention; chunked tasks do.',
 }),
 'Which practice best supports communication with paraprofessionals?': ('Regular meetings and written schedules of duties help paraprofessionals know exactly what to do and how.', {
  'No communication': 'Without communication, paraprofessionals cannot support students well.',
  'Assuming they know': 'Duties should be made clear, not assumed.',
  'Only email': 'Email alone is not enough; regular meetings help.',
 }),
 'Which statement about attribution retraining is accurate?': ('Attribution retraining teaches students to link success to effort and strategy use, which builds persistence.', {
  'Focusing only on luck': 'Focusing on luck undercuts the goal.',
  'Avoiding feedback on work': 'Feedback on work is part of the method.',
  'Blaming students for failure': 'Blaming students for failure is not the method.',
 }),
 'A first grader confuses b and d when reading and writing. By itself, this most likely indicates': ('Letter reversals such as b and d are common in early readers and often fade. By themselves they do not diagnose dyslexia.', {
  'A vision disorder': 'Reversals are not a sign of a vision disorder.',
  'An intellectual disability': 'Reversals do not indicate an intellectual disability.',
  'A sure sign of dyslexia': 'Reversals alone are not a sure sign of dyslexia.',
 }),
 'A psychologist gives a test with set directions, timing and national norms. Which describes this kind of formal assessment?': ('Formal assessments are standardized tests with set directions, timing, scoring and norms, so scores can be compared.', {
  'Observation during group work': 'Observation during group work is informal assessment.',
  'Exit tickets at the end of class': 'Exit tickets are informal assessment.',
  'A conversation with the student': 'A conversation with the student is informal assessment.',
 }),
 'Which practice best supports collaboration with general educators about accommodations?': ("General educators use accommodations best when given a short, clear summary of each student's accommodations and regular check-ins.", {
  'No communication': 'Without communication, accommodations may not be provided.',
  'Assuming they read the full IEP': 'Many teachers do not read the full IEP; a summary helps.',
  'Emailing once a year': 'Once a year is too rare; ongoing check-ins help.',
 }),
 'A reading specialist notes that a student often reads "house" as "horse" and "where" as "when." Which describes error analysis in reading?': ('Error analysis in reading looks for patterns in a student\'s errors, such as reading "house" as "horse," to decide what to teach.', {
  'Counting correct words only': 'Counting correct words misses the pattern of errors.',
  'Timing the reading': 'Timing the reading measures fluency, not error patterns.',
  'Grading the passage': 'Grading a passage does not analyze errors.',
 }),
 "Which describes 'visual supports'?": ('Visual supports are pictures, schedules and charts that help students understand expectations and follow routines.', {
  'Videos only': 'Visual supports include many tools, not only videos.',
  'Eye exams': 'Eye exams test vision; they are not supports.',
  'Posters with no purpose': 'Visual supports serve a teaching purpose.',
 }),
 "A fifth grader is failing math, and the teacher needs to know exactly which skills are missing. Which assessment best identifies a student's math skill gaps?": ('A diagnostic math assessment with error analysis shows exactly which skills are missing and why.', {
  'A reading test from the fall': 'A reading test does not measure math skills.',
  'A behavior checklist from class': 'A behavior checklist does not measure math skills.',
  'An IQ test given once': 'An IQ test does not identify specific skill gaps.',
 }),
 "Which describes 'predetermination'?": ("Predetermination is deciding placement or services before the IEP meeting without real parent input. It violates parents' right to take part.", {
  'Planning ahead with data': 'Planning ahead with data is allowed, if the team stays open to input.',
  'Sharing drafts': 'Sharing drafts is allowed and helps parents prepare.',
  'Collecting data': 'Collecting data is allowed and expected.',
 }),
 'Which practice best supports students who struggle with homework?': ('Students who struggle with homework do better with clear instructions, manageable amounts and checking that they understand before they leave.', {
  'Unclear tasks': 'Unclear tasks lead to confusion and unfinished work.',
  'More homework': 'More homework adds burden without more learning.',
  'No feedback': 'Feedback shows students what to fix.',
 }),
 'Which practice best supports students who use AAC during class discussions?': ('Students who use AAC take part in discussions best when topic vocabulary is pre-programmed and they get time to compose responses.', {
  'Removing the device': "The AAC device is the student's voice and must stay available.",
  'Rushing responses': 'Rushing leaves no time to compose a message.',
  'Skipping the student': 'Skipping the student excludes them; include them with time and supports.',
 }),
 'Which practice best supports postsecondary readiness for students with disabilities?': ('Students with disabilities prepare for college by learning self-advocacy and how to use college disability services, where they must ask for accommodations themselves.', {
  'Making all decisions for them': 'Students need to practice making decisions themselves.',
  'Waiting until graduation': 'Transition planning must start by age 16, not at graduation.',
  'No planning': 'IDEA requires transition planning.',
 }),
 'Two teachers score the same essays using a rubric and compare their scores. Which describes interrater reliability?': ('Interrater reliability is how closely two or more scorers agree when scoring the same work.', {
  'Consistency over time': 'Consistency over time is test-retest reliability.',
  'Validity of scores': 'Validity is a different concept from reliability.',
  'Length of the test': 'Test length is not a type of reliability.',
 }),
 'Which practice best supports generalization of social skills?': ('Social skills generalize when students practice them in real settings, such as lunch or recess, with prompts and feedback.', {
  'Worksheets': 'Worksheets alone do not provide real practice.',
  'Practicing only in the therapy room': 'Practicing only in the therapy room limits transfer.',
  'Lectures': 'Lectures do not give the practice students need.',
 }),
 'Which statement about students with disabilities and bullying is accurate?': ('Students with disabilities face a higher risk of bullying. Schools must respond to disability-based harassment.', {
  'They are rarely bullied': 'Students with disabilities are bullied more, not less.',
  'Bullying never affects them': 'Bullying harms students with disabilities.',
  'They should handle it alone': 'Adults must act; students should not handle it alone.',
 }),
 "Which describes 'supported employment'?": ('Supported employment is paid work in a regular community job with ongoing support, such as a job coach.', {
  'Sheltered workshops only': 'Sheltered workshops are segregated, unlike supported employment.',
  'Unpaid work only': 'Supported employment is paid work.',
  'No support': 'Ongoing support is part of supported employment.',
 }),
 "Which practice best supports students' reading comprehension of informational texts?": ('Teaching text structures, such as cause-effect and compare-contrast, helps students organize and understand informational texts.', {
  'Memorizing facts': 'Memorizing facts does not build comprehension skills.',
  'Reading only fiction': 'Informational text needs its own practice.',
  'Skipping texts': 'Students need access to informational texts.',
 }),
 'Which practice best supports a student with emotional disturbance during a crisis?': ('In a crisis, staff stay calm, give space and follow the crisis plan to de-escalate. Restraint is used only for imminent danger.', {
  'Raising your voice': 'Raising your voice tends to escalate the crisis.',
  'Arguing': 'Arguing tends to escalate the crisis.',
  'Physical restraint first': 'Restraint is a last resort, never the first step.',
 }),
 "Which describes 'cognitive load'?": ('Cognitive load is the mental effort used in working memory. Teachers reduce it with clear steps and chunking.', {
  "A student's physical strength": 'Physical strength is unrelated to cognitive load.',
  "A student's IQ score on a test": 'An IQ score is not cognitive load.',
  "A student's reading speed": 'Reading speed is not cognitive load.',
 }),
 'A kindergarten teacher suspects a student has trouble hearing the sounds in words. Which assessment best identifies phonological awareness weaknesses?': ('Phonological awareness is assessed with oral tasks, such as blending and segmenting sounds, that show whether a student can hear the sounds in words.', {
  'A written spelling test': 'A written spelling test involves print, so it does not test phonological awareness directly.',
  'A math facts test': 'A math facts test does not measure phonological skills.',
  'A vision screening': 'A vision screening does not measure phonological skills.',
 }),
 'A team assesses how well a student with an intellectual disability dresses, communicates and gets around the community. Which describes adaptive behavior assessment?': ('Adaptive behavior assessment measures everyday skills such as communication, self-care and community use. It is required, along with IQ, for intellectual disability eligibility.', {
  'Measuring IQ and nothing else': 'IQ alone is not adaptive behavior.',
  'Measuring reading achievement': 'Reading achievement is not adaptive behavior.',
  'Measuring math achievement': 'Math achievement is not adaptive behavior.',
 }),
 "Which describes a 'draft IEP' presented at a meeting?": ('A draft IEP is a proposal open to discussion and changes. The team, including parents, makes the final decisions.', {
  'A final document': 'A draft is not final; it can change at the meeting.',
  'A legal contract already signed': 'A draft has not been agreed to or signed.',
  'A placement decision': 'The team decides placement at the meeting.',
 }),
 'Which practice best supports reading fluency for a student with a learning disability?': ('Repeated reading with feedback and modeled reading builds fluency for students with learning disabilities.', {
  'Avoiding oral reading': 'Avoiding oral reading removes practice; guided oral reading builds fluency.',
  'Silent reading only': 'Silent reading alone gives no modeling or feedback.',
  'Timed tests only': 'Timed tests measure fluency but do not teach it.',
 }),
 'Which statement about multilingual students with disabilities is accurate?': ('Multilingual students with disabilities can learn two languages, and bilingualism does not cause disability. Families should keep using the home language.', {
  'They should use only English at home and school': 'Research does not support English-only for these students.',
  'Bilingualism causes language disorders': 'Bilingualism does not cause language disorders.',
  'They cannot learn more than one language': 'Students with disabilities can learn more than one language.',
 }),
 'Which practice best supports professional ethics in special education?': ("Professional ethics in special education means following the CEC Code of Ethics and advocating for students' needs.", {
  'Ignoring ethics': 'Ignoring ethics harms students and the profession.',
  'Prioritizing convenience': "Students' needs come before convenience.",
  'Avoiding families': 'Families are partners, not people to avoid.',
 }),
 'Which practice best supports students who struggle with transitions between classes?': ('Transition cues, checklists and practice help students move between classes with less stress.', {
  'No warning': 'No warning makes transitions harder.',
  'Punishment': 'Punishment does not teach the routine.',
  'Longer transitions without structure': 'More time without structure does not help.',
 }),
 'A child with cerebral palsy has difficulty with speech. This is most likely': ("Cerebral palsy can affect the muscles used for speech, causing a motor speech difficulty. Speech problems do not show the child's intelligence.", {
  'A hearing problem': 'Nothing suggests hearing loss.',
  'A behavior problem': 'Speech difficulty from CP is not a behavior problem.',
  'A sign of low intelligence': 'Speech difficulty does not imply low intelligence.',
 }),
 'A student frequently daydreams and misses instructions but is not hyperactive. This pattern fits': ('A student who daydreams and misses instructions without hyperactivity fits ADHD, predominantly inattentive presentation.', {
  'Conduct disorder': 'Conduct disorder involves violating rules and rights, not daydreaming.',
  'An intellectual disability': 'Nothing suggests intellectual disability.',
  'Autism in every case': 'Nothing suggests autism.',
 }),
 "Which describes 'specific language impairment' (developmental language disorder)?": ('Developmental language disorder is lasting trouble learning and using language that is not explained by hearing loss or another condition.', {
  'A short delay that clears up on its own': 'DLD persists; it is not a short delay.',
  'A reading disorder and nothing else': 'DLD affects language broadly, not reading alone.',
  'A speech sound disorder and nothing else': 'DLD is a language disorder, not only a speech sound disorder.',
 }),
 "Which describes 'apraxia of speech' in children?": ('Childhood apraxia of speech is trouble planning and coordinating the movements for speech, not muscle weakness.', {
  'Muscle weakness only': 'Muscle weakness is dysarthria.',
  'A loss of hearing': 'Apraxia is not hearing loss.',
  'A comprehension problem': 'Apraxia is a motor planning problem, not a comprehension problem.',
 }),
 'Which must an IEP include about participation with nondisabled peers?': ('The IEP must explain the extent, if any, to which the child will not participate with nondisabled peers in general classes and other activities. This keeps the least restrictive environment in view.', {
  "The student's report card grades in each general class": 'Report card grades are not part of this IEP requirement.',
  'The plan for lunch and recess with nondisabled classmates': 'Lunch and recess are only part of it; the statement covers general classes and all activities.',
  'The school sports teams and clubs the student may join': 'Sports and clubs are only part of it; the statement covers general classes first.',
 }),
 "Which describes 'adolescent identity development' (Erikson)?": ("Erikson's adolescent stage is identity versus role confusion: teens explore who they are, their values and their future roles.", {
  'Learning to walk': 'Learning to walk belongs to early childhood development, not adolescent identity.',
  'Trust versus mistrust': "Trust versus mistrust is Erikson's infancy stage.",
  'Learning to read': "Learning to read is not one of Erikson's psychosocial stages.",
 }),
 "Which describes 'curriculum-based measurement' use in instruction?": ('Curriculum-based measurement uses brief, frequent probes, often weekly, to monitor progress and tell the teacher when to adjust instruction.', {
  'Annual tests': 'Annual tests are too rare; CBM is given often.',
  'IQ tests': 'IQ tests measure ability, while CBM measures academic skills.',
  'Behavior ratings': 'Behavior ratings measure behavior, while CBM measures academic skills.',
 }),
 'Which describes the role of an occupational therapist?': ('Occupational therapists support fine motor, sensory processing and daily living skills, such as handwriting, using tools and self-care, so students can take part in school.', {
  'Teaching reading': "Teaching reading is the teacher's role.",
  'Diagnosing hearing loss': "Diagnosing hearing loss is the audiologist's role.",
  'Grading tests': "Grading tests is the teacher's role.",
 }),
 'Which practice best supports advocacy for inclusive practices?': ('Advocates for inclusion persuade leaders best by sharing data on student outcomes along with real success stories.', {
  'Waiting': 'Waiting changes nothing; advocacy is active.',
  'Complaining': 'Complaints without evidence rarely change policy; data persuade.',
  'Avoiding discussion': 'Advocacy requires open discussion with decision makers.',
 }),
 "Which describes 'summary of performance'?": ('IDEA requires a summary of performance for students leaving special education by graduating with a regular diploma or aging out. It summarizes achievement and functional performance and gives recommendations for postsecondary goals.', {
  'An IEP': 'The summary is given when IEP services end; it is not an IEP.',
  'A report card': 'A report card shows grades; the summary covers achievement, functioning and recommendations.',
  'A behavior plan': 'A behavior plan addresses behavior; the summary is an exit document.',
 }),
 "Which describes 'learned helplessness' in students with disabilities?": ('Learned helplessness is giving up quickly after failure because the student believes effort will not matter. Repeated failure can teach this passivity, and success experiences help undo it.', {
  'Asking for help in a fitting way': 'Asking for help appropriately is a healthy skill.',
  "Working well on one's own": 'Working well independently is the opposite of helplessness.',
  'Showing high persistence': 'High persistence is the opposite of learned helplessness.',
 }),
 'Which characteristic is common in students with executive function weaknesses?': ('Executive functions include starting, planning and organizing tasks. Students with weaknesses often have trouble getting started and keeping materials in order.', {
  'Difficulty hearing': 'Hearing is a sensory function, not an executive function.',
  'Difficulty seeing colors': 'Color vision is a sensory function, not an executive function.',
  'Strong organization': 'Strong organization is the opposite of an executive function weakness.',
 }),
 'Which is an antecedent strategy?': ('Antecedent strategies change what happens before a behavior. Offering a choice of task order gives students some control and reduces resistance before it starts.', {
  'Time-out': 'Time-out is a consequence that comes after the behavior.',
  'Losing recess': 'Losing recess is a consequence that comes after the behavior.',
  'Calling parents after the behavior': 'Calling parents after the behavior is a consequence.',
 }),
 'Which is an example of multisensory instruction?': ('Multisensory instruction links seeing, hearing, saying and touching, such as saying sounds while tracing letters and building words with tiles. It is central to structured literacy.', {
  'Listening only': 'Listening uses only one channel.',
  'Reading silently': 'Reading silently uses only one channel.',
  'Watching a video': 'Watching a video involves no hands-on or spoken practice.',
 }),
 "Which describes 'antecedent strategies'?": ('Antecedent strategies are changes made before a behavior occurs, such as adjusting tasks or seating, to prevent it.', {
  'Consequences after behavior': 'Consequences come after the behavior.',
  'Punishment': 'Punishment is a consequence that comes after the behavior.',
  'Ignoring behavior': 'Planned ignoring is extinction, a consequence strategy.',
 }),
 'Which practice best supports students with dysgraphia?': ('Students with dysgraphia show learning more fully with keyboarding, speech-to-text and less copying, which bypass the handwriting barrier.', {
  'More handwriting drills only': 'More handwriting drills alone do not remove the barrier.',
  'Removing writing': 'Students still need to write; tools change how they write.',
  'Grading neatness': 'Grading neatness penalizes the disability, not the learning.',
 }),
 "Which describes 'related services'?": ('Related services, such as speech-language therapy, occupational therapy, counseling and transportation, help a student benefit from special education.', {
  'General education classes': 'General education classes are a placement, not a related service.',
  'Transportation for field trips only': 'Transportation is a related service in general, not only for field trips.',
  'Sports': 'Sports are not a related service.',
 }),
 'Which statement about students with ADHD and medication is accurate?': ('Decisions about ADHD medication belong to families and doctors. Under IDEA, schools cannot require medication as a condition of attending, being evaluated or receiving services.', {
  'Teachers may recommend doses': "Recommending doses is a medical decision, not a teacher's role.",
  'Schools may require medication': 'IDEA forbids schools from requiring medication.',
  'Medication cures ADHD': 'Medication can ease symptoms, but it does not cure ADHD.',
 }),
 'Which characteristic is common in students with intellectual disability?': ('Students with intellectual disability often have trouble generalizing skills to new settings, so teachers plan practice in many real settings.', {
  'Advanced abstract reasoning': 'Abstract reasoning is usually a challenge, not a strength.',
  'No need for repetition': 'Repetition and practice help these students learn.',
  'Strong independent learning': 'Students usually need explicit support rather than learning on their own.',
 }),
 'A team is writing the transition section of an IEP for a 16-year-old. They need data on her interests and skills. Which practice best informs the transition section?': ('IDEA requires postsecondary goals based on age-appropriate transition assessments of training, education, employment and, where needed, independent living.', {
  'Her grades from core academic classes': 'Grades alone do not show interests and transition skills.',
  'Her IQ scores from last evaluation': 'IQ scores alone do not show interests or job skills.',
  "Her parents' wishes for her future": "Parents' wishes are valuable input, but the plan must rest on transition assessment and the student's own preferences.",
 }),
 "A student's progress-monitoring trend line is steeper than the aim line. The team should consider": ('When the trend line is steeper than the aim line, the student is progressing faster than expected, so the team should consider raising the goal.', {
  'lowering the goal': 'Lowering the goal makes no sense when progress is faster than expected.',
  'stopping instruction': 'Instruction is working and should continue.',
  'changing nothing ever': 'Strong progress is a reason to revisit the goal, not to ignore the data.',
 }),
 'Which resource identifies evidence-based practices for students with autism?': ('The National Clearinghouse on Autism Evidence and Practice systematically reviews research to identify evidence-based practices for autism.', {
  'Personal blogs': 'Personal blogs are not reviewed research.',
  'Social media': 'Social media posts are not reviewed research.',
  'Advertisements': 'Advertisements are designed to sell and are biased.',
 }),
 "A student's outbursts are disrupting his learning and his classmates'. The team must decide if he needs a behavior intervention plan. Which practice best decides this?": ('A functional behavior assessment shows what drives the behavior and how much it affects learning. That data guides the decision to write a behavior intervention plan.', {
  "A parent's request alone": "A parent's request matters, but the decision should rest on data.",
  "A teacher's frustration": 'Frustration is not data.',
  'A single incident': 'A single incident does not show a pattern.',
 }),
 'Which describes the role of a school psychologist on the team?': ('School psychologists conduct and interpret evaluations and support behavior and mental health, consulting with teachers and families.', {
  'Transporting students': 'Transporting students is not their role.',
  'Teaching all classes': "Teaching classes is the teacher's role.",
  'Writing the budget': "Writing the budget is an administrator's role.",
 }),
 'Which practice best supports a student with a visual impairment in the classroom?': ('Students with visual impairments move independently in a classroom with a consistent arrangement, orientation to the space and materials in accessible formats such as large print or braille.', {
  'Frequent unannounced rearranging': 'Unannounced rearranging creates hazards and confusion.',
  'Small print': 'Small print is hard to see; accessible formats are needed.',
  'No orientation': 'Orientation to the room is needed for safe, independent movement.',
 }),
 "Which describes 'gross motor skills'?": ('Gross motor skills use the large muscles of the arms, legs and trunk, as in throwing, running and jumping.', {
  'Writing letters neatly': 'Writing letters is a fine motor skill.',
  'Cutting with scissors': 'Cutting with scissors is a fine motor skill.',
  'Typing on a keyboard': 'Typing is a fine motor skill.',
 }),
 'Which practice best supports students with disabilities in writing research reports?': ('Research reports are complex, so breaking them into steps with checklists and models helps students with disabilities succeed.', {
  'Only a due date': 'A due date alone gives no guidance.',
  'Assigning it all at once': 'Assigning everything at once overwhelms students; steps help.',
  'No support': 'Students need supports for complex tasks.',
 }),
 "Which describes 'supplementary aids and services'?": ('Supplementary aids and services are supports in general education settings, such as a note-taker or assistive technology, that let students be educated with nondisabled peers.', {
  'Lunch services': 'Lunch services are not what the term means.',
  'Separate school placement': 'They support general education, not separate school placement.',
  'Homework help at home': 'They are provided at school, not as homework help at home.',
 }),
 'A behavior analyst briefly changes conditions, such as adding demands or removing attention, to see what keeps a behavior going. Which describes a functional analysis compared with an FBA?': ("A functional analysis tests a behavior's function by systematically changing conditions. A broader FBA may rely on interviews and observations instead.", {
  'It is identical to an FBA': 'An FA is one, more controlled, part of the FBA toolkit, not identical to it.',
  'It is a type of reading test': 'It is a behavior procedure, not a reading test.',
  'It uses only interviews': 'It changes conditions; interviews alone are descriptive assessment.',
 }),
 "A psychologist tells a parent that her son's score could vary by a few points if he took the test again. Which describes standard error of measurement?": ('The standard error of measurement estimates how much a score would vary on retesting because of measurement error. It is used to build a range around the score.', {
  'The average score of the group': 'The average score is the mean.',
  'The highest score on the test': 'The highest score is not the SEM.',
  'The number of items on the test': 'The number of items is not the SEM.',
 }),
 'A school must decide which reading intervention group a struggling fourth grader should join. Which assessment best informs placement?': ('A diagnostic reading assessment shows which skills are missing, such as decoding or fluency, so the student can join the group that targets those needs.', {
  "The student's current grade level": 'Grade level alone does not show which skills are missing.',
  'Behavior ratings from the teacher': 'Behavior ratings do not measure reading skills.',
  "The student's age and birthday": 'Age is not data about reading skills.',
 }),
 "Which describes 'self-regulation' in children?": ("Self-regulation is managing one's own feelings, attention and behavior. It develops with adult support and practice.", {
  "Obeying others' commands only": 'Obeying commands is outside control, not self-regulation.',
  'Avoiding hard tasks when possible': "Avoiding hard tasks is not managing one's behavior.",
  'Physical growth over childhood': 'Physical growth is unrelated to self-regulation.',
 }),
 'Which statement about early childhood brain development is accurate?': ('Early experiences, such as relationships and language exposure, shape brain development, which continues well beyond the early years.', {
  'Experiences have no effect': 'Experiences strongly affect brain development.',
  'Development stops at age 3': 'Development continues after age 3, through adolescence and beyond.',
  'The brain is fully formed at birth': 'The brain keeps developing long after birth.',
 }),
 'Which describes FAPE?': ("FAPE is a free appropriate public education designed to meet the student's unique needs through an IEP. Endrew F. (2017) says the IEP must enable appropriate progress in light of the child's circumstances.", {
  'Private school tuition for all': 'Private tuition is not required when the district offers FAPE.',
  'The best possible education': 'The Rowley case rejected a "best possible" standard.',
  'Education only in general classes': 'IDEA requires a continuum of placements, not general classes only.',
 }),
 "A teacher looks at a student's spelling errors and finds he writes 'cat' for 'cart' and 'bid' for 'bird.' What should the teacher do next?": ('Both errors drop the r in an r-controlled vowel (car-t, bir-d), so the teacher should teach r-controlled vowel patterns directly.', {
  'Give a general spelling list': 'A general list does not target the pattern in his errors.',
  'Ignore the errors for now': 'Ignoring the errors misses a clear pattern to teach.',
  'Lower his grade with no change': 'A lower grade without teaching does not fix the skill.',
 }),
 'A 3-year-old with a developmental delay is not yet using two-word phrases. Which comparison helps the team most?': ("Comparing the child's skills with typical milestones shows how far development differs. Most children use two-word phrases by about age 2, so the team can set language goals.", {
  'Ignore milestones since all kids differ': 'Children vary, but milestones still guide goals.',
  'Wait until kindergarten to check her language': 'Waiting loses valuable early intervention time.',
  'Compare her with her older sibling': 'A sibling is not a standard for comparison.',
 }),
 "A student's behavior worsens after his family loses housing. Which statement best reflects the outline's view of learning differences?": ('Learning and behavior are shaped by environmental factors, such as housing loss, as well as by any disability. The school should respond to the stress, for example by linking the family to its McKinney-Vento liaison.', {
  'Behavior comes only from the disability': 'Behavior can come from life events, not only the disability.',
  "Home factors are not the school's concern": "Home factors affect school and are the school's concern.",
  'He needs a new evaluation right away': 'A new evaluation is not the first step; supports for the stress come first.',
 }),
 "Which activity best supports a special educator's professional growth?": ('Professional growth comes from analyzing student learning, reflecting on what worked and collaborating with colleagues.', {
  "Repeating last year's plans without review": 'Repeating plans without review prevents growth.',
  'Avoiding feedback from colleagues': 'Feedback from colleagues is a key source of growth.',
  'Attending a session with no follow-up': 'Training sticks when it is applied and reviewed.',
 }),
 'A student with autism becomes anxious when routines change. Which environmental support is most appropriate?': ('Routines, procedures and visual schedules create a predictable environment. Advance notice of changes reduces anxiety for many autistic students.', {
  'Surprising the student with changes so he gets used to them': 'Surprise changes raise anxiety.',
  'Removing all routines to build flexibility': 'Removing routines increases anxiety.',
  'Placing the student in a separate room for the day': 'Removing the student is not a support for predictability.',
 }),
 'A district finds Black students are identified for emotional disturbance at much higher rates than other students. Which response best fits ethical practice?': ('Cultural and linguistic bias can contribute to overidentification. IDEA requires states to examine significant disproportionality, and schools should review referral, evaluation and discipline practices and strengthen supports before referral.', {
  'Stop identifying any students for emotional disturbance': 'Stopping all identification would deny services to students who need them.',
  'Assume the rates reflect real differences': 'Disproportionality can signal bias that must be examined.',
  'Keep the data private': 'Hiding the data prevents correction.',
 }),
 "A general education teacher asks what a student's new reading probe scores mean. Which explanation is best?": ('Special educators explain assessment data plainly: what the scores show and what will change in instruction.', {
  'Send the raw data with no explanation': 'Raw data without explanation are hard to use.',
  'Say scores are confidential from teachers': 'Teachers who work with the student may see their scores.',
  'Use technical terms to sound precise': 'Technical terms confuse rather than inform.',
 }),
 'A fourth grader with a learning disability passes hearing screenings but often misses parts of multistep oral directions and asks peers what to do. Which support best addresses the likely need?': ('The student hears well but misses multistep oral directions, which suggests an auditory or information processing difficulty. Short steps, visuals and checking for understanding reduce the load.', {
  'Speak more loudly to the student': 'Hearing is fine, so louder speech does not help.',
  'Seat her at the back to reduce distraction': 'Sitting at the back makes directions harder to follow.',
  'Repeat the same long directions faster': 'Faster, long directions add load.',
 }),
 'A 16-year-old with an IEP loves animals and wants to work with them after high school. What should the transition plan include?': ("IDEA requires measurable postsecondary goals based on age-appropriate transition assessments and the student's interests, plus services such as work experience at an animal shelter.", {
  "A general goal to 'find a job someday'": 'Vague goals are not measurable or assessment-based.',
  'Plans chosen by staff without his input': "Plans must reflect the student's preferences and interests.",
  'Nothing until his final year of school': 'IDEA requires transition planning by age 16, or earlier where states require.',
 }),
 'A parent requests a special education evaluation while her child is in Tier 2 intervention. What should the school do?': ("Federal guidance says RTI or MTSS cannot be used to delay or deny an evaluation. The school must respond to the parent's request, either by seeking consent to evaluate or by giving prior written notice of refusal.", {
  'Ignore the request until the next IEP year': 'The school must respond promptly, not wait a year.',
  'Ask her to get a private evaluation instead': 'The duty to evaluate belongs to the school, not the parent.',
  'Tell her the child must finish all tiers first': 'Finishing all tiers first would delay an evaluation, which guidance forbids.',
 }),
 'A team is evaluating a student who arrived from another country six months ago and is learning English. Which practice best avoids mistaking language for disability?': ('For a student learning English, the team uses measures in her strongest language, plus observations and language history, so that language differences are not mistaken for disability.', {
  'Use an English-only IQ test and accept the result': 'An English-only test is biased against a student learning English.',
  'Delay the evaluation for five years': 'IDEA does not allow delaying evaluation for years.',
  'Place her in special education to be safe': 'Placement requires a proper evaluation first.',
 }),
 'A student with a seizure disorder is joining a general education class. Which step best prepares the school?': ('The school prepares in advance by writing a seizure action plan with the family and nurse, training staff who work with the student and noting it in her IEP or 504 plan.', {
  'Tell only the principal to keep it private': 'Staff who work with her must know what to do.',
  'Have classmates learn to give medication': 'Classmates should not give medication.',
  'Wait until a seizure happens to plan': 'Planning must happen before a seizure, not after.',
 }),
}
