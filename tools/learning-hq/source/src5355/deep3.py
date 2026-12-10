"""Expert depth for Praxis 5355 units 5-7 (behavior, assessment and professional practice).
Keys must match lesson titles exactly. Independent prep, not affiliated with ETS or CEC.
Edit freely; merge.py checks every key, exercise and link when you rebuild."""

DEEP = {

"Positive learning environments, PBIS and MTSS": {
"deeper": """Prevention is the most powerful behavior intervention. Well-organized, positive classrooms and schoolwide systems prevent many problems and make individual interventions more effective.

Multi-tiered systems. Multi-tiered System of Supports (MTSS) integrates academic and behavioral supports at three tiers of increasing intensity, with universal screening, evidence-based practices, progress monitoring and data-based decisions. Positive Behavioral Interventions and Supports (PBIS) is the behavioral framework:
- Tier 1 for all students: schoolwide expectations taught and acknowledged, consistent responses to misbehavior, classroom systems and data review.
- Tier 2 for some: targeted interventions such as Check-In/Check-Out, small-group social skills instruction and academic supports.
- Tier 3 for a few: individualized supports based on functional behavioral assessment, with wraparound and family involvement.
IDEA 2004 encourages positive behavioral interventions and supports, and the IEP team must consider them for a child whose behavior impedes their learning or that of others.

Classroom practices with strong evidence (summarized by the Center on PBIS and researchers such as Brandi Simonsen and colleagues):
- Maximize structure: predictable routines, organized physical space and smooth transitions.
- Post, define and teach a small number of positively stated expectations.
- Actively supervise: move, scan and interact.
- Provide high rates of opportunities to respond, which increases engagement and reduces misbehavior.
- Use behavior-specific praise ("You started the problem right away and showed your work") at a higher rate than corrections; a commonly recommended goal is at least four positive interactions to each correction.
- Use a continuum of strategies to acknowledge appropriate behavior (praise, token systems, group contingencies, behavior contracts).
- Use a continuum of strategies to respond to inappropriate behavior: error corrections, planned ignoring (for attention-maintained minor behavior), differential reinforcement, and logical consequences.

Classroom management research: Jacob Kounin's research identified "withitness" (awareness of what's happening throughout the room), overlapping (handling multiple events), momentum and smoothness of transitions as key teacher skills.

Physical environment: arrange seating for supervision and access, minimize distractions, create clear traffic patterns and provide quiet areas. Visual schedules and clear signals help students with disabilities, especially autism.

Relationships matter. Strategies like greeting students at the door (a 2018 study by Clayton Cook and colleagues found it increased academic engagement) and the 2 x 10 strategy (talking with a student for two minutes a day for ten days about non-academic topics) build connections that reduce problems.""",
"practice": [
{"task": """Design Tier 1 classroom systems for a co-taught fifth-grade class: expectations, routines, acknowledgment and correction.""",
"answer": """Expectations: be respectful, be responsible, be ready, with a matrix defining each for whole-group, small-group and independent work. Routines: entry, getting help (three before me, help cards), transitions with a timer and signal, materials distribution. Acknowledgment: behavior-specific praise at a 4:1 ratio and a class-wide token system toward a group reward. Correction: brief, private, calm prompt restating expectation, then re-teaching and practice; data reviewed weekly by both teachers."""},
{"task": """Rewrite these as behavior-specific praise: (a) "Good job." (b) "Nice work, everyone." (c) "Thanks for being good." """,
"answer": """(a) "Good job checking your answer with the calculator before turning it in." (b) "Everyone moved to their groups and started reading within a minute. That was a smooth transition." (c) "Thanks for raising your hand and waiting for your turn during the discussion." Each names the specific behavior being reinforced."""},
{"task": """Explain the difference between Tier 2 and Tier 3 behavior supports with an example of each.""",
"answer": """Tier 2 supports are standardized, targeted interventions for groups of students with similar needs who don't respond to Tier 1, such as Check-In/Check-Out with a daily point card and mentor. Tier 3 supports are individualized and intensive, based on a functional behavioral assessment and a behavior intervention plan, often with wraparound services, such as a plan for a student whose aggression is maintained by escape from difficult tasks."""}
],
"sources": [
["Center on PBIS: Classroom PBIS practices", "https://www.pbis.org/"],
["Center on Multi-Tiered System of Supports", "https://mtss4success.org/"],
["IRIS Center: Classroom behavior management modules", "https://iris.peabody.vanderbilt.edu/"],
["Cook et al., Positive greetings at the door (Journal of Positive Behavior Interventions, 2018)", "https://doi.org/10.1177/1098300717753831"]
]
},

"Applied behavior analysis: principles and procedures": {
"deeper": """Applied behavior analysis (ABA) applies the principles of learning to socially important behavior. Its vocabulary is precise, and the Praxis tests it carefully.

The three-term contingency: antecedent (what happens before), behavior (observable action) and consequence (what happens after). Behavior is defined by its effect on future behavior, not by intentions.

Reinforcement increases future behavior:
- Positive reinforcement: adding something after a behavior increases it (praise, tokens, activity).
- Negative reinforcement: removing something after a behavior increases it (a student completes work to end a nagging reminder; a student screams and the teacher removes the task, which strengthens screaming). Negative reinforcement is not punishment.
Punishment decreases future behavior:
- Positive punishment: adding something (a reprimand).
- Negative punishment: removing something (loss of tokens, which is called response cost, or time-out from reinforcement).
Extinction: withholding the reinforcer that maintained a behavior; often produces an extinction burst (a temporary increase) before the behavior decreases.

Schedules of reinforcement: continuous (every response) for teaching new behaviors; intermittent for maintenance: fixed ratio (after a set number of responses), variable ratio (after an unpredictable number, producing high, steady rates and resistance to extinction), fixed interval and variable interval.

Teaching procedures:
- Shaping: reinforcing successive approximations of a target behavior.
- Chaining: linking steps of a task analysis; forward chaining (teach the first step first), backward chaining (teach the last step first so the student completes the task and contacts reinforcement) and total task presentation.
- Prompting and prompt fading: prompts (verbal, gestural, model, physical, visual) help students respond correctly; fade them using least-to-most, most-to-least or time delay to avoid prompt dependence.
- Differential reinforcement: DRA (alternative behavior), DRI (incompatible behavior), DRO (other behavior, reinforcing the absence of the target behavior for an interval) and DRL (low rates).
- Token economies and behavior contracts.
- The Premack principle: a high-probability activity reinforces a low-probability one ("First math, then computer").
- Generalization and maintenance must be planned.

Measurement:
- Event recording (frequency, rate) for discrete behaviors.
- Duration and latency recording.
- Interval recording: whole interval (underestimates), partial interval (overestimates) and momentary time sampling.
- Permanent products.
- Interobserver agreement checks reliability.
Single-case designs used in research and practice: AB, reversal (ABAB), multiple baseline (across behaviors, settings or participants) and changing criterion.

Ethics: use the least intrusive effective procedures, emphasize reinforcement and skill-building, respect dignity and involve families and students. ABA has been criticized by some autistic self-advocates for historical practices; contemporary practice should be person-centered and focused on meaningful goals.""",
"practice": [
{"task": """Identify the principle: (a) a student gets a sticker for finishing work, and finishes work more often; (b) a teacher stops responding to a student's call-outs, and call-outs at first increase, then decrease; (c) a student loses five minutes of recess for hitting, and hitting decreases; (d) a student cries to escape spelling, the teacher lets him go to the nurse, and crying increases.""",
"answer": """(a) Positive reinforcement. (b) Extinction with an extinction burst. (c) Negative punishment (removal of recess). (d) Negative reinforcement of crying (escape from spelling increases crying)."""},
{"task": """Choose a data collection method for each: (a) number of times a student hits; (b) how long tantrums last; (c) how long it takes a student to start work after directions; (d) on-task behavior during a 20-minute period.""",
"answer": """(a) Event/frequency recording. (b) Duration recording. (c) Latency recording. (d) Interval recording or momentary time sampling (for example, every 1 minute)."""},
{"task": """Explain backward chaining for teaching a student to put on a coat.""",
"answer": """Task analysis: (1) pick up coat, (2) put one arm in, (3) put second arm in, (4) pull coat onto shoulders, (5) zip. Backward chaining: the teacher completes steps 1-4 with the student and teaches the student to do step 5 independently, reinforcing completion. Once mastered, the student does steps 4-5, then 3-5, and so on, so the student always finishes the task and contacts reinforcement."""}
],
"sources": [
["Behavior Analyst Certification Board: Ethics code and resources", "https://www.bacb.com/"],
["IRIS Center: Functional behavioral assessment and ABA concepts", "https://iris.peabody.vanderbilt.edu/"],
["AFIRM: Reinforcement, prompting and time delay modules", "https://afirm.fpg.unc.edu/"],
["Association for Behavior Analysis International", "https://www.abainternational.org/"]
]
},

"Functional behavioral assessment and behavior intervention plans": {
"deeper": """A functional behavioral assessment (FBA) identifies why a behavior occurs so that interventions address its cause. A behavior intervention plan (BIP) uses FBA results to change the environment, teach replacement behaviors and change consequences.

Functions of behavior. Behaviors are maintained by:
- Obtaining attention (from adults or peers).
- Obtaining tangibles or activities.
- Escaping or avoiding tasks, demands, people or settings.
- Sensory or automatic reinforcement (the behavior itself produces reinforcement).
The same behavior can serve different functions for different students; interventions that don't match the function can make behavior worse (for example, timeout for escape-maintained behavior rewards it).

FBA steps:
1. Define the behavior operationally: observable and measurable ("hits peers with open hand" rather than "aggressive").
2. Collect indirect data: interviews with teachers, family and the student; rating scales and records.
3. Collect direct data: ABC (antecedent-behavior-consequence) observations, scatterplots showing when behavior occurs.
4. Develop a hypothesis statement: "When [antecedent], [student] [behavior] to [function], which is maintained by [consequence]." Include setting events (such as lack of sleep).
5. Optionally test the hypothesis: a functional analysis systematically manipulates conditions, conducted by trained professionals.

BIP components:
- Prevention (antecedent strategies): modify triggers, such as adjusting task difficulty, offering choices, providing breaks, priming and visual schedules.
- Teaching replacement behaviors: functionally equivalent behaviors that meet the same need appropriately (for example, requesting a break with a card instead of throwing materials). Functional communication training has strong evidence.
- Consequence strategies: reinforce replacement and desired behaviors, and minimize reinforcement of problem behavior (extinction when safe).
- Crisis plan for dangerous behavior.
- Data collection and progress monitoring with review dates.
- Roles and training for staff, and family involvement.

IDEA requirements. The IEP team must consider positive behavioral interventions for a child whose behavior impedes learning. When a disciplinary change of placement occurs and behavior is a manifestation of the disability, the team must conduct an FBA (unless already done) and implement a BIP, or review and modify an existing one. For removals beyond 10 days that are not manifestations, the child should receive, as appropriate, an FBA and behavior intervention services designed to prevent recurrence.

Fidelity matters. Plans fail when not implemented consistently; monitor implementation as well as student data.""",
"practice": [
{"task": """ABC data show: during independent writing, Marcus tears his paper; the teacher sends him to the hallway. This happens most days. Write a hypothesis statement and BIP components.""",
"answer": """Hypothesis: "When asked to write independently, Marcus tears his paper to escape the writing task, which is maintained by being sent to the hallway." BIP: Prevention: break writing into smaller tasks, provide graphic organizers and speech-to-text, offer choices. Replacement: teach Marcus to request a short break or help using a card. Consequences: honor break requests briefly then return to the task; avoid removal for tearing (don't let tearing produce escape); reinforce writing completion. Data: daily count of tearing and writing output."""},
{"task": """Operationally define these behaviors: (a) "disruptive"; (b) "off task"; (c) "aggressive." """,
"answer": """(a) "Calls out answers or comments without raising a hand during whole-group instruction." (b) "Looks away from assigned materials, talks to peers about unrelated topics or leaves seat without permission during independent work." (c) "Hits, kicks or pushes another person with hands or feet." Definitions are observable and measurable, so two observers could agree."""},
{"task": """Explain why the same behavior can require different interventions for two students.""",
"answer": """Interventions must match function. If one student yells to get teacher attention, the plan should teach appropriate ways to get attention and give attention for appropriate behavior while minimizing attention for yelling. If another yells to escape difficult work, the plan should adjust task difficulty, teach requesting help or breaks and avoid letting yelling end the task. The same intervention (for example, sending each to the hallway) would reinforce the second student's yelling."""}
],
"sources": [
["IRIS Center: Functional behavioral assessment module", "https://iris.peabody.vanderbilt.edu/"],
["Center on PBIS: Tier 3 resources", "https://www.pbis.org/"],
["IDEA regulations: 34 CFR 300.530 Discipline authority", "https://sites.ed.gov/idea/regs/b/e/300.530"],
["National Center on Intensive Intervention: Behavior strategies", "https://intensiveintervention.org/"]
]
},

"Discipline under IDEA, crisis response and restraint": {
"deeper": """IDEA allows schools to discipline students with disabilities but adds protections so that students aren't punished for behavior caused by their disability and don't lose access to a free appropriate public education.

Key rules (34 CFR 300.530-300.536):
- Short-term removals: schools may remove a student for up to 10 consecutive school days for a violation, to the extent such removals apply to students without disabilities, and may impose additional removals of up to 10 days for separate incidents as long as they don't constitute a change of placement.
- Change of placement: a removal of more than 10 consecutive school days, or a series of removals totaling more than 10 school days in a year that constitutes a pattern (similar behavior, length of removals, proximity).
- Services: after a student has been removed for 10 school days in a school year, the district must provide services during subsequent removals so the student can continue to participate in the general curriculum and progress toward IEP goals.
- Manifestation determination review (MDR): within 10 school days of any decision to change placement for a violation, the district, parent and relevant IEP team members review all relevant information to decide whether the conduct was caused by, or had a direct and substantial relationship to, the disability, or was the direct result of the district's failure to implement the IEP.
- If it is a manifestation: conduct an FBA and implement a BIP (or review the existing one), and return the student to the placement from which removed unless the parent and district agree otherwise or special circumstances apply.
- If not: the school may apply the same discipline as for students without disabilities, but must continue to provide services.
- Special circumstances: for weapons, illegal drugs (or selling controlled substances) or inflicting serious bodily injury at school or school functions, the school may remove the student to an interim alternative educational setting (IAES) for up to 45 school days, regardless of manifestation.
- A hearing officer may order an IAES for up to 45 school days if maintaining the placement is substantially likely to result in injury.
- Protections can apply to students not yet eligible if the school had knowledge of a possible disability (for example, a parent's written concern or an evaluation request).
- Honig v. Doe (1988) established that schools cannot unilaterally exclude students with disabilities for dangerous behavior beyond limited periods; they must use IDEA procedures.

Restraint and seclusion. No federal law specifically governs restraint and seclusion in schools, but state laws and policies vary widely, and federal civil rights laws apply. The U.S. Department of Education's 2012 Restraint and Seclusion: Resource Document set out 15 principles, including that restraint or seclusion should never be used except when a child's behavior poses imminent danger of serious physical harm to self or others; should never be used as punishment or for convenience; should end as soon as the danger ends; and that mechanical restraints and restraints that restrict breathing should never be used. Civil Rights Data Collection data show students with disabilities are disproportionately restrained and secluded. Prone and supine restraints have been linked to injuries and deaths.

Crisis response: prevention and de-escalation first (calm voice, space, choices, reducing demands), training in approved crisis intervention programs, clear crisis plans, notification of parents and documentation and debriefing after incidents.""",
"practice": [
{"task": """A student with an IEP for ADHD has been suspended for 4, 3 and 2 days this year for disruption and now faces a 5-day suspension for similar behavior. What must the school consider?""",
"answer": """The new suspension would bring the total to 14 days. The school must determine whether the series of removals is a pattern constituting a change of placement (similar behavior, total over 10 days, proximity). If so, an MDR must be held within 10 school days. Regardless, after 10 days of removal in the year, the school must provide services during further removals. The team should also review the BIP and consider an FBA, since behavior is recurring."""},
{"task": """A student brings a knife to school, and the MDR team finds the behavior was a manifestation of his disability. Can the school remove him?""",
"answer": """Yes. Weapons are a special circumstance: the school may remove the student to an interim alternative educational setting for up to 45 school days regardless of the manifestation finding. The IEP team determines the IAES, services must continue, and the team should conduct or review an FBA and BIP."""},
{"task": """List five principles from the U.S. Department of Education's 2012 restraint and seclusion resource document.""",
"answer": """(1) Every effort should be made to prevent the need for restraint and seclusion. (2) They should never be used except when behavior poses imminent danger of serious physical harm. (3) They should never be used as punishment or for convenience. (4) Mechanical restraints and restraints that restrict breathing should never be used. (5) Any use should end when the danger ends, parents should be informed, incidents documented and reviewed, and staff trained. A strong answer adds attention to state law."""}
],
"sources": [
["IDEA regulations: 34 CFR 300.530-300.536 Discipline procedures", "https://sites.ed.gov/idea/regs/b/e"],
["U.S. Department of Education: Restraint and Seclusion: Resource Document (2012)", "https://www.ed.gov/"],
["Oyez: Honig v. Doe (1988)", "https://www.oyez.org/cases/1987/86-728"],
["Center for Parent Information and Resources: Discipline of students with disabilities", "https://www.parentcenterhub.org/"]
]
},

"Types and purposes of assessment": {
"deeper": """Special educators use assessment to screen, identify, plan, monitor and evaluate. Choosing the right tool for the purpose is a core competency.

By purpose:
- Screening: brief assessments of all students to identify those at risk (for example, universal reading screeners).
- Diagnostic: in-depth assessment of specific skills to plan instruction.
- Eligibility: comprehensive evaluation to determine whether a student has a disability and needs special education.
- Progress monitoring: frequent, brief measures to evaluate response to instruction (curriculum-based measurement).
- Formative: ongoing assessment during instruction to adjust teaching.
- Summative: evaluation of learning at the end of a period (unit tests, state tests).
- Program evaluation: determining effectiveness of programs.

By interpretation:
- Norm-referenced tests compare a student's performance with a norm group (percentiles, standard scores). Useful for eligibility and comparing to peers. Norms must be recent and representative.
- Criterion-referenced tests compare performance with a set standard or mastery criterion (for example, 80 percent of skills mastered). Useful for instructional planning.

By format and approach:
- Standardized: consistent administration and scoring.
- Informal: teacher-made tests, observations, interviews, work samples, checklists, informal reading inventories, error analysis.
- Curriculum-based assessment and curriculum-based measurement (CBM): CBM (developed by Stanley Deno and colleagues) uses brief, standardized probes of general outcome measures (oral reading fluency, math computation), sensitive to growth and suitable for frequent monitoring.
- Performance-based and authentic assessment: tasks resembling real-world applications; portfolios.
- Ecological assessment: examining the student's environments (home, school, community) and the demands of those settings.
- Functional assessment: adaptive behavior and daily living skills (for example, the Vineland Adaptive Behavior Scales).
- Dynamic assessment: test-teach-retest to examine learning potential.
- Transition assessment: interests, preferences, aptitudes and skills for postsecondary planning.
- Behavioral assessment: observation, rating scales, FBA.

Quality concepts:
- Reliability: consistency (test-retest, alternate form, internal consistency, interrater).
- Validity: appropriate interpretation for a purpose (content, criterion-related: concurrent and predictive, and construct).
- Basal and ceiling rules on individually administered tests determine starting and stopping points.
- Fairness: tests valid for the student's language and culture, administered with appropriate accommodations.

Use multiple sources. IDEA requires a variety of assessment tools and strategies and prohibits using any single measure as the sole criterion for eligibility or programming.""",
"practice": [
{"task": """Match each purpose to an assessment type: (a) find out which phonics patterns a student hasn't mastered; (b) compare a student's achievement to national peers for eligibility; (c) check weekly whether a reading intervention is working; (d) identify kindergarteners at risk for reading difficulty; (e) learn what skills a student needs for a job at a grocery store.""",
"answer": """(a) Diagnostic (criterion-referenced phonics inventory). (b) Norm-referenced standardized achievement test. (c) Progress monitoring with CBM (oral reading fluency). (d) Universal screening. (e) Ecological or transition/functional assessment of job demands."""},
{"task": """Explain the difference between norm-referenced and criterion-referenced interpretations using one example score.""",
"answer": """Norm-referenced: "Maria's score is at the 25th percentile," meaning she scored as well as or better than 25 percent of the norm group. Criterion-referenced: "Maria correctly answered 18 of 20 two-digit addition problems (90 percent), meeting the mastery criterion." Norm-referenced tells relative standing; criterion-referenced tells what skills she has mastered."""},
{"task": """Why is CBM well suited for progress monitoring?""",
"answer": """CBM probes are brief (often 1-3 minutes), standardized, have many equivalent forms for frequent use, are reliable and valid indicators of overall proficiency (general outcome measures), and are sensitive to small changes in growth. Results can be graphed to evaluate response to instruction and make data-based decisions."""}
],
"sources": [
["National Center on Intensive Intervention: Assessment tools charts", "https://intensiveintervention.org/tools-charts/overview"],
["IRIS Center: Progress monitoring modules", "https://iris.peabody.vanderbilt.edu/"],
["IDEA regulations: 34 CFR 300.304 Evaluation procedures", "https://sites.ed.gov/idea/regs/b/d/300.304"],
["Center on Multi-Tiered System of Supports: Screening", "https://mtss4success.org/"]
]
},

"Understanding test scores": {
"deeper": """Special educators must interpret and explain test scores accurately to families and colleagues. Many Praxis items require score interpretation.

The normal curve. Many standardized test scores are distributed approximately normally. About 68 percent of scores fall within one standard deviation of the mean, about 95 percent within two, and about 99.7 percent within three. Between the mean and +1 SD lies about 34 percent of scores; between +1 and +2 SD about 13.5 percent; beyond +2 SD about 2.3 percent.

Score types:
- Raw score: number correct; meaningless alone.
- Percentile rank: the percentage of the norm group scoring at or below the student. Percentiles are not equal-interval: differences near the middle represent small score differences, while differences at the extremes represent large ones. Never confuse percentile with percent correct.
- Standard scores: mean 100, standard deviation 15 (most cognitive and achievement tests). A standard score of 85 is 1 SD below the mean (about the 16th percentile); 70 is 2 SD below (about the 2nd percentile); 115 is 1 SD above (about the 84th percentile).
- Scaled scores (subtests): mean 10, SD 3.
- T-scores: mean 50, SD 10 (common on behavior rating scales; T-scores of 65 or 70 and above often indicate clinical concern).
- z-scores: mean 0, SD 1.
- Stanines: 1 to 9, mean 5, SD about 2.
- Age and grade equivalents: the age or grade at which the average student obtained the same raw score. They are easily misinterpreted (a grade equivalent of 6.2 for a third grader doesn't mean they can do sixth-grade work) and are not equal-interval; professional organizations discourage their use for decisions.

Measurement error:
- The standard error of measurement (SEM) estimates the variability of a student's observed score around their true score.
- Confidence intervals: observed score plus or minus 1 SEM gives about a 68 percent confidence band; plus or minus 2 SEM, about 95 percent. Report bands, not just single scores ("Jamal's score of 82 likely falls between 77 and 87").
- Reliability affects SEM: lower reliability produces larger SEM.

Comparing scores. Differences between two scores may not be meaningful if confidence intervals overlap. Look at patterns, consistency with other data and practical significance.

Communicating to families: use plain language, explain what the test measured, describe scores in ranges ("average," "below average"), use percentiles carefully, explain strengths and needs, and connect to instruction. Avoid jargon and single numbers as labels.""",
"practice": [
{"task": """Convert: a standard score of 70 (mean 100, SD 15) into z-score, T-score and approximate percentile.""",
"answer": """z = (70 - 100) / 15 = -2.0. T-score = 50 + 10(-2) = 30. Percentile: about the 2nd percentile (about 2.3 percent of scores fall below -2 SD)."""},
{"task": """A parent says, "My son got a 50 on the reading test. He failed!" The score was the 50th percentile. Explain.""",
"answer": """The 50th percentile means he scored as well as or better than 50 percent of students his age or grade in the norm group: exactly average, not failing. Percentile ranks show relative standing, not the percentage of questions answered correctly. A strong answer also describes what the score means for his reading and connects to classroom performance."""},
{"task": """A student's standard score is 88 with an SEM of 4. Give the 68 percent and 95 percent confidence intervals and explain why they matter.""",
"answer": """68 percent: 84 to 92 (plus or minus 1 SEM). 95 percent: 80 to 96 (plus or minus 2 SEM). They matter because every test has error; the student's true score likely falls within the band, so decisions shouldn't rest on small differences or a single cutoff. Bands that cross categories (for example, average and below average) call for additional data."""}
],
"sources": [
["Pearson Assessments: Understanding test scores", "https://www.pearsonassessments.com/"],
["Wrightslaw: Tests and measurements for the parent, teacher, advocate and attorney", "https://www.wrightslaw.com/advoc/articles/tests_measurements.html"],
["IRIS Center: Assessment modules", "https://iris.peabody.vanderbilt.edu/"],
["AERA: Standards for Educational and Psychological Testing", "https://www.aera.net/"]
]
},

"Referral, evaluation and eligibility": {
"deeper": """The path to special education follows procedures set by IDEA (34 CFR 300.300-300.311). Errors in this process are common sources of disputes.

Before referral. Many schools use MTSS and problem-solving teams to provide interventions and collect data. However, a parent or the school may request an initial evaluation at any time, and MTSS cannot be used to delay or deny an evaluation when a disability is suspected (OSEP Memo 11-07). Child Find obligates schools to identify, locate and evaluate all children who may need services, including those in private schools, highly mobile and homeless children, and children advancing from grade to grade.

Consent and timelines:
- The district must provide prior written notice and obtain informed written consent from the parent before an initial evaluation. Consent to evaluate is not consent for services.
- The evaluation must be completed within 60 days of receiving consent (or within the state's timeline).
- If the parent refuses consent for initial evaluation, the district may (but isn't required to) pursue the evaluation through mediation or due process. If the parent refuses consent for initial services, the district may not use due process to override that refusal.

Evaluation requirements:
- Use a variety of assessment tools to gather functional, developmental and academic information, including information from the parent.
- Do not use any single measure as the sole criterion.
- Assess in all areas related to the suspected disability (health, vision, hearing, social and emotional status, general intelligence, academic performance, communicative status and motor abilities, as appropriate).
- Use technically sound instruments, administered by trained personnel, in the child's native language or mode of communication, and not discriminatory.

Eligibility determination: a group of qualified professionals and the parent determines whether the child has a disability and needs special education. A child cannot be found eligible if the determinant factor is lack of appropriate instruction in reading (including the essential components) or math, or limited English proficiency. The parent receives a copy of the evaluation report and eligibility documentation.

Independent educational evaluation (IEE). If a parent disagrees with the district's evaluation, they may request an IEE at public expense. The district must either pay for the IEE or file a due process complaint to show its evaluation is appropriate. The district must consider any IEE results the parent shares.

Reevaluation: at least every three years unless the parent and district agree it's unnecessary, and not more than once a year unless both agree. Reevaluation is also required before determining a child is no longer eligible (except when the child graduates with a regular diploma or ages out, when a Summary of Performance is provided).""",
"practice": [
{"task": """A parent submits a written request for a special education evaluation. The school says it will first try interventions for 12 weeks. Evaluate this response.""",
"answer": """The school cannot use MTSS/RTI to delay or deny an evaluation when a disability is suspected (OSEP Memo 11-07). It must respond to the request: either seek consent to evaluate or provide prior written notice of refusal, explaining reasons and the parent's rights. Interventions can continue alongside the evaluation."""},
{"task": """List the timeline and consent requirements from referral to IEP.""",
"answer": """(1) Prior written notice and informed written consent for initial evaluation. (2) Evaluation completed within 60 days of consent (or state timeline). (3) Eligibility determination by a group including the parent; parent receives the evaluation report. (4) IEP meeting within 30 days of eligibility determination. (5) Informed written consent for initial provision of services before services begin. (6) Services as soon as possible after the IEP."""},
{"task": """A parent disagrees with the school's evaluation and asks for an independent evaluation at public expense. What must the district do?""",
"answer": """Without unnecessary delay, the district must either ensure an IEE is provided at public expense (sharing information about where to get one and its criteria) or file a due process complaint to show that its evaluation is appropriate. It may ask the parent's reasons but can't require an explanation or delay. It must consider any IEE the parent shares in decisions about FAPE."""}
],
"sources": [
["IDEA regulations: 34 CFR 300.300-300.311 Evaluations and eligibility", "https://sites.ed.gov/idea/regs/b/d"],
["IDEA regulations: 34 CFR 300.502 Independent educational evaluation", "https://sites.ed.gov/idea/regs/b/e/300.502"],
["Center for Parent Information and Resources: Evaluating children for disability", "https://www.parentcenterhub.org/"],
["U.S. Department of Education: OSEP Memo 11-07 (RTI and evaluation)", "https://sites.ed.gov/idea/"]
]
},

"Progress monitoring and data-based decisions": {
"deeper": """IDEA requires IEPs to describe how progress will be measured and reported, and Endrew F. means teams must respond when progress isn't adequate. Progress monitoring makes this possible.

Curriculum-based measurement (CBM). Brief, standardized probes (oral reading fluency, maze comprehension, math computation, concepts and applications, early numeracy, writing) given weekly or biweekly. Results are graphed to show growth.

Graphing:
- Baseline: several initial data points showing current performance.
- Goal (or aim) line: a line from baseline to the goal, showing the expected rate of progress.
- Trend line: a line of best fit through the student's data points showing actual rate of growth.
- Phase change lines: vertical lines marking instructional changes.

Setting goals. Methods include benchmarks (end-of-year grade-level targets), national norms for rate of improvement and intra-individual frameworks. Goals should be ambitious but realistic.

Decision rules (used by the National Center on Intensive Intervention and others):
- Point rule: if three or four consecutive data points fall below the goal line, change the intervention; if they fall above, raise the goal; if around the line, continue.
- Trend rule: after enough data (often 6 to 9 points or more), compare the trend line slope with the goal line; if the trend is flatter, change instruction; if steeper, raise the goal.
Avoid decisions based on one or two data points because of measurement error.

Data-based individualization (DBI). For students with intensive needs, NCII describes a five-step process: (1) validated intervention program (secondary intervention platform); (2) progress monitoring; (3) diagnostic assessment when response is inadequate; (4) intervention adaptation (quantitative changes such as more time or smaller groups, or qualitative changes in instruction); (5) continued progress monitoring with further adaptations as needed.

Check fidelity first. When progress is poor, verify that the intervention was delivered as designed (dosage, attendance, instructional quality) before concluding it doesn't work.

Behavior data. Similar logic applies to behavior: graph frequency or percentage of intervals, set goals, and use decision rules.

Reporting: progress reports to parents at least as often as for nondisabled students (often with report cards), stating progress toward each IEP goal and whether it's sufficient to meet the goal by year's end.""",
"practice": [
{"task": """A student's oral reading fluency goal line rises 1.5 words per week. The last four data points are all below the goal line. What should the teacher do?""",
"answer": """Under the four-point rule, four consecutive points below the goal line indicate inadequate progress. First check fidelity (was the intervention delivered as planned, attendance?). If fidelity was adequate, change instruction: use diagnostic data to identify specific skill gaps and adapt the intervention (more time, smaller group, more explicit instruction, targeted skills), draw a phase change line and continue monitoring."""},
{"task": """Explain the difference between the goal line and trend line, and how each is used.""",
"answer": """The goal line connects baseline performance to the target goal, showing expected progress. The trend line is drawn through actual data points, showing the student's actual rate of growth. Comparing their slopes shows whether the student is on track: a flatter trend line means insufficient progress and a need to change instruction; a steeper one may justify raising the goal."""},
{"task": """List the five steps of data-based individualization.""",
"answer": """(1) Implement a validated, evidence-based intervention (secondary intervention platform). (2) Monitor progress frequently. (3) If response is inadequate, conduct diagnostic assessment. (4) Adapt the intervention based on data (intensify quantitatively or qualitatively). (5) Continue progress monitoring and make further adaptations as needed."""}
],
"sources": [
["National Center on Intensive Intervention: Data-based individualization", "https://intensiveintervention.org/data-based-individualization"],
["IRIS Center: Progress monitoring (reading and math)", "https://iris.peabody.vanderbilt.edu/"],
["Hasbrouck and Tindal oral reading fluency norms (via Reading Rockets)", "https://www.readingrockets.org/"],
["IDEA regulations: 34 CFR 300.320 (progress reporting)", "https://sites.ed.gov/idea/regs/b/d/300.320"]
]
},

"Test accommodations, alternate assessments and communicating results": {
"deeper": """Students with disabilities participate in state assessments, and their results count. IDEA and ESSA require inclusion, with accommodations or alternate assessments as appropriate.

Participation options:
1. General assessment without accommodations.
2. General assessment with accommodations listed in the IEP or 504 plan and permitted by state policy.
3. Alternate assessment aligned with alternate academic achievement standards (AA-AAAS), only for students with the most significant cognitive disabilities.

Accommodations on state tests must be specified in the IEP or 504 plan, consistent with state accessibility and accommodations manuals, and used in instruction. Many states distinguish universal features (available to all, such as highlighters and zoom), designated supports (for any student when identified by an educator) and accommodations (for students with IEPs or 504 plans). Accommodations must not change the construct (for example, reading items aloud on a reading comprehension test is generally not allowed, though states vary).

Alternate assessments (AA-AAAS):
- Intended for students with the most significant cognitive disabilities, identified using state guidelines.
- Under ESSA, the number of students taking the alternate assessment statewide is capped at 1 percent of all students assessed in each subject; states exceeding the cap must submit a waiver request and justify.
- The IEP must state why the child can't participate in the regular assessment and why the alternate is appropriate.
- ESSA requires that students taking alternate assessments not be precluded from attempting to complete the requirements for a regular high school diploma. In many states, participation affects diploma options; families should be informed.
- Common alternate assessments include those developed by the Dynamic Learning Maps consortium and the National Center and State Collaborative (NCSC, now Multi-State Alternate Assessment, MSAA).

Communicating results:
- Explain what the test measured and how the student participated.
- Report results in plain language with ranges and meaning, comparing with prior years when possible.
- Connect results to classroom performance and IEP goals.
- Discuss implications for instruction and next steps.
- Provide information in the family's language and allow time for questions.
- Avoid deficit framing; identify strengths.
- Maintain confidentiality under FERPA.

Grading students with disabilities: grades should reflect progress on clear criteria; modified grading should be documented in the IEP when appropriate and explained. Transcripts generally can't identify a student's disability (Office for Civil Rights guidance), though they can note modified courses if done for all students with such courses.""",
"practice": [
{"task": """A team proposes the alternate assessment for a student with a learning disability who reads three grade levels below. Is this appropriate?""",
"answer": """No. Alternate assessments on alternate achievement standards are for students with the most significant cognitive disabilities, not students with learning disabilities who can access grade-level content with supports. The student should take the general assessment with appropriate accommodations (for example, text-to-speech on math and science where permitted, extended time) consistent with the IEP and state policy. Misusing alternate assessments can affect diploma eligibility and expectations."""},
{"task": """Explain to a parent the difference between universal features, designated supports and accommodations on state tests.""",
"answer": """Universal features are tools available to every student (such as highlighters, zoom and a digital notepad). Designated supports are available to any student when a teacher or team identifies a need (for example, a separate setting or color contrast). Accommodations are changes for students with IEPs or 504 plans (for example, text-to-speech or a scribe), listed in their plans and permitted by state rules. The categories vary somewhat by state."""},
{"task": """Write a short explanation of state test results for a family whose daughter scored "Below Basic" in reading.""",
"answer": """Example: "This test measures how well students read and understand grade-level texts. Ana's results show she's still developing these skills; her score is below the grade-level target. This matches what we see in class: she reads more slowly and finds long texts challenging, though she understands stories well when they're read aloud. Her IEP goals focus on fluency and comprehension strategies, and she's made progress on our weekly checks. We'll continue intensive reading support and share progress every nine weeks. What questions do you have?" """}
],
"sources": [
["National Center on Educational Outcomes: Accommodations and alternate assessments", "https://nceo.info/"],
["Dynamic Learning Maps alternate assessment", "https://dynamiclearningmaps.org/"],
["U.S. Department of Education: ESSA assessment regulations (1 percent cap)", "https://www.ed.gov/"],
["Council of Chief State School Officers: Accessibility manual", "https://ccsso.org/"]
]
},

"Federal laws that shape special education": {
"deeper": """Special education law developed from civil rights movements and advocacy by families. Know the major laws, their dates and their key provisions.

Before 1975: millions of children with disabilities were excluded from public schools or received inadequate education. Federal courts ruled in PARC v. Commonwealth of Pennsylvania (1971) and Mills v. Board of Education of the District of Columbia (1972) that children with disabilities had a right to a public education, laying the groundwork for federal law.

Section 504 of the Rehabilitation Act of 1973: prohibits discrimination based on disability in programs receiving federal financial assistance.

Education for All Handicapped Children Act (EHA, Public Law 94-142, 1975): guaranteed a free appropriate public education, IEPs, least restrictive environment, nondiscriminatory evaluation, parent participation and procedural safeguards.

Amendments:
- 1986 (PL 99-457): extended FAPE to ages 3-5 and created the early intervention program for infants and toddlers (Part H, now Part C).
- 1990: renamed IDEA; used people-first language; added autism and traumatic brain injury as categories; required transition services.
- 1997: emphasized access to the general curriculum, regular education teacher on the IEP team, participation in state assessments, FBA and positive behavior supports, and discipline procedures; added mediation.
- 2004 (Individuals with Disabilities Education Improvement Act): aligned with NCLB, allowed RTI for SLD identification and prohibited requiring IQ-achievement discrepancy, added the NIMAS for accessible materials, changed transition age to 16, added resolution sessions and a two-year statute of limitations for due process, and addressed early intervening services.

Americans with Disabilities Act (ADA, 1990): extended disability civil rights protections to employment, state and local government (Title II, including public schools), public accommodations (Title III, including private schools that aren't religious) and telecommunications. The ADA Amendments Act of 2008 broadened the definition of disability.

Family Educational Rights and Privacy Act (FERPA, 1974): privacy of education records.

Elementary and Secondary Education Act (ESEA), reauthorized as No Child Left Behind (2001) and the Every Student Succeeds Act (2015): accountability including students with disabilities as a subgroup; alternate assessment cap of 1 percent.

Assistive Technology Act (originally the Tech Act of 1988): funds state AT programs.

Workforce Innovation and Opportunity Act (WIOA, 2014): pre-employment transition services and limits on subminimum wage for youth.

Rosa's Law (2010): replaced "mental retardation" with "intellectual disability" in federal law.

Section 504/ADA vs IDEA: IDEA provides funding and specially designed instruction for students in 13 categories who need special education; 504 and the ADA are civil rights laws with a broader definition of disability, requiring nondiscrimination and accommodations; they continue into adulthood.""",
"practice": [
{"task": """Create a timeline of eight major laws or amendments with one key provision each.""",
"answer": """1973 Section 504: nondiscrimination in federally funded programs. 1974 FERPA: record privacy. 1975 PL 94-142: FAPE, IEP, LRE. 1986 amendments: preschool FAPE and infant/toddler early intervention. 1990 IDEA and ADA: renaming, autism and TBI categories, transition; ADA civil rights broadly. 1997 IDEA: general curriculum access, FBA, discipline. 2004 IDEIA: RTI, transition at 16, resolution sessions. 2008 ADAAA: broader definition of disability."""},
{"task": """Compare IDEA and Section 504 on four dimensions.""",
"answer": """Type of law: IDEA is an education funding statute; 504 is a civil rights law. Eligibility: IDEA requires one of 13 categories and need for special education; 504 requires an impairment substantially limiting a major life activity. Services: IDEA provides specially designed instruction and related services through an IEP; 504 provides accommodations and services (often a 504 plan) to ensure equal access. Ages: IDEA serves birth to 21 (through Part C and Part B); 504 applies throughout life in federally funded programs."""},
{"task": """Explain the significance of PARC and Mills.""",
"answer": """PARC v. Pennsylvania (1971) resulted in a consent decree establishing that children with intellectual disabilities had a right to free public education. Mills v. Board of Education (1972) extended the right to all children with disabilities in DC and held that lack of funds could not justify exclusion. Both cases led directly to Congress passing PL 94-142 in 1975."""}
],
"sources": [
["U.S. Department of Education: A history of the Individuals with Disabilities Education Act", "https://sites.ed.gov/idea/IDEA-History"],
["ADA.gov: Americans with Disabilities Act", "https://www.ada.gov/"],
["U.S. Department of Education OCR: Section 504", "https://www.ed.gov/"],
["Wrightslaw: Special education law", "https://www.wrightslaw.com/"]
]
},

"Landmark court cases": {
"deeper": """Court decisions interpret special education law. The Praxis frequently tests the holdings of Supreme Court cases.

Foundational cases:
- Brown v. Board of Education (1954): separate is inherently unequal; foundation for disability rights arguments.
- PARC v. Pennsylvania (1971) and Mills v. Board of Education (1972): right to education for children with disabilities.
- Diana v. State Board of Education (1970, California): children must be tested in their primary language; led to changes in testing English learners.
- Larry P. v. Riles (1979, California): restricted use of IQ tests to place Black students in classes for students with "educable mental retardation" due to bias.

U.S. Supreme Court cases:
- Board of Education v. Rowley (1982): FAPE requires an IEP "reasonably calculated to enable the child to receive educational benefits," not maximizing potential. A deaf student performing well didn't require a sign language interpreter.
- Irving Independent School District v. Tatro (1984): clean intermittent catheterization is a related service (school health service) rather than an excluded medical service, because it could be performed by a school nurse or trained layperson.
- Smith v. Robinson (1984): held attorney fees weren't available under EHA; Congress responded with the Handicapped Children's Protection Act of 1986 allowing fees.
- Honig v. Doe (1988): schools can't unilaterally exclude students with disabilities for dangerous behavior related to their disabilities; "stay-put" applies; schools may suspend up to 10 days and seek court injunctions.
- Florence County School District Four v. Carter (1993): parents may be reimbursed for private school tuition if the public placement was inappropriate and the private placement appropriate, even if the private school doesn't meet state standards.
- Cedar Rapids Community School District v. Garret F. (1999): continuous nursing services needed for a student to attend school are related services, regardless of cost, if not physician services.
- Schaffer v. Weast (2005): the burden of proof in a due process hearing is on the party seeking relief (often the parent).
- Arlington Central School District v. Murphy (2006): prevailing parents can't recover expert witness fees under IDEA.
- Winkelman v. Parma City School District (2007): parents have independent, enforceable rights under IDEA and may represent themselves in court.
- Forest Grove School District v. T.A. (2009): parents may receive tuition reimbursement even if the child never received special education from the public school.
- Endrew F. v. Douglas County School District (2017): IEP must be reasonably calculated to enable progress appropriate in light of the child's circumstances; goals should be appropriately ambitious.
- Fry v. Napoleon Community Schools (2017): exhaustion of IDEA procedures is required only when the gravamen of a suit is denial of FAPE (here, a service dog claim under the ADA/504 did not require exhaustion).
- Perez v. Sturgis Public Schools (2023): IDEA's exhaustion requirement doesn't bar an ADA suit seeking compensatory damages, which IDEA can't provide.
- A.J.T. v. Osseo Area Schools (2025): the Supreme Court held that students with disabilities bringing ADA and Section 504 claims related to education are subject to the same standards as other disability discrimination claims, rejecting a stricter "bad faith or gross misjudgment" requirement some courts had applied.

Circuit court LRE tests: Daniel R.R. (5th Cir. 1989), Oberti (3rd Cir. 1993) and Rachel H. (9th Cir. 1994).""",
"practice": [
{"task": """Match each case to its holding: (a) Tatro; (b) Garret F.; (c) Rowley; (d) Honig; (e) Schaffer; (f) Endrew F.""",
"answer": """(a) Clean intermittent catheterization is a related service. (b) Continuous nursing services are related services regardless of cost if not physician services. (c) FAPE requires an IEP reasonably calculated to confer educational benefit (not maximize potential). (d) Schools can't unilaterally exclude students for dangerous disability-related behavior; stay-put applies. (e) The party seeking relief bears the burden of proof in due process. (f) IEPs must enable progress appropriate in light of the child's circumstances, with appropriately ambitious goals."""},
{"task": """How did Endrew F. change the Rowley standard?""",
"answer": """Rowley (1982) set FAPE as an IEP reasonably calculated to provide educational benefit, and some lower courts interpreted this as requiring only "merely more than de minimis" progress. Endrew F. (2017) rejected that low bar, holding that an IEP must be reasonably calculated to enable progress appropriate in light of the child's circumstances and that every child should have the chance to meet challenging objectives. It didn't adopt a "maximize potential" standard."""},
{"task": """A student needs a nurse to suction her tracheostomy tube throughout the day. The district says it's too expensive. What does case law say?""",
"answer": """Under Cedar Rapids v. Garret F. (1999), services that enable a student to attend school and can be provided by a nurse or other qualified person (not a physician) are related services the district must provide, regardless of cost. Tatro (1984) also established that school health services like catheterization are related services. The district must provide the nursing services."""}
],
"sources": [
["Oyez: Board of Education v. Rowley (1982)", "https://www.oyez.org/cases/1981/80-1002"],
["Oyez: Cedar Rapids Community School District v. Garret F. (1999)", "https://www.oyez.org/cases/1998/96-1793"],
["Oyez: Endrew F. v. Douglas County School District (2017)", "https://www.oyez.org/cases/2016/15-827"],
["Supreme Court of the United States: A.J.T. v. Osseo Area Schools opinion (2025)", "https://www.supremecourt.gov/"]
]
},

"Procedural safeguards and dispute resolution": {
"deeper": """IDEA's procedural safeguards protect the rights of children with disabilities and their parents and provide ways to resolve disagreements (34 CFR 300.500-300.537).

Core safeguards:
- Procedural safeguards notice: given to parents at least once a year, and upon initial referral or parent request for evaluation, the first state complaint or due process complaint in a school year, a disciplinary change of placement, and on request.
- Prior written notice (PWN): before the district proposes or refuses to initiate or change the identification, evaluation, placement or provision of FAPE. It must explain the action, reasons, options considered, data used, other relevant factors and where to get help.
- Parental consent: for initial evaluation, initial provision of services and reevaluations (unless the district made reasonable efforts and the parent didn't respond). Parents may revoke consent for services in writing, which ends all special education services after prior written notice.
- Access to records: parents may inspect and review education records without unnecessary delay, before any IEP meeting or hearing, and no more than 45 days after a request.
- Independent educational evaluation at public expense (see the evaluation lesson).
- Parent participation in meetings about identification, evaluation, placement and FAPE.
- Notices in the parent's native language or mode of communication.
- Surrogate parents for children whose parents aren't known or available, and for unaccompanied homeless youth and wards of the state.

Dispute resolution options:
- IEP meetings and informal resolution: often the best first step; many states offer IEP facilitation.
- Mediation: voluntary for both parties, confidential, conducted by a qualified impartial mediator at state expense; agreements are legally binding and enforceable in court.
- State complaint: any individual or organization may file a written complaint alleging a violation that occurred within one year; the state must investigate and issue a decision within 60 days (with possible extensions).
- Due process complaint: parents or districts may file regarding identification, evaluation, placement or FAPE, generally within two years of when the party knew or should have known of the issue (unless state law specifies otherwise).
  - Resolution meeting: within 15 days of receiving a parent's complaint, the district convenes a meeting (unless both agree to waive or use mediation); the resolution period is 30 days.
  - Hearing: before an impartial hearing officer; a decision is due within 45 days after the resolution period ends (extensions possible).
  - Appeals: to the state review level (in two-tier states) or to state or federal court.
- Stay-put: during proceedings, the child remains in the current educational placement unless the parents and district agree otherwise (exceptions for discipline-related IAES).
- Attorney fees: a court may award reasonable fees to prevailing parents (and in limited cases to districts when parent claims are frivolous or improper).

Good practice: clear communication, documentation and genuine collaboration prevent many disputes.""",
"practice": [
{"task": """List the situations when the procedural safeguards notice must be given.""",
"answer": """At least once a year; upon initial referral or parent request for evaluation; upon receipt of the first state complaint or first due process complaint in a school year; when a disciplinary change of placement decision is made; and upon parent request. It can also be posted on the district website."""},
{"task": """Compare mediation, state complaints and due process hearings on who can file, timelines and outcomes.""",
"answer": """Mediation: voluntary for parent and district; no fixed filing deadline; confidential; produces a legally binding agreement if reached. State complaint: any person or organization can file about a violation within the past year; state investigates and decides within 60 days; can order corrective action. Due process: parent or district files about identification, evaluation, placement or FAPE within two years (generally); resolution meeting within 15 days, 30-day resolution period, hearing decision within 45 days after; appealable to court."""},
{"task": """A parent revokes consent for special education services in writing. What happens?""",
"answer": """The district must provide prior written notice before ceasing services, then stop providing all special education and related services. It may not use mediation or due process to override the revocation. The child is then treated as a general education student (no IDEA discipline protections), though Section 504 protections may still apply. The parent can request an evaluation again later."""}
],
"sources": [
["IDEA regulations: Subpart E Procedural safeguards (34 CFR 300.500-300.537)", "https://sites.ed.gov/idea/regs/b/e"],
["CADRE: Center for Appropriate Dispute Resolution in Special Education", "https://www.cadreworks.org/"],
["Center for Parent Information and Resources: Procedural safeguards", "https://www.parentcenterhub.org/"],
["Wrightslaw: Due process", "https://www.wrightslaw.com/"]
]
},

"Collaboration and co-teaching": {
"deeper": """Special educators spend much of their time collaborating with general educators, paraprofessionals, related service providers, families and agencies. Collaboration is a high-leverage practice (HLPs 1-3).

Collaboration defined. Marilyn Friend and Lynne Cook describe interpersonal collaboration as a style of direct interaction between at least two co-equal parties voluntarily engaged in shared decision-making as they work toward a common goal. Characteristics: voluntary, parity, mutual goals, shared responsibility for decisions, shared accountability for outcomes, shared resources and emergent trust.

Co-teaching models (Friend and Cook):
1. One teach, one observe: collect data on specific students or behaviors.
2. One teach, one assist: useful sparingly; overuse makes the special educator an aide.
3. Station teaching: each teacher leads a station; students rotate, with a possible independent station.
4. Parallel teaching: split the class; both teach the same content, increasing participation.
5. Alternative teaching: one teacher works with a small group for preteaching, reteaching, enrichment or assessment.
6. Team teaching: both teachers share instruction simultaneously.
Effective co-teaching requires common planning time, administrative support, clear roles, shared space and materials, shared grading and parity (both names on the door). Research shows benefits when co-teachers plan together and use varied models, but outcomes depend on implementation quality.

Consultation and coaching: the special educator supports the general educator indirectly (sharing strategies, adapting materials) when direct services aren't needed.

Working with paraprofessionals:
- Paraprofessionals work under the direction and supervision of certified teachers; they should not be solely responsible for instruction or planning.
- Provide training, clear written schedules and roles, and regular feedback.
- Research by Michael Giangreco and colleagues found that excessive proximity of one-to-one paraprofessionals can interfere with peer interactions, teacher engagement and independence; plans should fade support and promote natural supports.

Related service providers: speech-language pathologists, occupational therapists, physical therapists, school psychologists, counselors, social workers, orientation and mobility specialists, interpreters and nurses. Integrated (push-in) services can promote generalization.

Families as partners (HLP 3): honor family expertise, communicate regularly and respectfully, and include families in decisions.

Communication skills: active listening, clarifying, summarizing, problem-solving structures, conflict resolution and meeting facilitation (HLP 2). Meeting agendas, norms and follow-up notes improve effectiveness.

Interagency collaboration is essential for transition (vocational rehabilitation, developmental disability services, mental health) and for students with complex needs.""",
"practice": [
{"task": """Choose a co-teaching model for each goal and explain: (a) preteach vocabulary to five students before a science lesson; (b) collect data on a student's participation; (c) reduce group size for a discussion; (d) teach three related skills in rotations.""",
"answer": """(a) Alternative teaching: one teacher works with the small group while the other leads the class. (b) One teach, one observe. (c) Parallel teaching: split the class into two groups with the same content. (d) Station teaching: each teacher leads a station, plus an independent station."""},
{"task": """A paraprofessional supports a student with autism one-to-one all day and sits beside him constantly. What concerns arise, and how should the team respond?""",
"answer": """Concerns (from Giangreco's research): dependence on the adult, reduced peer interaction, reduced engagement by the classroom teacher, stigma and missed learning. Response: define the para's role and training; plan to fade proximity and prompts; promote peer supports and natural supports; ensure the teacher plans instruction; use visual supports and self-management to increase independence; collect data on independence and peer interactions."""},
{"task": """List five practices that make co-teaching partnerships successful.""",
"answer": """(1) Scheduled common planning time each week. (2) Clear agreement on roles, routines and grading. (3) Use of varied co-teaching models, not only one teach, one assist. (4) Parity: both teachers lead instruction and are presented as equals. (5) Administrative support and ongoing reflection and problem-solving."""}
],
"sources": [
["Marilyn Friend: Co-teaching resources", "https://www.marilynfriend.com/"],
["High-Leverage Practices: Collaboration domain (CEC and CEEDAR)", "https://highleveragepractices.org/"],
["IRIS Center: Collaboration and co-teaching modules", "https://iris.peabody.vanderbilt.edu/"],
["University of Vermont: Michael Giangreco paraprofessional research", "https://www.uvm.edu/"]
]
},

"Ethics, professional growth and test-day strategy": {
"deeper": """The Praxis 5355 is created by ETS. This course is independent preparation and is not affiliated with ETS or the Council for Exceptional Children; confirm current test information on the official ETS website and your state's requirements.

Professional ethics. CEC's Ethical Principles and Professional Practice Standards for Special Educators commit educators to:
- Maintain challenging expectations for individuals with exceptionalities to develop the highest possible learning outcomes and quality of life potential.
- Maintain a high level of professional competence and integrity, and exercise professional judgment to benefit individuals with exceptionalities and their families.
- Promote meaningful and inclusive participation of individuals with exceptionalities in their schools and communities.
- Practice collegially with others who are providing services.
- Develop relationships with families based on mutual respect and actively involve families and individuals with exceptionalities in educational decision making.
- Use evidence, instructional data, research and professional knowledge to inform practice.
- Protect and support the physical and psychological safety of individuals with exceptionalities.
- Neither engage in nor tolerate any practice that harms individuals with exceptionalities.
- Practice within the professional ethics, standards and policies of CEC, uphold laws and regulations, and advocate for improvements.
- Advocate for professional conditions and resources that will improve learning outcomes.
- Engage in the improvement of the profession through active participation in professional organizations.
- Participate in the growth and dissemination of professional knowledge and skills.

Common ethical situations: confidentiality of records and conversations; honest IEP progress reporting; advocating for services a student needs even when resources are limited; reporting suspected abuse; refusing to falsify data; and avoiding aversive or harmful practices.

Professional growth: CEC and its divisions, state associations, the IRIS Center's free modules, NCII, journals (Exceptional Children, TEACHING Exceptional Children), action research and mentoring. National Board Certification is available in Exceptional Needs.

Test format. The official ETS Study Companion describes the Special Education: Foundational Knowledge test (5355) as 120 selected-response questions in 2 hours, across four categories: Human Development and Individual Learning Differences (about 32 questions, 26%); Effective Planning and Instruction and Productive Learning Environments (about 38, 32%); Assessment (about 27, 23%); and Professional Learning, Practice, and Collaboration (about 23, 19%). It focuses on mild-to-moderate disabilities, often in general education settings. Each state sets its own passing score; look it up on the ETS score requirements page.

Test-day strategy:
- Pace at about one minute per question; flag and return.
- Read scenarios for key details: the student's age, disability, setting and what the question asks ("first," "most appropriate").
- Prefer answers that are legally compliant, individualized, data-based, evidence-based, collaborative with families and the least restrictive appropriate option.
- Eliminate answers that rely on labels or single scores, delay required actions, remove students unnecessarily, use aversive interventions or exclude parents.
- Answer every question; there's no penalty for guessing.

Study methods: retrieval practice with flashcards (laws, cases, score types, ABA terms), spaced review, timed practice tests and an error log.""",
"practice": [
{"task": """A colleague asks you to change progress monitoring data so a student appears to meet his IEP goal before a parent meeting. Respond using CEC ethics.""",
"answer": """Refuse: falsifying data violates professional integrity, honesty with families and the CEC principle of using data to inform practice; it can harm the student by hiding the need for changes. Suggest presenting the real data with a plan to adjust instruction (as Endrew F. requires when progress is insufficient). If pressured, document and report through appropriate channels."""},
{"task": """Create a list of ten flashcards for the 5355 covering laws, cases and measurement.""",
"answer": """Examples: PL 94-142 (1975, FAPE); IDEA 2004 (RTI, transition at 16); Section 504 (civil rights, substantially limits); Rowley (educational benefit); Endrew F. (appropriately ambitious); Tatro (catheterization related service); Honig (stay-put, no unilateral exclusion); standard score mean 100 SD 15; T-score mean 50 SD 10; percentile rank vs percent correct; negative reinforcement vs punishment; MDR within 10 school days."""},
{"task": """Write a decision checklist you can use on scenario questions.""",
"answer": """"Is the answer legal (IDEA, 504, FERPA)? Individualized to this student? Based on data and multiple measures? Evidence-based? Collaborative with family and team? Least restrictive appropriate option? Respectful and safe (no aversive practices)? Does it address the question asked (first step vs best overall)?" """}
],
"sources": [
["Council for Exceptional Children: Ethical Principles and Professional Practice Standards", "https://exceptionalchildren.org/standards/ethical-principles-and-practice-standards"],
["ETS Praxis: Special Education: Foundational Knowledge (5355)", "https://www.ets.org/praxis.html"],
["IRIS Center (free learning modules)", "https://iris.peabody.vanderbilt.edu/"],
["Dunlosky et al., Improving students' learning with effective learning techniques (2013)", "https://doi.org/10.1177/1529100612453266"]
]
},

}
