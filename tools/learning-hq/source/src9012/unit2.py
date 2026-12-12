STD = ["National Board: Exceptional Needs Standards, second edition (PDF)", "https://www.nbpts.org/wp-content/uploads/2021/09/ECYA-ENS.pdf"]
NAGC = ["National Association for Gifted Children: programming standards and resources", "https://nagc.org/"]
IDEA = ["U.S. Department of Education: IDEA statute and regulations", "https://sites.ed.gov/idea/"]
SPPO = ["U.S. Department of Education: Student Privacy Policy Office (FERPA)", "https://studentprivacy.ed.gov/"]
OCR = ["U.S. Department of Education, Office for Civil Rights", "https://www.ed.gov/about/ed-offices/ocr"]
CEC = ["Council for Exceptional Children: ethical principles and practice standards", "https://exceptionalchildren.org/"]
FTC = ["Federal Trade Commission: Children's Online Privacy Protection Rule (COPPA)", "https://www.ftc.gov/legal-library/browse/rules/childrens-online-privacy-protection-rule-coppa"]

UNIT = {
"title": "Law, ethics and professional advocacy",
"summary": "The federal laws that shape services for gifted and twice-exceptional students, the state and local rules that govern gifted programs, privacy law, professional ethics and effective advocacy.",
"lessons": [
{
"title": "Federal laws and where gifted education fits",
"objective": "Compare IDEA, Section 504, the ADA and ESSA, and explain why gifted services are mainly governed by state and local policy.",
"content": """There is no federal law that requires schools to identify or serve gifted students. Gifted education is governed mainly by state law, state rules and district policy, which is why definitions, identification rules and services vary so much from state to state. Several federal laws still matter a great deal, especially for twice-exceptional students.

IDEA (Individuals with Disabilities Education Act). Requires a free appropriate public education (FAPE) in the least restrictive environment (LRE) for children with disabilities who need special education, through an individualized education program (IEP), with procedural safeguards such as prior written notice, consent and due process. IDEA does not cover giftedness alone. A gifted student who also has a qualifying disability and needs special education is covered, and high grades do not by themselves make a student ineligible.

Section 504 of the Rehabilitation Act (1973). A civil rights law that forbids disability discrimination by programs receiving federal funds. A student with a physical or mental impairment that substantially limits a major life activity qualifies for accommodations through a 504 plan, even without needing special education. Section 504 also means a gifted program cannot exclude a qualified student because of a disability; enforcement is by the Office for Civil Rights.

ADA (Americans with Disabilities Act, 1990; amended 2008). Extends disability civil rights across public life, including public schools. The 2008 amendments told schools to interpret "disability" broadly and to judge limits without the help of mitigating measures, which matters for bright students who compensate.

ESSA (Every Student Succeeds Act, 2015), which reauthorized ESEA. It requires states to report achievement at the advanced level by subgroup on state report cards, lets Title I and Title II funds support identifying and serving gifted students, and continues the Jacob K. Javits Gifted and Talented Students Education Program, which funds research and demonstration projects focused on underserved students.

Civil rights laws. Title VI (race, color, national origin) and Title IX (sex) apply to gifted programs too. A program whose enrollment is far less diverse than the school, because of how students are identified, can raise Title VI concerns.

State law. Many states mandate identification, services or both; some fund them; some require a written plan for each identified student (in Pennsylvania, for example, a gifted individualized education plan, or GIEP). Always check your own state's rules.""",
"example": "A seventh grader with a strong math aptitude and dyslexia is denied a 504 plan because 'his grades are fine.' The team reconsiders: under the ADA Amendments, they must look at how reading is limited compared with most people, without counting the hours of extra effort he uses to compensate.",
"terms": [{"t": "FAPE", "d": "Free appropriate public education, which IDEA guarantees to eligible children with disabilities."}, {"t": "504 plan", "d": "A plan of accommodations for a student whose impairment substantially limits a major life activity."}, {"t": "Javits Program", "d": "The federal Jacob K. Javits Gifted and Talented Students Education Program, which funds research and projects for underserved gifted students."}],
"apply": "Look up your state's gifted education law or rule. Write down whether it requires identification, services, a written plan and funding, and where a parent can file a complaint.",
"quiz": [
 {"q": "Which statement about federal law and gifted education is accurate?", "choices": ["No federal law requires schools to serve gifted students", "IDEA requires an IEP for every gifted student", "Section 504 requires gifted identification", "ESSA bans state gifted mandates"], "answer": 0, "explanation": "Gifted services are mainly a state and local matter."},
 {"q": "A gifted student with ADHD that substantially limits concentration but who needs no special education is most likely served under", "choices": ["IDEA only", "the Javits Program", "FERPA", "Section 504"], "answer": 3, "explanation": "504 covers accommodations without special education."},
 {"q": "ESSA requires state report cards to include", "choices": ["the IQ scores of gifted students", "a list of gifted students' names", "achievement at the advanced level by subgroup", "gifted program waiting lists"], "answer": 2, "explanation": "ESSA added reporting of advanced-level achievement by subgroup."}],
"deeper": "Court cases rarely require gifted services under federal law. State courts have ruled both ways under state statutes; for example, Pennsylvania courts have enforced the state's gifted regulations, while other states' courts have found no individual right to services. For twice-exceptional students, Endrew F. v. Douglas County (2017) set the IDEA standard: an IEP must be reasonably calculated to enable progress appropriate in light of the child's circumstances, which supports ambitious goals for capable students with disabilities.",
"practice": [
 {"task": "Which law: (a) IEP and due process, (b) accommodations for a substantial limitation, (c) advanced-level reporting by subgroup, (d) race discrimination in programs.", "answer": "(a) IDEA; (b) Section 504 (and the ADA); (c) ESSA; (d) Title VI of the Civil Rights Act."},
 {"task": "Why can a student with A's still qualify for IDEA or 504?", "answer": "Eligibility depends on the disability and its effect, not grades alone; the ADA Amendments also say not to count compensating effort or mitigating measures when judging limits."},
 {"task": "Name two ways ESSA supports gifted education.", "answer": "Advanced-level reporting by subgroup; Title I and Title II funds may be used to identify and serve gifted students; the Javits Program continues."}],
"sources": [IDEA, OCR, NAGC]
},
{
"title": "Privacy and records: FERPA, COPPA and HIPAA",
"objective": "Apply FERPA, COPPA and HIPAA to everyday situations with gifted students, including dual enrollment and online tools.",
"content": """Teachers of gifted students handle test scores, rating scales, portfolios, outside evaluations and online accounts. Three federal privacy laws come up most.

FERPA (Family Educational Rights and Privacy Act). Protects education records: records directly related to a student and kept by the school, including grades, test scores, identification files, IEPs and 504 plans, discipline and school nurse records. Parents can inspect and review records, ask for corrections and must give written consent before most disclosures. Exceptions let records be shared without consent with school officials who have a legitimate educational interest, with a school where the student plans to enroll, in health or safety emergencies and in some other cases. A teacher's private notes kept only for personal use and not shared are not education records.

When rights move to the student. FERPA rights transfer from parents to the student when the student turns 18 or attends a postsecondary institution at any age. In dual enrollment, the student holds the rights to the college's records, while the high school's records stay under the parents' rights until 18. FERPA still allows a college to share records with parents who claim the student as a dependent for federal tax purposes, and in some health or safety situations.

COPPA (Children's Online Privacy Protection Act). Requires online services to get verifiable parental consent before collecting personal information from children under 13. Schools may consent for educational use in some cases under Federal Trade Commission guidance, which is why teachers should use district-approved apps and follow district procedures before signing young students up for enrichment platforms or contests.

HIPAA. Covers health information held by health care providers, health plans and their partners. Health records kept by a school, such as a nurse's records, are usually education records under FERPA, not HIPAA. A private psychologist's evaluation is covered by HIPAA while it is in the psychologist's files; once the family shares it with the school and the school keeps it, it becomes part of the education record.

Everyday practice. Discuss students only with people who need to know. Use codes, not names, when sharing examples for professional learning or National Board work. Store rating scales and test protocols securely. Never post identification results where others can see them.""",
"example": "A father asks the high school why he cannot see his 15-year-old daughter's grades from the community college. The counselor explains that FERPA gives her the rights to the college's records, that the college may share them if he claims her as a tax dependent, and that he still has full rights to the high school's records.",
"terms": [{"t": "Education record", "d": "A record directly related to a student and maintained by a school or someone acting for it."}, {"t": "Eligible student", "d": "Under FERPA, a student who is 18 or attends a postsecondary institution, who then holds the rights."}, {"t": "Legitimate educational interest", "d": "A school official's need to see a record to do their job, which allows access without consent."}],
"apply": "List every place information about your gifted students is stored (paper, gradebook, apps, shared drives). Mark which are education records and one change that would make storage safer.",
"quiz": [
 {"q": "A 14-year-old takes a college course through dual enrollment. Who holds FERPA rights to the college's records?", "choices": ["Only the parents", "The student", "The high school counselor", "No one, because she is a minor"], "answer": 1, "explanation": "Attending a postsecondary institution makes her an eligible student for those records."},
 {"q": "A school nurse's records are usually covered by", "choices": ["FERPA", "HIPAA", "COPPA", "Title IX"], "answer": 0, "explanation": "School-held health records are generally education records under FERPA."},
 {"q": "COPPA mainly protects", "choices": ["all records of students under 18", "IEP meeting notes", "college transcripts", "personal information collected online from children under 13"], "answer": 3, "explanation": "COPPA governs online collection from children under 13."}],
"deeper": "The Protection of Pupil Rights Amendment (PPRA) adds rules for surveys that ask about sensitive topics such as mental health or family income, which matters when teachers use social-emotional questionnaires. State student privacy laws are often stricter than federal law, so district policy is the practical rulebook.",
"practice": [
 {"task": "Can a teacher share a gifted identification file with the student's new teacher in the same district without consent?", "answer": "Yes, if the new teacher is a school official with a legitimate educational interest under district policy."},
 {"task": "A parent hands you a private psychologist's report. Which law covers it now?", "answer": "Once the school keeps it in the student's file, it is an education record under FERPA."},
 {"task": "Give one COPPA-safe step before using a new enrichment website with 8-year-olds.", "answer": "Check that the site is district-approved and follow the district's consent procedure before students create accounts."}],
"sources": [SPPO, FTC, ["U.S. Department of Health and Human Services: HIPAA and FERPA joint guidance", "https://www.hhs.gov/hipaa/"]]
},
{
"title": "Professional ethics in gifted and exceptional education",
"objective": "Apply professional ethical standards to assessment, confidentiality, equity and advocacy decisions.",
"content": """Ethical practice runs through the Exceptional Needs Standards and through NAGC's and CEC's professional standards. On written exercises and in the portfolio, ethical choices are visible in what you do, not in what you claim.

Core commitments:
- Act in the student's best interest. Decisions about placement, grouping, acceleration and services are made for the student, not for convenience, test scores or adult preferences.
- Use fair, non-biased assessment. Choose instruments that are valid for the purpose and for the student's language and background, follow administration rules, use multiple sources of evidence, and never base a high-stakes decision on one score.
- Protect confidentiality. Share information only with people who need it, under FERPA and district policy.
- Respect families and cultures. Families are partners. Communicate in a language they understand, explain results clearly, and value the strengths of each culture and community.
- Hold high expectations for every learner, including twice-exceptional students and students from underrepresented groups.
- Keep learning. Use evidence-based practices and update them as research changes.
- Advocate for students and for fair access, through proper channels.

Common ethical dilemmas:
- A parent pressures you to add their child to the program without meeting criteria. You explain the process, review all the evidence fairly, and describe the appeal route, without bending rules for one family.
- A principal suggests limiting gifted identification to keep class sizes balanced. You explain that identification must follow policy and the student's needs.
- A colleague jokes about a student's test results in the lounge. You redirect: results are confidential.
- A test publisher's norms do not fit an English learner. You use other evidence, such as nonverbal measures, local norms and portfolios, and note the limit in the report.
- Copying test items for practice. Secure test materials may never be copied or taught to.

The National Board also has its own ethics rules for candidates: your submitted work must be your own, featuring teaching you did, with required permissions, and its General Portfolio Instructions forbid using AI tools to draft or give feedback on submissions.""",
"example": "A teacher realizes the gifted program accepts students only from teacher nominations. She brings data to the gifted coordinator showing which groups are underrepresented and proposes universal screening with a nonverbal measure in grade 2. That is advocacy through proper channels.",
"terms": [{"t": "Non-biased assessment", "d": "Assessment that is valid for the student's language, culture and disability, and fairly administered."}, {"t": "Advocacy", "d": "Acting through proper channels to secure appropriate services and fair access for students."}, {"t": "Test security", "d": "Rules that forbid copying, sharing or teaching secure test items."}],
"apply": "Write a short response to a parent who asks you to 'just put my child in the program.' Explain the process, the evidence used, and the appeal route in a respectful way.",
"quiz": [
 {"q": "Which practice best reflects ethical identification?", "choices": ["Using the quickest test available", "Letting the loudest parents decide", "Using multiple valid measures and never one score alone", "Copying test items for practice"], "answer": 2, "explanation": "Multiple valid measures protect fairness."},
 {"q": "A colleague discusses a student's IQ score in the staff lounge. The best response is to", "choices": ["join the conversation", "remind the colleague that results are confidential", "post the score for transparency", "tell the student's classmates"], "answer": 1, "explanation": "Confidentiality applies to identification results."},
 {"q": "Which is effective advocacy?", "choices": ["Bringing data and a proposal through proper channels", "Telling families to sue first", "Refusing to teach until policy changes", "Sharing confidential files with the press"], "answer": 0, "explanation": "Advocacy uses evidence and proper channels."}],
"deeper": "Ethical codes from NAGC and CEC both emphasize that advocacy is part of the professional role. The National Board's Five Core Propositions add that accomplished teachers are members of learning communities who work with families and colleagues; ethical conflicts are best resolved by explaining the evidence and the policy, then using the formal process.",
"practice": [
 {"task": "Name four core ethical commitments.", "answer": "Any four: student's best interest, fair assessment, confidentiality, respect for families and cultures, high expectations, ongoing learning, advocacy."},
 {"task": "What should you do when a test's norms do not fit an English learner?", "answer": "Use other evidence (nonverbal measures, local norms, portfolios, observations) and note the limitation in the report."},
 {"task": "Give one National Board ethics rule for portfolio candidates.", "answer": "Any one: work must be your own, feature your own teaching, have required permissions, and not use AI to draft or give feedback on submissions."}],
"sources": [CEC, NAGC, STD]
},
{
"title": "Organizations, resources and advocating for gifted students",
"objective": "Identify key organizations and resources and plan advocacy that changes policy or practice.",
"content": """Effective advocates know where to find research, how to talk with decision makers and how to keep the focus on students.

Key organizations and resources:
- National Association for Gifted Children (NAGC): the Pre-K to Grade 12 Gifted Programming Standards, teacher preparation standards (developed with CEC's gifted division), position statements and an annual convention.
- Council for Exceptional Children, The Association for the Gifted (CEC-TAG): the gifted division of CEC.
- SENG (Supporting Emotional Needs of the Gifted): resources and parent groups on social and emotional needs.
- National Center for Research on Gifted Education (NCRGE) at the University of Connecticut, funded by the Javits Program: research on identification and underserved students.
- Renzulli Center at UConn: the Schoolwide Enrichment Model and curriculum compacting.
- Acceleration Institute at the Belin-Blank Center (University of Iowa): A Nation Empowered and acceleration policy guidance.
- Davidson Institute: resources for profoundly gifted students and families.
- State gifted associations and state education agency gifted coordinators: your state's rules and funding.

A practical advocacy cycle:
1. Define the problem with data: who is served, who is missed, what services exist, what outcomes look like.
2. Learn the decision makers and the rules: the school board, the superintendent, the state rule, the budget calendar.
3. Build a coalition: families, teachers, counselors, community partners and students.
4. Make a specific, reasonable request tied to student outcomes, such as universal screening in grade 2 or a written acceleration policy.
5. Tell a short story with evidence: one student example (with permission or anonymized) plus data.
6. Follow up and report results.

Myths to counter with evidence:
- "Gifted kids will make it on their own." Many underachieve or lose motivation without appropriate challenge.
- "Acceleration harms social development." Research summarized in A Nation Empowered finds well-planned acceleration is usually socially and academically positive.
- "Gifted programs are elitist." Programs that use universal screening and local norms can serve every community.
- "Differentiation in the regular classroom is enough." Classroom differentiation helps but is often uneven; a continuum of services works best.""",
"example": "A group of parents and teachers shows the school board that only 3 percent of students in two schools are identified, compared with 12 percent district-wide. They request universal screening with local norms. The board pilots it, and identification in the two schools triples the next year.",
"terms": [{"t": "Continuum of services", "d": "A range of options, from classroom differentiation to acceleration and special classes, matched to student need."}, {"t": "Position statement", "d": "An organization's formal statement of its view on an issue, such as acceleration or identification."}, {"t": "Universal screening", "d": "Assessing every student at a grade level so identification does not depend on referral."}],
"apply": "Draft a five-sentence advocacy message to a principal or school board member: the problem, one data point, one student story (anonymized), a specific request and how success would be measured.",
"quiz": [
 {"q": "Which organization publishes the Pre-K to Grade 12 Gifted Programming Standards?", "choices": ["FERPA", "The College Board", "OSHA", "NAGC"], "answer": 3, "explanation": "NAGC publishes the programming standards."},
 {"q": "The best first step in advocacy is to", "choices": ["file a lawsuit", "post complaints online", "define the problem with data", "wait for the next budget year"], "answer": 2, "explanation": "Data defines the problem and the request."},
 {"q": "Which statement is a myth?", "choices": ["Many gifted students need challenge to stay motivated", "Gifted students will make it on their own", "Acceleration is usually socially positive when well planned", "Universal screening can broaden access"], "answer": 1, "explanation": "Research does not support the idea that gifted students need nothing."}],
"deeper": "Policy changes stick when they are written down. NAGC's position statements and the Acceleration Institute's model acceleration policy give districts language they can adapt. A written policy protects students when staff change.",
"practice": [
 {"task": "Name the organization you would consult for: (a) acceleration policy, (b) social-emotional needs, (c) identification research.", "answer": "(a) Acceleration Institute (Belin-Blank Center); (b) SENG; (c) NCRGE at UConn."},
 {"task": "Write a specific, reasonable advocacy request.", "answer": "For example: 'Screen every second grader with a nonverbal ability test and use building-level local norms starting next fall.'"},
 {"task": "Counter the myth 'differentiation is enough' in one sentence.", "answer": "Classroom differentiation is valuable but uneven, so students also need a continuum of services such as acceleration and grouping with intellectual peers."}],
"sources": [NAGC, ["Acceleration Institute (Belin-Blank Center, University of Iowa)", "https://www.accelerationinstitute.org/"], ["Davidson Institute: resources for profoundly gifted students", "https://www.davidsongifted.org/"]]
},
]
}
